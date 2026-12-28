"""Restore calibrated equipment into the Blender source at its initial teaching state.
The generated shape key preserves an editable neutral mesh. All UI overlays stay
in the browser. Only real instrument graphics are packed into the project."""
import gzip,base64,json,bpy,os,tempfile
from pathlib import Path
import numpy as np
from mathutils import Matrix
F=Matrix(((1.,0.,0.,0.),(0.,0.,-1.,0.),(0.,1.,0.,0.),(0.,0.,0.,1.)))
def basis(x):
 return F@Matrix(np.asarray(x).reshape(4,4).T)@F.transposed()
def signal(m,tag):
 n=m.node_tree.nodes
 return next((t for t in n if t.type==tag),None)
def coating(obj,opts):
 if not any(k in opts for k in ('opacity','glow','tint')):return
 m=obj.active_material
 if m.users>1:
  m=m.copy()
  obj.data.materials[0]=m
 b=signal(m,'BSDF_PRINCIPLED')
 if b is None:return
 n=m.node_tree.nodes;link=m.node_tree.links.new
 if 'glow' in opts:
  vals=opts['glow']
  b.inputs['Emission Color'].default_value=tuple(vals)+(1.,)
  b.inputs['Emission Strength'].default_value=.47
 if 'tint' in opts:
  t=n.new('ShaderNodeVectorMath');t.location=(-345,207);t.operation='MULTIPLY'
  t.inputs[1].default_value=opts['tint']
  inp=b.inputs['Base Color']
  if inp.is_linked:
   a=inp.links[0].from_node;a.location=(-613,211)
   link(inp.links[0].from_socket,t.inputs[0])
  link(t.outputs[0],inp)
 if 'opacity' not in opts:return
 # Keep a physical, reflective rim even on see-through classroom cutaways.
 x=float(opts['opacity'])
 s=n.new('ShaderNodeBsdfTransparent');s.location=(189,485)
 f=n.new('ShaderNodeFresnel');f.location=(-420,720)
 f.inputs['IOR'].default_value=1.32
 c=n.new('ShaderNodeMath');c.operation='MULTIPLY_ADD';c.location=(-192,720)
 c.inputs[1].default_value=min(.88,1-x)
 c.inputs[2].default_value=x
 link(f.outputs[0],c.inputs[0]);output=c.outputs[0]
 if opts.get('front'):
  geometry=n.new('ShaderNodeNewGeometry');geometry.location=(-423,1255)
  fac=n.new('ShaderNodeMath');fac.operation='MULTIPLY_ADD';fac.location=(-195,1102)
  fac.inputs[1].default_value=-.952;fac.inputs[2].default_value=1.
  link(geometry.outputs['Backfacing'],fac.inputs[0])
  mask=n.new('ShaderNodeMath');mask.operation='MULTIPLY';mask.location=(33,918)
  link(fac.outputs[0],mask.inputs[0]);link(output,mask.inputs[1]);output=mask.outputs[0]
 mix=n.new('ShaderNodeMixShader');mix.location=(409,252)
 link(output,mix.inputs[0]);link(s.outputs[0],mix.inputs[1]);link(b.outputs[0],mix.inputs[2])
 out=signal(m,'OUTPUT_MATERIAL');out.location=(652,253);link(mix.outputs[0],out.inputs['Surface'])
 m.diffuse_color=(*m.diffuse_color[:3],x)
 obj['透明度']=x
def asvec(a):
 return np.frombuffer(base64.b64decode(a),dtype='<f4').reshape((-1,3))[:,[0,2,1]]*np.array([1.,-1.,1.])
def key(v):
 # CDM4 is at 50 μm intervals, with a shared grid on both sides of a joint.
 k=np.rint(v*20000).astype('i8')
 return (k[...,0]*3049127+k[...,1])*3049127+k[...,2]
def project(o,data):
 # Several normals or UV seams can duplicate one position at export.
 old,new=map(asvec,data)
 mesh=o.data
 original=np.empty(len(mesh.vertices)*3,dtype='f')
 mesh.vertices.foreach_get('co',original)
 pos=original.reshape((-1,3)).astype('d')
 wanted=key(pos)
 a=key(old);u=np.argsort(a)
 j=u[np.minimum(len(u)-1,np.searchsorted(a[u],wanted))]
 leftover=np.flatnonzero(a[j]!=wanted)
 for i in leftover:
  delta=np.sum((pos[i]-old)**2,axis=1);j[i]=np.argmin(delta)
  if delta[j[i]]>4e-8:raise ValueError(('Unmatched control point',o.name,i,delta[j[i]]))
 revised=pos+(new[j]-old[j])
 if not np.isfinite(revised).all():raise ValueError(o.name)
 return revised
def place(o,opts):
 o.hide_render=bool(opts.get('hide'))
 o.hide_set(o.hide_render)
 if o.hide_render:return
 pos=project(o,opts['warp']) if 'warp' in opts else None
 if 'matrix' in opts:
  target=basis(opts['matrix'])
  clean=Matrix.LocRotScale(*target.decompose())
  # Some compound joints have shear. Keep their rotation handles editable
  # and move just the residual into the named, reversible shape key.
  align=np.asarray(clean.inverted_safe()@target)
  if np.abs(align-np.eye(4)).max()>.00002:
   if pos is None:
    raw=np.empty(len(o.data.vertices)*3,dtype='f');o.data.vertices.foreach_get('co',raw)
    pos=raw.reshape((-1,3)).astype('d')
   pos=pos@align[:3,:3].T+align[:3,3]
  o.matrix_world=clean
 if pos is not None:
  assert not o.data.shape_keys,o.name
  o.shape_key_add(name='原始造型',from_mix=False)
  state=o.shape_key_add(name='课堂初始状态',from_mix=False)
  state.data.foreach_set('co',np.ascontiguousarray(pos,'f').ravel());state.value=1
  o.active_shape_key_index=1;o.data.update()
 coating(o,opts)
def plate(coll,id,x):
 verts=np.array(x['pos']).reshape((-1,3))[:,[0,2,1]]*np.array([1.,-1.,1.])
 faces=np.array(x['idx']).reshape((-1,3))
 d=bpy.data.meshes.new(id);d.from_pydata(verts.tolist(),[],faces.tolist());d.update()
 obj=bpy.data.objects.new(id,d);coll.objects.link(obj)
 if x.get('matrix'):obj.matrix_world=basis(x['matrix'])
 uv=d.uv_layers.new(name='读数贴图')
 co=np.asarray(x['uv']).reshape((-1,2))
 uv.data.foreach_set('uv',np.ascontiguousarray(co[faces.ravel()],'f').ravel())
 raw=base64.b64decode(x['pixels'])
 with tempfile.TemporaryDirectory() as folder:
  fp=Path(folder)/'indicator.png';fp.write_bytes(raw)
  im=bpy.data.images.load(str(fp),check_existing=False);im.name=id
  im.pack();im.filepath_raw='//instruments/'+id+'.png'
  for p in im.packed_files:p.filepath=im.filepath_raw
 mat=bpy.data.materials.new(id);mat.use_nodes=True
 n=mat.node_tree.nodes;link=mat.node_tree.links.new
 shader=signal(mat,'BSDF_PRINCIPLED')
 n.remove(shader)
 tex=n.new('ShaderNodeTexImage');tex.location=(-559,239);tex.image=im
 glow=n.new('ShaderNodeEmission');glow.inputs['Strength'].default_value=1.095;glow.location=(-231,249)
 link(tex.outputs[0],glow.inputs[0]);link(glow.outputs[0],signal(mat,'OUTPUT_MATERIAL').inputs[0])
 d.materials.append(mat);obj.visible_shadow=False;obj['类型']='仪表或目镜的课堂初始读数'
def scatter(coll,x):
 a=x['shape'];n=len(x['items'])
 v=np.array(a['pos']).reshape((-1,3));idx=np.array(a['idx']).reshape((-1,3))
 v4=np.column_stack((v,np.ones(len(v))))
 transforms=np.array(x['items']).reshape(n,4,4)
 cloud=(v4@transforms).reshape(-1,4)[:,[0,2,1]]*np.array([1.,-1.,1.])
 faces=(np.arange(n)[:,None,None]*len(v)+idx).reshape(-1,3)
 d=bpy.data.meshes.new('随机落点');d.from_pydata(cloud.tolist(),[],faces.tolist());d.update()
 d.polygons.foreach_set('use_smooth',np.ones(len(d.polygons),'?'))
 obj=bpy.data.objects.new('随机落点',d);coll.objects.link(obj)
 c=d.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='POINT')
 vals=np.array(x['paint']).reshape((-1,3));rgba=np.column_stack((vals,np.ones(n)))
 c.data.foreach_set('color',np.ascontiguousarray(np.repeat(rgba,len(v),axis=0),'f').ravel())
 d.color_attributes.active_color=c
 mat=bpy.data.materials.new('落点分区');mat.use_nodes=True
 node=mat.node_tree.nodes.new('ShaderNodeVertexColor');node.layer_name='Pigment';node.location=(-521,224)
 mat.node_tree.links.new(node.outputs[0],signal(mat,'BSDF_PRINCIPLED').inputs[0]);d.materials.append(mat)
def pose(sc,folder):
 key=sc.name.split(' ')[0]
 if not key.startswith('v4_') or key=='v4_cytology':return False
 path=Path(folder)/(key+'.json.gz')
 if not path.is_file():return False
 f=json.loads(gzip.decompress(path.read_bytes()))
 lookup={o.name:o for o in sc.objects if o.type=='MESH'}
 assert set(lookup)==set(f['objects']),(key,set(lookup)^set(f['objects']))
 for name,x in f['objects'].items():place(lookup[name],x)
 sc.cycles.transparent_max_bounces=32
 if f['overlays']:
  c=bpy.data.collections.new('课堂装配 · '+f['name']);sc.collection.children.link(c)
  for i,x in enumerate(f['overlays']):
   if 'pixels'in x:plate(c,key+'-'+str(i),x);continue
   if x.get('shape'):scatter(c,x);continue
   for M in x.get('items',[x.get('matrix')]):
    obj=lookup[x.get('orig') or x['name']].copy()
    c.objects.link(obj)
    obj.hide_render=False;obj.hide_set(False)
    obj.matrix_world=basis(M)if M else Matrix.Identity(4)
 sc['课堂装配']=f['name']
 bpy.context.view_layer.update()
 return True

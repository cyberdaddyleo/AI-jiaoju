"""Make one fully assembled Blender scene for every parameter-driven modular exhibit.
Requires the local measurements written by node assemble-legacy.cjs. These
examples are a second, editable view of each component library, not a web dependency.
"""
import os,sys,json,gzip,tempfile,bpy,math,hashlib,base64
from pathlib import Path as P
import numpy as np
from mathutils import Vector,Matrix
base=P(__file__).resolve().parent
sys.path.insert(0,str(base))
from edition.positioning import basis,signal,coating
from edition.salon import shape,openview
args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
inputs=P(os.getenv('COMPONENTS',base/'qa'/'assembled'))
dest=P(args[0]).expanduser().resolve() if args else base/'qa'/'examples'
dest.mkdir(exist_ok=True,parents=True)
targets={'math':'Coordinates','phy':'PhysicalLab','chem':'ChemicalLab','geo':'Atlas','bio':'LivingSystems'}
fields={'math':'数学','phy':'物理','chem':'化学','geo':'地理','bio':'生物'}
titles={'PlaneGeometry':'显示面板','SphereGeometry':'球体','CylinderGeometry':'圆柱','IcosahedronGeometry':'球壳','CircleGeometry':'圆片','TorusGeometry':'圆环','TubeGeometry':'连接线','BoxGeometry':'构件','BufferGeometry':'部件','ConeGeometry':'锥体','LatheGeometry':'旋制件','ExtrudeGeometry':'板件','ShapeGeometry':'平面','EdgesGeometry':'轮廓'}
cellNames=['细胞核','细胞膜','线粒体','细胞质','细胞壁','中央液泡','叶绿体','内质网','高尔基体','核糖体']
def key(data):
 return hashlib.sha256(data).digest()
def array(data,n=3,dtype='<f4'):
 return np.frombuffer(base64.b64decode(data),dtype=dtype).reshape((-1,n))
def xyz(data):
 return data[:,[0,2,1]]*np.asarray([1.,-1.,1.])
def axis(a):
 return Vector((a[0],-a[2],a[1]))
def f32(a):
 return np.ascontiguousarray(a,'f').ravel()
def packed_image(b64,name):
 raw=base64.b64decode(b64)
 token=key(raw)
 if token not in images:
  with tempfile.TemporaryDirectory() as t:
   f=P(t)/'scale.png';f.write_bytes(raw)
   im=bpy.data.images.load(str(f),check_existing=False)
   im.name=name;im.pack()
   im.filepath_raw='//instruments/'+name+'.png'
   for p in im.packed_files:p.filepath=im.filepath_raw
   images[token]=im
 return images[token]
def colour_socket(n,link,mtl,im):
 tint=tuple(mtl['tint'])+(1.,)
 base=n.new('ShaderNodeRGB');base.outputs[0].default_value=tint;base.location=(-1249,700)
 out=base.outputs[0];alpha=None
 def mult(a,b,x=-700,y=360):
  m=n.new('ShaderNodeVectorMath');m.operation='MULTIPLY';m.location=(x,y)
  link(a,m.inputs[0]);link(b,m.inputs[1]);return m.outputs[0]
 if mtl['vertex']:
  v=n.new('ShaderNodeVertexColor');v.layer_name='Pigment';v.location=(-1195,327)
  out=mult(out,v.outputs[0],-913,487)
 if im is not None:
  tx=n.new('ShaderNodeTexImage');tx.image=im;tx.location=(-1291,-27);tx.extension='EXTEND'
  out=mult(out,tx.outputs[0],-599,272);alpha=tx.outputs[1]
 if mtl['style']=='地表':
  # The relief map stays separate. Vertex data stores only the daylight mask
  # and the ocean mask, leaving longitude and latitude editable in the UVs.
  attr=n.new('ShaderNodeVertexColor');attr.layer_name='Daylight';attr.location=(-919,-232)
  mix=n.new('ShaderNodeHueSaturation');mix.location=(-300,-282)
  mix.inputs['Saturation'].default_value=1.56;mix.inputs['Value'].default_value=1.
  link(out,mix.inputs['Color'])
  out=mult(mix.outputs[0],attr.outputs[0],-110,-282);alpha=None
 return out,alpha
def enamel(label,mat,im,mode):
 calibrated=label in ('dial_porcelain','meter_porcelain','plot.vennShelf','circuitBoard','gridBack','plot.scaleBacking','chartWhite') or label.endswith('_porcelain')
 token=(json.dumps(mat,sort_keys=True),im.name if im else '',mode,calibrated)
 if token in paints:return paints[token]
 m=bpy.data.materials.new(mat['label'] or mat['style'] or label)
 m.use_nodes=True;m.diffuse_color=tuple(np.clip(mat['tint'],0,1))+(mat['alpha'],)
 b=signal(m,'BSDF_PRINCIPLED');end=signal(m,'OUTPUT_MATERIAL')
 n=m.node_tree.nodes;link=m.node_tree.links.new
 b.location=(182,320);end.location=(722,342)
 col,mask=colour_socket(n,link,mat,im)
 link(col,b.inputs['Base Color'])
 b.inputs['Roughness'].default_value=max(.125,min(.821,float(mat['rough'])))
 b.inputs['Metallic'].default_value=min(.968,float(mat['metal']))
 b.inputs['Specular IOR Level'].default_value=.337
 if mat['style']=='水面':
  coord=n.new('ShaderNodeTexCoord');coord.location=(-933,-50)
  noise=n.new('ShaderNodeTexNoise');noise.location=(-620,-120)
  noise.inputs['Scale'].default_value=53.;noise.inputs['Roughness'].default_value=.48
  micro=n.new('ShaderNodeBump');micro.location=(-299,-57)
  micro.inputs['Distance'].default_value=.011;micro.inputs['Strength'].default_value=.15
  link(coord.outputs['Generated'],noise.inputs['Vector']);link(noise.outputs['Fac'],micro.inputs['Height'])
  link(micro.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.259
 if calibrated:
  link(col,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.638
 elif mat['basic'] and (im or not mat['vertex']):
  # Flat graphics and coloured light paths. Preserve the complete alpha of
  # placement marks, scales, oscilloscopes and glass plate inscriptions.
  glow=n.new('ShaderNodeEmission');glow.location=(126,513)
  link(col,glow.inputs[0]);glow.inputs[1].default_value=1.19
  link(glow.outputs[0],end.inputs[0])
 elif mat['basic'] or mat['style']=='地表':
  link(col,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.244
 elif mat['glow']:
  b.inputs['Emission Color'].default_value=tuple(mat['glow'])+(1.,)
  b.inputs['Emission Strength'].default_value=.93
 elif mat['style']=='细胞膜':
  b.inputs['Emission Color'].default_value=(.203,.814,.768,1.);b.inputs['Emission Strength'].default_value=.297
 if mat['alpha']<.999 and not mat['basic'] and mask is None:
  class Display(dict):pass
  obj=Display();obj.active_material=m
  coating(obj,dict(opacity=mat['alpha']*.79 if mat['style']=='细胞膜'else mat['alpha'],front=mat['front'] or mat['style']=='细胞膜'))
 elif mask is not None or mat['alpha']<.999:
  a=n.new('ShaderNodeMath');a.operation='MULTIPLY';a.location=(159,884)
  a.inputs[0].default_value=mat['alpha'];a.inputs[1].default_value=1.
  if mask:link(mask,a.inputs[1])
  tr=n.new('ShaderNodeBsdfTransparent');tr.location=(179,696)
  mix=n.new('ShaderNodeMixShader');mix.location=(467,573)
  feed=end.inputs[0].links[0].from_socket
  link(a.outputs[0],mix.inputs[0]);link(tr.outputs[0],mix.inputs[1]);link(feed,mix.inputs[2]);link(mix.outputs[0],end.inputs[0])
 paints[token]=m
 return m
def strokes(coords,indices,kind,label):
 # Thin 3D rods keep the field vectors, rays and tick marks visible in Cycles.
 v=coords[indices]
 if kind=='segments':a,b=v[::2],v[1::2]
 elif kind=='loop':a,b=v,np.roll(v,-1,axis=0)
 else:a,b=v[:-1],v[1:]
 d=b-a;L=np.linalg.norm(d,axis=1)
 ok=L>1e-8;a=a[ok];b=b[ok];d=d[ok];L=L[ok]
 if not len(L):return [],[]
 direction=d/L[:,None]
 idx=np.argmin(np.abs(direction),axis=1)
 ux=np.cross(direction,np.eye(3)[idx]);ux/=np.linalg.norm(ux,axis=1)[:,None]
 uy=np.cross(direction,ux)
 ang=np.arange(7)*math.tau/7
 r=.0024 if len(a)>185 else .004
 off=(ux[:,None,:]*np.cos(ang)[None,:,None]+uy[:,None,:]*np.sin(ang)[None,:,None])*r
 pts=np.concatenate([a[:,None,:]+off,b[:,None,:]+off],axis=1).reshape((-1,3))
 shell=np.array([tri for j in range(7) for tri in [(j,(j+1)%7,j+7),(j+7,(j+1)%7,(j+1)%7+7)]])
 faces=(14*np.arange(len(a))[:,None,None]+shell).reshape((-1,3))
 return pts,faces
def set_colour(d,name,colors):
 ch=d.color_attributes.new(name=name,domain='POINT',type='BYTE_COLOR')
 rgba=np.ones((len(d.vertices),4),dtype='f');rgba[:,:3]=colors
 ch.data.foreach_set('color',f32(rgba));d.color_attributes.active_color=ch
def data_mesh(g,m,l,token,align):
 adjustment=align is not None
 if token in shapes and not adjustment:return shapes[token]
 vec=array(g['points'])
 pts=xyz(vec)
 ii=array(g['faces'],1,'<u4').ravel()
 line=g['line']!='mesh'
 if line:
  pts,tri=strokes(pts,ii,g['line'],l)
  if not len(pts):return None
 else:
  tri=ii[:len(ii)//3*3].reshape((-1,3))
  ok=(tri[:,0]!=tri[:,1])&(tri[:,0]!=tri[:,2])&(tri[:,1]!=tri[:,2])
  tri=tri[ok]
  if not len(tri):return None
 if adjustment:pts=pts@align[:3,:3].T+align[:3,3]
 if not np.isfinite(pts).all() or tri.max()>=len(pts):raise ValueError(l)
 d=bpy.data.meshes.new(l);d.vertices.add(len(pts));d.vertices.foreach_set('co',f32(pts))
 d.loops.add(tri.size);d.loops.foreach_set('vertex_index',np.ascontiguousarray(tri,dtype='i').ravel())
 d.polygons.add(len(tri));d.polygons.foreach_set('loop_start',np.arange(0,tri.size,3,dtype='i'))
 d.update(calc_edges=True)
 if not line and g['uv']:
  st=array(g['uv'],2).copy()
  if not m['flip']:st[:,1]=1.-st[:,1]
  u=d.uv_layers.new(name='仪器纹理');u.data.foreach_set('uv',f32(st[tri.ravel()]))
 if not line and g.get('normals'):
  norms=xyz(array(g['normals']))
  if adjustment:norms=norms@np.linalg.inv(align[:3,:3])
  length=np.linalg.norm(norms,axis=1)
  norms=norms/np.maximum(length,1.e-15)[:,None]
  norms[~np.isfinite(norms)]=0
  d.polygons.foreach_set('use_smooth',np.ones(len(tri),'?'))
  d.normals_split_custom_set_from_vertices(norms.tolist())
 elif line:d.polygons.foreach_set('use_smooth',np.ones(len(tri),'?'))
 vcol=array(g['color']) if not line and g.get('color') else np.ones(3)
 if m['style']=='地表':
  s=m['special'];sun=np.array(s['solar'])
  val=np.clip(((vec@sun/np.maximum(np.linalg.norm(vec,axis=1),1.e-7))+.051)/.102,0.,1.)
  illumination=1.-s['shade']*.893*(1.-val*val*(3-2*val))
  set_colour(d,'Daylight',illumination[:,None]*np.array([.89,.985,1.]))
  vcol=np.array([.107,.423,.691])
 set_colour(d,'Pigment',vcol if m['vertex'] else np.array(m['tint'])*vcol)
 d.update()
 if not adjustment:shapes[token]=d
 return d
def build(sc,record,dest):
 global paints,images,shapes
 keyname=record['id']
 view=axis(record['view']).normalized();up=axis(record['up']).normalized()
 right=up.cross(view).normalized()
 cam=bpy.data.cameras.new('正交 · '+keyname)
 camera=bpy.data.objects.new('课堂 · '+keyname,cam)
 camera.rotation_euler=Matrix([right,up,view]).transposed().to_euler()
 sc.collection.objects.link(camera);sc.camera=camera
 sc.render.resolution_x=1600;sc.render.resolution_y=1250
 sub=record['subject']
 sc['课堂装配']=record['title'];sc['编号']=keyname;sc['分类']=record['level']+' · '+record['group']
 coll=bpy.data.collections.new(record['title']);sc.collection.children.link(coll)
 groups={}
 def group(name):
  if name not in groups:
   el=bpy.data.collections.new(name+' · '+keyname);coll.children.link(el);groups[name]=el
  return groups[name]
 mats=record['paint'];geos=record['geometry']
 imgs=[packed_image(payload,keyname+'-'+str(i+1)) for i,payload in enumerate(record['textures'])]
 signatures=[key(json.dumps(g).encode()) for g in geos]
 for i,obj in enumerate(record['items']):
  g=geos[obj['g']];m=mats[obj['m']]
  tag=obj.get('label')or m['style'] or titles.get(g['label'],g['label'])or'构件'
  if keyname in ('cellMap','waterCell')and tag.startswith('pPart') and tag[-1].isdigit():tag=cellNames[int(tag[-1])]+' · '+tag
  im=imgs[m['texture']] if m['texture'] is not None else None
  T=basis(obj['matrix']);pose=Matrix.LocRotScale(*T.decompose())
  extra=np.asarray(pose.inverted_safe()@T)
  if np.abs(extra-np.eye(4)).max()<.00001:extra=None
  token=(signatures[obj['g']],m['vertex'],m['flip'],tuple(m['tint'])if not m['vertex']else None,json.dumps(m.get('special')))
  d=data_mesh(g,m,tag,token,extra)
  if d is None:continue
  mode='仪表与标记' if im is not None and m['basic'] else '引导线' if g['line']!='mesh' else '透明部件' if m['alpha']<.999 else '结构与装配'
  mat=enamel(tag,m,im,mode)
  if not len(d.materials):d.materials.append(mat)
  o=bpy.data.objects.new(tag,d)
  if d.materials[0]!=mat:o.material_slots[0].link='OBJECT';o.material_slots[0].material=mat
  group(mode).objects.link(o);o.matrix_world=pose
  if m['basic'] and (im or m['alpha']<.5) or m['alpha']<.7:o.visible_shadow=False
  o['名称']=tag;o['装配序号']=i+1
  if obj.get('set'):o['组件']=obj['set']
 bpy.context.view_layer.update()
 info=shape(sc,dest);info['lesson']=keyname
 sc.cycles.transparent_max_bounces=48
 sc['课堂材质']='课堂初始状态。操作提示、浮动标签、逐帧光影与交互反馈由课堂程序生成。'

 return info
def compile_subject(k):
 global images,paints,shapes
 images={};shapes={};paints={}
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.context.preferences.filepaths.save_version=0
 bpy.data.use_autopack=False
 directory=inputs/k
 ids=json.loads((directory/'index.json').read_text())
 if os.getenv('PICK'):ids=[i for i in ids if i in os.environ['PICK'].split()]
 stats={}
 out=dest/'sets'/(targets[k]+'.blend');out.parent.mkdir(exist_ok=True,parents=True)
 for i,id in enumerate(ids):
  data=json.loads(gzip.decompress((directory/(id+'.json.gz')).read_bytes()))
  assert data['subject']==k and data['id']==id and not data.get('warnings'),(id,data.get('warnings'))
  sc=bpy.context.scene if i==0 else bpy.data.scenes.new(id)
  if i==0:first=sc
  sc.name='%02d · %s · %s'%(i+1,id,data['title'])
  bpy.context.window.scene=sc
  stats[sc.name]=build(sc,data,out)
  print('BUILD',k,i+1,sc.name,stats[sc.name]['faces'],flush=True)
 if stats:
  openview(first,stats)
  note=bpy.data.texts['00 · 模型与镜头']
  note.write('\n\n这是模块化教具的完整装配示例。相同器材可能共用网格。单独变更一处形状时，请先按物体数据的用户数按钮建立独立副本。')
  assert 'FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
 return stats
catalog=dest/'camera-index.json'
report=json.loads(catalog.read_text()) if catalog.is_file() else {}
for k in (args[1:]or list(targets)):
 entries=compile_subject(k)
 if entries:
  report['sets/'+targets[k]+'.blend']=entries
  catalog.write_text(json.dumps(report,ensure_ascii=False,indent=1))
print('DONE',len(report),sum(map(len,report.values())))


"""Editable lettering on the English scenes. Local geometry only, using Blender's
built-in typeface. Banner locations are shared with the listening activity."""
from pathlib import Path as P
import math,bpy,json,numpy as np
from .positioning import signal
directory=P(__file__).resolve().parents[1]/'human'
places=json.loads((directory/'locations.json').read_text())
def swatch(h):
 v=[int(h[i:i+2],16)/255. for i in (1,3,5)]
 return tuple((x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4)for x in v)+(1.,)
def enamel(code,name,glow=False):
 name=name+code
 mat=bpy.data.materials.get(name)
 if mat is not None:return mat
 mat=bpy.data.materials.new(name);mat.use_nodes=True
 shader=signal(mat,'BSDF_PRINCIPLED')
 mat.diffuse_color=swatch(code)
 shader.inputs['Base Color'].default_value=mat.diffuse_color
 shader.inputs['Metallic'].default_value=.067
 shader.inputs['Roughness'].default_value=.39
 shader.inputs['Emission Color'].default_value=mat.diffuse_color
 shader.inputs['Emission Strength'].default_value=.621 if glow else .122
 return mat
def plate(container,record):
 x,z,depth,w,h,body,*extras=record
 bg,fg,angle,dest=[*extras,*['#236051','#fff1c8',0,0][len(extras):]]
 body=body.strip()
 name='标牌 · '+body
 verts=[];faces=[];ids=[]
 def ring(half_a,half_b,rad,d):
  for i in range(4):
   x=(1 if i in (0,3) else -1)*(half_a-rad)
   z=(1 if i in (0,1) else -1)*(half_b-rad)
   for j in range(7):
    a=(i+j/6)*math.pi*.5
    verts.append((x+rad*math.cos(a),d,z+rad*math.sin(a)))
 # The raised brass inner edge and the enamel panel share welded corners.
 edge=min(.014*w,.060*h)
 for inset,d in [(0,.012),(0,.0),(.26*edge,-.002),(.53*edge,-.004),(.73*edge,-.003),(edge,-.002)]:
  ring(.5*w-inset,.5*h-inset,.134*h-inset,d)
 n=28;faces.append(tuple(reversed(range(n))));ids.append(0)
 for j in range(5):
  for i in range(n):
   a=j*n+i;b=j*n+(i+1)%n
   faces.append((a,b,b+n,a+n));ids.append(int(j in (2,3)))
 faces.append(tuple(range(5*n,6*n)));ids.append(0)
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
 mesh.materials.append(enamel(bg,'牌面 '));mesh.materials.append(enamel(fg,'描边 '))
 mesh.polygons.foreach_set('material_index',np.asarray(ids,dtype='i'))
 pig=mesh.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='POINT')
 pig.data.foreach_set('color',np.tile(np.asarray(swatch(bg),'f'),len(verts)))
 mesh.color_attributes.active_color=pig
 obj=bpy.data.objects.new(name,mesh);container.objects.link(obj)
 obj.location=x,-depth,z;obj.rotation_euler.z=angle
 obj['对应台词']=int(dest)+1;obj['标识']=body
 text=bpy.data.curves.new(body,'FONT')
 text.body=body.replace('›','>').replace('‹','<').replace('↑','^').replace('•','·').replace('½','1/2')
 text.size=1;text.extrude=.008;text.bevel_depth=.004;text.bevel_resolution=2;text.resolution_u=7
 text.align_x='CENTER';text.align_y='CENTER';text.offset=.009
 text.materials.append(enamel(fg,'字面 ',True))
 ob=bpy.data.objects.new('文字 · '+body,text)
 container.objects.link(ob);ob.parent=obj;ob.rotation_euler.x=math.pi*.5
 bpy.context.view_layer.update()
 bbox=np.array([tuple(v)for v in ob.bound_box]);dim=np.ptp(bbox,axis=0)
 scale=min(h*.51/dim[1],w*.875/dim[0])
 delta=.5*scale*(bbox.min(axis=0)+bbox.max(axis=0))
 ob.scale=(scale,)*3;ob.location=(-delta[0],-.008,-delta[1])
 ob['原标识']=body
 return ob
def place_signs(sc):
 key=list(places)[int(sc.name[:2])-1]
 rec=places[key]
 assert any(ob.name.startswith(key+'_')for ob in sc.objects),(key,sc.name)
 if '片场编号'in sc:return
 sc['片场编号']=key
 if not rec['signs']:return
 coll=bpy.data.collections.new('英语标识 · '+key);sc.collection.children.link(coll)
 for row in rec['signs']:plate(coll,row)
 sc['英文标识数']=len(rec['signs'])
 for ob in sc.objects:
  if ob.name.startswith(key+'_cue3_listening'):
   ob.hide_render=True;ob.hide_set(True)
 bpy.context.view_layer.update()


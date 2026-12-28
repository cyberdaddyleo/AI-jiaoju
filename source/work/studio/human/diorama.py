"""Parts shared by the editable English / Chinese dioramas (Z up, front toward -Y)."""
import sys,os,json,math
from pathlib import Path
import bpy, numpy as np
import atelier as A
from atelier import *
from math import atan2,tau,exp
from mathutils import Vector,Matrix
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
subset=set(a for a in args if a[0:1]!='-')
ocean='50b2c4'; deep='1a4964'; jade='108378'; linen='f6edcf'; vivid='ed6440'; ice='cdf0ee'
bronze='ba773c'; pineGreen='2b7051';leaf='79ad43'; honey='e6a43e'; red='c44227';dark='1a3449';black='203344'
colors=[jade,blue,red,gold,'dfe8da',moss,'e58041','b7d7d5','243f57']
materials={}
def matColor(name):
 if name not in materials:
  material=bpy.data.materials.new(name);material.use_nodes=True
  nodes=material.node_tree.nodes;bsdf=nodes.get('Principled BSDF')
  col=nodes.new('ShaderNodeVertexColor');col.layer_name='Pigment';col.location=(-540,225)
  material.node_tree.links.new(col.outputs['Color'],bsdf.inputs['Base Color'])
  bsdf.inputs['Roughness'].default_value=.468
  bsdf.inputs['Specular IOR Level'].default_value=.32
  materials[name]=material
 return materials[name]
import ctypes
def bake_ao(pos,nor,idx,samples=48):
 p=np.concatenate(pos,axis=0).astype('f');n=np.concatenate(nor,axis=0).astype('f')
 hi=p.max(axis=0);lo=p.min(axis=0);sz=np.linalg.norm(hi-lo)
 assert np.isfinite(p).all() and np.isfinite(n).all() and sz>0
 p=np.ascontiguousarray((p-(lo+hi)*.5)*(6.05/sz),'f')
 iv=np.ascontiguousarray(np.concatenate(idx),np.int32)
 count=len(n);occl=np.zeros(count,'f')
 assert iv.min()>=0 and iv.max()<count
 if os.environ.get('ATLAS_AO'):
  lib=ctypes.CDLL(os.environ['ATLAS_AO']);fn=lib.sky
  fn.argtypes=[ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int]
  fn.restype=None;fn(count,p.ctypes.data,n.ctypes.data,len(iv)//3,iv.ctypes.data,occl.ctypes.data,samples)
 else:occl.fill(.95)
 return occl,lo,hi
def color_light(parts,samples=40):
 """Bake contact shadows in global coordinates before parenting figure armatures.
 A 4-channel sRGB vertex colour is retained in the editable Blender scenes."""
 if not os.environ.get('ATLAS_AO'):return
 pts=[];nor=[];faces=[];count=0
 for ob in parts.values():
  d=ob.data;d.calc_loop_triangles()
  pos=np.empty(3*len(d.vertices),'f');n=np.empty_like(pos);f=np.empty(3*len(d.loop_triangles),np.int32)
  d.vertices.foreach_get('co',pos);d.vertices.foreach_get('normal',n);d.loop_triangles.foreach_get('vertices',f)
  pts.append(pos.reshape(-1,3));nor.append(n.reshape(-1,3));faces.append(f+count)
  count+=len(d.vertices)
 ao,lo,hi=bake_ao(pts,nor,faces,int(os.environ.get('SAMPLES',samples)))
 base=0
 for tag,ob in parts.items():
  d=ob.data
  col=d.color_attributes['Pigment']
  ids=np.empty(len(d.loops),np.int32);d.loops.foreach_get('vertex_index',ids)
  lum=ao[ids+base,None]
  rgba=np.empty((len(ids),4),'f');col.data.foreach_get('color_srgb',rgba.ravel())
  intensity=.121 if tag=='porcelain' else .34 if tag.endswith(('eyes','voice','smile')) else .88 if tag not in ['floor','wall','sky','water'] else .57
  # A restrained cool bounce in the shade keeps lacquered colours distinct.
  falloff=np.round((1-(1-lum)*intensity)**.58*48.)/48.
  rgba[:,:3]*=np.clip(falloff+np.array([.003,.006,.024])*(1-lum),.28,1.)
  col.data.foreach_set('color_srgb',rgba.ravel());d.update()
  base+=len(d.vertices)
def bake(joints=None,isolated=False):
 """One indexed mesh per semantic part, with a shared vertex-colour material."""
 for ob in list(bpy.context.selected_objects):ob.select_set(False)
 nm=A.collection.name
 parts={}
 for tag,(v,f,p,s) in A.buffers.items():
  if not f:continue
  # Leaves, pennants and roof strips intentionally have two coloured faces.
  # Blender requires each side to have its own vertex loop (opposite winding
  # alone counts as a duplicate polygon in Mesh.validate).
  used=set()
  for i,polygon in enumerate(f):
   key=tuple(sorted(polygon))
   if key in used:
    f[i]=tuple(range(len(v),len(v)+len(polygon)))
    v.extend([v[j] for j in polygon])
   used.add(key)
  mesh=bpy.data.meshes.new(nm+'_'+tag);mesh.from_pydata(v,[],f);mesh.update()
  mesh.materials.append(matColor('釉彩 · Pigment'))
  mesh.polygons.foreach_set('use_smooth',np.array(s,dtype=np.bool_))
  col=mesh.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='CORNER')
  lut={c:[*(int(c[i:i+2],16)/255 for i in (0,2,4)),1.] for c in set(p)}
  rgba=np.repeat(np.array([lut[c] for c in p],dtype=np.float32),[len(i) for i in f],axis=0)
  col.data.foreach_set('color_srgb',rgba.ravel())
  mesh.color_attributes.active_color=col;mesh.update()
  ob=bpy.data.objects.new(mesh.name,mesh);A.collection.objects.link(ob);ob.select_set(True)
  parts[tag]=ob
 if isolated:
  # A kit is authored at several overlapping local origins. Bake its
  # sculptures independently to avoid shadows cast by unrelated objects.
  for key,ob in parts.items():color_light({key:ob},samples=60)
 else:color_light(parts)
 if joints:
  # Author in world coordinates, then give every moving part a physical
  # pivot and a local forward axis. Parent nodes precede their children.
  for tag,(position,yaw,parent) in joints.items():
   ob=parts[tag]
   transform=Matrix.Translation(Vector(position))@Matrix.Rotation(yaw,4,'Z')
   ob.data.transform(transform.inverted())
   if parent:
    ob.parent=parts[parent];ob.matrix_local=parts[parent].matrix_world.inverted()@transform
   else:ob.matrix_world=transform
   bpy.context.view_layer.update()
 if '--source-only' not in args:
  bpy.ops.export_scene.gltf(filepath=str(D/(nm+'.glb')),use_selection=True,export_format='GLB',export_cameras=False,export_lights=False,export_yup=True,export_animations=False,export_vertex_color='ACTIVE')
 print('DIORAMA',nm,len(A.buffers),sum(len(g[0]) for g in A.buffers.values()))
def publish(series,names,layout,sceneFile,meta,readme,source):
 if '--source-only' not in args:
  file=D/meta
  entries={} if not subset or not file.exists() else json.loads(file.read_text())
  entries.update(layout)
  file.write_text(json.dumps(entries,ensure_ascii=False,indent=1))
 if subset or '--export-only' in args:return
 rig=bpy.data.collections.new('影棚 · 三点布光')
 for title,xyz,watts,scale,tint in [('日光',(-5,-5,8),875,5,(1.,.94,.83)),('补光',(5,-2,5),345,5,(.84,.94,1)),('天光',(0,6,7),650,4,(.76,.91,1.))]:
  lt=bpy.data.lights.new(title,'AREA');lt.energy=watts;lt.size=scale;lt.shape='DISK';lt.color=tint
  ob=bpy.data.objects.new(title,lt);ob.location=xyz;ob.rotation_euler=(Vector((0,0,1))-Vector(xyz)).to_track_quat('-Z','Y').to_euler();rig.objects.link(ob)
 world=bpy.data.worlds.new('浅色影棚');world.color=(.74,.84,.96)
 for ob in list(bpy.context.selected_objects):ob.select_set(False)
 for i,col in enumerate(list(scene.collection.children)):
  k=col.name;S=scene if i==0 else bpy.data.scenes.new(k);S.name=f'{i+1:02d} · '+names[k]
  if i:scene.collection.children.unlink(col);S.collection.children.link(col)
  S.collection.children.link(rig);S.world=world
  data=bpy.data.cameras.new(S.name);data.type='ORTHO';data.ortho_scale=10.35
  cam=bpy.data.objects.new('机位 · '+names[k],data)
  S.collection.objects.link(cam);S.camera=cam
  S.render.resolution_x=1600;S.render.resolution_y=1110;S.render.resolution_percentage=100
  x,z,y=layout[k]['view'];aim=Vector((x,-y,z))
  cam.location=Vector((0,0,layout[k].get('height',1.48)))+aim*12;cam.rotation_euler=(-aim).to_track_quat('-Z','Y').to_euler()
 bpy.data.texts.new('00 · '+series).write(readme)
 shared=Path(__file__).resolve().parent
 for src in dict.fromkeys([shared/'atelier.py',shared/'diorama.py',*([shared/'streets.py'] if Path(source).name in ['streets.py','shanshui.py','anthology.py'] else []),*([shared/'shanshui.py',shared.parent/'life'/'nature.py'] if Path(source).name=='anthology.py' else []),*([Path(source).parent/'nature.py'] if Path(source).name=='regions.py' else []),*([Path(source).parent/'workshop.py'] if Path(source).name in ['practicum.py','refinery.py'] else []),Path(source)]):
  bpy.data.texts.new(src.name).write(src.read_text())
 bpy.context.preferences.filepaths.save_version=0
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    view=area.spaces.active;view.overlay.show_overlays=False
    view.shading.color_type='VERTEX';view.shading.show_cavity=True;view.shading.cavity_type='WORLD'
    view.region_3d.view_rotation=scene.camera.rotation_euler.to_quaternion()
    view.region_3d.view_distance=12.3;view.region_3d.view_location=(0,0,layout[next(iter(layout))].get('height',1.54));view.region_3d.view_perspective='ORTHO'
 bpy.ops.wm.save_as_mainfile(filepath=str(D/sceneFile),compress=True)
def beam(a,b,w,d,c):
 """A straight timber with a rectangular cross section in any direction."""
 v=Vector(b)-Vector(a)
 if v.length<.00001:return
 u=v.cross(Vector((0,1,0))) if abs(v.normalized().y)<.98 else v.cross(Vector((1,0,0)))
 u.normalize();m=v.normalized().cross(u)
 ringmesh([[Vector(j)+u*x*w/2+m*y*d/2 for x,y in [(1,1),(-1,1),(-1,-1),(1,-1)]] for j in [a,b]],c)
def arc(x,y,z,w,h,t,c,angle=0,start=0,end=tau,n=28):
 pts=[(x+w*cos(a)*cos(angle),y+w*cos(a)*sin(angle),z+h*sin(a)) for a in np.linspace(start,end,n+1)]
 path(pts,t,c,7)
def disc(x,y,z,r,d,c,n=24):
 tube((x,y+d*.5,z),(x,y-d*.5,z),r,c,n=n)
def leafShape(p,q,w,c,j=0):
 a=Vector(p);b=Vector(q);d=b-a
 v=Vector((cos(j),sin(j),0))*w
 l=(a+b)*.5+d*.04
 top=l+Vector((0,0,w*.47))
 geo([a,l+v,b,l-v,top],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,4),(2,1,4),(3,2,4),(0,3,4)],c)
def bush(x,y,z,k,c='58a646',flowers=False):
 for i in range(7):
  a=i*2.4;u=x+cos(a)*.245*k;v=y+sin(a)*.177*k;h=z+k*R.uniform(.21,.36)
  ball(u,v,h,.233*k,.179*k,.245*k,[c,'77ad43','43956b','46924f'][i%4],8,5)
  if flowers:
   ball(u-.09*k,v-.096*k,h+.169*k,.056*k,.06*k,.059*k,[cream,'ffb058','f39a99'][i%3],7,4)
def tree(x,y,z,k,c=0):
 bark='865434';v=(x-.028*k,y+.04*k,z+1.566*k)
 tube((x,y,z),v,.138*k,bark,.065*k,9)
 palette=[['327b59','57953e','449353','77ac4a','9db549'],['cd602c','e98436','ba4422','eab93f','e89932'],['e66f86','f8a7a5','bf4864','fa888b','ffcfc2'],['225a52','459a79','237665','429561','72b263']][c]
 for j in range(7):
  a=j*2.4;t=.4 if j<5 else .12;h=1.51+.18*(j%3)+.41*(j>=5)
  u=x+t*k*cos(a);v=y+t*k*sin(a)
  tube((x,y,z+k*.759),(u,v,z+h*k),.058*k,bark,.024*k,7)
  ball(u,v,z+h*k,.449*k,.421*k,.572*k,palette[(j+1)%5],10,7)
  for i in [-1,1]:ball(u+i*.212*k,v-.245*k,z+(h+.287)*k,.186*k,.175*k,.21*k,palette[(j+3)%5],7,5)
def planter(x,y,z,k=1):
 cyl(x,y,z+.217*k,.238*k,.43*k,'bf622f',.327*k,18);cyl(x,y,z+.424*k,.347*k,.087*k,'f4ab5d',n=18)
 cyl(x,y,z+.474*k,.285*k,.033*k,'5e4936',n=17)
 for j in range(14):
  a=j*2.4;u=.45*k*cos(a);v=.45*k*sin(a);h=k*(1.05+j*.048)
  leafShape((x,y,z+.417*k),(x+u,y+v,z+h),k*.163,['4cac73','308866','739f41','226b5a'][j%4],a+pi/2)
def bunting(x1,x2,y,z,k):
 pts=[(x1+(x2-x1)*i/12,y,z-k*sin(i*pi/12)) for i in range(13)]
 path(pts,.017,'895f3b')
 for i in range(1,12):
  x,py,h=pts[i];geo([(x-.131,py,h),(x+.131,py,h),(x,py,h-.313)],[(0,1,2),(2,1,0)],[vivid,cream,jade,gold,rose][i%5])
def clock(x,y,z,k):
 disc(x,y,z,.385*k,.123*k,ink);disc(x,y-.07*k,z,.351*k,.027*k,'fff4d3');disc(x,y-.105*k,z,.037*k,.038*k,red)
 for i in range(12):
  a=i*pi/6;tube((x+.29*k*sin(a),y-.093*k,z+.29*k*cos(a)),(x+.32*k*sin(a),y-.093*k,z+.32*k*cos(a)),.012*k,ink,n=5)
 for t,a in [(.231,pi/2),(.16,-.963)]:tube((x,y-.118*k,z),(x+t*k*sin(a),y-.118*k,z+t*k*cos(a)),.018*k,ink,n=6)
def seat(x,y,z,k=1,c=wood):
 for i in [-1,1]:
  for j in [-1,1]:box(x+.73*i*k,y+j*.176*k,z+.236*k,.068*k,.082*k,.471*k,ink)
  box(x+.73*k*i,y+.215*k,z+.601*k,.074*k,.06*k,.774*k,ink)
 for j in [-1,0,1]:
  box(x,y+j*.2*k,z+.483*k,1.83*k,.173*k,.076*k,c,.023*k)
 for h in [.71,.907]:box(x,y+.207*k,z+h*k,1.84*k,.063*k,.159*k,c,.026*k)
def pots(x,y,z,k=1):
 cyl(x,y,z+.14*k,.14*k,.28*k,teal,.21*k,12)
 for j in range(7):
  u=x+(.13*k*cos(j*2.4));v=y+.127*k*sin(j*2.4);h=z+k*(.66+.062*(j%3));tube((x,y,z+.26*k),(u,v,h),.013*k,moss,n=6)
  ball(u,v,h,.102*k,.08*k,.123*k,[vivid,'fc967b',saff][j%3],8,5)
def crate(x,y,z,w,d,h,c=oak):
 box(x,y,z+h*.39,w-.067,d-.05,h*.38,walnut)
 for i in [-1,1]:
  for j in [-1,1]:box(x+(w-.082)/2*i,y+(d-.095)/2*j,z+h/2,.093,.1,h,c,.01)
 for i in range(3):
  for j in [-1,1]:
   box(x,y+d/2*j,z+h*(.16+i*.33),w,.046,h*.24,c,.013)
   box(x+w/2*j,y,z+h*(.16+i*.33),.05,d,h*.24,c,.013)
def floorPlate(mode='wood',c='207481',w=8,d=4.84):
 G('floor')
 box(0,0,-.251,w-.084,d-.092,.265,dark,.104)
 box(0,0,-.336,w-.073,d-.055,.062,'d89a52',.023)
 for i in [-1,1]:
  for j in [-1,1]:
   box((w/2-.42)*i,(d/2-.31)*j,-.393,.54,.357,.089,'193042',.041)
 box(0,0,-.155,w+.02,d+.018,.134,c,.05)
 box(0,0,-.084,w+.025,d+.026,.043,'ebc183',.014)
 box(0,0,-.045,w,d,.106,{'wood':oak,'stone':'ccb494','snow':'d0f2fa','grass':'6a9f58','sand':'e8c285','street':'a6b5b6','carpet':'8a493f'}.get(mode,'799a9c'),.038)
 if mode=='wood':
  for j in range(14):
   y=-d/2+d/28+j*d/14
   box(0,y,.018,w-.036,d/14-.008,.024,['dead73','e6b47b','e7bc8b','dcaa71'][j%4])
   for i in range(4):
    x=-w/2+(.35+1.93*i+(j*3%7)*.246)
    if x<w/2:box(x,y,.031,.012,d/14-.01,.006,'b78961')
   box(0,y-.086,.031,w-.22,.008,.003,'ecbf8f')
   for i in range(3):
    a=(i-1)*2.33+.56*sin(i+j)
    box(a,y+.076,.031,1.234+cos(j*3.1+i)*.98,.009,.003,'ce985f')
   for u in [-3.87,3.87]:
    cyl(u,y-.04,.032,.015,.008,'93633e',n=7)
 elif mode in ['stone','street']:
  for i in range(12):
   for j in range(7):
    box(-w/2+w/24+w/12*i,-d/2+d/14+d/7*j,.017,w/12-.012,d/7-.012,.028,['e6dec6','dcdbcc','e6d8bc','dad8ca'][int(R.random()*4)])
 elif mode=='grass':
  for i in range(74):
   x=R.uniform(-w*.482,w*.482);y=R.uniform(-d*.47,d*.47)
   for t in [-1,0,1]:
    leafShape((x,y,.011),(x+t*.052,y-.022,.093+.028*cos(i)),.024,['a9c06f','57984f','8eb34a'][i%3])
 elif mode=='sand':
  for i in range(162):
   box(R.uniform(-3.9,3.9),R.uniform(-2.3,2.3),.008,.018+R.random()**2*.091,.028,.008,R.choice(['f7d290','c19459','ffe8b3']))
def desk(x,y,z,w,d,h,c=teal,top=oak):
 box(x,y,z+h*.48,w-.19,d-.116,h*.94,c,.054)
 box(x,y,z+h-.07,w,d,.17,top,.044)
 box(x,y,z+.076,w-.115,d-.07,.136,ink,.04)
 n=round(w/.163)
 for j in range(n):box(x+(j-(n-1)*.5)*.157,y-d*.5+.048,z+h*.51,.051,.049,h-.28,'195f58' if c==teal else dark,.011)
 box(x,y-d/2-.009,z+h-.139,w-.062,.025,.03,gold)
def counterTill(x,y,z,k):
 box(x,y,z+.118*k,.692*k,.457*k,.24*k,ink,.041)
 box(x,y+.05*k,z+.335*k,.52*k,.23*k,.232*k,dark,.037)
 box(x,y-.073*k,z+.343*k,.425*k,.017*k,.158*k,'95e0d7',.006)
 box(x,y-.212*k,z+.219*k,.55*k,.242*k,.069*k,black,.014)
 for i in range(6):
  for j in range(3):box(x+(i-2.5)*.081*k,y-(.173+.073*j)*k,z+.27*k,.061*k,.047*k,.04*k,saff if i>4 else 'e3ded0',.009)
def bag(x,y,z,k,c):
 box(x,y,z+.476*k,.724*k,.414*k,.942*k,c,.13*k)
 box(x,y-.211*k,z+.338*k,.56*k,.113*k,.352*k,c,.056*k)
 box(x,y-.272*k,z+.407*k,.52*k,.01*k,.024*k,cream)
 for i in [-1,1]:
  cyl(x+.202*k*i,y,z+1.092*k,.031*k,.329*k,ink)
  for j in [-1,1]:disc(x+.237*k*i,y+j*.142*k,z+.056*k,.082*k,.065*k,black,n=11)
 box(x,y,z+1.243*k,.486*k,.097*k,.077*k,ink,.027*k)
def paintStar(x,y,z,k,c):
 v=[(x,y,z)]+[(x+k*(.46 if i%2 else 1)*sin(i*pi/5),y,z+k*(.46 if i%2 else 1)*cos(i*pi/5))for i in range(10)]
 geo(v,[(0,1+i,1+(i+1)%10) for i in range(10)]+[(0,1+(i+1)%10,1+i) for i in range(10)],c)

# Physical teaching equipment. Blender 5.2 background authoring.
import bpy, os, math, sys
from mathutils import Vector
from math import pi, sin, cos
C=bpy.context
out=os.path.dirname(os.path.abspath(__file__))
def clear():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.context.preferences.filepaths.save_version=0
def paint(name,hex,rough=.35,metal=.08):
 col=[int(hex[i:i+2],16)/255 for i in (0,2,4)]
 col=[x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in col]+[1]
 m=bpy.data.materials.new(name);m.diffuse_color=col;m.use_nodes=True
 p=m.node_tree.nodes.get("Principled BSDF");p.inputs['Base Color'].default_value=col;p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 return m
def palette():
 global steel,dark,rubber,ivory,blue,orange,anod,brass,silver,cream,teal,black,lightB,lightO
 steel=paint('titanium','7e96ae',.27,.32);silver=paint('machined aluminum','c1d3dc',.23,.31)
 dark=paint('prussian','264265');rubber=paint('graphite','142945',.52)
 ivory=paint('powder coat','eef5f9',.27)
 blue=paint('cobalt','1473dd',.27,.12);orange=paint('copper enamel','f77824',.27,.12)
 anod=paint('barrel','193657',.23,.18);brass=paint('honey','eda34a',.38,.06)
 cream=paint('maple','ffcd78',.4,.04);teal=paint('ocean','16a4ab',.22);black=paint('ink','372613',.42,0)
 lightB=paint('glacier','6bc5ff',.3);lightO=paint('apricot','ffcb77',.24)
def pos(x,y,z):return (x,-z,y)
def obj(name,x=0,y=0,z=0,par=None):
 g=bpy.data.objects.new(name,None);C.collection.objects.link(g);g.location=pos(x,y,z);g.parent=par;g.empty_display_size=.08;return g
def end(o,m,par,bev=0,round=False):
 o.data.materials.append(m);o.parent=par
 if round:
  for f in o.data.polygons:f.use_smooth=len(f.vertices)<=4
 if bev:
  mod=o.modifiers.new('edge radii','BEVEL');mod.width=bev;mod.segments=2;mod.harden_normals=True
  mod2=o.modifiers.new('weighted','WEIGHTED_NORMAL');mod2.keep_sharp=True
 return o
def box(parent,p,dim,m,r=.022):
 bpy.ops.mesh.primitive_cube_add(size=1,location=pos(*p));o=C.object;o.scale=(dim[0],dim[2],dim[1]);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return end(o,m,parent,r)
def cyl(parent,p,R,H,m,r=.014,axis='y',n=22):
 bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=R,depth=H,location=pos(*p));o=C.object
 if axis=='z':o.rotation_euler.x=pi/2
 if axis=='x':o.rotation_euler.y=pi/2
 return end(o,m,parent,r,True)
def tor(parent,p,R,t,m,n=24,axis='z'):
 bpy.ops.mesh.primitive_torus_add(major_segments=n,minor_segments=8,major_radius=R,minor_radius=t,location=pos(*p));o=C.object
 if axis=='z':o.rotation_euler.x=pi/2
 return end(o,m,parent,0,True)
def ball(parent,p,R,m,n=24):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=n,ring_count=n//2,radius=R,location=pos(*p));return end(C.object,m,parent,0,True)
def text(parent,p,s,h,m):
 bpy.ops.object.text_add(location=pos(*p));o=C.object;o.rotation_euler.x=pi/2
 d=o.data;d.body=s;d.size=h;d.align_x='CENTER';d.align_y='CENTER';d.resolution_u=3;d.space_character=1.1
 bpy.ops.object.convert(target='MESH');return end(C.object,m,parent)
def pack(par):
 # Apply physical rounding and merge surfaces by material into a local mesh.
 bpy.ops.object.select_all(action='DESELECT')
 parts=[o for o in par.children if o.type=='MESH']
 if not parts:return
 for o in parts:o.select_set(True)
 C.view_layer.objects.active=parts[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join()
 C.object.name=par.name+'Surface'
def save(name):
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,name+'.blend'),compress=True)
 bpy.ops.export_scene.gltf(filepath=os.path.join(out,name+'.glb'),export_format='GLB',export_yup=True,export_texcoords=False,export_cameras=False,export_animations=False)
def lever():
 clear();palette()
 # rigid plinth and triangular metal stand
 stand=obj('Fulcrum')
 for x in [-.95,.95]:
  for z in [-.39,.39]:cyl(stand,(x,-2.47,z),.17,.12,rubber,.018,n=14)
 box(stand,(0,-2.35,0),(2.62,.21,1.26),dark,.085)
 box(stand,(0,-2.245,0),(2.57,.145,1.2),silver,.064)
 box(stand,(0,-2.161,0),(1.45,.082,.86),anod,.036)
 for x in [-1.04,1.04]:
  for z in [-.38,.38]:
   cyl(stand,(x,-2.167,z),.073,.023,steel,.003,n=12)
   cyl(stand,(x,-2.15,z),.038,.024,rubber,.002,n=6)
 # trapezoid milled stand with thickened heel
 def prism(y0,y1,w0,w1,z,d,m,r):
  v=[pos(x*w,y,zz) for zz in [z+d/2,z-d/2] for (w,y,x) in [(w0,y0,-1),(w0,y0,1),(w1,y1,1),(w1,y1,-1)]]
  f=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
  mesh=bpy.data.meshes.new('upright');mesh.from_pydata(v,[],f);mesh.update();o=bpy.data.objects.new('upright',mesh);C.collection.objects.link(o);end(o,m,stand,r)
 prism(-2.14,.085,.47,.146,-.28,.32,dark,.052)
 prism(-2.055,-.27,.334,.093,-.1,.045,steel,.022)
 prism(-2.055,-.43,.261,.059,-.077,.025,anod,.012)
 box(stand,(0,-2.09,-.16),(1.21,.16,.65),dark,.042)
 cyl(stand,(0,.03,-.288),.208,.34,dark,.023,'z',28)
 cyl(stand,(0,0,0),.111,.678,steel,.018,'z',28)
 cyl(stand,(0,0,.135),.193,.09,anod,.018,'z',30)
 cyl(stand,(0,0,.20),.144,.07,silver,.014,'z',28)
 cyl(stand,(0,0,.247),.079,.038,dark,.006,'z',6)
 cyl(stand,(0,0,.277),.038,.037,steel,.006,'z',10)
 pack(stand)
 bar=obj("Beam")
 box(bar,(0,0,0),(8.33,.42,.21),brass,.047)
 box(bar,(0,.025,.107),(8.29,.32,.015),cream,.006)
 for s in [-1,1]:
  box(bar,(4.14*s,0,0),(.14,.444,.233),dark,.03)
  box(bar,(3.995*s,0,.014),(.029,.424,.213),rubber,.003)
  for j in range(1,51):
   x=s*.078*j;h=.135 if j%10==0 else (.102 if j%5==0 else .056)
   box(bar,(x,.177-h/2,.119),(.021 if j%5==0 else .012,h,.01),black,0)
   if j%10==0:text(bar,(x,-.03,.12),str(j),.143,black)
   if j%5==0:cyl(bar,(x,-.125,.124),.028,.012,black,0,'z',10)
 pack(bar)
 for i,(tag,m,c,dist,n) in enumerate([('Left',blue,lightB,-2.34,2),('Right',orange,lightO,1.56,3)]):
  hook=obj(tag+'Hook',dist)
  box(hook,(0,0,0),(.092,.468,.25),steel,.014)
  cyl(hook,(0,-.115,.148),.054,.045,dark,.008,'z',18)
  tor(hook,(0,-.285,.04),.086,.02,steel,24)
  cyl(hook,(0,-.454,.04),.023,.20,rubber,.005,n=16)
  cyl(hook,(0,-.54,.04),.058,.095,silver,.009,n=20)
  pack(hook)
  weight=obj(tag+'Weight',0,-.748,.04,hook)
  cyl(weight,(0,0,0),.285,.312,m,.038,n=24)
  cyl(weight,(0,.136,0),.291,.024,c,.008,n=24)
  cyl(weight,(0,-.141,0),.274,.023,anod,.006,n=24)
  cyl(weight,(0,.166,0),.119,.039,steel,.01,n=24)
  text(weight,(0,.004,.287),'1 N',.159,ivory)
  pack(weight)
  for j in range(1,n):
   copy=weight.copy();C.collection.objects.link(copy);copy.location.z-=.344*j
   for o in weight.children:
    ch=o.copy();C.collection.objects.link(ch);ch.parent=copy
 save('balance')
def atom():
 clear();palette()
 red=paint('proton','ef5640',.24);slate=paint('neutron','a4bad6',.34);cobalt=paint('electron','115de4',.19)
 for tag,mat,r in [('Proton',red,.213),('Neutron',slate,.21),('Electron',cobalt,.136)]:
  g=obj(tag);ball(g,(0,0,0),r,mat,28)
  if tag=='Electron':tor(g,(0,0,0),r*.96,.009,lightB,28,'y')
  pack(g)
 for i in range(1,3):
  g=obj('Ring'+str(i));tor(g,(0,0,0),i*.89+.67,.018,steel,116);pack(g)
  for j in range(2 if i==1 else 6):
   src=bpy.data.objects['Electron']
   r=i*.89+.67;a=2*pi*j/(2 if i==1 else 6)+.17
   copy=src.copy();C.collection.objects.link(copy);copy.location=pos(r*cos(a),r*sin(a),0)
   for o in src.children:
    ch=o.copy();C.collection.objects.link(ch);ch.parent=copy
 for j in range(16):
  src=bpy.data.objects[['Proton','Neutron'][j%2]];copy=src.copy();C.collection.objects.link(copy);u=(j+.5)/8-1;r=math.sqrt(1-u*u)*.49;copy.location=pos(r*cos(j*2.39996),.49*u,r*sin(j*2.39996))
  for o in src.children:
   ch=o.copy();C.collection.objects.link(ch);ch.parent=copy
 for tag in ('Proton','Neutron','Electron'):
  src=bpy.data.objects[tag];first=bpy.data.objects[tag+'.001'];src.location=first.location.copy()
  for o in list(first.children):bpy.data.objects.remove(o,do_unlink=True)
  bpy.data.objects.remove(first,do_unlink=True)
 save('orbit')
lever()
atom()


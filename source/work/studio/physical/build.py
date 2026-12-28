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
  mod=o.modifiers.new('edge radii','BEVEL');mod.width=bev;mod.segments=3;mod.harden_normals=True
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
 d=o.data;d.body=s;d.size=h;d.align_x='CENTER';d.align_y='CENTER';d.resolution_u=6;d.space_character=1.025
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
 sys.path.insert(0,os.path.join(out,'..','edition'))
 from occlude import bake_assembly
 bake_assembly(C.scene.objects,contrast=.59,samples=55)
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,name+'.blend'),compress=True)
 bpy.ops.export_scene.gltf(filepath=os.path.join(out,name+'.glb'),export_format='GLB',export_vertex_color='ACTIVE',export_yup=True,export_texcoords=False,export_cameras=False,export_animations=False)
def lever():
 clear();palette()
 # Precision demonstration balance. All dimensions in slider units are
 # aligned with the classroom ray-caster, 1 cm = 0.078.
 stand=obj('Fulcrum')
 warm=paint('brushed brass','de9631',.28,.439)
 tangerine=paint('signal red','ec4739',.221)
 bright=paint('rim light','f8fbff',.184,.147)
 slate=paint('steel blue','3e6392',.257,.404)
 for i in [-1,1]:
  for j in [-1,1]:
   x,z=i*1.123,j*.523
   cyl(stand,(x,-2.953,z),.154,.136,rubber,.016,n=26)
   cyl(stand,(x,-2.905,z),.168,.062,steel,.012,n=26)
   cyl(stand,(x,-2.873,z),.146,.063,dark,.013,n=26)
 box(stand,(0,-2.821,0),(2.86,.181,1.459),anod,.088)
 box(stand,(0,-2.755,0),(2.903,.123,1.491),slate,.056)
 box(stand,(0,-2.716,0),(2.915,.042,1.502),silver,.019)
 box(stand,(0,-2.645,0),(2.897,.125,1.487),ivory,.056)
 box(stand,(0,-2.557,-.126),(1.623,.161,.832),silver,.043)
 box(stand,(0,-2.486,-.137),(1.551,.097,.746),anod,.029)
 for i in [-1,1]:
  for j in [-1,1]:
   x,z=i*1.186,j*.495
   cyl(stand,(x,-2.580,z),.104,.037,steel,.008,n=22)
   cyl(stand,(x,-2.556,z),.067,.033,anod,.005,n=6)
   box(stand,(x,-2.537,z),(.082,.009,.014),silver,.002)
  for k in range(5):box(stand,(i*(.711+k*.118),-2.813,.741),(.061,.044,.018),steel,.004)
 # The two struts and the open web leave the needle legible at every angle.
 def truss(a,b,z,w,d,col,r):
  dx=b[0]-a[0];dy=b[1]-a[1]
  o=box(stand,((a[0]+b[0])*.5,(a[1]+b[1])*.5,z),(w,math.hypot(dx,dy),d),col,r)
  o.rotation_euler.y=math.atan2(dx,dy)
 for s in [-1,1]:
  a,b=(s*.367,-2.481),(s*.086,-.039)
  truss(a,b,-.195,.225,.377,dark,.054)
  truss(a,b,.006,.102,.044,steel,.018)
  truss(a,b,.034,.036,.016,silver,.006)
  box(stand,(s*.367,-2.401,-.19),(.229,.208,.514),slate,.039)
  cyl(stand,(s*.367,-2.394,.078),.073,.047,silver,.009,'z')
  cyl(stand,(s*.367,-2.394,.099),.038,.022,anod,.003,'z',8)
 box(stand,(0,-1.699,-.224),(.976,.146,.171),steel,.029)
 box(stand,(0,-1.417,-.012),(.952,.461,.252),anod,.063)
 box(stand,(0,-1.416,.124),(.858,.382,.072),silver,.027)
 box(stand,(0,-1.418,.164),(.793,.331,.05),bright,.021)
 for j in range(-8,9):
  x=j*.042;h=.154 if j%4==0 else .102 if j%2==0 else .064
  o=box(stand,(x,-1.544+x*x*.347+h*.5,.196),(.016 if j%4==0 else .009,h,.01),tangerine if j==0 else dark,.002)
  o.rotation_euler.y=-x*.57
 text(stand,(0,-1.292,.198),'0',.118,anod)
 # Transverse levelling vial and machined flange.
 box(stand,(0,-2.579,.526),(.94,.106,.223),dark,.043)
 cyl(stand,(0,-2.513,.545),.072,.66,teal,.022,'x',24)
 for i in [-1,1]:
  cyl(stand,(i*.362,-2.508,.542),.106,.124,silver,.019,'x',24)
  cyl(stand,(i*.328,-2.507,.542),.113,.027,steel,.005,'x',24)
  cyl(stand,(i*.113,-2.513,.545),.075,.021,anod,.001,'x',22)
 cyl(stand,(0,-2.503,.557),.072,.153,ivory,.035,'x',28)
 cyl(stand,(0,0,-.287),.243,.235,steel,.025,'z',40)
 cyl(stand,(0,0,.017),.134,.758,dark,.021,'z',36)
 for z,r,d,col in [(.21,.221,.105,anod),(.267,.195,.036,silver),(.302,.164,.05,slate),(.333,.096,.04,warm),(.365,.07,.033,anod)]:
  cyl(stand,(0,0,z),r,d,col,.009,'z',6 if r<.077 else 40)
 tor(stand,(0,0,.298),.158,.013,bright,48)
 for j in range(10):
  a=2*pi*j/10
  cyl(stand,(.123*cos(a),.123*sin(a),.33),.011,.012,rubber,.002,'z',10)
 # Twin adjustment pads, etched calibration witness marks and a bearing cap.
 for i in [-1,1]:
  for j in range(3):
   box(stand,(i*(.794+.094*j),-2.57,.625),(.053,.024,.142),anod,.009)
  cyl(stand,(i*.342,-1.404,.21),.031,.027,silver,.005,'z',18)
  box(stand,(i*.342,-1.404,.226),(.033,.007,.007),rubber,.002)
  box(stand,(i*.304,-2.148,.058),(.035,.188,.014),warm,.004)
  for j in range(4):
   box(stand,(i*(.212+.012*j),-.904-.097*j,.044),(.071,.022,.016),anod,.004)
 tor(stand,(0,0,.349),.088,.007,cream,44)
 cyl(stand,(0,0,.392),.048,.02,dark,.005,'z',36)
 box(stand,(0,0,.402),(.072,.012,.009),rubber,.003)
 pack(stand)
 bar=obj("Beam")
 # This pointer rotates with Beam, independently from the fixed dial above.
 box(bar,(0,-.718,.233),(.043,1.093,.038),slate,.013)
 box(bar,(0,-1.282,.243),(.033,.283,.027),tangerine,.006)
 box(bar,(0,-.337,.227),(.09,.193,.063),silver,.015)
 box(bar,(0,-.336,.268),(.054,.071,.028),dark,.007)

 box(bar,(0,0,0),(8.33,.42,.21),brass,.047)
 box(bar,(0,.025,.107),(8.29,.32,.015),cream,.006)
 box(bar,(0,.199,.073),(8.138,.038,.069),silver,.012)
 box(bar,(0,.193,.119),(8.148,.013,.016),ivory,.003)
 for s in [-1,1]:
  box(bar,(2.022*s,-.163,.124),(3.802,.022,.013),blue if s<0 else orange,.005)
  for i in range(10):
   x=(.391+i*.39)*s
   cyl(bar,(x,-.102,.131),.027,.017,warm,.002,'z',16)
 box(bar,(0,-.171,.107),(8.29,.019,.023),brass,.004)
 box(bar,(0,-.184,.117),(8.19,.005,.008),cream,.002)
 for s in [-1,1]:
  cyl(bar,(4.237*s,0,.0),.055,.151,silver,.005,'x',32)
  cyl(bar,(4.289*s,0,.0),.122,.092,steel,.009,'x',36)
  for offset in [-.042,0,.042]:cyl(bar,((4.289+offset)*s,0,0),.126,.009,anod,.003,'x',36)
  for j in [-1,1]:
   cyl(bar,(s*4.142,.146*j,.12),.026,.012,silver,.002,'z',20)
   cyl(bar,(s*4.142,.146*j,.128),.011,.007,rubber,.001,'z',6)
 for s in [-1,1]:
  box(bar,(4.14*s,0,0),(.14,.444,.233),dark,.03)
  box(bar,(3.995*s,0,.014),(.029,.424,.213),rubber,.003)
  for j in range(1,51):
   x=s*.078*j;h=.135 if j%10==0 else (.102 if j%5==0 else .056)
   box(bar,(x,.177-h/2,.119),(.021 if j%5==0 else .012,h,.01),black,0)
   if j%10==0:text(bar,(x,-.03,.12),str(j),.151,black)
   if j%5==0:cyl(bar,(x,-.125,.124),.028,.012,black,0,'z',10)
 pack(bar)
 for i,(tag,m,c,dist,n) in enumerate([('Left',blue,lightB,-2.34,2),('Right',orange,lightO,1.56,3)]):
  hook=obj(tag+'Hook',dist)
  box(hook,(0,0,0),(.097,.466,.252),silver,.018)
  box(hook,(0,.222,0),(.131,.074,.313),anod,.02)
  box(hook,(0,.069,.147),(.064,.251,.044),m,.016)
  cyl(hook,(0,.215,0),.069,.079,c,.011,n=22)
  cyl(hook,(0,-.115,.148),.054,.045,dark,.008,'z',18)
  tor(hook,(0,-.285,.04),.086,.02,steel,24)
  cyl(hook,(0,-.454,.04),.023,.20,rubber,.005,n=16)
  cyl(hook,(0,-.54,.04),.058,.095,silver,.009,n=20)
  tor(hook,(0,-.286,.04),.071,.008,silver,24)
  cyl(hook,(0,-.115,.175),.034,.011,silver,.003,'z',24)
  box(hook,(0,-.115,.182),(.039,.01,.006),rubber,.002)
  box(hook,(0,.125,.132),(.012,.177,.026),silver,.003)
  cyl(hook,(0,-.547,.04),.071,.019,anod,.005,n=24)
  pack(hook)
  weight=obj(tag+'Weight',0,-.748,.04,hook)
  cyl(weight,(0,0,0),.285,.312,m,.038,n=48)
  cyl(weight,(0,.136,0),.291,.024,c,.008,n=48)
  cyl(weight,(0,-.141,0),.274,.023,anod,.006,n=24)
  cyl(weight,(0,.166,0),.119,.039,steel,.01,n=24)
  for b in [-.109,.106]:
   tor(weight,(0,b,0),.284,.005,c,48,'y')
  tor(weight,(0,.151,0),.248,.008,c,48,'y')
  for j in range(21):
   a=2*pi*j/21
   for y in [-.119,.119]:
    cyl(weight,(.284*cos(a),y,.284*sin(a)),.006,.042,c,0,n=6)
  box(weight,(0,.003,.267),(.352,.174,.068),m,.026)
  # Pencil-thin top and bottom inlay; retain a flat, undistorted text face.
  tor(weight,(0,.086,0),.285,.006,bright,64,'y')
  tor(weight,(0,-.086,0),.285,.005,steel,64,'y')
  text(weight,(0,.003,.304),'1 N',.174,ivory)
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
  g=obj(tag);ball(g,(0,0,0),r,mat,32)
  if tag=='Electron':tor(g,(0,0,0),r*.991,.006,lightB,48,'y')
  pack(g)
 for i in range(1,3):
  g=obj('Ring'+str(i));tor(g,(0,0,0),i*.89+.67,.017,steel,164);pack(g)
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
if '--legacy-orbit' in sys.argv:atom()


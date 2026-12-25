"""Seven orthographic classroom covers, rendered locally. Blender 5.2.
blender -b -t 5 --factory-startup -P art/gallery.py -- math phy
COVER_DIR, COVER_WIDTH, COVER_SAMPLES are optional proofing overrides.
No fonts or textures from the operating system are used.
"""
import os,sys,math,random
from pathlib import Path
import bpy,bmesh
from math import sin,cos,pi,tau,sqrt,atan2,asin,exp,radians as rad
from mathutils import Vector as V, Matrix as M, Euler
D=Path(__file__).resolve().parent
OUT=Path(os.getenv('COVER_DIR',str(D/'covers')))
OUT.mkdir(exist_ok=True,parents=True)
SAMPLES=int(os.environ.get('COVER_SAMPLES',60))
WIDTH=int(os.environ.get('COVER_WIDTH',924))
sys.path.insert(0,str(D.parent/'human'))
import shanshui as poetry
import atelier as tools
scene=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
C={'zh':'语文','math':'数学','en':'英语','phy':'物理','chem':'化学','bio':'生物','geo':'地理'}
R=random.Random(24116)
metal='accee6';gold='f9ae39';white='fffcf2';dark='112b46';steel='335778';ink='071d39';sea='10b0a9';red='eb381e';blue='0959d9';sky='59cdfa'
silver='e9eff7';orange='ff7c08'
def linear(rgb):
 return tuple(((a+.055)/1.055)**2.4 if a>.04045 else a/12.92 for a in [int(rgb[i:i+2],16)/255 for i in (0,2,4)])+(1.,)
materials={}
def finish(c,style=''):
 if isinstance(c,bpy.types.Material):return c
 if isinstance(c,tuple):c,style=c
 if not style:
  style='gold' if c==gold else 'chrome' if c in [metal,silver] else 'toy'
 if (c,style) in materials:return materials[c,style]
 m=bpy.data.materials.new(style+' · '+c)
 m.diffuse_color=linear(c);m.use_nodes=True
 f=m.node_tree.nodes.get('Principled BSDF')
 def setval(k,v):f.inputs[k].default_value=v
 setval('Base Color',linear(c));setval('Roughness',.255);setval('Coat Weight',.246);setval('Coat Roughness',.21)
 if style in ('gold','chrome','alloy'):
  setval('Metallic',.894 if style!='alloy' else .73)
  setval('Roughness',.153 if style=='chrome' else .215);setval('Coat Weight',.315)
 if style in ('ink','silk','wood','leaf','stone','paper'):
  setval('Roughness',.52 if style!='paper' else .669);setval('Coat Weight',.036)
 if style=='leaf':
  setval('Subsurface Weight',.124);setval('Subsurface Scale',.065)
 if style in ('glass','resin','liquid','lens'):
  setval('Transmission Weight',{'glass':.974,'resin':.288,'liquid':.295,'lens':.864}[style])
  setval('IOR',{'glass':1.466,'resin':1.398,'liquid':1.332,'lens':1.408}[style])
  setval('Roughness',.064 if style!='resin' else .17)
 if style=='liquid':
  setval('Emission Color',linear(c));setval('Emission Strength',.223)
 if style=='shine':
  setval('Emission Color',linear(c));setval('Emission Strength',.51)
 materials[c,style]=m
 return m
def rotate(r=(0,0,0)):
 if isinstance(r,(int,float)):return M.Rotation(r,4,'Z')
 if isinstance(r,M):return r.to_4x4()
 return Euler(r,'XYZ').to_matrix().to_4x4()
class Parent:
 def __init__(self,xyz=(0,0,0),rot=0,scale=1):
  self.transform=M.Translation(V(xyz))@rotate(rot)@M.Scale(scale,4)
 def __enter__(self):stack.append(stack[-1]@self.transform)
 def __exit__(self,*args):stack.pop()
def tag(label):
 global section
 section=label
def stash(v,f,c='ffffff',at=(0,0,0),rot=0,sm=False):
 g=groups.setdefault(section,[[],[],[],[]])
 n=len(g[0]);tf=stack[-1]@M.Translation(V(at))@rotate(rot)
 g[0].extend([tuple(tf@V(a)) for a in v])
 g[1].extend([tuple(n+i for i in p) for p in f])
 g[2].extend([c]*len(f) if not isinstance(c,list) else c)
 g[3].extend([sm]*len(f) if type(sm) is bool else sm)
def build():
 for name,(v,f,c,sm) in groups.items():
  if not f:continue
  data=bpy.data.meshes.new(name)
  data.from_pydata(v,[],f);data.update()
  slots=list(dict.fromkeys(c));lookup={p:i for i,p in enumerate(slots)}
  for col in slots:data.materials.append(finish(col))
  data.polygons.foreach_set('material_index',[lookup[col] for col in c])
  data.polygons.foreach_set('use_smooth',sm)
  data.update()
  ob=bpy.data.objects.new(name,data)
  scene.collection.objects.link(ob)
def meshRaw(bm):
 bm.verts.index_update()
 bm.normal_update()
 v=[tuple(x.co) for x in bm.verts];f=[tuple(y.index for y in x.verts)for x in bm.faces]
 sm=[any(.001<abs(v)<.99999 for v in x.normal)for x in bm.faces]
 bm.free()
 return v,f,sm
from functools import lru_cache
@lru_cache(None)
def brick(w,d,h,r):
 bm=bmesh.new()
 bmesh.ops.create_cube(bm,size=1,matrix=M.Diagonal((w,d,h,1.)))
 if r:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(r,w*.494,d*.494,h*.494),segments=5 if r>.055 else 3,affect='EDGES',profile=.5)
 v,f,sm=meshRaw(bm);return v,f,sm
def box(x,y,z,w,d,h,c,r=.024,rot=0):
 v,f,sm=brick(w,d,h,r)
 stash(v,f,c,(x,y,z),rot,sm)
def orb(x,y,z,r,c,rot=0,n=24):
 a,b,h=r if isinstance(r,(tuple,list)) else [r]*3
 v,f,_=sphere(n)
 stash([(i*a,j*b,k*h)for i,j,k in v],f,c,(x,y,z),rot,True)
@lru_cache(None)
def sphere(n):
 bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(8,n//2),radius=1)
 return meshRaw(bm)
def skin(rows,c,seal=True,sm=True,flip=False,loop=False):
 n=len(rows[0]);m=len(rows)
 f=[];s=[];cols=[]
 for i in range(m-1+int(loop)):
  for j in range(n):
   a=i*n+j;b=i*n+(j+1)%n
   f.append((a,b,(b+n)%(m*n),(a+n)%(m*n)))
   s.append(sm);cols.append(c[i] if isinstance(c,list)else c)
 if seal:
  f.extend([tuple(reversed(range(n))),tuple(range(n*(m-1),n*m))]);s.extend([False,False])
  cols.extend([c[0],c[-1]] if isinstance(c,list) else [c,c])
 stash([p for r in rows for p in r],[a[::-1]for a in f] if flip else f,cols,sm=s)
def lathe(x,y,z,profile,c,n=48,rot=0,seal=True,loop=False,sm=True):
 with Parent((x,y,z),rot):
  skin([[(r*cos(i*tau/n),r*sin(i*tau/n),height) for i in range(n)]for r,height in profile],c,seal,sm,loop=loop)
def post(x,y,z,r,h,c,b=.016,rot=0,n=40,r2=None):
 r2=r if r2 is None else r2
 a=h/2;u=min(b,a*.7,r2*.48,r*.48)
 curve=[(r,-a),(r2,a)]
 if u:curve=[(r-u,-a),(r-.28*u,-a+.253*u),(r,-a+u),(r2,a-u),(r2-.28*u,a-.25*u),(r2-u,a)]
 lathe(x,y,z,curve,c,n,rot)
def rod(a,b,r,c,bevel=.012,n=18,r2=None):
 a,b=V(a),V(b)
 if (b-a).length<.0001:return
 post(*((a+b)*.5),r,(b-a).length,c,bevel,(b-a).to_track_quat('Z','Y').to_matrix(),n,r2)
def tube(points,r,c,n=10,close=False,roundcaps=False):
 points=[V(q)for q in points];loops=[];u=None
 for i,p in enumerate(points):
  a=points[i-1] if i or close else points[i];b=points[(i+1)%len(points)] if i<len(points)-1 or close else points[i]
  axis=(b-a).normalized()
  if u is None:u=axis.orthogonal().normalized()
  v=axis.cross(u).normalized();u=v.cross(axis)
  k=r[i] if type(r) is list else r
  loops.append([p+k*(cos(j*tau/n)*u+sin(j*tau/n)*v)for j in range(n)])
 skin(loops,c,seal=not close,loop=close)
 if roundcaps:
  for i in [0,-1]:orb(*points[i],r[i] if type(r) is list else r,c,n=n+4)
def ring(x,y,z,R,r,c,rot=0,n=64):
 with Parent((x,y,z),rot):tube([(R*cos(i*tau/n),R*sin(i*tau/n),0)for i in range(n)],r,c,12,True)
def outline(w,d,r,z):
 r=min(w*.49,d*.49,r)
 return [((w/2-r)*a+r*cos(u),(d/2-r)*b+r*sin(u),z)for j,(a,b) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])for u in [(j+i/10)*pi*.5 for i in range(11)]]
def tile(x,y,z,w,d,h,c,r=.378,f=.036,rot=0):
 a=h/2;f=min(h*.37,f,r*.49)
 with Parent((x,y,z),rot):
  skin([outline(w-2*l,d-2*l,r-l,z) for l,z in [(f,-a),(.3*f,-a+f*.3),(0,-a+f),(0,a-f),(.3*f,a-.3*f),(f,a)]],c)
def podium(top,body,w=5.736,d=3.658,r=.776,bright=silver):
 tag('层压底座')
 for z,h,shrink,c in [(-.304,.116,.334,ink),(-.197,.172,0,body),(-.111,.052,.027,bright),(-.053,.114,.094,top)]:
  tile(0,0,z,w-shrink,d-shrink,h,c,r-shrink*.25)
def studio(who,eye=(.398,-1,.482)):
 world=bpy.data.worlds.new('自然光棚')
 world.use_nodes=True;nodes=world.node_tree.nodes
 back=nodes.get('Background')
 back.inputs['Color'].default_value=(.878,.934,1.,1.);back.inputs['Strength'].default_value=.482
 tex=nodes.new('ShaderNodeTexCoord');sep=nodes.new('ShaderNodeSeparateXYZ');ramp=nodes.new('ShaderNodeValToRGB')
 adjust=nodes.new('ShaderNodeMapRange')
 adjust.inputs['From Min'].default_value=-1;adjust.inputs['From Max'].default_value=1
 ramp.color_ramp.interpolation='EASE';ramp.color_ramp.elements[0].color=(.73,.82,.95,1)
 for at,shade in [(.23,(.71,.813,1)),(.326,(1.,1.,1.)),(.417,(.02,.037,.082)),(.479,(.014,.022,.051)),(.495,(.19,.27,.4)),(.55,(.063,.091,.161)),(.578,(.97,1.,1.)),(.705,(.52,.59,.746)),(.816,(.92,.965,1.))]:
  e=ramp.color_ramp.elements.new(at);e.color=(*shade,1)
 for a,b in [(tex.outputs['Normal'],sep.inputs[0]),(sep.outputs['Z'],adjust.inputs[0]),(adjust.outputs[0],ramp.inputs[0]),(ramp.outputs[0],back.inputs['Color'])]:world.node_tree.links.new(a,b)
 scene.world=world
 for title,xyz,power,size,d,tint in [('柔光箱',(-4,-5,8),857,4.45,6.,(1.,.929,.838)),('顶灯',(2.7,2.5,7.8),744,4.53,2.44,(.8,.921,1)),('侧光',(6.,-1.,4.),454,1.26,5.,(.984,.984,1)),('左反光板',(-6.5,1.,3.),365,1.22,4.,(.784,.9,1.)),('面光',(0,-7.,3.2),182,2.74,3.71,(.888,.947,1.))]:
  data=bpy.data.lights.new(title,'AREA')
  data.energy=power;data.shape='RECTANGLE';data.size=size;data.size_y=d;data.color=tint
  ob=bpy.data.objects.new(title,data);ob.location=xyz
  ob.rotation_euler=(V((0,0,1))-V(xyz)).to_track_quat('-Z','Y').to_euler();scene.collection.objects.link(ob)
 look=V(eye).normalized();camera=bpy.data.cameras.new(who)
 camera.type='ORTHO';obj=bpy.data.objects.new('正交机位 · '+who,camera);scene.collection.objects.link(obj)
 quat=(-look).to_track_quat('-Z','Y');obj.rotation_euler=quat.to_euler();scene.camera=obj
 basis=quat.inverted()
 project=[basis@V(q) for g in groups.values()for q in g[0]]
 x,y,z=zip(*project)
 w,h=max(x)-min(x),max(y)-min(y)
 mid=V(((max(x)+min(x))*.5,(max(y)+min(y))*.5,(max(z)+min(z))*.5))
 obj.location=quat@mid+look*24
 render=scene.render;render.engine='CYCLES'
 scene.cycles.samples=SAMPLES;scene.cycles.use_denoising=True;scene.cycles.max_bounces=9;scene.cycles.diffuse_bounces=3;scene.cycles.transmission_bounces=8;scene.cycles.sample_clamp_indirect=3.9
 scene.cycles.adaptive_threshold=.046
 render.resolution_percentage=100
 camera.ortho_scale=max(w,h)*1.034
 render.resolution_x=round(WIDTH*w/max(w,h));render.resolution_y=round(WIDTH*h/max(w,h))
 render.image_settings.file_format='WEBP';render.image_settings.color_mode='RGBA';render.image_settings.quality=95;render.film_transparent=True
 scene.view_settings.view_transform=os.environ.get('GALLERY_VIEW','Khronos PBR Neutral')
 scene.view_settings.look=os.environ.get('GALLERY_LOOK','None');scene.view_settings.exposure=float(os.environ.get('GALLERY_EXP','-.241'))
def run(allplans):
 global groups,scene,stack
 bpy.context.preferences.filepaths.save_version=0
 for k,eye,fn in allplans:
  if args and k not in args:continue
  title=C[k];R.seed(1723)
  if not len(bpy.context.scene.collection.objects):scene=bpy.context.scene
  else:scene=bpy.data.scenes.new(title)
  scene.name=title;groups={};stack=[M.Identity(4)]
  fn();build();studio(title,eye)
  if os.getenv('NO_RENDER'):continue
  scene.render.filepath=str(OUT/(k+'.webp'))
  print('Proof',k,len(groups),sum(len(a[0])for a in groups.values()),flush=True)
  bpy.ops.render.render(scene=scene.name,write_still=True)
 if not args:
  readme=bpy.data.texts.new('使用说明')
  readme.write('七科立体封面。切换场景选择学科。F12 渲染透明底，机位、环形灯组和各材质均可编辑。')
  for s in bpy.data.scenes:s.render.filepath='//covers/'+next((k for k,v in C.items()if v==s.name),'cover')+'.webp'
  bpy.ops.wm.save_as_mainfile(filepath=str(OUT.parent/'ClassroomGallery.blend'),compress=True)

def triangle(x,y,z,l,h,w,d,c,rot=0):
 with Parent((x,y,z),rot):
  u=pi/2
  with Parent((0,0,0),(pi/2,0,0)):
   def edge(q):
    pad=q*.5
    f=l*h-q*(l+h+math.hypot(l,h))
    return [(q,q),(q+f/h,q),(q,q+f/l)]
   # Transparent acrylic body surrounding a triangular cutout
   corners=[(edge(q),b)for q,b in [(0,0),(.034,.046),(w-.035,.046),(w,0),(w,-d),(.0,-d)]]
   for j in range(6):
    a,b=corners[j];t,z=corners[(j+1)%6]
    if j==5:continue
    for i in range(3):
     m=(i+1)%3
     pts=[(*a[i],b),(*a[m],b),(*t[m],z),(*t[i],z)]
     stash(pts,[(0,1,2,3)],c)
   for j in range(2):
    length=l if j==0 else h
    for i in range(2,int((length-.176)*10)):
     k=.138 if i%5==0 else .074
     a,b=(i*.1,k*.5+.042)if not j else(k*.5+.042,i*.1)
     box(a,b,.054,.022 if j==0 else k,k if j==0 else .022,.012,'064b98',.003)
   a,b=edge(w)[1:]
   tube([(a[0],a[1],.039),(w,w,.039),(b[0],b[1],.039)],.023,'5ab2fa',9)
def mathDesk():
 podium('e8f6ff','0948b6',5.77,3.546,.628,gold)
 tag('作图 · 刻度网格')
 for i in range(-7,8):
  x=i*.35;box(x,0,.011,.012,3.039,.008,'84bbe9',0)
 for i in range(-4,5):
  y=i*.35;box(0,y,.01,5.182,.012,.008,'84bbe9',0)
 tag('立体几何 · 正方体')
 with Parent((-.996,.298,1.263),-.146):
  box(0,0,0,2.446,2.446,2.446,('034cea','resin'),.134)
  for a in [-1,1]:
   for b in [-1,1]:
    for j in range(3):
     p=[a*1.195,b*1.195];p.insert(j,0);q=p[:];p[j]=-1.117;q[j]=1.117
     rod(p,q,.019,('8adeff','shine'))
 tag('立体几何 · 球')
 orb(1.211,.443,1.216,1.203,('ff7a00','resin'),n=80)
 tag('三角尺')
 triangle(-2.556,-1.408,.046,2.682,1.728,.269,.182,('49baff','lens'),-.083)
 tag('圆规')
 with Parent((.972,-1.185,.196),-.19):
  cy=2.52
  post(0,0,cy+.51,.156,.728,('0b477f','alloy'),.043)
  for j in range(9):
   post(0,0,cy+.555+j*.033,.161,.019,metal)
  post(0,0,cy+.339,.188,.089,gold)
  for i in [-1,1]:
   with Parent((0,0,cy),(0,-i*.413,0)):
    box(0,0,-1.066,.205,.228,2.137,'0d426e',.036)
    box(0,-.119,-1.066,.108,.022,1.874,'268bf1',.011)
    for u in [1.795,2.037]:
     box(0,0,-u,.266,.266,.133,gold,.036)
    post(0,0,-2.261,.108,.369,metal,.02)
    post(0,0,-2.548,.012,.246,dark if i==1 else silver,.002,r2=.097)
    if i==1:
     rod((.059,0,-1.899),(.341,0,-1.899),.058,metal)
     rod((.259,0,-1.899),(.399,0,-1.899),.109,gold)
  for y,r,c in [(0,.401,gold),(-.184,.286,ink),(-.227,.247,'2b71da'),(-.273,.177,silver)]:
   post(0,y,cy,r,.318 if not y else .077,c,.024,(pi/2,0,0),n=48)
  box(.007,-.327,cy,.211,.015,.044,steel,.012,(0,.55,0))
 tag('平面 · 圆弧')
 tube([(2.04+2.14*cos(t),-.963+2.14*sin(t),.026)for t in [pi*.941-i*.02 for i in range(47)]],.025,'1450ac',10)
plans=[('math',(-.338,-1,.449),mathDesk)]
def physics():
 chrome=('c2d6ec','chrome')
 podium('2c5bac','08287b',5.963,3.224,.6,gold)
 tag('刻度盘')
 tile(0,0,.014,5.66,2.966,.043,('16396e','alloy'),.516)
 tile(0,0,.039,5.283,2.651,.027,('073990','resin'),.451)
 for i in range(-23,24):
  k=.127 if i%4==0 else .072
  box(.101*i,-1.409+k*.48,.04,.024,k,.014,gold,.006)
 for j in range(3):
  ring(.231,0,.061,.342+j*.249,.018,'5485dc')
 for a in [-1,1]:
  tag('支撑 · '+('前' if a<0 else '后'))
  y=a*1.014;z=3.458;left=-2.3;right=2.269
  for x in (left,right):
   for h,r,H,c in [(.13,.248,.18,ink),(.234,.204,.119,gold),(.383,.164,.236,steel),(.499,.159,.062,gold)]:
    post(x,y,h,r,H,c)
  s=.292
  pts=[(left,y,.421)]
  for j in range(13):
   u=pi-pi/2*j/12
   pts.append((left+s+s*cos(u),y,z-s+s*sin(u)))
  for j in range(13):
   u=pi/2-pi/2*j/12
   pts.append((right-s+s*cos(u),y,z-s+s*sin(u)))
  pts.append((right,y,.443))
  tube(pts,.106,chrome,24)
  for x in [left+.363,right-.363]:rod((x-.06,y,z),(x+.06,y,z),.127,gold)
 for i in range(5):
  tag('动量传递 · '+str(i+1))
  x=(i-2)*.806;z=3.461
  for a in [-1,1]:
   y=a*1.014
   for p,w,r,c in [(0,.189,.148,steel),(-.093,.035,.136,gold),(.093,.035,.136,gold)]:
    rod((x+p-w/2,y,z),(x+p+w/2,y,z),r,c)
   post(x,y,z-.151,.053,.147,gold,.02)
  angle=.793 if i==0 else 0
  with Parent((x,0,z),(0,angle,0)):
   dist=2.679
   for a in [-1,1]:
    rod((.126*sin(angle),1.014*a,-.128*cos(angle)),(0,0,-dist+.433),.018,ink,.004)
   post(0,0,-dist+.394,.076,.111,gold)
   orb(0,0,-dist,.403,('91bdef','chrome')if i else ('f9ac31','gold'),n=56)
 tag('能量轨迹')
 for j in range(9):
  t=.194+.046*j;r=2.699
  orb(-1.613-r*sin(t),-.034,3.449-r*cos(t),.037+j*.002,'ff9810',n=14)

plans.append(("phy",(-.351,-1,.376),physics))
def chemistry():
 podium('e0f8ff','116699',5.804,3.693,.842,'1ddcd0')
 glass=('effbff','glass');edge=('9fdbff','lens')
 for side in [0,1]:
  tag('实验容器 · '+str(side+1))
  with Parent((1.17,.319,.022)if side else (-1.146,-.33,.018),.19):
   if side:
    # Flask intersected by a horizontal liquid level
    shape=[(.605,.055)]
    shape+=[(1.197*cos(a),1.158+1.197*sin(a))for a in [-1.108+i*2.281/25 for i in range(26)]]
    shape+=[(.414,2.307),(.382,2.42),(.382,3.397)]
    r=.38;h=3.398;level=1.323
   else:
    shape=[(.981,.032),(1.111,.033),(1.168,.073),(1.184,.144),(1.164,.241)]
    shape+=[(.434,1.946),(.395,2.104),(.391,2.751)]
    h=2.752;r=.39;level=1.106
   wall=shape+[(r-.084,h+.008)]+[(max(.233,a-.061),z+.046)for a,z in shape[-2:0:-1]]+[(shape[0][0]-.037,.124)]
   lathe(0,0,0,wall,glass,72)
   ring(0,0,h,r+.008,.085,edge,n=64)
   ring(0,0,h-.138,r-.004,.025,edge)
   lower=[(.46,.127)]
   for j in range(2,len(shape)):
    a,z=shape[j]
    if z>level:
     p,v=shape[j-1];s=(level-v)/(z-v)
     top=p+s*(a-p)-.089
     lower.extend([(top,level+.013),(top-.083,level)])
     break
    lower.append((a-.092,max(z,.125)))
   c='00f5d9' if side else 'b200f8'
   lathe(0,0,0,lower,(c,'liquid'),72)
   ring(0,0,level+.018,top-.043,.013,'79f7fe' if side else 'f692ff')
   for j in range(5):
    u=.04+R.uniform(-.45,.45);z=level+.213+j*.139
    orb(u,-.062,z,.043+R.uniform(0,.026),('4bece6' if side else 'b139ff','resin'),n=14)
   for j in range(9):
    z=.325+.138*j
    radius=sqrt(1.197**2-(z-1.158)**2)if side else 1.165-(z-.241)*.73/1.705
    w=.417 if j%2==0 else .207
    tube([(radius*1.007*sin(-.246+t*w/10),-radius*1.007*cos(-.246+t*w/10),z)for t in range(11)],.019,white,8)
   for j in range(11):
    u=j*2.412;z=R.uniform(.29,level-.05)
    rr=R.uniform(.47,.832) if side else R.uniform(.18,.55)
    orb(rr*cos(u),rr*sin(u),z,.047+R.random()*.037,('52eafa' if side else 'da7aff','lens'),n=14)
 tag('水分子')
 with Parent((-.799,.377,3.373),(0,-.123,0),1):
  orb(0,0,0,.425,'f32631',n=40)
  for i in [-1,1]:
   end=(i*.876*sin(rad(52.25)),.02,.876*cos(rad(52.25)))
   rod((0,0,0),end,.09,silver)
   orb(*end,.284,('edf7ff','toy'),n=32)
 tag('试剂瓶')
 for j in range(2):
  with Parent((2.277-.776*j,-1.146,.018),.32,.94):
   lathe(0,0,0,[(.27,0),(.301,.024),(.31,.094),(.31,.56),(.268,.635),(.183,.668),(.159,.744)],('aa4111','resin'))
   post(0,0,.78,.206,.145,'1f3653')
   post(0,0,.926,.12,.255,'122d41',.066)
   post(0,0,.319,.314,.319,white)
   post(0,0,.428,.316,.059,red if j else sea)

plans.append(("chem",(.33,-1,.422),chemistry))
def shrub(x,y,z,s=1,c='6daa30',n=7):
 for j in range(n):
  a=j*2.411;h=R.random()*.218
  orb(x+.182*s*cos(a),y+.175*s*sin(a),z+h*s,(.181*s,.178*s,.246*s),(c if j%3 else '91c541','leaf'),n=12)
def london():
 podium('c9deea','0c3c75',6.288,3.883,.656,gold)
 tag('街区')
 tile(0,-.691,.053,6.034,2.207,.121,'415b70',.458)
 for j in range(-4,5):
  box(j*.59,-1.522,.119,.343,.054,.018,white,.006)
 for j in range(6):box(1.838+.192*j,-.598,.13,.114,1.443,.021,white,.009)
 tile(.107,.976,.114,5.888,1.535,.244,'d0b992',.451)
 for j in range(7):box(-2.335+j*.766,.268,.216,.749,.21,.116,'ede3c9',.028)
 tag('红色双层巴士')
 c='df091b';gloss=('b40913','alloy');light='f4cab0';glass=('093b5a','resin')
 with Parent((-.614,-.603,.144),.01,1.017):
  box(0,0,.44,3.732,1.239,.225,ink,.111)
  box(0,0,.613,3.852,1.377,.508,c,.123)
  box(.191,0,1.432,3.473,1.369,1.599,c,.156)
  box(-1.451,.243,1.146,.783,.881,.747,c,.106)
  box(-1.707,0,1.898,.45,1.364,.739,c,.147)
  box(0,0,2.228,3.805,1.39,.131,'eb191e',.068)
  box(.044,0,2.3,3.364,1.126,.063,red,.034)
  for j in [-1,1]:
   y=.676*j
   box(0,y,1.548,3.699,.029,.059,'ffe7a9',.011)
   for i in range(6):
    u=-1.567+.618*i
    box(u,y,1.908,.548,.061,.454,light,.031)
    box(u,y*1.033,1.908,.515,.058,.425,glass,.027)
    box(u,y*1.061,2.01,.496,.018,.018,steel,.006)
    if i>0:
     box(u,y,1.159,.538,.067,.436,white,.028)
     box(u,1.034*y,1.159,.516,.061,.398,glass,.026)
     box(u,1.084*y,1.259,.511,.019,.023,metal,.007)
     if i==1 or i==5:
      box(u,y*1.069,1.051,.031,.027,.602,c,.011)
   for x in [-1.206,1.247]:
    for k,r,d,t in [(.637,.351,.245,ink),(.768,.234,.047,steel),(.795,.187,.045,gold),(.82,.139,.042,gloss)]:
     post(x,j*k,.36,r,d,t,.033,(pi/2,0,0))
    ring(x,j*.849,.36,.079,.017,metal,(pi/2,0,0))
   box(.013,y,.707,1.438,.061,.262,white,.032)
   post(.034,y*1.073,.715,.208,.046,'e30a16',.014,(pi/2,0,0))
   post(.034,y*1.114,.715,.134,.041,white,.012,(pi/2,0,0))
   box(.034,y*1.154,.715,.546,.049,.102,'153668',.012)
   box(-1.918,j*.316,1.943,.048,.576,.396,white,.021)
   box(-1.948,j*.316,1.943,.038,.539,.363,glass,.018)
   post(-1.951,j*.537,.692,.085,.102,'fff2a0',.023,(0,pi/2,0))
   ring(-2.002,j*.537,.692,.081,.016,gold,(0,pi/2,0))
  box(-1.848,.286,1.223,.033,.611,.405,glass,.021)
  box(-1.971,-.189,.77,.089,.453,.524,steel,.044)
  for i in range(6):box(-2.024,-.361+i*.07,.772,.035,.034,.469,silver,.009)
  box(-1.926,0,.432,.169,1.448,.114,silver,.037)
  box(-1.959,0,1.611,.044,.853,.179,ink,.021)
  for j in [-1,1]:box(-1.984,.174*j,1.611,.021,.224,.057,'ffe5b7',.01)
 tag('钟楼')
 sand='d59b46';brass='ffc661';wall='c3833d';green='13575d'
 with Parent((1.775,.98,.232),-.053,.951):
  box(0,0,1.195,1.087,1.071,2.416,wall,.034)
  for j in range(4):
   with Parent(rot=j*pi/2):
    for i in range(-2,3):
     box(i*.193,-.56,1.206,.134,.151,2.341,'f2bd63',.022)
     for u in [.608,1.826]:
      box(i*.193,-.642,u,.086,.041,.879,'593824',.02)
      box(i*.193,-.668,u,.011,.021,.874,gold,.006)
    for u in [0,1.213,2.304]:
     box(0,-.586,u,1.316,.124,.086,brass)
  for z,w,h,col in [(2.284,1.411,.127,brass),(2.39,1.532,.096,gold),(3.065,1.297,1.312,wall),(3.703,1.462,.12,brass),(3.802,1.481,.141,green),(4.103,1.117,.587,green),(4.316,1.067,.173,'edac50'),(4.54,.653,.375,sand)]:
   box(0,0,z,w,w,h,col,.032)
  for j in range(4):
   with Parent(rot=j*pi/2):
    for dx in [-1,1]:
     box(.598*dx,-.669,3.125,.11,.11,1.387,brass,.02)
     box(.616*dx,-.588,3.929,.163,.163,.401,sand,.018)
     post(.616*dx,-.588,4.295,.114,.438,gold,.009,n=6,r2=.004)
    for y,r,d,col in [(-.654,.595,.145,ink),(-.727,.547,.083,gold),(-.771,.493,.059,white)]:
     post(0,y,3.06,r,d,col,.018,(pi/2,0,0))
    for i in range(12):
     u=i*tau/12
     box(.409*sin(u),-.814,3.06+.409*cos(u),.045,.027,.121,dark,.01,(0,u,0))
    for u,l in [(-1.014,.248),(.732,.352)]:rod((0,-.861,3.06),(l*sin(u),-.861,3.06+l*cos(u)),.031,ink)
    orb(0,-.874,3.06,.061,gold)
    for i in range(4):box(-.239+i*.159,-.351,4.544,.075,.064,.268,green,.021)
  post(0,0,5.071,.608,.839,green,0,(0,0,pi/4),4,.08)
  for j in range(4):
   u=(.5+j)*pi/2
   rod((.591*cos(u),.591*sin(u),4.66),(.051*cos(u),.051*sin(u),5.521),.031,gold)
  post(0,0,5.642,.051,.402,gold,.006,r2=.007);orb(0,0,5.501,.097,gold)
 tag('树与站牌')
 for x,y,k in [(-2.192,1.,1.08),(-.985,1.241,.852)]:
  post(x,y,.794,.13,1.288,'946034',.016)
  for i in range(8):
   u=i*2.34
   orb(x+.38*k*sin(u),y+.325*k*cos(u),1.886+.6*k*cos(i*.841),(.468*k,.481*k,.656*k),(['52992f','79ae21','7abd3f'][i%3],'leaf'),n=16)
 for i in [0,1,2]:
  shrub(-2.346+i*.556,.431,.398,.907)
 shrub(2.634,.74,.372,1.15)
 post(-.397,.716,1.574,.055,2.744,dark)
 post(-.397,.716,.598,.139,.742,ink)
 with Parent((-.397,.716,3.031),-.227):
  post(0,0,0,.402,.091,red,.022,(pi/2,0,0))
  post(0,-.06,0,.271,.036,white,.019,(pi/2,0,0))
  box(0,-.12,0,1.034,.066,.17,ink,.039)

plans.append(("en",(-.512,-1,.431),london))
def storybook():
 tag('漆面精装与烫金书脊')
 tile(0,0,-.436,6.228,3.994,.228,'b50912',.27)
 tile(0,0,-.351,6.227,3.989,.053,gold,.267)
 def leafpage(side,z,c,span=.0):
  w=2.875+span
  rows=[]
  for i in range(28):
   t=i/27;v=(t*2-1)*side
   h=.077*(1-v*v)+.037*t+z
   rows.append([(w*.5*(1+v),-1.863-span*.55,h-.049),(w*.5*(1+v),1.862+span*.55,h-.049),(w*.5*(1+v),1.862+span*.55,h),(w*.5*(1+v),-1.863-span*.55,h)])
  if side<0:
   rows.reverse();rows=[tuple((-x,y,u)for x,y,u in a)for a in rows];rows.reverse()
  skin(rows,c,True,False,flip=side<0)
 for side in [-1,1]:
  for i in range(9):leafpage(side,-.319+i*.044,('fee0a4' if i%2 else 'fff1c8','paper'),.076*(i/8))
  box(side*2.978,-1.916,-.363,.094,.05,.124,gold,.025)
 rod((0,-2.004,-.28),(0,2.004,-.28),.284,'950e17',.026,44)
 for y in [-1.979,-1.831,-1.257,1.257,1.831,1.979]:ring(0,y,-.28,.284,.018,gold,(pi/2,0,0))
 tag('书签')
 for j in range(2):
  a=.126*(2*j-1)
  with Parent((1.197+a,-1.742,-.024)):
   box(0,0,0,.26,.664,.047,'c51213',.014)
   box(0,-.435,-.16,.26,.046,.379,'cd0a15',.014,(.247,0,0))
   box(0,-.467,-.28,.266,.046,.064,gold,.013,(.247,0,0))
 tag('纸页 · 碧水')
 tile(0,0,.122,5.624,3.363,.044,'069f9f',.361)
 for i in range(31):
  x=R.uniform(-2.166,2.206)
  y=R.uniform(-1.599,.409)
  orb(x,y,.153,(R.uniform(.034,.122),.021,.012),('b8fff7','silk'),n=9)
 P=poetry
 P.openSet('literary','诗画入卷','',[])
 tools.G('楼台与远山')
 P.bed(-1.428,.608,1.337,1.004,.448,4,base=.148)
 P.pavilion(-1.507,.722,.371,.827,3,False,'104653','da2f0d')
 for x,y,r,h in [(1.694,1.11,.521,2.198),(.821,1.189,.699,3.21),(.154,1.162,.436,2.089),(2.242,.991,.412,1.672)]:
  P.rockspire(x,y,.146,r,h,4)
 P.sun(1.833,1.482,3.453,.568,'ffac21')
 P.haze(.346,.931,2.418,.777,'fffdf3');P.birds(1.296,.679,2.704,.746)
 tools.G('山水 · 桃花与小桥')
 P.bed(1.913,.108,1.003,1.469,.366,4,base=.145)
 P.bed(-1.986,-.393,.872,.949,.367,4,base=.15)
 P.blossom(-2.216,-.487,.308,1.276,0)
 P.blossom(1.869,.492,.297,1.714,0)
 P.blossom(2.278,-.655,.289,1.039,0)
 P.blossom(.968,.929,.308,1.051,2)
 for i in range(8):
  for s in [-1,1]:
   x=s*(1.82+.506*sin(i*.8));y=.874-i*.218
   P.stone(x,y-.363,.251,.911,2)
   if not i%2:P.rush(x,y-.453,.316,.667)
 P.archedBridge(-.134,-.368,.412,.921)
 for i in range(25):
  x=R.choice([-1,1])*(.468+R.random()*1.86)
  z=R.uniform(.381,2.084)
  orb(x,R.uniform(-.951,.396),z,(.048,.033,.021),'f58e96',(R.random()*5,0,x),10)
 for name,(v,f,c,sm)in tools.buffers.items():
  tag(name)
  keys=set();polys=[];cols=[];smooth=[]
  for j,poly in enumerate(f):
   key=tuple(sorted(poly))
   if key in keys:continue
   keys.add(key);polys.append(poly);cols.append((c[j],'silk'));smooth.append(sm[j])
  stash(v,polys,cols,sm=smooth)
 bpy.data.collections.remove(tools.collection)

plans.append(("zh",(.314,-1,.506),storybook))
def leaf(origin,angle,length,lift,width,roll,green,arching=.249):
 with Parent(origin,(roll,0,angle)):
  def surf(t,s):
   f=max(0,sin(pi*t))**.8*(1.154-.332*t)
   return (t*length,s*width*f*(1+.046*sin(t*22)),lift*t+length*arching*sin(t*pi)+width*f*(s*s*.138-.21*s*t)+s*.11*cos(t*5)*f)
  layers=[]
  for j in range(33):
   t=.002+j*.996/32
   upper=[surf(t,i/6)for i in range(-6,7)]
   lower=[(x,y,z-.026)for x,y,z in upper][::-1]
   layers.append(upper+lower)
  skin(layers,(green,'leaf'),True,True,True)
  mid=[surf(j/26,0)for j in range(27)]
  tube([(x,y,z+.008)for x,y,z in mid],[.026-.021*j/26 for j in range(27)],('c2de4a','leaf'),8)
  for j in range(1,9):
   a=.02+j/11
   for side in [-1,1]:
    b=[surf(a+.226*(1-a)*t,side*t*.93)for t in [i/6 for i in range(7)]]
    tube([(x,y,z+.011)for x,y,z in b],[.0112-.009*i/6 for i in range(7)],('b6e442','leaf'),6)
def garden():
 podium('1c665b','0a4236',5.618,3.674,.866,gold)
 tag('土壤剖面')
 for z,h,w,d,c in [(.188,.403,5.347,3.322,'864320'),(.464,.223,5.404,3.339,'a95923'),(.702,.291,5.432,3.374,'704020'),(.908,.198,5.518,3.427,'6c951a')]:
  tile(0,0,z,w,d,h,(''.join(c),'stone'),.627,.051)
 for j in range(112):
  x=R.uniform(-2.29,2.31);y=-1.67+.196*max(0,abs(x)-2)
  r=R.uniform(.018,.079)
  orb(x,y,.086+.696*R.random(),(r,r*.444,r*.775),(R.choice(['632f18','f0a85a','ac631c','c6792f']),'stone'),(0,j,0),n=10)
 for j in range(112):
  u=R.uniform(-2.315,2.315);t=R.uniform(-1.44,1.46)
  h=R.uniform(.04,.147)
  orb(u,t,1.,(.252,.192,h),(R.choice(['537e16','7fab15','7bae18','95c522']),'leaf'),n=11)
 tag('根系')
 for j in range(6):
  x0=-.81+.047*j
  end=-2.152+.738*j
  pts=[(x0+(.021*j-.053)*i+.05*cos(i+j),-.181*i,1.092+.014*sin(i+j))for i in range(10)]
  x0+=.172*j-.406
  pts+=[(x0,-1.722,1.081)]
  for q in range(10):
   t=q/9
   x=x0+(end-x0)*t+.066*sin(q*1.445+j*2.61)
   pts.append((x,-1.718+.029*t,.997-.912*t))
   if q in (2,4,7):
    for s in [-1,1]:
     tube([(x+s*(i*.044+.032*sin(i+j)),-1.71,.997-.912*t-i*.042)for i in range(6)],[.023-.0035*i for i in range(6)],'f0c986',7)
  tube(pts,[.054-i*.0021 for i in range(len(pts))],'f8d49e',9)
 tag('生长 · 双子叶植物')
 tube([(-.767+.157*sin(j/6),.134-.156*sin(j/9),1.+j*.154)for j in range(20)],[.11-.0037*j for j in range(20)],'5ca91a',14)
 leaf((-.674,.11,1.739),3.529,1.515,-.062,.578,-.462,'38821f')
 leaf((-.61,.039,2.031),-.823,1.449,.466,.71,.42,'4cb109')
 leaf((-.664,.041,2.466),2.813,1.876,.461,.713,-.586,'66cb1a')
 leaf((-.735,.046,2.991),-.357,1.544,.756,.644,.366,'65c812',.192)
 leaf((-.824,.013,3.562),3.279,1.823,.762,.732,-.397,'7bcf18',.244)
 leaf((-.864,.028,3.698),.081,1.047,1.206,.617,.419,'6fc915',.21)
 leaf((-.661,.014,2.636),4.729,.873,.549,.47,.245,'449817',.126)
 for j in range(6):
  shrub(-2.039+.808*j,-1.283,1.11,.559,'459715',5)
 for j in [-1,1]:
  for i in range(7):
   x=j*(2.009+R.random()*.475);y=R.uniform(-.926,1.047)
   orb(x,y,1.076,(.168,.149,.149),('cfb487' if i%2 else 'ab9265','stone'),(R.random(),j*i,0),n=12)
 tag('双螺旋')
 with Parent((1.089,.367,1.13),(0,.186,-.097)):
  def bp(t,s):
   u=t*2*pi*1.319+.614
   return s*.593*cos(u),s*.604*sin(u),t*3.933
  for s in [-1,1]:
   tone=('037ccd' if s==1 else '00c2bb','resin')
   tube([bp(j/136,s)for j in range(137)],.118,tone,14,roundcaps=True)
   for j in range(25):
    t=j/24
    x,y,z=bp(t,s)
    orb(x,y,z,.131,tone,n=14)
    rod((0,0,z),(x,y,z),.047,[gold,'40ded6','67d31b',red][(j+(1 if s==1 else 3))%4],.019)

plans.append(("bio",(-.334,-1,.452),garden))
def planet():
 podium('129ebc','033e69',5.469,3.681,.802,gold)
 tag('黄铜经线圈 · 地球仪')
 x=.425;z=2.679
 for j,(r,t,h,c) in enumerate([(1.25,.082,.121,ink),(1.186,.172,.122,gold),(1.098,.26,.101,dark),(.613,.343,.169,gold),(.372,.517,.328,'0f3557')]):
  post(x,0,t,r,h,c)
 with Parent((x,0,z),(0,.401,.172)):
  post(0,0,0,.062,4.986,gold)
  for s in [-1,1]:
   post(0,0,s*2.187,.167,.163,'2a4d62')
   post(0,0,s*2.294,.143,.09,gold)
   orb(0,0,s*2.422,.099,gold)
  tube([(2.169*sin(u),0,2.169*cos(u))for u in [pi*i/100 for i in range(101)]],.081,gold,14)
  for i in range(1,36):
   u=i*pi/36
   rod((2.148*sin(u),-.076,2.148*cos(u)),(2.221*sin(u),-.076,2.221*cos(u)),.012,ink)
  tag('实测地形 · 高度夸张')
  coeff=(D/'relief.dat').read_bytes();buffer=[];polygons=[];tones=[]
  tints=['014794','015bb3','016bce','1481df','258ee7','31bde5','5ea83b','8fbb38','bcc53f','eeb640','f7b338','de8520','df9334','e8a85a','f8d8a2','fff7e8']
  for j in range(360):
   a=rad(89.75-j*.5);h=sin(a);k=cos(a)
   for i in range(720):
    n=j*720+i;v=coeff[n]
    t=rad(i*.5-179.75-114.52)
    r=1.911 if v<41 else 1.933+.162*((v-41)/214)**1.656
    buffer.append((r*k*sin(t),-r*k*cos(t),r*h))
    if j:
     m=j*720+(i+1)%720
     polygons.append((n,m,m-720,n-720))
     u=(v+coeff[m]+coeff[n-720]+coeff[m-720])//4
     ix=min(5,u//8) if u<41 else min(15,6+(u-40)//21)
     tones.append((tints[15 if j>309 and u>=41 else ix],'silk' if u>=41 else 'toy'))
  stash(buffer,polygons,tones,sm=True)
  orb(0,0,0,1.898,'7cc9f9',n=72)
  tag('经纬网')
  for j in range(-4,5):
   u=j*pi/12
   ring(0,0,1.912*sin(u),1.912*cos(u),.0062,'7bd0ff',n=144)
  for j in range(12):
   ring(0,0,0,1.912,.0062,'72caff',(pi/2,0,j*pi/12),n=144)
 tag('雪山与海岸')
 for x,y,k in [(-1.89,.332,1.028),(-2.062,-.338,.637),(-1.243,-.932,.581)]:
  with Parent((x,y,.016),.281,k):
   n=13;rows=[];cols=[];theta=[j*tau/n for j in range(n)]
   for lay,rad0,h0,c in [(0,.911,0,''),(1,.746,.37,'759236'),(2,.531,1.03,'826f5d'),(3,.338,1.512,'705947'),(4,.193,1.911,'e7f5fe'),(5,.029,2.272,'ffffff')]:
    pts=[]
    for j,t in enumerate(theta):
     dist=rad0*(1+.084*sin(7*t+.2)+.087*sin(4*t+.341*lay))
     h=h0+(.201*sin(5*t) if lay==3 else .096*sin(3*t)if lay in [1,2,4] else 0)
     pts.append((dist*cos(t),dist*sin(t),h))
    if c:cols.append((c,'stone'))
    rows.append(pts)
   skin(rows,cols,True,False)
 for j in range(7):
  x=-2.211+.259*j;y=-1.313+.246*cos(j)
  post(x,y,.15,.038,.326,'82512c')
  for q in range(3):
   post(x,y,.327+q*.147,.239-.044*q,.421,('0e6f45' if q<2 else '239345','leaf'),0,n=11,r2=.021)
 tag('云团')
 for x,y,z,k in [(-1.797,-.312,3.176,.794),(1.723,-1.479,1.559,.949)]:
  for q in range(7):
   t=(q-3)/3
   orb(x+t*k*.63,y-.072*cos(q*3),z+.245*k*(1-abs(t)),(.313*k,.286*k,(.262+.102*cos(q*2.11))*k),('effaff','paper'),n=18)

plans.append(("geo",(.252,-1,.373),planet))
if __name__=='__main__':run(plans)

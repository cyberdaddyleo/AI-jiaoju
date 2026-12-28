"""Museum miniatures. Units are local illustration units. Author X across, Y back, Z up.
Meshes stay split by manipulable part. Each collection becomes a separate GLB and an
editable Blender scene. All colours, occlusion and finish attributes travel offline.
"""
import bpy,sys,os,math,random,ctypes,json,hashlib
from math import *
from mathutils import Vector as V, Matrix as M, Euler
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
R=random.Random(37)
rnd=R.uniform
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
bpy.context.preferences.edit.use_global_undo=False
Z=V((0,0,1));X=V((1,0,0));Y=V((0,1,0))
def rot(x=0,y=0,z=0):return Euler((x,y,z),'XYZ').to_matrix()
def align(d,roll=0):
 d=V(d).normalized()
 side=(Y if abs(d.y)<.97 else X).cross(d).normalized()
 return M([side,d.cross(side),d]).transposed()@rot(z=roll)
def pose(x,y,z,rx=0,ry=0,rz=0,sz=1):
 mat=rot(rx,ry,rz)
 p=V((x,y,z))
 return lambda q:p+mat@V(q)*sz
def lerp(a,b,t):return a*(1-t)+b*t
def unit(x):return max(0,min(1,x))
def sgnp(x,e=.6):return copysign(abs(x)**e,x)
def hex3(t):return ''.join('%02x'%int(min(255,max(0,round(v*255)))) for v in t)
@lru_cache(None)
def rgb(s):
 return tuple(int(s[i:i+2],16)/255 for i in (0,2,4)) if type(s)==str else s
def tint(a,t):return tuple(unit(v*t) for v in rgb(a))
def mix(a,b,t):return tuple(lerp(u,v,t) for u,v in zip(rgb(a),rgb(b)))
def tup(q):return tuple(round(float(d),4) for d in q)
def THREE(x):return tup((x[0],x[2],-x[1]))
def active(name):return not args or name in args or '--whole' in args
FIN={'pearl':(.35,.018),'resin':(.275,.043),'wax':(.48,.01),'rock':(.73,0),'wood':(.589,0),'steel':(.295,.652),'gold':(.31,.51),'print':(.68,0),'porcelain':(.24,.08),'ice':(.26,.015),'rubber':(.62,.028),'enamel':(.27,.099)}
@lru_cache(None)
def finish(k):
 r,m=FIN[k]
 a=bpy.data.materials.new('IV_'+k)
 a.use_nodes=True;n=a.node_tree.nodes;b=n.get('Principled BSDF')
 attr=n.new('ShaderNodeVertexColor');attr.layer_name='Pigment';attr.location=(-525,225)
 a.node_tree.links.new(attr.outputs['Color'],b.inputs['Base Color'])
 b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
 b.inputs['Specular IOR Level'].default_value=.36
 return a
class Body:
 def __init__(self,key,kind):
  self.key=key; self.kind=kind; self.v=[];self.f=[];self.col=[];self.smooth=[]
 def add(self,vs,fs,c,s=True,invert=False):
  offset=len(self.v);self.v.extend(vs)
  if type(c)==list:self.col.extend(rgb(t) for t in c)
  else:self.col.extend([rgb(c)]*len(vs))
  for row in fs:
   self.f.append(tuple(offset+i for i in (reversed(row) if invert else row)))
  self.smooth.extend([s]*len(fs))
 def grid(self,n,m,pt,c,loop=True,flip=False,s=True):
  vs=[];fs=[];cl=[];nn=n if loop else n+1
  for j in range(m+1):
   v=j/m
   for i in range(nn):
    u=i/n;vs.append(pt(u,v))
    if callable(c):cl.append(c(u,v))
    if j and i<n:
     a=(j-1)*nn+i;b=(j-1)*nn+(i+1)%nn
     fs.append((a,b,b+nn,a+nn))
  self.add(vs,fs,cl or c,s,flip)
class Exhibit:
 def __init__(self,sub,name,title,group,grade='初中',view=(.336,.535,1),fit=1.05,orbit=True,asset=None):
  global item
  item=self;self.name=name;self.sub=sub;self.ext=asset or name;self.bodies={};self.parts=[];self.q={}
  R.seed(sum(ord(ch)*i for i,ch in enumerate(name,9)))
  self.info=dict(id=name,name=title,group=group,level=grade,view=view,fit=fit,orbit=orbit,parts=self.parts)
  self.current=0;self.kind='pearl'
  self.variant=None;self.rigs={};self.moves={};self.twins={}
  if asset:self.info['asset']=asset
 def body(self,kind=None):
  tag=(self.current,kind or self.kind,self.variant)
  if tag not in self.bodies:self.bodies[tag]=Body(*tag[:2])
  return self.bodies[tag]
 def part(self,title,note,pin,diff,color,kind='pearl',**kw):
  self.current=len(self.parts);self.kind=kind
  self.parts.append(dict(title=title,note=note,pin=THREE(pin),delta=THREE(diff),color='#'+color,**kw))
  return self.current
 def set(self,idx,kind='pearl'):
  self.current=idx;self.kind=kind
 def study(self,theme,question,formula,options,why,steps=None,**kw):
  assert len(options)==3
  answers=list(options)
  random.Random(self.name+'-quiz').shuffle(answers)
  self.info.update(tags=theme,question=question,formula=formula,quiz=[question,answers,answers.index(options[0]),why],conclusion=why,
   steps=steps or ['先看完整形态，读出标注的位置，再关闭引线自己辨认。','点选「'+self.parts[0]['title']+'」和「'+self.parts[1]['title']+'」，对照它们的结构和作用。','对照模型说明判断依据，改变观察位置后再检验。'],**kw)
 def export(self):
  assert 'quiz' in self.info and self.parts and all(any(k[0]==i for k in self.bodies) for i in range(len(self.parts)))
  build(self);lessons[self.sub][self.name]=self.info
def part(*a,**k):return item.part(*a,**k)
def piece(*a):return item.set(*a)
def group(kind):item.kind=kind
def grid(*a,kind=None,**k):item.body(kind).grid(*a,**k)
def geo(*a,kind=None,**k):item.body(kind).add(*a,**k)
def ball(p,r,c,n=16,m=10,rot=None,e=1,warp=None,kind=None):
 r=(r,r,r) if type(r) not in (list,tuple,V) else r
 x,y,z=p;a,b,d=r
 def pt(u,v):
  t=pi*(v-.5)
  if e==1:q=(a*cos(t)*cos(tau*u),b*cos(t)*sin(tau*u),d*sin(t))
  else:q=(a*sgnp(cos(t),e)*sgnp(cos(tau*u),e),b*sgnp(cos(t),e)*sgnp(sin(tau*u),e),d*sgnp(sin(t),e))
  if warp:q=warp(u,v,q)
  if rot is not None:q=rot@V(q)
  return x+q[0],y+q[1],z+q[2]
 grid(n,m,pt,c,kind=kind)
def bead(p,r,c,kind=None):ball(p,r,c,8,5,kind=kind)
def pipe(pts,r,c,n=10,closed=False,caps=True,kind=None,s=True):
 pts=[V(x) for x in pts];vs=[];faces=[];cs=[]
 previous=None;total=len(pts)
 for i,x in enumerate(pts):
  w=(pts[(i+1)%total] if closed or i+1<total else x)-(pts[i-1] if closed or i else x)
  w.normalize()
  if previous is None:previous=Z if abs(w.z)<.89 else X
  b=w.cross(previous).normalized()
  if b.length<.1:b=w.cross(Y if abs(w.y)<.99 else X).normalized()
  a=b.cross(w);previous=a
  q=i/(total-1)
  radius=r(q) if callable(r) else r[i] if isinstance(r,list) else r
  ra,rb=radius if isinstance(radius,tuple) else (radius,radius)
  for j in range(n):
   t=tau*j/n
   vs.append(tuple(x+a*(ra*cos(t))+b*(rb*sin(t))))
   if callable(c):cs.append(c(j/n,q))
   if i or closed:
    start=((i-1)%total)*n;h=(j+1)%n
    faces.append((start+j,start+h,i*n+h,i*n+j))
 geo(vs,faces,cs or c,s,kind=kind)
 if not closed and caps:
  for i,flip in [(0,True),(total-1,False)]:
   geo(vs[i*n:(i+1)*n],[tuple(range(n))],cs[i*n:(i+1)*n] if cs else c,False,flip,kind=kind)
def curve(pts,r,c,n=9,steps=5,closed=False,kind=None):
 pts=[V(q) for q in pts];vs=[];s=len(pts)
 for i in range(s if closed else s-1):
  a,b,d,e=pts[(i-1)%s if closed else max(0,i-1)],pts[i],pts[(i+1)%s],pts[(i+2)%s if closed else min(i+2,s-1)]
  for j in range(steps):
   t=j/steps
   vs.append(.5*((2*b)+(-a+d)*t+(2*a-5*b+4*d-e)*t*t+(-a+3*b-3*d+e)*t*t*t))
 if not closed:vs.append(pts[-1])
 pipe(vs,r,c,n,closed,kind=kind)
def lathe(p,rz,c,n=44,axis=Z,kind=None,s=True,phi=0,span=tau,finishEnds=False):
 mat=align(axis);p=V(p)
 def pt(u,v):
  rr,h=rz[round(v*(len(rz)-1))]
  return p+mat@V((max(.00003,rr)*cos(phi+span*u),max(.00003,rr)*sin(phi+span*u),h))
 col=c if type(c)!=list else lambda u,v:c[round(v*(len(rz)-1))]
 grid(n,len(rz)-1,pt,col,loop=span==tau,kind=kind,s=s)
 if finishEnds:
  for u in [0,1]:
   vs=[pt(u,v/(len(rz)-1)) for v in range(len(rz))]
   geo(vs,[tuple(range(len(rz)))],c if not callable(c) else c(u,.5),False,u==1,kind=kind)
def cyl(p,r,d,c,axis=Z,n=32,b=.01,r2=None,kind=None,s=True):
 h=d*.5;r2=r if r2 is None else r2;b=min(r*.4,r2*.4,b,h*.72)
 if b<.0005:rz=[(0,-h),(r,-h),(r,-h+.00004),(r2,h-.00004),(r2,h),(0,h)]
 else:rz=[(0,-h),(r-b,-h),(r-b*.28,-h+b*.28),(r,-h+b),(r2,h-b),(r2-b*.28,h-b*.28),(r2-b,h),(0,h)]
 lathe(p,rz,c,n,axis,kind,s)
def bar(a,b,r,c,n=12,kind=None,bevel=0):
 if bevel:cyl((V(a)+V(b))/2,r,(V(b)-V(a)).length,c,V(b)-V(a),n,bevel,kind=kind)
 else:pipe([a,b],r,c,n,kind=kind)
def ring(p,r,w,c,n=40,m=9,axis=Z,kind=None,mat=None):
 mat=mat or align(axis);p=V(p)
 a,b=r if type(r)==tuple else (r,r)
 pipe([p+mat@V((a*cos(i*tau/n),b*sin(i*tau/n),0)) for i in range(n)],w,c,m,True,kind=kind)
def box(p,whd,c,b=.02,mat=None,kind=None,rounds=2):
 x,y,z=[i*.5 for i in whd];b=min(x*.92,y*.92,z*.92,b)
 p=V(p)
 def v(a,t,h):
  q=V((a,t,h))
  return p+(mat@q if mat else q)
 if b<.001:
  pts=[v(a*x,e*y,d*z) for a,e in [(-1,-1),(1,-1),(1,1),(-1,1)] for d in [-1,1]]
  geo(pts,[(0,6,4,2),(1,3,5,7)]+[(2*i,2*((i+1)%4),2*((i+1)%4)+1,2*i+1) for i in range(4)],c,False,kind=kind)
  return
 vs=[];fs=[];cs=[]
 for j,(d,h) in enumerate([(b,-z),(.24*b,-z+.26*b),(0,-z+b),(0,z-b),(.24*b,z-.26*b),(b,z)]):
  for a in range(4):
   for i in range(rounds+1):
    t=pi*.5*(a+i/rounds);rr=max(.00005,b-d)
    vs.append(v((x-b)*(1 if a in (0,3) else -1)+rr*cos(t),(y-b)*(1 if a<2 else -1)+rr*sin(t),h))
 nn=4*(rounds+1)
 fs+=[(j*nn+i,j*nn+(i+1)%nn,(j+1)*nn+(i+1)%nn,(j+1)*nn+i) for j in range(5) for i in range(nn)]
 geo(vs,fs,c,kind=kind)
 for front in [0,1]:geo(vs[-nn:] if front else vs[:nn],[tuple(range(nn))],c,False,not front,kind=kind)
def brush(path,r,c,n=8,kind=None):pipe(path,lambda u:max(.001,r*(.1+.9*sin(pi*u)**.67)),c,n,kind=kind)
def tubeShape(p,d,w,h,c,u=30,v=12,kind=None):
 q=V(d)-V(p)
 ball((V(p)+V(d))*.5,(w,h,q.length/2),c,u,v,align(q),kind=kind)
def screw(p,s=1,axis=Z,kind='steel'):
 a=V(axis).normalized();p=V(p);mat=align(a,.36)
 cyl(p,.091*s,.039*s,'3b5163',a,20,.007*s,kind=kind)
 cyl(p+a*.029*s,.075*s,.047*s,'ccd6d9',a,22,.009*s,kind=kind)
 box(p+a*.053*s,(.11*s,.014*s,.004*s),'364256',.001*s,mat,kind=kind)
def plate(p,w,d,h,c='1f4257',trim='d7ae6b',z='enamel'):
 x,y,t=p
 box((x,y,t+h*.47),(w,d,h*.94),c,h*.26,kind=z,rounds=5)
 box((x,y,t+h*.68),(w+.01,d+.01,h*.09),trim,h*.03,kind='gold',rounds=4)
 box((x,y,t+h*.89),(w-.075,d-.075,h*.22),tint(c,1.12),h*.107,kind=z,rounds=5)
 for i in (-1,1):
  for j in (-1,1):
   cyl((x+i*(w*.5-.33),y+j*(d*.5-.31),t-.039),.152,.088,'162b39',n=16,kind='rubber')
   screw((x+i*(w*.5-.223),y+j*(d*.5-.22),t+h),.86)
lessons=defaultdict(dict)
scenes=[]


def light(scene,name,v,sz,power,tint):
 l=bpy.data.lights.new(name,'AREA');l.shape='DISK';l.energy=power;l.size=sz;l.color=tint
 obj=bpy.data.objects.new(name,l)
 obj.location=v;obj.rotation_euler=(V((0,0,.53))-V(v)).to_track_quat('-Z','Y').to_euler()
 scene.collection.objects.link(obj)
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
def build(obj):
 key='v4_'+obj.ext
 scene=bpy.data.scenes.new(key+' · '+obj.info['name'][:14]);scenes.append(scene)
 bpy.context.window.scene=scene
 col=bpy.data.collections.new('可选部件 · '+obj.name)
 scene.collection.children.link(col)
 ps=[];ns=[];tri=[];solids=[];offset=0
 # Mesh vertices are authored at numerical precision, then reduced only in
 # transmission GLBs to avoid carrying meaningless 32-bit conversion noise.
 for (index,kind,variant),b in obj.bodies.items():
  if not b.v:continue
  name=key+'_p'+str(index)+'_'+kind+('_v'+str(variant) if variant is not None else '')
  d=bpy.data.meshes.new(name)
  d.from_pydata(b.v,[],b.f);d.materials.append(finish(kind))
  d.polygons.foreach_set('use_smooth',np.array(b.smooth,np.bool_))
  d.update()
  if d.validate():raise ValueError(name+' Invalid source mesh')
  d.calc_loop_triangles()
  point=np.empty(3*len(d.vertices),'f');norm=np.empty_like(point);idx=np.empty(3*len(d.loop_triangles),np.int32)
  d.vertices.foreach_get('co',point);d.vertices.foreach_get('normal',norm);d.loop_triangles.foreach_get('vertices',idx)
  ps.append(point.reshape((-1,3)));ns.append(norm.reshape((-1,3))); 
  if not (((obj.sub in {'math','chem','phy'} or obj.name=='pondRoles') and kind=='ice') or (obj.name in {'pressureJar','cargoShip','communicating','fountainLab','diveTank'} and kind=='resin')):tri.append(idx+offset)
  offset+=len(d.vertices)
  o=bpy.data.objects.new(name,d);col.objects.link(o)
  o['名称']=obj.parts[index]['title'];o['讲解']=obj.parts[index]['note']
  if variant is not None:o['造型']=variant
  solids.append((o,b))
 ao,lo,hi=bake_ao(ps,ns,tri,int(os.environ.get('SAMPLES','48')))
 offset=0
 for (o,b) in solids:
  d=o.data;n=len(d.vertices)
  ink=d.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='POINT')
  lum=ao[offset:offset+n,None]
  if obj.name in {'cubicCell','crystalSeed'}:lum=.73+.27*lum
  if obj.name=='paperBands':lum=.91+.09*lum
  if obj.name=='galtonBoard':lum=.529+.471*lum
  if obj.variant is not None or obj.name in {'pyramidDivide','cylinderNet'}:lum=.714+.286*lum
  rgba=np.ones((n,4),'f')
  # Occluded areas receive a cooler fill. Never paint an enclosed part black.
  rgba[:,:3]=np.clip(np.array(b.col,dtype='f')*((.182+.818*lum)**.59)*np.array([1.,1.003,1.014]),.001,1)
  ink.data.foreach_set('color_srgb',rgba.ravel());d.color_attributes.active_color=ink
  d.update();o.select_set(True);offset+=n
 filepath=HERE.parent/({'bio':'life','geo':'life','phy':'physical','chem':'physical','math':'human'}[obj.sub])/(key+'.glb')
 if '--source-only' not in args:
  assert 'FINISHED' in bpy.ops.export_scene.gltf(filepath=str(filepath),use_selection=True,export_format='GLB',export_yup=True,export_animations=False,export_lights=False,export_cameras=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_normals=True,export_texcoords=False)
 for o,b in solids:
  o.select_set(False)
  if (o.get('造型',0)>=100 if obj.name=='circleComb' else obj.name not in ('pascalPlate','triangleCenters') and o.get('造型',0)!=0):
   o.hide_render=True;o.hide_set(True)
 mid=V((hi+lo)*.5);size=float(np.linalg.norm(hi-lo))
 light(scene,'柔光箱·左前',(-6,-6,8),5.2,980,(1,.94,.835))
 light(scene,'柔光箱·右前',(6,-3,3),5,425,(.77,.915,1))
 light(scene,'轮廓光',(1,5,6),4,1080,(.9,.965,1))
 world=bpy.data.worlds.new('淡蓝色环境');world.color=(.42,.52,.65);scene.world=world
 cam=bpy.data.cameras.new('正交 · 展示')
 cam.type='ORTHO';cam.ortho_scale=.97*size
 shot=bpy.data.objects.new('取景',cam);scene.collection.objects.link(shot)
 x,z,y=obj.info['view'];direction=V((x,-y,z)).normalized()
 shot.location=mid+direction*size*2
 shot.rotation_euler=(-direction).to_track_quat('-Z','Y').to_euler()
 scene.camera=shot;scene.render.resolution_x=1600;scene.render.resolution_y=1250
 scene.render.engine='CYCLES';scene.cycles.samples=24;scene.render.film_transparent=True
 print('DONE',key,len(obj.parts),'parts',offset,'vertices',sum(len(k)//3 for k in tri),'triangles',flush=True)
def publish(sub,filename,series=''):
 summaries=lessons[sub];assert summaries
 path=HERE/(series+sub+'.json')
 partial=any(not x.startswith('-') for x in args) and '--whole' not in args
 if partial and path.exists():
  old={m['id']:m for m in json.loads(path.read_text())}
  old.update(summaries);summaries=old
 path.write_text(json.dumps(list(summaries.values()),ensure_ascii=False,indent=1))
 if partial:return
 bpy.context.window.scene=scenes[0]
 for scene in list(bpy.data.scenes):
  if not len(scene.objects):bpy.data.scenes.remove(scene)
 for ar in bpy.context.screen.areas:
  if ar.type=='VIEW_3D':
   sp=ar.spaces.active;sp.shading.color_type='VERTEX';sp.overlay.show_overlays=False
   sp.region_3d.view_distance=8.;sp.region_3d.view_perspective='CAMERA'
   sp.region_3d.view_camera_zoom=7.
 note=bpy.data.texts.new('使用说明')
 note.write('赛博老爸 AI 教具 4.0\\n使用右上方场景菜单切换教具。物体分组与课堂点选结构对应，自定义属性中有讲解。\\n按材质和结构拆分，可进入编辑模式按 L 选中独立组件。材质读取 Pigment 顶点色。\\n'.replace('\\n','\n'))
 assert 'FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(HERE/(filename+'.blend')),compress=True)


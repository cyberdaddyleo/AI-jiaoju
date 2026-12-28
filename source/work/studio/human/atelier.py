
"""Offline classroom miniatures, Blender Z-up, front -Y. Run via blender -b -t 2 -P atelier.py"""
import bpy, math, os, random as R
from math import sin, cos, pi, sqrt
from mathutils import Vector, Matrix
from pathlib import Path
D=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
mat={}
def paint(code):
 if code not in mat:
  m=bpy.data.materials.new(code);m.use_nodes=True
  rgb=[int(code[i:i+2],16)/255 for i in (0,2,4)]
  m.diffuse_color=tuple(((c+.055)/1.055)**2.4 if c>.04045 else c/12.92 for c in rgb)+(1,)
  bsdf=m.node_tree.nodes.get('Principled BSDF')
  bsdf.inputs['Base Color'].default_value=m.diffuse_color
  bsdf.inputs['Roughness'].default_value=.69
  bsdf.inputs['Specular IOR Level'].default_value=.22
  mat[code]=m
 return mat[code]
scl=1
def start(name):
 global buffers,collection,group
 buffers={};group='base'
 collection=bpy.data.collections.new(name);scene.collection.children.link(collection)
 R.seed(15)
def G(s):
 global group
 group=s
def geo(V,F,c,smooth=False):
 v,f,p,s=buffers.setdefault(group,[[],[],[],[]]);a=len(v)
 v.extend(V);f.extend(tuple(j+a for j in fac) for fac in F)
 p.extend([c]*len(F));s.extend([smooth]*len(F))
def finish():
 bpy.ops.object.select_all(action='DESELECT')
 for sub,(v,f,p,s) in buffers.items():
  mesh=bpy.data.meshes.new(sub)
  mesh.from_pydata(v,[],f);mesh.update()
  colors=list(dict.fromkeys(p));index={col:i for i,col in enumerate(colors)}
  for col in colors:mesh.materials.append(paint(col))
  for poly,col,sm in zip(mesh.polygons,p,s):
   poly.material_index=index[col];poly.use_smooth=sm
  ob=bpy.data.objects.new(collection.name+'_'+sub,mesh)
  collection.objects.link(ob)
  ob.select_set(True)
 if '--source-only' not in __import__('sys').argv:bpy.ops.export_scene.gltf(filepath=str(D/(collection.name+'.glb')),use_selection=True,export_format='GLB',export_cameras=False,export_lights=False,export_yup=True,export_animations=False)
def ringmesh(rows,c,sm=False,caps=True):
 n=len(rows[0]);N=len(rows)
 F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(N-1) for j in range(n)]
 if caps:F.extend([tuple(range(n-1,-1,-1)),tuple(range(n*(N-1),n*N))])
 geo([pt for row in rows for pt in row],F,c,sm)
def box(x,y,z,w,d,h,c,b=0,a=0):
 b=min(b,.45*min(w,d,h))
 def row(Z,r):
  q=[]
  for i,(u,v) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
   for k in (range(3) if b else (0,)):
    ang=(i+k/2)*pi/2
    X=u*(w/2-b)+r*cos(ang);Y=v*(d/2-b)+r*sin(ang)
    q.append((x+X*cos(a)-Y*sin(a),y+X*sin(a)+Y*cos(a),z+Z))
  return q
 ringmesh([row(-h/2,0),row(h/2,0)] if not b else [row(-h/2,b*.45),row(-h/2+b*.47,b),row(h/2-b*.47,b),row(h/2,b*.45)],c)
def tube(P,Q,r,c,s=None,n=12):
 s=r if s is None else s
 axis=Vector(Q)-Vector(P)
 u=axis.normalized().orthogonal().normalized(); v=axis.normalized().cross(u)
 ringmesh([[Vector(pos)+rad*(cos(i*2*pi/n)*u+sin(i*2*pi/n)*v) for i in range(n)] for pos,rad in zip([P,Q],[r,s])],c,True)
def cyl(x,y,z,r,h,c,s=None,n=24):
 tube((x,y,z-h/2),(x,y,z+h/2),r,c,s,n)
def ball(x,y,z,w,d,h,c,n=10,k=6,flat=False,a=0):
 rows=[]
 for j in range(k+1):
  t=(j/k-.5)*pi*.995;row=[]
  for i in range(n):
   X=w*cos(t)*cos(2*pi*i/n);Y=d*cos(t)*sin(2*pi*i/n)
   row.append((x+X*cos(a)-Y*sin(a),y+X*sin(a)+Y*cos(a),z+h*sin(t)))
  rows.append(row)
 ringmesh(rows,c,not flat)
def path(pts,r,c,n=8):
 for p,q in zip(pts,pts[1:]):tube(p,q,r,c,n=n)
W='f5f8ee';gold='e4ad52';ink='1b3b53';snow='f5fcff';orange='e85332'
def pine(x,y,z,k,winter=False):
 # Individual whorls in the canopy catch snow. The branch skirts use a
 # separate silhouette from their cap, and cast shadows on the tier below.
 rnd=R.Random(round(x*672+y*167))
 cyl(x,y,z+.418*k,.044*k,.817*k,'543933',.016*k,10)
 for i in range(5):
  d=z+k*(.155+.137*i);r=k*(.319-i*.046)
  for layer in range(2 if winter else 1):
   rows=[];angles=20
   for v,s in [(0,.39),(.086,1),(.37,.727),(.68,.385),(1,.046)]:
    ring=[]
    for j in range(angles):
     a=j*2*pi/angles+i*2.125
     radius=r*s*(1-.085*layer)*(.949+.126*cos(5*a)+.09*sin(9*a+.4*i))
     depth=(.061*sin(a*7+3.1*i)+.051*cos(a*3+i))*(1-v)
     ring.append((x+cos(a)*radius,y+sin(a)*radius,d+k*((v+depth)*(.327-.017*i)+.04*layer)))
    rows.append(ring)
   ringmesh(rows,('f1fbff' if i%2 else 'dbecf8') if layer else ['134959','155360','195e63','247064','288673'][i],True)
  for j in range(5):
   a=2*pi*j/5+i
   tube((x,y,d+.088*k),(x+.79*r*cos(a),y+.79*r*sin(a),d-.013*k),k*.013,'694739',.003*k,5)
def maple(x,y,z,k,autumn=True):
 cyl(x,y,z+.302*k,.052*k,.608*k,'633e2c',.026*k,10)
 rng=R.Random(int((x+4)*53531))
 colors=['b63720','d84d29','f37a24','ffae36','ffa31c','ed5b1c'] if autumn else ['156f56','278559','59a846','94bc51','83b35e','38934e']
 for i in range(10):
  a=i*2.39;rr=.286-i*.022
  u,v,h=rr*cos(a),rr*sin(a),.513+i*.053
  m=x+u*k,y+v*k,z+h*k
  tube((x,y,z+k*(.249+.047*i)),m,.031*k,'754535',.012*k,7)
  ball(*m,.221*k,.207*k,.161*k,colors[i%6],11,6)
  for j in range(3):
   f=j*2.4+i;w=.147*k
   ball(m[0]+w*cos(f),m[1]+w*sin(f),m[2]+rng.random()*.083*k,w*.88,w,w*.885,colors[(i+3+j)%6],7,4)
def mount(x,y,r,h,ice,night=False):
 # Undulating radial ridges keep each poem's original mountain silhouette
 # while adding broken snow cover, ledges and shaded nearer foothills.
 rng=R.Random(int(x*113+y*367));n=52
 base=[rng.uniform(.82,1.06) for j in range(n)];xd=rng.uniform(-.24,.272)
 shades=(['233351','293c60','374565','455378','566485','66749c'] if night else ['144761','235e7d','327796','6e9bb8','aac6da','deedf4'] if ice else ['20535f','266769','347773','529277','80a37a','b8c689'])
 rows=[]
 for i in range(24):
  f=i/23;row=[]
  for j in range(n):
   a=2*pi*j/n
   dd=(.073*sin(6*a+.33*f)+.036*sin(15*a+1.96*f)+.098*cos(3*a+.8*f)+.059*cos(8*a-3*f))
   b=(.006+(1-f)**.856)*r*(base[j]+dd+rng.uniform(-.053,.092))
   row.append((x+b*cos(a)+xd*f*r,y+b*sin(a)*.841+.031*sin(f*14),h*(f+rng.uniform(-.041,.038)*sin(pi*f))))
  rows.append(row)
 # Continuous geometry with clustered colour facets and broken caps.
 F={};v=[p for row in rows for p in row]
 for i in range(23):
  for j in range(n):
   a=2*pi*j/n;t=i/23+sin(j*7.34)*.036+cos(4.3*a+i*.12)*.019
   col=shades[min(5,max(0,int(t*6)))]
   if ice and t>.512+.121*sin(4*a)+.086*cos(13*a+.122*i):col=['d8e9f4','edf7ff','f9fdff'][min(2,max(0,round((t-.531)*5)))]
   f=(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)
   F.setdefault(col,[]).append(f)
 for col,faces in F.items():
  used=list(dict.fromkeys(k for q in faces for k in q));ix={k:i for i,k in enumerate(used)}
  geo([v[k] for k in used],[[ix[k] for k in q] for q in faces],col,True)
def vessel(x,y,k,ice=False,rod=False):
 def p(u,v,w):return (x+k*u,y+k*v,k*w+.011)
 rows=[]
 for w,l,d in [(.015,.72,.14),(.16,1.14,.24),(.205,1.18,.265)]:
  rows.append([p(l*cos(t),d*sin(t),w+.18*cos(t)**4) for t in (i*pi/10 for i in range(20))])
 ringmesh(rows[:2],'663524')
 ringmesh(rows[1:],'ce8440')
 for i in [-.6,-.4,-.2,0,.2,.4,.6]:box(*p(i,0,.22+.18*(i/1.18)**4),.16*k,.393*k,.025*k,'ba7641')
 ball(*p(-.21,0,.465),.178*k,.165*k,.26*k,orange)
 cyl(*p(-.24,0,.453),.22*k,.27*k,'c18b4d',.1*k,12)
 ball(*p(-.16,0,.728),.12*k,.12*k,.13*k,'7d442d')
 cyl(*p(-.16,0,.877),.319*k,.182*k,'d89849',.032*k,32)
 cyl(*p(-.16,0,.791),.318*k,.019*k,'79472c',n=36)
 for j in range(17):
  a=j*pi*2/17
  tube(p(-.16+.028*cos(a),.028*sin(a),.969),p(-.16+.32*cos(a),.32*sin(a),.798),k*.0057,'f4c477',n=5)
  tube(p(-.232+.083*cos(a),.081*sin(a),.589),p(-.232+.217*cos(a),.217*sin(a),.33),.008*k,'86572e',n=5)
 for t in range(2):
  pts=[p(1.154*cos(i*pi/20),.271*sin(i*pi/20),.205+.18*cos(i*pi/20)**4+t*.014) for i in range(41)]
  path(pts,.011*k,'f1c186' if t else '703c2a',6)
 ball(*p(.096,-.098,.504),.059*k,.051*k,.059*k,'edb589')
 box(*p(.359,.04,.326),.317*k,.241*k,.197*k,'915528',.036*k)
 for i in [-1,1]:box(*p(.359+i*.09,.04,.326),.024*k,.248*k,.21*k,'d49b5f')
 tube(p(-.22,-.118,.615),p(.109,-.095,.49),k*.068,orange)
 if rod:G('cue3rod')
 path([p(.04,-.11,.47),p(.742,-.12,.91),p(1.3,-.131,1.093),p(1.9,-.145,1.135)],.014*k,'50322b')
 tube(p(1.9,-.145,1.135),p(1.88,-.15,.018),.006*k,'24405a',n=5)
 for r in [.13,.27]:
  pts=[p(1.88+r*cos(i*pi/10),-.15+r*sin(i*pi/10),.012) for i in range(21)]
  path(pts,.009*k,'caeeff',4)
def pagoda(x,y,z):
 cyl(x,y,z+.105,.94,.21,'dbceb5',n=8)
 for i in range(3):
  k=1-.13*i;Z=z+.21+.714*i
  box(x,y,Z+.212,1.06*k,.9*k,.43,'f2d69a')
  for X in [-.57,-.31,0,.31,.57]:
   for Y in [-.48,.48]:cyl(x+k*X,y+Y*k,Z+.22,.038,.46,'ac3424',n=7)
  box(x,y,Z+.41,1.4*k,1.115*k,.116,'9d3526')
  rows=[]
  for r,h in [(1,.45),(.67,.6),(.29,.742)]:
   rows.append([(x+k*r*X*.87,y+k*r*Y*.75,Z+h+.145*r*r*abs(X)*abs(Y)) for X,Y in ((1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1),(1,0))])
  ringmesh(rows,'1b4657')
 cyl(x,y,z+2.57,.078,.52,gold,.012)


def moon(x,y,z,r,c):
 tube((x,y-.06,z),(x,y+.06,z),r,c,n=40)
def bank(x,y,r,h,color,top):
 rng=R.Random(round((x+2)*172));n=28
 rr=[rng.uniform(.92,1.04) for i in range(n)]
 def ring(a,b,offset=0):
  return [(x+r*a*rr[j]*cos(2*pi*j/n),y+r*a*rr[j]*sin(2*pi*j/n),b*h+.033*sin(j*5.836)+offset) for j in range(n)]
 ringmesh([ring(1.061,-.16),ring(1.041,.281),ring(.972,.702),ring(.848,.84)],color,True)
 ringmesh([ring(.934,.755),ring(.957,.87),ring(.815,.99),ring(.56,1.06),ring(.005,1.083)],top,True)
def arch(x,y,z,s=1):
 for side in [-.3,.3]:
  path([(x+s*j*.112,y+side*s,z+.5*s*(1-(j/10)**2)) for j in range(-10,11,2)],.058*s,'ead9bb')
  path([(x+s*j*.112,y+side*s,z+.5*s*(1-(j/10)**2)+.22*s) for j in range(-10,11,2)],.028*s,'bd402f')
  for j in range(-10,11,4):box(x+s*j*.112,y+side*s,z+.5*s*(1-(j/10)**2)+.144*s,.055*s,.055*s,.287*s,'dd5d34')
 for j in range(-10,11):
  box(x+j*.112*s,y,z+.5*s*(1-(j/10)**2),.12*s,.6*s,.064*s,'af795a')
def landscape(code):
 start(code);ice=code=='riverSnow';night=code in ['bird','night']
 G('base')
 cyl(0,0,-.405,3.35,.2,'224e65',3.6,64)
 cyl(0,0,-.268,3.64,.074,'d59a45',n=64)
 cyl(0,0,-.167,3.64,.16,ink,3.7,64)
 cyl(0,0,-.049,3.65,.098,('6acee0' if ice else '427498' if night else '6abbae'),n=64)
 G('water')
 for i in range(76):
  x=R.uniform(-3.2,3.2);y=R.uniform(-3.1,.9)
  if x*x+y*y>10.6 or (abs(y+1.35)<.33 and -1.4<x<1.9):continue
  ball(x,y,.006,R.uniform(.1,.42),.015,.009,R.choice(['e9f9ff','bcf6ff'] if not night else ['689fc6','8ec4dd']),8,2)
 G('peaks')
 for x,y,r,h in ((-2.13,1.34,.89,2.05),(-1.36,1.69,1.08,3.01),(-.28,2.45,1.16,2.19),(.84,2.31,.91,1.68),(1.95,1.8,.7,2.38),(2.55,.98,.85,1.74),(-2.69,.42,.77,1.21)):
  mount(x,y,min(r,(3.67-sqrt(x*x+y*y))/.981),h,ice,night)
 if not ice:
  G('moon')
  moon(1.0,2.47,2.65,.51,'ff972e' if not night else 'ffe4ab')
  for i in range(4):
   ball(-1+i*.76,1.1+i*.16,1.23+i*.07,.89,.17,.104,'e4e9e0' if not night else 'adb3cc',10,4)
 G('shore')
 land=snow if ice else '668b5a' if not night else '26465a'
 for x,y,r,h in [(-2.58,-.53,.78,.47),(-2.16,.1,.92,.68),(-1.65,.65,.72,.75),(2.3,.21,.94,.59),(2.61,-.87,.75,.41),(2.12,-1.79,.64,.3),(-2.18,-1.48,.65,.28)]:
  bank(x,y,r,h,'50647a' if ice else '465365',land)
 for i in range(32):
  x=R.choice([-1,1])*R.uniform(1.85,2.8); y=R.uniform(-2.3,1.4)
  sz=R.uniform(.12,.29)
  if x*x+y*y<10.7:ball(x,y,0,sz,sz*.85,sz*.81,'668ba6' if ice else '535975',6,3,True)
 G('forest')
 for j,(x,y,h,k) in enumerate([(-2.45,-.65,.42,1.28),(-2.97,-.39,.46,.81),(-1.94,.13,.65,1.42),(2.42,.37,.58,1.43),(2.78,-.44,.42,1.13),(2.17,-1.8,.3,.82),(-2.28,-1.53,.27,.69),(-1.47,.74,.65,.93)]):
  if code=='tower' and x<0:continue
  if code=='night' and x>0 and y>0:continue
  if code=='riverSnow':pine(x,y,h,k,True)
  elif code=='mountain' or code=='night':maple(x,y,h,k,True)
  elif j%2:pine(x,y,h,k)
  else:maple(x,y,h,k,False)
 for j in range(10):
  x=(j%5-2)*.61+.23; y=.927+.236*cos(j*1.216)+.466*(j//5)
  bank(x,y,.283,.12,'536879',land)
  pine(x,y,.115,.312+((j*31)%7)*.093,ice)
 if code in ['riverSnow','night','tower']:
  G('boat')
  vessel(-.47,-1.32,1.05,ice)
 if code=='riverSnow':
  G('snow')
  for i in range(82):
   x=R.uniform(-3.03,3.03);y=R.uniform(-1.98,1.95)
   if abs(x)<1.7 and y<-.8:continue
   r=R.uniform(.018,.043);ball(x,y,R.uniform(.5,2.9),r,r,r,'e8f8fc',5,2,True)
 if code=='tower':
  G('pagoda');pagoda(-2,-.44,.66)
 if code=='night':
  G('pagoda');pagoda(2,.44,.55)
  for i in range(5):
   ball(-1.1+.17*i,.16+.1*i,.18,.086,.07,.09,'ff9732',6,4)
   ball(-1.1+.17*i,.16+.1*i,.02,.058,.093,.013,'ffc863',6,3)
 if code=='bird':
  G('birds')
  for i in range(3):
   path([(-.88+.44*i+t,0,1.64+.38*i+h) for t,h in ((-.24,.127),(-.14,.147),(0,0),(.13,.113),(.21,.129))],.023,'f4d8b5')
 if code in ['bird','mountain']:
  G('bridge');arch(-.04,-1.34,.15,1.6)
  for i in range(12):
   ball(R.uniform(-1.7,1.86),R.uniform(-2.6,-1.99),.035,.064,.056,.023,'ed6630' if code=='mountain' else 'ffc876',6,3)
 finish()
if __name__=='__main__':
 for code in ('riverSnow','tower','night','mountain','bird'):landscape(code)


# Conversation scenes
wood='ab683b';walnut='77462c';oak='e3ac6e';cream='ffe2b3';blue='1c6893';teal='177e79';mint='80cbc0';moss='4ba674';rose='da635e';saff='f5bc4b';cocoa='492e2c'
palette=[teal,'5c97c7',rose,saff,'e6873b','383d66','e8d9c2','5cb6ae']
def room():
 G('plinth')
 box(0,0,-.282,6.82,4.72,.32,ink,.12)
 box(0,0,-.137,6.85,4.75,.077,gold,.034)
 box(0,0,-.051,6.88,4.8,.132,'e6c49a',.05)
 for j in range(12):
  y=-2.2+j*.4
  box(0,y,.019,6.76,.388,.022,('e4b987' if j%3 else 'edc797'))
  for i in range(3):box(-2.872+(j*13%5)*.225+2.055*i,y,.033,.014,.388,.006,'c79562')
  for i in range(4):box(-2.09+1.367*i,y+.113*sin(i+j),.031,1.344,.009,.005,'f3cea1')
def plant(x,y,z,k):
 cyl(x,y,z+.222*k,.203*k,.444*k,'e9915c',.275*k,14)
 cyl(x,y,z+.408*k,.291*k,.1*k,'cd693a',n=14)
 cyl(x,y,z+.463*k,.238*k,.02*k,walnut,n=12)
 for i in range(6):
  t=i*2.4;vx=cos(t)*.27*k;vy=sin(t)*.27*k;sz=k*(.9+.13*(i%3))
  tube((x,y,z+.48*k),(x+vx,y+vy,z+sz),k*.021,'18665a',n=6)
  for side in [-1,1]:
   u=vx+.074*k*side*cos(t);v=vy+.074*k*side*sin(t)
   ball(x+u,y+v,z+sz+.044*k*side,.165*k,.061*k,.222*k,['288457','6ca844','207463'][i%3],12,8,False,t)
   tube((x+u,y+v-.043*k,z+sz-.134*k),(x+u,y+v-.057*k,z+sz+.192*k),.007*k,'a7cf6d',.003*k,6)
 cyl(x,y,z+.384*k,.281*k,.032*k,'f2b169',.291*k,n=24)
def bookstack(x,y,z,k):
 for i in range(3):
  col=[orange,teal,'314970'][i];a=[.21,-.08,.05][i]
  for v in [-.058,.058]:box(x,y,z+k*(.072+v+.14*i),.72*k,.478*k,.024*k,col,a=a)
  box(x,y,z+k*(.072+.14*i),.679*k,.462*k,.097*k,W,a=a)
  box(x-.338*k*cos(a),y-.338*k*sin(a),z+k*(.072+.14*i),.05*k,.478*k,.12*k,col,a=a)
def lamp(x,y,z,k):
 cyl(x,y,z+.04*k,.203*k,.08*k,teal)
 tube((x,y,z),(x+.044*k,y,z+.61*k),.032*k,gold)
 tube((x+.044*k,y,z+.61*k),(x+.32*k,y,z+.81*k),.036*k,gold)
 cyl(x+.334*k,y,z+.728*k,.246*k,.239*k,teal,.095*k)
 cyl(x+.334*k,y,z+.604*k,.246*k,.036*k,gold)
 ball(x+.334*k,y,z+.597*k,.117*k,.117*k,.077*k,'ffe998')
def person(x,y,a,color,role,z=.033,k=1):
 G(role)
 def p(X,Y,H):
  return (x+k*(cos(a)*X-sin(a)*Y),y+k*(cos(a)*Y+sin(a)*X),z+k*H)
 def b(X,Y,H,w,d,h,c,n=10):ball(*p(X,Y,H),k*w,k*d,k*h,c,2*n,12,False,a)
 skin='f7b693' if role=='guest' else 'd48660'
 hair=ink if role=='guest' else cocoa
 for j in [-1,1]:
  tube(p(.134*j,.04,.139),p(.124*j,0,.72),.098*k,ink,.117*k,8)
  b(.134*j,-.034,.103,.117,.198,.095,'f7f3df',8)
  b(.134*j,-.039,.063,.118,.201,.051,orange,8)
 b(0,0,.889,.306,.22,.448,color,14)
 b(0,0,1.206,.178,.176,.076,W)
 for j in range(3):b(0,-.220,1.064-j*.122,.019,.023,.019,'ffedb3',6)
 for j in [-1,1]:
  tube(p(.172*j,-.108,1.232),p(.028*j,-.211,1.083),.047*k,W,.041*k,10)
  b(.317*j,-.315,1.013,.064,.046,.06,W,6)
 b(0,-.314,1.548,.026,.026,.026,skin,8)
 b(0,0,1.613,.346,.314,.367,skin,14)
 b(0,.065,1.707,.369,.334,.336,hair,14)
 b(-.113,-.159,1.889,.237,.137,.136,hair)
 b(.122,-.165,1.885,.178,.131,.105,hair)
 if role=='host':b(.094,.216,1.968,.187,.165,.157,hair)
 for j in [-1,1]:
  b(j*.128,-.299,1.616,.033,.026,.049,cocoa,7)
  path([p(.079*j,-.277,1.706),p(.121*j,-.276,1.721),p(.168*j,-.264,1.706)],.011*k,cocoa,6)
  b(j*.134,-.309,1.636,.009,.016,.013,W,6)
  b(j*.186,-.268,1.52,.061,.022,.025,'dc7e60',6)
  b(j*.327,0,1.58,.053,.05,.09,skin,7)
  tube(p(.222*j,0,1.084),p(.297*j,-.219,.914),k*.109,color,.083*k,8)
  tube(p(.297*j,-.219,.914),p(.257*j,-.417,1.1),k*.084,color,.074*k,8)
  b(.257*j,-.448,1.119,.081,.09,.078,skin,7)
 path([p(-.061,-.301,1.515),p(0,-.308,1.496),p(.061,-.301,1.515)],.011*k,cocoa,6)
 if role=='guest':
  box(*p(0,.217,.956),.449*k,.257*k,.529*k,'377bac',.092*k,a)
  box(*p(0,.349,.902),.338*k,.074*k,.244*k,saff,.033*k,a)
  for j in [-1,1]:tube(p(j*.168,.093,1.18),p(j*.186,-.169,.85),.042*k,'245b86',n=6)
def library():
 start('library');room()
 G('shelves')
 box(0,2.05,1.76,6.42,.21,3.48,'b95f33',.08)
 for j in [-3.1,-1.04,1.04,3.1]:
  box(j,1.69,1.746,.167,.743,3.485,'c38653',.047)
 for j in range(5):
  box(0,1.715,.146+j*.804,6.37,.89,.094,'e8af73')
  box(0,1.26,.146+j*.804,6.38,.089,.124,'ffca8a')
 for j in range(4):
  for col in range(3):
   if (j,col) in [(2,0),(3,2),(1,2)]:
    plant((col-1)*2.083,1.639,.207+j*.804,.492);continue
   x=-2.96+col*2.08
   for i in range(8):
    w=R.uniform(.153,.264);h=R.uniform(.417,.657)
    if x+w>col*2.08-1.17:break
    cx=x+w/2;z=.206+j*.804;dy=R.uniform(-.05,.05)
    c=R.choice(palette)
    box(cx,1.593+dy,z+h*.5,w,.403,h,c,.018)
    if i%3!=1:
     box(cx,1.38+dy,z+h*.53,w*.62,.017,.129,cream,.005)
     for v in [-1,1]:box(cx,1.369+dy,z+h*.53+.022*v,w*(.47 if v>0 else .37),.01,.012,ink)
    else:
     for v in [0,1,2]:box(cx,1.382+dy,z+h*.51-.034*v,w*.58,.02,.012,'ffcc84')
    box(cx,1.589+dy,z+h+.001,w*.72,.348,.008,'fae4bc')
    box(cx,1.386+dy,z+h-.019,w*.83,.014,.008,'e7aa64')
    box(cx,1.385+dy,z+h*.74,w*.81,.014,.033,gold if i%2 else W)
    if i%2:box(cx,1.385+dy,z+.062,w*.9,.014,.027,cream)
    x+=w+.018
 box(0,1.7,3.472,6.484,.986,.167,walnut,.071)
 for j in range(5):
  box(0,1.207,.155+j*.804,6.322,.018,.018,'b27543')
 for x in [-3.104,-1.041,1.041,3.104]:
  box(x,1.317,1.724,.097,.029,3.353,'98603c',.01)
  box(x,1.288,1.724,.038,.021,3.322,'f7c781',.008)
 for x in [-2.114,2.134]:
  box(x,1.198,3.49,.72,.044,.183,'714e34',.019)
  for i in [0,1,2]:box(x+.171*(i-1),1.169,3.487,.108,.026,.021,gold)
 G('counter')
 box(-.4,-.497,.534,3.93,.784,.983,'196966',.071)
 for i in range(22):box(-2.219+i*.172,-.901,.563,.084,.05,.791,'2e9386')
 box(-.4,-.497,.122,3.979,.816,.083,gold,.025)
 box(-.4,-.497,1.033,4.12,.99,.13,oak,.065)
 G('books');bookstack(-.06,-.504,1.099,1)
 bookstack(-1.97,-.472,1.099,.837);lamp(-1.516,-.38,1.096,1.22)
 plant(2.67,.057,.025,1.31)
 # Reader's card, tray and pencils
 box(1.171,-.49,1.124,.531,.49,.048,'815739',.026,.16)
 box(1.171,-.49,1.152,.492,.459,.022,cream,.004,.16)
 for j in range(4):box(1.153+.013*j,-.355-.073*j,1.166,.364,.014,.005,'b48e67',a=.16)
 tube((1.217,-.701,1.169),(1.428,-.339,1.241),.019,'da6048',n=9)
 cyl(-.941,-.531,1.24,.121,.296,teal,n=24)
 for j,col in enumerate([rose,ink,gold,W]):
  a=j*.5*pi
  tube((-.945,-.531,1.23),(-.945+.102*cos(a),-.531+.105*sin(a),1.554+.047*j),.016,col,n=6)
 G('rug')
 box(.78,-1.538,.048,3.62,1.311,.048,'286a8a',.02)
 for i in [-1,1]:
  for y in [.487,.53]:box(.78,-1.538+i*y,.076,3.355,.021,.014,cream)
  box(.78+i*1.654,-1.538,.076,.021,1.088,.013,cream)
  for j in range(16):box(.78+1.864*i,-2.109+j*.077,.066,.109,.024,.019,cream)
 person(-.59,.402,.55,teal,'host',k=1.21)
 person(.971,-1.555,-2.18,saff,'guest',z=.074,k=1.05)
 finish()
def cup(x,y,z,k,c):
 cyl(x,y,z+.18*k,.141*k,.36*k,c,.177*k,14)
 cyl(x,y,z+.381*k,.201*k,.055*k,W,n=14)
 tube((x,y,z+.394*k),(x+.051*k,y,z+.632*k),.018*k,rose,n=6)
 cyl(x,y,z+.19*k,.174*k,.068*k,cream,n=14)
def cafe():
 start('teaOrder');room()
 G('kiosk')
 box(0,1.93,1.55,6.45,.484,3.07,'ffca73',.108)
 box(0,1.65,1.718,5.84,.089,2.253,teal,.039)
 box(0,1.58,1.231,5.939,.385,.161,oak,.041)
 for t in [-1,1]:
  X=t*2.232
  box(X,1.576,2.059,1.057,.083,.977,'f3ba79',.036)
  box(X,1.523,2.059,.975,.032,.891,'196260',.021)
  for j in range(3):
   box(X-.062,1.501,2.293-.244*j,.507,.009,.021,'d9f1e7')
   box(X-.109,1.501,2.205-.244*j,.405,.009,.018,'95d3c6')
   ball(X+.336,1.5,2.252-.244*j,.064,.012,.064,[saff,rose,W][j],10,5)
 for i in range(8):cup(-2.38+i*.308,1.519,1.317,.883,palette[i])
 for i in range(10):
  x=-2.93+i*.65;c=W if i%2 else orange
  box(x,1.459,3.062,.653,1.419,.259,c,.052)
  ball(x,.796,2.923,.326,.14,.312,c)
 G('counter')
 box(0,-.1,.524,5.57,.98,1.01,'e9643d',.083)
 box(0,-.1,1.061,5.78,1.136,.108,'ffe1a4',.044)
 for i in range(16):box(-2.552+i*.341,-.597,.554,.109,.046,.758,'f1875b')
 G('drinks')
 for i in range(3):cup(-2.38+i*.373,-.19,1.117,1,palette[i])
 cup(.035,-.22,1.117,1.19,'edaa2f')
 plant(2.336,.009,1.117,.98)
 person(-.48,.831,.34,'73ccca','host',k=1.18)
 person(.55,-1.262,-2.19,'eac04e','guest',k=1.134)
 finish()
def city(invite):
 start('invite' if invite else 'direction');room()
 G('street')
 box(0,0,.022,6.77,4.725,.065,'91bc68' if invite else 'd4c7b6',.022)
 if not invite:
  box(0,-1.555,.087,6.71,1.387,.061,'506479')
  for i in range(7):box(-2.99+i*.91,-1.569,.12,.445,.076,.012,W)
  for i in range(7):box(-1.16,-.973-i*.191,.13,.789,.102,.035,W)
  for j,(x,w,h) in enumerate([(-2.145,1.972,2.432),(-.219,1.557,3.47),(1.862,2.312,2.87)]):
   box(x,1.342,h*.5+.055,w,1.531,h,[rose,'4099ac','e2a64d'][j],.056)
   box(x,1.342,h+.078,w+.148,1.719,.167,cream,.037)
   for g in range(2 if j==1 else 1):
    for i in range(3):
     xx=x+(i-1)*w*.291
     box(xx,.535,1.778+g*.944,w*.218,.082,.614,'fdf5dc')
     box(xx,.486,1.792+g*.944,w*.179,.03,.539,'245571')
   box(x,.492,.568,.81,.106,.987,ink,.038)
   box(x,.327,1.16,1.169,.689,.135,teal,.037)
  G('sign')
  cyl(1.67,-.549,1.14,.05,2.25,ink)
  box(1.574,-.571,2.226,1.269,.124,.271,blue,.048)
  box(1.856,-.571,1.867,1.046,.124,.258,teal,.042)
  path([(1.119,-.641,2.225),(2.037,-.641,2.225)],.025,W)
  path([(1.275,-.641,2.299),(1.1,-.641,2.225),(1.275,-.641,2.151)],.024,W)
  path([(1.529,-.641,1.867),(2.213,-.641,1.867)],.025,W)
  path([(2.082,-.641,1.934),(2.23,-.641,1.867),(2.082,-.641,1.8)],.024,W)
  maple(-2.66,-.207,.086,1.968,False);maple(2.69,-.259,.086,1.75,False)
 else:
  box(0,-1.12,.078,6.78,1.99,.045,'efd5a2')
  for j in range(4):
   box(.008,.78,.738+j*.122,3.53,.088,.096,'c47739')
   box(.008,.693-j*.118,.571,3.53,.1,.071,'c47739')
  for j in [-1,1]:
   for y in [.613,.361]:box(j*1.322,y,.309,.083,.073,.538,ink)
   maple(2.05*j,1.449,.062,2.861,j<0)
   pine(2.666*j,.569,.061,2.06)
   plant(2.723*j,-1.356,.09,.784)
  G('sign')
  for j in range(5):
   t=j*1.46;v=1.961+.28*cos(t);w=.753+.16*sin(t);h=2.427+.2*sin(t*1.7)
   tube((1.496,.731,.708),(v,w,h),.009,ink,n=5);ball(v,w,h,.273,.273,.317,palette[j])
 person(-.655,-.301,1.107,'1a947f','host',z=.072,k=1)
 person(.551,-.433,-1.046,'f8b141','guest',z=.072,k=1)
 finish()
if __name__=='__main__':library();cafe();city(False);city(True)


def reader():
 start('reader')
 G('lectern')
 box(0,.17,.18,6.66,1.843,.32,ink,.158)
 box(0,.17,.361,6.58,1.768,.064,gold,.031)
 box(0,.17,.448,6.514,1.66,.115,walnut,.049)
 for i in [-1,1]:
  box(i*2,.34,1.15,.35,.387,1.528,'80502d',.061)
  tube((i*2,.32,1.872),(i*2,.81,.473),.076,gold)
 for i in range(2):
  box(0,-.711,.148+i*.101,6.375,.016,.015,gold)
 G('volume')
 for i in [-1,1]:
  a=-.117*i
  def b(u,y,z,w,d,h,c,r=0):
   box(i*u*cos(a)-y*sin(a),y*cos(a)+i*u*sin(a),z,w,d,h,c,r,a)
  b(1.798,.129,2.823,3.613,.223,4.62,'225470',.081)
  b(1.797,-.004,2.823,3.499,.052,4.531,'dc994c',.023)
  b(1.757,-.135,2.823,3.391,.31,4.414,'efd9b5',.077)
  for j in range(8):b(1.735,-.049-.031*j,2.823,3.513-j*.013,.016,4.438-j*.005,'fff1d4' if j%2 else 'e9c490')
  b(1.739,-.302,2.823,3.409,.041,4.347,'fff6e1',.015)
  for j in range(2):b(1.685,-.363,4.91-j*.049,3.097,.023,.011,gold)
  b(1.685,-.361,.809,3.063,.025,.014,gold)
  b(3.467,-.08,4.39,.272,.105,.44,rose if i==1 else '259381',.022)
 cyl(0,.001,2.827,.199,4.575,'1a4e63')
 cyl(0,-.298,2.824,.053,4.489,'c09861',n=8)
 for z in [1.032,1.235,4.417,4.619]:cyl(0,0,z,.221,.09,gold)
 G('bookmark')
 box(2.579,-.527,4.975,.264,.108,.352,rose,.033,-.1)
 box(2.576,-.683,4.829,.257,.047,.55,'ed5d42',.021,-.1)
 tube((2.578,-.713,4.7),(2.578,-.736,4.7),.061,gold,n=18)
 finish()
def station():
 start('gridstand')
 G('stand')
 for i in [-1,1]:
  box(i*2.99,0,.13,1.391,1.53,.25,ink,.075)
  box(i*2.99,0,.263,1.338,1.404,.044,'679aca',.019)
  box(i*2.99,0,.333,1.219,1.155,.104,'385a81',.049)
  for j in [-1,1]:
   cyl(i*2.99+j*.43,-.39,.389,.055,.021,gold)
 box(0,0,.457,8.45,.601,.26,'1e405e',.074)
 box(0,-.273,.508,8.22,.064,.069,'48bfd2',.026)
 for i in range(31): box(-3.871+i*.258,-.306,.395,.015,.013,.088 if not i%5 else .046,'e8f4f6')
 for i in [-1,1]:
  box(i*4.198,.042,3.506,.084,.14,6.11,'6685ac',.029)
  for z in [.522,6.481]:
   box(i*4.193,.019,z,.167,.186,.174,'294b6c',.034)
   tube((i*4.192,-.106,z),(i*4.191,-.061,z),.049,gold)
 box(0,.028,6.493,8.431,.137,.11,'6584a2',.048)
 box(0,-.037,6.507,8.261,.021,.021,'d2eafa',.005)
 for s in [-1,1]:
  box(4.179*s,-.035,3.504,.016,.022,5.93,'dceafe',.006)
  for z in [.522,6.481]:
   box(4.192*s,-.107,z,.056,.018,.012,'885c37')
 box(2.79,-.454,.612,1.921,.353,.059,ink,.029)
 for i,c in enumerate(['2976e5','e76a22','166873']):
  x=2.19+.53*i
  tube((x-.213,-.561,.681),(x+.213,-.561,.681),.046,'e7f5ff',n=14)
  tube((x+.107,-.561,.681),(x+.234,-.561,.681),.049,c,n=14)
 finish()
if __name__=='__main__':reader();station()

# Separate native workspaces for editing and inspection, with a shared light rig.
if __name__=='__main__':
 titles={
  'riverSnow':'语文 · 江雪','tower':'语文 · 登鹳雀楼','night':'语文 · 枫桥夜泊','mountain':'语文 · 山行','bird':'语文 · 鸟鸣涧',
  'library':'英语 · 图书馆借书','teaOrder':'英语 · 点单','invite':'英语 · 邀请','direction':'英语 · 问路',
  'reader':'语英 · 双页阅读架','gridstand':'数学 · 互动坐标架'
 }
 rig=bpy.data.collections.new('影棚灯光')
 for name,xyz,watts,scale,tint in [
  ('主光',(-4,-5,8),772,5,(1.0,.94,.85)),
  ('补光',(5,-3,4),361,4,(.81,.9,1.0)),
  ('轮廓光',(0,5,6),811,3,(.76,.9,1.0))
 ]:
  src=bpy.data.lights.new(name,'AREA');src.energy=watts;src.size=scale;src.shape='DISK';src.color=tint
  lamp=bpy.data.objects.new(name,src);lamp.location=xyz
  lamp.rotation_euler=(Vector((0,0,1))-Vector(xyz)).to_track_quat('-Z','Y').to_euler()
  rig.objects.link(lamp)
 world=bpy.data.worlds.new('晴光')
 world.color=(.75,.856,.972)
 for i,col in enumerate(list(scene.collection.children)):
  S=scene if i==0 else bpy.data.scenes.new(col.name)
  S.name=f'{i+1:02d}   '+titles[col.name]
  if i:
   scene.collection.children.unlink(col);S.collection.children.link(col)
  S.collection.children.link(rig);S.world=world
  body=bpy.data.cameras.new(S.name);body.type='ORTHO';body.ortho_scale=12.3 if col.name=='gridstand' else 10.4
  cam=bpy.data.objects.new('相机 · '+titles[col.name],body)
  S.collection.objects.link(cam);S.camera=cam
  S.render.resolution_x=1500;S.render.resolution_y=1024;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
  direction=(.145,-1,.063) if i>=9 else (-.28,-1,.446) if i>=5 else (.19,-1,.371)
  point=(0,0,3.2 if i>=9 else 1.58 if i>=5 else 1.09)
  cam.location=Vector(point)+Vector(direction)*12
  cam.rotation_euler=(-Vector(direction)).to_track_quat('-Z','Y').to_euler()
  S['WebGL']=col.name+'.glb'
  S['Usage']='请在界面右上角的场景菜单切换模型。演示文字、题目、动态曲线由交互脚本在运行时绘制。'
 for obj in bpy.context.selected_objects:obj.select_set(False)
 readme=bpy.data.texts.new('00 · 使用说明')
 readme.write('赛博老爸AI教具　/　语文、英语、数学\n\n右上角场景菜单内有 11 个可单独编辑的模型场景。各场景附有照明和正交相机。\n\n语文五篇唐诗和英语四段对话各有独立的微缩场景。语文与英语另有双页阅读架，数学采用互动坐标架。书页排版、批注、字幕和函数图形等内容随教学参数在网页中绘制，Blender 源件展示可编辑的实体模型。\n\n文本编辑器另附 atelier.py，便于了解建模方法。若需重建，请将脚本另存至新目录，再从命令行运行。')
 source=bpy.data.texts.new('atelier.py')
 source.write(Path(__file__).read_text())
 prefs=bpy.context.preferences
 prefs.filepaths.save_version=0
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    view=area.spaces.active
    view.overlay.show_overlays=False
    view.shading.color_type='MATERIAL';view.shading.show_cavity=True;view.shading.cavity_type='WORLD'
    view.region_3d.view_rotation=scene.camera.rotation_euler.to_quaternion()
    view.region_3d.view_distance=13.2
    view.region_3d.view_location=(0,0,2)
    view.region_3d.view_perspective='ORTHO'
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'ClassroomMiniatures.blend'),compress=True)

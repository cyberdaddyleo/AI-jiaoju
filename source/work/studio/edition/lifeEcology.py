"""Botanical comparisons, body plans and geographic cross sections."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from animalAtlas import *
from earthworks import hills,fb,patch,strata,billet,fir,smooth,coppice,shingle,warmth,hydro,foam
from atlasLand import mosaic
def eco(key,title,view=(.28,.483,1),fit=1.041,level='初中',group='生态'):
 o=body(key,title,view,fit,level,group);o.info['ecology']=True;return o
olive='6a9134';rock='8e6545';wood='84412a';gold='d38a19';sage='74b05c';riverBlue='167caa'
def groveBranch(q,size,shrink=.863,color='814420'):
 tube(q,lambda t:size*(1-(1-shrink)*t),color,11,5)
def basemat(z,w,h,d,base='604538'):
 box((0,0,z),(w,d,h),tissue(base),.091,kind='rock',rounds=4)
 box((0,0,z-.489*h),(w-.051,d-.05,.043),'daa95c',.021,kind='gold')

def gardenSnail():
 o=eco('gardenSnail','蜗牛 · 螺旋贝壳与腹足',(-.768,.378,1),1.027,group='动物')
 part('螺旋贝壳','观察螺层由壳顶向外逐渐增大的形态。贝壳保护着柔软的内脏，外套膜参与形成贝壳。',(.652,-1.004,1.034),(.729,.218,.779),'824221','resin')
 O=V((.548,.036,.571));W=rot(.162,-.167,.11)
 def rim(a,u,d=0):
  theta=lerp(pi*6.65,-1.986,u);t=tau*a
  h=exp(-(1-u)*3.376)
  s=h**1.021
  x=1.244*cos(theta);z=.988*sin(theta)
  y=.086-.874*(1-h)**1.13
  r=.658*s+.063
  ra=(r+d)*(1+.006*sin(88*u)+.007*sin(8*t+8*u))
  return O+W@V((h*x+ra*cos(t)*cos(theta),y+1.253*ra*sin(t),h*z+ra*cos(t)*sin(theta)))
 def ochre(a,t):
  v=a*tau
  u=v+.062*cos(36*t+sin(v*6))+.012*sin(96*t)
  k=.039*cos(10*u+22*t)
  c=gradient(['4d2d18','f5bb65','bf692d','e5a041','c45b18','57311f'],.5+.498*cos(u))
  for a0,delta in [(.175,.044),(.334,.017),(.407,.021),(.722,.028),(.833,.039),(.977,.019)]:
   q=abs(u/tau-a0)
   c=mix(c,'64301d',unit((delta-q)*228))
  return tint(c,1+.124*sin(482*t+2*cos(v))+.096*cos(t*123+5*v)+k+.077*sin(179*t))
 grid(131,253,rim,ochre,True,False)
 for i in arcs(.428,.999,74):
  pipe([rim(t,i,.006)for t in arcs(0,1,55)], .0045,'a77743',5,True)
 pipe([rim(t,1)for t in arcs(0,1,88)],.071,'ffddac',11,True)
 for k in [0,1]:
  grid(79,8,lambda t,x:rim(t,k).lerp(sum([rim(v,k)for v in [0,.25,.5,.75]],V())/4,x),tissue('372118'),True)
 part('外套膜边缘','观察壳口附近的一圈柔软组织。模型省略内部器官，展开时可辨认外套膜与壳的位置关系。',(-.537,-.557,-.138),(-.491,-.096,.324),'b07337','pearl')
 ball((-.143,0,-.336),(.944,.663,.537),tissue('c29b60'),30,17,rot(.051,-.101,0))
 for k in [0,1]:
  pipe([rim(h,1-.019*k,-.094-.083*k)-X*.043 for h in arcs(0,1,61)],.064,'a6793f'if k else 'f5d590',9,True)
 part('腹足','腹侧宽大的肌肉质结构。观察边缘起伏，通过肌肉的波状运动和黏液的配合完成爬行。',(.874,-.654,-.785),(.079,-.026,-.491),peacock,'wax')
 profile=linesample([(-2.331,.084,-.716),(-2.082,.427,-.604),(-1.374,.523,-.511),(-.543,.621,-.457),(.509,.686,-.492),(1.663,.471,-.598),(2.431,.284,-.823),(3.099,.029,-1.007)],9)
 def foot(a,t):
  x,w,z=interpol(profile,t)
  h=(z+1.099)*.5;u=tau*a;r=.851+.217*cos(2*u)
  p=V((x,w*sgnp(cos(u),.687)*r,z-h+h*sgnp(sin(u),.714)))
  return p+Z*(.018*sin(x*19+2*u))*(1-.62*sin(u))
 ball((-2.309,0,-.907),(.113,.093,.193),tissue('b27746'),13,9)
 grid(47,97,foot,lambda u,t:gradient(['c28a51','b78346','a6743c','eac887','ead69c'],u))
 for s in [-1,1]:
  for u in [.493,.526,.555]:
   a=u if s<0 else 1.5-u
   pipe([foot(a%1,v)for v in arc(.008,.993,113)],.012,'daa86b' if u!=.526 else '87512b',5)
  for i in range(233):
   u=rnd(.324,.475)
   pp=foot(u if s<0 else .5-u,rnd(.097,.943))
   ball(pp,(rnd(.023,.085),.021,rnd(.021,.054)),R.choice(['e7b86a','bb8144','967444','916036']),7,5)
 part('头部','腹足前方与头部相连。把蜗牛转向自己，找前后两对触角。',(-2.234,-.341,-.193),(-.562,0,-.039),'955323','pearl')
 tube([(-1.432,0,-.793),(-1.816,0,-.418),(-2.268,-.054,-.119)],.41,'b47c4d',26,9)
 ball((-2.208,0,-.159),(.482,.494,.389),tissue('c49358'),32,17)
 for s in [-1,1]:
  for _ in range(63):
   u=rnd(-1.4,1.461);v=rnd(-1.237,.981)
   pos=V((-2.208-.48*cos(u)*cos(v),.494*s*sin(u)*cos(v),-.157+.399*sin(v)))
   bead(pos,rnd(.009,.017),R.choice(['c28743','ae773b','dbb777']))
  tube([(-2.526,.16*s,-.322),(-2.659,.109*s,-.254),(-2.69,0,-.253)],.023,'825134',8)
 for i in [0,1]:
  part(['长触角和眼','短触角'][i],['此类陆生蜗牛的眼位于一对较长触角的顶端。拖动可观察伸缩方向。','位置靠下的一对触角较短，能帮助蜗牛感知周围环境。'][i],[(-2.733,-.491,.847),(-2.956,-.474,-.191)][i],(-.779,0,.666 if not i else -.092),teal if not i else rust,'resin',minor=i==1)
  for s in [-1,1]:
   a=V((-2.334,.21*s,.01)if not i else (-2.519,.23*s,-.213))
   b=V((-2.779,.533*s,1.074)if not i else(-3.069,.523*s,-.242))
   tube([a,a.lerp(b,.617)+Z*(.157 if not i else .079),b],lambda t:(.111-.039*sin(pi*.813*t))*(1 if not i else .771),'a6753f',13,10)
   ball(b,.144 if not i else .103,tissue('c6a266'),18,11)
   if not i:pupil(b+V((-.059,-.018,.061)),.092,V((-.758,-.601,.734)),'765228')
 teach(o,'软体动物 蜗牛 腹足 触角 贝壳 外套膜','图中蜗牛两只眼的位置在哪里？','软体动物的身体柔软。此类蜗牛的头部长有两对触角，腹面有肌肉质的足。',['长触角顶端','短触角顶端','贝壳两端'],'长触角顶端可见眼，腹足是爬行时主要的运动结构。',['转到前侧，找两对触角的相对位置。','上下拖动触角看伸缩，比较两者的长度。','打开分层视图，观察贝壳和外套膜边缘。'],[knob('feelS','触角伸出',0,100,94,'%'),knob('slideS','腹足运动相位',0,360,0,'°')],[['两对触角',dict(feelS=97,part=4)],['触角收回',dict(feelS=19,part=5)],['贝壳与腹足',dict(part=1,layer=92)]],'上下拖长触角 · 左右拖腹足 · 点贝壳展开',first=4)



def earthwormBody():
 o=eco('earthwormBody','蚯蚓 · 体节与肌肉层',(-.302,.369,1),1.026,group='动物')
 def loc(t,a=0,extra=0):
  x=6.54*(t-.5)
  y=.837*sin(t*tau*1.2+.756)-.138
  z=-1.884+.217*sin(t*1.93*tau+.94)+.289*exp(-t*15)
  pitch=V((6.54,.837*1.2*tau*cos(t*tau*1.2+.756),.217*1.93*tau*cos(t*1.93*tau+.94))).normalized()
  side=pitch.cross(Z).normalized();up=side.cross(pitch)
  p=V((x,y,z));w=.222*(unit(1.111*sin(pi*t)**.188)+.167*exp(-((t-.303)/.057)**4))*(1+.056*sin(15*t))
  return p+(side*cos(a)+up*sin(a))*(w+extra)
 part('体节','外部体节像一串连续的环。运动时，相邻区域的粗细和长短交替改变。下方示意波形，身体整体位置固定以便比较。',loc(.622,.215),(.115,-.239,-.499),blood,'pearl')
 for i in range(91):
  if 23<=i<=29:continue
  h=i/91
  def point(u,v):return loc(h+v/91,u*tau,.014*sin(pi*v)-.004)
  grid(18,5,point,lambda u,v:tint(gradient(['9f4a3d','8f4139','af6752','d69581','b46654'],u),.723+.36*sin(pi*v)))
  if i==0 or i==90:continue
  for s in [0,1]:
   for g in range(2):
    a=-.356+g*.163;iflip=pi-a if s else a
    p=loc(h+.005,iflip,.009)
    brush([p,loc(h+.008,iflip-.028,.024),loc(h+.009,iflip-.046,.047)],.007,'f0c28a',4)
 ball(loc(.002,-.26,-.053),(.089,.07,.067),'9f4433',12,8)
 part('环带','成熟蚯蚓前端附近可见较宽、颜色稍浅的一段，称为环带。可用它辅助辨认前后端。',loc(.289,.483,.021),(.115,-.239,-.499),'a85e23','resin')
 grid(39,39,lambda u,v:loc((23+7*v)/91,u*tau,.018*sin(pi*v)),lambda u,v:tint('d98e64',1+.097*cos(47*v+u*tau)))
 for g in [23,30]:pipe([loc(g/91,a,.005)for a in arcs(0,tau,43)],.011,'e8ac80',7,True)
 # transverse section through an intestinal segment, dorsal above, axial direction Y
 center=V((.079,.131,.736))
 def ringZ(a,r,y):return center+V((r*cos(a),y,r*sin(a)))
 def wall(a,b,c,d,f):
  for z in [-.509,.509]:
   grid(109,3,lambda u,v:ringZ(u*tau,lerp(a,b,v),z),tissue(c),True,z<0)
   for k in [a,b]:pipe([ringZ(t,k,z)for t in arcs(0,tau,101)],.016,d,7,True)
  for k in [a,b]:
   grid(89,24,lambda u,v:ringZ(tau*u,k,v*1.018-.509),tissue(f),True,k==b)
 part('环形肌','体壁内靠外的环形肌沿周向环绕。环形肌收缩时，相应体节变细、变长。',ringZ(2.182,1.377,-.512),(-.777,.064,.433),'c13e2f','wax')
 wall(1.205,1.427,'f29e7a','ffdbac','96513f')
 for j in range(5):
  r=1.21+.037*j
  pipe([ringZ(t,r,-.511)for t in arcs(0,tau,91)],.017,'b74239'if j%2 else 'f17b6c',6,True)
 for h in arc(-.495,.487,21):pipe([ringZ(t,1.427,h)for t in arcs(0,tau,75)],.012,'bf7965',5,True)
 part('纵肌','内侧的纵肌沿身体前后方向排列。纵肌收缩时，相应体节变粗、变短。转到侧面可见纵向排列。',ringZ(.756,1.102,-.556),(.521,-.574,.326),crimson,'pearl')
 for i,a in enumerate(arcs(0,tau,54)):
  p=ringZ(a,1.081,0)
  ball(p,(.151,.582,.076),tissue('dd6454'),13,11,rot(0,-a,0),.731)
  ring(p-Y*.548,(.112,.049),.009,'ffc3a2',15,6,mat=rot(0,-a,0)@rot(x=pi*.5))
  for h in [-.034,.034]:
   tube([ringZ(a+h,.941,y)for y in [-.321,.001,.332]],.019,'f59d77',7)
 part('体腔','体壁和消化管之间有充满液体的体腔。模型将后半部涂成蓝绿色，方便看清前方的空间。',ringZ(3.971,.757,.381),(-.249,.711,.187),teal,'resin',minor=True)
 grid(69,4,lambda u,v:ringZ(tau*u,lerp(.412,.989,v),.392),tissue('61b6af'),True,True)
 part('肠','在横切示意中，肠位于中央附近。肠壁向腔内突起的褶皱有助于增大内部表面积。',(.46,-.391,.539),(.259,-.89,-.163),'d37a2e','pearl')
 def fold(t,r,y):
  a=t*tau
  return ringZ(a,r-.273*exp(-((t-.25)/.054)**2)*(r/.559),y)
 for r in [.393,.572]:
  grid(96,11,lambda u,v:fold(u,r,v-.5),tissue('f1aa5c'),True,r>.42)
 for y in [-.504,.504]:
  grid(97,6,lambda u,v:fold(u,.391+.18*v,y),blended('ffe39a'),True,y<0)
  for r in [.39,.559]:pipe([fold(t,r,y)for t in arcs(0,1,97)],.013,'e2793c',8,True)
 for i,a in enumerate(arcs(0,1,48)):
  ball(fold(a,.562,.014),(.051,.513,.053),R.choice(['f2aa53','dd7629','fad178']),10,6)
 part('背血管与腹神经索','示意上方为背侧。红色为主要血管，黄色表示靠腹面的神经索，位置经过简化。',ringZ(1.571,.607,-.451),(.407,-.112,.177),blood,'resin',minor=True)
 for h,r,c in [(.624,.091,'b71b33'),(-.682,.07,'d63929'),(-.85,.081,'f6bc3e')]:
  p=center+Z*h
  cyl(p,r,1.122,c,Y,17,.011)
  if h>-.824:cyl(p-Y*.572,r*.661,.018,tint(c,.446),Y,16,.006)
  else:ball(p,(.141,.281,.124),'f6c45d',16,9)
 teach(o,'蚯蚓 环节动物 体腔 肌肉 环带 纵肌 环形肌 刚毛 蠕动','蚯蚓某处体节的环形肌收缩而纵肌舒张，这部分通常怎样改变？','环形肌收缩，体节变细长。纵肌收缩，体节变粗短。刚毛可辅助固定。',['变细、变长','变粗、变短','保持原长且加粗'],'体腔内的液体很难被压缩，体壁肌肉的交替收缩有助于形成蠕动。',['从环带附近找前端，观察连续体节。','分层观察一个肠段的放大横切面，区分环形肌与纵肌。','慢放蠕动的局部形变，观察粗、细变化移动的方向。'],[knob('pulseE','蠕动相位',0,360,71,'°'),knob('waveE','形变幅度',0,100,64,'%')],[['静止观察',dict(waveE=0,part=1)],['横切分层',dict(layer=87,part=2)],['体节形变',dict(pulseE=158,waveE=100,part=0)]],'左右拖动体节 · 点肌肉层分解 · 转动看横切面',first=2)



def parachuteSeed(p,normal,scale=1,cnt=42,detail=True):
 W=align(normal);P=lambda x,y,z:V(p)+W@V((x,y,z))*scale
 l=1.26
 tube([P(0,0,0),P(0,0,.187),P(0,0,.441),P(.052,0,l)],lambda t:scale*(.011+.054*exp(-((t-.299)/.184)**2)), '9b642d',9,5)
 for j in range(cnt):
  a=tau*j/cnt
  D=rnd(.416,.692)
  q=rnd(.172,.353)
  def stem(t):return P(.052+D*cos(a)*t,D*sin(a)*t,l+q*t-.079*t*t)
  pipe([stem(t)for t in arc(0,1,7 if detail else 3)],scale*(.0082 if detail else .014),R.choice(['83a7c2','c2bdad','9c9c87','c6c095','7b9890']),5)
  if detail:
   for k in range(6):
    b=.237+.112*k
    line=stem(b)
    brush([line,stem(b+.036)+Z*.013,stem(b+.059)+Z*(.026*(1 if k%2 else -1))],.0036,'a6b1a9',4)
 for j in range(5):
  a=j*tau/5
  brush([P(.066*cos(a),.066*sin(a),h)for h in arc(.136,.459,9)],.012*scale,'d49848',4)
def windSeeds():
 o=eco('windSeeds','果实和种子 · 三种传播结构',(.097,.37,1),1.058,group='植物')
 B=V((-2.327,0,.419))
 part('蒲公英果序','每个带冠毛的小单位是一枚瘦果，果实内含种子。果序上只绘制了部分果实，以便观察着生方式。',B-Z*.382,(-.478,0,.133),'64734a','wax')
 tube([B-Z*2.051-X*.152,B-Z*1.366+X*.034,B],lambda t:.073-.019*t,olive)
 ball(B,(.312,.316,.291),tissue('b06832'),25,15)
 for i in range(34):
  a=i*2.39996423;z=(i+.5)*1.666/34-.666
  n=V((cos(a)*sqrt(1-z*z),sin(a)*sqrt(1-z*z),z))
  parachuteSeed(B+n*.227,n,rnd(.502,.603),11,False)
 for j in range(9):
  a=tau*j/9
  bigleaf(B-Z*.137,(.367*cos(a),.367*sin(a),-.45),.088,'386529','92ac49',ribs=3,filaments=False)
 part('冠毛与瘦果','放大后可见细毛向外伸展，能增加空气阻力，让瘦果更容易随风传播。',(-1.149,-.841,1.656),(-.059,-.384,.67),'8b5a24','pearl')
 parachuteSeed((-1.491,-.774,.411),V((.259,-.104,.959)),1.063,58)
 part('槭树的翅果','果皮向外延伸形成薄翅。分离后的翅果下落时可以旋转。演示只比较姿态，不模拟真实风速。',(.768,.08,.621),(.048,0,-.251),'b55c19','resin')
 def maple(p,h,s,index=1):
  p=V(p);w=rot(.096,-h,.056)
  def point(x,z,k):return p+w@V((x*s,k*s,z*s))
  ball(point(0,0,0),(.319*s,.139*s,.258*s),tissue('c94624'),23,13,rot(0,-h,0))
  tube([point(-.191,.081,0),point(-.273,.061,0),point(-.316,.111,0)],.023,'a72311',8,5)
  def fl(t,u):
   return point(1.793*t,.285*sin(pi*t)+(.186+.292*t)*sin(pi*t**1.492)**.519*(2*u-1),.226*sin(pi*t)-.113*t*u)
  grid(42,14,fl,lambda t,u:gradient(['8b1e1a','e95023','ff8e2c','d74114','942422'],.467*t+.533*u),False)
  for k in [0,1]:
   pipe([fl(t,k)for t in arc(0,1,41)],.026*s,'ad3923'if not k else 'f3a032',7)
  for k in range(21):
   u=k/20
   path=[fl(t,.053+.921*(u*t**.511))-.006*Y for t in arc(.048,.991,24)]
   brush(path,.009*s,'f8bc52',5)
  for k in range(8):
   x=.268*cos(tau*k/8)
   brush([point(x,-.186,-.066),point(x+.071,.046,-.131),point(x+.024,.136,-.068)],.007,'ff9934',6)
 maple((.113,0,.037),1.432,1.009)
 maple((.348,0,.126),.698,.934)
 part('牛蒡的钩刺','带钩的总苞可以附着在动物体毛上，帮助携带里面的果实。放大看钩刺的弯曲方向。',(2.576,-.706,.212),(.658,-.068,.147),'64702d','pearl')
 p=V((2.647,-.01,.241))
 ball(p,.626,tissue('786524'),26,19)
 for i in range(128):
  a=2.399964*i;t=(i+.5)/64-1
  d=V((cos(a)*sqrt(1-t*t),sin(a)*sqrt(1-t*t),t))
  w=d.cross(Z).normalized()
  h=rnd(.867,1.031)
  path=[p+.491*d,p+.704*d+.039*w,p+d*h,p+d*(h+.036)+w*.071,p+d*(h-.039)+w*.119]
  tube(path,lambda q:.014+.061*(1-q)**2,R.choice(['a98b2a','7f8225','7a6817','69902d','8b7419']),7,4)
  ball(path[-1],.017,'dfae43',6,4)
 tube([p-Z*.323,p-Z*.926,p-Z*1.487-X*.177],.06,olive)
 part('附着放大','单根钩刺与几根模拟体毛的相对位置。拖动钩刺，观察弯钩靠近细丝时会在哪里被挡住。',(1.721,-.552,-1.248),(.035,-.269,-.489),'a36a27','resin',minor=True)
 tube([(.681,-.529,-1.538),(1.229,-.527,-1.171),(1.702,-.525,-1.197),(1.849,-.482,-1.441),(1.693,-.458,-1.647)],lambda t:.144-.116*t,'a5882d',15,9)
 part('体毛示意','比较钩刺与冠毛，前者利于暂时附着，后者利于借风传播。',(2.182,-.682,-1.612),(.416,-.017,-.517),'623823','wax',minor=True)
 for i in range(11):
  q=V((1.969+i*.028,-.735+rnd(-.12,.123),-1.876))
  tube([q,q+V((-.141,.226,.389)),q+V((-.18,.531,.711))],lambda t:.029-.021*t,'744431' if i%2 else 'b4894d',6,6)
 teach(o,'植物 种子 果实 风力传播 动物传播 槭树 蒲公英 牛蒡','哪种结构适合暂时附着在动物体毛上？','冠毛和翼有助借风传播。带钩结构利于附着，以动物为传播媒介。',['牛蒡带钩的总苞','蒲公英的冠毛','槭树果实的薄翅'],'钩能勾住体毛，风媒果实主要借助冠毛或翼随气流移动。',['从蒲公英果序中找到一枚带冠毛的瘦果。','左右拖动冠毛，观察薄翅转动。','点牛蒡，再看下方放大的钩与体毛。图中各结构比例不同。'],[knob('floatS','随风运动',0,100,11,'%'),knob('hookS','钩刺靠近',0,100,48,'%')],[['冠毛',dict(floatS=0,part=1)],['风力传播',dict(floatS=77,part=2)],['附着',dict(hookS=96,part=4)]],'左右拖瘦果或翅果 · 点钩刺放大看附着',first=1,layers=False)



def strawberries(p,w):
 p=V(p)
 def at(u,v):
  a=u*tau
  r=w*.816*(1.161-v*.628)*max(.0001,sin(pi*v))**.585*(1+.027*sin(8*a+.393))
  return p+V((r*cos(a),r*sin(a),-w*(v*2.128)))
 grid(43,34,at,lambda u,v:gradient(['ffcd52','f44323','ee2026','df1615','b0181f'],v),True,True,kind='resin')
 for j in range(7):
  for a in arcs(0,1,max(4,13-j)):
   q=at(a+(j%2*.041),.137+.116*j)
   ball(q,(.013,.012,.023),tissue('ffdbc2'),8,5)
 for j in range(6):
  t=tau*j/6
  bigleaf(p+Z*.026,(w*.882*cos(t),w*.885*sin(t),-w*.263),.071,olive,'94af3d',ribs=2,filaments=False)
def strawberryCrown(p,s=1):
 p=V(p)
 for j in range(4):
  a=j*2.312+.521
  d=V((cos(a),sin(a),0));u=V((sin(a),-cos(a),0))
  tip=p+(d*.264+Z*(.542+.269*cos(j*2.23)))*s
  tube([p,p.lerp(tip,.426)+Z*.061,tip],.029*s,'92a234',8,5)
  for i in [-1,0,1]:
   q=a+.973*i
   v=V((cos(q),sin(q),.431+.503*cos(q)))
   pos=bigleaf(tip,v*(s*(.711-.226*abs(i))),.225*s,'326725','8cbc3e',-.031,.134,5,.094,i==0)
def newShoots():
 o=eco('newShoots','新植株 · 匍匐茎与叶缘芽',(.121,.451,1),1.045,group='植物')
 part('草莓母株','草莓的三出复叶从短缩的茎上长出。对比果实表面的小颗粒与伸向一旁的匍匐茎。',(-2.223,-.131,.077),(-.301,.133,.28),pine,'pearl')
 A=V((-2.271,.093,-.625))
 strawberryCrown(A,1.494)
 for j in [-1,1]:
  b=A+V((.398*j,-.587,.906-.089*j))
  tube([A,A.lerp(b,.591)+Z*.398,b],.022,olive,8,5)
  strawberries(b,.31 if j==1 else .236)
 part('果实内的种子','草莓表面一个个小颗粒是瘦果，每个瘦果里通常有一粒种子。上方示意放大的瘦果和其中的种子。',(-.426,-.139,1.302),(-.217,-.173,.653),rust,'wax')
 p=V((-.437,.003,1.369))
 def achene(u,v):
  a=pi*u;t=v*pi
  return p+V((.269*cos(a)*sin(t),.222*sin(a)*sin(t),.432*cos(t)))
 grid(29,32,achene,tissue('cc712c'),False,True)
 for i in [0,1]:pipe([achene(i,t)for t in arc(0,1,33)],.034,'ffd074',9)
 ball(p-Y*.039,(.178,.156,.337),tissue('ffe9ba'),24,15,rot(0,.12,.04))
 tube([p+V((.139,-.123,-.174)),p+V((-.009,-.181,-.113)),p+V((-.054,-.164,.13))],.034,'c99343')
 part('匍匐茎','从母株基部向一旁横向伸长的是茎。沿这条茎寻找节，可以看见相连的子株。',(-1.131,-.468,-.268),(0,-.311,-.128),'8d6b22','resin')
 B=V((.057,-.114,-.602))
 tube([A,A+V((.261,-.537,.113)),(-1.377,-.532,-.237),(-.479,-.433,-.374),B],.044,'b6883c',11,8)
 for i in range(4):
  x=-1.376+i*.031
  tube([(x,-.532,-.237),(x+.011,-.691,-.169),(x+.041,-.664,-.083)],.012,olive)
 part('子株','在匍匐茎的节上长出新根与叶。图中子株与母株暂时保持相连。',(.058,-.121,.034),(.241,-.123,.128),teal,'pearl')
 strawberryCrown(B,.889)
 for j in range(9):
  a=tau*j/9
  b=B+V((.426*cos(a),.437*sin(a),-.243))
  curve([B,B.lerp(b,.491)-Z*.063,b],lambda t:.021-.016*t,'efca83',7)
 part('叶缘芽','落地生根类植物的叶片边缘可长出小植株。与草莓比较，这里的新植株着生在叶上。',(2.336,-.529,.661),(.283,-.094,.279),pine,'resin')
 C=V((1.881,.121,-.582))
 D=C+V((.256,0,.791))
 tube([C,C+Z*.432,D],.069,'4f8034')
 loc=bigleaf(D,(.57,.016,1.552),.813,'418756','a1ba72',-.074,.034,8,.063,axis=(0,1,0))
 for j in [-1,1]:
  bigleaf(C+Z*.441,(j*.774,.072,.032),.284,'49874c','87b35f',j*.66,.113,6,.05)
  pipe([loc(u,j)for u in arc(.017,.988,56)],.018,'a9473c',6)
  for t in [.169,.344,.522,.724,.89]:
   p=loc(t,j)
   d=V((-.116*j,-.042,.078))
   tube([p,p+d],.019,'783f2b',6)
   for k in [-1,0,1]:
    ball(p+d+V((.051*k,-.016,.006)),(.064,.042,.131),tissue('81be49'),12,8,rot(.059,.496*k,-.112*j))
   for k in [0,1]:branch([p,p+d*.283-.089*Z,p+V((.033,-.041-.075*k,-.17))],.007,'dba95b',5,3)
 part('土面与根','草莓的子株与母株都能形成根。土面以下的根只保留局部轮廓供定位。',(-.061,-1.039,-.917),(.036,0,-.46),'915228','rock',minor=True)
 soilSlab((-.927,.017,-.661),4.247,1.964,.667)
 nursery(2.23,.126,-.493,.826,'c9542a')
 teach(o,'植物 叶缘芽 匍匐茎 草莓 落地生根 营养繁殖 有性生殖 无性生殖','草莓的匍匐茎和落地生根的叶缘芽分别涉及什么器官？','草莓用匍匐茎，落地生根可在叶缘形成小植株。二者均属于营养繁殖的实例。',['茎和叶','根和种子','花和果实'],'观察子株实际着生的位置，横向伸展的匍匐茎属于茎，叶缘芽着生在叶上。',['从草莓母株沿匍匐茎找到子株。','上拖子株以比较大小，观察根与叶出现的位置。','转动叶片，辨认另一种小植株着生的位置。'],[knob('runnerV','子株大小',24,130,88,'%'),knob('leafV','叶片方向',-48,66,7,'°')],[['匍匐茎',dict(runnerV=38,part=2)],['节上子株',dict(runnerV=122,part=3)],['叶缘新株',dict(leafV=-32,part=4)]],'上下拖子株 · 左右转叶片 · 点瘦果看种子',first=2,layers=False)



def conePea():
 o=eco('conePea','松的球果与豌豆的荚果',(-.084,.341,1),1.038,group='植物')
 part('松球果','木质化的种鳞在球果轴上螺旋排列。球果是裸子植物的一种生殖结构，不能当作果实。',(-2.116,-.921,.114),(-.253,.051,.419),'8b4d2a','wood')
 done=localBody(o,(-2.141,0,.175),1,(.29,-.471,.154))
 def bract(p,a,b,w,l,stem,c):
  W=rot(0,-b,a)
  def sc(u,t,d=0):
   r=.358+.642*sin(t*pi*.666)**.779
   h=.038*sin(pi*u)+t*.024*cos(4*u*pi+t)
   return V(p)+W@V((l*t,(u-.5)*2*w*r,d+.081*sin(pi*t)+h+.081*t*u*u))
  for j in [0,1]:
   grid(9,9,lambda u,t:sc(u,t,-.044*j),lambda u,t:tint(c,(1-j*.26)*(.71+.258*t+.091*cos(24*u-4*t))),False)
  for j in [0,1]:
   grid(2,9,lambda u,t:sc(j,t,-.044*u),tint(c,.64),False)
  q=sc(.5,.927)
  ball(q,(w*.432,w*1.041,w*.471),blended(tint(c,1.307)),15,9,W,.736)
  q2=sc(.5,1)+W@V((.013,0,.027))
  ball(q2,(.062,.081,.065),tissue('854126'),9,6,W,.652)
  for u in [.106,.31,.653,.887]:
   brush([sc(u,t,.006)for t in arc(.183,.887,8)],.009,tint(c,1.54),4)
 tube([(0,0,-1.173),(0,0,.225),(0,0,1.166)],lambda t:.258-.221*t,'61341d',19,8)
 for j in range(91):
  a=2.39996*j;h=-1.186+j*.0249
  w=(.677+.326*cos(2.281*h))*(1.02-.193*h)
  q=V((.121*cos(a),.121*sin(a),h))
  bract(q,a,.112+.298*(h+1.19),w*.282,.837*w,.063,R.choice(['a75522','8b4c21','a36a38','a0693a','945126']))
 tube([(0,0,-.773),(0,.08,-1.497),(.661,.154,-1.851)],.109,'643119',9,6)
 for j in range(36):
  p=V((.076,.087,-1.424));a=tau*j/36
  q=p+V((cos(a)*1.157-.421,sin(a)*.917,rnd(-.426,.49)))
  curve([p,p.lerp(q,.367)+Z*.192,q],lambda t:.034-.032*t,R.choice(['377124','4d8029','5b9635','75ba48']),5,5)
 done()
 part('种鳞放大','单片种鳞放大展示，朝向球果轴的一面可见种子。把种子移开，找出着生的位置。',(-.263,-.468,-.628),(.083,-.219,-.415),rust,'wood')
 origin=V((-.221,-.374,-.821))
 done=localBody(o,origin,1.74,(0,-1.388,1.572))
 bract((0,0,0),0,0,.394,1.061,.101,'cd8436')
 done()
 part('裸露的种子','图中松树的两枚种子附着在种鳞上，外部没有果皮包裹。薄翼有助传播。',(-.437,-.812,-.361),(.27,-.521,.451),'7d4222','resin')
 for s in [-1,1]:
  a=origin+V((.213*s,-.393,.442))
  ball(a,(.159,.119,.254),tissue('7b4322'),19,13,rot(0,s*.159,-.162))
  bigleaf(a+Z*.171,(.161*s,.076,.794),.127,'d3ac72','ecc890',.088,.134,4,.04,axis=Y)
 part('荚果外壁','果皮由子房壁发育而来。豌豆荚的果皮沿两条缝线裂开，种子成熟前由果皮包裹。',(1.823,.122,1.192),(.481,.172,.086),pine,'wax')
 C=V((2.055,-.046,0))
 def pod(a,t,s=1):
  r=.093+.53*sin(pi*t)**.625+.021*sin(11*pi*t)
  x=cos(a)*r+.321*sin(pi*t)
  return C+V((x-.261-.391*(t-.5),s*.871*r*sin(a),-1.73+3.371*t))
 def skin(s):
  grid(31,61,lambda u,t:pod(pi*u,t,s),lambda u,t:tint('55aa37'if s<0 else '9ace5d',.952+.129*sin(31*t)+.126*cos(4*pi*u)),False,s>0)
  for a in [0,pi]:
   pipe([pod(a,t,s)for t in arc(0,1,54)],.036,'c4df60',7)
  for j in range(21):
   t=.096+.738*j/21
   brush([pod(u*pi,t+.087*u,s)+Y*s*.006 for u in arc(.062,.932,13)],.006,'deea7a',5)
 skin(1)
 tip=pod(0,1)
 tube([tip-X*.068,tip-X*.108+Z*.17,tip+X*.079+Z*.411],lambda t:.069-.027*t,'61921a',9,4)
 for s in [-1,1]:bigleaf(tip-X*.06+Z*.023,(.555*s,.057,.382),.221,'428336','a6cb45',.116,.081,5,.016,True,axis=Y)
 tube([pod(pi,0),pod(0,0)-Z*.091,pod(0,0)+X*.197-Z*.166],lambda t:.057-.041*t,'7c9b31',7,5)
 part('豌豆种子','剥开荚果后能看到一列种子。种子由胚珠发育而来。',(2.039,-.201,.157),(.021,-.476,.106),'43852c','resin')
 for j in range(6):
  t=.137+j*.143
  p=pod(pi*.5,t);p.y=-.008
  w=.241-.045*abs(j-2.5)**1.11/4
  ball(p,(w,w*.929,w*1.017),tissue('78bc28'),26,15,rot(.041,.251,.193),e=.877)
  ball(p+V((-.165,-.099,.014)),(.04,.051,.078),tissue('d5dd7d'),12,8)
  tube([p-X*.147,p-X*.211+Y*.037,pod(.863*pi,t)],.038,'b5d85b',7,4)
 part('另一半果皮','转动观察两片果皮。开合为方便比较种子内外位置的演示动作，未表现成熟开裂的全过程。',(1.912,-.579,.163),(0,0,0),'54882c','pearl',minor=True)
 skin(-1)
 teach(o,'裸子植物 被子植物 松树 球果 裸露的种子 果实 豌豆 荚果','区分被子植物与裸子植物的关键证据是什么？','松树的种子裸露。豌豆的种子成熟前由果皮包被。',['有没有果皮包被种子','有没有绿色的叶','有没有种子'],'两者都产生种子。裸子植物的种子不被果皮包裹，被子植物具有果实。',['转动松球果，观察螺旋排列的种鳞。','拖动放大的种子，找出种子的着生面。','移开和合上豌豆荚的前半片果皮，对照有没有果皮包被。'],[knob('podG','荚果打开',0,100,86,'%'),knob('coneG','松籽分离',0,100,18,'%')],[['荚果闭合',dict(podG=0,part=5)],['种子位置',dict(podG=95,part=4)],['种鳞对照',dict(coneG=87,part=2)]],'向右拖果皮 · 向上拖松籽 · 双击放大种鳞',first=2,layers=False)



def leafyCluster(p,w,c,n=18,scale=1):
 ball(p,(w,w*.897,w*.743),lambda a,h:tint(c,.75+.314*h+.129*cos(27*a+5*h)+.071*sin(27*h+6*a)),n=10,m=7,e=.863,warp=lambda u,v,q:V(q)*(1+.078*sin(19*u+21*v)+.049*sin(25*u-41*v)),kind='wax')
 for j in range(n):
  a=rnd(0,tau);b=rnd(-1.098,1.343)
  d=V((cos(a)*cos(b),.91*sin(a)*cos(b),.751*sin(b)))
  x=V(p)+d*w*.847
  v=V((cos(a+.851),sin(a+.851),rnd(-.736,.64)))
  y=x+v*w*.273*scale+d*w*.197
  l=w*rnd(.122,.261)*scale
  q=(v+d).normalized().cross(Z).normalized()*l
  t=x.lerp(y,.554)+Z*.037*scale
  g=tint(c,rnd(.944,1.511))
  geo([x,t-q,t-Z*.019,t+q,y],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],[g,tint(g,.868),g,tint(g,1.204),g],False,kind='wax')
def deciduous(p,H,tones,n=12):
 p=V(p)
 def axis(u):
  return p+H*V((.031*sin(5*u),.034*(cos(5*u)-1),u))
 w=H*.047
 pipe([axis(t)for t in arc(0,.944,21)],lambda t:w*(.836*(1-t)**.849+.347*exp(-t*16)+.131),blended('70462e'),12,kind='wood')
 for a in arcs(0,tau,9):
  d=V((cos(a),sin(a),0))
  brush([axis(t)+d*w*(1.014*(1-t)**.834+.378*exp(-t*16))for t in arc(0,.694,11)],w*.069,'855538',5,'wood')
  curve([p+d*w*.29+Z*w,p+d*w*1.228+Z*.079,p+d*w*2.413-Z*.019],lambda t:w*(.417-.33*t),'683e21',7,3,kind='wood')
 for j in range(n):
  a=j*2.399+H*.931
  t=.291+.554*j/n
  start=axis(t)
  rad=(.19+.099*sin(5*t))*H
  u=V((cos(a),sin(a),0));v=Z.cross(u)
  q=start+rad*u+H*Z*rnd(.155,.331)
  mid=start.lerp(q,.45)+H*(.021*v-.028*Z)
  curve([start,mid,q],lambda f:w*(.534-.461*f),blended('805033'),8,4,kind='wood')
  main=R.choice(tones)
  for r in [-1,0,1]:
   e=q+rad*(.271*v*r-.374*abs(r)*u)+.011*Z*r
   if r:bar(mid,e,w*.156,'6a4828',7,'wood')
   leafyCluster(e,H*rnd(.081,.135),tint(main,rnd(.961,1.117)),14)
def herb(p,h,tone='a2b23f',flower=False,n=6):
 p=V(p)
 for j in range(n):
  a=2.396*j
  v=V((cos(a),sin(a),0));d=Z.cross(v)
  w=rnd(.094,.188)*h
  rise=rnd(.514,1.079)*h
  slant=rnd(.33,.988)*h
  def loc(t,u):
   return p+v*t*slant+d*(u-.5)*w*sin(t*pi)**.73+Z*(rise*sin(t*pi*.681)-.212*t*t*h)
  grid(5,2,loc,lambda t,u:mix('3a641b',tone,.127+.593*t+.19*abs(2*u-1)),False,kind='pearl')
 if flower:
  b=p+Z*h*1.243
  bar(p,b,.011,'5a7b23',6,'pearl')
  for i in range(5):
   a=tau*i/5
   ball(b+V((.058*cos(a),.057*sin(a),0)),(.063,.038,.024),tissue('fff2d5'),7,4,rot(0,-.186,a))
  bead(b+Z*.024,.04,'fdb927')
def forestLayers():
 o=eco('forestLayers','森林群落 · 空间分层与季相',(.463,.519,1),1.036,'高中')
 def H(x,y):return .037+.236*y+.318*hills(x,y,3)+.218*sin(x*1.387)*cos(y*.76)
 def base(x,y):return V((x,y,H(x,y)))
 def draw(c,x,y,h):return warmth(mix('785927','87982d',unit(.587+.344*fb(x,y,1.198)+.224*h)),x,y)
 part('土层与枯落物','土面有枯枝和落叶，土层内外有多种生物。旋转观察不同斑块的分布差异。',(-.822,-2.199,-.866),(.021,.08,-.513),'905327','rock',minor=True)
 mosaic(H,lambda x,y,z:draw(None,x,y,z),-1.213,['583627','814637','b4754e','af8560','6d4a2a','5e3d26'],n=72,m=51)
 for j in range(142):
  x=rnd(-2.953,2.941);y=rnd(-2.073,2.013)
  z=H(x,y)
  a=(x,y,z+.037)
  ball(a,(.146,.052,.02),R.choice(['eab444','ad722f','6d6026','b9631f','8d4922','635928']),7,4,rot(0,.092,j*2.399))
 for x,y,q in [(1.882,-1.632,.45),(-.551,.274,.249),(-1.737,-1.65,.244),(1.599,.741,.426)]:
  for j in range(6):
   a=j*2.455;r=q*rnd(.45,.93);u=x+q*cos(a);v=y+q*sin(a)
   shingle(u,v,H(u,v)+r*.25,r,R.choice(['6b745e','817f68','716447','908163']))
 part('乔木层','乔木的树冠在上层展开。拖开树冠层后，比较树下和空地可见的植物。',(-1.817,.366,3.761),(.076,.456,.993),pine,'wood')
 for i,(x,y,s) in enumerate([(-1.91,1.108,3.838),(.018,1.568,4.013),(1.977,1.171,3.128),(-2.462,-.347,2.727)]):
  deciduous(base(x,y)-Z*.104,s,['397022','669626','458e25','6f982a','498d29']if i%2 else['4c8321','54842c','347323','85a73d'],9 if i<3 else 7)
 part('灌木层','灌木从基部附近分枝，常处在较低的木本植物层。森林类型不同，实际分层会有差异。',(1.768,-.396,1.079),(.487,-.332,.591),'7d872d','wood')
 for j,(x,y,h)in enumerate([(1.832,-.354,1.111),(.415,.122,.905),(-.921,-.049,.938),(-2.22,-.979,.722),(2.327,.285,.951)]):
  p=base(x,y)
  for i in range(8):
   a=2.396*i
   q=p+h*V((.292*cos(a),.338*sin(a),rnd(.612,1.081)))
   curve([p,p.lerp(q,.347)-Z*.064,q],lambda t:.042-.027*t,'734822',7,4,kind='wood')
   leafyCluster(q,h*.251,R.choice(['567a17','65952e','608022','437533']),16,1.362)
   for k in range(5):
    bead(q+h*V((.117*cos(k),-.234,.086*sin(k))),.036,R.choice(['b52322','e85d23','ff9d22']))
 part('草本层','草本植物多在林下或空地生长。对照草本和灌木的茎，不能只按高度作分类。',(-.233,-1.546,.038),(-.331,-.427,.167),'688128','pearl')
 for j in range(106):
  x=rnd(-2.831,2.841);y=rnd(-1.984,1.638)
  p=base(x,y)
  herb(p-Z*.017,rnd(.205,.661),R.choice(['8fab34','84cd5c','b5ca3c','7faa4c']),j%6==1)
 herb(base(-.233,-1.546),.687,'bcb438',True)
 part('地表苔藓','苔藓可在阴湿处贴近地表生长。不同层次的植物共同构成群落的一部分。',(.913,-1.836,-.198),(.164,-.623,.006),'11774d','wax')
 for i,(x,y)in enumerate([(-1.092,-1.32),(.916,-1.812),(1.109,-1.561),(2.643,-1.32)]):
  for k in range(21):
   u=x+rnd(-.364,.341);v=y+rnd(-.243,.237)
   ball(base(u,v),(.196,.167,.093),tissue(R.choice(['8fb521','91b737','689221','527d27','8fa936'])),9,5)
   for m in range(3):
    p=base(u,v)+V((.084*cos(m*2.21),.071*sin(m*2.21),.078));q=p+Z*rnd(.042,.155)+X*.026
    bar(p,q,.005,'876127',5,'wood')
    ball(q,(.017,.018,.034),'e5a529',7,4,rot(.171,.611,.09))
 teach(o,'群落结构 垂直结构 水平结构 季节变化 森林 乔木 灌木 草本 苔藓','同一处森林中，乔木、灌木、草本由高到低分布，主要体现群落的什么结构？','垂直结构看分层，水平结构看斑块，季相看同一地点随季节的变化。',['垂直结构','群落的物种总数','单个个体的生长速度'],'同一地段不同高度的群落结构有差异。图中分层为示例，秋色只表现部分落叶树的叶色变化。',['旋转森林，从侧面找出树冠、灌木和草本。','上下拖动乔木，看林下的斑块分布。','切换夏秋，比较季相变化与空间分层的区别。'],[knob('liftF','抬起上层',0,100,9,'%'),knob('fallF','乔木秋色',0,100,22,'%'),pick('viewF','展示范围',['完整群落','林下','地表'])],[['夏季林地',dict(fallF=0,part=1)],['秋季林地',dict(fallF=96,part=1)],['地表观察',dict(viewF=2,part=4)]],'上下拖乔木分层 · 左右拖灌木换叶色 · 点地表看下层',first=1,layers=False)


def heron(o):
 # Deliberately asymmetric stance. Knees concealed under the body, intertarsal joints bent to the rear.
 inkblue='243653';slate='7498b1';cream='fcf9ed'
 for s in [-1,1]:
  hip=V((1.603+.161*s,-.201+.176*s,1.513))
  heel=V((1.787+.142*s,-.221+.176*s,.907))
  foot=V((1.487+.297*s,-.33+.228*s,.121))
  bar(hip,heel,.056,'746333',13);bar(heel,foot,.042,'635e2c',12)
  ball(heel,(.069,.063,.093),'766126',13,8)
  for j in [-1,0,1,3]:
   q=V((-.335,.194*j,-.047))if j!=3 else V((.161,.043,-.044))
   curve([foot,foot+q*.241+Z*.023,foot+q,foot+q*1.08-Z*.032],lambda v:.034-.021*v,'90702c')
 ball((1.608,-.227,1.589),(.771,.427,.412),tissue('dae5e1'),37,19,rot(.182,.207,.151))
 for s in [-1,1]:
  ball((1.492,-.211+.204*s,1.339),(.209,.148,.244),blended('dbe3dd'),17,11,rot(0,-.118,0))
  # folded wing, different rows of primaries and coverts
  ball((1.728,-.154+.249*s,1.665),(.71,.235,.323),tissue('879fad'),26,17,rot(.021,.236,.124))
  for row in range(3):
   for i in range(8-row):
    a=V((1.204+row*.039+.035*i,-.193+s*(.461+.034*row-.007*(i-4)**2),1.553+.057*i+.014*row))
    b=a+V((1.249-.278*row+.018*i,.118-s*.294,-.232-.031*i+.111*row))
    quill(a,b,.117-.014*row,slate,'253f5a'if not row else ['324666','456b7d','8cb6bd'][row],inkblue,Y*s+.163*Z,.019,detail=2)
 for i in range(7):quill((1.817,-.161,1.559),(2.646,-.359+i*.064,1.259+.042*cos(i)),.107,'475973','283a51',inkblue,Z,.055,detail=3)
 tube([(1.26,-.292,1.578),(1.071,-.388,1.551),(.947,-.454,1.804),(1.073,-.486,2.124),(1.002,-.536,2.292),(.749,-.623,2.446)],lambda t:.137+.137*(1-t)**2,cream,21,7)
 for s in [-1,1]:
  for i in range(5):
   t=i/4
   q=V((.808+.052*t,-.419+.125*s,.0))
   facet(q+Z*(1.994-.139*t),q+X*(.168+.062*t)+Z*(1.822-.329*t),.023,(.09,.016*s,-.023),'304569')
  for j in range(7):
   a=(1.027,-.316+.19*s,1.661+.027*j)
   b=(1.482+.081*j,-.324+.249*s,1.267+.067*j)
   quill(a,b,.054,'c5d5d9','d9e8e1','809db4',Y*s,-.021,detail=1)
 ball((.691,-.63,2.429),(.347,.174,.206),tint2(cream,.031),32,18,rot(0,.052,.201))
 for s in [-1,1]:
  eye=V((.521,-.657+.13*s,2.449))
  tube([eye,(.687,-.631+.152*s,2.527),(.841,-.595+.101*s,2.538),(1.021,-.523+.087*s,2.515),(1.423,-.404+.064*s,2.346)],lambda t:.057*(1-t**2.9)+.003,inkblue,9,4)
  pupil(eye,.059,V((-.32,s,.22)),'f5b223')
  for i in range(3):
   facet((.858,-.578+.116*s,2.53+.026*i),(1.483+.055*i,-.437+.128*s,2.253+.072*i),.015,(0,.092*s,.173),inkblue)
 tip=V((-.452,-.897,2.091))
 for s in [-1,1]:
  a=V((.48,-.698,2.374+.043*s))
  curve([a,a.lerp(tip,.233)+Z*.026,a.lerp(tip,.712)+Z*.017,tip],lambda u:.063*(1-u)**.791+.003,'dd8910'if s<0 else'fbba39',12,7)
  bar((.38,-.713+.062*s,2.381),(.235,-.771+.059*s,2.355),.008,'783c18',6)
def pondRoles():
 o=eco('pondRoles','池塘里的生产者、消费者与分解者',(.173,.408,1),1.019)
 def H(x,y):
  k=y+.16*sin(x*2)-.31*x
  return -1.273+1.651*smooth(-.49,1.053,k)+.118*fb(x,y,2)+.079*sin(y*2-x)
 def color(x,y,z):
  c=gradient(['356a62','569d83','9c9e6b','b89e59','7d9b32','728425'],(z+1.293)/1.859)
  return warmth(c,x,y)
 part('水和底泥','水体、矿物质、光照等属于非生物环境。即使移走图中的生物，水体也不能独立完成所有物质转化。',(.159,-2.2,-1.384),(0,0,0),'387879','rock',minor=True)
 mosaic(H,color,-1.782,['493434','6f4543','ac7645','926448','8a6546','957547'])
 for i in range(132):
  x=rnd(-2.923,2.932);y=rnd(-2.046,1.995);q=rnd(.046,.172)
  shingle(x,y,H(x,y)+.023,q,R.choice(['57604c','936c42','c6ae85','617062','a9875e']))
 for x,y in [(1.399,-.553),(1.841,-.108),(1.301,-.14),(1.628,-.319),(2.243,-.559),(2.537,.014)]:
  shingle(x,y,-.171,.473,'728487')
 part('水生植物','睡莲的叶片浮在水面，香蒲的叶片挺出水面。它们能利用光能合成有机物，属于生产者。',(-1.93,-1.243,.227),(-.521,-.482,.425),pine,'wax')
 for j,(x,y,r) in enumerate([(-1.677,-1.559,.545),(-2.55,-1.23,.384),(-.853,-1.73,.263)]):
  lilyPad(V((x,y,.048)),r,-1.384+.87*j)
  curve([(x+.136,y,H(x,y)),(x+.095,y+.063,-.474),(x,y,.056)],.019,'5e852b',8,6)
 lilyBlossom(V((-1.956,-1.192,.118)),.692,9)
 for i in range(24):
  x=rnd(-2.67,2.721);y=rnd(.006,1.954)
  if x<.911 and .128<y<1.56:continue
  h=rnd(.46,1.218)
  herb((x,y,H(x,y)-.062),h*.59,R.choice(['4d9c3b','acb63c','b8c649','87b535']))
 for x,y in [(-2.851,.004),(-2.452,-.13),(-2.282,.036),(-2.131,-.136),(2.496,1.524),(2.784,1.195),(2.644,.998),(.158,1.738),(.337,1.73),(.598,1.79)]:
  p=V((x,y,H(x,y)-.14));q=p+Z*rnd(1.025,1.685)+X*.133*cos(7*x)
  bar(p,q,.025,'6d9124',7)
  ball(q-(q-p)*.2,(.065,.065,.238),tissue('804321'),14,12,align(q-p),.524)
  herb(p,.835,'9eba33')
 part('鱼','鱼通过取食获得有机物，是消费者。拖动鱼，观察水下活动和岸边活动的空间关系。',(-.193,-1.987,-.615),(-.148,-.723,-.214),'c4631b','resin')
 done=localBody(o,(.043,-1.731,-.659),.393,(.042,.062,-.129));carpBody(o,False);done()
 for j in range(3):
  x=-.82-.064*j
  for k in range(6):
   z=-.59+.081*k+.014*sin(k)
   ball((x-.036*cos(j*7+k),-1.65+.088*j+.08*sin(k*3),z),rnd(.015,.042),'96f3fe',9,6,kind='ice')
 part('苍鹭','观察长腿和长喙。苍鹭可以捕食鱼类，它也属于消费者。模型突出角色关系，生物没有使用同一比例尺。',(1.53,-.517,1.708),(.831,.214,.47),'2c6188','pearl')
 heron(o)
 part('腐生真菌','在枯木上生活的腐生真菌属于分解者，能分解木材中的有机物。露在外面的是子实体，菌丝可深入木材。',(-1.581,1.098,1.393),(-.42,.417,.71),'b5491e','pearl')
 done=localBody(o,(-1.637,1.181,.739),.412,(.081,-.081,-.271))
 piece(5,"wood");logSlab((0,0,0),4.539,1.55,1.183);piece(4,"pearl")
 for x,y,h,r in [(-1.032,.009,1.461,.594),(.351,-.116,1.831,.754),(1.278,.065,1.162,.541),(-.379,-.634,.918,.362)]:
  fungusStem((x-.137,y,.36),(x,y,h+.126),.143)
  toadHat(x,y,h,r,'c65c24',.136,.153,n=.296)
 done()
 part('枯木','枯木是生物遗体，含有有机物。判断角色要看它现在是不是活的生物，再想它怎样得到有机物。',(-2.241,1.066,.669),(-.315,.25,-.062),wood,'wood',minor=True)
 part('水面','从侧面看水下的鱼和沉积物。点击切换透明度，观察睡莲的叶柄向水下延伸。',(2.21,-2.183,-.213),(.421,-.17,.211),riverBlue,'ice',minor=True)
 box((0,0,-.694),(6.129,4.399,1.442),'37bed8',.032)
 for x,y,w in [(1.48,-.361,.898),(-1.872,-1.225,.827),(.039,-1.192,.966),(.878,-1.818,.927),(-1.767,-1.298,.988)]:
  for a in [0,pi]:
   if y<-.5 and x>0 and a==pi:continue
   brush([(x+.896*w*cos(t),y+.563*w*sin(t),.041)for t in arc(a+.35,a+2.363,21)],.011,'b6f8ff',5,'resin')
 teach(o,'生态系统 食物关系 分解者 生产者 消费者 池塘 湿地','露出水面的睡莲、游动的鱼和枯木上的腐生真菌，分别是什么角色？','依据获得有机物的方式区分角色。水、底泥等非生物成分也是生态系统的组成部分。',['生产者、消费者、分解者','分解者、生产者、消费者','消费者、分解者、生产者'],'睡莲能通过光合作用制造有机物，鱼靠取食，腐生真菌分解枯木。不能把所有真菌一概归为分解者。',['分别点睡莲和苍鹭，比较它们怎样获得有机物。','左右拖动鱼，换到侧面观察水面上下。','双击放大枯木上的真菌，区分枯木和分解者。'],[knob('swimP','鱼的位置',0,100,45,'%'),pick('seeP','水体',['清透','加深','隐去']),pick('lookP','苍鹭',['观察','俯身'])],[['水上水下',dict(part=1,seeP=0)],['观察取食',dict(swimP=61,part=3,lookP=1)],['岸边枯木',dict(part=4,seeP=2)]],'拖动鱼 · 轻点苍鹭俯身 · 点水面切透视',first=3,layers=False)


def palmetto(x,y,z,w,dx):
 p=V((x,y,z))
 def trunk(t):return p+w*V((dx*t*t,.081*t,1.004*t))
 pipe([trunk(t)for t in arc(0,1,26)],lambda v:w*(.081-.047*v+.009*cos(94*v)),tissue('864525'),12,kind='wood')
 for t in arc(.055,.964,14):
  ring(trunk(t),(.082-.046*t)*w,.006*w,'a76c3e',13,5,trunk(t+.011)-trunk(t-.011),'wood')
 for j in range(13):
  a=j*2.399
  q=V((cos(a),sin(a),0));v=Z.cross(q)
  fac=1-j*.039
  def base(t):
   return trunk(1)+w*(q*(.654*fac*t)+Z*(.591*t-.866*fac*t*t))
  pipe([base(t)for t in arc(0,1,14)],lambda t:w*(.022-.019*t),'93af32',6)
  for k in arc(.061,.937,14):
   c=R.choice(['5a9c32','73b337','5e8928','4c9828','6ba426','468434'])
   for s in [-1,1]:
    def frond(t,u):
     return base(k)+w*(v*(.175*fac*t*sin(pi*k)**.761*s)+q*(.116*t+.023*sin(t*pi)**.53*(2*u-1))-Z*(.113*t*t+.046*abs(2*u-1)*sin(pi*t)))
    grid(4,2,frond,lambda t,u:tint(c,1.167-.247*t-.163*abs(u-.34)),False,kind='wax')
  if j<5:ball(trunk(.95)+w*q*.077,(w*.065,w*.06,w*.074),tissue('a7761d'),10,7)
def islandStrait():
 o=eco('islandStrait','陆桥与海峡 · 地理隔离',(.302,.763,1),1.032,'高中','遗传')
 def center(x):return .148*sin(2.821*x)
 def H(x,y):
  d1=(x+1.721)**2/1.65+(y+.121)**2/2.35
  d2=(x-1.633)**2/1.527+(y-.015)**2/2.612
  d=min(d1,d2)
  ridge=.007+.32*x*x-2.653*(y-center(x))**2
  low=-.863+.198*hills(x,y,3)
  high=.774-.122*d-.91*smooth(.319,1.627,d)+.134*smooth(.22,.969,d)*fb(x,y,3)
  if abs(x)<1.504:high=max(high,ridge)
  high+=1.105*exp(-((abs(x)-1.834)**2*4.618+(y-.834)**2*4.696))*(.74+.436*hills(x,y,4))
  return max(low,high)
 def pigment(x,y,z):
  g=gradient(['156ca7','2dccbb','edd37d','fed38a','f1ca74','d1a857','95b94a','599534','59563e','7a7162','af9c79'],unit((z+.568)*.49))
  return warmth(g,x,y)
 part('岛上生境','假想的两处陆地环境。先降低水位，找到原先的联系通道。颜色和地形只帮助判断陆地范围。',(-1.595,.906,1.494),(0,0,0),pine,'rock',minor=True)
 mosaic(H,pigment,-1.215,['594038','885135','b5794e','d89c62','dea968','b67538'],136,106)
 for s in [-1,1]:
  for j in range(45):
   x=rnd(.784,2.625)*s;y=rnd(-1.256,1.315)
   if H(x,y)<.371 or(abs(x)<2.43 and -.871<y<.285):continue
   if j%2:herb((x,y,H(x,y)-.013),rnd(.132,.285),'8da731',j%5==0)
   else:shingle(x,y,H(x,y),rnd(.044,.16),R.choice(['605643','9b7856','a69273','93866a']))
  for j,(x,y,t)in enumerate([(2.398,.541,1.327),(2.478,.229,.799),(1.093,.627,.878)]):
   if j==2 and s==1:continue
   palmetto(x*s,y,H(x*s,y)-.065,t*(1+.151*s),(1 if j==0 else -1)*.189*s)
  for j in range(16):
   x=s*rnd(1.18,2.11);y=rnd(-1.119,-.872)
   if H(x,y)>.463:herb((x,y,H(x,y)-.017),rnd(.13,.25),'85aa2c',j%4==0)
 part('海峡','水位升高，狭窄陆桥被淹没。假设这种陆生动物不能自行渡海，水面会阻隔它们沿地面交流。',(.059,-1.112,.027),(.437,-.698,.623),riverBlue,'ice')
 hydro(.007,'2aaec4',-1.142,'06548b',.831)
 for j in range(119):
  x=rnd(-2.834,2.837);y=rnd(-2.081,2.073)
  foam(x,y,.024,rnd(.037,.254),R.choice(['83dfeb','a0ece3','d2f8ef','caeeee']),.208*sin(y*4))
 part('陆桥通道','沿浅色足迹追踪个体可能走过的路径。水面下降后陆地重新连通，接触的机会可能增加。',(-.059,-.047,.032),(.271,-.413,.435),rust,'pearl')
 for j in range(17):
  x=lerp(-1.147,1.147,j/16)
  y=center(x)+.047*(-1)**j
  z=H(x,y)+.023
  a=atan(.418*cos(2.821*x))
  q=V((x,y,z))
  ball(q,(.055,.049,.021),tint2('95521c'),9,6,rot(0,-.711*x,a))
  for k in [-1,0,1]:
   dx=x+.055*cos(a)-.039*k*sin(a)
   dy=y+.055*sin(a)+.039*k*cos(a)
   ball((dx,dy,H(dx,dy)+.032),.017,'723014',7,5)
 for s in [-1,1]:
  x=1.75*s;y=-.254
  z=H(x,y)
  part('西侧种群'if s<0 else '东侧种群','两地的代表个体来自原来相通的种群。地形改变后，种群间的基因交流可能减少。' if s<0 else'仅凭两地相隔，无法断定已形成两个物种。还需要生殖隔离等方面的证据。',(x,y-.098,z+.419),(.709*s,0,.81),('87601f'if s<0 else '69611f'),'wax')
  done=localBody(o,(x,y,z-.036),.382,(0,0,.448 if s==1 else pi-.485));turtleBack();done()
  for (idx,kind,var),b in o.bodies.items():
   if idx==o.current:
    b.col=[(unit(r*1.118),unit(g*.679),unit(t*.714))if r<.932 and g>.184 and g>t else (r,g,t)for r,g,t in b.col]
 teach(o,'生物进化 地理隔离 生殖隔离 物种形成 种群 陆桥','涨水后两侧的陆生动物无法自行渡海。仅根据这个现象，能确定它们已经形成两个物种吗？','在模型假设下，海水会阻碍两地个体接触。地理隔离和生殖隔离是不同的概念。',['不能，尚缺少生殖隔离等证据','能，只要隔着水就一定是两个物种','能，两侧的动物必然属于不同科'],'模型只展示空间阻隔。还需其他证据才能判断物种是否分化。岛屿、足迹和代表个体均为假想示意，比例分别放大。',['拖低水面，从俯视方向找到两岛间的足迹。','慢慢升高水面，观察陆地相接处发生了什么。','再降低水面，区分重新接触的机会和是否属于同一物种。'],[knob('seaI','相对水位',-50,50,32,''),knob('sizeI','个体放大',62,132,103,'%')],[['低水位',dict(seaI=-36,part=2)],['水面上升',dict(seaI=29,part=1)],['个体观察',dict(sizeI=129,part=4)]],'上下拖水面 · 点陆桥降水位 · 拖个体调大小',first=1,layers=False)


# ECO
if __name__=='__main__':
 for f in [gardenSnail, earthwormBody, windSeeds, newShoots, conePea, forestLayers, pondRoles, islandStrait]:
  if active(f.__name__):f()
 publish('bio','EcologicalModels','other-')

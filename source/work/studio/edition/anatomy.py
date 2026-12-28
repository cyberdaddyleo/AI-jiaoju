"""Cutaway teaching specimens. Shapes, layers and pins share local coordinates.
Organic walls are parametric, with section rims. Static sections use baked AO.
Shapes are schematic. Disassembly offsets and tints are designed for teaching.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from botanical import *
def knob(key,label,a,b,start,unit='',step=1):return dict(key=key,label=label,min=a,max=b,step=step,start=start,unit=unit)
def pick(key,label,items,start=0):return dict(key=key,label=label,items=items,start=start)
def body(key,title,view=(.31,.38,1),fit=1.039,g='初中',group='人体'):
 return Exhibit('bio',key,title,group,g,view,fit)
def branch(pts,r,c,n=8,steps=6):
 curve(pts,lambda v:max(.004,r*(1-v*.91)),c,n,steps)
def faced(profile,columns,rows,c,reverse=False):
 grid(columns,rows,profile,c,False,reverse)
def stria(s,t):
 return .968+.034*sin(11*s+14*t)+.051*sin(6*t+28*s)+.034*sin(45*s+11*t)+.012*cos(123*s+21*t)
def arc(a,b,n=40):return [lerp(a,b,i/n) for i in range(n+1)]
def eyeGlobe():
 o=body('eyeGlobe','眼球剖面 · 远近调节',(-.354,.223,1),1.016)
 lo,hi=-pi*.529,pi*.506
 def orb(a,b,r):return (-r*cos(a),r*sin(a)*cos(b),r*sin(a)*sin(b))
 def globe(a,b,r,w,pig,lip):
  def point(t,v):return orb(lerp(a,b,t),lerp(lo,hi,v),r)
  faced(point,58,54,lambda t,v:tint(pig,stria(t,v)))
  faced(lambda t,v:orb(lerp(a,b,t),lerp(lo,hi,v),r-w),58,54,lambda t,v:mix(lip,pig,.84+.107*sin(32*t-14*v)),True)
  for j in (lo,hi):
   faced(lambda t,v:orb(lerp(a,b,t),j,r-w*v),74,2,lip,j==hi)
   for e,col in [(0,pig),(w,lip)]:pipe([orb(u,j,r-e) for u in arc(a,b,80)],.009,col,6)
  for h in (a,b):faced(lambda t,v:orb(h,lerp(lo,hi,t),r-w*v),66,1,lip,h==a)
 part('巩膜','白色的外层，保护眼球并帮助维持眼球形状。沿着它向前，能找到与角膜相接的边缘。',orb(1.44,lo,2.017),(.054,.311,.54),'50759b','porcelain',minor=True)
 globe(.713,3.018,2.062,.124,'e3edf1','f0fbff')
 for j in range(11):
  a=rnd(lo+.093,hi-.094)
  branch([orb(.78+r*.66,a+.053*sin(5*r+j),2.069) for r in arc(0,1,9)],.011,'cb777c',6)
 part('脉络膜','位于巩膜与视网膜之间，血管丰富，色素能吸收部分散射光。',orb(1.762,lo,1.89),(.12,.42,.257),'95413b','wax',minor=True)
 globe(.842,3.018,1.928,.092,'762532','983b35')
 for j in range(16):
  a=lo+.147+.205*j
  branch([orb(2.962-r*1.952,a+.054*sin(8*r+j),1.936) for r in arc(0,1,8)],.026,'db6543' if j%2 else '5c1721',6)
 part('视网膜','眼球壁内层的感光区域。观察光进入眼内后最后到达的表面。视觉最终在大脑中形成。',orb(2.35,.89,1.738),(.229,.258,-.21),'ce5216','pearl')
 globe(1.017,3.017,1.822,.091,'f38650','ffbd66')
 for j in range(9):
  a=lo+.257+j*.359
  def at(u,r=0):return orb(2.986-u*(1.64+.137*cos(j)),lerp(-.859,a,min(1,1-(1-min(1,3.39*u))**2))+sin(j+13*u)*.036+r,1.718)
  color='bf2d36' if j%3!=1 else '943243'
  branch([at(v) for v in arc(0,1,14)],.025,color,7,4)
  for s in [-1,1]:
   w=rnd(.22,.71)
   branch([at(w+.17*v,s*.13*v) for v in arc(0,1,6)],.013,color,5,3)
 part('视神经','把视网膜产生的神经信号传向大脑。神经离开眼球的视盘处没有感光细胞。',(2.561,.264,-.37),(.68,.06,-.214),'b06d23','pearl')
 ball((1.847,.188,-.21),(.197,.281,.256),'ffe9aa',28,18)
 def cable(u,a,r):
  return (1.827+u*1.406,.218+u*.205+r*cos(a),-.207-.266*u-.052*sin(pi*u)+r*sin(a))
 pipe([cable(u,0,0) for u in arc(0,1,36)],.274,'e8b789',30)
 for i in range(17):
  a=tau*i/17
  pipe([cable(u,a+.115*u,.257) for u in arc(0,1.013,22)],.043,'fada9e' if i%2 else 'e7a760',8)
  bar(cable(.986,a,.166),cable(1.005,a,.166),.031,'ffedbf',7)
 for s in [-1,1]:
  pipe([cable(u,0 if s>0 else pi,.056) for u in arc(0,1.014,19)],.044,'b93634' if s>0 else '465fb2',11)
 part('角膜','眼球前方的透明区域，保护眼睛并使入射光发生折射。',(-2.258,-.187,.337),(-.706,-.109,.063),'2483a4','ice')
 def dome(u,v,d=0):
  a=lerp(lo,hi,v);r=1.337*sin(1.51*u)
  return (-1.558-.747*(cos(1.51*u)-.061)+d,r*cos(a),r*sin(a))
 faced(dome,38,63,'8ccfea')
 faced(lambda t,u:dome(t,u,.057),38,63,'cef8ff',True)
 for k in (0,1):pipe([dome(u,k,.035)for u in arc(0,1,48)],.034,'c4f6f8',11,kind='resin')
 pipe([dome(1,k,.006) for k in arc(0,1,69)],.067,'619cba',12,kind='pearl')
 part('虹膜与瞳孔','虹膜中央的开口是瞳孔。改变入眼光线强弱，比较开口大小。虹膜调节入光量，晶状体参与调焦。',(-1.56,-.393,.761),(-.388,-.493,.241),'167680','resin')
 def radial(a,t,d=0):
  f=.482+.711*t
  return (-1.543+.205*t*t+.019*sin(7*a)+d,f*cos(a),f*sin(a))
 def iris(u,v):
  return mix('08606d','68e6cd',max(.025,.59+.21*cos(tau*36*u+2.825*v)+.17*sin(67*u*tau)+.1*sin(9*v-6*u)))
 grid(144,15,lambda u,v:radial(u*tau,v),iris)
 grid(144,6,lambda u,v:radial(u*tau,v,.061),'19535d',flip=True)
 for k in [0,1]:pipe([radial(a,k,.027)for a in arc(0,tau,123)[:-1]],.044 if not k else .065,'172d48' if not k else '197681',11,True)
 for i in range(97):
  a=i*tau/97
  brush([radial(a+.011*cos(4*t+i),t,-.012) for t in arc(.04,rnd(.55,.99),9)],.012,'a5efd2' if i%3 else '2b95a4',5)
 part('晶状体','位于虹膜后方，具有弹性。拖动晶状体左右调焦，观察看近时厚度增加、曲率增大的变化。',(-.681,-.452,-.154),(-.144,-.821,-.187),'1676b3','ice')
 ball((-.967,0,0),(.368,.871,.871),lambda u,v:mix('6fbde8','e2fbff',v),56,37)
 # The section uses an axial ellipsoid. Rotating it would change the optical axis.
 part('睫状体与悬韧带','看近时睫状肌收缩，悬韧带张力减小，晶状体更凸。看远时变化相反。',(-1.053,-.121,-1.197),(-.146,-.167,-.489),'a22b42','wax',minor=True)
 for u in arc(lo-.074,hi+.067,38):
  ball((-1.071,cos(u)*1.334,sin(u)*1.334),(.37,.089,.271),'ad3d50' if sin(u*28)>0 else 'cd604d',18,10,rot(x=u-pi/2))
  for f in [-1,1]:
   curve([(-1.05+f*.125,cos(u)*1.171,sin(u)*1.171),(-1.03+f*.081,.98*cos(u),.98*sin(u)),(-.967+f*.084,.816*cos(u-.025),.816*sin(u-.025))],.01,'ffebbb',5,4,kind='porcelain')
 part('玻璃体','晶状体与视网膜之间的透明凝胶状物质。模型只保留后半侧，便于观察视网膜和晶状体。',(.232,.594,-.68),(.23,-.656,.113),'328799','ice',minor=True)
 faced(lambda t,v:orb(.999+2.116*t,pi*(v-.5),1.676),48,46,'60b9da')
 ball((.266,.191,0),(1.31,.072,1.361),'95e8fb',49,18)
 o.study('眼球 视网膜 晶状体 瞳孔 睫状体 光路','从看远处转为看近处时，正常眼的晶状体怎样变化？','看近 · 睫状肌收缩 → 悬韧带放松 → 晶状体变凸',
 ['厚度增加，折光能力增强','瞳孔变大，晶状体不变','变薄，折光能力减弱'],
 '晶状体可改变曲率。看近时睫状肌收缩，悬韧带张力减小，晶状体变凸。调节入眼光量主要靠虹膜改变瞳孔大小。',
 steps=['旋转到眼球侧面，顺着角膜、瞳孔、晶状体找到视网膜。','保持光线强度不变，左右拖动晶状体，比较远近调节。','保持调焦位置，改变光线强弱。从正面观察虹膜中央的开口。'],
 first=6,controls=[knob('near','远景 → 近景',0,100,58,'%'),knob('light','环境亮度',0,100,54,'%')],
 presets=[['看近处',dict(near=100,part=6)],['看远处',dict(near=0,part=6)],['暗处瞳孔',dict(light=6,part=5)]],
 hint='拖动晶状体看调节 · 拖动虹膜看瞳孔 · 拖空白旋转')
 o.export()


def molarSection():
 o=body('molarSection','磨牙剖面 · 从牙冠到牙根',(.247,.327,1),1.022)
 def smooth(rows,u):
  x=unit(u)*(len(rows)-1);i=min(len(rows)-2,int(x));v=x-i
  a,b,c,d=(np.array(rows[min(len(rows)-1,max(0,k))]) for k in range(i-1,i+3))
  return (b*2+(c-a)*v+(2*a-5*b+4*c-d)*v*v+(3*b-3*c+d-a)*v**3)*.5
 def shell(fn,st,c,front,base=True):
  def at(u,v):return fn(pi*u,v)
  def fill(t,v):return tuple(lerp(x,y,t) for x,y in zip(fn(0,v),fn(pi,v)))
  faced(at,58,st,lambda u,v:tint(c,.983+.055*sin(4*u+v*7)+.016*cos(54*u+v)),False)
  if base:
   stop=1
   if st in [48,31]:stop=.359 if st==48 else .396
   faced(lambda t,v:fill(t,v*stop),30,st,lambda u,v:tint(front,1.01+.059*sin(v*6+u*2)+.022*sin(41*u+v)),st!=40)
   if stop<1:
    for a in [0,pi]:
     def fan(u,v):
      p=fn(a,lerp(stop,1,u))
      return p[0],p[1],lerp(fn(a,stop)[2],p[2],v)
     faced(fan,48,11,lambda u,v:tint(front,1.011+.049*sin(6*v)+.024*sin(11*u+v)),a==0)
   for j in (0,1):faced(lambda u,v:tuple(lerp(x,y,v) for x,y in zip(at(u,j),fill((1-cos(u*pi))/2,j))),54,5,c,j==1)
  for a in (0,pi):pipe([fn(a,t) for t in arc(0,1,st)],.011,front,7)
 def molar(a,r,z,t,d=0):
  f=1+t*.053*cos(a*4)+.013*sin(7*a)
  return (r*sgnp(cos(a),.803)*f,r*sgnp(sin(a),.772)*.789*f+d,z+t*(r*.176*cos(a*4-.199)+r*.058*cos(a)))
 def crown(rows,y):
  def geo(a,t):
   r,h,b=smooth(rows,t);return molar(a,r,h,b,y)
  return geo
 part('牙釉质','覆盖牙冠外层的硬组织。转到斜上方，观察磨牙表面隆起的牙尖和相连的沟。',(.868,-.046,1.576),(.158,0,.705),'427991','porcelain')
 edge=[(1.014,.087,0),(1.072,.265,.068),(1.23,.671,.177),(1.303,1.105,.193),(1.292,1.365,.409),(1.186,1.595,.681),(.998,1.713,.95),(.796,1.682,.994),(.642,1.579,.869),(.462,1.472,.531),(.222,1.495,.491),(.007,1.368,.124),(.02,1.128,.121),(.673,1.269,.531),(.924,1.307,.569),(1.066,1.216,.251),(1.083,.743,.159),(1.001,.263,.01),(1.014,.087,0)]
 fn=crown(edge,-.045)
 shell(fn,78,'e7f7ff','f3ffff',False)
 for k in (0,pi):
  faced(lambda u,v:tuple(lerp(x,y,v) for x,y in zip(fn(k,u*11/18),fn(k,1-u*6/18))),75,10,lambda u,v:tint('f6f3e2',.971+.033*cos(u*137)+.091*v),k>0)
 for j in range(2):
  a=pi*(j+.5)/2
  brush([fn(a+.032*sin(24*t),t) for t in arc(.287,.571,30)],.009,'c6bac0')
 part('牙本质','构成牙体主体的组织，包围牙髓，在牙冠和牙根内都能找到。',(.878,-.081,.732),(.331,-.175,.184),'b9771d','wax')
 core=crown([(.626,-.212,0),(.956,-.118,0),(1.018,.216,.02),(1.135,.761,.068),(1.126,1.126,.38),(.953,1.351,.591),(.69,1.342,.534),(.477,1.209,.251),(.221,1.197,.119),(.003,1.172,.01)],-.058)
 shell(core,48,'f5ca87','fee2a4')
 for i in range(59):
  a=i*pi/58
  branch([((.499+t*.576)*cos(a),-.073,.571+(.413+t*.382)*sin(a)-.167*cos(4*a)-t*.044) for t in arc(0,.84,5)],.009,'e7bd75',5,3)
 def socket(s):return lambda a,t:root(s,a,t)
 def root(s,a,t,d=0):
  r=.568*(1-t)**.689+.049+d
  return (s*(.531+.391*t+.119*sin(pi*t*1.5))+cos(a)*r,.826*r*sin(a)-.056,.319-1.952*t+.093*s*t)
 for s in [-1,1]:shell(socket(s),40,'ecc689','f6d499')
 part('牙骨质','这层薄组织包在牙根表面。牙周膜纤维把牙根与外侧的牙槽骨连接起来。',(-1.155,-.054,-.622),(-.403,.089,-.104),'9b754b','pearl',minor=True)
 for s in [-1,1]:
  def layer(a,t,d):return root(s,a,.167+.833*t,d)
  faced(lambda u,t:layer(pi*u,t,.047),39,41,'f3dda6')
  for a in (0,pi):
   faced(lambda u,t:layer(a,t,u*.057),2,41,'fae7bf')
   pipe([layer(a,t,.044) for t in arc(0,1,42)],.013,'fef2cf',7)
 part('牙髓','牙髓腔内有血管和神经。把牙本质向外分开，看看牙髓如何延伸到根管。',(-.365,-.131,.678),(-.043,-.677,.189),'ba3f38','resin')
 pulp=crown([(.196,-.142,0),(.571,.003,0),(.611,.359,.03),(.63,.753,.284),(.506,.771,.489),(.323,.555,.25),(.005,.533,.02)],-.105)
 shell(pulp,31,'b32741','e9675e')
 def canal(s,t):return (s*(.423+.514*t+.119*sin(pi*t*1.5)),-.092,.346-1.973*t+.093*s*t)
 for s in [-1,1]:pipe([canal(s,t)for t in arc(0,1,44)],lambda u:.127*(1-u)**.72+.026,'d0504c',14)
 part('血管和神经','从根尖附近的开口进入牙髓。红蓝线表示血管，黄色线表示神经。',(-.95,-.227,-1.847),(-.062,-.781,-.146),'a52b2d','resin')
 for j,col in enumerate(['c92642','496bbd','faba35']):
  yy=-.153
  curve([(.689*k,yy,-1.902+(j-1)*.082+sin(k*1.935)*.029) for k in range(-3,4)],.038,col,12)
  for s in [-1,1]:
   def vascular(t):
    x,y,z=canal(s,t)
    return (x+(j-1)*(.039+.021*(1-t))+.022*cos(t*12+j),y-.069-.103*(1-t),z)
   points=[vascular(u)for u in arc(0,1,16)]+[(s*.82,yy,-1.799),(s*.938,yy,-1.901+.082*(j-1))]
   curve(points,.022,col,8,3)
   for u in [-.2,0,.18]:
    x,y,z=points[0];tip=(x*.88+u,-.144,.619+.081*cos(12*u+1.613*j))
    branch([(x,y,z),(x*.95,-.152,.347),(.862*x+.372*u,-.146,.536),tip],.021,col,6)
 part('牙槽骨','容纳牙根的骨组织。观察骨内交织的小梁和牙根所在的窝。',(1.715,.057,-1.19),(.245,.163,-.478),'be7842','wax')
 box((0,.769,-1.154),(4.208,1.37,2.094),'d59571',.156,rounds=5)
 for i in range(27):
  for j in range(14):
   x=(i-13)*.148+rnd(-.031,.031);z=-.155-j*.148+rnd(-.035,.035)
   if abs(x)<1.406 and z>-1.711 and (abs(x)>min(.365,-.256-z*.465) or z>-.578):continue
   sc=rnd(.057,.087)
   ball((x,.08,z),(sc*1.11,sc*.63,sc),R.choice(['fde0a2','e6af7c','e6b487']),8,5,e=.81)
   if i<26 and j>0:
    dx=rnd(-.097,.087);w=1 if x>=0 else -1
    if j%3!=0:bar((x,.061,z),(x+dx,.069,z+.143),.031,'fed09c',6)
    if (i+j)%3:bar((x,.063,z),(x+w*.132,.069,z+.014+dx),.03,'edc58f',6)
    if R.random()>.6:bar((x,.056,z),(x-w*.078,.062,z+.112),.021,'edc58f',6)
 part('牙龈','包绕牙颈的软组织。以牙龈边缘为参照，区分露在外面的牙冠和埋入牙槽的牙根。',(1.722,-.125,.069),(.168,.451,.084),'b4495a','pearl')
 for s in [-1,1]:
  ball((1.576*s,.672,.021),(.596,.862,.267),lambda u,v:mix('c7515f','ff9990',v),34,18,e=.561)
  for j in range(19):
   x=s*rnd(1.203,2.038)
   ball((x,-.181,rnd(-.064,.084)),.014,'ec7882',7,5)
 box((0,1.226,-.064),(3.825,.716,.49),'e97773',.208,rounds=6)
 o.study('牙齿 咀嚼 牙冠 牙根 牙髓 消化系统','在牙冠和牙根中都占较大体积的硬组织是哪一层？','牙冠 · 牙釉质　牙根 · 牙骨质　主体 · 牙本质',
 ['牙本质','牙釉质','牙龈'],'牙本质构成牙体的主体。牙釉质覆盖牙冠，牙骨质覆盖牙根，牙髓腔内有血管和神经。',first=0,
 presets=[['从切面看牙根',dict(part=2,layer=25)],['追踪根管',dict(part=4,layer=68)]],
 steps=['拖动旋转，从上方观察牙尖与咬合面。','从牙冠外层向内依次点选牙釉质、牙本质和牙髓。','分开牙体与周围组织，沿血管追踪到根尖。'])
 o.export()


def skinPlate():
 o=body('skinPlate','皮肤剖面 · 排汗与散热',(.338,.423,1),1.05)
 def crease(x,y):return .033*sin(3*x+4*y)+.017*cos(7*y-x*2)
 def top(x,y):return 1.108+crease(x,y)
 def lower(x,y):return .862+.066*cos(15.24*x+1.11*sin(7*y))+.034*sin(10*y+x)
 def sheet(h1,h2,pig,edge):
  def at(x,y,t):return x,y,lerp(h1(x,y),h2(x,y),t)
  for side in (0,1):
   faced(lambda u,v:at(5.066*u-2.533,v*2.491-1.245,side),130,31,lambda u,v:tint(pig,stria(u,v)),not side)
   faced(lambda u,v:at(5.066*u-2.533,side*2.491-1.245,v),178,5,lambda u,v:mix(edge,pig,v*.773+.037*cos(34*u)),side)
   faced(lambda u,v:at(5.066*side-2.533,u*2.491-1.245,v),38,5,lambda u,v:mix(edge,pig,v*.774),not side)
  pipe([at(x,-1.247,1)for x in arc(-2.532,2.532,159)],.012,pig,6)
 part('表皮','最外侧的细胞层，形成保护屏障。表皮中没有血管。',(-1.861,-1.22,.981),(-.068,0,.464),'b95335','wax')
 sheet(lower,top,'e9926b','9f443f')
 sheet(top,lambda x,y:top(x,y)+.052,'ffbf87','f5a46c')
 for j in range(15):
  pts=[]
  for i in range(64):
   x=-2.52+i*.08;y=-1.176+.155*j+.055*sin(2.33*x+.134*j)+.014*sin(8*x+j)
   pts.append((x,y,top(x,y)+.049))
  pipe(pts,.011,'f2a371',5)
 for i in range(112):
  x,y=rnd(-2.488,2.479),rnd(-1.176,1.184)
  ball((x,y,top(x,y)+.052),(.021,.018,.007),'c67956',7,5)
 part('真皮','含有血管、感觉神经末梢、汗腺等。观察它与表皮之间凹凸起伏的交界面。',(-2.137,-1.252,-.027),(-.125,.345,.101),'ba544e','wax')
 sheet(lambda x,y:-.952+crease(x,y),lambda x,y:lower(x,y)-.012,'ed9a8d','d57168')
 for i in range(156):
  x,y=rnd(-2.524,2.42),rnd(-.879,.697)
  brush([(x+t*.115,-1.247,y+.046*sin(i*9+t*2)) for t in arc(0,1,6)],.009,R.choice(['f1aca1','e4847a']),5)
 part('皮下组织','真皮下方可见成团的脂肪细胞，能缓冲外力、储存能量并减少热量散失。',(1.937,-1.321,-1.451),(.072,.081,-.611),'ae6802','pearl')
 box((0,.002,-1.337),(5.066,2.426,.844),'e99730',.153)
 for axis in (0,1):
  for j in range(3):
   for k in range(16 if axis==0 else 8):
    for s in (-1,1):
     p=(-2.376+.315*k,1.131*s) if axis==0 else (s*2.389,-1+.295*k)
     ball((p[0]+rnd(-.044,.041),p[1]+rnd(-.034,.04),-1.061-j*.307+rnd(-.043,.043)),(rnd(.148,.212),.175,.172),R.choice(['f7ad33','ffc548','ffdc65','f9ba30']),10,8,e=.82)
 part('毛发与毛囊','毛发从毛囊内伸出皮肤。靠近毛囊的浅黄色小叶是皮脂腺，分泌物沿毛囊排出。',(-1.179,-1.499,.469),(-.48,-.346,.235),'85402c','resin')
 def hair(u,v=0):return (-.753-u*1.476+.052*sin(6*u),-1.417+.343*u+.131*sin(pi*u)+v,-.595+u*3.025)
 ball(hair(.005),(.28,.197,.312),'aa3e45',23,16,rot(y=-.21))
 pipe([hair(t) for t in arc(.009,.56,47)],lambda t:.138+.107*exp(-12*t),'c85452',23)
 for j,c in enumerate(['f78777','ffb49a','a74836']):
  pipe([hair(t,-.102-.029*j)for t in arc(.003,.569,45)],.099-.022*j,c,19)
 pipe([hair(t,-.167*max(0,1-t*1.553))for t in arc(.014,1,55)],lambda t:.068*(1-t*t*.942),'602a20',15)
 for x,y in [(-1.08,.432),(.19,.803),(1.945,-.014)]:
  z=top(x,y)
  ring((x,y,z+.051),.081,.022,'b96a52',21,7)
  curve([(x,y,z+.019),(x-.105,y+.033,z+.361),(x-.362,y+.015,z+.807),(x-.647,y-.008,z+1.082)],lambda t:.038*(1-t*.91),'6e3523',11,10)
 for j in range(14):
  a=j*2.399;b=sqrt((j+.5)/14)
  ball((-1.566+.232*b*cos(a),-1.351-b*.093,.477+.182*b*sin(a)),(.102,.093,.123),'efaf4c' if j%2 else 'ffd272',14,8)
 part('立毛肌','连接毛囊周围和浅层真皮的平滑肌。收缩时可使毛发竖起。',(-.566,-1.344,.248),(.155,-.345,.174),'a4333b','wax',minor=True)
 for i in range(-3,4):
  curve([(-.855,-1.333,-.111+i*.021),(-.601+.014*i,-1.388,.274),(-.27+.034*i,-1.327,.731)],.023,'ad3741' if i%2 else 'd55b58',7,7)
 part('汗腺','下方盘曲的部分分泌汗液，汗液沿导管到达体表。汗液蒸发时带走热量。',(1.357,-1.553,-.49),(.468,-.557,-.128),'077e96','resin')
 def winding(t):
  return (1.291+(.336+.085*cos(t*3))*cos(t),-1.407+.13*sin(t),-.446+.36*sin(3*t)+.073*sin(7*t))
 pipe([winding(t)for t in arc(.058,3.74*pi,188)],.061,'48a7bb',14)
 curve([winding(.058),(1.525,-1.45,-.134),(1.215,-1.364,.066),(1.33,-1.396,.448),(1.268,-1.318,.764),(1.23,-1.249,1.014),(1.18,-1.009,1.145)],.057,'53bec6',14,8)
 ring((1.169,-.994,top(1.169,-.994)+.053),.063,.032,'9b4e35',24,8)
 part('汗液','升高散热需求，比较汗珠和浅层血管的变化。液滴大小仅用于提示分泌变化。',(1.17,-.992,1.328),(.202,-.166,.323),'066a9a','ice',minor=True)
 for x,y,r in [(1.17,-.992,.156),(.474,-.237,.086),(1.835,.644,.113),(-.55,-.404,.062),(-1.921,-.36,.106),(.056,.448,.102),(-1.75,.88,.051),(1.921,-.841,.085)]:
  ball((x,y,top(x,y)+.058),(r,r,r*1.314),'76ddef',22,13,warp=lambda u,v,q:(q[0]*(1-.211*v),q[1]*(1-.211*v),q[2]+r*.385))
 part('真皮血管','散热需求增大时，皮肤血管舒张，更多血液流过体表附近。红、蓝两色用于区分流动方向。',(.304,-1.403,.272),(.013,-.518,.015),'b82338','resin')
 for j,col in enumerate(['b91d37','3657a0']):
  y=-1.377-j*.049
  curve([(x,y,-.893+j*.181+.043*sin(4*x)) for x in arc(-2.523,2.524,20)],.068,col,10)
  for a in [-2.067,.252,2.075]:
   pts=[(a+j*.18+sin(u*7+a*2)*.074,y,-.88+j*.17+u*1.493)for u in arc(0,1,15)]
   pipe(pts,lambda t:.049-.027*t,col,9,kind='enamel')
   x,_,z=pts[-1]
   for d in [-.13,.025,.177]:
    curve([(x,y,z),(x+d-.012*j,y,.698),(a+d+.092,y,.781),(a+d+.092,-1.399,.777)],.014,col,7,5)
   vx,_,h=pts[8]
   branch([(vx,y,h),(vx+.183,y+.023,h+.116),(vx+.194,y+.039,h+.35)],.025,col)
 part('感觉神经末梢','皮肤中有不同的感受器。黄色线表示相连的神经纤维，信号最终传向中枢神经系统。',(-1.751,-1.492,-.381),(-.261,-.831,-.151),'b07317','wax',minor=True)
 for s in (-1,1):
  x=s*(1.83 if s<0 else .826)
  curve([(s*2.439,-1.384,-1.167),(s*1.92,-1.471,-.933),(x-.113,-1.416,-.683),(x,-1.448,-.379)],.038,'ffba33',8)
  for j in range(7):
   ball((x,-1.434,-.366+.042*j),(.124*sin(.28+j*.445),.105,.046),'ffdf6a',11,6)
 o.study('皮肤 表皮 真皮 汗腺 散热 体温调节 神经','散热需求增大时，哪组变化有助于皮肤散热？','血管舒张 · 排汗增多 · 蒸发散热',
 ['皮肤血管舒张，排汗增多','皮肤血管收缩，排汗减少','表皮内毛细血管扩张'],
 '血管舒张有助于把热量带到体表，汗液蒸发带走热量。汗腺、血管主要位于真皮等较深的部位，表皮内没有血管。',first=5,
 controls=[knob('heat','散热需求',0,100,63,'%')],presets=[['寒冷环境',dict(heat=0,part=7)],['剧烈运动后',dict(heat=100,part=6)]],
 steps=['沿着皮肤切面找出表皮、真皮和皮下组织。','点选盘曲的汗腺，沿导管找到汗孔。','上下拖动汗腺，观察汗液和浅层血管的相对变化。'])
 o.export()

def vesselWalls():
 o=body('vesselWalls','血管剖面 · 静脉瓣',(.178,.573,1),1.012)
 def tube(x,r,w,palette,h1,h2,d,point=0):
  p=(x,0,0)
  def pts(u,v,k=0):
   # Window in front of each lumen, widening at mid-height.
   t=lerp(h1,h2,v)
   amount=max(0,1-abs(t/1.131)**4)
   a=-pi*.5+(tau-d*amount)*u+.5*d*amount
   s=(r-w*k)*(1+.008*cos(9*a+1.066*t)+.005*sin(14*a-t))
   return (x+s*cos(a),s*sin(a),t)
  for k in (0,1):
   faced(lambda a,v:pts(a,v,k),66,42,lambda a,v:tint(palette[k],1+.021*cos(147*a+6*v)+.014*sin(43*v+2*a)+.025*sin(4*a+7*v)),k)
   faced(lambda s,t:pts(s,k,t),66,3,palette[2],k==0)
   faced(lambda s,t:pts(k,t,s),5,42,palette[2],k==1)
   pipe([pts(k,i,0)for i in arc((-1.131-h1)/(h2-h1),(1.131-h1)/(h2-h1),86)],.011,palette[2],8)
   pipe([pts(k,i,1)for i in arc((-1.131-h1)/(h2-h1),(1.131-h1)/(h2-h1),86)],.008,palette[2],8)
  return pts
 ash=1.764
 part('动脉外膜','动脉把血液从心脏送出。先看管壁外层，再从顶部开口观察较厚的中膜。',(-2.511,-.518,.83),(-.416,.182,.138),'a3412c','pearl')
 out=tube(-ash,1.022,.116,['ce534c','95333b','ff988a'],-1.757,1.333,2.123)
 for i in range(19):
  t=rnd(.048,.96)
  path=[out(t+.023*sin(4*v+i*2),v,-.081)for v in arc(.051,.976,38)]
  brush(path,rnd(.004,.013),'e76d54',5)
 part('动脉中膜','含有平滑肌和弹性成分，动脉的管壁能承受较高的压力。',(-1.816,-.836,1.481),(-.157,.05,.518),'c22e25','wax')
 m=tube(-ash,.898,.266,['b43846','8a1f3f','f56854'],-1.728,1.648,2.125)
 for j in range(29):
  pipe([m(t,.079+j*.031+.007*sin(t*8+j),-.019)for t in arc(0,1,63)],.017,'d45341' if j%2 else 'f28a58',6)
 for j in range(31):
  a=tau*j/31
  ball((-ash+.767*cos(a),.767*sin(a),1.659),(.025,.064,.014),'ffd58c',9,5,rot(z=a))
 part('动脉内膜','内皮细胞衬在血管腔表面。比较两侧直径接近的血管，留意管腔所占的比例。',(-2.098,-.515,1.767),(.04,-.094,.769),'91344b','resin',minor=True)
 a=tube(-ash,.621,.076,['ef9982','9a2233','ffba90'],-1.73,1.795,2.093)
 for i in range(12):
  u=(i+.5)/12
  pipe([a(u+.004*sin(v*22+u),v,-.025) for v in arc(.834,1,20)],.009,'b04944',6)
 part('毛细血管','管壁主要由一层内皮细胞构成。图中把它单独放大，可见红细胞常常单行通过。',(-.234,-.148,1.182),(-.114,.198,-.247),'b14764','pearl')
 cap=tube(0,.328,.038,['ef867c','a13a58','ffb594'],-1.457,1.413,2.298)
 for j in range(9):
  a=pi*.222+j*pi*.731;z=-1.264+j*.315
  if abs(z)<1.048 and sin(a)<-.39:continue
  ball((.32*cos(a),.32*sin(a),z),(.042,.074,.158),'a1426f',12,9,rot(z=a))
 part('静脉管壁','静脉把血液送回心脏。与大小相近的动脉相比，它的管壁通常较薄，管腔较大。',(2.481,-.543,.976),(.438,.225,.115),'2b69b2','pearl')
 out=tube(ash,1.002,.096,['4476af','3e59a0','81b0cc'],-1.746,1.368,2.207)
 tube(ash,.901,.084,['789fca','395f9c','bed7ec'],-1.718,1.625,2.21)
 wall=tube(ash,.815,.067,['8fbcc9','466690','cfecf7'],-1.72,1.814,2.215)
 for j in range(19):
  u=rnd(.036,.964)
  brush([out(u+.013*sin(v*8+j),v,-.063) for v in arc(.053,.991,39)],.008,'6fa6cd',6)
 part('静脉瓣','四肢一些静脉内有瓣膜。顺向流动时瓣叶打开，血液有倒流趋势时瓣叶闭合。图上方为回心方向。',(ash-.417,-.22,.148),(.189,-.548,.155),'136999','porcelain')
 for s in [-1,1]:
  group("porcelain" if s<0 else "pearl")
  def cusp(u,t):
   a=pi*(u-.5);k=cos(a)
   y=.739*sin(a)
   x=.739*k*(1-(.999*t**2.383))
   z=-.479+.617*abs(sin(a))**2+t*(.829-.578*abs(sin(a))**2)
   return (ash+s*x,y,z)
  faced(cusp,54,23,lambda u,v:mix('4794bc','b7f5ed',v**1.4),s>0)
  pipe([cusp(v,1)for v in arc(0,1,48)],.029,'d8ffef',10)
  for j in range(13):
   u=(j+.51)/13
   brush([cusp(u,t)for t in arc(0,1,18)],.009,'73d6e1',6)
 part('红细胞','三类血管中都有红细胞。示意色代表不同的血管，不能用血液含氧量来定义动脉和静脉。',(-.021,-.089,.333),(.022,-.431,-.33),'bc2437','resin',minor=True)
 for j in range(7):corpuscle((.028*sin(j*2),-.042,(j-3)*.437),.227,rot(x=.225*cos(j*7),y=.33*sin(j*5)))
 for j in range(14):
  a=j*2.402
  corpuscle((-ash+.31*cos(a),.29*sin(a),-1.385+.232*j),.16,rot(x=rnd(.4,2.36),y=a))
  if j not in range(3,11):corpuscle((ash+.371*cos(a),.409*sin(a),-1.496+.219*j),.159,rot(x=rnd(.27,2.176),y=a))
 part('回心方向','绿色箭头指向心脏一侧，静脉瓣有助于维持血液的单向流动。',(ash,-.185,-.477),(.162,-.672,.151),'08794c','enamel',minor=True)
 cyl((ash,-.185,-.58),.056,.427,'33dda8',n=19)
 cyl((ash,-.185,-.252),.146,.277,'42e892',n=22,b=.008,r2=.018)
 o.study('动脉 静脉 瓣膜 毛细血管 血液循环','四肢部分静脉中的瓣膜在有倒流趋势时会怎样？','离心 · 动脉　交换 · 毛细血管　回心 · 静脉',
 ['闭合，减少血液倒流','打开，让血液加速倒流','收缩，把氧气转移给红细胞'],
 '动脉和静脉按血流方向区分。图示的静脉瓣允许血液向心脏流动，在有倒流趋势时闭合。中间的毛细血管另行放大，不能直接比较直径。',
 steps=['从开口看左侧动脉和右侧静脉的管壁厚度。','把中间放大的毛细血管转到正面，观察一列红细胞。','点选静脉瓣或上下拖动，核对回心方向。'],
 first=5,controls=[knob('valve','瓣口开度',0,100,66,'%')],presets=[['静脉顺流',dict(valve=100)],['防止倒流',dict(valve=0)]])
 o.export()


def kidneyCut():
 o=body('kidneyCut','肾脏纵剖 · 尿液的去向',(.192,.178,1),1.032)
 def point(a,r,y=0):
  f=sin(a);k=cos(a)
  x=1.876*k-.985*exp(-f*f*8.48)*max(0,k)+.068*f-.074*sin(a*3)
  z=2.349*f+.158*f*k-.026*cos(5*a)
  return V((-.754+r*x,y-.051*f*r,r*z+.235))
 part('肾被膜','贴在肾脏表面的薄膜。把整个肾旋到背面，观察肾门一侧向内凹陷的轮廓。',point(3.596,.998,.066),(-.36,.31,.024),'8f3844','pearl',minor=True)
 def shell(u,v):
  t=.5*pi*v
  return point(tau*u,1.009*cos(t),1.155*sin(t))
 grid(142,39,shell,lambda u,v:mix('8a2d36','ce7260',.519+.116*sin(tau*9*u+3*v)+.066*sin(31*u+24*v)+.086*cos(14*u-19*v)))
 pipe([point(a,1.00,-.006)for a in arc(0,tau,170)[:-1]],.042,'e18870',10,True)
 for i in range(16):
  k=tau*i/16
  branch([shell((k+.031*sin(8*v)+v*.32)/tau,v) for v in arc(.081,.743,19)],.017,'993335',6,3)
 part('肾皮质','靠近表面的区域。肾小体和一部分肾小管位于这里，血液滤过从肾小体开始。',point(2.39,.886,-.058),(-.293,.056,.157),'b94c31','wax')
 grid(184,27,lambda u,v:point(tau*u,.17+.829*v,-.041),lambda u,v:tint(mix('c55443','ef8d66',.78*v+.135*cos(23*u+5*v)),.971+.048*sin(u*112+v*16)+.031*cos(1111*u+4*v)),flip=True)
 grid(165,4,lambda u,v:point(tau*u,.993-v*.002,-.041+v*.108),'e47754')
 for j in range(410):
  a=rnd(0,tau);r=rnd(.809,.974)
  bead(point(a,r,-.049),rnd(.009,.026),R.choice(['ffb283','af403a','d47054','e08861']))
 for j in range(4):
  pipe([point(a,.967-.044*j-.013*cos(a*9.17),-.049)for a in arc(0,tau,168)[:-1]],.006,'e69b6e',5,True)
 part('肾髓质','切面上可见锥体。锥体尖端朝向肾盏，集合管内的液体沿这一方向流出。',point(3.137,.626,-.177),(-.418,-.296,-.162),'982e47','resin')
 centers=[.74,1.195,1.695,2.19,2.687,3.135,3.593,4.078,4.59,5.087,5.564]
 tips=[]
 for j,a in enumerate(centers):
  def prism(u,v):
   f=a+u*(.201-.143*v)
   return point(f,.786-.426*v-.065*u*u*(1-v),-.071-.124*(1-u*u)*(.67+.31*sin(v*pi)))
  tip=prism(0,1);tips.append(tip)
  faced(lambda u,t:prism(2*u-1,t),25,15,lambda u,v:mix('a32d44','ea725e',.156+.66*v+.13*cos(54*u)),True)
  for t in (0,1):
   faced(lambda u,v:prism(u*2-1,t)+V((0,.219*v,0)),25,3,'ae3544',t==1)
   faced(lambda u,v:prism(t*2-1,u)+V((0,.218*v,0)),18,3,'ae3544',t==0)
  for t in arc(-.94,.935,16):
   brush([prism(t,v)+V((0,-.005,0)) for v in arc(0,1,13)],.011,'eba375' if rnd(0,1)>.5 else 'c65150',5)
  ball(tip,(.102,.079,.114),'f8b479',14,8)
 part('肾盏','杯状地包在肾乳头周围，汇集从锥体尖端流出的尿液，再通向肾盂。',tips[6]+V((.097,-.112,.046)),(.012,-.536,.094),'c58432','porcelain')
 for j,(a,tip) in enumerate(zip(centers,tips)):
  t=point(a,.242,-.181)
  axis=(tip-t).normalized()
  dest=V((-.429+.123*cos(a),-.233,.244+.342*sin(a)))
  curve([tip-axis*.092,t,dest*.65+t*.35,dest],lambda t:.077+.05*t,'ffd591',12)
  lathe(tip,[(.067,-.231),(.093,-.115),(.151,-.04),(.155,.041),(.132,.083),(.104,.079),(.097,-.034),(.019,-.091)],['ebac64','edbc68','ffe0aa','ffe0b5','ffebbd','e7af66','cb7334','b06428'],23,axis)
 part('肾盂','漏斗形的集合腔，经肾门与输尿管相接。观察它如何把多支肾盏汇到一路。',(-.125,-.545,.036),(.105,-.591,-.186),'ba6c1a','resin')
 ball((-.41,-.225,.235),(.463,.263,.661),'ffd997',38,21,rot(y=.239),.781)
 curve([(-.552,-.248,.424),(-.195,-.327,.154),(.309,-.227,-.15),(.747,-.173,-.436)],lambda t:.279-.142*t,'ffdb9b',24,10)
 part('输尿管','由肾盂延续而来，管壁的平滑肌收缩有助于把尿液送向膀胱。与输送血液的血管分开观察。',(1.338,-.287,-1.655),(.515,-.068,-.155),'b97526','resin')
 curve([(.626,-.187,-.361),(.977,-.176,-.583),(1.244,-.171,-.926),(1.383,-.203,-1.912),(1.678,-.139,-2.369)],lambda t:.143-.028*t,'ffcc77',21,10)
 ring((1.679,-.139,-2.37),.1,.018,'e68d40',27,8,axis=(.248,.03,-.466))
 for s in [1,-1]:
  yy=-.576 if s==1 else -.814
  col='c6203c' if s==1 else '2e71b1'
  edge='f37964' if s==1 else '82b6da'
  if s==1:
   part('肾动脉','红色管道把血液送入肾脏，沿分支进一步通向肾小球等结构。',(1.746,yy-.19,.755),(.508,-.111,.634),'ac1e36','resin')
  else:
   part('肾静脉','蓝色管道将流经肾脏的血液送回循环。它与输尿管内的液体去向不同。',(1.953,yy-.16,.205),(.568,-.463,-.18),'2763a8','resin')
  z=.428+s*.291
  center=(.213,yy,.364+s*.218)
  curve([center,(.975,yy-.096,z-.016),(1.836,yy,z+.054),(2.414,yy-.128,z+.055)],lambda t:.115+.089*t,col,22,7)
  d=V((1,-.196,.025));p=V((2.414,yy-.128,z+.055))
  cyl(p+d*.016,.161,.031,'922137' if s==1 else '21457a',d,n=24)
  ring(p+d*.027,.187,.022,edge,31,9,axis=d)
  for i in [1,-1]:
   curve([center,(-.1,yy+.024,.34+.423*i),(-.346,yy+.16,.28+.69*i),(-.784,yy+.213,.235+.932*i)],lambda t:.098-.067*t,col,11,7)
  for j in range(10):
   ang=(centers[j]+centers[j+1])/2+s*.027
   top=point(ang,.726,-.116)
   path=[point(ang,t,-.126 if t>.51 else -.126-(.51-t)*1.08) for t in arc(.35,.726,16)]
   q=V((-.586,yy+.195,.235+.779*sin(ang)))
   curve([q,q*.513+path[0]*.487]+path[::3],lambda t:.043-.025*t,col,8,4)
   for f in [1,-1]:branch([top,point(ang+f*.041,.783,-.075),point(ang+f*.167,.824,-.06),point(ang+f*.204,.894,-.069)],.022,col,6)
 o.study('排泄 肾单位 肾盂 输尿管 肾动脉 肾静脉','从肾盂流出的尿液，接下来先进入哪里？','肾锥体乳头 → 肾盏 → 肾盂 → 输尿管',
 ['输尿管','肾静脉','肾动脉'],'尿液通过集合管流向肾乳头，再由肾盏、肾盂汇入输尿管。红蓝管表示血液的通路，与尿液通路分开。',
 first=4,presets=[['汇集尿液',dict(part=3,layer=42)],['肾门处的管道',dict(part=7,layer=70)]],
 steps=['从切面外缘向内点选肾皮质和肾髓质。','沿浅黄色的管道依次找到肾盏、肾盂、输尿管。','转向肾门，区分肾动脉和肾静脉。'])
 o.export()


def sarcomereSlide():
 o=body('sarcomereSlide','肌节 · 肌丝滑行',(-.21,.315,1),1.034,'高中')
 thinLoc=[(-.617,.053),(-.536,.916),(-.571,-.886),(.548,-.001),(.586,.893),(.589,-.903)]
 thickLoc=[(-.635,-.437),(-.635,.476),(.311,-.453),(.311,.485)]
 for s in (-1,1):
  x=s*2.72
  part('左侧 Z 盘' if s<0 else '右侧 Z 盘','一段肌节位于相邻的两块 Z 盘之间。拖动任一端，观察两块 Z 盘的间距。' if s<0 else '细肌丝锚定在 Z 盘上。肌节缩短时，两端 Z 盘靠近中央，肌丝自身长度不变。',(x,-.825,.263),(s*.315,0,.121),'5a54a6','pearl',minor=s>0)
  box((x,0,0),(.153,1.792,2.424),'855996',.071,rounds=5)
  for j in range(15):
   y=.117*(j-7)
   curve([(x-s*.08,y+.039*cos(8*z+j%2),z) for z in arc(-1.147,1.147,21)],.026,'b98cca' if j%2 else 'a06fb9',7,3)
  for j in range(12):
   z=(j-5.5)*.191
   bar((x,-.898,z),(x-s*.061,-.876,z+.092),.024,'d4a5d8',7)
   curve([(x+s*.083,y,z+.045*cos(10*y+j))for y in arc(-.837,.839,14)],.028,'a976bb',6,3)
  for y,z in thinLoc:cyl((x-.104*s,y,z),.13,.134,'f3a643',X,n=22,b=.016,kind='enamel')
 for s in (-1,1):
  part('细肌丝 · 左束' if s<0 else '细肌丝 · 右束','以肌动蛋白为主。两串蓝色小球组成的细肌丝向肌节中央滑动。' if s<0 else '改变滑行量，比较两组细肌丝内端之间的空隙和它们与粗肌丝重叠的范围。',(s*1.887,-.662,.907),(s*.266,-.174,.336),'167eaa','resin',minor=s>0)
  for j,(y,z) in enumerate(thinLoc):
   for f in (-1,1):
    for i in range(19):
     a=.621*i+.397*j
     x=2.628-i*.1017+.023*f
     ball((s*x,y+.055*f*cos(a),z+.055*f*sin(a)),(.068,.071,.067),'2fa9c7' if f<0 else '1572bc',10,7)
    pipe([(s*(2.65-t*1.924),y+f*.071*sin(t*11.2),z-f*.071*cos(t*11.2)) for t in arc(0,1,47)],.017,'6de3c2',6)
 part('粗肌丝','深红色的粗肌丝主要由肌球蛋白构成，中央区域没有突出的小头。收缩前后 A 带宽度保持不变。',(.49,-.749,.48),(0,-.46,-.24),'ad2a3b','resin')
 for j,(y,z) in enumerate(thickLoc):
  bar((-1.593,y,z),(1.593,y,z),.108,'b22845',26,bevel=.024)
  for k in range(8):
   pipe([(t,y+.104*cos(k*tau/8+3*t),z+.104*sin(k*tau/8+3*t)) for t in arc(-1.521,1.521,42)],.018,'c44448' if k%2 else 'cc5841',6)
 part('肌球蛋白头部','沿粗肌丝分布，可与细肌丝相互作用。本模型着重展示滑动方向，小头的数量、角度均为示意。',(-1.162,-.841,-.507),(-.084,-.323,-.478),'c9740b','pearl')
 for y,z in thickLoc:
  for s in (-1,1):
   for i in range(10):
    x=s*(.271+.132*i)
    for j in range(3):
     a=tau*j/3+i*.391;d=V((0,cos(a),sin(a)))
     end=V((x,y,z))+d*.245+X*s*.074
     curve([V((x,y,z))+d*.095,V((x-.018*s,y,z))+d*.188,end],.028,'ec7743',7,4)
     ball(end,(.079,.044,.044),'ffb449',10,7,rot(y=-s*.267,z=.05))
 part('M 线','肌节中央固定粗肌丝的结构。以它为参照，观察左右两束细肌丝靠近的过程。',(0,-.672,-.753),(0,.309,-.214),'a73b60','wax',minor=True)
 for y in (-.635,.311):
  bar((0,y,-.691),(0,y,.769),.063,'c04371',15)
  for z in [-.443,.477]:ring((0,y,z),.134,.035,'eb6783',21,7,X)
 for z in [-.443,.477]:bar((0,-.635,z),(0,.311,z),.054,'a0397a',10)
 part('A 带范围','这条线跨过粗肌丝的整个长度。肌节变短，粗肌丝不变短，因此 A 带宽度也不变。',(.953,-.829,-1.315),(0,-.014,-.253),'a53148','enamel',minor=True)
 bar((-1.6,-.829,-1.315),(1.6,-.829,-1.315),.017,'b52b41')
 for s in (-1,1):bar((1.6*s,-.829,-1.423),(1.6*s,-.829,-1.207),.021,'aa2636')
 o.study('肌肉 运动系统 肌节 骨骼肌 A带 H带 肌丝滑行','骨骼肌的肌节缩短时，模型中哪项保持不变？','Z 盘靠近 · 重叠增多 · 粗细肌丝长度不变',
 ['粗肌丝长度','两块 Z 盘的距离','粗细肌丝的重叠范围'],
 '两侧细肌丝向中央滑动，Z 盘靠拢，两类肌丝的重叠范围扩大。粗肌丝没有变短，所以 A 带宽度不变。长度数据为一个理想化示例。',first=4,
 steps=['观察左右两端的紫色 Z 盘，找出粗肌丝和细肌丝。','把 Z 盘向中间推，关注蓝色小球与黄色头部重叠的区域。','比较肌节长度与红色标尺对应的 A 带宽度。'],
 controls=[knob('overlap','滑行进度',0,100,28,'%')],presets=[['舒张',dict(overlap=0,part=2)],['收缩',dict(overlap=100,part=7)]],hint='拖动 Z 盘或蓝色细肌丝 · 点选部件 · 空白处旋转')
 o.export()


def netSurface(bbox,steps,fn,col,smooth=1):
 """Surface nets for porous tissue. Vertices are shared at cell boundaries."""
 axes=[np.linspace(*a,n+1,dtype=float) for a,n in zip(bbox,steps)]
 xi=np.stack(np.meshgrid(*axes,indexing="ij"),axis=-1)
 value=fn(*(xi[...,j] for j in range(3)))
 bits=value<0; edges=[];ts=[]
 cyclic=np.eye(3,dtype=int)
 for j in range(3):
  inner=tuple(slice(0,-1) if i==j else slice(1,-1) for i in range(3))
  ix=np.argwhere((bits!=np.roll(bits,-1,j))[inner])+1-cyclic[j]
  if not ix.size:continue
  n=ix+cyclic[j]
  l=tuple(ix.T);r=tuple(n.T)
  t=value[l]/(value[l]-value[r])
  pos=xi[l]+t[:,None]*(xi[r]-xi[l])
  quads=np.stack([ix,ix-cyclic[(j+1)%3],ix-cyclic[(j+1)%3]-cyclic[(j+2)%3],ix-cyclic[(j+2)%3]],axis=1)
  quads[~bits[l]]=quads[~bits[l],::-1]
  edges.append(quads);ts.append(pos)
 if not edges:return
 idx=np.concatenate(edges,axis=0);ip=np.repeat(np.concatenate(ts,axis=0),4,axis=0)
 q=np.ravel_multi_index(idx.reshape(-1,3).T,steps)
 table,inverse,cnt=np.unique(q,return_inverse=True,return_counts=True)
 vs=np.zeros((len(table),3),float);np.add.at(vs,inverse,ip);vs/=cnt[:,None]
 faces=inverse.reshape(-1,4)
 for _ in range(smooth):
  nxt=vs.copy()
  for k in (1,-1):np.add.at(nxt,inverse,vs[np.roll(faces,k,axis=1).ravel()])
  vs=.62*vs+.38*nxt/(1+2*cnt[:,None])
 rgbset=[col(*v) for v in vs] if callable(col) else col
 geo(vs.tolist(),faces.tolist(),rgbset)
def longBone():
 o=body('longBone','长骨切面 · 骨的结构',(-.194,.443,1),1.048)
 # A longitudinal, double-ended long-bone diagram with the front wall cut away.
 def head(t):return .487+.622*exp(-((t-2.458)/.698)**2)
 def shell(x,a,d=0):
  u=abs(x)
  r=head(u) if u<2.461 else 1.109*sqrt(max(.001,1-((u-2.461)/.792)**2))
  r=max(.005,r+d)
  r*=1+.016*cos(3*a+x*3)+(.11*exp(-((x-2.72)/.52)**2))*cos(2*a+.81)
  return x,r*.847*sin(a),r*cos(a)+.102*cos(1.68*x)
 def wall(x1,x2,lo,hi,lower,upper,pig1,pig2,edge,res=61):
  def vtx(u,v,w):
   return shell(lerp(x1,x2,u),lerp(lo,hi,v),lerp(lower,upper,w))
  for k in [0,1]:
   faced(lambda u,v:vtx(u,v,k),res,29,lambda u,v:tint(pig1 if k else pig2,stria(u,v)),not k)
   faced(lambda u,v:vtx(u,k,v),res,7,lambda u,v:tint(edge,.99+.027*sin(24*u+v*11)),k)
   faced(lambda u,v:vtx(k,u,v),35,3,edge,k==0)
   pipe([vtx(u,k,.94)for u in arc(0,1,res)],.011,edge,6)
 part('骨密质','坚硬致密的外层，骨干部位尤其发达。在切面上比较骨干与两端的厚度。',(.417,-.053,.498),(.039,.382,.121),'ad712e','wax')
 wall(-3.19,3.19,-.091,pi+.091,-.192,-.003,'f8deae','dc9e5c','ffedc1',124)
 for j in range(26):
  a=pi*(j+.5)/26
  brush([shell(x,a+.019*sin(x*5+j),0)for x in arc(-2.87,2.872,92)],.009,'fff0ce',5)
 for a in (-.091,pi+.091):
  for j in range(5):
   brush([shell(x,a,-.036-.028*j+.017*sin(x*4+j))for x in arc(-2.27,2.27,64)],.007,'edc380',6)
 part('骨松质','骨端可以看到海绵样的骨小梁。放大后观察细小支架交织形成的空隙。',(-2.416,-.167,.487),(-.138,-.202,.318),'b06a2e','pearl')
 def lattice(x,y,z):
  u=np.abs(x)
  h=(z-.102*np.cos(1.68*x))
  mask=((u-2.398)/.686)**2+((y-.076)/.597)**2+(h/.856)**2-1
  d=np.maximum(np.maximum(mask*.81,-y-.115),h*h+1.26*y*y-(.274+.584*np.exp(-((u-2.458)/.698)**2))**2)
  a=29.3*x+1.4*np.cos(3.18*z);b=28.6*y+1.333*np.sin(7*x);c=28.3*z+1.368*np.cos(x*5)
  warp=np.sin(a)*np.cos(b)+np.sin(b)*np.cos(c)+np.cos(a)*np.sin(c)
  return np.maximum(d,(.566-warp)*.045)
 for s in [-1,1]:
  netSurface([(s*2.403-.748,s*2.403+.748),(-.217,.809),(-1.143,1.096)],(41,29,57),lattice,lambda x,y,z:tint('f4ca88',1.015+.107*sin(13*x+4*z)+.126*cos(16*z)),2)
 part('骨髓','骨髓可分布在骨髓腔和骨松质的空隙中。红骨髓有造血功能，黄色骨髓中脂肪较多。',(-1.062,-.162,.058),(.072,-.604,-.072),'ce6920','resin')
 pipe([(x,.043,.101*cos(1.68*x))for x in arc(-2.014,2.014,43)],lambda t:.239+.109*abs(2*t-1)**4,'ee9d25',19)
 for j in range(4):
  for k in range(34):
   x=k*.114-1.884+rnd(-.036,.029);z=.095*(j-1.5)
   ball((x,-.162+.043*(j-1.5)**2,z+.102*cos(1.68*x)+rnd(-.022,.022)),(.076,.066,.072),R.choice(['ffd94b','ef9129','ffba28','ffde61']),10,6,e=.849)
 for s in [-1,1]:
  ball((s*2.393,.235,-.051),(.583,.266,.696),'b53d43',24,16)
  for j in range(41):
   a=rnd(0,tau);d=rnd(.13,.46)
   ball((s*2.393+d*cos(a),.043,1.28*d*sin(a)),rnd(.029,.076),R.choice(['ce5043','d75c53','b83542']),9,7)
 part('骨膜','覆盖骨表面的膜，含有血管和神经。关节面处覆盖的是关节软骨。为便于观察，图中掀开部分骨膜。',(-1.274,-.431,-.543),(-.19,-.248,-.382),'b35732','wax')
 wall(-2.438,2.438,.118,pi,-.002,.042,'d88662','ffb376','edad77',72)
 def peel(u,v):
  x=-1.719+u*2.293
  p=V(shell(x,pi,.04))
  return p+V((.02*v,-.735*sin(.5*pi*v),-.31*v*v+.082*v*sin(x*4)))
 faced(peel,56,18,lambda u,v:tint('eb946b',.972+.089*sin(27*u+v*2)))
 for i in range(15):
  t=rnd(.076,.976)
  brush([peel(u,t+.023*sin(8*u+i))for u in arc(.052,.971,19)],.009,'bf4d40',6)
 part('关节软骨','骨端与其他骨相接的表面覆盖关节软骨，表面较光滑。转动观察蓝色覆盖的范围。',(3.269,-.056,.299),(.033,.139,.695),'26799c','porcelain')
 for s in (-1,1):
  def end(u,v):
   a=pi*v
   k=(1+.06*cos(2*a+1) if s>0 else 1)
   return (s*(2.461+.88*sin(u*pi/2)),1.02*sin(a)*cos(u*pi/2)*k,.096*cos(1.68*2.469)+1.197*cos(a)*cos(u*pi/2)*k)
  faced(end,27,51,lambda u,v:mix('68bfc0','dcf7ea',.306+.503*u),s<0)
  for i in [0,1]:
   faced(lambda u,v:tuple(lerp(x,y,v)for x,y in zip(end(u,i),shell(s*(2.46+.747*sin(pi*u*.5)),pi*i,-.046))),27,4,'92d5d5',i==0)
  pipe([end(0,v)for v in arc(0,1,42)],.027,'58b7be',10)
 part('营养血管','沿着红蓝细管观察，它们通过骨表面的孔道进入内部，供应骨组织。',(.956,-.308,.049),(.012,-.613,-.311),'b8242f','resin',minor=True)
 for j,col in enumerate(['c62a35','4463a2']):
  curve([(1.783,-.022,-.629+j*.093),(.998,-.097,-.437),(.689,-.267,-.118+j*.099),(.86,-.239,.114+j*.086),(1.651,-.264,.289+j*.09)],.033,col,9)
  branch([(.713,-.258,-.057+j*.097),(.226,-.242,.148+j*.093),(-.769,-.248,.105+j*.091),(-1.453,-.263,.011+j*.103),(-2.212,-.21,.113)],.038,col)
 o.study('骨骼 骨干 骨端 骨膜 骨髓 运动系统','长骨的两端，哪种结构含有大量相互交织的骨小梁？','骨膜 · 骨质 · 骨髓',
 ['骨松质','关节软骨','骨膜'],'骨质包括骨密质和骨松质。骨端内部常见骨松质，骨髓分布于骨髓腔与骨松质的空隙中。模型为长骨的概括示意。',first=1,
 presets=[['骨髓分布',dict(part=2,layer=32)],['骨端和软骨',dict(part=4,layer=60)]],
 steps=['沿骨干找到骨密质和中央的骨髓。','放大骨松质，观察孔隙之间相连的骨小梁。','区分覆盖在骨干的骨膜和骨端关节面上的软骨。'])
 o.export()

def kneeHinge():
 o=body('kneeHinge','膝关节 · 屈伸运动',(1.278,.263,1),1.014)
 ivory='ffe8bc'
 def column(rows,c,rough=.007):
  def pos(u,v):
   a=u*tau
   x,y,z,w,d=rows[round(v*(len(rows)-1))]
   return (x+cos(a)*w*(1+rough*sin(5*a+v*13)),y+sin(a)*d*(1+.075*cos(3*a-3*v)),z)
  grid(49,len(rows)-1,pos,lambda u,v:tint(c,1.03+.031*cos(48*u+6*v)+.041*sin(18*u+8*v)))
 part('股骨','大腿内的长骨。观察下端两个圆钝的关节面，比较它们在屈伸过程中的相对位置。',(.496,.024,1.315),(.015,.076,.449),'ad6d33','wax')
 column([(0,-.055,.34,.64,.455),(0,.021,.509,1.035,.703),(0,.029,.733,1.006,.762),(0,.014,1.05,.823,.605),(.012,-.037,1.321,.649,.524),(.024,-.076,1.657,.526,.432),(.045,-.115,2.039,.446,.413),(.038,-.153,2.443,.446,.398),(.038,-.162,2.72,.448,.401),(.036,-.16,2.747,.428,.381),(.039,-.161,2.749,.002,.003)],ivory)
 for s in (-1,1):
  ball((s*.5,.089,.425),(.586,.835,.78),'f4d5a2',42,31,rot(y=-s*.213),.922)
  ball((s*.922,-.029,.486),(.234,.342,.284),'efd19d',22,13)
 for j in range(22):
  a=j/22*tau
  brush([(.036+.445*cos(a),-.151+.419*sin(a),2.688),(.043+.451*cos(a),-.1+.423*sin(a),1.991),(.027+.536*cos(a),-.069+.452*sin(a),1.704)],.011,'edc486',6)
 part('胫骨','小腿中较粗的长骨。拖动胫骨，使膝关节屈曲或伸展。角度是本模型相对伸直位的示意值。',(.374,-.373,-1.47),(.009,.139,-.471),'996637','wax')
 column([(-.09,.108,-2.402,.003,.003),(-.09,.109,-2.399,.416,.379),(-.09,.109,-2.371,.445,.407),(-.066,.086,-1.897,.472,.409),(-.028,.046,-1.471,.539,.471),(0,-.041,-1.268,.654,.575),(0,-.024,-1.108,.887,.73),(0,-.011,-.898,1.001,.796),(0,.021,-.725,1.064,.774),(0,.034,-.63,1.031,.731),(0,.039,-.615,.008,.004)],'fbe1b2')
 ball((.018,-.527,-1.139),(.223,.114,.279),'f7d7a4',24,19)
 for j in range(21):
  k=j/21*tau
  brush([(-.085+.441*cos(k),.106+.411*sin(k),-2.317),(-.073+.474*cos(k),.072+.436*sin(k),-1.902),(-.016+.586*cos(k),.018+.497*sin(k),-1.451)],.009,'f6cd8c',6)
 part('腓骨','位于小腿外侧的细长骨。它邻近膝关节，但不与股骨构成主关节面。',(1.131,.248,-1.829),(.425,.157,-.311),'b17b4c','wax',minor=True)
 column([(1.037,.244,-2.402,.004,.001),(1.033,.248,-2.4,.132,.121),(1.068,.255,-2.235,.141,.128),(1.102,.238,-1.568,.146,.161),(1.099,.24,-1.351,.213,.206),(1.085,.219,-1.156,.269,.237),(1.052,.244,-.988,.226,.211),(1.035,.228,-.879,.049,.082),(1.031,.236,-.871,.003,.004)],'f4d59e')
 part('关节软骨','关节面上的软骨层有助于减小摩擦，缓冲压力。浅蓝色为示意，沿股骨下端旋转查看。',(.664,.686,-.108),(-.127,.415,.011),'247f97','porcelain')
 for s in (-1,1):
  def contact(u,v):
   a=-.241+pi*1.094*u;b=(v-.5)*2.11
   p=rot(y=-s*.213)@V((.61*sgnp(sin(b),.922),-.877*sgnp(cos(b)*cos(a),.922),-.816*sgnp(cos(b)*sin(a),.922)))
   return p+V((s*.5,.089,.425))
  faced(contact,61,31,lambda u,v:mix('6bbfbf','c6f0e5',.54+.168*sin(u*2.77)+.128*cos(v*5.94)))
  for u in (0,1):pipe([contact(t,u)for t in arc(0,1,48)],.017,'73c5c9',9)
 part('半月板','胫骨上方有两块半月形纤维软骨，帮助分散压力。分层后从上方观察它们的弯曲轮廓。',(.963,-.083,-.517),(.23,-.184,-.224),'166999','resin')
 for s in (-1,1):
  def pos(a,t,h):
   x=(.471+cos(a)*(.505-t*.281))*s
   y=.055+sin(a)*(.697-t*.221)
   z=-.617+h*(.185-.164*t+.067*abs(sin(a)))
   return (x,y,z)
  def top(u,v):return pos(lerp(-2.325,2.378,u),v,1)
  faced(top,53,10,'238caa',s<0)
  faced(lambda u,v:pos(lerp(-2.325,2.378,u),v,0),53,5,'3696bf',s>0)
  for k in (0,1):
   faced(lambda u,v:pos(lerp(-2.325,2.378,u),k,v),53,4,'61c5d4',k==0)
   pipe([top(u,k)for u in arc(0,1,59)],.018,'70d9db',8)
  for a in (-2.325,2.378):faced(lambda u,v:pos(a,u,v),8,3,'29869b')
 part('髌骨','位于膝前方，随着屈膝沿股骨下端移动。与大腿前侧肌群和下方韧带共同参与伸膝。',(.206,-1.114,.34),(.022,-.542,.11),'b77937','pearl')
 ball((0,-.903,.469),(.609,.222,.682),lambda u,v:mix('e7bc89','fff1cd',v),48,34,rot(x=.11),.96,lambda u,v,p:(p[0]*(.676+.513*v),p[1],p[2]))
 ball((0,-.717,.417),(.524,.133,.523),'9edddd',31,20,rot(x=.063),.871)
 part('交叉韧带','关节内部交叉排列的韧带帮助维持稳定。模型用不同颜色标出前、后两束。',(.083,-.255,-.029),(-.16,-.792,.111),'8e6891','wax',minor=True)
 for s,c in ((-1,'e9a74e'),(1,'765b94')):
  for j in range(9):
   f=(j-4)*.0186
   curve([(.147*s+f,-.252*s,-.626),(.084*s+f,-.153*s,-.266),(-.071*s+f,.065*s,.006),(-.161*s+f,.268*s,.317)],.027,tint(c,rnd(.862,1.08)),7,6)
 part('髌韧带','连接髌骨下缘与胫骨上部。肌腱、髌骨和髌韧带共同传递肌肉产生的拉力。',(.033,-.751,-.475),(.152,-.541,-.241),'94642b','pearl',minor=True)
 for i in range(19):
  d=(i-9)/9
  curve([(.264*d,-.966+.027*d*d,.042),(.221*d,-.921,-.341),(.198*d,-.812,-.746),(.168*d,-.651,-1.184)],.018,R.choice(['f8e2af','fff2d3','dfb477']),8,7)
 part('股四头肌腱','把大腿前侧的股四头肌连接到髌骨。收缩产生的拉力经伸膝装置传向小腿。',(.133,-.825,1.469),(.012,-.377,.382),'bb5238','wax',minor=True)
 for i in range(22):
  d=(i-10.5)/10.5
  curve([(.356*d,-.974+.029*d*d,.907),(.322*d,-.843,1.398),(.344*d,-.684,1.821),(.374*d,-.595,2.641)],lambda t:.024+t*.025,lambda a,t:mix('ffedc2','b5383e',unit((t-.524)*3)*(.79+.19*cos(9*i))),8,6)
 o.study('运动系统 关节 骨骼肌 肌腱 韧带 半月板','屈膝时，位于股骨前方、随膝关节活动的一块骨是哪一块？','股骨 · 胫骨 · 髌骨',
 ['髌骨','腓骨','半月板'],'髌骨位于膝前方并参与伸膝。半月板属于纤维软骨。模型为局部结构简图，只演示屈伸，不包含关节囊和全部韧带。',first=5,
 controls=[knob('flex','屈膝角度',0,84,27,'°')],presets=[['伸直',dict(flex=0,part=1)],['屈曲',dict(flex=81,part=5)]],
 steps=['观察髌骨位于膝的哪一侧。','水平拖动小腿骨，比较髌骨和胫骨的位置变化。','展开层次，从上方观察半月板与关节软骨的形状。'],hint='左右拖动小腿屈伸 · 拖空白处旋转 · 双击部件放大')
 o.export()


# SPECIMENS
if __name__=='__main__':
 for f in [eyeGlobe, molarSection, skinPlate, vesselWalls, kidneyCut, sarcomereSlide, longBone, kneeHinge]:
  if active(f.__name__):f()
 publish('bio','AnatomicalAtlas','models-')

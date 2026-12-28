"""地理教具二组 · 地层与人类活动。
The cut edges are part of the authored surfaces. Y points toward the mountains.
Use the Natural Earth image already credited in life/geodata.md for the lithosphere.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from earthworks import *

slate='284061';ocean='0874be';deepsea='065298';sea='149ba4';royal='1362b8';sun='ffc64e'
ochre='a34a21';cyan='077e9c';rust='bc4f21';fern='428028';plum='764896';fog='e5eef1'
brass='af6d1a';brick='a54823'
def tick(x,y,z,r=.044):
 cyl((x,y,z),r,.018,'bdceca',n=10,b=.003,kind='steel')
 box((x,y,z+.011),(r*1.136,r*.244,.008),'314751',.002,rot(z=.591),kind='steel',rounds=1)

def deepEarth():
 obj=globe('deepEarth','地震波与地球内部','地形地图','高中',(.281,.281,1),.986)
 texture=bpy.data.images.load(str(HERE.parent/'life'/'ne-earth.jpg'))
 texture.colorspace_settings.name='Non-Color'
 w,h=texture.size
 data=np.array(texture.pixels[:],np.float32).reshape(h,w,4)
 bpy.data.images.remove(texture)
 # The crust is deliberately thickened. The mantle/core boundary is
 # near 55% of the Earth's radius, and the inner core near 19%.
 a=-.226;b=tau-1.795
 def paint(t,v):
  # Place the Pacific cut to the east of Asia.
  u=(t/tau+.5+((160+103)/360))%1
  q=data[int(unit(v)*(h-1)),int(u*w)%w,:3]
  water=q[2]>q[0]*1.16 and q[2]>q[1]*1.039
  if water:
   f=unit((q[0]-.274)*2.744)
   return mix('054895','34b8cd',f)
  if q[0]+q[1]+q[2]>2.555:return mix('d7eef2','fcffff',unit(v*2))
  return tint(mix('467246','ffdc8c',unit((q[0]-.346)*1.877)),.861+.259*q[1])
 def P(t,v,r):
  al=(v-.5)*(pi-.0003)
  return (r*cos(t)*cos(al),r*sin(t)*cos(al),r*sin(al))
 def shell(r0,r,c1,c2,outer,n=126,fac=1):
  def loc(u,v):return P(lerp(a,b,u),v,r)
  def edge(u,v):
   t=lerp(a,b,u)
   return paint(t,v) if outer is None else tint(outer,.97+.072*fb(u,v,6))
  grid(n,int(n*.673),loc,edge,False,kind='wax' if outer is None else 'rock')
  if r0>0:grid(92,48,lambda u,v:P(lerp(a,b,u),v,r0),tint(c1,.858),False,True,kind='rock')
  for side in [b,a]:
   def paintLayer(u,v):
    r=lerp(r0,2.21,u);z=(v-.5)*pi
    return tint(mix(c1,c2,u),1+.038*sin(47*u+2.18*sin(53*v))+.071*fb(r*cos(z),r*sin(z),12))
   grid(41 if r-r0>.3 else 5,92,lambda u,v:P(side,v,lerp(r0,r,u)),paintLayer,False,side==b,kind='rock')
   for R1 in (r-.008,r0+.009):
    pipe([P(side,v,R1)for v in np.linspace(.001,.999,91)],.0099*fac,'ffe4a7',6,kind='wax')
 part('地壳','地球最外面的固体薄层。模型特意放大了厚度，海洋和陆地的色彩只用于辨认球面。',P(b+.004,.663,2.182),(-.56,.083,.482),royal,'rock')
 shell(2.123,2.209,'79503a','bd8150',None,248,.88)
 # Poles are extremely close to the rotational axis.
 for s in [-1,1]:ball((0,0,2.204*s),(.029,.029,.008),'ddf6ff',14,6,kind='wax')
 part('地幔','地幔主要由固态岩石组成。地震横波在其中传播，并在到达外核时消失。',P(b,.676,1.71),(-.163,-.08,.144),'bd5128','rock')
 shell(1.215,2.118,'f88b3d','aa3827','df6632',100)
 for side in [a,b]:
  for p in [1.887,1.962]:
   pipe([P(side,v,p)for v in np.linspace(.01,.99,106)],.012,'ffaa49',6,kind='rock')
 part('外核','外核是液态，以铁、镍为主。横波不能在液体中传播，纵波能通过，波速会发生变化。',P(a,.406,.877),(.351,-.164,-.231),'ac4e0b','rock')
 shell(.435,1.209,'ffe959','ec7410','fea527',96)
 part('内核','这里压力极高，内核呈固态。地震波的传播记录为推断深部结构提供了依据。',(.147,-.299,.19),(.692,-.879,-.667),'976214','resin')
 ball((0,0,0),(.432,.432,.432),'ffdc72',68,40,kind='pearl')
 # An irregular glint on the inner core makes the spherical boundary legible.
 for j in range(81):
  u=rnd(0,tau);v=rnd(.056,.964)
  brush([P(u+.21*t,v+.01*sin(8*t),.4321)for t in np.linspace(0,1,8)],.004,'fff6b4',5,'wax')
 obj.study('地壳 地幔 地核 地震波 横波 纵波 内部圈层','地震横波从地幔向下传播，在哪一层不能继续通过？','纵波能在固体与液体中传播，横波不能在液体中传播。',['外核','地壳','地幔'],'液态外核不能传播地震横波。结合纵波波速的变化，能判断地幔与外核的界面。',steps=['转动地球，找到扇形缺口。比较外侧很薄的地壳与厚得多的地幔。','拉开圈层，依次点选内核与外核，比较二者的物质状态。','收拢地球，沿切面从外向内说出横波会在哪里消失。'],first=1,layerName='分离圈层',facts=[['观察说明','地壳厚度夸大']])
 obj.export()

def geobody(x1,x2,y1,y2,bottom,height,tone,layers,n=81,m=38,bend=lambda x,y:0,variance=.02,cap=True,colourKind='rock'):
 # Keep individual stratigraphic horizons continuous around each corner.
 def face(v,v1,step,fn):
  for j,(c,u) in enumerate(layers):
   h=layers[j+1][1] if j+1<len(layers) else 1
   def loc(xp,t):
    x,y=fn(lerp(v,v1,xp));f=lerp(u,h,t)
    return (x,y,lerp(bottom,height(x,y),f)+sin(f*pi)*(bend(x,y)+variance*(N(x,y)+.155*sin(57*x+21*y))))
   def col(xp,t):
    x,y,z=loc(xp,t)
    return tint(c,.957+.072*t+.035*N(x,y)+.074*fb(x+2*y,z,7)+.078*sin(49*z+8*fb(x,y,3))**6)
   grid(step,4,loc,col,False,kind=colourKind)
 face(x1,x2,n,lambda x:(x,y1));face(y1,y2,m,lambda y:(x2,y))
 face(x2,x1,n,lambda x:(x,y2));face(y2,y1,m,lambda y:(x1,y))
 if cap:geo([(x1,y1,bottom),(x1,y2,bottom),(x2,y2,bottom),(x2,y1,bottom)],[(0,1,2,3)],layers[0][0],False,kind=colourKind)
 return patch(height,tone,x1,x2,y1,y2,n,m,colourKind)

def native(fn,pick,n=58,bounds=(-3.02,3.02,-2.074,2.074),stony=False):
 for j in range(n):
  x=rnd(*bounds[:2]);y=rnd(*bounds[2:]);z=fn(x,y)
  if not pick(x,y,z):continue
  q=rnd(.197,.461)
  if stony and j%2==0:shingle(x,y,z+.012,q*.241,R.choice(['eadaad','ab9075','f4d397']))
  elif j%4:fir(x,y,z-.013,q)
  else:coppice(x,y,z-.022,q,rnd(0,1)>.473 and '84a83f' or 'b5a039')

def foldArch():
 o=globe('foldArch','褶皱 · 背斜与向斜','地形地图','高中',(.243,.387,1),1.053)
 def angle(x,y):return pi*(x+1.389+.111*y)*.327
 def warp(x,y):return cos(angle(x,y))
 def top(x,y):return .886+.62*warp(x,y)+.119*hills(x*.951,y*.848)+.093*sin(y*2.6)
 def color(x,y,z):return warmth(mix('4c943b','edcd7c',unit(z*.819)),x,y)
 def base(x,y):return -.969
 def H(x,y,a):return lerp(base(x,y),top(x,y),a)+.224*sin(pi*a)*warp(x,y)+.014*sin(13.2*x+11*y)*sin(pi*a)
 def skin(f,g,cl,topC=None):
  for n,x0,x1,y0,y1 in [(120,-3.061,3.061,-2.193,-2.193),(57,3.061,3.061,-2.193,2.193),(120,3.061,-3.061,2.193,2.193),(57,-3.061,-3.061,2.193,-2.193)]:
   def loc(t,v):
    x=lerp(x0,x1,t);y=lerp(y0,y1,t)
    return (x,y,lerp(H(x,y,f),H(x,y,g),v))
   grid(n,3,loc,lambda u,v:tint(cl,.893+.131*v+.062*fb(u*41,v*.34,2)),False,kind='rock')
  patch(lambda x,y:H(x,y,g),topC or cl,m=56,n=29)
  btm=lambda u,v:(6.12*(u-.5),4.396*(v-.5),H(6.12*(u-.5),4.396*(v-.5),f))
  grid(56,29,btm,cl,False,True,kind='rock')
 part('下层岩组','未受倒转破坏时，下部岩层形成较早。观察背斜核部，较老的岩层位于中心。',(-1.128,-2.198,.008),(0,0,0),ochre,'rock')
 billet(bottom=-.97)
 for u,v,c in [(0,.103,'614850'),(.103,.166,'895447'),(.166,.226,'d88f68'),(.226,.371,'a64a37')]:skin(u,v,c)
 part('标志层','跟踪浅色岩层。弯曲后它依然连续，两翼的倾斜方向为识别构造提供线索。',(.13,-2.198,H(.13,-2.198,.431)),(0,0,.469),'916329','rock')
 skin(.372,.465,'f4ca75')
 part('背斜','剖面上岩层向上拱起，两翼向两侧倾斜。背斜也可能经长期侵蚀形成谷地。',(-1.119,-2.156,H(-1.119,-2.156,.917)),(0,0,1.159),'ad502b','rock')
 for u,v,c in [(.466,.523,'8d5436'),(.523,.721,'d7834b'),(.721,.804,'e7b079'),(.804,.962,'9f7641'),(.962,1,'816a47')]:skin(u,v,c,color if v==1 else None)
 native(top,lambda x,y,z:x<.42,113)
 for i in range(26):
  x=rnd(-1.88,-.6);y=rnd(-1.944,2.031);shingle(x,y,top(x,y)-.01,rnd(.041,.125))
 part('向斜','岩层向下弯曲，两翼向中间倾斜。不能仅凭地表高低确定向斜与背斜。',(1.667,-1.393,top(1.667,-1.393)+.062),(0,0,1.2),fern,'wax')
 # Gently arch a narrow strip above the cover as an outcropping bed.
 path=lambda y:1.661-y*.108
 grid(19,75,lambda u,v:(path(4.33*v-2.166)+(u-.5)*.836,v*4.33-2.166,top(path(4.33*v-2.166)+(u-.5)*.836,v*4.33-2.166)+.032),lambda u,v:mix('6d983d','a0c350',v),False,kind='wax')
 native(top,lambda x,y,z:x>.671,112)
 for i in range(3):
  x=.614+i*.412;y=.311+i*.147
  homestead(point(x,y,top),.881,'ba5435',-.28)
 o.study('地质构造 背斜 向斜 褶皱 岩层','判断典型向斜，哪条依据比地表高低更可靠？','未倒转的褶皱，背斜核部岩层老，向斜核部岩层新。',['两翼岩层向中间倾斜','地表一定是谷地','地表一定是山脊'],'岩层的弯曲形态和新老关系更可靠。褶皱形成后，地表还会受到差异侵蚀。',first=1,layerName='分开岩层',splitPart=1)
 o.export()



def crops(point,x0,y0,w,h,n,col):
 for i in range(n):
  x=x0+(i+.5)/n*w
  for k,dx,c in [(-1,-.018,tint(col,.76)),(1,.018,col)]:
   pts=[(x+dx,y0+h*u,point(x+dx,y0+h*u)+.039) for u in np.linspace(0,1,15)]
   pipe(pts,w/n*.221,c,7,kind='wax')

def qanat():
 o=globe('qanat','绿洲引水 · 坎儿井','中国地理','初中',(.213,.479,1),1.028)
 def terrain(x,y):
  hill=.329+1.276*smooth(1.475,-3.351,x)
  crag=smooth(-.998,-2.987,x)*smooth(-1.648,1.109,y)*(1.417+.336*cos(y*3.611)+.456*hills(x*1.222,y*1.389))
  plot=smooth(.923,1.891,x)
  return hill+crag+(.167*hills(x*.721,y*.862)+.043*N(x,y))*(1-.897*plot)*smooth(-2.15,-1.41,y)
 def paint(x,y,z):
  snow=2.017+.469*fb(x,y,2)
  green=smooth(.696,1.964,x+.24*N(x,y))
  hue=mix('ebc077','8e674e',smooth(.931,1.882,z)+.113*fb(x,y,1.31))
  return warmth(mix(mix(hue,'9cbd43',green),'edfbfc',smooth(snow,snow+.211,z)),x,y)
 layers=[('645754',0),('8c5b42',.087),('c28555',.209),('d4a258',.265),('936033',.38),('ab723e',.465),('df9965',.641),('cf9350',.796),('e8bd71',.899),('d9a04a',.969)]
 part('山麓冲积扇','山前的砂砾层透水。高山冰雪融水及河流渗漏等补给地下水，山前地势高，绿洲一侧地势低。',(-2.249,.616,terrain(-2.249,.616)),(0,0,0),'9a4b1e','rock')
 geobody(-3.06,3.06,-1.931,2.162,-.759,terrain,paint,layers,n=114,m=72,bend=lambda x,y:.133*sin(x*2.22+y*.592))
 billet(d=4.108,y=.113,bottom=-.751)
 for i in range(137):
  x=rnd(-2.97,1.532);y=rnd(-1.706,2.122)
  if terrain(x,y)>1.983 or x<-.508 and .19<y<1.01:continue
  shingle(x,y,terrain(x,y)+.008,rnd(.016,.082),'a6724f')
 # The translucent stratum along the cut follows a diminishing water table.
 part('含水层','砂砾间的孔隙储存地下水。暗渠上段切入含水层，水可从周围渗入渠内。',(-2.753,-1.953,.598),(0,-.616,.11),royal,'ice')
 def roof(x):return .331+.238*(-x-.177)+.012*sin(x*5)
 def bank(u,v):
  x=lerp(-3.061,.516,u)
  return (x,-1.962,lerp(-.36-.19*u,roof(x),v))
 grid(65,14,bank,lambda u,v:tint(mix('21718b','62ccdf',v),.901+.099*sin(u*21+v*39)),False,kind='ice')
 for i in range(107):
  u=rnd(.017,.931);v=rnd(.062,.926);x,y,z=bank(u,v)
  ball((x,y-.006,z),(rnd(.019,.061),.018,rnd(.016,.042)),R.choice(['90e0ea','448fb4','267694']),7,4,kind='resin')
 for i in range(10):
  x=-2.91+i*.119
  z=roof(x)-.027
  pipe([(x-.018,-1.982,z+.019),(x+.024,-1.983,z+.013)],.009,'cdf8ef',6,kind='ice')
 part('竖井','沿暗渠挖出的一排竖井便于施工、通风、运土和清淤。井口周围可看到挖出的土堆。',(-.947,-1.874,terrain(-.947,-1.874)+.031),(0,-.738,.717),ochre,'rock')
 def waterH(x):return .546-.133*x
 for j,x in enumerate([-2.671,-1.812,-.937,-.134,.528]):
  z=terrain(x,-1.911);D=z-waterH(x)
  # Deliberately open along the section face.
  def halfTube(r,depth,col,back):
   grid(22,8,lambda u,v:(x+r*cos(back+u*pi),-1.931+r*sin(back+u*pi),z+.081-depth*v),col,False,True,kind='rock')
  halfTube(.093,D+.024,'6d4124',0)
  box((x,-1.982,z-(D-.096)*.5),(.176,.052,D+.063),'593b28',.012,kind='wood')
  for s in [-1,1]:
   bar((x+.091*s,-2.022,z-D+.033),(x+.091*s,-2.022,z+.05),.018,'c38348',8,kind='rock')
  lathe((x,-1.931,z+.046),[(.092,-.019),(.096,.056),(.129,.079),(.162,.069),(.216,.012),(.234,-.045),(.12,-.047)],'bb7638',24,kind='rock')
  cyl((x,-1.931,z+.071),.094,.027,'443021',n=22,kind='rock')
  for i in range(11):
   t=pi*i/11;shingle(x+.218*cos(t),-1.931+.224*sin(t),z+.026,.047,'d8994e')
  for n in range(round((D-.116)/.173)):
   bar((x-.077,-2.016,z-.071-.173*n),(x+.077,-2.016,z-.071-.173*n),.011,'d8ac6e',7,kind='wood')
 part('暗渠','暗渠由山麓通往低处。水靠重力沿缓坡自流，地下输水还能有效减少强烈日照造成的蒸发。',(-.369,-2.071,waterH(-.369)),(0,-1.061,-.37),'087ea1','ice')
 conduit=lambda x:(x,-2.024,waterH(x))
 for dz,r,c in [(0,.094,'583529'),(-.011,.06,'12afd6')]:
  pipe([(x,-2.039+dz*7.49,waterH(x)+dz)for x in np.linspace(-2.821,1.522,28)],r,c,10,kind='rock' if not dz else 'ice')
 for x in [-2.46,-1.676,-.843,-.054,.682]:
  pipe([(x-.109,-2.193,waterH(x)+.029),(x+.077,-2.193,waterH(x)),(x-.064,-2.193,waterH(x)-.029)],.01,'d5ffff',6,kind='ice')
 part('明渠与绿洲','水从低地的出水口流入明渠和蓄水池，用于灌溉。图中竖向比例和水渠宽度均有夸大。',(2.008,-.841,.391),(0,0,.328),'427616','wax')
 curve([(1.476,-2.039,.349),(1.622,-1.62,.378),(1.683,-1.253,.375),(1.929,-.992,.37)],.072,'13a6cc',11,7,kind='ice')
 for k,col in [(1.1,'d6b06a'),(1.,'0e819f'),(.82,'3fbdcb')]:
  ball((2.126,-.966,.746-.384*k),(.673*k,.449*k,.046*k),col,44,11,kind='ice')
 for q in np.linspace(-.17,1.238,2):
  pipe([(2.064,-.988,.34),(2.15,q,.352),(2.936,q,.362)],.032,'4aafbf',8,kind='ice')
 crops(terrain,1.469,-.286,.649,1.336,5,'638b28')
 crops(terrain,2.281,-.379,.594,1.536,5,'c4ba37')
 for x,y in [(1.14,1.502),(1.83,1.615),(2.389,1.77),(1.313,-.603)]:homestead(point(x,y,terrain),.989,'9d5633',.16)
 for i in range(22):
  x=rnd(.958,2.897);y=rnd(-1.585,1.915)
  if y<-.517 and x>1.411 or .933>y>-.292 and 1.536<x<2.836:continue
  coppice(x,y,terrain(x,y)-.007,rnd(.186,.453),'789733')
 o.study('新疆 干旱区 坎儿井 绿洲农业 山前地下水','在干旱地区，采用暗渠而非全程地表明渠，主要能减少什么损失？','山前地下水沿暗渠自流，到达地势较低的绿洲。',['蒸发损失','水的重力','地下水补给'],'暗渠隔开直射阳光和干热空气，减少沿途蒸发。水流动力来自地势差。',first=3,layerName='移出水渠',splitPart=2,steps=['从山麓向绿洲观察地势变化，判断地下水的大致流向。','移出水渠，观察暗渠上段与含水层的相对位置。','比较竖井、暗渠和明渠的用途，解释这种工程为什么适合干旱区。'])
 o.export()

def riverStair():
 o=globe('riverStair','河流下切与阶地','地形地图','高中',(.338,.588,1),1.02)
 def a(y):return .213*sin(1.86*y)
 def base(x,y):
  d=abs(x-a(y))
  t=-.341+.012*y+.022*N(x,y)
  return t+.376*smooth(.379,.593,d)+.526*smooth(1.016,1.221,d)+.674*smooth(2.028,2.284,d)+.113*smooth(2.481,2.981,d)
 def top(x,y):
  return base(x,y)+.042*hills(x,y)+.013*N(x,y)+.416*smooth(2.333,3.25,abs(x))*(.71+.622*hills(x,y))
 def shade(x,y,z):
  k=abs(x-a(y))
  c='d0b581' if k<.659 or 1.028<k<1.162 or 2.05<k<2.206 else '9bb557' if k<1 else '94a24b' if k<2.11 else '699844'
  return warmth(c,x,y)
 sets=[('544347',0),('996847',.076),('dc995a',.151),('8b5242',.197),('bd7944',.281),('ecb774',.343),('a07c63',.423),('a97451',.613),('e6c28a',.821),('9a7647',.902),('745f40',.964)]
 part('阶地陡坎','河流下切时，原河漫滩相对抬高，边缘形成陡坎。横剖面的台面与陡坎交替出现。',(-1.972,-1.496,.831),(0,0,0),ochre,'rock')
 geobody(-3.061,3.061,-2.192,2.192,-.912,top,shade,sets,127,72,variance=.009)
 billet(bottom=-.907)
 native(top,lambda x,y,z:abs(x-a(y))>2.34,187)
 for j in range(86):
  y=rnd(-2.117,2.084);x=a(y)+R.choice([-1,1])*rnd(.481,.697)
  shingle(x,y,top(x,y)+.009,rnd(.02,.063),R.choice(['a6926d','efd099','b8af94']))
 def shelf(name,t,c,i,lo,hi):
  pinx=a(-1.291)+(lo+hi)*.5*(1 if i!=2 else -1)
  part(name,t,(pinx,-1.291,top(pinx,-1.291)+.052),(.094*i,0,.42*i),c,'wax')
  for sign in [-1,1]:
   def P(u,v):
    y=4.348*v-2.174;x=a(y)+sign*lerp(lo,hi,u)
    return (x,y,top(x,y)+.033)
   grid(14,81,P,lambda u,v:tint(['a0bc68','adc64a','83a343'][i-1],.938+.046*sin(37*u+75*v)+.013*N(u,v)),False,sign<0,kind='wax')
   x,y,z=P(.52,.716)
   if i==2:homestead((x,y,z),.869,'c86030',.137)
   if i==3:
    for j in range(21):
     x,y,z=P(rnd(.088,.934),rnd(.012,.984))
     fir(x,y,z,rnd(.198,.417))
   for j in range(16):
    x,y,z=P(rnd(.014,.979),rnd(.116,.915))
    if abs(y-.867)>.41:coppice(x,y,z,rnd(.093,.257),'769638')
 shelf('河漫滩','低而平的地带紧邻河槽，洪水期可能被水淹没。',fern,1,.626,.978)
 shelf('低阶地','较新的一轮下切留下低阶地。它高于现今河漫滩，表面常较平坦。','307242',2,1.276,1.965)
 shelf('高阶地','在持续下切、地层未明显错动的这个例子中，高阶地形成较早。更高不一定代表更适合耕作。','227449',3,2.319,2.791)
 part('现今河槽','水流集中处仍会侵蚀和堆积。移动水位，比较河漫滩与两级阶地被水覆盖的先后。',(.044,.139,-.095),(0,0,0),cyan,'ice')
 # Give the water enough width to cover the floodplain but remain under the benches.
 def row(u,v):
  y=v*4.391-2.195
  return (a(y)+(2*u-1)*1.049,y,-.091+.005*N(u,y)+.011*sin(42*u-22*y)*sin(7*u))
 grid(54,99,row,lambda u,v:tint(mix('2789aa','28bac6',abs(.5-u)*1.744),1+.096*N(u*5,v*6)),False,kind='ice')
 def wet(u,v):
  x,y,z=row(u,0)
  return x,y,lerp(-.822,z,v)
 for back in [0,1]:
  def bank(u,v):
   x,y,z=row(u,back)
   return x,y,lerp(-.822,z,v)
  grid(56,6,bank,lambda u,v:mix('045074','0d9fab',v),False,back,kind='ice')
 for end in [0,1]:
  grid(64,5,lambda u,v:(row(end,u)[0],row(end,u)[1],lerp(-.822,row(end,u)[2],v)),'1d88a9',False,not end,kind='ice')
 for j in range(26):
  y=rnd(-2.088,2.06);x=a(y)+rnd(-.373,.386)
  foam(x,y,-.074,rnd(.045,.183),'e7fafa',1.616)
 o.study('河谷 河流地貌 侵蚀 河流阶地 下切 河漫滩','这条河流经历多次下切。图中哪处在洪水期最先被漫上来的河水淹没？','旧河漫滩随河流下切而相对升高，可以逐渐成为阶地。',['现今河漫滩','高阶地','低阶地'],'河漫滩与现今河槽相邻且地势最低。这里的水位变化是相对量，不能当作实际洪水高度。',first=4,layers=False,controls=[dict(key='stage',label='河水位',min=0,max=100,step=1,start=9,unit='%')],presets=[['涨水',dict(stage=74,part=1)],['高水位',dict(stage=100,part=2)]],steps=['正对前面的剖面，观察河槽、河漫滩、低阶地和高阶地。','拖高水位，观察哪些台面最先被淹没。','水位恢复后，推测河流历史上曾经历的下切过程。'])
 o.export()



def stiltHouse():
 o=globe('stiltHouse','干栏式民居与湿热环境','中国地理','初中',(.697,.332,1),1.013)
 mah='743c26';plank='c58649';golden='d9a15d';brown='5e3120'
 def top(x,y):
  return .129+.12*y+.023*hills(x,y)+.028*sin(2*x)-.178*smooth(-1.09,-2,y)
 def shade(x,y,z):
  return warmth(mix('bc9657','639438',smooth(-1.444,-.188,y+.197*N(x,y))),x,y)
 def wood(p,d,c=mah,az=0,b=.008):box(p,d,c,b,rot(z=az),kind='wood',rounds=1)
 def stick(a,b,w,c=mah):return bar(a,b,w,c,8,kind='wood')
 def knot(x,y,z,r,c=golden):return ring((x,y,z),r,.009,c,n=15,m=5,kind='wood')
 def bamboo(x,y,z,h):
  for j in range(4):
   a=tau*j/4
   q=V((x,y,z));end=V((x+.251*cos(a),y+.238*sin(a),z+h*rnd(.794,1.16)))
   stick(q,end,.026,'537630')
   for i in range(1,6):
    p=q.lerp(end,i/6)
    knot(*p,.031,'9bac45')
    if i<2:continue
    d=V((.22*sin(i*2.33+j),.164*cos(i*1.55+j),.207))
    stick(p,p+d,.012,'5f9230')
    for t in range(3):
     k=sin(i*4.9+j+t)
     a=p+d*.79;u=V((.357*k,.183*cos(t*3+i),.113*sin(j+t)))
     brush([a+u*l+V((0,0,-.206*l*l))for l in np.linspace(0,1,9)],.028,R.choice(['77a22e','a4c128','43691f']),6,'wax')
 part('湿热河谷','河谷地带空气湿润、地表易积水。图中木楼展示一种利用架空和通风适应环境的传统做法。',(-2.574,-1.167,0),(0,0,0),'4d8027','rock')
 edge=patch(top,shade,-3,3,-2.233,2.233,70,54)
 strata(edge,-.508,layersClay,rough=.246)
 billet(w=6,d=4.468,bottom=-.501)
 # A narrow stream at the toe of the terrace.
 water=lambda x,y:-.054+.009*sin(16*x+3*y)+.005*cos(41*y-x)
 edge=patch(water,lambda x,y,z:mix('50bba9','0e8193',unit(-.44-.529*y+.04*N(x,y))),-3.006,3.006,-2.236,-.792,62,23,'ice')
 strata(edge,-.361,['1c6e7c','1b9da3'],rough=0,kind='ice')
 for j in range(55):
  x=rnd(-2.929,2.873);y=rnd(-2.149,-1.481)
  if top(x,y)<-.071:foam(x,y,-.038,rnd(.061,.261),'a0eeeb',.131)
 for x,y,h in [(-2.6,.93,2.515),(-2.27,1.716,1.84),(2.22,1.599,1.652),(2.683,.55,1.385),(-2.599,-.377,1.073)]:bamboo(x,y,top(x,y)-.03,h)
 for j in range(61):
  x=rnd(-2.916,2.85);y=rnd(-1.812,-.856)
  if x>.144 and x<1.701:continue
  shingle(x,y,top(x,y)+.013,rnd(.035,.099),'ae9070' if j%2 else '727963')
 for j in range(25):
  x=rnd(-2.776,.748);y=rnd(-2.111,-1.599)
  if top(x,y)<-.067:
   r=rnd(.052,.109);cyl((x,y,-.03),r,.014,'69aa38',n=13,kind='wax')
   if j%6==0:
    for a in np.linspace(0,tau,7)[:-1]:ball((x+.037*cos(a),y+.037*sin(a),.012),(.049,.022,.031),'e6a3b1',8,5,rot=rot(0,-.427,a),kind='wax')
    ball((x,y,.032),(.032,.032,.031),'ffde48',8,5,kind='wax')
 part('架空层','石础上的木柱支撑楼面。架空层保留空气流通的空间，也使主要生活区离开潮湿地面。',(-1.576,-.989,.629),(0,0,0),'803f22','wood')
 for x in [-1.577,-.535,.527,1.578]:
  for y in [-1.01,.191,1.341]:
   z=top(x,y)-.047
   cyl((x,y,z+.098),.149,.191,'817c72',n=9,b=.024,r2=.128,kind='rock')
   cyl((x,y,z+.189),.139,.052,'b79e71',n=10,b=.013,kind='rock')
   stick((x,y,z+.166),(x,y,1.163),.074,mah)
   for zz in [z+.228,1.064]:knot(x,y,zz,.081,brown)
   for r in [-1,1]:
    if abs(x+r*.297)<1.656:stick((x,y,.789),(x+.321*r,y,1.093),.041,plank)
 for x in [-1.576,-.535,.527,1.578]:wood((x,.153,1.127),(.147,2.678,.145))
 for y in [-1.106,-.512,.135,.718,1.358]:wood((0,y,1.166),(3.712,.129,.123),brown)
 # Stairs, tied handrails and two bamboo baskets
 for j in range(7):
  x=2.816-j*.166;z=.068+j*.179
  wood((x,-.711,z),(.196,.752,.079),golden)
  for y in [-1.038,-.39]:
   if j%2==0:stick((x,y,z),(x,y,z+.476),.022)
 for y in [-1.038,-.39]:
  stick((2.869,y,.014),(1.723,y,1.162),.054)
  stick((2.902,y,.457),(1.731,y,1.722),.036,plank)
 for x,y in [(-.954,-.662),(-.306,-.719)]:
  z=top(x,y)
  lathe((x,y,z),[(.116,.001),(.192,.068),(.183,.231),(.149,.267),(.141,.203),(.126,.067)],'a97649',18,kind='wood')
  for k in range(4):knot(x,y,z+.061+k*.046,.188,'dcac6d')
 part('通风廊台','宽廊台连接楼梯与居室。开敞的一面让风穿行，也是休息和处理家务的地方。',(.988,-1.119,1.641),(0,0,.438),'a56615','wood')
 for j in range(23):
  wood(((j-11)*.16,.137,1.236),(.155,2.611,.06),R.choice([golden,'c78241','d49657','a76037']))
 for y in [-1.129]:
  for i in range(29):
   x=(i-14)*.126
   stick((x,y,1.235),(x,y,1.675),.034 if i%7==0 else .018,mah)
  for z in [1.332,1.611,1.697]:wood((0,y,z),(3.611,.055,.057),plank if z<1.683 else mah)
 for x in [-1.788,1.788]:
  if x<0:
   for j in range(8):stick((x,-1.109+j*.107,1.255),(x,-1.109+j*.107,1.68),.019,mah)
   for z in [1.369,1.687]:wood((x,-.728,z),(.062,.823,.058))
 part('穿堂开窗','相对两面都留有可开启的窗扇，空气更容易穿过室内。拉开屋顶，辨认房间与门廊的位置。',(-.897,-.347,1.858),(0,0,.921),'9b4523','wood')
 for y in [-.284,1.326]:
  for i in range(43):
   x=(i-21)*.0762
   win=abs(abs(x)-.982)<.393
   if abs(x)>.281 or y>0:
    if win:
     for z in [1.391,2.169]:wood((x,y,z),(.072,.064,.278),R.choice([plank,'bd743b']))
    else:wood((x,y,1.793),(.072,.064,1.054),R.choice([plank,'b47137','a26635']))
   else:wood((x,y,2.242),(.072,.064,.153),plank)
  for x in [-.982,.982]:
   for i in range(7):wood((x+.094*(i-3),y,1.78),(.024,.035,.589),'763c22')
   for z in [1.521,2.067]:wood((x,y,z),(.899,.112,.073),mah)
  for x in [-1.637,-.354,.346,1.637]:wood((x,y,1.831),(.113,.125,1.174),brown)
  for z in [1.268,2.292]:wood((0,y,z),(3.563,.144,.108),mah)
 for x in [-1.634,1.634]:
  for j in range(21):wood((x,-.207+j*.074,1.796),(.057,.068,1.026),R.choice([plank,'b2723b']))
  # Double gables and diagonal trusses.
  for sign in [-1,1]:
   stick((x,.44,3.191),(x,.321+sign*1.426,2.246),.065,brown)
   stick((x,.351+sign*.896,2.284),(x,.42,2.822),.048,golden)
  wood((x,.357,2.317),(.119,2.617,.082))
 for x in [-1.624,1.624]:stick((x,-1.011,1.257),(x,-1.011,2.327),.047,mah)
 for x in [-1.473,-1.202,1.265]:
  cyl((x,-.713,1.491),.104,.444,'ccae6c',n=14,b=.008,kind='wood')
  for j in range(5):knot(x,-.713,1.347+.077*j,.111,brown)
 part('陡坡长檐','有坡度的屋面利于排水，屋檐向外挑出，为窗和廊台挡雨遮阳。',(-.817,-.516,2.718),(0,0,1.811),'315573','rock')
 for sign in [-1,1]:
  def P(x,v,offset=0):
   return (x,.301+v*1.792*sign,3.336-1.575*v+.422*v*v+.127*(abs(x)/2.106)**4+offset)
  grid(64,14,lambda u,v:P(4.28*u-2.14,v),'343740',False,sign<0,kind='rock')
  for j in range(34):
   x=j*.126-2.079
   if j%3==0:pipe([P(x,v,-.053)for v in np.linspace(0,1.022,17)],.043,mah,8,kind='wood')
   pipe([P(x,v,.023)for v in np.linspace(0,1.017,20)],.059,R.choice(['555755','5c5349','34454b','495454']),8,kind='rock')
   for i in range(8):
    v=.126*i+.107
    a=P(x,v,.023)
    pipe([a,P(x,v+.019,.024)],.064,'827969',7,kind='rock')
   cyl(P(x,1.017,.024),.068,.051,'805035',axis=(0,sign,-.441),n=9,b=.006,kind='wood')
  pipe([P(x,1,-.064)for x in np.linspace(-2.167,2.167,35)],.061,brown,9,kind='wood')
 for v in [0]:
  pipe([P(x,v,.049)for x in np.linspace(-2.236,2.236,45)],.094,'34484d',12,kind='rock')
 for sign in [-1,1]:
  for b in [-1,1]:stick((sign*2.067,.298+.291*b,3.264),(sign*2.067,.298-.251*b,3.826),.052,brown)
 o.study('干栏式 民居 地域文化 高温多雨 通风 散热','河谷地区的干栏式民居把居住层抬高，首先改善了哪个条件？','架空防潮，开窗通风，长檐遮阳挡雨。',['地面潮湿','高原缺氧','冬季积雪过厚'],'架空能减轻潮湿地面对室内的影响，也有利于空气流动。建筑的具体样式还受当地材料与生活习惯影响。',first=1,open=8,layerName='拆分房屋',splitPart=3,steps=['从楼梯沿着廊台找到居住层，观察木柱与地面的关系。','抬起屋顶，转到房屋背面看窗户是否相对。','结合温度和降水条件，解释架空、开窗与出檐三处设计。'])
 o.export()



def weatherDeck():
 o=globe('weatherDeck','气象观测场 · 风与降水','大气气候','初中',(.434,.413,1),1.01)
 snow='eaf3fa';white='f4fcf6';ink='244366';blue='186ba0';metal='91a4ad';cream='eed9a0'
 def steel(p,q,r,c=metal):bar(p,q,r,c,14,kind='steel')
 def tube(p,r,h,c=metal,n=22,k='steel',b=.008):cyl(p,r,h,c,n=n,b=b,kind=k)
 def fence(p,d,c=snow):box(p,d,c,.009,kind='enamel',rounds=1)
 def vanePlate(v,c):
  geo(v,[list(range(len(v)))],c,False,kind='enamel')
  for i in range(len(v)):steel(v[i-1],v[i],.011,c)
 def plinth(p,sz):
  x,y,z=p;w,d=sz
  for i,(a,b,t,h,c)in enumerate([(w+.061,d+.061,.03,.109,'65717d'),(w,d,.104,.083,'c7d3d5')]):
   box((x,y,z+t),(a,b,h),c,.019,kind='rock')
 def boot(x,y,z):
  for h,w,k,c in [(0,.132,.049,ink),(.047,.113,.056,metal),(.112,.083,.086,'385476')]:tube((x,y,z+h),w,k,c)
 def strip(x,y,z,w,dx,dy):
  n=round(w/.236)
  for step in range(n+1):
   q=step/n
   X=x+w*q*dx;Y=y+w*q*dy
   fence((X,Y,z+.24),(.084,.084,.498 if step%4 else .565),white)
   tube((X,Y,z+(.496 if step%4 else .546)),.066,.051,snow,n=6,k='enamel')
  for h in [.117,.382]:fence((x+dx*w*.5,y+dy*w*.5,z+h),(w*dx+.031,w*dy+.031,.065),'a3acac')
 part('观测场','选择开阔、平坦的场地，减小建筑物和树木对风、气温与降水观测的干扰。仪器高度与间距为示意。',(-.314,-1.436,.034),(0,0,0),fern,'rock')
 edge=patch(lambda x,y:-.022+.013*sin(31*x)*cos(32*y),lambda x,y,z:tint(mix('517c3a','96b73f',.49+.21*N(x,y)),.972+.187*fb(x,y,15)),-2.976,2.976,-1.937,1.937,77,55)
 strata(edge,-.367,['74533d','bb783d','8a4b2b','ca8c53','836438'],rough=.419)
 billet(w=5.958,d=3.894,bottom=-.358)
 strip(-2.849,1.804,0,5.698,1,0)
 for j in [-1,1]:strip(j*2.845,-1.671,0,3.48,0,1)
 for i in range(45):
  x=rnd(-2.751,2.726);y=rnd(-1.812,1.645)
  if abs(x)<2.116 and y>-.886:continue
  for j in range(3):
   a=tau*j/3
   brush([(x,y,-.041),(x+.012*cos(a),y+.011*sin(a),.022),(x+.066*cos(a),y+.076*sin(a),rnd(.055,.135))],.017,R.choice(['86a331','c9bc41','236734']),5,'wax')
 for j in range(7):
  box((-1.076+j*.28,-1.083,.012),(.226,.337,.048),'acaaa0',.023,rot(z=.027*sin(j)),kind='rock')
 # Isolated pad, grounded mast and cardinal directions.
 x,y=.285,.632
 plinth((x,y,.007),(.61,.589))
 boot(x,y,.165)
 for t,r,h,c in [(1.549,.062,2.704,'abbecd'),(.412,.069,.525,snow),(.768,.07,.149,'d7452f'),(2.372,.092,.136,ink),(3.035,.071,.437,snow),(3.224,.086,.159,blue)]:tube((x,y,t),r,h,c)
 # Braces and a small electronics box
 for i in range(3):
  a=tau*i/3
  steel((x,y,1.163),(x+.437*cos(a),y+.437*sin(a),.152),.021,metal)
  tube((x+.437*cos(a),y+.437*sin(a),.073),.068,.183,ink)
 box((x-.087,y-.083,.891),(.342,.213,.338),'f4f9fc',.036,kind='enamel')
 fence((x-.096,y-.202,.903),(.199,.033,.126),blue)
 for j in range(4):fence((x-.162+.041*j,y-.227,.914),(.019,.023,.044),'88e6e2')
 for i in range(4):
  t=tau*i/4;loc=pose(x,y,2.038,rz=t)
  steel(loc((.053,0,0)),loc((.531,0,0)),.017,ink)
  # An orthogonal, four-point bearing rose; north is the red tip.
  bar(loc((.51,0,0)),loc((.643,0,0)),.049,'db3c28' if i==1 else blue,8,kind='enamel')
 # A Stevenson screen with overlapping white louvers facing away from the sun.
 sx,sy=-1.599,-.095
 part('百叶箱','白色箱体减少太阳辐射的影响。百叶片允许空气流通，箱内温湿度计测量周围空气的状况。',(sx-.107,sy-.561,1.412),(-.307,0,1.168),royal,'enamel')
 for i in [-1,1]:
  for j in [-1,1]:
   a,b=sx+i*.536,sy+j*.437
   plinth((a,b,-.017),(.201,.206));steel((a,b,.16),(a,b,1.849),.041,snow)
   fence((a,b,1.35),(.114,.101,.907))
 for j in [-1,1]:
  steel((sx-.534,sy+j*.437,.189),(sx+.531,sy+j*.437,.863),.033,snow)
  steel((sx-.534,sy+j*.437,.867),(sx+.531,sy+j*.437,.189),.033,white)
 for z,w,d,h,c in [(.877,1.254,1.045,.064,snow),(.943,1.205,1.007,.083,white),(1.837,1.263,1.123,.119,white),(1.933,1.401,1.209,.041,'9db2b7'),(1.977,1.462,1.252,.062,white)]:
  fence((sx,sy,z),(w,d,h),c)
 for j in range(11):
  z=.995+j*.07
  for sign in [-1,1]:
   box((sx,sy+.481*sign,z),(1.035,.139,.039),snow,.008,rot(-sign*.51,0,0),kind='enamel',rounds=1)
   box((sx+.566*sign,sy,z),(.143,.786,.039),white,.007,rot(0,sign*.49,0),kind='enamel',rounds=1)
 for j in [-1,1]:
  fence((sx+j*.452,sy-.559,1.375),(.057,.046,.837))
  for k in [-1,1]:
   box((sx+j*.461,sy-.593,1.38+.261*k),(.089,.033,.089),'697b82',.008,kind='steel')
 fence((sx,sy-.56,1.378),(.068,.041,.827))
 fence((sx-.073,sy-.594,1.376),(.044,.034,.154),'7d7158')
 fence((sx+.204,sy-.573,1.731),(.228,.044,.072),'135483')
 part('风杯','三个风杯固定在同一根转轴上。调节风速，比较单位时间内的旋转快慢，模型转速按教学比例演示。',(x,y,3.365),(0,0,.914),cyan,'steel')
 lathe((x,y,3.247),[(.007,0),(.126,0),(.132,.116),(.092,.179),(.008,.191)],blue,35,kind='enamel')
 tube((x,y,3.44),.059,.046,cream)
 for i in range(3):
  t=i*tau/3
  d=V((cos(t),sin(t),0));n=V((-sin(t),cos(t),0))
  q=V((x,y,3.316))+d*.606
  steel((x,y,3.321),q,.022,snow)
  lathe(q,[(.01,-.208),(.101,-.181),(.173,-.119),(.201,-.023),(.201,.011),(.183,.014),(.181,-.033),(.146,-.097),(.106,-.143),(.008,-.184)],'173961',36,n,kind='enamel')
  ring(q+n*.008,.2,.012,'d8e8ef',34,7,n,kind='steel')
 part('风向标','箭头迎着风吹来的方向。风从北面吹来时，记录为北风。转动模型时，红色固定短杆始终指北。',(x,y+.696,2.596),(0,0,.423),'bd3922','enamel')
 steel((x,y-.98,2.646),(x,y+1.143,2.646),.039,'e8f1f5')
 vanePlate([(x,y-.191,2.658),(x,y-1.039,2.885),(x,y-1.039,2.392),(x,y-.191,2.622)],'167abe')
 for d in [.817,.914]:
  steel((x+.013,y-d,2.477),(x+.013,y-d,2.781),.027,'f5f5df')
 vanePlate([(x,y+1.263,2.646),(x,y+.584,2.904),(x,y+.641,2.646),(x,y+.584,2.384)],'d53917')
 vanePlate([(x,y+1.245,2.646),(x-.168,y+.592,2.646),(x+.175,y+.592,2.646)],'ed5825')
 for z,r,h,c in [(2.579,.115,.218,'344f65'),(2.691,.107,.081,'d04525'),(2.739,.091,.084,'f5b654')]:tube((x,y,z),r,h,c)
 cx,cy=1.881,-.121
 part('雨量器','水平的承水口接住降水，漏斗将水导入容器。用收集的水量除以承水口面积，可换算成降水深度。',(cx-.078,cy-.26,1.199),(.408,0,.627),royal,'steel')
 plinth((cx,cy,0),(.811,.833))
 lathe((cx,cy,0),[(.001,.143),(.29,.143),(.328,.182),(.328,.806),(.356,.863),(.369,1.228),(.368,1.296),(.348,1.306),(.327,1.268),(.313,.822),(.303,.211),(.001,.211)],'b5c4d3',61,kind='steel')
 for z,r,c in [(.225,.337,ink),(.274,.335,'3b81ba'),(.801,.333,snow),(.853,.347,blue),(1.226,.374,blue),(1.294,.364,snow)]:
  ring((cx,cy,z),r,.022,c,41,6,kind='enamel')
 lathe((cx,cy,1.211),[(.037,-.516),(.041,-.344),(.308,-.084),(.339,.05),(.344,.096)],'5e809b',46,kind='steel')
 fence((cx,cy-.336,.533),(.215,.033,.294),'253c53')
 for i in range(7):fence((cx-.044,cy-.358,.424+i*.036),(.078 if i%3 else .14,.015,.014),'f0ea89')
 o.study('风杯 风速 风向 风向标 雨量器 百叶箱 观测场','风向标的箭头指向西北，应该记录为什么风？','风向用风吹来的方向命名，风杯转速反映风速。',['西北风','东南风','东北风'],'风向标的箭头迎风，风从西北方向吹来，流向东南方向。',first=2,layers=False,controls=[dict(key='wind',label='来风方向',items=['北风','东北风','东风','东南风','南风','西南风','西风','西北风'],start=2),dict(key='speed',label='风速',min=0,max=14,step=1,unit='m/s',start=4)],presets=[['静风',dict(speed=0,part=2)],['西北风',dict(speed=7,wind=7,part=3)]],steps=['观察白色百叶箱上的叶片，思考如何遮挡直射阳光又让空气流通。','把风速调为零再逐步增大，观察风杯的转动。','把来风方向设成西北风，观察箭头与指北红杆的夹角。'])
 o.export()



def stoneCase():
 o=globe('stoneCase','岩石标本 · 对比三大类岩石','地形地图','高中',(.326,.695,1),1.04)
 # Three weathered hand specimens. Noise is evaluated on the surface,
 # not the UV square, so the veining continues over the back and edges.
 def display(x,sz):
  a,b=sz
  plate((x,0,-.292),a,b,.218,'2c485a','e1b373')
  box((x,0,-.059),(a-.156,b-.161,.082),'605e57',.037,kind='rock')
  box((x,0,-.026),(a-.196,b-.191,.04),'484047',.017,kind='rock')
  for j in [-1,1]:
   for k in [-1,1]:tick(x+j*(a*.5-.11),k*(b*.5-.118),-.042,.037)
 def body(pos,radii,seed,expo,tone,relief=.14,m=155,n=91):
  r=V(radii);p=V(pos)
  def rock(u,v):
   t=tau*u;s=pi*(v-.5)*.999965
   q=V((sgnp(cos(s)*cos(t),expo),sgnp(cos(s)*sin(t),expo),sgnp(sin(s),expo)))
   dt=noise.noise(q*1.624+V((seed,seed-.341,1.445)),noise_basis='PERLIN_ORIGINAL')
   dt+=.45*noise.noise(q*3.67,noise_basis='PERLIN_ORIGINAL')+.21*noise.noise(q*8.616)+.119*noise.noise(q*21.313)
   w=V((q.x,q.y,q.z+.072*q.x*q.y+.141*q.x))
   return p+r*w*(1+relief*dt)
  grid(m,n,rock,lambda u,v:tone(*(rock(u,v)-p)),kind='rock')
  return rock
 part('花岗岩 · 岩浆岩','地下岩浆缓慢冷却形成的侵入岩。转动标本，找出浅色长石、灰色石英与暗色矿物交错形成的颗粒。',(-2.331,-.41,.804),(-.631,0,0),'9d5727','rock')
 display(-2.353,(2.164,2.17))
 def granite(x,y,z):
  v=V((x,y,z))
  a=noise.noise(v*7.916);b=noise.noise(v*19.81);c=noise.noise(v*43.043)
  if a+.266*b<-.141:s='483e46' if c>.071 else '252631'
  elif b+.11*a<-.155:s='90928c'
  elif a+b+c>.231:s='e6a48e'
  else:s='c8b2a4'
  return tint(s,.966+.17*c+.144*b+.046*N(x,y))
 rock=body((-2.353,0,.686),(.875,.839,.638),1.31,.639,granite,.222,174,104)
 for i in range(364):
  u=rnd(.001,1);v=rnd(.238,.866);p=rock(u,v)
  c=R.choice(['353844','f7c4a5','fdd6ba','b37272','394047','ede8de'])
  g=rnd(.018,.059)
  ball(p,(g,rnd(.3,.821)*g,rnd(.365,.77)*g),c,6,4,rot=rot(rnd(0,4),rnd(0,4),rnd(0,3.142)),e=.751,kind='rock')
 part('砂岩 · 沉积岩','砂粒沉积后经历压实、胶结形成砂岩。顺着深浅相间的纹路寻找层理，比较颗粒的大小。',(.114,-.822,.727),(0,-.383,.236),'a64c1b','rock')
 display(0,(2.143,2.226))
 def ripple(x,y,z):return z+.066*x-.113*y+.039*sin(4.63*x-2*y)+.016*fb(x,z,12)
 def sand(x,y,z):
  h=ripple(x,y,z)
  a=h*6.453+.116*sin(h*12);b=h*29.189
  return tint(mix('ac5e31','ffd09a',.5+.288*sin(a*tau)+.158*sin(b*tau)+.077*fb(x,y+z,20)),.916+.071*N(x,z)+.092*fb(x,z,16))
 rock=body((0,0,.568),(.876,.868,.504),.264,.397,sand,.089,152,109)
 for j in range(7):
  d=.139*j-.372
  pts=[]
  for i in range(105):
   u=i/104
   v=.5
   for k in range(10):
    p=rock(u,v)
    x,y,z=p
    z-=.568
    slope=min(.2,.48*.6**k)
    v=min(.983,max(.016,v+slope*(1 if d>ripple(x,y,z) else -1)))
   pts.append(rock(u,v))
  pipe(pts,.006 if j%2 else .008,'deb082' if j%3 else 'a86837',5,kind='rock')
 for i in range(135):
  p=rock(rnd(0,1),rnd(.279,.879))
  shingle(*p,rnd(.008,.026),R.choice(['cf712b','fee2bb','fff2ca']))
 part('片麻岩 · 变质岩','高温、高压等条件改变原有岩石的矿物组合和结构。观察明暗条带，思考它与沉积层理有何不同。',(2.281,-.653,.961),(.686,.161,0),'454b62','rock')
 display(2.353,(2.164,2.17))
 def gneiss(x,y,z):
  q=(z+.277*x+.12*y)+.053*sin(4.457*x+y*3.87)+.073*fb(x,z,3.6)
  a=sin(q*34.839)+.384*sin(q*116.399)+.131*sin(244*q)
  return tint(mix('363341','d2d1bf',smooth(-.569,.854,a)),1+.094*N(x,y)+.19*fb(x+y,z,27))
 rock=body((2.353,0,.711),(.802,.832,.651),3.12,.483,gneiss,.157,152,115)
 for i in range(187):
  p=rock(rnd(.038,.977),rnd(.238,.813))
  c=gneiss(p.x-2.353,p.y,p.z-.711)
  ball(p,(rnd(.013,.059),.016,.013),c,6,4,rot=rot(0,.277,.187),kind='resin')
 o.study('三大类岩石 花岗岩 片麻岩 砂岩 岩石圈物质循环','砂岩中深浅不同的沉积层，最直接反映哪种过程？','岩浆冷凝形成岩浆岩，沉积物成岩形成沉积岩，原岩变质形成变质岩。',['物质分层沉积','岩浆在地下冷却','原岩完全熔融'],'沉积条件改变能留下深浅不同的层理。仅凭一项外观特征不一定可以可靠鉴定岩石，还要考虑矿物成分和产状。',first=1,splitTitle='拉开标本',layerName='标本间距',steps=['把标本分开，依次放大，比较矿物颗粒、层理与明暗条带。','分别转动砂岩和片麻岩，观察这些条纹如何从正面延伸到侧面。','说出三块标本分别属于哪大类岩石，并解释各自成因。'])
 o.export()

def basaltDike():
 o=globe('basaltDike','岩脉穿插与相对年代','地形地图','高中',(.51,.389,1),1.061)
 z0=-1.201
 def line(z,y):return -.202+.453*z+.064*sin(z*7.421)+.071*cos(3*y-z)+.164*y+.012*N(4*z,y)
 def erosion(x,y):return .734+.11*sin(1.77*x+.23*y)+.038*cos(6*y+1*x)+.018*N(x,y)
 layers=[(0,'655543'),(.073,'8a5035'),(.113,'be6945'),(.195,'774338'),(.317,'edbb78'),(.431,'b47a46'),(.609,'85553c'),(.713,'d39567'),(.771,'a8502f'),(.892,'dda462')]
 # The layers meet each wall of the intrusion at exactly the same sampled height.
 def boundary(side,z,y):return line(z,y)+side*(.185+.028*N(z,y))
 def poi(s,t,y,side):
  z=z0+t*2.081
  for i in range(3):
   x=lerp(boundary(side,z,y),side*3.056,s)
   z=lerp(z0,erosion(x,y),t)+.125*sin(t*pi)*sin(1.36*x+.49*y)
  return x,y,z
 for si in [-1,1]:
  if si<0:
   part('沉积岩层','先看浅黄色标志层。两侧岩层在岩脉边缘中断，说明它们在岩浆侵入之前已形成。',(-1.688,-1.889,-.476),(0,0,0),'99512c','rock')
   billet(d=3.793,bottom=z0)
  def rock(t,j):return tint(layers[j][1],.934+.068*N(t,j)+.05*fb(t,j,61))
  for j,(base,c)in enumerate(layers):
   end=layers[j+1][0] if j+1<len(layers) else 1
   for s in [-1,1]:
    grid(72,5,lambda u,v:poi(u,lerp(base,end,v),s*1.889,si),lambda u,v:rock(u,j),False,si*s>0,kind='rock')
   for s in [0,1]:
    grid(61,4,lambda u,v:poi(s,lerp(base,end,v),u*3.778-1.889,si),lambda u,v:rock(u*1.387,j),False,(s==0)==(si>0),kind='rock')
  for level in [0,1]:
   grid(72,53,lambda u,v:poi(u,level,v*3.778-1.889,si),lambda u,v:rock(u,9 if level else 0),False,(level==1)==(si<0),kind='rock')
 part('侵入岩脉','岩浆沿裂隙侵入，冷却后留下近直立的岩脉。岩脉比被它切穿的岩层年轻。',(-.477,-1.889,.057),(-.19,-.89,.121),'484454','rock')
 def slot(u,v,y):
  a=V(poi(0,v,y,-1));b=V(poi(0,v,y,1))
  return a.lerp(b,u)
 C=lambda u,v:tint(mix('292338','635e65',.364+.353*cos(21*u+2*sin(17*v))),1+.207*fb(u,v,23))
 for sign in [-1,1]:
  grid(13,76,lambda u,v:slot(u,v,1.889*sign),C,False,sign>0,kind='rock')
  grid(57,65,lambda u,v:slot((sign+1)*.5,v,u*3.778-1.889),C,False,sign<0,kind='rock')
 for j in range(2):grid(17,57,lambda u,v:slot(u,j,v*3.778-1.889),C,False,not j,kind='rock')
 for i in range(107):
  x,y,z=slot(rnd(.013,.961),rnd(.017,.948),-1.889)
  shingle(x,y,z,rnd(.008,.033),'aa8968' if i%7==0 else '524551')
 part('侵蚀面','原有岩层和岩脉上端都被这道起伏面截断。它记录了后期的侵蚀过程。',(1.155,-1.891,erosion(1.155,-1.891)),(0,0,.452),ochre,'rock')
 patch(lambda x,y:erosion(x,y)+.011,lambda x,y,z:tint('f2ae58',1+.078*N(x,y)),-3.057,3.057,-1.899,1.899,95,64)
 for j in [-1,1]:
  grid(119,3,lambda u,v:(6.114*u-3.057,1.898*j,erosion(u*6.114-3.057,1.891*j)-.021+.07*v),'ffd487',False,j==1,kind='rock')
 for idx in range(100):
  x=rnd(-2.951,2.966);y=rnd(-1.811,1.811);shingle(x,y,erosion(x,y)+.022,rnd(.012,.041),'dca067')
 part('上覆岩层','最上部的新岩层盖住了侵蚀面，岩脉没有穿过它。因而这层岩石比岩脉年轻。',(1.66,-.184,1.331),(.152,0,1.029),fern,'rock')
 def top(x,y):return 1.247+.067*hills(x,y)+.173*sin(.63*x-.387*y)
 patch(top,lambda x,y,z:warmth(mix('75993c','bcbc43',.458+.36*fb(x,y,1.297)),x,y),-3.056,3.056,-1.89,1.89,94,56)
 for j in [-1,1]:
  for a in [0,1]:
   for u,v,c in [(0,.226,'9d7044'),(.226,.711,'ce9c6a'),(.711,.953,'735134'),(.953,1,'6da342')]:
    def f(t,w):
     x,y=[(t*6.112-3.056,j*1.891),(j*3.056,t*3.782-1.891)][a]
     return (x,y,lerp(erosion(x,y)+.031,top(x,y),lerp(u,v,w)))
    grid(77,3,f,lambda u,v:tint(c,1+.049*N(5*u,v)),False,(j>0)!=a,kind='rock')
 native(top,lambda x,y,z:hills(x,y,2)>.103,174,(-2.98,2.983,-1.829,1.832))
 o.study('地层年代 穿插关系 侵入岩 岩脉 沉积盖层 侵蚀','图中岩脉切穿下部岩层，却被上覆岩层覆盖。三者从老到新的次序是什么？','侵入体晚于被它切穿的岩层，覆盖物晚于被它覆盖的侵蚀面。',['下部岩层、岩脉、上覆岩层','岩脉、上覆岩层、下部岩层','上覆岩层、下部岩层、岩脉'],'下部已经形成的岩层被侵入体截断。侵蚀后新沉积的岩层覆盖其上，因此最年轻。',first=1,splitPart=2,steps=['沿浅色沉积层向岩脉方向移动，看看岩层在哪里被切断。','拆开上覆岩层，观察侵蚀面的位置。','把三者按相对年代排序，指出哪条接触关系是证据。'])
 o.export()



def portLink():
 o=globe('portLink','集装箱港 · 海铁联运','产业区域','高中',(.908,.792,1),1.032)
 red='d33622';ap='ff9a23';yellow='ffc12e';black='123048';ink='143755';white='eff5f2'
 def clad(x,y,z,w,d,h,c,r=.008,k='enamel'):box((x,y,z),(w,d,h),c,0 if r<=.005 else r,kind=k,rounds=1)
 def stay(x,y,z,X,Y,Z,c=white,w=.021):bar((x,y,z),(X,Y,Z),w,c,8,kind='steel')
 def pack(x,y,z,c):
  clad(x,y,z+.145,.692,.328,.286,c,.017)
  for j in [-1,1]:
   dy=y+j*.166
   clad(x,dy,z+.14,.656,.013,.213,tint(c,.746),.002)
   for k in range(11):
    clad(x+.054*(k-5),dy,z+.14,.026,.031,.214,tint(c,1.08),.005)
   for dz in [.026,.257]:clad(x,dy,z+dz,.702,.036,.032,tint(c,1.143))
   for k in range(2):clad(x+j*.349,y+.164*(k-.5),z+.142,.021,.149,.243,tint(c,.839),.005)
   for k in range(4):clad(x+j*.361,y+.07*(k-1.5),z+.142,.016,.012,.222,'c9c2b3',.002,'steel')
  clad(x-.205,y-.189,z+.197,.127,.016,.049,white,.003)
  for k in range(9):clad(x+.069*(k-4),y,z+.287,.029,.303,.017,tint(c,1.16),.004)
 def wheel(x,y,z):
  cyl((x,y,z),.059,.038,ink,Y,14,.006,kind='rubber')
  for k in [-1,1]:cyl((x,y+k*.022,z),.033,.012,'a7bbc3',Y,12,.003,kind='steel')
 def frame(x,y,z,w):
  clad(x,y,z,w,.412,.066,ink)
  for p in [-1,1]:
   clad(x,y+p*.207,z-.034,w,.037,.038,'b57639')
   for k in [-1,1]:
    for j in [-1,1]:wheel(x+j*(.32*w+.069*k),y+p*.143,z-.091)
 x=.099;ship=-1.096;rail=1.314
 part('泊位与堆场','货轮靠泊岸边，堆场让等待转运的集装箱集中存放。码头水深、岸线和陆上空间都会限制港区选址。',(-2.161,.463,.561),(0,0,0),'506979','rock')
 billet(d=4.641,w=6.77,bottom=-.45,c='384f5c')
 edge=patch(lambda x,y:.009*sin(8*x)*cos(16*y),lambda x,y,z:tint(mix('118eb0','08597c',unit(y*.469+1)),1+.087*fb(x,y,7)),-3.371,3.371,-2.315,.241,84,42,'ice')
 strata(edge,-.451,['103851','10536b','166e84','128795'],.075,kind='ice')
 for j in range(40):
  u=rnd(-3.117,3.114);v=rnd(-2.231,-.117)
  if abs(u)<2.818 and abs(v-ship)<.661:continue
  foam(u,v,.021,rnd(.093,.366),'78d1db')
 clad(0,1.113,-.021,6.762,2.407,.773,'495a61',.039,'rock')
 clad(0,1.113,.382,6.772,2.434,.057,'d3c6a1',.011,'rock')
 clad(0,1.093,.416,6.747,2.397,.049,'7f8b86',.016,'rock')
 for j in range(24):
  u=(j-11.5)*.279;clad(u,-.123,.392,.271,.054,.066,ink if j%2 else yellow)
  if j%3==0:
   clad(u,-.174,.205,.168,.102,.341,'1e2630',.021,'rubber')
   cyl((u,.038,.467),.063,.151,black,n=12,kind='steel')
   cyl((u,.038,.552),.078,.028,ap,n=12,kind='steel')
 for y in [.103,.919,1.615,2.172]:
  for i in range(12):clad((i-5.5)*.539,y,.446,.369,.019,.014,white,.003)
 for i,(dx,dy) in enumerate([(-2.756,.31),(-2.756,.69),(-1.96,.311),(-1.955,.699),(2.777,.366),(1.991,.477),(-2.437,1.92),(2.653,1.949),(1.899,1.918)]):
  pack(dx,dy,.447,[red,royal,ap,'178687','cf6214'][i%5])
  if i in [0,1,6,7]:pack(dx,dy,.744,['e6be4c','2788ba'][i%2])
 part('集装箱船','相同外形规格的集装箱可以在不同运输方式之间换装，箱内货物无须逐件装卸。',(-1.832,ship-.578,.393),(0,0,0),royal,'enamel')
 outline=[(-2.713,-.293),(-2.523,-.536),(-1.984,-.583),(1.91,-.579),(2.491,-.345),(2.991,-.048),(3.003,.037),(2.481,.342),(1.914,.581),(-1.987,.587),(-2.521,.526),(-2.714,.291)]
 sec=[(.823,.747,-.17,'580e0b'),(.948,.946,.15,'d6392c'),(.961,.954,.162,'142e4e'),(1.,1.,.553,'165583'),(1.009,1.013,.59,'efefec'),(1.007,1.012,.638,'113557'),(.967,.977,.641,'506772')]
 for i,((a,b,z,c),(A,B,t,D))in enumerate(zip(sec,sec[1:])):
  n=len(outline)
  vs=[(x*u,ship+y*v,w)for u,v,w in [(a,b,z),(A,B,t)] for x,y in outline]
  geo(vs,[(j,(j+1)%n,n+(j+1)%n,n+j)for j in range(n)],c,False,kind='enamel')
 geo([(x*.967,ship+y*.977,.641)for x,y in outline],[tuple(range(len(outline)))],'486376',False,kind='enamel')
 for j in [-1,1]:
  for k in range(19):
   u=-2.298+k*.231
   stay(u,ship+j*.543,.627,u,ship+j*.543,.738,w=.009)
   if k%2==0:
    cyl((u,ship+j*.576,.482),.032,.029,black,Y,n=14,kind='steel')
  stay(-2.309,ship+j*.543,.738,1.946,ship+j*.543,.738,w=.01)
 for j in range(5):
  for k in range(3):
   if j==2 and k==1:continue
   u=x+(j-2)*.755;v=ship+.361*(k-1)
   pack(u,v,.648,['b93820','178f96','28659f','eea81c'][(2*j+k)%4])
   if j in (0,4) and k>0:pack(u,v,.947,[ap,white][k-1])
 # Bridge, radar, service deck and funnel.
 for z,w,d,h,c in [(.826,.671,.823,.351,white),(1.056,.569,.777,.196,white),(1.185,.619,.899,.101,ink),(1.259,.666,.944,.067,white),(1.301,.375,.644,.038,ap)]:clad(-2.139,ship,z,w,d,h,c,.021)
 for j in range(6):clad(-1.834,ship+(j-2.5)*.138,1.184,.021,.016,.122,white)
 for j in range(4):clad(-2.316+.119*j,ship-.401,1.06,.082,.028,.069,'314d6c')
 for z,h,c in [(1.158,.556,'be3626'),(1.367,.118,ink)]:clad(-2.463,ship,z,.166,.334,h,c,.024)
 stay(-2.068,ship,1.312,-2.068,ship,1.707,black,.014);clad(-2.068,ship,1.651,.097,.306,.063,white)
 part('岸桥','横梁从码头向船舶上方延伸。小车沿梁移动，吊具负责垂直提升，二者配合避开船舷和相邻集装箱。',(x-.529,.221,1.856),(0,0,0),'b65410','enamel')
 for s in [-1,1]:
  u=x+s*.459
  for v in [.201,1.965]:
   clad(u,v,.569,.18,.387,.227,ink,.029)
   clad(u,v,.707,.238,.379,.119,red,.023)
   for j in [-1,1]:stay(u-.097,v+.123*j,.506,u+.098,v+.123*j,.506,black,.062)
   clad(u,v,1.492,.117,.152,1.604,ap)
   for j in range(5):clad(u,v,.864+.075*j,.127,.161,.051,'2f3842' if j%2 else yellow)
   for j in range(12):clad(u-.042,v-.092,1.325+.079*j,.107,.028,.023,white,.004)
  clad(u,.092,2.306,.162,4.519,.166,ap,.021)
  clad(u,.164,2.151,.077,4.294,.075,ink)
  for j in range(17):
   dy=.236*j-1.84
   stay(u,dy,2.192,u,dy+.117,2.311,yellow,.026)
   stay(u,dy+.117,2.311,u,dy+.236,2.192,yellow,.026)
  for j in [-1,1]:stay(u,.244,3.329,u,.244+1.596*j,2.373,'5a7280',.019)
  stay(u,.247,2.243,u,.247,3.421,ap,.049)
  stay(u,.973,2.375,u,.247,3.262,ap,.036)
  stay(u,.258,3.079,u,-1.961,2.389,'60788a',.017)
  for j in range(3):clad(u,.242,3.387-.091*j,.098,.11,.047,white)
  stay(u,.288,1.318,u,.896,2.266,ap,.043)
 for u in [-1.971,.133,1.891]:clad(x,u,2.38,1.047,.098,.096,ap,.012)
 clad(x,.247,3.351,1.052,.103,.095,ap)
 clad(x,1.963,2.593,1.112,.574,.317,'e2e8e7',.047)
 for i in range(4):clad(x+(i-1.51)*.221,1.666,2.602,.183,.041,.152,ink,.009)
 part('铁路接驳','箱子落在铁路平车上后，列车可将其运往内陆。铁路、公路等运输线连接港口与经济腹地。',(1.612,rail,.912),(0,0,0),'22655b','steel')
 for j in range(38):clad(-3.278+.178*j,rail,.458,.063,.489,.034,'44382b',.004,'wood')
 for j in [-1,1]:clad(0,rail+j*.142,.487,6.738,.026,.033,'bcc9c9',.005,'steel')
 for k in [-1,0,1]:
  u=x+k*1.357;frame(u,rail,.657,1.315)
  if k:pack(u,rail,.696,'118577' if k>0 else '195676')
 for j in range(2):clad(x+2.092+.189*j,rail,.622,.251,.065,.031,ink)
 frame(x+2.621,rail,.657,1.019)
 clad(x+2.621,rail,.83,.959,.421,.284,red,.038)
 clad(x+2.816,rail,1.026,.479,.422,.198,white,.024)
 clad(x+2.811,rail,1.177,.516,.454,.049,'455569',.01)
 clad(x+2.821,rail-.213,1.052,.311,.037,.124,ink)
 part('在途箱','先垂直起吊，待底面高于障碍物后再水平移动，最后下降到铁路平车。拖动此箱或播放换装。',(x,ship-.181,.892),(0,0,0),'be3120','enamel')
 pack(x,ship,.648,'e13b22')
 clad(x,ship,.996,.756,.384,.073,yellow,.019)
 for j in range(8):clad(x+.093*(j-3.5),ship-.191,.998,.049,.018,.061,ink,.003)
 for i in [-1,1]:
  for j in [-1,1]:clad(x+.335*i,ship+.16*j,.95,.047,.055,.119,ink)
 part('起升索','吊具通过钢索连接小车。起升阶段钢索收短，横移阶段箱体高度保持不变。',(x+.313,ship-.104,1.592),(0,0,0),slate,'steel',minor=True)
 for i in [-1,1]:
  for j in [-1,1]:stay(x+.291*i,ship+.107*j,1.039,x+.291*i,ship+.107*j,2.083,'345273',.011)
 part('小车','小车装在岸桥横梁上，带动起升机构和箱体往返于船舶与码头。',(x,ship,2.157),(0,0,0),'a34b20','enamel',minor=True)
 clad(x,ship,2.15,.871,.393,.157,red,.029)
 clad(x,ship,2.075,.757,.311,.099,ink,.018)
 for j in [-1,1]:
  for i in [-1,1]:cyl((x+.402*i,ship+.129*j,2.191),.063,.088,ink,X,18,.008,kind='rubber')
 o.study('物流 港口 岸桥 集装箱 交通区位 海铁联运','港口把铁路引入前沿作业区，最直接的好处是什么？','海运与铁路通过集装箱换装衔接，扩大港口服务范围。',['减少中间倒运环节','增加航道天然水深','消除海上的风浪'],'铁路接近码头，能减少装卸和短途倒运。航道、泊位和腹地运输共同影响港口的服务能力。',first=4,layers=False,controls=[dict(key='transfer',label='换装进度',min=0,max=100,step=1,start=32,unit='%')],defaultTitle='起吊',presets=[['船上',dict(transfer=0)],['横移',dict(transfer=49,part=2)],['接驳完成',dict(transfer=100,part=3)]],steps=['选择船上预设，沿岸线找出泊位、堆场与铁路平车。','播放换装，注意垂直提升与水平移动的先后次序。','转到背面确认箱子落到铁路平车上，解释海港的经济腹地为什么会扩大。'])
 o.export()



def waterTable():
 o=globe('waterTable','河水与地下水的补给','水文环境','高中',(.287,.377,1),1.039)
 base=-1.191
 def ht(x,y):
  return (1.111+.094*hills(x*.957,y*.843)+.204*cos(x*1.85+y*.46)) if abs(x)>.911 else .898
 def tintbank(x,y,z):return warmth(mix('699733','e8b461',smooth(1.361,.875,abs(x))),x,y)
 part('透水河床','图中河床由可透水的砂砾构成，河水和两岸浅层地下水之间有水力联系。',(.744,-1.911,-.564),(0,0,0),ochre,'rock')
 billet(d=3.896,bottom=base)
 for u,v,c in [(-1.204,-1.068,'473d39'),(-1.068,-.844,'694e3a'),(-.844,-.781,'83624c'),(-.781,-.724,'ba8455'),(-.724,-.606,'bd905b')]:
  box((0,0,.5*(u+v)),(6.104,3.826,v-u+.004),c,.013,kind='rock')
 for i in range(122):
  x=rnd(-.991,.99);y=-1.919 if i<44 else rnd(-1.894,1.854)
  shingle(x,y,-.584,rnd(.027,.086),R.choice(['9a8c7b','b6a383','d59f62']))
 part('地下水位','青色上缘表示两岸观测点的地下水位。这里暂时保持它不变，单独改变河水位来比较。',(-1.666,-1.918,.106),(0,0,0),royal,'ice')
 for j in [-1,1]:
  x=j*1.981
  box((x,0,-.238),(2.143,3.832,.695),'1c8899',.008,kind='ice')
  box((x,0,.105),(2.149,3.857,.022),'93edd3',.009,kind='resin')
  # Distorted ellipsoids suggest the pores between saturated gravel.
  for t in range(196):
   u=j*rnd(.957,3.021);z=rnd(-.543,.048)
   ball((u,-1.921,z),(rnd(.016,.059),.012,rnd(.012,.043)),R.choice(['94cebf','7aa9a0','0a7390','116284']),7,4,kind='rock',e=.789)
  for t in range(18):
   u=j*(1.025+t*.112)
   box((u,-1.947,.088),(.071,.014,.019),'f9fcea',.003,kind='wax')
 part('河岸土层','降水入渗可以补给浅层地下水。图中不同时改变两岸水位，以便比较水位差的影响。',(1.893,-1.915,.619),(0,0,0),fern,'rock')
 for j in [-1,1]:
  a,b=sorted([j*.911,j*3.056])
  geobody(a,b,-1.911,1.911,.124,ht,tintbank,[('955a32',0),('e2b273',.269),('bf824d',.413),('a6713e',.677),('795231',.885)],32,42)
  for i in range(27):
   x=j*rnd(1.513,2.946);y=rnd(-1.688,1.645)
   if j>0 and y<.776 and y>-.69:continue
   if i%3==0:fir(x,y,ht(x,y)-.024,rnd(.241,.729))
   else:coppice(x,y,ht(x,y)-.047,rnd(.228,.591),'749132')
  for k in range(36):
   x=j*rnd(.997,1.247);y=rnd(-1.834,1.861)
   shingle(x,y,ht(x,y),rnd(.024,.091),'afa57b')
 for i in range(2):
  x=2.277;y=(i-.5)*.604
  z=ht(x,y)
  box((x,y,z-.063),(.721,.506,.156),'96714b',.026,kind='rock')
  homestead((x,y,z+.016),1.59,'b45b34' if i==0 else '98502a',.127)
 part('河水位','拖动蓝色水体，或用右侧滑杆调节相对水位差。这里把河水位减去两岸地下水位，正号表示河水位更高。',(-.316,-.897,.103),(0,0,0),cyan,'ice')
 edge=patch(lambda x,y:.108+.007*N(x,y)+.007*sin(29*x+7*y),lambda x,y,z:tint(mix('3bd7da','188bc2',unit(.5-.27*y)),.982+.108*fb(x,y,6)),-.909,.909,-1.917,1.917,36,66,'ice')
 strata(edge,-.536,['085591','0a79ad','0b91b7','1dbacb'],.039,kind='ice')
 for i in range(26):foam(rnd(-.821,.833),rnd(-1.874,1.86),.121,rnd(.071,.263),'b9f2ff',1.601)
 for j in [-1,1]:
  part('左侧补给' if j<0 else '右侧补给','黄色箭头由水位较高处指向水位较低处。图中水位恰好相等时，没有这个水位差驱动的净流动。',(j*1.06,-1.966,-.224),(0,0,0),'cc6609','enamel',minor=True)
  start=V((1.658*j,-1.971,-.215));end=V((.472*j,-1.971,-.215))
  bar(start,start.lerp(end,.79),.037,'ffe36e',14,kind='enamel')
  lathe(end,[(.001,-.311),(.119,-.311),(.124,-.284),(.001,0)],'ffba33',21,(-j,0,0),kind='enamel')
 o.study('河流补给 地下水 潜水面 河床 水位差 丰水 枯水','两岸浅层地下水与河道连通，河水位升至高于地下水位时，水主要向哪里流？','水位差 = 河水位 − 地下水位。水力连通时，水由高水位处向低水位处流动。',['河水向两岸补给','两岸向河流补给','不再有水交换'],'此时河水位较高，水由河流向两岸渗流。水位差改变符号时，模型中的补给方向也会反转。',first=3,layers=False,controls=[dict(key='head',label='相对水位差',min=-60,max=60,step=2,start=-32,unit='cm')],defaultTitle='枯水期',presets=[['水位相同',dict(head=0,part=1)],['丰水期',dict(head=58)]],steps=['在剖面上辨认两岸浅层地下水与蓝色河水，找到两条水面的高度。','上下拖动蓝色水体，经过零刻度时看箭头如何变化。','固定两岸水位，用水位高低解释两种补给方向。'])
 o.export()

def montaneZones():
 o=globe('montaneZones','山地垂直自然带','水文环境','高中',(.207,.467,1),1.024)
 def ridge(x,y):
  a=(x+.284)*.794;b=(y-.214)*1.119
  r=sqrt(a*a+b*b)
  t=atan2(b,a)
  z=3.628-1.34*r+.148*cos(5*t+2*r)*sin(r*pi*.31)+.111*sin(7*t-3*r)
  w=.134+.168*sin(2*x+2*y)*sin(.771*x+.51*y)
  dry=.071+.409*smooth(.18,1.839,z)
  return max(w,z)+dry*(.941*hills(x*.942,y*.993)+.246*hills(x*2.791,y*2.168,2))
 def tintM(x,y,z):
  t=z+.093*hills(x*1.4,y*1.22)
  if t<.895:c=mix('64a03c','9fbd41',t+.036*fb(x,y,21))
  elif t<1.535:c=mix('45642d','598b46',.913*N(x,y))
  elif t<2.019:c=mix('a9bc65','737c41',.57*fb(x*6,y,3)+.428)
  else:c=mix('70605a','a59b89',.417+.559*N(x,y))
  return warmth(c,x,y)
 part('山麓林带','这里用湿润地区的高山为例。山脚较温暖，土壤和水分条件适合阔叶树生长。',(-1.779,-1.401,ridge(-1.779,-1.401)+.249),(0,0,0),'649225','rock')
 edge=patch(ridge,tintM,m=142,n=109)
 strata(edge,-.605,layersRock,.351)
 billet(bottom=-.598)
 for i in range(264):
  x=rnd(-2.944,2.942);y=rnd(-2.07,2.076);z=ridge(x,y)
  if z<.859 and x+y<3.67 and fb(x,y,.96)>.038:
   coppice(x,y,z-.018,rnd(.127,.379),R.choice(['6a9a36','578237','bec942','409054']))
  if .037<z<.299 and x>1.777 and y<-.812 and i%8==0:homestead((x,y,z+.01),.754,'ac5234',.192)
 part('山地针叶林','继续向上，气温总体降低。耐寒的针叶树占优势，再向上逐渐接近林线。',(1.263,-1.031,ridge(1.263,-1.031)+.126),(0,0,.301),'175f45','wax')
 for j in range(613):
  x=rnd(-2.971,2.95);y=rnd(-2.157,2.169);z=ridge(x,y)
  if .805<z<1.561 and fb(x,y,2)>-.277:fir(x,y,z-.045,rnd(.147,.343))
 part('高山草甸','接近或越过林线后，生长期缩短，高大乔木难以成林。低矮草本在适合的地段形成草甸。',(-.676,-.97,ridge(-.676,-.97)+.042),(0,0,.592),'517726','wax')
 for j in range(1189):
  x=rnd(-2.584,2.466);y=rnd(-1.668,2.079);z=ridge(x,y)
  if 1.516<z<1.977:
   if j%4==0:shingle(x,y,z+.011,rnd(.021,.051),'818475')
   else:
    for k in range(3):
     t=tau*k/3+3.78*j
     w=rnd(.034,.087)
     brush([(x,y,z-.035),(x+.009*cos(t),y+.009*sin(t),z+w*.5),(x+w*.593*cos(t),y+w*.663*sin(t),z+w)],.012,R.choice(['719627','b1bd2b','799632']),5,'wax')
 part('高山裸岩','更高处低温、风力和冻融等过程限制植被生长，碎石和裸露岩面较多。',(.697,-.431,ridge(.697,-.431)+.118),(0,0,.976),'68594e','rock')
 for j in range(517):
  x=rnd(-1.776,1.216);y=rnd(-1.124,1.368);z=ridge(x,y)
  if 1.989<z<2.648:shingle(x,y,z+.012,rnd(.034,.129),R.choice(['908675','aa9572','716558','a4a39c']))
 part('积雪冰川带','高海拔处严寒，积雪可长期保存。自然带的组合与高度随纬度、坡向和降水等条件而不同。',(-.319,.178,ridge(-.319,.178)+.051),(0,0,1.313),royal,'ice')
 # Polygon clipping preserves the ridged snow margin instead of floating a flat cap.
 def lev(q):return q.z-2.498-.074*sin(5*q.x)+.183*fb(q.x,q.y,4)
 def snow(q):
  a=[]
  for i,p in enumerate(q):
   e=q[i-1];l=lev(p);elev=lev(e)
   if (l<0)!=(elev<0):a.append(e.lerp(p,elev/(elev-l)))
   if l>=0:a.append(p)
  if len(a)>2:
   t=len(a)
   geo([v+V((0,0,.035)) for v in a],[tuple(range(t))],[mix('98d0df','f1f7fc',smooth(2.3,2.893,v.z)) for v in a],True,kind='ice')
 last=None
 for j in range(76):
  y=-1.284+j*.0377
  line=[V((x,y,ridge(x,y))) for x in np.linspace(-1.926,1.257,86)]
  if last:
   for i in range(1,86):snow([last[i-1],last[i],line[i],line[i-1]])
  last=line
 o.study('自然带 植被 海拔 水热组合 山地 林线 雪线','在同一座高山上从山脚走向山顶，自然带变化首先与哪一因素有关？','海拔改变水热条件，植被和自然带随之变化。',['海拔上升使气温总体下降','经度随高度急剧增加','植物不再需要水分'],'高山的水热条件随高度发生变化。这里是示意性的组合，各地区的带谱并不相同。',first=1,layers=False,steps=['先关掉标注，从山脚向山顶寻找植被高度和颜色的变化。','重新打开标注，点选针叶林和高山草甸，观察林线两侧的差别。','旋转山体，从不同坡向找积雪分布不均的地方。'])
 o.export()


# GEOSTUDY
if __name__=='__main__':
 for f in [deepEarth, foldArch, qanat, riverStair, stiltHouse, weatherDeck, stoneCase, basaltDike, portLink, waterTable, montaneZones]:
  if active(f.__name__):f()
 publish('geo','GeoSurvey','models-')


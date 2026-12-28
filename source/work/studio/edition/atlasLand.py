"""地域沙盘。各场景针对课堂观察重新设置地形比例、视线与动态部件。"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from landscape import *
from chemistry import tinyArrow
from benches import lcdFrame
indigo='244461';ink='18384e';peacock='096b75';teal='167d8c';cloudwhite='f4f8fa';tangerine='d3610f'
weatherBlue='245998';brassPlate='d4a759';steel='8da8bb';ivory='ffedbe';fern2='456e2e'
def landEye(name,title,group='大气气候',grade='高中',view=(.322,.697,1),fit=1.061):
 o=globe(name,title,group,grade,view,fit)
 o.info['atlasLand']=True
 return o
def arrows(a,b,c,n=4):
 s=V(b)-V(a)
 for j in range(n):tinyArrow(V(a)+s*(j+.049)/n,V(a)+s*(j+.836)/n,.019,c,'enamel')
def cloud(x,y,z,w=.387,c=cloudwhite):
 for a,b,h,k in [(-.631,-.08,.015,.343),(-.329,0,.103,.419),(.092,0,.159,.476),(.526,-.03,.044,.348),(.709,-.052,.013,.239),(.221,-.159,-.044,.25)]:
  ball((x+w*a,y+w*b,z+w*h),(w*k,w*.776*k,w*.853*k),lambda u,v:mix('8bafc9',c,unit(1.55*v)),13,9,kind='wax')
def jet(a,b,c,r=.029):
 tinyArrow(V(a),V(b),r,c,'resin')
def geoText(o,tags,question,formula,a,b,c,why,steps,controls,presets,hint,**rest):
 o.study(tags,question,formula,[a,b,c],why,steps=steps,layers=False,controls=controls,presets=presets,hint=hint,**rest)
 o.export()


def solarWeather():
 o=landEye('solarWeather','太阳活动 · 从日珥到极光','地球运动','高中',(-.044,.292,1),1.046)
 O=V((-2.064,0,.0));A=V((2.353,0,.0))
 def loc(x,y,z):return O+V((x,y,z))
 part('太阳光球','模型以橙黄色表现太阳发出大部分可见光的区域。正常的太阳辐射为地球表面提供能量。天体的大小、距离和传播时间并不按比例。',loc(-.648,-1.263,.031),(0,0,0),'a5530c','wax')
 R0=1.475
 def surf(u,v):
  f=(v-.5)*pi
  return V((cos(f)*cos(tau*u),cos(f)*sin(tau*u),sin(f)))
 def corona(u,v):
  x,y,z=surf(u,v)
  noise=.47*fb(x+y*.362,z-y*.461,17.78)+.391*fb(x+.48*y,z-.1*y,47)+.62*fb(x,z+.8*y,4.926)
  return mix(mix('a32407','f9951b',unit(.67+.565*noise)),'ffe67c',unit(.258+noise*.939))
 grid(232,136,lambda u,v:O+surf(u,v)*R0,corona)
 # Arcades above the limb. These are physical curved strands, not a flat halo.
 for s in range(72):
  t=s*2.3989632;a=V((cos(t),rnd(-.39,.39),sin(t))).normalized()
  q=V((-sin(t),.0,cos(t)));d=rnd(.063,.257)
  span=rnd(.051,.134)
  pts=[O+R0*(a*cos(u*span)+q*sin(u*span))+a*(d*sin(pi*(u+1)/2)**1.473-.022) for u in row(-1,1,10)]
  brush(pts,rnd(.005,.019),R.choice(['ff7339','f57421','ffe89b']),6,'resin')
 part('太阳黑子','光球上较暗的区域温度低于周围。黑子数的变化是反映太阳活动强弱的指标之一。点选切换太阳活动。',loc(.551,-1.337,-.143),(0,0,0),'6e3f20','rock')
 for k,(x,z,d) in enumerate([(.551,-.143,.173),(.805,-.022,.082),(.637,-.346,.063),(.793,-.293,.041),(-.445,.601,.098),(-.373,.411,.073),(-.622,.634,.046),(-.012,.29,.033)]):
  p=V((x,-sqrt(R0**2-x*x-z*z),z)).normalized();mat=align(p)
  def skin(u,v):
   r=d*(.163+.913*v)*(.872+.123*cos(7*tau*u+k)+.145*sin(5*tau*u))
   return O+(p+mat@V((r*cos(tau*u),r*.763*sin(tau*u),0))).normalized()*(R0+.008+.023*(1-v))
  grid(33,5,skin,lambda u,v:mix('491d14','d5611c',v**1.58),kind='rock')
  ball(O+p*(R0+.019),d*.226,'5e2909',11,7)
 part('日珥','强磁场托起弧形的太阳物质，伸出日面边缘时可见壮观的日珥。日珥与耀斑是不同现象，并非每次都能影响地球。',loc(.649,-.119,1.974),(0,0,0),rust,'resin')
 for k in range(29):
  d=1.-k/30;phi=k*2.319
  def loop(t):
   a=.919-.858*t
   r=R0-.082+(.519+d*.281)*sin(pi*t)**.692
   return loc(r*cos(pi/2-a)+.061*sin(t*9+phi),.069*cos(phi+t*5)+.093*sin(phi)-.249,r*sin(pi/2-a)+.061*d*sin(t*12+phi))
  pts=[loop(t)for t in row(0,1,42)]
  pipe(pts,.008+.005*(k%3),R.choice(['f45613','fc9735','ffd364','fd541b']),6,kind='resin')
 part('太阳辐射','金色直线箭头表示太阳向外辐射能量。改变太阳活动显示，不代表太阳日常辐射会同时消失。',(-.105,-.068,-.688),(0,0,0),'a06413','gold',minor=True)
 for y,z in [(-.19,-.68),(.28,-.41),(.96,-.037),(.844,.507),(.312,.798)]:
  tinyArrow((-.42,y,z),(1.631,y,z),.014,'f0980b','gold')
 part('太阳风与磁场','青色线概括地球附近部分磁场方向的空间形状，金色微粒示意太阳风。太阳活动增强时，地球空间环境可能受到扰动。',(.675,-.292,.107),(0,0,0),teal,'gold',minor=True)
 for j in range(56):
  a=j*2.449;h=rnd(.03,.43)
  p=V((rnd(-.616,.723),h*cos(a),h*sin(a)))
  ball(p,rnd(.013,.034),'f2900f',7,4)
  bar(p-.079*X,p,.007,'ffb245',6)
 part('地球磁场','磁场对太阳风的作用十分重要。图中弧线示意磁场形态，真实磁层在背日一侧延伸很远。',A+V((-1.177,-.411,.211)),(0,0,0),peacock,'ice',minor=True)
 for j in range(9):
  ph=tau*j/9
  s=V((cos(ph),sin(ph),0))
  for r in [1.195,1.53]:
   def dip(t):
    radius=(r+.297*max(0,cos(ph)))*sin(t)**2
    return A+radius*(s*sin(t)+Z*cos(t))
   pipe([dip(t)for t in row(.709,pi-.709,45)],.009,'229faf',6)
 part('高纬极光','来自磁层的带电粒子进入高层大气，与大气粒子相互作用并发光。高纬地区更常见极光，图中绿色光幕放大显示。',A+V((.267,-.299,.842)),(0,0,0),fern,'ice')
 for side in [1,-1]:
  def curtain(u,v):
   t=tau*u;r=.334+.065*sin(8*t)+.029*cos(14*t)+.175*v
   h=.579+v*(.338+.041*cos(7*t)+.061*sin(17*t)+.037*sin(38*t))
   return A+V((r*cos(t),r*sin(t),h*side))
  grid(152,6,curtain,lambda u,v:mix('15e1a2','4b7cf8',v**2))
  for j in range(84):
   brush([curtain(j/84,v)for v in row(.077,rnd(.54,1.),5)],.007,'5df785',5,'resin')
 part('地球','地球和太阳之间的距离在模型中大幅压缩。可分开查看极光与磁场，也可单独观察地球。',A+V((.48,-.523,-.037)),(0,0,0),royal,'wax',minor=True)
 ball(A,.727,globePaint(),163,88)
 geoText(o,'日地关系 太阳活动 太阳辐射 太阳风 日珥 黑子 极光 空间环境','模型中随空间环境扰动而增强的高纬发光现象是什么？','黑子是太阳活动的一种标志。高纬极光与进入高层大气的带电粒子有关。','极光','彩虹','日晕','极光与带电粒子和高层大气相互作用有关。直线箭头所示的日常太阳辐射与太阳活动是两个概念。',
 ['区别太阳表面的黑子与边缘的日珥。','保留金色辐射箭头，切换太阳活动状态。','跟踪示意粒子的运动，在地球附近定位高纬光幕。'],
 [choice('spaceStorm','空间环境',['平静示意','扰动示意'],1),slide('solarWind','粒子行程',51),choice('magnetic','磁场示意',['隐藏','显示'],1)],
 [['平静示意',dict(spaceStorm=0,part=0)],['高纬光幕',dict(solarWind=100,part=6)],['只看辐射',dict(spaceStorm=0,magnetic=0,part=3)]],
 '点太阳切换活动 · 拖动金色粒子 · 转动查看两极光幕',first=2)



def polarBench():
 o=landEye('polarBench','自转方向 · 两个半球的水平偏转','地球运动','高中',(.034,1.045,1),1.044)
 paint=globePaint()
 part('比较仪','左边从北极上空向下看，右边从南极上空向下看。两个指示球均从极点附近向图中上方出发，按各自前进方向判断左、右。',(.087,-1.486,-.521),(0,0,0),ink,'enamel',minor=True)
 box((0,0,-.641),(7.425,3.637,.211),ink,.104,rounds=4)
 box((0,0,-.532),(7.283,3.581,.112),'265979',.052,rounds=4)
 for x in [-3.447,0,3.447]:
  for y in [-1.576,1.576]:tick(x,y,-.469,.08)
 for j,(x,sign,c) in enumerate([(-1.846,1,'0c7199'),(1.846,-1,'167e6c')]):
  def disk(r,t,h=.0):
   return V((x+r*cos(t),r*sin(t),.16+.17*(1-(r/1.424)**2)+h))
  def place(u,v):return disk(v*1.431,tau*u)
  part('北极上空'if j==0 else'南极上空',['自北极上空俯视，地球逆时针自转。图上方的经线是球在出发时所对准的参照。','自南极上空俯视，地球的自转方向为顺时针。两个表盘显示同一个地球的两种观察方向。'][j],disk(1.052,3.63 if not j else -.468),(0,0,0),c,'wax')
  grid(180,60,place,lambda u,v:paint(u if not j else 1-u,1-v*.5 if not j else v*.5))
  cyl((x,0,.022),1.438,.273,c,n=96,b=.018,kind='enamel')
  for n in range(12):
   t=tau*n/12
   pipe([disk(r,t,.009) for r in row(.051,1.414,18)],.005,'a1e2da',5)
  for n in range(1,6):
   rr=n*1.43/6
   ring((x,0,disk(rr,0,.01)[2]),rr,.005,'c5cfb1',66,5)
  for z,r,d,b in [(-.371,1.678,.208,ink),(-.199,1.603,.145,'a9c1ca'),(-.094,1.585,.132,c),(.017,1.581,.113,brassPlate),(.097,1.572,.079,ink)]:
   cyl((x,0,z),r,d,b,n=86,b=.022,kind='gold'if b==brassPlate else'enamel')
  for a in range(72):
   t=tau*a/72;r=1.489 if a%3==0 else 1.534
   bar((x+r*cos(t),r*sin(t),.139),(x+1.564*cos(t),1.564*sin(t),.139),.008,ivory,5,'print')
  # Polar letter and a directional arrow on the dial.
  z=.265
  strokes=[(-1,-1,-1,1),(-1,1,1,-1),(1,-1,1,1)] if not j else [(1,1,-1,1),(-1,1,-1,0),(-1,0,1,0),(1,0,1,-1),(1,-1,-1,-1)]
  if j:
   curve([(x+.108*a,-1.218+.16*b,z+.035*b)for a,b in [(.941,.673),(.511,.977),(-.591,.888),(-.938,.398),(-.552,.117),(.479,-.132),(.843,-.52),(.504,-.905),(-.566,-.898),(-1,-.577)]],.023,'fffaba',9,4,kind='porcelain')
  else:
   for a,b,d,h in strokes:bar((x+.108*a,-1.218+.16*b,z+.035*b),(x+.108*d,-1.218+.16*h,z+.035*h),.023,'fffaba',8,'porcelain')
  part(['向右偏转','向左偏转'][j],['从北极附近沿经线向赤道一侧出发，轨迹偏向前进方向的右侧。这里让球沿假想转盘运动，夸大偏角以便观察。','从南极附近向赤道一侧出发，轨迹偏向前进方向的左侧。转盘演示相对运动，不反映真实气流速度和偏距。'][j],disk(1.088,pi/2-.782*sign,.06),(0,0,0),rust,'gold')
  t=lambda f:disk(1.326*f,pi/2-sign*f*.954,.061)
  pipe([t(u) for u in row(.01,.996,59)],.026,'ff8f0c',8)
  tinyArrow(t(.926),t(1.014),.031,'ff740a','enamel')
  for u in row(.094,.88,7):
   bar(disk(1.356*u,pi/2,.057),disk(1.356*(u+.071),pi/2,.057),.012,'fff5c9',6,'resin')
  part('北半球示踪球'if not j else'南半球示踪球','拖动示踪球，对照橙色轨迹和白色起始方向。蓝绿色弯箭头标出地球自转方向。',t(.608)+Z*.074,(0,0,0),teal,'porcelain',minor=True)
  ball(t(.608)+Z*.074,.118,'f54819',26,17)
  ring(t(.608)+Z*.074,.113,.011,'f6da89',24,6,-Y,'gold')
  part('逆时针自转'if not j else'顺时针自转','在两极上空可以看到相反的旋转方向。两个蓝绿色箭头演示的是同一方向的自转。',(x,-1.713,.031),(0,0,0),peacock,'resin',minor=True)
  for t0 in [-pi/2,pi/2]:
   def track(t):return V((x+1.721*cos(t0+t*sign),1.721*sin(t0+t*sign),.014))
   pipe([track(t) for t in row(-.741,.666,40)],.036,'14a694',10)
   tinyArrow(track(.633),track(.768),.043,'128c82','enamel')
 geoText(o,'自转 偏向力 地转偏向力 北半球 南半球 科里奥利效应','从北半球某地沿水平方向运动的空气，因地球自转会向运动方向的哪侧偏转？','偏转方向要相对于运动方向判断。理想水平运动在北半球右偏，在南半球左偏。','右侧','左侧','总向北极','地球自转造成的水平偏转在两半球方向相反，不能把图纸上的固定左右当作判断依据。',
 ['从两极上空对比表盘边缘的自转箭头。','让两球朝同一图面方向出发，白色虚线表示初速度方向。','面对各自的前进方向，判断轨迹向哪边弯。'],
 [slide('travelPolar','示踪进度',61),choice('polarGuide','对照轨迹',['隐藏','显示'],1)],[['从极点出发',dict(travelPolar=0)],['对照落点',dict(travelPolar=100)],['先做判断',dict(travelPolar=15,polarGuide=0,part=1)]],
 '拖动示踪球 · 点地球重放 · 看外圈自转方向',first=2)



def mosaic(fn,shade,depth=-.66,layers=layersClay,n=82,m=54):
 edge=patch(fn,shade,m=n,n=m)
 strata(edge,depth,layers)
 billet(bottom=depth)
def surfaceRoad(fn,points,w=.137,colour='536272',lines=True):
 v=[V((x,y,fn(x,y)))for x,y in points]
 def borders(i):
  d=v[min(i+1,len(v)-1)]-v[max(0,i-1)]
  return V((d.y,-d.x,0)).normalized()
 def trace(i,r,h):
  x,y,z=v[i]+r*borders(i)
  return (x,y,fn(x,y)+h)
 l=[trace(i,-w*.5,.025)for i in range(len(v))]
 r=[trace(i,w*.5,.025)for i in range(len(v))]
 grid(len(v)-1,3,lambda u,t:trace(round(u*(len(v)-1)),(t-.5)*w,.025),colour,False,True,kind='rock')
 for curve0 in (l,r):pipe(curve0,w*.053,'ded7b4',5,kind='print')
 if lines:
  for i in range(0,len(v)-2,4):bar(trace(i,0,.034),trace(i+2,0,.034),w*.024,'ffedb2',5,'print')
def relaySat(x,y,z,s):
 xyz=pose(x,y,z,sz=s)
 def node(p,d,c,b=.018,kind='enamel',angle=0):
  box(xyz(p),V(d)*s,c,b*s,rot(x=angle),kind,2)
 node((0,0,.0),(.704,.59,.534),'d5ad57',.066,'gold')
 node((0,-.311,.081),(.633,.089,.337),'51667b',.031,'steel')
 for i in range(7):node((-.261+i*.086,-.36,.081),(.028,.028,.241),ivory,.007)
 for i in [-1,1]:
  bar(xyz((.289*i,.0,.054)),xyz((1.595*i,0,.054)),.039*s,brassPlate,9,'gold')
  node((1.105*i,0,.052),(1.216,.776,.072),'e8d49f',.023,'gold',.665)
  local=rot(x=.665)
  for a in range(5):
   for j in [-1,0,1]:
    center=V((1.105*i,0,.052))+local@V(((a-2)*.233,.244*j,.046))
    node(center,(.217,.231,.027),['174e98','254889','264d9a'][(j+a)%3],.006,'resin',.665)
    for t in [-1,0,1]:node(center+local@V((.051*t,0,.017)),(.005,.226,.004),'7397cb',.001,'print',.665)
 for z0,r,h,c in [(-.359,.21,.214,ink),(-.431,.224,.098,'e0b143'),(-.523,.184,.137,ink),(-.588,.163,.037,'158bba')]:
  cyl(xyz((0,0,z0)),r*s,h*s,c,n=27,b=.016*s,kind='enamel')
 bar(xyz((-.176,.066,.204)),xyz((-.176,.066,.451)),.022*s,'466577',8,'steel')
 lathe(xyz((-.176,.066,.458)),[(.004*s,-.053*s),(.213*s,.018*s),(.311*s,.134*s),(.294*s,.144*s),(.193*s,.027*s),(.0,-.034*s)],'dce2db',29,V((-.486,0,.941)),kind='pearl')
def surveyOrbit():
 o=landEye('surveyOrbit','遥感、卫星定位与空间分析','地形地图','高中',(.227,.614,1),1.048)
 def river(x):return -.309+.293*sin(1.533*x+.717)
 def g(x,y):
  valley=1-smooth(.126,.284,abs(y-river(x)))
  peak=smooth(.191,1.94,y)
  return .061+.026*N(x,y)-.25*valley+peak*(.34+.657*unit(.679+.534*hills(x,y))+.36*sin(2.118*x+.92*y)+.087*N(x*1.738,y*1.847))
 part('成像卫星','卫星上的传感器从远处接收地表信息，形成影像。拖动卫星，观察投影区域如何对应到地面。',(-1.044,-.272,2.714),(0,0,0),slate,'enamel')
 relaySat(-1.044,0,2.723,.861)
 part('遥感范围','淡蓝色视场投向山林、农田和水面。获取某一区域的图像是遥感的典型任务。',(-1.29,-.394,1.229),(0,0,0),teal,'ice',minor=True)
 corners=[V((-1.044+x*.936,y*1.231,.104))for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 P=V((-1.044,0,2.227))
 for j,q in enumerate(corners):
  bar(q,P,.009,'72dfef',6,'enamel')
  bar(q,corners[j-1],.012,'1fd0d7',6,'enamel')
  geo([q,corners[j-1],P],[(0,1,2)],'2bd5ff',False,kind='ice')
 part('地表景观','模型把水系、林地、农田和居民点放进同一个空间。地物位置可用于对照上方的图层。',(-2.05,-1.731,.143),(0,0,0),fern2,'rock',minor=True)
 mosaic(g,lambda x,y,z:warmth(mix('96be52','436c41',smooth(.05,1.126,z)),x,y),n=108,m=82)
 fields(-2.113,-1.632,.048,g,6,4,.227)
 fields(-.436,-1.698,-.027,g,5,4,.218)
 for j in range(75):
  x,y=rnd(-2.991,2.896),rnd(.367,1.914)
  if abs(x-.772)<.399:continue
  fir(x,y,g(x,y)-.073,rnd(.241,.524))
 for i in range(8):
  x=.469+.708*(i%4);y=.643+(i//4)*.387
  homestead((x,y,g(x,y)-.034),.827,['bd6342','446397','c8442c'][i%3],.147)
 part('河流与道路','比较地面河流、道路与每个图层的位置。把同一区域的信息配准后，才便于进一步判断空间关系。',(1.709,river(1.709),.082),(0,0,0),royal,'ice',minor=True)
 surfaceRoad(g,[(x,-1.027+.045*sin(x*3))for x in row(-3.009,3.009,59)])
 ribbonRiver(river,lambda x:.262,lambda x:.019)
 for x in row(-3,3,16):foam(x,river(x),.032,.099)
 part('定位接收机','红色标记显示接收机的位置。定位需要利用多颗导航卫星的信号，图中上方的成像卫星不代表完整的导航系统。',(2.409,-1.644,.469),(0,0,0),rust,'resin')
 x=2.409;y=-1.644;z=g(x,y)
 for j in range(3):
  a=tau*j/3+.3
  bar((x+.246*cos(a),y+.246*sin(a),z),(x,y,z+.524),.023,'e88312',8,'gold')
 cyl((x,y,z+.523),.111,.068,ink,n=24)
 cyl((x,y,z+.598),.154,.098,'ffedcb',n=24,b=.027)
 for j in range(3):ring((x,y,.767+j*.147),.147+j*.066,.017,'e94811',29,7,kind='resin')
 part('地理信息系统','青色水系、橙色道路与红色点位可以叠加。先定位测点，再分析它与周围河流、道路的空间关系。',(1.908,-.919,1.741),(0,0,0),peacock,'ice')
 for j,c in enumerate(['19c6bd','fc9425','ef4f19']):
  z=1.231+j*.351
  kind=['ice','wax','pearl'][j]
  box((1.593,-.734,z),(2.686,2.651,.028),'7ad3f6',.012,kind=kind)
  c2=['print','enamel','resin'][j]
  for sy in [-1,1]:
   box((1.593,-.734+sy*1.322,z),(2.688,.026,.025),c,.008,kind=c2)
   box((1.593+sy*1.337,-.734,z),(.026,2.651,.025),c,.008,kind=c2)
  if j==0:pipe([(v,river(v),z+.019)for v in row(.31,2.844)],.041,c,8,kind=c2)
  if j==1:pipe([(v,-1.027+.045*sin(v*3),z+.018)for v in row(.31,2.844)],.026,c,8,kind=c2)
  if j==2:
   ball((x,y,z+.059),.091,c,19,11,kind=c2)
   ring((x,y,z+.014),.174,.014,c,24,6,kind=c2)
 geoText(o,'遥感 定位 导航 地理信息系统 卫星影像 RS GIS GNSS GPS 北斗','把河流、道路、测点三组空间信息叠加分析，主要靠什么？','遥感获取影像，卫星导航系统提供定位信息，地理信息系统管理与分析空间数据。','地理信息系统','仅靠定位接收机','只靠单幅照片','分析多层空间数据需要地理信息系统。图层坐落在同一位置，才便于比较不同地物之间的联系。',
 ['拖动卫星，让遥感范围从农田扫向河道。','定位接收机在河流的哪一边？观察红色的点。','将三层图合在一起，对照测点、水系和道路。'],
 [slide('overpass','卫星位置',71),slide('gisApart','图层间距',67),choice('gisView','空间图层',['隐藏','显示'],1)],
 [['卫星成像',dict(gisView=0,overpass=2)],['位置对照',dict(part=4)],['空间叠加',dict(part=5,gisApart=0)]],
 '左右拖卫星改变视场 · 上下拖动图层拆合 · 点接收机查看位置',first=5)



def ribbonRiver(mid,width,level,x0=-3.06,x1=3.06,n=131):
 def p(u,v):
  x=lerp(x0,x1,u);y=mid(x)+(v*2-1)*width(x)
  return x,y,level(x)+.0048*tide(x,y)
 grid(n,16,p,lambda u,v:mix('117cbb','46ccd0',unit(.551*abs(v*2-1)+.136+.134*sin(43*u)*cos(v*12))),False,kind='ice')
 for u in [0,1]:
  def cap(t,v):
   x,y,z=p(u,t)
   return x,y,z-(.251*(1-abs(t*2-1)**3))*v
  grid(23,4,cap,lambda u,v:mix('3bcadc','17588e',v),False,kind='ice')
def townHouse(x,y,z,w=.39,h=.81,col='f0e0bb',a=0,lit=False):
 t=pose(x,y,z,rz=a)
 def slab(x0,y0,z0,size,c):
  box(t((x0,y0,z0)),size,c,min(.013,min(size)*.256),rot(z=a),kind='rock',rounds=1)
 slab(0,0,.5*h-.033,(w,w*.683,h+.06),col)
 slab(0,0,h,(w+.037,w*.683+.039,.05),'46596a')
 slab(-.08*w,.041*w,h+.027,(w*.528,w*.452,.092),'918f80')
 i=max(2,int(h/.149))
 for j in range(i):
  for k in [-1,0,1]:
   slab(k*.303*w,-.344*w,(.54+j)*h/i,(.201*w,.014,.482*h/i),'ffd984'if lit and R.random()>.49 else'385e79')
  slab(w*.501,.0,(.54+j)*h/i,(.011,.347*w,.583*h/i),'6191ab')
def glowingSun(x,y,z,r):
 ball((x,y,z),r,lambda u,v:mix('f48215','ffec66',unit(.763-.519*cos(pi*v))),38,22,kind='resin')
 for t in [tau*k/16 for k in range(16)]:
  v=V((r*cos(t),0,r*sin(t)));p=V((x,y,z))
  bar(p+v*1.14,p+v*(1.511+.155*cos(t*8)),.023,'ffb01a',7,'resin')
def ribbonBeam(points,r,c):
 pts=[V(p)for p in points]
 pipe(pts[:-1],r,c,10,kind='enamel')
 tinyArrow(pts[-2],pts[-1],r*1.16,c,'enamel')
def backRadiation():
 o=landEye('backRadiation','地面辐射与大气保温','大气气候','高中',(.186,.438,1),1.042)
 def h(x,y):
  return .087+.021*N(x,y)+(.13+.77*(.5+.5*hills(x*1.7,y*1.5)))*smooth(.741,1.76,y)*(.82+.278*sin(2*x)+.342*cos(3.77*x))
 part('地表','阳光加热地表，地面也持续发出长波辐射。夜间即使没有当地太阳直射，地面辐射仍在进行。',(-1.722,-1.418,.14),(0,0,0),fern2,'rock',minor=True)
 mosaic(h,lambda x,y,z:warmth(mix('a7bf59','468460',smooth(.0,.716,z)),x,y),-.513,n=62,m=42)
 for j in range(55):
  x=rnd(-2.929,2.89);y=rnd(.731,2.039)
  fir(x,y,h(x,y)-.051,rnd(.267,.622))
 for j in range(8):
  x=(j%4-1.5)*.602+.313;y=.636*(j//4)+.177
  homestead((x,y,h(x,y)-.022),.95,R.choice(['cc5132','be4a23','8f3927']),-.07)
 fields(-1.826,-.743,.03,h,6,5,.286)
 fields(2.21,-.518,-.181,h,5,4,.219)
 surfaceRoad(h,[(x,-1.696+.279*cos(2*x))for x in row(-3,3,88)])
 part('太阳短波','黄色箭头表示到达地表的部分太阳短波辐射。切到夜晚，观察还在传递的能量。',(-2.276,.104,2.726),(0,0,0),brass,'resin')
 glowingSun(-2.276,.104,2.731,.413)
 for j in [-1,1]:
  jet((-2.193+j*.184,-.021,2.121),(-1.349+j*.183,-.868,.301),'ffb712',.042)
 part('地面长波','地面向外发射长波辐射，其中一部分被大气吸收，一部分透过大气进入太空。橙色曲线的形状只用来区分辐射类型。',(-.246,-.826,1.246),(0,0,0),rust,'resin')
 def wave(x,z1,z2,c,n=4):
  points=[(x+.071*sin(tau*t*n),-.814+.017*cos(tau*3*t),lerp(z1,z2,t*.849)) for t in row(0,1,9*n)]
  ribbonBeam([*points,(x,-.814,z2)],.031,c)
 wave(-.348,.221,2.168,'fb5915')
 wave(.305,.221,3.245,'d84818',6)
 part('大气逆辐射','大气吸收并发射长波辐射。向下到达地面的部分称为大气逆辐射，它使地表净辐射散失减少。',(1.581,-.797,1.293),(0,0,0),plum,'enamel')
 wave(1.594,2.283,.256,'9a42c7')
 part('云层','其他条件相近时，夜间低云往往会增加到达地表的长波辐射。云也能反射一部分太阳辐射，两种效应需分开看。',(1.454,.19,2.543),(0,0,0),royal,'wax',minor=True)
 cloud(1.463,-.113,2.41,.998)
 cloud(-.266,.187,2.372,.592)
 part('有云夜晚','紫色补充箭头突出低云条件下的向下长波辐射。箭头条数只用于比较，并不对应精确的能量倍数。',(2.091,-.797,.953),(0,0,0),plum,'enamel',minor=True)
 wave(2.112,2.279,.259,'9a42c7')
 part('夜空参照','星月和暗色地表表示已经切到夜间。月亮用作时段标记，不是图中大气长波辐射的来源。',(-2.317,.002,2.603),(0,0,0),royal,'print',minor=True)
 moonstone(-2.311,.003,2.607,.379)
 for j in range(18):
  x=rnd(-2.963,2.751);y=rnd(.464,1.736);z=rnd(1.84,3.26)
  if abs(x+2.24)<.498 and abs(z-2.608)<.561:continue
  w=rnd(.024,.065)
  for side in [X,Z]:brush([V((x,y,z))+side*w*t for t in [-1,0,1]],.012,'e9b454',5,'resin')
 part('大气层示意','薄蓝色平面仅用于指示大气所在区域。真实大气有一定厚度，吸收和发射辐射的过程分布在不同高度。',(-.381,1.28,2.227),(0,0,0),teal,'ice',minor=True)
 box((0,0,2.252),(5.889,2.82,.048),'77d9ff',.023,kind='ice')
 geoText(o,'太阳辐射 短波 长波 大气保温 地面辐射 大气逆辐射 晴夜 低云','夜间，哪一项能减少地面的净辐射散失？','太阳以短波为主，地面和大气以长波为主。地面得到的向下大气长波辐射称为大气逆辐射。','大气逆辐射','太阳短波辐射增强','地面停止辐射','大气发出的部分长波到达地表，补回了地表散失的部分能量。夜间仍有地面辐射和大气逆辐射。',
 ['白天先找黄色短波箭头，再看长波的方向。','切到夜晚，比较地面长波和大气逆辐射。','分别观察晴夜和有低云的夜晚，注意向下的长波。'],
 [choice('isNight','时间',['白天','夜晚']),choice('isCloud','天空',['晴朗','有低云'],1)],
 [['晴朗白天',dict(isCloud=0)],['晴夜',dict(isNight=1,isCloud=0,part=2)],['多云夜间',dict(isNight=1,isCloud=1,part=5)]],
 '点地面切换昼夜 · 点紫色箭头增减云层 · 看箭头方向',first=3)
def coldPool():
 o=landEye('coldPool','山谷逆温 · 冷空气与扩散','大气气候','高中',(.239,.463,1),1.041)
 def h(x,y):
  r=abs(x-.285*sin(y*1.43))
  return -.249+1.994*smooth(.61,2.717,r)*(1+.203*sin(2*y-.52*x)+.115*cos(3.62*y+x)+.376*hills(x*.91,y*.86))+.033*N(x,y)
 part('谷底低地','在晴朗少云、风力较弱的夜间，贴近地面的空气随地面冷却，较冷的空气易向低处汇集。',(-.527,-1.93,-.21),(0,0,0),fern2,'rock',minor=True)
 mosaic(h,lambda x,y,z:warmth(mix('8aa258','6f7367',smooth(.36,1.53,z)),x,y),-.889,layersRock,n=112,m=73)
 for j in range(141):
  x=rnd(.91,2.954)*R.choice([-1,1]);y=rnd(-2.036,2.076);z=h(x,y)
  if z>1.463:
   shingle(x,y,z,.171,'9a907d')
  else:fir(x,y,z-.067,rnd(.272,.485))
 for j in range(12):
  x=(j%3-1)*.429;y=-.756+.567*(j//3)
  homestead((x,y,h(x,y)-.015),.794,'bd5935')
 part('近地冷层','冷空气聚集在下方。模型用青蓝色来表示近地层，并用两个温度计比较上下的温度。',(-.553,-1.981,.101),(0,0,0),teal,'ice')
 def lv(z,h,w,c):
  def pt(u,v):
   y=-2.144+4.288*v;d=.285*sin(y*1.43)
   return (d+w*(2*u-1),y,z)
  grid(19,45,pt,c,False,kind='ice')
  for u in [0,1]:
   grid(40,2,lambda v,t:V(pt(u,v))-Z*h*t,c,False,kind='ice')
   grid(23,2,lambda v,t:V(pt(v,u))-Z*h*t,c,False,kind='ice')
  pipe([pt(j/24,0)for j in range(25)],.013,c,7,kind='pearl')
 lv(.516,.741,1.376,'49c8df')
 part('上方暖层','逆温层中，气温在一定高度范围内随高度增加而升高。下冷上暖的层结抑制空气垂直交换。',(.114,-1.981,1.194),(0,0,0),rust,'ice')
 lv(1.339,.816,1.835,'feb373')
 part('冷空气下滑','夜晚的冷空气顺坡流向谷底。点箭头切换为白天混合增强的状态。',(-1.483,.264,1.317),(0,0,0),royal,'enamel',minor=True)
 for s in [-1,1]:
  pts=[]
  for t in row(0,1,21):
   x=(2.701-1.69*t)*s;y=.591-.473*t
   pts.append((x,y,max(h(x,y)+.392,2.29-1.489*t)))
  jet(pts[-1],(s*.476,.152,.381),'1779eb',.058)
  pipe(pts,.034,'1b77cb',9)
 part('示踪微粒','观察浅色微粒占据的空间。逆温时垂直扩散受限，近地污染物容易积聚。白天的状态示意垂直混合增强。',(.393,-1.331,.363),(0,0,0),indigo,'wax')
 for j in range(146):
  x=rnd(-.94,.931);y=rnd(-1.823,1.631)
  ball((x+.251*sin(y*1.43),y,rnd(.048,.478)),rnd(.024,.056),R.choice(['fff0ae','db853c','fce8ad','ffd276']),8,5)
 part('气温标尺','两支探头分别记录低处和高处的气温。数值用于演示气温垂直变化，没有对应某一天的实测记录。',(1.156,-2.524,1.136),(0,0,0),indigo,'steel',minor=True)
 cyl((1.018,-2.324,.421),.039,2.047,steel,n=19,kind='steel')
 bar((1.018,-2.104,-.571),(1.018,-2.403,-.571),.075,ink,16,'steel')
 cyl((1.018,-2.412,-.571),.144,.077,brassPlate,-Y,21,b=.014,kind='gold')
 for z in [.112,1.141]:
  lcdFrame(1.018,-2.43,z,1.108,.446,.099,.056)
  bar((.464,-2.421,z),(.206,-2.421,z),.023,brassPlate,8,'gold')
  ball((.186,-2.421,z),.057,sun,12,7)
 geoText(o,'逆温 温度垂直分布 扩散 谷风 山风 谷底 冷空气','山谷中出现近地逆温时，为什么谷底的微粒容易积聚？','在逆温层内，气温随高度增加而升高，空气的垂直混合受到抑制。','下冷上暖不利于垂直混合','所有气体都停止运动','谷底气压一定降为零','逆温使层结更稳定，近地微粒不易向上扩散。其他条件相同时，垂直混合增强更利于扩散。',
 ['看两支探头的气温，判断近地层是上暖下冷还是上冷下暖。','沿蓝色箭头找到冷空气汇集的位置。','切到日间混合，比较微粒的垂直分布。'],
 [choice('poolTime','时段',['夜间逆温','日间混合']),slide('layerAir','气层可见度',43)],
 [['夜间逆温',dict(poolTime=0,part=2)],['日间混合',dict(poolTime=1,part=4)],['只看地形',dict(layerAir=0,part=0)]],
 '点微粒切换混合状态 · 拖动气层调透明度 · 比较探头读数',first=1)



def shower(x,y,z,w=.631,v=.625,qty=29):
 cloud(x,y,z,w,'d7e7f7')
 for j in range(qty):
  dx=rnd(-.749,.705)*w;dz=-rnd(.249,.937)*v;dy=rnd(-.16,.18)*w
  bar((x+dx,y+dy,z+dz),(x+dx-.067,y+dy-.009,z+dz-.182*v),.012,'298def',6,'resin')
def beacon(x,y,z,r=.098,c='ff671a'):
 ball((x,y,z+r),r,c,16,11,kind='porcelain')
 ring((x,y,z+.01),r*1.349,.016,'fff5bb',26,7,kind='pearl')
 ring((x,y,z+.01),r*1.695,.011,c,26,7,kind='gold')
def taperTributary(path,w,c='158fc0',kind='ice'):
 for j in [0,1]:
  pts=[V(q)-Z*j*.062 for q in path]
  pipe(pts,(w,w*.466),c if j==0 else '135389',11,kind=kind)
 for j,q in enumerate(path[1:-1]):
  if j%6==1:
   v=(V(path[j+2])-V(path[j])).normalized()
   a=V(q)+Z*w*.463
   brush([a-v*.055,a+Z*.01,a+v*.106],w*.089,'ebffff',4,'resin')
def riverSources():
 o=landEye('riverSources','河流补给 · 雨水、季节融雪与冰川','水文环境','高中',(.236,.712,1),1.064)
 def valley(x):return -1.577+.137*sin(3*x)
 def stream(j,y):return (-1.968+j*1.973)+.208*sin(3.513*y+j*1.468)+.09*cos(5.711*y-.317*j)
 def tier(j,y):
  return -.124+(.958 if j==0 else 1.607 if j==1 else .311)*smooth(-1.582,1.964,y)**1.133
 def alt(x,y):
  j=int(unit((x+2.994)/5.976)*2.99)
  d=abs(x-stream(j,y))
  a=tier(j,y)+.046+.027*N(x,y)+(.33+.821*max(0,.806-abs(x)*.211)+.326*hills(1.163*x,y))*smooth(-1.351,1.774,y)*smooth(.028,.94,d)
  edge=1-smooth(.779,1.003,abs(x+1.948-1.948*j))
  if j==0 or j==2:
   z=min(.51+.94*smooth(2.973,1.364,abs(x)),1.28) if j==2 else 1.678
   if j==2 and x<1.5:z=1.692
   a=lerp(a,z*smooth(-1.546,1.932,y)+.249*hills(x,y)*smooth(-.803,1.744,y),1-edge)
  if j==1:a=lerp(a,1.704*smooth(-1.546,1.932,y)+.249*hills(x,y)*smooth(-.803,1.744,y),1-edge)
  return a-.123*(1-smooth(.033,.269,d))-.274*(1-smooth(.18,.413,abs(y-valley(x))))
 def shade(x,y,z):
  return warmth(mix(mix('8eba4d','276a3f',smooth(.0,.804,z)),'6c7c87',smooth(.762,1.466,z)),x,y)
 part('共同河道','左、中、右三个小流域的水汇向同一条河流。不同地段和不同时段的主要补给可能变化。',(1.217,valley(1.217),-.183),(0,0,0),royal,'rock',minor=True)
 mosaic(alt,shade,-.714,layersRock,n=123,m=87)
 ribbonRiver(valley,lambda x:.397,lambda x:-.1)
 for i in range(14):
  x=rnd(-2.791,2.72);y=valley(x)+rnd(.29,.375)
  shingle(x,y,-.108,rnd(.041,.123),'bdad8b')
 for i in range(183):
  x=rnd(-2.946,2.964);y=rnd(-1.917,1.835);z=alt(x,y)
  if y<-.88 or min(abs(stream(j,y)-x) for j in range(3))<.265:continue
  if z>.85:shingle(x,y,z,rnd(.061,.137),'80909b')
  else:fir(x,y,z-.069,rnd(.283,.521))
 for x in row(-2.913,2.92,17):foam(x,valley(x),-.103,.096)
 tracks=[]
 for j,name in enumerate(['季节性积雪','高山冰川','降雨补给']):
  x=-1.934+1.935*j
  pin=[(-2.242,1.618,alt(-2.242,1.618)+.067),(-.131,1.737,1.585),(2.013,.041,1.701)][j]
  part(name,['季节性积雪在暖季到来时融化。以积雪融水为重要补给的河流，春季可能出现流量高峰。','冰川融水与气温有关。气温较高的夏季，冰川融水补给往往增多。','雨水补给常和降水时间密切相关。比较下雨前后，相应支流来水怎样变化。'][j],pin,(0,0,0),[sea,royal,peacock][j],'rock')
  if j<2:
   if j==0:
    patch(lambda x,y:alt(x,y)+.027,lambda x,y,z:warmth(mix('94bcdc','dfedf3',unit(y-.765)),x,y),-3.06,-1.025,1.136,2.198,m=42,n=28,kind='wax')
    for i in range(31):
     xx=rnd(-2.982,-1.187);y=rnd(.906,1.453)
     ball((xx,y,alt(xx,y)+.025),(.128,.169,.041),'d6e4f8',8,5,kind='wax')
   else:
    def ice(q,v):
     y=.411+1.738*v;w=.087+.293*v
     a=stream(j,y)+(2*q-1)*w
     return a,y,alt(a,y)+.118+.142*sin(q*pi)*(.7+v)+.017*sin(q*38)*sin(11*v)
    grid(31,48,ice,lambda u,v:mix('7ec6e2','e9ffff',unit(.17+.59*v+.028*N(u*4,v*14))),False,kind='wax')
    for i in range(9):
     pipe([V(ice(k,.131+i*.086+.018*sin(k*7)))+Z*.014 for k in row(.136,.885,22)],.013,'4f9ecc',6,kind='ice')
    for xx in [-.956,.723]:
     for y in row(1.552,2.106,6):
      ball((xx,y,alt(xx,y)),(.183,.202,.111),'e8f5ff',11,7,kind='rock')
  else:
   shower(2.013,.041,1.701,.938,1.195,47)
   shower(2.622,.968,1.481,.543,.786,17)
  track=[]
  for y in row(1.874,-1.541,60):
   xx=stream(j,y);track.append((xx,y,max(alt(xx,y)+.033,tier(j,y)-.019)))
  taperTributary(track,.068 if j!=1 else .094)
  tracks.append([(xx,y,z+.079+(.311*smooth(.349,.488,y)if j==1 else .036))for xx,y,z in track])
 part('来水示踪','把标记放到一条支流上，沿下坡方向追踪融水或雨水的去向。起伏和移动速度只表示相对位置。',tracks[1][26],(0,0,0),rust,'resin',minor=True)
 beacon(*tracks[1][26])
 geoText(o,'水循环 河流径流 主要补给 冰川融水 春汛 雨水 积雪融水','以季节性积雪融水为重要补给的河流，春季水量增大常与什么有关？','判断补给方式要把径流变化与气温、降水和积雪消融时间对照。','气温回升使积雪消融','冰川在春季一定融化最快','降水与补给没有关系','季节性积雪融水常在春季增多。高山冰川融水补给往往在气温较高的夏季增强。',
 ['先区分左侧雪坡和中间冰川。','点不同的补给区，观察示踪标记的流向。','把三种补给与春季、盛夏或雨季联系起来，说明依据。'],
 [choice('feed','补给来源',['积雪','冰川','雨水'],1),slide('runoff','沿程位置',53)],
 [['春季融雪',dict(feed=0,part=1)],['盛夏融冰',dict(feed=1,part=2)],['雨季来水',dict(feed=2,part=3)]],
 '点选三个补给区 · 拖动来水标记 · 追踪支流汇入干流',first=2,waters=tracks)



def shoreline(middle,width,surface,floor,x0=-3.059,x1=3.059,n=124,sparkle=True):
 # Variable width watercourse with a closed front end on both cut faces.
 def mark(u,v):
  x=lerp(x0,x1,u);y=middle(x)+width(x)*(2*v-1)
  return V((x,y,surface(x)+.006*tide(x,y)))
 grid(n,29,mark,lambda u,v:mix('1082ae','65e5db',unit(.717*abs(2*v-1)**1.677+.152+.112*N(3*u,v*2))),False,kind='ice')
 for j in [0,1]:
  def side(q,t):
   x,y,z=mark(j,q)
   return (x,y,lerp(z,floor,t))
  grid(26,7,side,lambda q,t:mix('3596bb','124c88',t),False,kind='ice')
  def wall(q,t):
   x,y,z=mark(q,j);return x,y,lerp(z,floor,t)
  grid(n,5,wall,lambda q,t:mix('379cb8','225486',t),False,kind='ice')
 if sparkle:
  for j in range(72):
   q=rnd(.04,.981);t=rnd(.106,.862)
   x,y,z=mark(q,t)
   sheen(x,y,z+.011,rnd(.046,.138),rnd(-.18,.16))
def lakeBalance():
 o=landEye('lakeBalance','湖泊调蓄 · 入流与出流','水文环境','高中',(.241,.794,1),1.047)
 def width(x):return .37+1.102*(1.-smooth(1.126,2.14,abs(x+.109)))+.101*sin(3*x)
 def center(x):return .109+.223*sin(1.493*x+.68)
 def h(x,y):
  q=abs(y-center(x))-width(x)
  z=.566*smooth(.0,.613,q)+.344+.117*hills(1.35*x,1.136*y)+.743*smooth(1.011,2.13,y)
  if x<-2.059:z+=.568*smooth(2.059,2.864,-x)
  if x>1.921:z-=.539*smooth(1.96,2.31,x)
  return -.56+(z+.56)*smooth(-.104,.014,q)
 part('湖盆','为便于计算，假设六小时内有效湖面面积恒为 1 km²，只考虑河流入湖和出湖。沙盘的高差放大显示。',(-.536,-1.677,.619),(0,0,0),fern2,'rock',minor=True)
 mosaic(h,lambda x,y,z:warmth(mix('dac583','60a043',smooth(.011,.673,z)),x,y),-1.034,layersLime,n=156,m=94)
 native(h,lambda x,y,z:z>.48 and abs(y-center(x))>width(x)+.181,312,stony=False)
 for j in range(95):
  x=rnd(-2.911,2.964);y=rnd(-2.101,2.1)
  if h(x,y)>.347 and abs(y-center(x))>width(x)+.058:shingle(x,y,h(x,y),rnd(.034,.132),'c2aa8c')
 fields(2.471,-1.664,.031,h,4,4,.179)
 for j in range(5):
  x=2.282+.187*(j%4);y=-1.089-.254*(j//4)
  homestead((x,y,h(x,y)-.01),.561,'cc572c')
 part('入湖河流','左侧高处流入的水补给湖泊。沿箭头向右拖动，增大入湖流量。',(-2.588,center(-2.588),.862),(0,0,0),royal,'ice')
 def infl(x):return .297+.471*smooth(2.097,2.776,-x)
 shoreline(center,lambda x:width(x)+.059,infl,-.614,-3.059,-2.082,n=43,sparkle=False)
 for i in range(21):
  x=rnd(-2.994,-2.174);y=center(x)+rnd(-.239,.297)
  foam(x,y,infl(x)+.026,rnd(.026,.18),'eef8f7')
 for j in range(56):
  x=rnd(-2.171,-2.035)
  ball((x,center(x)+rnd(-.282,.31),.263+rnd(.0,.106)),(.048,.061,.04),'e3fff7',7,5,kind='wax')
 part('湖面','入流大于出流时水量增加，湖面上升。若出流更大，湖泊会释放先前储存的水量。',(-.468,-.417,.016),(0,0,0),teal,'ice')
 shoreline(center,width,lambda x:0,-.571,-2.117,1.868,n=86)
 sloop(-.796,.56,.022,.951,-.362);sloop(.867,-.133,.025,.774,.111)
 part('出湖河道','右侧水道输送离开湖泊的水。比较两个箭头的粗细与流量数值，看湖泊处于蓄水还是放水状态。',(2.563,center(2.563),-.321),(0,0,0),peacock,'ice')
 shoreline(center,width,lambda x:-.424,-.587,1.831,3.058,n=33,sparkle=False)
 for x in row(2,3,8):foam(x,center(x),-.393,.076)
 part('控制闸','沙盘用闸门示意可调出流。比较相同入流下，出流变小时湖面与下游水量怎样变化。',(1.879,.007,.646),(0,0,0),brass,'steel',minor=True)
 for j in [-1,1]:
  y=center(1.874)+j*.459
  box((1.872,y,.061),(.244,.178,1.439),'a0adb6',.022)
  box((1.876,y,.778),(.278,.201,.12),ink,.022)
  bar((1.941,y,.893),(1.941,y,1.049),.019,ink,8,'enamel')
 box((1.897,center(1.874),.846),(.354,1.191,.113),'dad7c6',.032,kind='rock')
 for j in [-1,1]:
  bar((1.897+j*.109,center(1.874)-.57,1.067),(1.897+j*.109,center(1.874)+.57,1.067),.016,'f5b51b',7,'gold')
  for y in row(-.562,.562,6):
   cyl((1.897+j*.109,center(1.874)+y,.982),.012,.174,'a06a43',n=8,kind='steel')
  for y in [-.28,0,.28]:
   box((1.887,y+center(1.874),.963),(.115,.113,.121),'bd5127',.012)
   box((1.887,y+center(1.874),1.036),(.123,.126,.038),steel,.009,kind='steel')
 box((1.858,center(1.874),-.024),(.121,1.023,1.027),slate,.022)
 for k in range(6):box((1.921,center(1.874),k*.126-.361),(.033,.949,.048),steel,.01)
 for i,(x,y,z,c)in enumerate([(-2.541,-.381,1.215,'2366cd'),(2.61,-.101,.479,'ea7316')]):
  part(['入湖流量','出湖流量'][i],'箭头粗细示意流量大小。向右拖动可以增大这一项的流量。',(x,y,z),(0,0,0),[weatherBlue,rust][i],'enamel',minor=True)
  jet((x-.429,y,z),(x+.412,y,z),c,.069)
 part('水位尺','尺上的橙色环为初始位置，水面升降可与它比较。用净流量乘时间得到蓄水量变化，再除以湖面面积。',(.101,-.851,.393),(0,0,0),indigo,'enamel',minor=True)
 cyl((.101,-.851,.054),.041,1.226,ivory,n=17)
 ring((.101,-.851,.0),.055,.017,'f5611b',23,7)
 for j in range(-5,7):ring((.101,-.851,j*.087),.046,.008,'6f3631',17,5)
 geoText(o,'水量平衡 入湖 湖泊 蓄水 调蓄 削峰补枯 流量 净流量','入湖流量 35 m³/s，出湖流量 15 m³/s。忽略其他收支，6 小时湖泊蓄水量如何变化？','蓄水量变化 =（入湖流量 − 出湖流量）× 时间。模型中湖面面积取 1 km²。','增加 43.2 万 m³','增加 12 万 m³','减少 43.2 万 m³','每秒净流入 20 m³，6 小时共 21 600 秒，湖泊增加 432 000 m³ 水。',
 ['先把两项流量调到相同，观察水位尺。','增大入湖流量，播放六小时，记录蓄水量变化。','保持时长不变，把入湖和出湖的大小关系对调。'],
 [slide('qin','入湖流量',35,'m³/s',10,40),slide('qout','出湖流量',15,'m³/s',10,40),slide('hours','经过时间',3,'h',0,6,.1)],
 [['水量平衡',dict(qin=20,qout=20)],['蓄水',dict(hours=6)],['补充下游',dict(qin=15,qout=35,hours=6)]],
 '拖动两侧箭头调节流量 · 点湖面播放六小时',first=2)



def hamlet(x,y,z,s,az=0):
 homestead((x,y,z),s,'994025',az)
 at=pose(x,y,z,rz=az,sz=s)
 for i in [-1,1]:
  for j in range(8):
   a=j*.05-.176
   bar(at((a,0,.322)),at((a,.163*i,.198)),.008,'bb5d39',5,'rock')
  bar(at((-.212,i*.147,.185)),at((.212,i*.147,.185)),.012,'60402e',6,'wood')
  box(at((0,-.162,.007)),(.16*s,.086*s,.038*s),'ceba8d',.007,rot(z=az),kind='rock')
def floodExposure():
 o=landEye('floodExposure','洪水风险 · 水位与居民点','水文环境','高中',(.171,.742,1),1.04)
 def river(x):return .345+.11*sin(2.432*x)
 def h(x,y):
  d=y-river(x)
  a=.057+.023*hills(x*1.51,y*1.046)
  if d>0:
   a+=.214*smooth(.517,1.173,d)+(.83+.37*hills(x*1.073,y*1.346))*smooth(.827,1.52,d)
  else:a+=.452*smooth(1.365,1.862,-d)
  return -.577+(a+.577)*smooth(.324,.517,abs(d))
 part('河谷地形','河流两旁的地势并不一样。金色房屋位于较低的河漫滩，红顶房屋位于更高一级的台地。',(-1.581,1.816,.851),(0,0,0),fern,'rock',minor=True)
 mosaic(h,lambda x,y,z:warmth(mix('cabf6b','63a765',unit(.515+z*.716)),x,y),-.874,layersClay,n=113,m=93)
 native(h,lambda x,y,z:y>1.115 and z>.2,109,bounds=(-2.993,2.951,1.155,2.056))
 for x in row(-2.883,2.91,12):coppice(x,-2.08,h(x,-2.08)-.008,rnd(.257,.437),'73a642')
 surfaceRoad(h,[(x,-1.521+.03*sin(3*x))for x in row(-3.,3.,53)],.159)
 part('洪水水位','上下拖动河面，观察水先到达低滩，还是先漫上高台地。蓝色范围是这个地形下的简化静水示意。',(-1.077,.342,.127),(0,0,0),royal,'ice')
 hydro(.081,'25b9cf',-.733,'136fb4')
 part('低滩房屋','同样的水位下，低滩房屋越多，可能接触洪水的对象越多。点击改变低滩房屋数量。',(-1.529,-.472,.359),(0,0,0),brass,'rock')
 for j in range(8):
  o.variant=j
  x=-2.576+j*.724;y=-.501+.081*sin(3*x)
  homestead((x,y,h(x,y)-.025),1.224,'dc8c1a',-.071)
  for s in [-1,1]:
   box((x+s*.277,y,.102),(.062,.409,.115),'ba894a',.009,kind='wood')
   coppice(x+.139*s,y+.214,.052,.276,'7da72b')
 o.variant=None
 part('台地房屋','抬高地势有时可以减少同一水位下的受影响范围。真实风险也受到预警、建筑条件等因素影响。',(1.435,-1.823,.794),(0,0,0),rust,'rock')
 for j in range(8):
  x=-2.525+j*.716;y=-1.857
  hamlet(x,y,h(x,y)-.018,1.142,-.087)
 part('预警站','预警与应对能力也影响实际后果。点击查看模拟警示状态。沙盘只数可能接触水的模型房屋，不预测真实损失。',(2.676,-.981,.813),(0,0,0),slate,'steel',minor=True)
 x=2.686;y=-.928
 cyl((x,y,.585),.044,1.121,steel,n=17,kind='steel')
 for h0 in [.113,.993]:
  cyl((x,y,h0),.131,.132,slate,n=24,kind='enamel')
 cyl((x,y,1.13),.096,.138,'ef4822',n=24,kind='resin')
 for j in range(3):
  ring((x,y,1.318+.149*j),.186+.089*j,.013,'ea671a',31,6,kind='gold')
 part('水尺','以低滩地面为高度零点，水尺给出相对水位。该读数是沙盘值，不代表任何真实河段的警戒水位。',(-2.715,.367,.453),(0,0,0),teal,'enamel',minor=True)
 bar((-2.715,.367,-.561),(-2.715,.367,.904),.057,ink,12)
 for i in range(-4,9):
  cyl((-2.715,.367,.057+.1*i),.059,.046,ivory,n=12)
 geoText(o,'自然灾害 暴露程度 受灾体 防灾减灾 洪水 水位 风险','洪水水位相同时，增加低滩上的房屋数量，直接改变了什么？','灾害风险与致灾因子、暴露度、脆弱性和应对能力等因素有关。','低滩上的暴露对象数量','该地区的降水强度','河流上游的来水量','水位保持不变，增加低滩居民点会使可能受影响的对象增多。暴露不等同于已经发生损失。',
 ['让河水保持在低滩以下。','提高水位并比较两排房屋，记录可能受影响的数量。','保持水位，改变低滩房屋数量，讨论预警能改变哪些后果。'],
 [slide('stageFlood','相对水位',12,'cm',-40,57),slide('villageN','低滩房屋',7,'栋',1,8),choice('warnFlood','预警显示',['关闭','开启'],1)],
 [['平水期',dict(stageFlood=-25)],['低滩过水',dict(stageFlood=29)],['高水位',dict(stageFlood=54)]],
 '上下拖水面 · 点低滩房屋改变数量 · 点预警灯切换显示',first=1)
def habitatBands():
 o=landEye('habitatBands','植被分异 · 热量、水分和海拔','水文环境','高中',(.276,.714,1),1.047)
 # Three independent transects. The orientation of one transect is not a map legend for the next.
 rows=[(1.527,.184),(.0,.0),(-1.527,-.127)]
 for j,(y,z) in enumerate(rows):
  def h(x,v):
   s=.128*hills(1.273*x,v*1.525)+.024*N(x,v)
   if not j:s+=.152*smooth(-1.892,2.686,x)
   if j==2:s+=1.343*smooth(.061,2.763,x)+.238*hills(1.918*x,1.681*v)*smooth(.151,1.162,x)
   return z+s
  def hue(x,y,h):
   pal=[['246e3f','7aa847','829264','c4ce93'],['438b41','96ac41','d0ad4c','e8b06c'],['378442','5f9441','917e64','edf5fe']][j]
   u=unit((x+3.019)/6.038)*2.999
   return warmth(mix(pal[int(u)],pal[int(u)+1],u%1),x,y)
  part(['纬度方向','海陆方向','垂直方向'][j],['从较低纬度向较高纬度，热量条件会发生变化。观察湿润地区的阔叶林、针叶林和低矮植被。','在相近纬度的一个理想剖面上，从湿润的沿海向干旱内陆前进，森林、草原、荒漠逐渐更替。','沿山坡上升，热量、水分等条件共同改变。森林以上可能出现高山草甸、裸岩和积雪带。'][j],(-1.729 if not j else .188 if j==1 else 1.933,y,[.849,.187,1.05][j]),(0,0,0),[peacock,brass,royal][j],'rock')
  edge=patch(h,hue,-3.122,3.122,y-.637,y+.637,73,21)
  strata(edge,-.684,layersClay if j==1 else layersLime)
  billet(0,y,6.221,1.251,-.685)
  for t in range(118 if j==1 else 84):
   x=rnd(-2.98,2.987);v=y+rnd(-.478,.46);a=h(x,v)-.018
   if x<-1.752 and not j and t%4==0:palmTree(x,v,a,.92)
   elif x<[-.614,-.941,-.411][j]:
    coppice(x,v,a,rnd(.473,.929),R.choice(['267943','5b9f35','639e3b','237644']))
   elif j!=1 and x<1.38:fir(x,v,a-.033,rnd(.251,.688))
   elif j==1 and x<1.316:
    for n in range(7):
     b=V((x+rnd(-.063,.071),v+rnd(-.061,.056),a))
     brush([b,b+Z*.058,b+Z*rnd(.097,.149)+X*rnd(-.037,.063)],.011,R.choice(['9baa2d','b2c644','5b8e26']),5,'wax')
   elif j==2 and x>2.235 or j==1 and x>1.61:shingle(x,v,a,.056 if j==1 else .103,'bf8941'if j==1 else 'dbe8f2')
   elif t%3==0:coppice(x,v,a,.23,'98ad42')
  if j==1:
   for i in range(7):
    x=rnd(1.432,2.788);v=y+rnd(-.43,.371)
    ball((x,v,h(x,v)),(.246,.122,.089),'e5ac61',12,7,rot(z=.724),kind='rock')
  if j==2:
   for k in range(25):
    x=rnd(1.42,2.781);v=y+rnd(-.493,.503)
    shingle(x,v,h(x,v),.092,'87877e')
 part('对照指针','将直尺移向右侧，比较同一幅图中三种方向上的植被变化。三条是独立的理想剖面，横轴不共用实地距离。',(-.636,-2.292,-.221),(0,0,0),rust,'gold',minor=True)
 for y in [-2.283,2.258]:
  box((-.636,y,-.523),(.381,.147,.276),ink,.047,kind='enamel')
  cyl((-.636,y,-.308),.127,.161,'e88812',n=21,b=.018)
  cone((-.636,y,-.235),.131,.224,'f4771a')
 bar((-.636,-2.211,1.884),(-.636,2.219,1.884),.013,'e3af34',7,'gold')
 for y in [-2.258,2.258]:bar((-.636,y,-.177),(-.636,y,1.89),.013,'cea13a',7,'gold')
 geoText(o,'自然带 植被类型 地域分异 地带性 纬度 水分 热量 垂直带谱','中间一排从沿海森林过渡到内陆荒漠，主要考虑哪种条件的变化？','纬度方向常看热量差异，海陆方向常看水分差异，山地需要结合海拔、水热等条件。','水分条件','昼夜的轮换','岩层的颜色','在相近纬度上，距海远近可影响水汽输送，植被类型随可用水分改变。',
 ['由后向前依次查看纬度、海陆和垂直方向的剖面。','左右拖动指针，观察植被高度和密度。','分别单独放大三个剖面，判断每条剖面上的主要限制条件。'],
 [slide('transectX','剖面位置',42),choice('spreadBelts','三带间距',['紧凑','拉开'],1)],
 [['湿润一端',dict(transectX=4)],['中段',dict(transectX=46)],['另一端',dict(transectX=92)]],
 '左右拖动金色指针 · 点击剖面看依据 · 双击单独放大',first=1)



def waterCart(x,y,z,k=.61,ang=0):
 loc=pose(x,y,z,rz=ang,sz=k)
 def crate(at,d,c):
  box(loc(at),V(d)*k,c,.013*k,rot(z=ang),kind='enamel',rounds=1)
 ball(loc((0,0,.031)),(.618*k,.179*k,.112*k),'b43a22',18,8,rot(z=ang),e=.622,kind='rock')
 ball(loc((0,0,.074)),(.604*k,.173*k,.088*k),'254661',18,8,rot(z=ang),e=.542,kind='enamel')
 crate((-.387,0,.233),(.208,.311,.207),'edf4f3')
 crate((-.394,0,.28),(.225,.318,.062),ink)
 crate((-.388,0,.334),(.247,.348,.047),'d94b22')
 bar(loc((-.412,0,.31)),loc((-.412,0,.572)),.012*k,slate,7,'steel')
 for i in range(4):
  for j in [0,1]:
   crate((-.123+.152*i,.145*(j-.5),.226),(.139,.132,.137),['be4a24','1f8d8c','fab433','3a7ecd'][(i+j)%4])
   for d in range(3):
    crate((-.167+.152*i+.042*d,.145*(j-.5),.303),(.012,.123,.011),'f4eece')
 for j in [-1,1]:
  brush([loc(q)for q in [(.251,.161*j,.014),(-.498,.207*j,.013),(-.793,.291*j,.011)]],.03*k,'ecffff',6,'ice')
def makeRoute(o,path,stops,pin=None,continuous=False,first='里程示意'):
 if pin is None:
  pin=part('观察标记','拖动标记对照沿线地形。位置表示示意路程，不对应真实距离或时间。',V(path[0])+Z*.097,(0,0,0),rust,'resin',minor=True)
  beacon(*path[0])
 o.info['journey']=dict(pin=pin,track=[tup(q)for q in path],names=[[u,a,b]for n,u,a,b in stops],focus=[n for n,u,a,b in stops],continuous=continuous)
 return ([slide('miles',first,stops[1][1])],[[a,dict(part=n,miles=u)]for n,u,a,b in stops])
def yellowRiver():
 o=landEye('yellowRiver','黄河 · 水沙从哪里来','中国地理','初中',(.344,.834,1),1.049)
 def axis(x):return -.301+.379*sin(1.731*x+.37)+.086*sin(5.49*x+.411)
 def w(x):return .138+.183*smooth(-1.478,2.419,x)
 def level(x):return -.009+.743*smooth(-1.2,-3.42,x)+.226*smooth(.956,-1.847,x)
 def loess(x,y):
  v=abs(y-axis(x))
  d=abs(sin(4.911*x-3.641*v-.687*sin(3.035*y)+.566*sin(6.132*x)+.072*N(x*2,y*3)))**.586
  return (.177+.674*d+.19*abs(cos(11*v-3*x)))*smooth(.017,.911,v-w(x))
 def ground(x,y):
  a=abs(y-axis(x));d=a-w(x)
  bed=level(x)
  g=.088
  g+=(1-smooth(-1.861,-.868,x))*smooth(.027,.759,d)*(.831+.579*hills(x*1.224,y*1.111)+.28*sin(6*x)+.202*cos(5*y))
  g+=smooth(-1.92,-1.03,x)*(1-smooth(.716,1.268,x))*loess(x,y)
  g+=smooth(.968,1.367,x)*(-.213*smooth(.091,.562,d)+.081*exp(-134*(d-.18)**2))
  return bed-.26+(g+.26)*smooth(-.077,.063,d)+.018*N(x,y)
 def tintH(x,y,z):
  c=mix(mix('6f9663','d99e5c',smooth(-1.673,-1.011,x)),'94b552',smooth(.777,1.658,x))
  return warmth(mix(c,'835c46',.41*unit(z*.517)),x,y)
 part('上游峡谷','上游部分河段穿行于峡谷，落差较大。看曲线水面从高处迅速下降。',(-2.547,-1.123,1.684),(0,0,0),fern2,'rock')
 for m,(start,end) in enumerate([(-3.06,-1.361),(-1.361,1.148),(1.148,3.06)]):
  if m==1:part('中游黄土沟壑','黄土高原地表沟壑密集。水土流失带来的泥沙可以经支流汇入黄河，影响下游水沙条件。',(-.246,1.346,ground(-.246,1.346)),(0,0,0),ochre,'rock')
  if m==2:part('下游冲积平原','进入平原后坡度放缓，泥沙可发生沉积。这里放大堤内河床相对两岸平原较高的现象。',(1.913,axis(1.913)-.472,.113),(0,0,0),brass,'rock')
  e=patch(ground,tintH,start,end,-2.196,2.196,58 if m==1 else 39,87)
  strata(e,-.716,layersClay if m else layersRock)
  if not m:
   native(ground,lambda x,y,z:abs(y-axis(x))>w(x)+.26,69,(start+.069,end-.089,-2.111,2.13))
   for j in range(18):
    x=rnd(start+.08,end-.135);y=rnd(.711,2.087);h=ground(x,y)
    shingle(x,y,h,.102,'897369')
  if m==1:
   for tt in [-1,1]:
    for a in [-.793,.007,.713]:
     pts=[]
     for t in row(0,1,31):
      x=a-.31*t+.054*sin(10*t)
      y=axis(x)+tt*(w(x)+t*(1.243 if tt<0 else 1.421))
      pts.append((x,y,ground(x,y)+.011))
     pipe(pts,.018,'c06d23',7,kind='wax')
  if m==2:
   fields(1.988,1.309,0,ground,6,5,.24)
   fields(2.353,-1.836,0,ground,4,3,.213)
   for j in range(5):
    x=1.313+.312*j;y=.599+.133*(j%2)
    homestead((x,y,ground(x,y)-.012),.68,'ae4924',-.143)
   for s in [-1,1]:
    path=[]
    for x in row(start,end):
     y=axis(x)+s*(w(x)+.18)
     path.append((x,y,ground(x,y)+.013))
    pipe(path,.033,'bb8233',8,kind='rock')
 part('水沙通道','水色变化表示主河道接纳较多泥沙。近看上游坡降和中游支流，比较下游河槽与堤外平原的相对高度。',(.646,axis(.646),level(.646)+.017),(0,0,0),rust,'ice',minor=True)
 def position(u,v):
  x=-3.06+6.12*u
  return x,axis(x)+(2*v-1)*w(x),level(x)+.012*tide(x,v)
 grid(146,21,position,lambda u,v:mix('36a5b3','d99729',unit(smooth(.195,.593,u)+.065*N(u*6,v*2))),False,kind='ice')
 for u in [0,1]:
  grid(25,3,lambda v,t:V(position(u,v))-Z*(.243*t),('2386a7'if not u else 'b7762a'),False,kind='ice')
 for x in row(-3.,2.919,34):
  foam(x,axis(x)+rnd(-.101,.101),level(x)+.016,.094,'ffe9c1')
 part('剖面底座','顺水流从高地看到平原，比较河槽坡降。纵横比例已经调整，示意河段特征，不是河道实测地图。',(.281,-2.198,-.809),(0,0,0),slate,'rock',minor=True)
 billet(bottom=-.715)
 stages=makeRoute(o,[(x,axis(x),level(x)+.027)for x in row(-2.954,2.948,106)],[(0,11,'上游','峡谷与落差'),(1,47,'中游','支流与来沙'),(2,87,'下游','河床淤积')])
 geoText(o,'中国河流 黄河上中下游 水沙关系 黄土高原 沟壑 水土保持','黄河进入下游平原后，与河床发生淤积最相关的条件组合是什么？','中游来沙、坡降变化与下游泥沙沉积需要联系观察。','河流来沙多，地势较平缓','河流只流过裸露岩石','下游的地势突然升高','中游水土流失可增加进入河道的泥沙。下游平原地势较缓，具备发生沉积的条件。',
 ['沿上游峡谷辨认落差。','在中游从支沟追踪到干流。','转向下游剖面，比较河床和堤外地面。'],*stages,'沿河拖动标记 · 点不同河段定位 · 转向下游看切面',first=1)
def greatRiver():
 o=landEye('greatRiver','长江 · 峡谷、湖群与航运','中国地理','初中',(.276,.819,1),1.045)
 def axis(x):return -.464+.541*sin(2.411*x+.135)*(.949-.289*sin(x))
 def width(x):return .199+.246*smooth(-1.47,2.612,x)
 def rise(x):return .502*smooth(-1.748,-2.97,x)
 def rim(x,y):
  a=min(hypot((x+.716)*1.137,(y-1.076)*1.397)-.831,hypot((x-.698)*.921,(y-1.056)*1.198)-.597)
  return min(abs(y-axis(x))-width(x),a+.05*N(x*1.614,y*1.721),abs(x-.51-.058*cos(7*y))-.129 if .0<y<1.114 else 9,abs(x+.819-.107*sin(y*3.683))-.141 if -.932<y<1.063 else 9)
 def h(x,y):
  d=rim(x,y);m=(1-smooth(-1.851,-.874,x))
  g=smooth(.07,.818,d)*m*(1.311+.367*cos(4.68*x+1.79*y)+.734*hills(1.42*x,1.58*y))
  return rise(x)-.269+(.405+g+.061*hills(x,y))*smooth(-.118,.123,d)+.318*smooth(.995,2.196,y)*smooth(.091,.831,d)
 part('上游山地','上游穿越山区的部分河段落差大、来水较多，水能资源丰富。沙盘将上游峡谷和中下游平原压缩到同一视野。',(-2.436,.984,h(-2.436,.984)),(0,0,0),fern2,'rock')
 mosaic(h,lambda x,y,z:warmth(mix('96c753','478363',smooth(.146,1.139,z)),x,y),-.728,layersRock,n=146,m=106)
 native(h,lambda x,y,z:z>.22 and x<-.946,76,(-2.941,-.95,-2.146,2.136))
 part('中游通江湖泊','湖泊能在一定条件下暂存来水、调节径流。江湖相连，汛期需要把干流、支流和湖泊放在一起考虑。',(.801,1.111,.041),(0,0,0),teal,'ice')
 for a,b,r,q in [(-.719,1.071,.729,.593),(.708,1.051,.639,.504)]:
  grid(56,12,lambda u,v:(a+cos(tau*u)*v*(r+.097),b+sin(tau*u)*v*(q+.052),.012+.005*N(u,v)),lambda u,v:mix('0d86bb','45cad4',v),kind='ice')
  for j in range(12):
   x=a+rnd(-.337,.347);y=b+rnd(-.236,.221)
   sheen(x,y,.029,.081)
  sloop(a-.076,b+.046,.029,.604,-.391)
 for x in [-.813,.51]:
  pipe([(x+.06*sin(3*y),y,.018)for y in row(axis(x),1.,18)],(.11,.042),'2cafa6',10,kind='ice')
 part('下游港口','靠近江海交汇处，大型码头、仓库和城市集中。看集装箱在船舶、码头和陆路之间怎样转运。',(2.529,.372,.722),(0,0,0),slate,'steel')
 x=2.426;y=.851
 box((x,y,.143),(1.116,.981,.133),'869398',.027)
 for j in range(7):
  box((2.018+.144*j,.361,.239),(.081,.081,.051),ink,.01)
  for k in [0,1]:
   box((1.949+.152*j,1.086-.173*k,.279),(.131,.141,.137),R.choice(['cb5429','2b6471','e6a33f']),.007,kind='enamel')
 for u in [2.161,2.817]:
  for dx in [-.13,.13]:bar((u+dx,.674,.188),(u,.686,.851),.036,'f6981a',7,'gold')
  bar((u,.698,.382),(u,.698,1.113),.031,'e7a932',7,'gold')
  bar((u,1.041,.792),(u,-.242,.792),.041,'f3a92d',7,'gold')
  for y1 in [-.237,.967]:bar((u,.699,1.118),(u,y1,.826),.009,slate,7)
  bar((u,-.223,.803),(u,-.223,.491),.007,ink,6)
  box((u,-.221,.452),(.126,.092,.069),ink,.012)
 for j in range(8):
  x=1.526+(j%4)*.411;y=1.361+(j//4)*.476
  townHouse(x,y,h(x,y)-.012,.318,rnd(.547,1.053),'ecddba'if j%2==0 else 'c3d4e8')
 part('干流航道','长江干支流航运连接中下游城镇和港口。船只模型沿一段可航河道移动，所画航线仅表示方向。',(-.321,axis(-.321),.041),(0,0,0),royal,'ice',minor=True)
 shoreline(axis,lambda x:width(x)+.062,rise,-.306,n=174)
 part('沿江平原','长江中下游部分地区地势平坦、水网密布，有利于农业生产与城镇发展。',(.67,-1.594,.139),(0,0,0),fern,'rock',minor=True)
 for x,y in [(1.087,-1.557),(.054,-1.781),(2.396,-1.744)]:
  fields(x,y,.023,h,5,4,.196)
 for j in range(12):
  x=rnd(-.138,1.59);y=rnd(-2.119,-1.474);coppice(x,y,h(x,y)-.027,rnd(.139,.308),'568340')
 track=[(x,axis(x),rise(x)+.04)for x in row(-2.176,2.838,122)]
 p=part('江轮','拖动江轮到不同河段，由上游往下游比较地形、通江湖泊与港口。',V(track[0])+Z*.127,(0,0,0),rust,'enamel',minor=True)
 waterCart(*track[0],.623)
 step=makeRoute(o,track,[(0,6,'上游','峡谷落差'),(1,44,'中游','江湖联系'),(2,93,'下游','江海联运')],p,True,'沿江位置')
 geoText(o,'中国河流 长江的开发和保护 航运 黄金水道 汛期 水能 通江湖泊','在长江中游观察江湖联系时，湖泊对洪水过程有什么作用？','上游观察落差，中游观察江湖联系，下游观察航运和港口。','能在一定条件下调蓄来水','阻止任何洪水进入干流','直接消除上游全部来沙','湖泊可暂时储存部分来水。防洪还要结合上游水库、干支流和堤防等条件。',
 ['从上游看地形起伏。','沿干流追踪与中游湖群的联系。','将江轮移到下游，找出港口和周围城市。'],*step,'点江段定位 · 拖动江轮 · 播放沿江演示',first=1)


def loessCourt():
 o=landEye('loessCourt','靠崖窑洞 · 走进黄土院落','人口城市','初中',(.458,.476,1),1.055)
 r=.696;z=.822;back=2.263
 def high(x,y):
  return 1.913+.272*smooth(0,1.91,y)+.13*hills(x*1.634,y*1.53)+.031*N(x,y)
 def ochreRock(x,y,h):
  return tint(mix('cd8347','efc889',unit(.419+.394*fb(x,y,2.47)+.211*fb(x-y,h,7.611))),1+.074*N(x,h)+.023*sin(80*h))
 def cover(x,y,z):
  return mix(ochreRock(x,y,z),'7b9d39',unit(.642+fb(x*.613,y*.923,3.5)+.314*fb(x,y,11)))
 stone='d2ae7e';beam='814026';earth='c18b5b';oat='f5dea8';night='302d39'
 part('黄土崖壁','窑洞依靠厚实的黄土层，室内空间向崖壁内部延伸。从侧面观察地表、拱顶与院落的高差。',(-2.463,.669,high(-2.463,.669)),(0,0,0),ochre,'rock')
 # True open arched tunnels. The crown is an independent, liftable volume.
 patch(high,cover,-3.,3.,0,back,94,43)
 for y in [0,back]:
  for i,x in enumerate([-2,0,2]):
   for a,b,arch in [(-1,-r,0),(-r,r,1),(r,1,0)]:
    def topEdge(t,v):
     q=lerp(a,b,t) if not arch else -r*cos(t*pi)
     w=z if not arch else z+r*sin(pi*t)
     return q+x,y,lerp(w,high(q+x,y),v)
    grid(51 if arch else 7,10,topEdge,lambda u,v:ochreRock(*topEdge(u,v)),False,flip=bool(y))
 for x in [-3,3]:
  grid(31,13,lambda u,v:(x,u*back,lerp(z,high(x,u*back),v)),lambda u,v:ochreRock(x,u*back,z+v*1.29),False,flip=x<0)
 for x in [-2,0,2]:
  grid(44,21,lambda u,v:(x-r*cos(u*pi),v*back,z+r*sin(u*pi)),lambda u,v:mix('ddb78c','876346',.24+.61*v),False,flip=True)
  grid(38,3,lambda u,v:(x-r*cos(pi*u),back,z+v*r*sin(pi*u)),lambda u,v:ochreRock(x+u,back,z+v),False,flip=True)
  grid(38,3,lambda u,v:(x-r*cos(pi*u),back-.211,z+v*r*sin(pi*u)),lambda u,v:mix('bb8758','a26a42',v),False)
  for i in [-1,1]:
   box((x+i*(r+(1-r)/2),back*.5,z),(1-r,back,.007),earth,.002,kind='rock')
 for j in range(25):
  x=rnd(-2.84,2.848);y=rnd(.19,2.136);h=high(x,y)
  if j%4:coppice(x,y,h-.018,rnd(.132,.39),R.choice(['768b2d','6d962d','e2a43c']))
  else:shingle(x,y,h+.014,rnd(.063,.147),'bc8134')
 for x in [-2.39,1.39]:
  q=high(x,1.781)
  box((x,1.781,q+.221),(.22,.24,.592),'994f36',.014)
  for j in range(7):
   box((x,1.781,q+.077*j),(.231,.25,.016),'d78d56',.004)
  box((x,1.781,q+.53),(.283,.278,.067),'6f4d35',.009)
  box((x,1.781,q+.569),(.17,.16,.006),'342d25',.006)
 part('拱形窑口','三孔窑口朝向院落，木格窗引入日光。上下拖动拱顶，可以观察弧形洞室的上半段。',(.03,-.079,1.598),(0,0,0),rust,'wood')
 def tile(x,y,h,theta,w,l=.157):
  box((x,y,h),(w,.127,l),R.choice(['975339','bc7646','a45c37','ce8553']),.008,rot(y=theta),kind='rock',rounds=1)
 for x in [-2,0,2]:
  for j in range(21):
   a=pi*(j+.5)/21
   tile(x-.773*cos(a),-.043,z+.773*sin(a),pi/2-a,.116)
  pipe([(x-.694*cos(a),-.13,z+.694*sin(a))for a in row(0,pi,40)],.034,beam,8,kind='wood')
  grid(33,4,lambda u,v:(x-.684*cos(u*pi),.013,z+.684*sin(u*pi)*v),oat,False,kind='print')
  for i in range(-5,6):
   dx=i*.114
   bar((x+dx,-.019,z),(x+dx,-.019,z+sqrt(.692**2-dx*dx)),.021,beam,6)
  for i in range(1,6):
   h=i*.113;w=sqrt(.686**2-h*h)
   bar((x-w,-.022,z+h),(x+w,-.022,z+h),.017,beam,6)
  box((x,-.103,z+.037),(1.399,.138,.063),'6c2f1e',.011)
  # paper window medallion
  box((x,-.143,z+.296),(.281,.035,.281),'cb2214',.009,rot(y=.785),kind='print')
  ring((x,-.168,z+.294),.098,.013,'ffbc39',20,6,Y,'gold')
  for j in range(4):
   a=tau*j/4+.785
   ball((x+.052*cos(a),-.168,z+.294+.052*sin(a)),(.019,.009,.038),oat,9,5,rot(y=a),kind='print')
 part('木窗与门','院门和木格窗集中在窑口一面。展开剖面时可以直接从上方观察洞室的进深。',(-1.696,-.137,.519),(0,0,0),earth,'wood',minor=True)
 for x in [-2,0,2]:
  for i in [-1,1]:
   for m in range(7):tile(x+i*.776,-.043,.059+.119*m,pi/2,.114)
   box((x+i*.444,.022,.398),(.459,.069,.799),oat,.013,kind='wax')
   for j in range(5):box((x+i*(.242+.106*j),-.062,.41),(.024,.067,.808),beam,.006)
   for h in [.122,.285,.423,.571,.708,.799]:box((x+i*.45,-.064,h),(.478,.06,.022),beam,.006)
   box((x+i*.681,-.082,.418),(.064,.078,.822),'643023',.012)
   box((x+i*.437,-.082,.087),(.451,.083,.184),'683a28',.01)
   box((x+i*.259,-.129,.446),(.101,.014,.673),'b41f10',.009,kind='print')
   for j in range(5):bead((x+i*.259,-.141,.245+j*.095),.019,'ffc850','gold')
  for j in range(7):box((x-.183+j*.061,.031,.399),(.058,.048,.813),tint(beam,rnd(.768,1.196)),.005,rounds=1)
  for a in [.101,.678]:box((x,-.018,a),(.424,.051,.058),'512912',.005)
  ring((x+.135,-.052,.355),.046,.013,'dfa954',17,6,Y,'gold')
  box((x,-.212,.041),(.577,.262,.079),stone,.015,kind='rock')
 part('洞室与土炕','拉起上方的土层，查看窑口以内的起居空间以及靠墙的土炕。厚土层有助于缓和室内的温度变化。',(2.309,1.122,.488),(0,0,0),slate,'rock',minor=True)
 for x in [-2,0,2]:
  for d in [-1,1]:
   box((x+d*(r+(1-r)/2),back/2,z/2),(1-r,back,z),earth,.011)
  box((x,back-.106,z*.492),(1.411,.212,z),'dbab73',.019)
  box((x,1.111,.015),(1.418,2.182,.048),stone,.014)
  box((x+.335,1.363,.179),(.642,1.406,.271),'dfbd93',.031)
  box((x+.328,1.355,.323),(.69,1.453,.079),'ad7141',.028,kind='wood')
  box((x+.33,1.328,.39),(.609,1.041,.068),R.choice(['336f8e','953f2a','27645c']),.024,kind='wax')
  for j in range(5):box((x+.33,.845+.067*j,.428),(.597,.017,.014),oat,.005)
  ball((x+.33,1.864,.437),(.256,.138,.077),oat,15,10,e=.731)
  box((x-.368,1.846,.339),(.538,.349,.051),beam,.018,kind='wood')
  for a in [-.577,-.153]:
   for b in [1.725,1.964]:box((x+a,b,.176),(.04,.04,.294),beam,.007)
  lathe((x-.332,1.864,.365),[(.044,0),(.077,.093),(.026,.151),(.045,.171),(.027,.17),(.015,.148)],teal,17,kind='porcelain')
 part('院落','院落承担出入、晾晒和日常活动的功能。这里把一排靠崖窑洞与前院合在一起展示。',(-1.136,-1.454,.086),(0,0,0),fern2,'rock')
 geobody(-3,3,-2.263,back,-.566,lambda x,y:-.027+.01*N(x,y),lambda x,y,z:warmth('e4bc86',x,y),[('976341',0),('c2814a',.16),('d29658',.601),('dca96e',.831)],66,37)
 billet(0,0,5.99,4.516,-.569)
 for i in range(14):
  for j in range(5):
   x=-2.677+.395*i+.177*(j%2);y=-.53-.359*j
   if x<-2.077 and j>=2 or x>2.12 and j>=1:continue
   box((x,y,-.007),(.383,.341,.041),R.choice(['d6a675','d0a271','dab47e','e0b17e']),.009,rounds=1)
 for q in [-1.008,1.035]:
  bar((q,-.211,.038),(q,-.211,1.183),.031,beam,8,'wood')
  bar((q,-.233,1.188),(q,.033,1.231),.027,beam,8,'wood')
  for j in range(17):
   x=q+.06*sin(5*j)
   ball((x,-.274+.037*cos(j),1.137-.042*j),(.058,.049,.113),'cf2f14'if q<0 else 'faad24',10,6,rot(y=.521*sin(j)),kind='wax')
 for dx in [-2.526,2.738]:
  for j in range(9):box((copysign(2.859,dx),-2.122+.23*j,.191),(.236,.223,.431),tint(stone,rnd(.82,1.02)),.011)
  box((copysign(2.859,dx),-1.195,.447),(.298,2.11,.069),'997056',.013)
 origin=V((-2.545,-1.334,-.022))
 trunk=origin+V((.08,.06,1.093))
 curve([origin,origin+V((.047,.031,.51)),origin+V((-.041,.05,.831)),trunk],lambda t:.074-.034*t,'6a3e25',9,4,kind='wood')
 for j in range(9):
  a=j*2.4;d=.175+.218*(j<6)
  q=trunk+V((cos(a)*d,sin(a)*d,.341-.081*(j%4)+.211*(j>5)))
  mid=q-Z*.238
  pipe([origin+Z*(.58+.051*j),mid,q],lambda t:.032-.022*t,'6c4226',8,kind='wood')
  for l in range(5):
   c=q+V((.133*cos(l*2),.134*sin(l*2),rnd(-.057,.17)))
   ball(c,(.178,.157,.146),R.choice(['afba32','9aa030','89a235','979b24','bfbf36']),9,6,kind='wax')
   if l%2:bead(c+V((0,-.094,-.139)),.04,'e76d15','resin')

 for x,y,s in [(2.342,-1.868,.747),(2.402,-1.511,.543),(2.359,-1.009,.917)]:
  lathe((x,y,.018),[(.162*s,0),(.208*s,.148*s),(.229*s,.314*s),(.146*s,.381*s),(.195*s,.414*s),(.196*s,.466*s),(.158*s,.463*s),(.137*s,.429*s),(.149*s,.119*s),(.006,.1)],'7c4128',24,kind='porcelain')
  ring((x,y,.333*s),.215*s,.011,'ebaf63',24,5,Z,'resin')
 for x in [-1.332,-.751]:
  cyl((x,-1.502,.044),.251,.035,'cf853a',n=33,kind='wood')
  ring((x,-1.502,.071),.244,.023,'99602a',32,6,kind='wood')
  for j in range(61):
   d=.214*sqrt(j/60);a=j*2.399
   bead((x+d*cos(a),-1.502+d*sin(a),.068+.013*rnd(0,1)),.026,'fdab24' if x< -1 else 'bd351a','wax')
 geoText(o,'黄土高原 传统民居 靠崖式窑洞 聚落形态与环境 采光 院落','从模型剖面能直接观察到靠崖窑洞的哪项特点？','从崖面入内，比较地表覆土、洞室和窑口的位置。','洞室向崖壁内部延伸','整栋房屋架空在水面上','院落位于洞室正上方','窑洞背靠黄土崖壁，院落在洞口前方。可以与架空的干栏式民居对照。',
 ['转动院落，辨认崖面和窑口。','向上拖拱顶，俯视窑口以内的起居空间。','落下覆土，判断光主要从哪一面照进来。'],[slide('liftSoil','揭开覆土',0),choice('sectionCourt','门窗立面',['保留','移除'])],[['看洞室',dict(part=3,liftSoil=100,sectionCourt=1)],['窗格细看',dict(part=2)]],'拖拽拱顶揭开覆土 · 旋转看院落布局 · 双击细看',first=1)

def cattle(x,y,z,k=1,tilt=0,yak=False):
 P=pose(x,y,z,rz=tilt,sz=k);ma=rot(z=tilt)
 def oval(at,w,c,a=0,n=12):
  ball(P(at),V(w)*k,c,n,8,ma@rot(y=a),kind='wax')
 def stroke(pts,d,c,n=7):
  pipe([P(q) for q in pts],(lambda t:k*d(t))if callable(d)else k*d,c,n,kind='wax')
 C='382723'if yak else 'fff0d2'
 D='201a1a'if yak else '5a3b2d'
 E='886051'if yak else 'edac87'
 oval((0,0,.426 if yak else .391),(.454,.174,.211),C,0,18)
 oval((.282,0,.445),(.204,.194,.231 if yak else .148),D,-.382)
 if yak:
  oval((.181,0,.538),(.242,.166,.194),'322524')
  for m in range(22):
   a=m*tau/22;u=.406*cos(a);v=.169*sin(a)
   stroke([(u,v,.426),(u-.025,v*1.071,.265),(u-.045,v*1.031,.158+.038*cos(m*5))],lambda t:.073*(1-.816*t),R.choice(['412f24','372727','281e1d']))
 else:
  oval((-.187,0,.408),(.178,.186,.212),D,.176)
  oval((.127,0,.44),(.09,.181,.173),D,.576)
 for s in [-1,1]:
  for m in [-1,1]:
   a=.274*m+.023*s;v=s*.096
   stroke([(a,v,.346),(a-m*.034,v,.185),(a+.021*s,v,.043)],lambda t:.066-.032*t,D if yak else C)
   oval((a+.021*s+.018,v,.039),(.057,.049,.043),D)
 oval((.479,0,.429),(.166,.151,.192),D,.43)
 oval((.588,0,.313),(.121,.114,.086),E,.278)
 for s in [-1,1]:
  oval((.446,.152*s,.519),(.058,.083,.034),D)
  oval((.564,.117*s,.461),(.032,.02,.034),'161518')
  oval((.664,.063*s,.332),(.018,.016,.016),'37221b')
  stroke([(.476,.086*s,.559),(.476,s*(.239 if yak else .177),.618),(.438,s*(.314 if yak else .208),.711),(.477,s*(.287 if yak else .185),.769 if yak else .737)],lambda t:.043*(1-t)+.002,'f9dfac')
 oval((.521,0,.536),(.098,.067,.084),'654c3e' if yak else C)
 stroke([(-.344,0,.507),(-.49,.017,.479),(-.531,-.011,.226),(-.591,.007,.141)],.023,D)
 oval((-.574,0,.171),(.052,.049,.121)if yak else(.029,.036,.061),D,.416)
def farmRail(x,y,x2,y2,h,n,s):
 for i in range(n+1):
  a=lerp(x,x2,i/n);b=lerp(y,y2,i/n);z=h(a,b)
  bar((a,b,z-.026),(a,b,z+s*.97),.066*s,'82502a',6,'wood')
 for u in [.369,.818]:
  pipe([(a,b,h(a,b)+s*u)for t in row(0,1,n*2)for a,b in [(lerp(x,x2,t),lerp(y,y2,t))]],s*.045,'c18951',6,kind='wood')
def pasture(h,extent,n=142):
 x1,x2,y1,y2=extent
 for i in range(n):
  a=rnd(x1,x2);b=rnd(y1,y2);z=h(a,b)
  for m in range(3):
   d=.056*(m-1);l=rnd(.054,.146)
   geo([(a-.016,b,z-.01),(a+.016,b,z-.01),(a+d,b+.038,z+l),(a+d+.013,b+.048,z+.7*l)],[(0,1,2),(1,3,2)],R.choice(['72ad36','579e35','648434','bdca47','569532']),True,kind='wax')
def landCover():
 o=landEye('landCover','耕地、林地与草地 · 因地制宜','中国地理','初中',(.213,.584,1),1.055)
 h=lambda x,y:.157+.016*N(x,y)+.073*hills(x,y)
 mountain=lambda x,y:.239+(.115+.667*smooth(-1.569,.443,y))*(1.45+.648*sin(2.871*x+1.18*y)+.646*hills(x*1.673,y*1.631))
 grass=lambda x,y:.138+.312*smooth(-1.41,1.231,y)+.123*hills(x,y)
 part('黑土耕地','看剖面上方的暗色腐殖质层。比较土面覆盖和下方土层，思考怎样减少地表径流带走的土壤。',(-2.367,-1.51,-.013),(0,0,0),'83552e','rock')
 geobody(-3.244,-1.163,-1.517,1.517,-.929,h,lambda x,y,z:warmth('524334',x,y),[('9e866c',0),('ae7f48',.11),('a77046',.324),('55372b',.648),('362822',.81)],39,51)
 for j in range(8):
  x=-3.098+.233*j
  pts=[(x,y,h(x,y)+.019)for y in row(-1.481,.172,26)]
  pipe(pts,(.073,.077),'593f32',9,kind='rock')
  for y in row(-1.371,.185,7):
   at=V((x,y,h(x,y)+.069))
   bar(at,at+Z*.226,.013,'7f932b',5,'wax')
   for l in range(5):
    a=2.4*l+.392*j;dir=V((cos(a),sin(a),0))
    grid(6,2,lambda u,v:at+dir*u*.13+Z*(.011+.034*l+.067*sin(u*2.685))+dir.cross(Z)*(.035*(2*v-1)*sin(pi*u)**.534),R.choice(['659527','9da72a','81ae37','6b8b26']),False,kind='wax')
 fields(-2.227,.923,.0,h,6,4,.279)
 part('山地林带','坡地上的根系和枯枝落叶层有助于减轻土壤侵蚀。转动模型查看高处林地和周围坡面的关系。',(.126,.647,mountain(.126,.647)+.23),(0,0,0),fern2,'rock')
 e=patch(mountain,lambda x,y,z:warmth(mix('88ac40','467252',unit(z*.61)),x,y),-1.039,1.039,-1.517,1.517,47,66)
 strata(e,-.929,layersRock)
 for j in range(124):
  x=rnd(-.977,.977);y=rnd(-1.432,1.443);z=mountain(x,y)
  if j%3:fir(x,y,z-.048,rnd(.229,.513),('244c36','316844','377f41'))
  else:coppice(x,y,z-.021,rnd(.151,.394),'6a9e32')
 part('草原牧场','可利用牧草受生长和消耗共同影响。拖动牲畜数量，在同一片模拟草场上比较放牧压力。',(2.663,.042,.37),(0,0,0),'577828','rock')
 e=patch(grass,lambda x,y,z:warmth('8fb943',x,y),1.163,3.244,-1.517,1.517,38,61,kind='print')
 strata(e,-.929,layersClay)
 pasture(grass,(1.21,3.195,-1.43,1.426),181)
 for m in [1.221,3.161]:farmRail(m,-1.462,m,1.448,grass,8,.181)
 farmRail(1.215,1.401,3.164,1.401,grass,6,.21)
 part('放牧群体','用每头每日消耗一份牧草来模拟。比较牲畜需求与当日可补充草量。这是平衡关系示意，不能据此推算实际载畜量。',(1.835,-.988,.369),(0,0,0),rust,'wax',minor=True)
 for i in range(8):
  o.variant=i
  x=1.739+.887*(i%2);y=-1.146+.713*((i//2+i%2*2)%4)
  cattle(x,y,grass(x,y)+.003,.611,-.456 if i%2==0 else -2.584)
 o.variant=None
 part('土层对比','三块剖面是适合不同用途的地块示例。这里重点比较地形、土层和地表覆盖，不按实际地理距离排列。',(.272,-1.471,-.973),(0,0,0),slate,'enamel',minor=True)
 for x in [-2.203,0,2.203]:
  plate((x,0,-1.085),2.076,3.026,.159,ink)
 geoText(o,'中国土地资源 林地与耕地 东北黑土地 草畜平衡 过度放牧','模型中每天补充 4 份牧草，每头牛消耗 1 份。若放牧 7 头，牧草存量的日变化是多少？','日净变化量＝新生牧草量－牲畜消耗量。','减少 3 份','增加 3 份','恰好不变','牧草净变化为 4 − 7，即每天减少 3 份。把牧草生长和消耗放在一起才能判断草畜平衡。',
 ['转动剖面对比林地、耕地和牧场。','改变群体大小，比较草场的消耗和补充。','在不改变头数时调低补充量，解释为什么压力也会变。'],[slide('cattleN','放牧头数',4,'头',1,8),slide('growing','每日补充',4,'份',1,8)],[['收支持平',dict(part=2,cattleN=5,growing=5)],['消耗较多',dict(part=3,cattleN=8)],['草场休养',dict(part=2,cattleN=1)]],'点牛群调整放牧压力 · 拖动草场改变新生牧草量',first=2)
def plateauYaks():
 o=landEye('plateauYaks','青藏高原 · 从雪山到河谷','中国地理','初中',(.308,.608,1),1.058)
 def axis(x):return -1.477+.239*cos(2.72*x)+.211*sin(1.547*x)
 def lake(x,y):return hypot((x+1.693)*.916,y+.15)-.633-.029*N(x,y)
 def h(x,y):
  d=abs(y-axis(x))
  a=.211+.137*hills(x,y)+.052*N(x*.431,y*.49)
  a+=smooth(.363,1.494,y)*(1.35+.451*cos(2.313*x+y*1.446)+.816*hills(x*1.513,y*1.611)+.15*abs(N(x,y)))
  a+=.201*smooth(-1.529,.06,y)*smooth(-1.281,-.469,x)
  a=.153+(a-.153)*smooth(-1.782,-.614,y)
  shore=min(d-.163,lake(x,y),abs(x+1.76+.096*sin(7*y))-.093 if axis(x)<y<0 else 9)
  return -.249+(a+.249)*smooth(-.084,.178,shore)
 def color(x,y,z):
  return warmth(mix(mix(mix('749c42','b4a45e',unit(.35+.311*N(x,y))),'6d6860',smooth(.496,1.143,z)), 'c2d7ed',smooth(1.173,1.843,z+.196*N(x*1.643,y*2.37))),x,y)
 part('雪山','比较远处高山雪线附近的山脊和较低的草甸。白色区域强调高处的积雪环境，植被、建筑和牦牛都放大展示。',(-.734,1.497,h(-.734,1.497)),(0,0,0),slate,'rock')
 mosaic(h,color,-.751,layersRock,139,103)
 for j in range(38):
  x=rnd(-2.944,2.979);y=rnd(.453,1.047)
  if h(x,y)>.189:shingle(x,y,h(x,y),rnd(.044,.161),'877453')
 part('河源湿地','低洼处有水体和沼泽草甸。由水面向周围观察地势，思考湿地为什么能参与调蓄来水。',(-1.746,-.26,.037),(0,0,0),teal,'ice')
 shoreline(axis,lambda x:.23,lambda x:.0,-.3,n=117)
 grid(75,26,lambda u,v:(-1.693+.799*v*cos(u*tau),-.15+.727*v*sin(u*tau),.004+.008*tide(u,v)),lambda u,v:mix('0f7c9b','3bbfc6',unit(v+.081*N(4*u,3*v))),kind='ice')
 pipe([(-1.76-.096*sin(7*y),y,-.042)for y in row(-1.565,-.342)],(.156,.063),'209fbc',11,kind='ice')
 for j in range(24):
  x=rnd(-2.201,-1.221);y=rnd(-.376,.292);sheen(x,y,.012,.095)
 for j in range(71):
  t=rnd(.15,tau);x=-1.693+.728*cos(t);y=-.15+.672*sin(t)
  if 0<=h(x,y)<=.225:
   for v in [-1,1]:bar((x,y,h(x,y)),(x+v*.02,y+.02,h(x,y)+rnd(.055,.11)),.006,'718d23',4,'wax')
 part('河谷农田','海拔相对较低的河谷，热量条件常好于附近高处，可发展青稞等作物种植。',(2.511,-.84,h(2.511,-.84)+.036),(0,0,0),brass,'rock')
 fields(2.29,-.761,-.049,h,5,4,.26)
 for j in range(4):
  x=-2.789+j*.255;y=-.884+.047*(j%2);z=h(x,y)-.024
  box((x,y,z+.136),(.244,.23,.258),'efe6d2',.009)
  box((x,y,z+.26),(.259,.249,.033),'762926',.007)
  for a in [-.067,.065]:box((x+a,y-.116,z+.142),(.05,.018,.081),'343638',.007)
 part('高寒牧场','背部较高、腹部长毛的牦牛是青藏高原常见的家畜。放大观察它的外形，再找出周围的草甸和水源。',(.482,.116,.777),(0,0,0),fern2,'wax')
 pasture(h,(-.681,1.419,-.861,.519),213)
 for x,y,d,k in [(.364,.165,-.583,.996),(1.786,.28,-2.671,.702)]:
  cattle(x,y,h(x,y)-.008,k,d,True)
 path=[(x,-.691+.119*sin(3.023*x),h(x,-.691+.119*sin(3.023*x))-.016)for x in row(1.299,-1.014,75)]
 part('移动的牦牛','拖动这头牦牛，比较地势较高的牧草地与湿地边缘的地表变化。',V(path[0])+Z*.31,(0,0,0),rust,'wax',minor=True)
 cattle(*path[0],.684,-2.975,True)
 o.info['animalTrack']=[tup(v) for v in path]
 geoText(o,'青藏地区 高寒 牦牛 河谷农业 青稞 湿地 三江源','为什么青藏高原一些河谷更适合发展种植业？','比较河谷与周围高处的海拔、热量条件和水源。','河谷地势较低，热量条件相对较好','河谷一定不受霜冻影响','海拔越高生长期越长','相对于周围高处，低海拔河谷通常气温较高，加上河流提供水源，较适宜发展种植业。',
 ['转动模型，从雪山找到河谷。','将小牦牛移向水边，沿途找草甸。','双击牧场放大观察，再对比农田与山地的位置。'],[slide('herdX','接近水边',24)],[['从牧场出发',dict(herdX=0,part=4)],['观察湿地边缘',dict(herdX=100,part=1)]],'拖动前方小牦牛 · 点农田观察低处 · 双击细看',first=3)



def northFarms():
 o=landEye('northFarms','西欧牧场与北亚林区 · 同季对照','世界地理','初中',(.266,.591,1),1.047)
 stone='b88b63';brick='aa422c'
 part('温带牧场','欧洲西部大西洋沿岸一些地区气候温和湿润，有利于多汁牧草生长。观察风车、围栏、乳牛和附近的居民点。',(-2.157,-.863,.346),(0,0,0),fern2,'rock')
 def h(x,y):return .061+.054*hills(x,y)+.092*smooth(-.266,1.179,y)
 e=patch(h,lambda x,y,z:warmth(mix('8ebe3e','6a9a38',.43+.29*N(x,y)),x,y),-3.429,-.118,-1.717,1.717,64,62)
 strata(e,-.728,layersClay)
 billet(-1.773,0,3.303,3.429,-.727)
 pasture(h,(-3.35,-.149,-1.668,.142),177)
 farmRail(-3.371,-1.591,-.152,-1.591,h,10,.246)
 farmRail(-3.362,-1.578,-3.362,1.033,h,7,.248)
 farmRail(-3.356,.163,-.22,.163,h,8,.264)
 for x,y,a,k in [(-2.587,-.781,-.72,.912),(-1.563,-1.092,2.646,.589),(-.886,-.355,-2.318,.759)]:cattle(x,y,h(x,y),k,a)
 for j in range(2):
  x=-2.906+.697*j;y=.784
  hamlet(x,y,h(x,y),1.655,0)
  for s in [-1,1]:coppice(x+.222*s,1.394,h(x,1.394),rnd(.42,.656),'47774e')
 x=-1.161;y=1.008
 lathe((x,y,.103),[(.389,0),(.394,.054),(.365,.084),(.242,.988),(.242,1.076),(.316,1.104),(.308,1.146),(.026,1.558),(.001,1.561)],['d79553','d79553','ffe6b0','edddbb','ddd7b6',brick,brick,brick,brick],32,kind='rock')
 for j in range(5):
  q=.39-.019*j;v=.122+.155*j
  ring((x,y,.107+v),q,.009,'af643e',32,5,kind='rock')
 box((x,y-.374,.363),(.233,.051,.407),'5e3629',.032,kind='wood')
 for j in range(5):
  a=tau*j/5
  box((x+.287*cos(a),y+.287*sin(a),.821),(.133,.068,.17),'2e464e',.008,rot(z=a-pi/2))
 part('风车','点一下启动转轮，也可以在轮缘上拖动。风车示意当地利用风力的传统设施。',(-1.161,.548,1.231),(0,0,0),rust,'wood',minor=True)
 for j in range(4):
  a=pi*.157+j*pi/2;p=pose(-1.161,.549,1.231,ry=a)
  def board(x,z,w,d,c):box(p((x,0,z)),(w,.035,d),c,.006,rot(y=a),kind='wood',rounds=1)
  board(0,.561,.039,1.244,'713622')
  board(-.106,.68,.171,.946,'fbedbf')
  for x in [-.19,-.102]:board(x,.687,.021,.978,'a9552c')
  for m in range(9):board(-.109,.215+.119*m,.211,.022,'a9552c')
 cyl((-1.161,.542,1.231),.118,.364,brick,Y,26,.023,kind='enamel')
 cyl((-1.161,.351,1.231),.067,.063,ivory,Y,26,.021,kind='gold')
 def bank(y):return 1.486+.394*sin(y*2.37-.441)
 def a(x,y):
  d=abs(x-bank(y))
  return -.287+(.464+.249*hills(x,y)+.533*smooth(-.639,1.716,y))*smooth(.336,.595,d)
 part('北亚针叶林','俄罗斯亚洲部分的较高纬地区有大面积针叶林。把冷季与暖季的河道、树冠、地表对照起来。',(2.755,.801,a(2.755,.801)+.371),(0,0,0),teal,'rock')
 e=patch(a,lambda x,y,z:warmth('648570',x,y),.118,3.429,-1.717,1.717,76,69)
 strata(e,-.728,layersRock)
 billet(1.773,0,3.303,3.429,-.727)
 for j in range(108):
  x=rnd(.189,3.372);y=rnd(-1.577,1.646);q=a(x,y)
  if abs(x-bank(y))<.561:continue
  if j%5:fir(x,y,q-.016,rnd(.421,.917))
  else:shingle(x,y,q,.153,'8e7c6b')
 part('河流与冰期','比较示意河面封冻和开江两种状态。河流结冰时，常规水上航运受限，各条河的实际冰期不同。',(1.142,-.396,.052),(0,0,0),weatherBlue,'ice')
 def flow(u,v):
  y=lerp(-1.717,1.717,v)
  return bank(y)+1.013*(u-.5),y,.014+.011*tide(u*3,y)
 grid(32,74,flow,lambda u,v:mix('218cb3','47c3cf',abs(u*2-1)),False,kind='ice')
 for u in [0,1]:
  grid(32,3,lambda t,v:V(flow(t,u))-Z*(.306*v),'0a7b9e',False,kind='ice')
 for j in range(31):
  y=rnd(-1.561,1.561);sheen(bank(y)+rnd(-.261,.282),y,.031,.115,1.372)
 part('冷季积雪','观察积雪覆盖后的针叶林与冰面。用同季景观对比两地的自然条件，沙盘比例和雪量仅供示意。',(2.938,1.194,a(2.938,1.194)+.04),(0,0,0),indigo,'wax',minor=True)
 patch(lambda x,y:max(.029,a(x,y)+.036),lambda x,y,z:mix('9dd9ec','dbe4ec',unit(z*6)),.119,3.429,-1.712,1.716,76,71,kind='ice')
 for j in range(20):
  y=rnd(-1.617,1.617);x=bank(y)+rnd(-.196,.196)
  ball((x,y,.039),(rnd(.083,.189),rnd(.113,.236),.037),'dff6ff',7,5,e=.724,kind='ice')
 part('暖季河运','暖季河面没有冰层覆盖，具备适当水深和条件的河段可以通航。点选切换封冻情景。',(1.124,-.416,.189),(0,0,0),brass,'steel',minor=True)
 waterCart(bank(-.47),-.47,.046,.731,pi*.476)
 geoText(o,'俄罗斯 北亚林区 西伯利亚 大西洋 畜牧业 乳畜业 高纬度 冰期 西欧','切换到冷季后，右侧河道的哪种变化直接影响普通船只航行？','同季对比气温、湿润程度和生产活动。','河面封冻','牧草生长','风车转动','北亚一些河流冬季有较长的封冻期，常规水运会受到限制。',
 ['在左侧找到围栏、牧草和奶牛。','切换冷暖季，对照右侧河道。','思考两侧生产活动与气候的联系。'],[choice('winterF','季节示意',['暖季','冷季'],1),slide('wings','风车转角',28,'°',0,360)],[['暖季通航',dict(winterF=0,part=5)],['冷季水面',dict(winterF=1,part=3)]],'拖动风车轮缘 · 点河面比较冰期景观',first=0)

def tankFarm(x,y,z,k,trim='d05c27'):
 def p(a,b,c):return x+k*a,y+k*b,z+k*c
 for w,h,t,c in [(.305,.06,.03,'536671'),(.277,.478,.278,'edf1e8'),(.285,.043,.054,'576876'),(.283,.048,.451,trim),(.285,.043,.523,'97aab6'),(.062,.126,.574,trim)]:
  cyl(p(0,0,t),w*k,h*k,c,n=33,b=.013*k,kind='enamel')
 for i in range(12):
  t=tau*i/12
  bar(p(.248*cos(t),.248*sin(t),.529),p(.248*cos(t),.248*sin(t),.591),.006*k,steel,6,'steel')
 ring(p(0,0,.596),.248*k,.008*k,steel,30,7,kind='steel')
 for u in [-1,1]:bar(p(u*.076,-.294,.032),p(u*.076,-.294,.602),.009*k,steel,6,'steel')
 for j in range(8):bar(p(-.077,-.298,.076+j*.07),p(.077,-.298,.076+j*.07),.007*k,slate,6,'steel')
def dryCoast():
 o=landEye('dryCoast','干旱海岸 · 能源与淡水','世界地理','初中',(.293,.743,1),1.033)
 def edge(x):return -.79+.414*sin(x*1.174)+.112*sin(4.285*x)
 def aqua(x,y):return abs(x+2.212+.216*sin(y*3.545))
 def h(x,y):
  shore=y-edge(x)
  return -.318+(.549+.036*hills(x,y)+.04*tide(x,y)+.637*smooth(.287,1.891,y)*(.77+.422*sin(7*x-2.447*y+.04*N(x,y))))*smooth(-.224,.217,shore)*smooth(.049,.216,aqua(x,y))
 def palette(x,y,z):
  q=smooth(.249,.57,aqua(x,y));sand=warmth(mix('efbf67','cb7d41',smooth(.317,1.026,z)),x,y)
  return mix('79b13e',sand,q)
 part('沿河绿带','在干旱地区，河流可为附近农田和居民点提供淡水。比较绿带、河流和远处沙丘的位置。',(-2.552,.29,h(-2.552,.29)+.082),(0,0,0),fern,'rock')
 mosaic(h,palette,-.731,layersClay,146,81)
 for j in range(26):
  y=rnd(-.817,1.733);x=-2.212-.216*sin(3.545*y)+R.choice([-1,1])*rnd(.242,.512)
  palmTree(x,y,h(x,y),rnd(.291,.698))
 for j in range(7):
  y=j*.241-.411;x=-2.212-.216*sin(3.545*y)-.216
  box((x,y,h(x,y)+.067),(.13,.139,.156),'f8e1ae',.016)
  box((x,y,h(x,y)+.156),(.141,.147,.029),'ae5b33',.008)
 part('储油区','储运设施把油气资源与港口联系起来。比较沿海能源设施与依赖淡水的农业绿带，注意两类资源分布并不相同。',(-.475,.303,.921),(0,0,0),rust,'enamel')
 for x,y in [(-1.223,.256),(-.551,.187),(-.958,.865)]:
  z=h(x,y)
  cyl((x,y,z-.051),.32,.174,'ac9a7d',n=31)
  tankFarm(x,y,z+.016,.961)
 for x in [-1.229,-.552]:pipe([(x,.246,.39),(x,-.832,.39),(-.899,-.921,.39),(-.888,-1.417,.39)],.039,slate,8,kind='steel')
 for j in range(9):box((-1.552+.162*j,-1.195,.124),(.142,.572,.196),'866044',.008,kind='wood')
 for x in [-1.633,-.251]:cyl((x,-1.191,.094),.047,.393,ink,n=9)
 part('近岸海水','海水盐分较高，不能直接作为普通生活用水。沙盘展示淡化设施进水和产水在体积上的关系。',(-.282,-1.861,.0),(0,0,0),teal,'ice',minor=True)
 saltpan(.0,'0b84a6','4ecad4',flow=lambda x,y:smooth(-1.335,.057,y-edge(x)),dp=-.367)
 for j in range(79):
  x=rnd(-2.91,2.987);y=rnd(-2.119,edge(x)-.082)
  sheen(x,y,.015,rnd(.071,.196))
 pipe([(-2.212-.216*sin(3.545*y),y,.014)for y in row(-.953,2.19,94)],(.048,.125),'388eb4',11,kind='ice')
 loc=pose(-.938,-1.723,.03,sz=1.24)
 for t,c in [(.017,'b43d20'),(.079,'1d3c58')]:
  ball(loc((0,0,t)),(.846,.231,.13),c,25,13,e=.633,kind='enamel')
 box(loc((-.439,0,.217)),(.29,.329,.224),cloudwhite,.022,kind='enamel')
 box(loc((-.438,0,.271)),(.314,.361,.063),indigo,.016,kind='ice')
 box(loc((-.438,0,.313)),(.344,.371,.036),rust,.011,kind='enamel')
 bar(loc((-.44,.014,.322)),loc((-.44,.014,.6)),.012,slate,6,'steel')
 for k in range(4):
  x=-.169+k*.199
  cyl(loc((x,0,.162)),.109,.091,'b8cdd3',n=19,kind='steel')
  cyl(loc((x,0,.211)),.058,.048,rust,n=16,kind='steel')
 for s in [-1,1]:
  bar(loc((-.273,.108*s,.189)),loc((.476,.108*s,.189)),.021,brassPlate,7,'gold')

 part('海水淡化厂','沿海淡化厂将海水分为产品淡水和含盐量更高的浓水。给定进水量，改变回收率观察两条支路。海水淡化也需要能源。',(1.058,.147,.707),(0,0,0),'086d8e','steel')
 box((1.034,.196,.298),(1.236,.862,.128),'768792',.047)
 box((.706,.216,.528),(.446,.745,.383),cloudwhite,.027)
 box((.701,.216,.726),(.472,.774,.047),peacock,.015)
 for j in range(4):box((.934,-.036+j*.166,.521),(.017,.098,.207),ink,.004)
 for j in range(5):
  v=-.138+.164*j
  cyl((1.256,v,.486),.072,.536,'f8f9ee',X,19,.021,kind='enamel')
  cyl((1.259,v,.486),.081,.068,teal,X,24,.012,kind='enamel')
  cyl((1.536,v,.486),.047,.044,steel,X,21,.01)
 for j in range(2):pipe([(.595+j*.134,-1.431,.077),(.596+j*.134,-.368,.077),(.596+j*.134,-.312,.512),(.596+j*.134,.0,.512)],.048,'125886',9,kind='enamel')
 part('淡水去向','青色管道把淡水引向居民点。点击管道改变示意回收率，看供水量和浓水量怎样改变。',(1.959,-.094,.491),(0,0,0),peacock,'porcelain')
 pipe([(1.544,-.136,.491),(1.935,-.136,.491),(2.357,.128,.491),(2.746,.085,.491)],.064,'109c8b',13,kind='enamel')
 for j in range(5):
  x=2.216+.275*(j%3);y=-.078+.432*(j//3)
  townHouse(x,y,h(x,y),.24,rnd(.449,.861),'f9e1ac')
 part('浓水支路','橙色管道单独标示浓水。淡化过程分离出部分淡水，同时留下较浓的盐水，需要妥善处理。',(1.846,-.634,.166),(0,0,0),tangerine,'gold',minor=True)
 pipe([(1.539,.023,.486),(1.786,.018,.487),(1.84,-.392,.153),(1.84,-1.089,.154)],.072,'e97a19',13,kind='enamel')
 for j in [0,1]:
  cx=1.138+j*1.039
  part('浓水体积'if j else'产水体积','同色标尺显示相同时间里得到的水量。两支水量之和等于总进水量，模型忽略损耗。',(cx,-1.681,.453 if j==0 else .661),(0,0,0),tangerine if j else peacock,'resin',minor=True)
  cyl((cx,-1.653,.447),.194,.821,'f88e1f'if j else'12aeac',n=39,b=.027)
  piece(2,'enamel')
  cyl((cx,-1.653,.047),.301,.092,ink,n=36)
  cyl((cx,-1.653,.108),.215,.053,'f3cd81',n=31)
  for side in [-1,1]:
   bar((cx+.22*side,-1.633,.114),(cx+.22*side,-1.633,1.147),.014,ink,6)
   for m in range(9):bar((cx+.223*side,-1.631,.21+.105*m),(cx+.268*side,-1.641,.21+.105*m),.012,ink,5)
 geoText(o,'西亚与北非 干旱 水资源 石油 绿洲 海水淡化','每天引入 100 份海水，回收率为 40%，忽略损耗，那么会形成多少份浓水？','按体积估算，进水量＝产水量＋浓水量。','60 份','40 份','100 份','100 份中有 40 份变成淡水，剩余 60 份为浓水。回收率和进水量均为示意参数。',
 ['从沙丘找到沿河绿带和石油储运设施。','沿蓝色进水管找到海水淡化厂。','上下拖动青色或橙色量柱，比较两份水量。'],[slide('freshYield','回收率',40,'%',20,60)],[['较低回收率',dict(freshYield=25,part=7)],['较高回收率',dict(freshYield=55,part=6)]],'上下拖动量柱比较水量 · 点击厂房和管道',first=3)



def elephant(x,y,z,k,a,juvenile=False):
 at=pose(x,y,z,rz=a,sz=k);ma=rot(z=a)
 skin='807b78';fold='615d60';coupe='88827f'
 def blob(q,m,c,tilt=0,n=16):
  ball(at(q),V(m)*k,c,n,12,ma@rot(y=tilt),kind='wax')
 def tube(pts,w,c,n=10):
  curve([at(q)for q in pts],lambda t:k*(w(t)if callable(w)else w),c,n,4,kind='wax')
 blob((0,0,.637),(.578,.294,.341),skin)
 blob((-.329,0,.641),(.291,.281,.307),coupe)
 blob((.456,0,.756),(.267,.264,.273),coupe)
 blob((.619,0,.659),(.159,.209,.162),skin,.38)
 for i in [-1,1]:
  for j in [-1,1]:
   d=.334*i-.017*j;v=.167*j
   tube([(d,v,.575),(d*.932,v,.35),(d+i*j*.062,v,.109),(d+i*j*.068,v,.067)],lambda t:.139-.038*t+.046*max(0,t-.77),skin)
   blob((d+i*j*.068,v,.076),(.137,.111,.085),skin)
   for m in [-1,0,1]:
    blob((d+i*j*.068+.116-.024*abs(m),v+.055*m,.038),(.027,.028,.032),'c6ac97',n=8)
  # Broad folded pinna has a raised double rim on both sides of the ear.
  def ear(u,v):
   w=cos(tau*u);h=sin(tau*u)
   m=.91+.24*h+.054*cos(tau*u*5)
   return at((.361-.206*v*w*m+.059*v*h-.061*v*v,.237*i+.242*i*v*w*m+.089*i*(1-v*v),.758+.297*v*h*m+.026*sin(u*8*pi)*v))
  grid(46,13,ear,lambda u,v:mix('998780','665f5c',.25+.538*v+.118*cos(tau*7*u)),kind='wax')
  pipe([ear(u,1)for u in row(.0,1,45)[:-1]],.011*k,'a69b91',6,True,kind='wax')
  blob((.636,.182*i,.778),(.038,.033,.032),fold)
  blob((.65,.201*i,.782),(.024,.019,.018),'17171b',n=11)
  bead(at((.663,.209*i,.793)),.0066*k,'f3f5ec','porcelain')
  if not juvenile:tube([(.681,.131*i,.624),(.758,.139*i,.515),(.946,.149*i,.479),(1.041,.163*i,.559)],lambda t:.044*(1-t**1.528)+.002,'f5dcb3',10)
 def trunk(t):
  return (.656+.142*sin(pi*.98*t)+.153*max(0,(t-.707)*3.42)**2,.021*sin(t*6.02),.729-.589*t+.114*(t**9))
 pipe([at(trunk(t)) for t in row(0,1,61)],lambda t:k*(.037+.103*(1-t)**1.6+.0036*cos(149*t)),skin,12,kind='wax')
 tube([(-.467,0,.811),(-.657,-.06,.624),(-.689,-.082,.396),(-.718,-.04,.239)],.019,fold,6)
 blob((-.715,-.041,.246),(.026,.035,.076),fold,.32)
def crownTree(x,y,z,k,baobab=False):
 at=pose(x,y,z,sz=k)
 bark='805232' if not baobab else'9b7456'
 curve([at((0,0,-.046)),at((.041,0,.174)),at((.017,.033,.492)),at((-.078,.019,.705))],lambda t:k*(.04+.056*(1-t))*(2.62 if baobab else 1),bark,9,5,kind='wood')
 if baobab:
  for m in range(9):
   a=tau*m/9
   pipe([at((.295*cos(a),.295*sin(a),-.02)),at((.169*cos(a),.169*sin(a),.221)),at((.107*cos(a),.107*sin(a),.586))],lambda t:k*(.041-.027*t),'a9805c',7,kind='wood')
 for m in range(9):
  a=2.372*m+.031;y=.228+.041*(m%3)
  if not baobab:y*=1.672
  top=V((y*cos(a),y*sin(a),.811+.039*(m%3)+(.222 if baobab else -.042)*rnd(.18,.911)))
  north=V((-.032,.017,.508+.14*(m%3)/3))
  elbow=north.lerp(top,.66)-Z*.046
  curve([at(north),at(elbow),at(top)],lambda t:k*(.041-.033*t),bark,7,3,kind='wood')
  for l in [-1,0,1]:
   leaf=top+V((l*.124*sin(a),.124*l*cos(a),.049*rnd(-1,1)))
   bar(at(elbow),at(leaf),k*.011,bark,6,'wood')
   shape=(.138,.148,.131)if baobab else(.237,.217,.106)
   ball(at(leaf),V(shape)*k,lambda u,v:mix('53602a','a2b434',unit(.162+.687*v+.094*cos(13*u))),10,7,e=.863,kind='wax')
def savannaRains():
 o=landEye('savannaRains','雨林与草原 · 干湿季','世界地理','初中',(.224,.718,1),1.031)
 def reach(y):return -2.16+.235*sin(3.268*y)
 def h(x,y):return -.194+smooth(.17,.418,abs(x-reach(y)))*(.451+.093*hills(x,y)+.174*smooth(-.031,1.35,y))
 part('赤道雨林','刚果盆地靠近赤道的湿润地区有大面积热带雨林。林内有高低不同的树木，河流穿过繁密的植被。',(-2.416,.613,1.441),(0,0,0),peacock,'wood')
 e=patch(h,lambda x,y,z:warmth('4d8649',x,y),-3.389,-1.013,-1.884,1.884,62,65)
 strata(e,-.585,layersClay)
 billet(-2.201,0,2.372,3.756,-.585)
 grid(26,85,lambda u,v:(reach(v*3.769-1.884)+.718*(u-.5),v*3.769-1.884,.058+.017*tide(3*u,v)),lambda u,v:mix('1f9183','40c1b9',unit(abs(u-.5)*1.45+.096*N(4*u,v))),False,kind='ice')
 for j in range(54):
  x=rnd(-3.252,-1.143);y=rnd(-1.688,1.685)
  if abs(x-reach(y))<.393:continue
  z=h(x,y)-.019;q=rnd(.591,1.358)+.218*y
  if j%4==2:palmTree(x,y,z,q);continue
  bar((x,y,z),(x,y,z+q*.827),q*.037,'735032',7,'wood')
  for b in range(5):
   u=b*2.4
   pipe([(x+.126*cos(u),y+.126*sin(u),z-.029),(x+.058*cos(u),y+.058*sin(u),z+.096),(x+.029*cos(u),y+.029*sin(u),z+.31)],lambda t:q*(.027-.012*t),'6c4029',6,kind='wood')
  if j%2==1:
   curve([(x+.091,y,z+.856*q),(x+.137,y+.004,z+.512*q),(x+.196,y-.036,z+.341*q),(x+.205,y-.061,z+.718*q)],.009,'416527',5,4,kind='wood')

  for u in range(5):
   a=u*2.39;r=rnd(.086,.181);v=q*(.722+.051*u)
   tx=x+r*cos(a);ty=y+r*sin(a)
   bar((x,y,z+q*.624),(tx,ty,z+v),.016,'866146',6,'wood')
   c=R.choice(['29703c','22854b','537c27','418c33','2f7532','579835'])
   ball((tx,ty,z+v),(q*.204,q*.205,q*.166),c,10,7,kind='wax')
   for sub in range(3):
    s=.774+j+2.39*sub
    ball((tx+q*.134*cos(s),ty+q*.134*sin(s),z+v+q*.068),(.126*q,.131*q,.116*q),tint(c,rnd(.881,1.237)),7,5,kind='wax')

 for j in range(27):
  y=rnd(-1.84,1.843);x=reach(y)+rnd(-.109,.101);sheen(x,y,.077,.089,pi/2)
 def radius(x,y):return hypot((x-1.426)*.998,(y+1.107)*1.721)+.039*N(.918*x,.82*y)
 def wl(x,y):
  return -.252+.632*smooth(.081,1.159,radius(x,y))+.067*hills(x,y)-.22*smooth(-1.487,-1.877,y)*smooth(1.28,.271,abs(x-1.421))+.379*smooth(.339,1.745,y)*(.746+.37*N(x*.157,y*.17))
 part('稀树草原','东非部分地区有明显的干湿季。观察草丛、孤立的树冠和水洼，切换季节比较地表的变化。',(2.687,1.166,1.338),(0,0,0),fern,'rock')
 e=patch(wl,lambda x,y,z:warmth(mix('d5904a','92bb4e',smooth(.802,1.139,radius(x,y))),x,y),-.874,3.392,-1.884,1.884,99,73,kind='print')
 strata(e,-.585,layersClay)
 billet(1.26,0,4.259,3.756,-.585)
 for m in range(41):
  x=rnd(-.79,3.293);y=rnd(-1.756,1.751)
  if radius(x,y)>1.253:shingle(x,y,wl(x,y),rnd(.033,.125),'ac7140')
 crownTree(2.603,.968,wl(2.603,.968)-.028,1.416)
 crownTree(-.325,1.054,wl(-.325,1.054)-.039,1.462,True)
 for j in range(312):
  x=rnd(-.779,3.312);y=rnd(-1.823,1.832)
  if radius(x,y)>1.056:pasture(wl,(x-.034,x+.034,y-.039,y+.042),1)
 part('地表水洼','同一低洼处的水量随补给和消耗而改变。上下拖动水洼改变水面高低，比较露出的坡面范围。',(1.379,-1.195,.104),(0,0,0),'116c8a','ice')
 grid(73,43,lambda u,v:(1.426+1.054*v*cos(u*tau),-1.107+.712*v*sin(u*tau),.093+.013*tide(3*u,v)),lambda u,v:mix('127eaa','3ed0bf',unit(v+.114*tide(u*2,v))),kind='ice')
 for i in range(18):
  t=rnd(0,tau);d=rnd(.043,.37);sheen(1.426+cos(t)*d,-1.107+.586*sin(t)*d,.114,.069)
 part('象群','旱季部分地表水源减少，动物的活动范围和取水地点可能改变。点选象群，可以沿路径向水边移动。',(.674,.135,1.034),(0,0,0),'7c5547','wax',minor=True)
 elephant(.576,.236,wl(.576,.236),1.076,-.846)
 elephant(1.413,.437,wl(1.413,.437),.632,-1.264,True)
 part('湿季来水','用云和雨线标出一次降水。降水量、下渗和蒸发共同影响地表积水，不能只根据一场雨判断气候类型。',(1.502,.963,2.021),(0,0,0),weatherBlue,'wax',minor=True)
 cloud(1.273,1.068,2.158,.688)
 shower(1.261,1.049,2.056,.611,.913,31)
 geoText(o,'撒哈拉以南非洲 刚果盆地 热带雨林气候 热带草原气候 干湿季 水源','对照右侧干季和湿季场景，哪项观察最能说明水源的季节变化？','比较林木密度、草色和同一低洼处的积水范围。','同一低洼处的水面缩小或扩大','林木突然变成另一种树','草原始终没有地表水','湿季来水增加可使低处积水范围扩大。干季来水少，水面可能缩小。',
 ['比较左右两处植被的疏密。','切换干湿季，观察草色和水面。','拖动象群，说明水源位置怎样影响动物活动。'],[choice('rainF','季节',['干季','湿季'],1),slide('pondF','水面高度',75),slide('trekF','走向水源',61)],[['干季',dict(rainF=0,pondF=6,part=2)],['湿季来水',dict(rainF=1,pondF=93,part=4)]],'点击草地切换季节 · 拖动象群或水面 · 双击细看',first=2)


def apple(x,y,z,k,a=0):
 p=pose(x,y,z,rz=a,sz=k)
 curve([p(q)for q in [(0,0,-.06),(.014,.013,.218),(-.017,0,.329),(.068,.071,.753)]],lambda t:k*(.071-.059*t),'693c27',8,4,kind='wood')
 for i in range(6):
  a=2.391*i;u=cos(a);v=sin(a)
  h=.552+.049*i
  q=(.171*u,.178*v,h)
  bar(p((0,0,.361)),p(q),k*.025,'6c4028',7,'wood')
  for l in [-1,0,1]:
   f=(q[0]-.114*v*l,q[1]+.097*u*l,h+.065*abs(l))
   ball(p(f),V((.213,.185,.183))*k,R.choice(['6c9426','577b1e','7fa433','45812b']),9,6,kind='wax')
  for j in [-1,1]:
   q0=(q[0]+.173*u+.057*v*j,q[1]+.163*v-.057*j*u,h-.064-.069*j)
   q1=V(q0)+.101*Z
   bar(p(q0),p(q1),k*.01,'60421b',6,'wood')
   ball(p(q0),(.054*k,.061*k,.067*k),'d93911' if i%2 else 'f75f16',9,6,kind='resin')
def gardenGate():
 o=landEye('gardenGate','旱区果园 · 引水灌溉','产业区域','高中',(.358,.803,1),1.032)
 a=-1.677;b=-1.316
 def channel(y):return -2.221+.183*sin(2.337*y)
 def h(x,y):
  e=.198+.021*hills(x,y)+.177*smooth(1.692,2.18,y)
  if x<-1.574:e+=.116*N(x,y)+.423*smooth(-.049,1.844,y)*(.734+.448*N(x,y))
  if x<-2.619:e+=.406*smooth(-2.511,-3.083,x)
  return -.142+(e+.142)*smooth(.136,.396,abs(x-channel(y)))
 part('引水河道','在水分不足的地区，稳定的灌溉水源会影响果园的位置。观察河道、闸门和各行果树之间的联系。',(-2.004,1.31,.064),(0,0,0),teal,'rock')
 mosaic(h,lambda x,y,z:warmth(mix('dfaa59','b99763',smooth(-1.631,-2.699,x)),x,y),-.612,layersClay,113,81)
 grid(39,76,lambda u,v:(channel(v*4.39-2.195)+.592*(u-.5),v*4.39-2.195,.06+.016*tide(2*u,v)),lambda u,v:mix('1978ad','49c3d5',unit(abs(2*u-1)+.28*N(u,v))),False,kind='ice')
 for j in range(33):
  y=rnd(-2.132,2.074);x=channel(y)+rnd(-.129,.111);sheen(x,y,.079,.122,1.368)
 # A four-way distribution trough follows the front edge of the orchard.
 box((.209,b,.262),(4.727,.388,.093),'baa585',.031)
 for y in [b-.154,b+.154]:
  box((.151,y,.376),(4.607,.063,.211),'b3986d',.017)
 for x in [-1.013,.0,1.025,2.046]:
  box((x,.229,.259),(.203,2.89,.106),'a48661',.019)
  for s in [-1,1]:box((x+.089*s,.223,.339),(.045,2.863,.097),'c59765',.015)
 for x in [a]:
  for s in [-1,1]:
   box((x,b+s*.201,.599),(.169,.102,.805),ink,.015,kind='enamel')
   box((x,b+s*.201,1.017),(.185,.138,.07),brassPlate,.013,kind='gold')
  box((x,b,1.058),(.149,.52,.079),indigo,.014,kind='enamel')
 part('水闸','向上拖动阀轮，增加渠首分配的水量。给定每行用水量，观察可以充分供水的行数。',(a,b,1.151),(0,0,0),rust,'steel')
 box((a,b,.491),(.071,.339,.414),steel,.017)
 for j in range(4):
  box((a+.041,b,.355+.081*j),(.029,.334,.023),ink,.006)
 bar((a,b,.673),(a,b,1.141),.028,brassPlate,11,'gold')
 for i in range(11):ring((a,b,.733+.036*i),.031,.008,'cfac78',21,5,kind='gold')
 ring((a,b,1.169),.187,.031,'d5411a',33,9,kind='enamel')
 cyl((a,b,1.168),.053,.153,steel,n=26)
 for i in range(5):bar((a,b,1.169),(a+.182*cos(tau*i/5),b+.182*sin(tau*i/5),1.169),.013,rust,6,'enamel')
 part('干渠','蓝色水流表示这次可用于灌溉的净水量，已扣除输水损耗。示意按近端至远端顺序分水。',(-.312,b,.365),(0,0,0),royal,'ice',minor=True)
 box((-1.906,b,.349),(.743,.241,.081),'338bba',.016)
 box((.382,b,.361),(4.048,.226,.096),'2caaca',.012,kind='resin')
 for i in range(4):
  x=-1.013+i*1.02
  part('第'+str(i+1)+'行果树','这一行有 4 株果树。拖动树冠可以调整每行的用水需求，留意渠水和土面颜色。棕色表示在本次模拟中尚未足额供水。',(x+.236,.19,.718),(0,0,0),fern2,'wax',minor=i!=2)
  box((x+.236,.151,.226),(.829,2.599,.129),'74a93a',.032,kind='print')
  for u in range(7):box((x-.104+.109*u,.144,.287),(.037,2.487,.017),'80a436',.008,kind='print')
  box((x,.179,.349),(.122,2.913,.084),'249daf',.013,kind='ice')
  for j in range(4):
   y=-.816+j*.631
   apple(x+.227+(j%2)*.05,y,.279,rnd(.598,.829),3*j+2.421*i)
   cyl((x+.225,y,.295),.187,.022,'79502d',n=16,b=.006,kind='rock')
 part('集散与销售','果园背后设有公路和集散点。调动供水可以影响生产条件，而产品销售还与交通和市场有关。',(1.788,1.611,.554),(0,0,0),'7b5326','rock')
 box((.546,1.818,.331),(4.886,.486,.14),'495866',.018)
 for j in range(21):
  box((-1.716+j*.224,1.829,.41),(.104,.022,.012),'fff7b4',.004)
 for s in [-1,1]:box((.551,1.813+s*.194,.408),(4.862,.025,.018),'ffffff',.004)
 for j in [-1,1]:
  x=2.127+.259*j
  hamlet(x,1.46,.227,1.291)
 for j in range(15):
  x=-1.591+.215*(j%5);y=1.326+.204*(j//5)
  box((x,y,.296),(.193,.17,.179),'ad622a',.012,kind='wood')
  for i in range(6):bead((x+.052*(i%3-1),y+.043*(i//3-.5),.391),.036,'d8371c','wax')
 geoText(o,'农业区位 西北干旱区 绿洲农业 水源 灌渠 水量分配 果园','果园每行需要 20 份水，净供水是 65 份。若依次供水，能满足几整行？','满足的整行数由总供水量与每行需求决定，最多 4 行。','3 行','2 行','4 行','65 份能满足 3 行的完整需求，剩余 5 份不足以再供应一整行。模型不计作物需水过程的差异。',
 ['点选河流找到闸门，比较果园与渠道的位置。','上下拖动闸门，看哪几行的支渠里有水。','改变每行需水量，判断相同来水可以支持多少行。'],[slide('irrigate','可分配水量',60,'份',0,100),slide('perRow','每行需水',20,'份',10,30)],[['来水偏少',dict(part=1,irrigate=24)],['供水充足',dict(part=6,irrigate=96)],['需求增加',dict(part=4,perRow=28)]],'上下拖闸门调节供水 · 拖树冠改变需求 · 双击细看',first=1)


def semiTruck(x,y,z,k=.584,az=0,shade='dd4117'):
 p=pose(x,y,z,rz=az,sz=k)
 def cube(q,w,c,b=.018,kind='enamel'):
  box(p(q),V(w)*k,c,b*k,rot(z=az),kind,2)
 cube((.0,0,.167),(1.398,.389,.096),ink)
 cube((-.247,0,.444),(.941,.455,.486),'d7e1e2',.04)
 cube((-.261,0,.454),(.917,.458,.341),'0c7188')
 for i in range(11):cube((-.658+.078*i,0,.479),(.016,.478,.375),'86b9bf',.007)
 cube((-.227,0,.287),(.992,.486,.071),'0f4352')
 cube((.481,0,.347),(.463,.414,.411),shade,.036)
 cube((.482,0,.458),(.468,.426,.163),'223549',.034,'ice')
 cube((.373,0,.449),(.153,.446,.267),shade,.032)
 cube((.477,0,.577),(.46,.456,.081),shade,.026)
 cube((.733,0,.23),(.077,.448,.092),'a0bcc4',.02,'steel')
 for j in [-1,1]:
  cube((.716,.139*j,.309),(.028,.098,.051),'ffe092',.01)
  for a in [-.568,-.271,.496]:
   q=p((a,.207*j,.126))
   ax=rot(z=az)@Y
   cyl(q,.124*k,.098*k,'20313c',ax,22,.016*k,kind='rubber')
   cyl(q,.067*k,.101*k,steel,ax,18,.011*k,kind='steel')
   cyl(q,.032*k,.113*k,ink,ax,13,.006*k)
def cargoJet(x,y,z,k):
 p=pose(x,y,z,sz=k)
 # tapered white fuselage, cargo hatch, swept foils and paired turbine nacelles
 lathe(p((0,0,0)),[(r*k,x*k) for r,x in [(.003,-1.189),(.068,-1.082),(.153,-.619),(.17,-.396),(.176,.631),(.159,.798),(.123,.917),(.072,1.013),(.021,1.05),(.001,1.051)]],'eff4f4',38,X,kind='enamel')
 def foil(root,u,v,depth,c):
  a,b,d,e=[V(q) for q in root]
  vs=[p(q+sgn*depth*(u if t in [0,1]else v))for sgn in [-1,1] for t,q in enumerate([a,b,d,e])]
  geo(vs,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c,False,kind='enamel')
 foil([(-1.162,0,.028),(-.661,0,.081),(-1.031,0,.5),(-1.193,0,.483)],.034,.014,Y,'10567e')
 for i in [-1,1]:
  d=i*1.021
  foil([(-.329,i*.116,0),(.311,i*.106,-.016),(-.397,d,.12),(-.56,d,.12)],.039,.014,Z,'c3d3dc')
  foil([(-.56,d,.119),(-.396,d,.117),(-.451,1.064*i,.26),(-.555,i*1.064,.26)],.017,.007,Y,'ef6b1b')
  foil([(-1.121,i*.018,.062),(-.782,i*.013,.079),(-1.114,.496*i,.171),(-1.242,.497*i,.171)],.027,.013,Z,'2a6d93')
  bar(p((-.082,.511*i,.013)),p((.031,.516*i,-.203)),.038*k,steel,8,'steel')
  lathe(p((.102,.517*i,-.166)),[(r*k,h*k)for r,h in [(.068,-.21),(.127,-.141),(.146,.026),(.146,.157),(.139,.183),(.116,.194),(.104,.168),(.093,.108)]],'1871ac',26,X,kind='enamel')
  cyl(p((.245,.517*i,-.166)),.102*k,.026*k,ink,X,26,.007*k,kind='rubber')
  for j in range(11):
   t=j*tau/11
   bar(p((.27,.517*i,-.166)),p((.261,.517*i+.092*cos(t),-.166+.092*sin(t))),.009*k,'7290a4',5,'steel')
  ball(p((.268,.517*i,-.166)),(.058*k,.029*k,.029*k),steel,11,7,kind='steel')
  for j in range(9):
   ball(p((-.354+.103*j,.166*i,.057)),V((.031,.012,.039))*k,ink,10,6,e=.77,kind='ice')
  box(p((.581,.171*i,.023)),V((.121,.031,.166))*k,'2481a2',.012*k)
  ball(p((.81,.103*i,.092)),V((.136,.038,.046))*k,ink,16,7,rot(y=.209,z=-.267*i),e=.727,kind='ice')
  box(p((-1.057,.015*i,.31)),V((.181,.043,.071))*k,'f89722',.021*k)
  pipe([p((u,.166*i,-.033))for u in row(-.481,.634,7)],.014*k,'1c658c',7,kind='print')


def freightModes():
 o=landEye('freightModes','空运、公路与水运 · 到达时间','产业区域','初中',(.261,.518,1),1.071)
 part('复合走廊','三个交通场景表示同样的运输距离，车辆和设施放大显示。模型只比较在途时间，不含装卸、候机、转运和交通拥堵。',(-2.736,-.059,.151),(0,0,0),fern2,'rock',minor=True)
 def h(x,y):
  v=.451+.051*hills(x,y)
  if y>.452:v+=.656*smooth(.341,1.746,y)*(.882+.465*hills(x,y)+.135*N(x,y))
  return -.378+v*smooth(-1.09,-.571,y)
 mosaic(h,lambda x,y,z:warmth(mix('8eb14a','558264',unit(1.69*z)),x,y),-.695,layersRock,88,77)
 box((0,.076,.142),(6.147,.819,.101),'536371',.02)
 for v in [-.315,.458]:box((0,v,.198),(6.141,.025,.021),'f9f5d3',.011,kind='print')
 for i in range(22):box((-2.947+.279*i,.073,.197),(.146,.047,.021),'fff1aa',.006,kind='print')
 for j in range(53):
  x=rnd(-2.957,2.919);y=rnd(.661,2.132)
  if j%3:fir(x,y,h(x,y)-.041,rnd(.291,.553))
  else:coppice(x,y,h(x,y)-.013,rnd(.29,.498),'81a544')
 for k in range(13):
  x=-2.913+k*.491
  box((x,-.449,.222),(.064,.064,.286),cloudwhite,.008)
  box((x,-.449,.301),(.066,.066,.092),ink,.009)
 part('海港航道','货轮主要承担大批量长距离运输。除了总用时，还要比较运价、运量以及当地有没有适宜的港口航道。',(1.894,-1.962,.026),(0,0,0),royal,'ice',minor=True)
 e=patch(lambda x,y:.004+.014*tide(x,y),lambda x,y,z:mix('147fa4','41c7cf',.403+.24*tide(x,y)),-3.056,3.056,-2.19,-.662,98,36,kind='ice')
 strata(e,-.417,['0d628b','1b84a9','3db3c9'],rough=.25,kind='ice')
 for j in range(71):
  x=rnd(-2.93,2.914);y=rnd(-2.136,-.753);sheen(x,y,.019,.092)
 for k in [-1,1]:
  x=k*2.608
  box((x,-.718,.094),(.772,.536,.212),'947652',.016,kind='wood')
  for j in range(8):box((x-.311+.088*j,-.979,.138),(.044,.074,.178),ink,.006)
  for j in [-1,0,1]:
   box((x+.173*j,-.809,.26),(.165,.201,.122),['a43a17','0e6886','e8a14a'][j+1],.009,kind='enamel')
 part('航空运输','货运飞机速度快，适合小批量、时限要求高的货物。点击任一交通工具可以发起同步演示。',(.031,.817,2.038),(0,0,0),indigo,'enamel')
 cargoJet(0,.804,1.979,.862)
 part('汽车运输','卡车路线灵活，可直接衔接多个装卸点。用同样的总距离比较，观察飞机到达时卡车走过了多远。',(.011,-.049,.553),(0,0,0),rust,'enamel')
 semiTruck(0,.022,.202,.843)
 part('水路运输','货轮一次可运载许多集装箱。模型中的速度是计算用的假设值，不代表所有船型。',(.126,-1.513,.31),(0,0,0),teal,'enamel')
 waterCart(0,-1.517,.048,1.262,0)
 part('沿线参照','三排标尺等长，分别代表 600 千米。每相邻两点之间表示 100 千米。三个模型都按位置中心计算进度。',(-.698,-1.912,.029),(0,0,0),ochre,'gold',minor=True)
 for j in range(7):
  x=-2.092+j*4.184/6
  for y,z in [(-1.97,.024),(-.282,.218),(.81,1.94)]:
   bead((x,y,z),.037 if j not in [0,6] else .054,'ffc852','gold')
 geoText(o,'运输方式 运输时效 航空公路水路 货物类型 区位选择','600 千米的航程中，货船每小时航行 25 千米，不计停留，需要多长时间？','在途时间＝路程÷平均速度。此处均为示意值。','24 小时','10 小时','1 小时','600 ÷ 25 = 24 小时。选择运输方式还需要权衡运量、费用和可达性。',
 ['按下同时出发，比较三种运输方式。','用预设停在飞机和卡车各自刚到达时。','转动场景找出码头，想想大批量非紧急货物适合哪种方式。'],[slide('tripHours','经过时间',.6,'小时',0,24,.1)],[['同时出发',dict(tripHours=0,part=2)],['飞机到达',dict(tripHours=1,part=2)],['卡车到达',dict(tripHours=10,part=3)],['轮船到达',dict(tripHours=24,part=4)]],'播放同步运输 · 拖交通工具改变时刻 · 双击放大',first=2)


def towerLeg(x,y,z,k):
 at=pose(x,y,z,sz=k)
 cols=['768391','748792','71828b','929b9c']
 def brace(a,b,d,c):bar(at(a),at(b),k*d,c,6,'steel')
 for j in range(4):
  u=tau*j/4+pi/4;v=u+pi/2
  def p(t,a):
   r=.187-.134*t
   return (r*cos(a),r*sin(a),t*1.276)
  for i in range(6):
   t=i/6
   brace(p(t,u),p(t+1/6,u),.018,'5c727e')
   brace(p(t,u),p(t+1/6,v),.008,cols[j])
   brace(p(t,v),p(t+1/6,u),.009,cols[j])
   brace(p(t,u),p(t,v),.009,cols[j])
  cyl(at(p(0,u)),.051*k,.17*k,'a3a397',n=9,kind='rock')
 for t,w in [(1.011,.321),(1.244,.222)]:
  brace((0,-w,t),(0,w,t),.024,ink)
  for i in [-1,1]:
   brace((0,w*i,t),(0,0,t+.11),.013,steel)
   brace((0,w*i,t),(0,i*w,t-.076),.021,ink)
   for j in range(4):cyl(at((0,w*i,t-.031*j)),.035*k,.016*k,'2d7f82',n=11,b=.003,kind='porcelain')
def supplyLinks():
 o=landEye('supplyLinks','跨区域调配 · 水、气与电','产业区域','高中',(.267,.54,1),1.038)
 def h(x,y):
  d=.096+.152*hills(x,y)+.137*sin(2.342*x+.824*y)
  return d+.672*smooth(-1.07,-2.862,x)*smooth(-1.327,.877,y)*(.786+.111*N(x,y))+.29*smooth(-.058,1.768,y)
 part('供给侧','水源、气田和发电设施都可位于需求中心以外。三组通道并列放置便于比较，并不代表实际线路重合。',(-2.556,.344,1.164),(0,0,0),fern2,'rock',minor=True)
 mosaic(h,lambda x,y,z:warmth(mix('a4bf58','728144',unit(.844*z)),x,y),-.674,layersClay,101,65)
 for j in range(81):
  x=rnd(-2.728,2.652);y=rnd(1.262,2.115)
  fir(x,y,h(x,y),rnd(.279,.603))
 for j in range(35):
  x=rnd(-2.923,2.727);y=rnd(-2.146,-1.858)
  coppice(x,y,h(x,y),rnd(.169,.308))
 part('架空输电线','电站通过输电线路连接用电区域。黄色信号只标示能量输送的方向，不能当作电线中电子的移动速度。',(-.172,.836,1.83),(0,0,0),ochre,'steel')
 locs=[-2.429,-.749,.753,2.366]
 for x in locs:
  k=h(x,1.)
  towerLeg(x,1.,k,1.263)
 def line(x,l=1,i=-1):
  j=min(2,sum(x>a for a in locs[1:3]))
  a=locs[j];b=locs[j+1];t=(x-a)/(b-a)
  z0=lerp(h(a,1.),h(b,1.),t)
  return (x,1.+i*(.222 if l else .321)*1.263,(z0+(1.151 if l else .918)*1.263)-.17*sin(t*pi))
 for l in [0,1]:
  for i in [-1,1]:
   pipe([line(x,l,i)for x in row(locs[0],locs[-1],78)],.011,'4b5155',6,kind='steel')
 part('天然气管道','有一定运量的气田和消费地之间可以建设管道。橙色阀门、支架和输送管线表示输气系统。',(-.875,-.214,.808),(0,0,0),rust,'enamel')
 def gas(x):return (x,-.186+.174*cos(x*2.521),.521+.073*sin(x*2.856))
 pipe([gas(x)for x in row(-2.658,2.756,68)],.089,'e57019',16,kind='enamel')
 for j,x in enumerate(row(-2.064,2.124,11)):
  q=V(gas(x));v=V(gas(x+.019))-q
  cyl(q,.108,.064,steel,v,19,.006,kind='steel')
  box((x,q.y,h(x,q.y)),(.205,.269,.079),'657789',.01)
  bar((x,q.y,h(x,q.y)),q,.054,steel,8,'steel')
  if j in [3,8]:
   bar(q,q+Z*.29,.036,brassPlate,9,'gold')
   ring(q+Z*.269,.144,.024,'c94420',25,7,kind='enamel')
   for m in [X,Y]:bar(q+Z*.269-m*.149,q+Z*.269+m*.149,.012,'c94420',6)
 tankFarm(-2.568,-.151,.286,1)
 part('输水渡槽','跨越起伏地形时，一些输水干渠使用渡槽等建筑物。这里把小幅水面落差放大，示意水从供给侧流向接收侧。',(.047,-1.388,.458),(0,0,0),teal,'rock')
 def channel(x):return (x,-1.339,.443-.029*x)
 for i in [-1,1]:
  box((0,-1.339+.221*i,.427),(5.74,.056,.179),'d5c9a7',.012,rot(y=.029))
 box((0,-1.339,.371),(5.785,.434,.077),'c5b69a',.016,rot(y=.029))
 box((0,-1.339,.459),(5.735,.393,.052),'139bc3',.022,rot(y=.029),kind='ice')
 for x in row(-2.651,2.737,8):
  z=.344-.029*x
  box((x,-1.339,(z-.081)/2),(.121,.276,z+.094),'92785d',.017)
  box((x,-1.339,z-.06),(.248,.373,.159),'ac9876',.021)
  sheen(x,-1.339,z+.152,.131)
 part('接收侧','比较城市用水、用气和用电三类需求。三路信号同时出发只为方便观察，不比较实际传输速度。',(2.599,.352,1.16),(0,0,0),slate,'rock',minor=True)
 for j in range(6):
  x=2.211+.411*(j%2);y=-.364+.737*(j//2)
  townHouse(x,y,h(x,y),.384,rnd(.699,1.312),'eaddbe'if j%2 else'bbc8d4')
 arc=[[],[],[]]
 for j,(name,color,kind) in enumerate([('供电指示','ffc638','电力'),('输气指示','f76315','天然气'),('引水指示','04c8f7','淡水')]):
  track=[(V([line(x),gas(x),channel(x)][j])+Z*[.054,.077,.127][j])for x in row(-2.337,2.284,121)]
  arc[j]=[tup(v) for v in track]
  part(name,'拖动指示球，沿线对照'+kind+'的供给侧、通道和接收侧。',track[0],(0,0,0),[ochre,rust,royal][j],'porcelain',minor=True)
  ball(track[0],.113,color,18,11)
  ring(track[0],.172,.018,'f7f6ef',28,6,X,'gold')
 o.info['arc']=arc
 geoText(o,'资源跨区域调配 南水北调 西气东输 西电东送 供给需求 饮水 灌溉','如果要从气田向较远的城市连续输送大量天然气，这个模型中该观察哪类设施？','空间分布不均的资源与需求，需要合适的输送通道来连接。','输气管道','输电线路','输水渡槽','管道可连续输送气体。模型把输气、输电、调水三种方式排列在一起方便比较。',
 ['辨认输电塔、输气管道和渡槽。','切到单条通道，拖动发亮小球观察起点和终点。','同时显示三条路线，比较设备的结构。'],[choice('streamG','显示通道',['全部','电力','天然气','调水']),slide('trailG','指示位置',47)],[['西电东送示意',dict(streamG=1,part=1)],['西气东输示意',dict(streamG=2,part=2)],['南水北调示意',dict(streamG=3,part=3)]],'拖动指示球 · 点选通道单独比较 · 播放输送方向',first=1)


def bream(x,y,z,q,palette):
 k=q/.634
 back,lateral,ventral,tail=palette
 P=pose(x,y,z,sz=k)
 def height(u):return .278*sin(pi*u)**.625*(1-.145*cos(pi*u))+.025*(1-u)**2
 def section(u,a):
  r=height(u)
  return P((1.189*(u-.5),.528*r*cos(a),r*sin(a)))
 def pig(a,u):
  f=sin(a)
  c=mix(mix(ventral,lateral,smooth(-1,-.167,f)),back,smooth(.011,.917,f))
  stripes=cos((u*54+.615*sin(6*a)))**8*unit(.47+f*.531)*unit((.747-u)*10)*unit((u-.136)*11)
  return tint(c,1.021-.315*stripes+.066*(.489+.511*cos(a*20+.66*sin(u*103))))
 grid(37,61,lambda u,v:section(v,tau*u),lambda u,v:pig(tau*u,v),kind='resin')
 for d in [-1,1]:
  # bifurcated tail with radiating fin rays
  def fan(u,v):
   t=.282*(1-v)+.16*v
   return P((-.554-t*u,.014*sin(v*4),d*(.276*u*(1-v*.769)+.032*(1-u))))
  grid(13,7,fan,lambda u,v:mix(lateral,tail,u),False,kind='wax')
  for v in row(0,1,6):pipe([fan(u,v)for u in row(0,1,6)],k*.004,tint(tail,.723),5,kind='wax')
  # gill, eye and pectoral fin
  pts=[section(.691+.065*cos(t),t if d==1 else pi-t)for t in row(-1.044,1.079,16)]
  pipe([p+Y*(d*k*.0029)for p in pts],k*.0096,tint(back,.79),6,kind='resin')
  ball(P((.397,.096*d,.064)),V((.063,.034,.066))*k,'ffe7a6',14,9,kind='pearl')
  ball(P((.414,.119*d,.065)),V((.041,.033,.045))*k,'172233',14,10,kind='ice')
  bead(P((.426,.15*d,.082)),k*.013,'eefdf1','porcelain')
  def pectoral(u,v):return P((.184-.271*u,d*(.137+.056*sin(pi*u)),-.017-.077*u+v*.067*sin(pi*u)))
  grid(9,4,pectoral,lambda u,v:mix(ventral,tail,u),False,kind='wax')
  for v in [.132,.485,.846]:pipe([pectoral(u,v) for u in row(0,1,9)],k*.005,lateral,5,kind='wax')
  stroke=lambda t:section(t,.031 if d>0 else pi-.031)+Y*(d*k*.0031)
  pipe([stroke(u)for u in row(.045,.735,32)],k*.006,ventral,5,kind='wax')
 def crest(u,v):return P((-.331+.451*u-.079*v*sin(u*pi),0,height(.22+.381*u)+.048*v*sin(pi*u)**.413-.013*(1-v)))
 grid(22,6,crest,lambda u,v:mix(back,tail,v),False,kind='wax')
 for t in row(.08,.911,10):bar(crest(t,0),crest(t,1),k*.004,tail,5,'wax')
def shoalMesh():
 o=landEye('shoalMesh','渔网选择性 · 哪些鱼能通过','中国地理','初中',(-.691,.759,1),1.024)
 part('海床与栖息地','比较个体大小时只采用模型中的体高，暂不考虑鱼的游姿和网线变形。真实选择性还与鱼的体形、网具和行为有关。',(-2.492,-1.578,-.766),(0,0,0),teal,'rock',minor=True)
 def bed(x,y):return -.856+.102*hills(x,y)+.038*N(x,y)+.094*smooth(1.346,1.626,abs(y))
 e=patch(bed,lambda x,y,z:warmth(mix('40878c','218196',unit(.428+.41*y)),x,y),-3.167,3.167,-1.693,1.693,68,52)
 strata(e,-1.279,['1c435c','275c6f','27677d','167f96'],rough=.327)
 billet(0,0,6.323,3.371,-1.279)
 for j in range(97):
  x=rnd(-3.02,3.019);y=rnd(-1.579,1.591)
  if abs(x-.167)<.276:continue
  shingle(x,y,bed(x,y),rnd(.039,.158),R.choice(['527675','8b9184','ae8f6b','429381']))
 for j in range(31):
  a=rnd(-2.907,2.847);b=rnd(1.281,1.571)*(-1 if j%5<2 else 1)
  q=V((a,b,bed(a,b)-.047));h=rnd(.225,.851)if b>0 else rnd(.126,.358)
  c=R.choice(['178363','42ad52','16998f','87b24d'])
  for i in range(7):
   v=V((cos(2.398*i),sin(2.398*i),0));r=h*rnd(.591,1.039)
   def leaf(u,t):
    return q+v*(u**1.478*r*.35)+Z*u*r+X*.049*sin(6*u)+v.cross(Z)*((t-.5)*.123*sin(pi*u)**.438)
   grid(11,4,leaf,lambda u,t:mix(c,'acae39',u*.337),False,kind='wax')
 for j in range(23):
  x=rnd(-2.98,2.912);y=rnd(1.039,1.594)
  for m in range(int(rnd(1,4))):
   ball((x+.061*m,y,.269+.137*m+rnd(-.637,.851)),.019+.009*m,'87ddf7',10,6,kind='ice')
 part('网框','转到正面能看见四个观察窗。每扇窗中心的方孔大小可调，鱼沿方孔中心线由左向右游。',(.156,-1.168,1.57),(0,0,0),ink,'wood',minor=True)
 for y in [-1.162,1.162]:
  cyl((.156,y,.382),.047,2.572,'8a4e2b',n=16,kind='wood')
  for z in [-.717,1.551]:
   for v in range(4):ring((.156,y,z+.021*v),.053,.011,ivory,20,6,kind='wax')
 for z in [-.704,1.616]:
  bar((.156,-1.169,z),(.156,1.169,z),.031,ink,8)
 for y in row(-1.02,1.02,6):ball((.15,y,1.626),(.071,.133,.066),'f3931b',13,8,kind='resin')
 part('可调网目','同一批鱼分别经过小、中、大三种方孔。对照方孔边长和鱼的示意体高，观察通过数和被拦下的数量。',(.156,-.569,.457),(0,0,0),teal,'enamel')
 for v,side in enumerate([.261,.464,.756]):
  o.variant=v
  t=.5*side+.009
  for y in [-.572,.572]:
   for z in [-.116,1.028]:
    for s in [-1,1]:
     bar((.155,y-.574,z+t*s),(.155,y+.574,z+t*s),.014,'f0e6b1',6)
     bar((.155,y+t*s,z-.574),(.155,y+t*s,z+.574),.014,'f0e6b1',6)
     for k in row(-.572,.572,9):
      bar((.156,y+k,z+t*s),(.156,y+k,z+.572*s),.009,'b7dfd6',5)
      bar((.156,y+t*s,z+k),(.156,y+.572*s,z+k),.009,'b7dfd6',5)
     for m in [1,2]:
      d=lerp(t,.572,m/3)*s
      bar((.156,y-.573,z+d),(.156,y+.573,z+d),.008,'b0d8d1',6)
      bar((.156,y+d,z-.573),(.156,y+d,z+.573),.008,'b0d8d1',6)
     for i in [-1,1]:bead((.155,y+i*t,z+t*s),.029,'eab255','gold')
 o.variant=None
 specs=[(.226,.574,-.116,'7c5540','af4a27','ffbe58','fff5d9','e88e31'),(.364,-.574,-.116,'7b3f67','831646','ec90b6','ffd7e0','ec6a55'),(.542,.574,1.028,'bd581c','993414','eb7626','fff294','eb531f'),(.684,-.574,1.028,'3f5b82','2d4276','4484c2','d4edf6','f4b236')]
 for i,(d,y,z,c,*pal)in enumerate(specs):
  part('体高 '+['22','36','54','68'][i]+' 单位','这条示意鱼的体高为 '+str(int(d*100))+' 单位。切换不同网目后，比较哪些个体能通过。判断按体高和方孔边长进行，不按鱼的体长。',(-1.24,y,z),(0,0,0),c,'resin',minor=i in [0,2])
  bream(-1.24,y,z,d,pal)
 geoText(o,'海洋渔业资源可持续利用 网目 选择性 捕捞 保护幼鱼','方孔边长为 46 单位，按模型规则，体高分别为 22、36、54、68 的四条鱼有几条能通过？','简化规则是体高小于方孔边长时允许通过。','2 条','1 条','4 条','22 和 36 都小于 46，较小的两条通过。适当增大网目有助于减少小个体的捕获。',
 ['转到网的正面比较四个方孔。','选一个网目，播放鱼群通过过程。','换一种网目，比较可通过的个体和总数。'],[choice('meshF','方孔边长',['26','46','75'],1),slide('passF','通过进度',15)],[['小网目',dict(meshF=0,passF=100)],['中网目',dict(meshF=1,passF=100)],['大网目',dict(meshF=2,passF=100)]],'点网切换孔径 · 拖动鱼群或播放 · 转动观察两侧',first=2)



def routeCost():
 o=landEye('routeCost','公路选线 · 架桥还是绕行','产业区域','高中',(.296,.641,1),1.037)
 def way(x):return -.903+2.54*cos(x*pi/5.628)**2
 def h(x,y):
  dy=y-.007
  d=hypot(x+.056*sin(y*2.84),max(0,dy+.129))
  lip=.14+.76*unit(-dy-.07)
  z=.559-1.247*(1-smooth(.191,1.293,d))*(1+.041*N(x*2,y))+.286*smooth(1.021,1.261,d)
  h=.603+.019*N(x,y)+smooth(.278,.836,abs(y-way(x)))*smooth(.209,1.159,abs(y+.916))*smooth(1.13,1.614,d)*(.582+.673*hills(x,y))
  if y>1.851:h+=.332*smooth(1.892,2.214,y)
  return min(z,h)
 def shade(x,y,z):return warmth(mix('ae7139','7da53b',smooth(-.286,.622,z)),x,y)
 part('深谷','谷地从剖面前方向内收窄。比较跨谷直线与从谷头后方绕行的公路，看看哪一条需要长桥。',(.014,-1.718,-.489),(0,0,0),teal,'rock')
 mosaic(h,shade,-1.037,layersRock,123,81)
 grid(23,42,lambda u,v:((u-.5)*1.303-.057*sin(5*v),-2.191+2.881*v,-.494+.007*tide(2*u,v)),lambda u,v:mix('1286a9','50c5ce',.771*u+.15*cos(5*v)),False,kind='ice')
 for j in range(18):sheen(rnd(-.146,.178),rnd(-2.009,-.56),-.482,.097,1.244)
 for j in range(167):
  x=rnd(-2.963,2.943);y=rnd(-2.116,2.111)
  if (abs(y-way(x))<.321 or abs(y+.903)<.286 or abs(x)>2.42 and y<-.14):continue
  v=h(x,y)
  if v<.353:
   if v>-.438:shingle(x,y,v,rnd(.056,.132),'97764e')
  elif j%3==1:fir(x,y,v-.033,rnd(.239,.598))
  else:coppice(x,y,v-.03,rnd(.155,.403),R.choice(['658834','7d882a','4e9b37']))
 def direct(t):return (-2.813+5.626*t,-.903,.688)
 def detour(t):
  x=2.813*(2*t-1)
  return (x,way(x),.694)
 def pave(fn,c):
  def pt(u,v):
   a=V(fn(u))
   per=(V(fn(u+.002))-V(fn(u-.002))).cross(Z).normalized()
   return a+per*(v-.5)*.327
  grid(137,4,pt,'455462',False,True,kind='rock')
  for t in [0,1]:
   pipe([pt(u,t)+Z*.004 for u in row(0,1,135)],.017,c,7,kind='resin')
   grid(130,4,lambda u,v:pt(u,t)-Z*.157*v,'8d8b7d',False,kind='rock')
  for u in row(.013,.958,31):bar(pt(u,.5)+.005*Z,pt(u+.014,.5)+.005*Z,.009,'ffedb5',6,'print')
 part('直达桥线','橙边路线更短，中段有长桥。双击观察桥塔、斜拉索和桥墩，再把桥段的单位造价调高。',(-1.39,-1.101,1.203),(0,0,0),rust,'rock')
 pave(direct,'ff7b1b')
 for x in [-1.39,1.39]:
  for d in [-1,1]:
   y=-.905+.196*d
   box((x,y,.622),(.099,.091,.286),'c79753',.016)
   box((x,y,1.073),(.081,.067,.691),'e95f22',.013,kind='enamel')
   for j in range(5):
    z=1.415-.068*j
    for side in [-1,1]:
     px=x+side*(1.307-.226*j)*(.59 if x*side>0 else 1)
     bar((x,y,z),(px,y,.691),.011,'fee5a4',7,'gold')
  for z in [1.153,1.369]:box((x,-.905,z),(.081,.474,.072),rust,.013)
 for x in [-.728,.731]:
  z0=h(x,-.91)-.149
  box((x,-.904,(z0+.576)*.5),(.209,.266,.576-z0),'b29a71',.024)
  box((x,-.904,.514),(.231,.412,.136),'a28a68',.016)
 part('绕行公路','蓝边路线从谷头后方绕行，减少大跨度跨越，但增加了里程。转动沙盘，观察曲线怎样避开深谷。',(.397,way(.397),.707),(0,0,0),royal,'rock')
 pave(detour,'23d3ff')
 part('起点和终点','把两条路的起终点保持相同。模型将道路边界重合的极短路段合并，费用是公里数和系数相乘的比较值。',(2.821,-.597,.913),(0,0,0),ink,'enamel',minor=True)
 for x in [-2.81,2.81]:
  cyl((x,-.904,.546),.264,.316,slate,n=26,b=.031)
  ring((x,-.904,.705),.233,.019,'ffce4f')
  bar((x,-.596,.568),(x,-.596,1.311),.018,steel,8,'steel')
  grid(13,4,lambda u,v:(x-copysign(.283,x)*u,-.595+.05*sin(u*5),1.293-.181*v),lambda u,v:'ef6829' if x<0 else'117083',False,kind='wax')
 tracks=[]
 for j,fn in enumerate([direct,detour]):
  p=[V(fn(u))for u in row(0,1,298)]
  length=np.cumsum([0]+[(b-a).length for a,b in zip(p,p[1:])])
  def equal(u):
   t=u*length[-1]
   k=min(len(p)-2,max(0,np.searchsorted(length,t)-1))
   return p[k].lerp(p[k+1],(t-length[k])/(length[k+1]-length[k]))
  path=[equal(u)for u in row(0,1,157)]
  tracks.append(dict(length=round(float(length[-1]),3),path=[tup(v)for v in path]))
  part(['橙色直达车','蓝色绕行车'][j],'两车用相同的比例位置来比较路线，未按同一时间或实际速度模拟。拖动车辆调整在各自路程中的位置。',V(path[0])+Z*.147,(0,0,0),rust if j==0 else royal,'enamel',minor=True)
  semiTruck(*path[0],.517,0,'e54914' if j==0 else '2061db')
 o.info['routes']=tracks
 geoText(o,'交通运输布局 山地选线 造价比较 架桥 绕行 里程','只提高单位桥梁造价时，两条路线的模拟成本会发生什么变化？','总造价指数＝普通路段长度＋桥段长度×桥段造价系数。','直达桥线成本增加，绕行线不变','两条路线成本同时下降','桥线的长度也必然增加','模型中绕行线没有长桥。桥段系数只影响直达桥线造价，实际决策还需比较时间、维护、生态等方面。',
 ['转动剖面看谷深。','拖动车辆对照两条路线的长度。','调整桥段单位造价，找出成本高低变化的位置。'],[slide('routeD','沿线位置',31,'%',11,89),slide('bridgeC','桥段相对单价',2,'倍',1,5,.1)],[['同等单价',dict(bridgeC=1,part=1)],['桥段较贵',dict(bridgeC=3.4,part=2)]],'拖动车辆沿线比较 · 改变桥梁单价对照造价',first=1)

# TERRAIN
if __name__=='__main__':
 for f in [solarWeather, polarBench, surveyOrbit, backRadiation, coldPool, riverSources, lakeBalance, floodExposure, habitatBands, yellowRiver, greatRiver, loessCourt, landCover, plateauYaks, northFarms, dryCoast, savannaRains, gardenGate, freightModes, supplyLinks, shoalMesh, routeCost]:
  if active(f.__name__):f()
 publish('geo','TerrestrialAtlas','studio-')

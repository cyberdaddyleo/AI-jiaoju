"""Interactive instrument trays, longitudinal sections and optical trains.
All measurements controlling a joint are repeated in mechanics.js. Geometry
uses X across, +Y away from the student, +Z vertical, FR towards the student.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from machines import *
from chemistry import stamp,jug,fluid,plinth,clampRod,holder
frost='dceaf0';petrol='014f63';gold='e4b350';sky='45a9d6';glass='b7e1f1';acid='97c42a';red='c73523';mark='546f84';black='132734';milk='fff9e7';cerulean='007da0'
def trim(center,ax,r,depth,c,finish='steel',sides=30):
 cyl(center,r,depth,c,ax,sides,.09*depth,kind=finish)
def grooved(center,ax,r,d,c=navy,n=40,width=None,kind='rubber'):
 center=V(center);a=V(ax).normalized();frame=align(a)
 cyl(center,r,d,c,a,n,b=d*.146,kind=kind)
 width=width or r*.075
 for j in range(n):
  f=frame@rot(z=tau*j/n)
  box(center+f@X*r*.993,(width*.86,width,d*.73),tint(c,1.224),.006,f,kind=kind,rounds=1)
def pedestal(x,y,z,r,s=1):
 for h,a,d,c,t in [(.023,1,.046,navy,'enamel'),(.054,.95,.014,brass,'gold'),(.106,.91,.096,silver,'steel'),(.18,.721,.065,mark,'steel'),(.23,.665,.053,navy,'enamel')]:
  cyl((x,y,z+h*s),a*r,d*s,c,n=36,b=.012,kind=t)
 for j in range(4):
  a=.37+j*pi*.5;screw((x+.774*r*cos(a),y+.774*r*sin(a),z+.158*s),r*.767)
def peep(x,y,z,r=1.24):
 # Hollow rim with an interior retaining band and a chamfered iris.
 for r1,r2,d,dx,c,t in [(.916,1.007,.218,.0,navy,'enamel'),(.903,.979,.058,.119,silver,'steel'),(.85,.935,.066,.171,ink,'rubber'),(.831,.875,.021,.215,brass,'gold'),(.794,.832,.039,.192,'355560','steel')]:
  profile(x,y-dx*r,z,r1*r,r2*r,d*r,c,t,84,.013)
 for j in range(48):
  a=j*tau/48
  box((x+.902*r*cos(a),y-.21*r,z+.902*r*sin(a)),(.042*r,.007,.018*r),brass if j%6==0 else alloy,0,rot(y=-a),kind='steel')
def compoundScope():
 o=panel('compoundScope','显微镜 · 倍率与视野','光学','初中',(.305,.28,1),1.018)
 x=-1.73;y=-.036
 part('目镜','把物镜得到的实像再放大。组合倍率约等于物镜倍率乘目镜倍率。试一试在相同物镜下切换目镜。',(x,-.193,1.957),(-.183,0,.666),petrol,'rubber')
 for z,r,d,c,k in [(1.617,.231,.406,ink,'rubber'),(1.834,.229,.062,brass,'gold'),(1.934,.214,.163,black,'rubber'),(2.038,.256,.068,ink,'rubber'),(2.076,.146,.022,teal,'ice')]:
  cyl((x,y,z),r,d,c,n=39,b=.012,kind=k)
 grooved((x,y,1.94),Z,.215,.152)
 ring((x,y,2.076),.154,.018,silver,35,10,kind='steel')
 ball((x,y,2.076),(.146,.146,.028),'006b82',28,12,kind='enamel')
 for j in range(3):ring((x,y,1.628+.036*j),.231,.009,alloy,36,7,kind='steel')
 part('物镜转换器','旋转换上另一支物镜。同一个细胞看起来更大时，能看到的细胞数变少。切换时物镜和玻片之间应留有空隙。',(x,-.332,.29),(-.612,0,-.164),'ba6019','steel')
 # Objective turret around a vertical axis. Each nose has its own identifying
 # collar, length and knurl. Front lens axis passes exactly through the slide.
 axis=V((x,y+.316,.654))
 for i,(length,c) in enumerate(zip([.39,.469,.537],[red,brass,sapphire])):
  angle=i*tau/3;a=axis+.316*V((sin(angle),-cos(angle),0))
  cyl(a-Z*.075,.179,.17,alloy,n=33,b=.015,kind='steel')
  grooved(a-Z*.131,Z,.171,.107,navy,23)
  cyl(a-Z*(.177+length)*.5,.145,length-.177,silver,n=33,b=.014,kind='steel')
  cyl(a-Z*(length-.101),.149,.052,c,n=32,b=.003,kind='enamel')
  cyl(a-Z*(length-.032),.146,.077,'687b87',n=32,b=.007,r2=.14,kind='steel')
  cyl(a-Z*length,.096,.053,ink,n=27,b=.011,kind='rubber')
  cyl(a-Z*(length+.029),.066,.017,teal,n=27,b=.004,kind='ice')
  for j in range(2):ring(a-Z*(.206+j*.034),.145,.006,brass,27,6,kind='gold')
 for t,r,d,c,k in [(.01,.529,.087,silver,'steel'),(.077,.55,.061,ink,'enamel'),(.122,.478,.046,brass,'gold')]:
  cyl(axis+Z*t,r,d,c,n=54,b=.015,kind=k)
 grooved(axis+Z*.052,Z,.534,.081,mark,44,kind='steel')
 part('载物台','这里承托薄而透光的标本。左右移动玻片，比较标本与视野中物像的移动方向。',(x-.376,-.715,-.24),(-.483,-.094,-.544),navy,'enamel')
 box((x,.001,-.298),(1.798,1.436,.16),ink,.05,rounds=4)
 box((x,-.02,-.206),(1.752,1.416,.051),mark,.018,kind='steel')
 cyl((x,y,-.169),.326,.026,ink,n=56)
 ring((x,y,-.154),.288,.012,alloy,48,7,kind='steel')
 for j in range(45):
  l=.103 if j%5==0 else .051
  box((x-.761+.0346*j,-.708+l*.5,-.179),(.009,l,.005),ivory,0,kind='print')
 for j in [-1,1]:
  for k in [-1,1]:screw((x+j*.771,k*.546,-.181),.524)
  bar((x+.771*j,-.52,-.126),(x+.771*j,.521,-.126),.034,alloy,16,'steel')
  for k in [-.37,.336]:
   box((x+.758*j,k,-.128),(.167,.107,.121),navy,.023)
 for r,t,d,c in [(.434,-.423,.123,alloy),(.354,-.513,.126,ink),(.303,-.629,.131,mark),(.277,-.709,.068,brass),(.242,-.759,.056,teal)]:
  cyl((x,y,t),r,d,c,n=42,b=.017,kind='steel')
 grooved((x,y,-.558),Z,.369,.085,ink,36)
 part('玻片','向右拖玻片，目镜里的像会向左移动。把某个细胞移到视野中心，再换高倍物镜。',(x+.421,-.23,-.112),(0,-.75,.081),'088794','ice',minor=True)
 box((x,0,-.13),(1.283,.538,.044),'76cdc9',.011)
 box((x,0,-.099),(.474,.407,.021),'ade8a8',.008)
 box((x-.476,0,-.092),(.206,.519,.018),milk,.006,kind='print')
 for j in range(3):
  for k in range(2):
   box((x+j*.142-.152,k*.146-.098,-.078),(.129,.128,.01),'76ba7e',.003)
   bead((x+j*.142-.181,k*.146-.098,-.064),.016,'345d61')
 for s in [-1,1]:
  box((x+.596*s,-.159,-.066),(.267,.062,.044),silver,.014,kind='steel')
  screw((x+.708*s,-.159,-.054),.379)
 part('调焦手轮','转动手轮，小范围调节物镜与标本的间距。高倍时景深更浅，要更细致地调焦。',(-.379,.417,-.246),(.526,-.277,0),'28486b','rubber')
 pos=V((-.763,.493,-.254))
 cyl(pos,.396,.324,navy,X,n=49,b=.025,kind='enamel')
 grooved(pos+X*.154,X,.445,.21,ink,48,width=.032)
 trim(pos+X*.277,X,.404,.041,silver)
 trim(pos+X*.319,X,.354,.051,navy)
 grooved(pos+X*.361,X,.264,.164,mark,35,kind='steel')
 trim(pos+X*.459,X,.218,.055,petrol)
 trim(pos+X*.496,X,.113,.028,brass,'gold')
 screw(pos+X*.526,.801,X)
 for j in range(36):
  h=tau*j/36;d=.092 if j%3==0 else .047
  box(pos+V((.303,.35*cos(h),.35*sin(h))),(.008,d,.018),milk,0,rot(x=h),kind='print')
 part('照明系统','底部光源经聚光器照亮玻片。图像亮度还受光圈等因素影响，视野图用相同亮度便于比较。',(x,-.267,-1.314),(0,0,-.376),'067b93','porcelain',minor=True)
 for z,r,d,c,t in [(-1.58,.646,.201,milk,'pearl'),(-1.46,.479,.139,alloy,'steel'),(-1.352,.427,.103,ink,'rubber'),(-1.286,.362,.067,silver,'steel'),(-1.27,.303,.079,'ffe9ac','wax')]:
  cyl((x,y,z),r,d,c,n=43,kind=t)
 ring((x,y,-1.243),.349,.024,brass,46,8,kind='gold')
 part('镜臂','弧形镜臂稳定连接底座和镜筒。旋转物镜转换器时，镜臂、照明系统和载物台的位置保持不变。',(-.895,.636,.627),(.283,.53,-.102),navy,'porcelain',minor=True)
 plate((-1.376,.016,-2.06),2.818,2.226,.262,navy,'e3bb6a')
 box((-1.368,.015,-1.763),(2.73,2.104,.21),frost,.092,rounds=6)
 # Cast magnesium C frame with a smaller inset rear handle.
 path=[(-1.015,.606,-1.714),(-.906,.683,-1.28),(-.873,.742,-.342),(-.826,.744,.534),(-.951,.694,.979),(-1.262,.526,1.138),(-1.69,.262,1.18)]
 curve(path,.25,frost,22,6,kind='porcelain')
 curve([(x-.015,y-.218,z)for x,y,z in path],.058,cerulean,12,6,kind='enamel')
 box((-.896,.563,-.266),(.528,.532,1.827),frost,.125,rounds=6)
 box((-1.137,.469,-.464),(.674,.431,.237),mark,.068,kind='steel')
 grooved((-.498,-.618,-1.579),Z,.154,.107,ink,28)
 cyl((-.498,-.618,-1.521),.131,.02,cerulean,n=24)
 for j in range(6):box((-1.192+j*.104,-.942,-1.649),(.054,.092,.034),mark,.009)
 for dx,dz in [(.273,.971),(.250,1.165)]:screw((x+dx,-.233,dz),.348,FR)
 for z,r,d,c,k in [(.847,.365,.11,navy,'rubber'),(1.118,.327,.472,frost,'porcelain'),(1.39,.298,.074,alloy,'steel'),(1.445,.266,.045,navy,'enamel'),(1.493,.233,.058,teal,'enamel')]:
  cyl((x,y,z),r,d,c,n=51,b=.021,kind=k)
 ring((x,y,1.296),.324,.019,petrol,48,8,kind='enamel')
 box((x,.101,1.096),(.621,.68,.41),frost,.12,rounds=5)
 for j in range(3):box((x-.076*j+.07,-.362,1.064),(.034,.022,.191),teal,.009,rot(y=.328),kind='enamel')
 part('镜下视野','以着色的表皮细胞说明视野的变化。物镜从 10 倍换成 40 倍，保持同一目镜，视野直径约为原来的四分之一。叠加的是模拟影像。',(2.433,-.316,.478),(.42,0,.058),'286323','enamel')
 peep(1.912,0,-.028,1.54)
 o.study('凸透镜 物镜 目镜 放大率 显微镜 成像 视野 生物实验','同一个 10 倍目镜，物镜从 10 倍换成 40 倍，视野直径怎样变？','总放大倍数＝目镜放大倍数 × 物镜放大倍数',['约为原来的四分之一','变成两倍','保持不变'],'换物镜后总放大倍数变成原来的 4 倍，固定视场条件下，视野直径约为原来的四分之一。',
 steps=['先用 4 倍物镜找标本，再切换到 10 倍。','拖动玻片，比较玻片和视野中物像移动的方向。','切换到 40 倍，轻轻拖动手轮，观察焦点前后的清晰度。'],
 controls=[pick('objective','物镜',['4 倍','10 倍','40 倍'],1),pick('ocular','目镜',['10 倍','15 倍']),knob('slide','玻片横移',-20,20,0,'格'),knob('focus','微调焦点',-10,10,0,'格')],
 presets=[['低倍找像',dict(objective=0,part=7)],['换高倍',dict(objective=2,part=1,focus=2)],['移向右边',dict(slide=9,part=3)]],first=1,
 hint='点物镜换倍率 · 左右拖玻片 · 上下拖手轮调焦')
 o.export()

def lunarScope():
 o=panel('lunarScope','天文望远镜 · 会聚与放大','光学','高中',(-.318,.172,1),1.033)
 x=V((-3.479,.091,1.321));d=V((.93,0,-.369)).normalized();n=V((-d.z,0,d.x))
 def station(u,t=0,z=0):return x+d*u+n*t+Y*z
 def band(ctr,r,a,b,c,k='steel',w=.054):
  t=station(ctr)
  B=min(.024,b*.18,w*.26)
  lathe(t,[(r-w,-b*.5),(r-B,-b*.5),(r,-b*.5+B),(r,b*.5-B),(r-B,b*.5),(r-w,b*.5),(r-w,-b*.5)],c,56,d,k,phi=a[0],span=a[1],finishEnds=True)
 whole=(0,tau)
 # Longitudinal section. Retain a wall along both edges; the two parts of the
 # doublet can be inspected through the opening without rotating the instrument.
 def glassAt(p,r,h):
  lathe(p,[(.0001,-h),(.45*r,-h*.86),(.758*r,-h*.581),(.979*r,-h*.23),(r,-h*.193),(r,h*.237),(.88*r,h*.429),(.56*r,h*.809),(0,h)],lambda u,v:mix('257e92','9af8f1',.36+.45*cos((v-.41)*pi)),58,d,'ice')
 part('物镜','远处天体的光近似平行。凸物镜会聚光束，在焦平面附近形成缩小、倒立的实像。',station(0,.212,-.284),(-.477,0,.189),'086e82','ice')
 glassAt(x,.503,.139)
 for center,r,w,c,k in [(-.134,.548,.074,'112a42','enamel'),(-.088,.558,.062,brass,'gold'),(.012,.574,.105,silver,'steel'),(.159,.558,.077,brass,'gold')]:
  band(center,r,whole,w,c,k,.073)
 ring(x-d*.183,.49,.019,'66bedc',56,8,d,'steel')
 for j in range(4):
  a=j*tau/4+.479;screw(x-d*.181+.51*(n*cos(a)+Y*sin(a)),.329,-d)
 part('镜筒剖面','镜筒固定两组透镜并遮挡杂散光。蓝色壳体特意剖开一面，金线标出轴上平行光的传播路径。',station(1.337,.46,-.229),(-.108,.091,.434),navy,'enamel')
 # With axis in XZ, local normal in XZ is -n. Angles 
 # from -pi to 0 face the student, leaving a window in the front.
 cut=(-.49,pi+.98)
 band(1.692,.504,cut,3.014,'173e62','enamel',.056)
 for h in [-.49,pi+.49]:
  a=align(d)@V((cos(h),sin(h),0))
  bar(station(.219)+a*.489,station(3.173)+a*.489,.018,silver,10,'steel')
 for u in [.236,.328,1.196,2.166,2.878,3.06,3.125]:
  band(u,.538,cut,.047 if u<2.5 else .021,brass if u not in [.328,3.06] else silver,'gold',.091)
 for h in [1.172,2.243]:
  box(station(h,.581),(.217,.192,.197),navy,.038,align(n),kind='steel')
  ring(station(h,.729),.148,.029,silver,36,8,d,'steel')
 cyl(station(1.571,.726),.118,1.845,petrol,d,47,.021,kind='enamel')
 for u,r,l,c in [(.67,.149,.129,brass),(.784,.154,.041,ivory),(2.227,.142,.094,alloy),(2.566,.089,.21,ink)]:
  cyl(station(u,.726),r,l,c,d,33,.017,kind='steel')
 part('焦平面','对无穷远目标正常调焦时，物镜后焦点与目镜前焦点重合。图中金色光束在这里交会。',station(3.10,0,-.08),(0,-.475,.051),'a46622','gold')
 for i in [-1,1]:
  bar(station(.08,.357*i,-.044),station(3.10,0,-.044),.015,'ffcb42',9,'resin')
  bar(station(3.1,.291*i,-.044),station(3.1,.017*i,-.044),.007,'80d1d7',7,'pearl')
 ball(station(3.1,0,-.044),.041,'ff9826',16,9)
 part('目镜','更换短焦距目镜，角放大率会提高，但在目镜表观视场相同的前提下，看到的天区范围会缩小。',station(3.53,0,-.19),(.466,0,-.166),'365069','rubber')
 glassAt(station(3.255),.273,.084)
 for h,r,l,c,t in [(3.253,.38,.238,alloy,'steel'),(3.413,.35,.146,navy,'enamel'),(3.535,.279,.18,brass,'gold'),(3.646,.263,.147,ink,'rubber')]:
  band(h,r,cut if h<3.27 else whole,l,c,t,.089)
 grooved(station(3.799),d,.264,.191,ink,36)
 ring(station(3.876),.205,.015,'ace3ef',36,7,d,'steel')
 part('三脚支架','调节支架改变望远镜的指向。观测时把目标放在视野中央，更换目镜后仍然容易找到它。',(-1.85,-.36,.058),(0,0,-.463),navy,'steel',minor=True)
 pivot=station(1.738,-.733)
 x0=pivot.x;z0=pivot.z
 t=V((x0,0,z0))
 cyl(t,.281,.616,mark,Y,43,.032,kind='steel')
 bushing(t+FR*.343,.289,.143,FR)
 beam((x0,.261,z0),(x0-.26,.299,z0+.593),.332,.17,brass)
 bar(t-FR*.227,t-Y*1.419-Z*.52,.035,silver,17)
 grooved(t-Y*1.35-Z*.49,Y,.064,.342,ink,17)
 cyl((x0,.052,z0-.263),.207,.294,silver)
 for z,r,l,c in [(-.367,.352,.091,brass),(-.471,.399,.131,ink),(-.52,.388,.042,alloy)]:
  cyl((x0,.045,z0+z),r,l,c,n=43,b=.016)
 for j in range(3):
  a=(.092+j/3)*tau
  v=V((cos(a),-sin(a),0))
  start=V((x0,.045,z0-.444))+v*.238
  end=V((x0,.045,-2.113))+v*1.388
  b=(end-start).normalized();f=align(b)
  grooved(start,FR,.137,.203,brass,19,kind='gold')
  for k in [-1,1]:
   ctr=start.lerp(end,.455)+f@Y*(k*.081)
   box(ctr,(.118,.085,(end-start).length*.88),'ab5d28',.028,f,kind='wood')
   for s in [-1,1]:box(ctr+f@X*(s*.058),(.007,.037,1.3),'e98f41',.002,f,kind='wood')
  box(start.lerp(end,.718),(.123,.102,(end-start).length*.556),'d6964c',.02,f,kind='wood')
  for length in [.089,.784,.858]:
   box(start.lerp(end,length),(.156,.286,.111),navy,.013,f,kind='enamel')
  cyl(end,.104,.12,ink,b,26,.017,kind='rubber')
  bar(start.lerp(end,.606),V((x0,.045,z0-1.45)),.027,alloy,12)
 cyl((x0,.045,z0-1.413),.448,.046,petrol,n=39)
 part('月面视野','这是带环形山的模拟月面。保持物镜不变，更换目镜后，比较视野内的月面细节和范围。示意图不用于辨认真实月面地名。',(2.59,-.297,.315),(.469,0,0),'0b5970','enamel')
 peep(2.21,0,0,1.531)
 o.study('天文望远镜 开普勒望远镜 目镜 物镜 角放大率 透镜','500 mm 物镜配 25 mm 目镜，在正常调焦时角放大率的绝对值约为多少？','角放大率的绝对值 |M| ≈ f物 / f目',['20 倍','2 倍','50 倍'],'500 ÷ 25 = 20。目镜焦距变小，角放大率的绝对值变大，视野随之缩小。镜内结构与月面均为示意。',
 steps=['从左侧物镜出发，追踪两条入射光到焦平面。','点目镜更换焦距，核对角放大率。','比较月面上同一处环形山占据的画面大小。'],
 controls=[pick('eyepiece','目镜焦距',['50 mm','25 mm','12.5 mm'],0),knob('azimuth','视野横移',-50,50,0,'格')],
 presets=[['寻找月球',dict(eyepiece=0,part=5)],['月面特写',dict(eyepiece=2,part=5)]],first=0,hint='点击目镜切换焦距 · 左右拖动月面观察局部')
 o.export()

def pressureJar():
 o=panel('pressureJar','U 形压强计 · 液柱差','力学','初中',(.115,.198,1),1.008)
 x=-1.694;y=-.031;z=-1.824
 part('橡皮膜探头','液体在薄膜处的压强传给管内空气。膜心越深，两侧液面差越大。上下拖动探头，保持深度时更换液体。',(x,-.32,.006),(-.419,-.342,0),'006787','steel')
 for t,r,w,c,k in [(.015,.343,.292,mark,'steel'),(-.139,.374,.062,navy,'enamel'),(-.175,.347,.024,brass,'gold'),(-.204,.302,.044,'09616c','rubber')]:
  cyl((x,y+t,0),r,w,c,Y,48,.013,kind=k)
 ring((x,y-.231,0),.296,.017,silver,45,8,FR,'steel')
 for j in range(8):
  a=tau*j/8;screw((x+.329*sin(a),y-.194,.325*cos(a)),.246,FR)
 for i in [1,2,3]:ring((x,y-.229,0),.064*i,.006,'459099',34,6,FR,'rubber')
 for l,r,d,c in [(.361,.108,.109,navy),(.396,.114,.031,brass),(.452,.087,.079,silver)]:
  cyl((x,y,l),r,d,c,n=32,b=.008,kind='steel')
 part('探杆','探杆内的空气与压强计左管相通。这里把杆长做成可伸缩，便于专门比较深度效应。',(x,y,1.106),(-.428,0,.079),navy,'steel',minor=True)
 cyl((x,y,1.162),.049,1.416,alloy,n=27)
 bar((x-.019,y-.047,.496),(x-.019,y-.047,1.863),.008,navy,8,'enamel')
 part('被测液体','从自由液面向下量到薄膜中心，得到深度 h。模型中可比较轻油、水和盐水，密度取整作示意。',(x-.685,-.455,.739),(-.037,.111,-.213),'0f849c','resin')
 jug(x,y,z+.126,1.072,3.181,div=0)
 fluid(x,y,z+.163,1.051,1.1-z-.163,'318dbd','6bdcea',mark=False)
 ring((x,y,1.1),1.022,.009,'19bdd4',64,6,kind='porcelain')
 # Graduations on the back of the beaker refer to immersion depth, not volume.
 for j in range(21):
  a=-.849;b=.183 if j%5==0 else .079
  pipe([(x+1.08*sin(a+b*u/3),y-1.08*cos(a+b*u/3),1.10-j*.1)for u in range(4)],.009,navy,6,kind='print')
  if j%5==0:stamp((x+1.084*sin(a+.282),y-1.084*cos(a+.282),1.10-j*.1),str(j),.082,navy,a+.282)
 part('密封软管','左侧管口与探头相通，另一管口与外界相通。两边气压不同，才会使着色水的液面出现高度差。',(-.079,.089,2.009),(.017,.036,.436),navy,'rubber')
 curve([(x,y,1.843),(x+.15,y,2.217),(-1.012,.041,2.278),(.015,.091,2.013),(.876,.091,2.112),(1.243,.012,1.946),(1.243,0,1.655)],.052,ink,13,steps=8)
 for s,t,h in [(x,y,1.786),(1.243,0,1.652)]:
  for k,a,b,c in [(0,.108,.144,navy),(.052,.119,.031,brass),(.114,.073,.107,mark),(.17,.086,.027,silver)]:
   cyl((s,t,h+k),a,b,c,n=27,b=.005,kind='steel')
 part('U 形管','两支等粗的管子在底部连通。右端敞开，管内盛着色水。深度为零时，左右液面相平。',(2.523,0,1.49),(.304,.239,0),'24587d','ice')
 p1=1.243;p2=2.523;lo=-1.302
 curveU=[(p1,0,lo+.004)]
 for j in range(1,15):
  a=j*pi/28;curveU.append((p1+.225*(1-cos(a)),0,lo-.225*sin(a)))
 for j in range(15):
  a=j*pi/28;curveU.append((p2-.225*(1-sin(a)),0,lo-.225*cos(a)))
 pipe([(p1,0,1.693)]+curveU+[(p2,0,1.619)],.116,glass,26,caps=False,kind='ice')
 ring((p2,0,1.614),.116,.019,'81b6cb',32,8,kind='steel')
 for a in [p1,p2]:
  for d in [-1,1]:bar((a+.113*d,0,-1.316),(a+.113*d,0,1.618),.008,'86afbd',7,'pearl')
  for h in [-1.17,1.323]:
   ring((a,0,h),.131,.019,navy,25,6,kind='steel')
   bar((a,.106,h),(a,.27,h),.047,silver,13,'steel')
   screw((a,-.142,h),.262,FR)
 pipe(curveU,.074,'db3d26',26,kind='porcelain')
 for j,a in enumerate([p1,p2]):
  part(['左管液面','右管液面'][j],['左管上方气压较大，液面下降。读数要比较两边的竖直高度差，不能只量一侧下降量。','在等截面的两管中，右侧上升的高度等于左侧下降的高度。两液面之差等于这两个变化量之和。'][j],(a,-.042,0),(.106*(2*j-1),-.272,0),'a0411e','porcelain',dock=2*j-1)
  cyl((a,0,lo*.5),.075,-lo,'de3824',n=29,b=.016)
  bar((a-.024,-.071,lo),(a-.024,-.071,0),.008,'fc9172',6)
  ring((a,0,-.013),.072,.007,'a73718',24,6)
 part('读数标尺','刻度从中线向上、向下分别增加，单位为厘米。液柱两端的读数相加得到 ΔH。气体体积变化与管内液面弯曲忽略。',(1.891,-.142,.319),(.124,.473,0),navy,'enamel',minor=True)
 box((1.889,.331,.002),(1.94,.136,3.285),navy,.05,rounds=5)
 box((1.889,.245,.062),(1.828,.049,3.049),'e2eaf1',.024,rounds=4,kind='porcelain')
 box((1.889,-.018,.00),(.824,.243,2.878),mark,.04,kind='steel')
 box((1.889,-.136,.00),(.746,.047,2.823),'fff8dd',.026,kind='print')
 for j in range(-26,27):
  y1=j*.05
  for s in [-1,1]:
   length=.192 if j%10==0 else .147 if j%2==0 else .079
   box((1.889+s*(.369-length/2),-.166,y1),(length,.008,.013 if j%10==0 else .008),verm if j==0 else ink,0,kind='print')
  if j%10==0:stamp((1.889,-.166,y1),str(abs(j//2)),.123,ink)
 for s in [-1,1]:
  for j in [-1,1]:screw((1.891+.862*s,.218,.006+1.431*j),.527,FR)
 plinth(6.556,2.393,z)
 for r,t,d,c in [(1.185,.058,.054,navy),(1.142,.107,.039,alloy),(1.094,.13,.031,ink)]:
  cyl((x,y,z+t),r,d,c,n=53,kind='steel')
 clampRod(-.404,.185,z,1.999);holder(-.404,.185,1.783,(x,y,1.783),teal)
 box((1.877,.081,z+.108),(1.627,.996,.161),alloy,.035,kind='steel')
 o.study('液体内部压强 深度 压强计 U形管 连通器','探头在水面下 12 cm，压强计中也装水，两边的液面差是多少？','相对大气的压强 p = ρgh = ρ水gΔH',['12 cm','6 cm','24 cm'],'设 g 取 10 N/kg。探头所在深度与压强计两端液面差在两种液体密度相同时数值相等，单侧仅升降 6 cm。',
 steps=['把探头拖到深度为零处，观察两侧液面。','慢慢加深，分别读出红色液面相对零刻度的偏移。','保持深度，改换轻油、水和盐水，解释读数差。'],
 controls=[knob('depth','膜心深度',0,20,11,'cm'),pick('liquid','被测液体',['轻油 · 800','水 · 1000','盐水 · 1200'],1)],
 presets=[['液面等高',dict(depth=0,part=4)],['比较轻油',dict(liquid=0,part=2)],['换用盐水',dict(liquid=2,part=2)]],first=0,layers=False,hint='上下拖动探头或红色液柱 · 点击液体换种类')
 o.export()

def cargoShip():
 o=panel('cargoShip','货轮吃水 · 载重与浮力','力学','初中',(.336,.347,1),1.039)
 zW=-.418;D=.21;z=zW-D*(1000+180*3)/500;top=z+1.164
 part('船体','货轮用空心船身排开较多的水。稳定漂浮时，船和货物的总重力等于受到的浮力。载货越多，需要排开的水越多。',(-.723,-.796,z+.857),(-.133,0,.096),navy,'enamel')
 # A straight-sided submerged midsection gives a constant waterplane area.
 # The upper bow flares above the model's highest load line.
 def half(s):return min(1,.75+.25*unit(s/.192)**.16)*(1-max(0,(s-.689)/.311)**1.63)
 def hull(u,v):
  a=u*tau;s=.5-.5*cos(a);b=1 if a<pi else -1
  q,h=[(.787,.007),(.973,.014),(.994,.067),(1,.163),(1,.599),(1,.733),(1,.757),(1,.782),(1,.971),(1.002,1.071),(1,1.135),(.99,1.159),(.928,1.16)][round(v*12)]
  return ((-2.731+5.591*s)*q+.18*s**5*max(0,h-.82),-.803*b*half(s)*q*min(1,abs(sin(a))*4.6),z+h+.121*max(0,(s-.764)/.236)**2*unit((h-.91)/.24))
 grid(102,12,hull,lambda u,v:['992812','ce4729','dd4c26','e45a35','d74931','be341e','f5ead5','153650','184b72','104066','d78834','f2ae45','375966'][round(v*12)])
 for j in range(51):
  a,b=j/102,(j+1)/102
  geo([hull(a,1),hull(b,1),hull(1-b,1),hull(1-a,1)],[(0,1,2,3)],'66808b',False,kind='steel')
  geo([hull(a,0),hull(b,0),hull(1-b,0),hull(1-a,0)],[(0,3,2,1)],'b4301b',False,kind='enamel')
 for s in [-1,1]:
  walkway=[(-2.594,.532),(-1.984,.713),(-.31,.722),(1.201,.715),(1.856,.581),(2.278,.379),(2.671,.159),(2.807,0)]
  def rail(x,b,h):return x,s*b,top+h+unit((x-1.761)/1.211)**2*.107
  for dz in [.114,.216]:pipe([rail(x,b,dz)for x,b in walkway],.013,ivory,7,kind='steel')
  for (a,b),(c,d) in zip(walkway,walkway[1:]):
   N=ceil((c-a)/.285)
   for i in range(N):
    x=lerp(a,c,i/N);y=lerp(b,d,i/N)
    bar(rail(x,y,-.001),rail(x,y,.219),.011,ivory,7,'steel')
  for xx in [-2.12,-1.901,-1.682]:
   cyl((xx,.726*s,z+.947),.065,.072,silver,Y,n=19,b=.006,kind='steel')
   cyl((xx,.758*s,z+.947),.05,.038,black,Y,n=18,b=.005)
  for x1 in [-2.583,2.203]:
   for xx in [-.055,.055]:
    cyl((x1+xx,s*.169,top+.082),.042,.164,ink,n=14)
    cyl((x1+xx,s*.169,top+.167),.055,.034,silver,n=14)
 part('货舱和集装箱','每组货物按 180 吨计。点货舱加一组，也可以在货物上竖直拖动，比较装载与卸载后船身的高低。',(.539,-.61,top+.142),(.02,0,.647),'ba5417','enamel')
 box((.359,0,top+.047),(3.146,1.298,.105),navy,.028)
 for j in [-1,1]:
  box((.352,.636*j,top+.092),(3.198,.044,.071),alloy,.011,kind='steel')
 for j in range(4):box((-.98+.878*j,0,top+.11),(.064,1.221,.044),gold,.008)
 colors=['bf5429','0b83a5','de9137','08526b','cb4527','e9be48','187d60','8a3731','16639a','e46f29','1e8a9a','88a542']
 for j in range(6):
  o.variant=j
  a=[1,0,2][j%3]
  x=.384+(a-1)*.968;t=top+.315+j//3*.412
  for i,s in enumerate([-1,1]):
   c=colors[2*j+i]
   box((x,s*.286,t),(.931,.533,.384),c,.027,rounds=2)
   side=s*.556
   for k in range(12):
    q=x+(k-5.5)*.069
    box((q,side,t),(.023,.026,.317),tint(c,.836),.004,rounds=1)
    box((q,s*.286,t+.191),(.027,.479,.013),tint(c,1.097),.003,rounds=1)
   for u in [-1,1]:
    box((x,side,t+.176*u),(.911,.026,.024),tint(c,1.172),.004,rounds=1)
    box((x+.439*u,side,t),(.032,.026,.378),tint(c,1.124),.004,rounds=1)
    box((x+.482,s*.286+.102*u,t),(.024,.014,.351),alloy,.003,kind='steel',rounds=1)
    box((x+.472,s*.286+.127*u,t),(.021,.235,.339),tint(c,.868),.005,rounds=1)
   box((x-.231,side+s*.022,t+.068),(.166,.039,.079),milk,.007,rounds=1)
   for a1 in range(3):
    box((x-.268+.031*a1,side+s*.044,t+.068),(.017,.013,.047),navy,0)
 o.variant=None
 part('吃水标尺','从龙骨下缘到水面的竖直距离称为吃水。模型把水线面的面积近似看成 500 平方米，便于定量比较。',(.697,-.826,z+.826),(0,-.522,.091),'914725','print')
 box((.465,-.812,z+.548),(.432,.031,1.09),navy,.014,kind='enamel')
 for u in [.042,1.051]:
  screw((.639,-.836,z+u),.227,FR)
 # With the scale on the sheltered parallel side, all ticks remain on the hull.
 for j in range(21):
  h=z+j*.25*D
  box((.533,-.841,h),(.171 if j%4==0 else .083,.031,.012),ivory,.003,rounds=1)
  if j and not j%4:stamp((.373,-.852,h),str(j//4),.093,'fffcef',0,bold=.077)
 cyl((-.216,-.796,z+.931),.161,.046,navy,Y,30,.009,kind='enamel')
 ring((-.216,-.838,z+.931),.119,.014,ivory,31,7,FR)
 bar((-.429,-.84,z+.931),(-.014,-.84,z+.931),.011,ivory,7)
 part('驾驶台','驾驶台随船体一起改变高度。观察驾驶台与固定水位尺之间的相对位置，更容易发现海水和淡水中的吃水差。',(-1.962,-.351,top+.893),(-.441,.326,.687),navy,'porcelain',minor=True)
 for i,(h,w,d,t,c)in enumerate([(.186,.847,1.152,.371,ivory),(.392,.937,1.241,.051,petrol),(.60,.811,1.042,.396,milk),(.821,1.021,1.342,.127,navy),(.952,.933,1.227,.217,'195373'),(1.112,1.021,1.336,.106,ivory)]):
  box((-1.989,0,top+h),(w,d,t),c,.028)
 for s in [-1,1]:
  for j in range(3):
   for h,b in [(.196,.584),(.585,.526)]:box((-2.219+.235*j,s*b,top+h),(.163,.026,.124),petrol,.017)
  for j in range(5):box((-2.346+.18*j,s*.627,top+.952),(.028,.016,.223),ivory,.003)
  for j in range(7):box((-1.523,s*(.062+j*.085),top+.952),(.028,.024,.219),alloy,.003)
  ring((-1.689,.601*s,top+.352),.084,.027,'df5223',26,8,FR)
  box((-2.157,.47*s,top+1.231),(.211,.217,.163),mark,.023,kind='steel')
 for j in range(2):
  h=top+1.172
  cyl((-2.241,-.165+j*.301,h+.161),.117,.391,verm,n=24,b=.014)
  cyl((-2.241,-.165+j*.301,h+.326),.124,.099,black,n=24,b=.01)
 bar((-1.776,0,top+1.157),(-1.776,0,top+1.866),.026,alloy,14,'steel')
 bar((-1.776,-.421,top+1.681),(-1.776,.421,top+1.681),.022,ivory,13)
 for s in [-1,1]:bead((-1.776,.388*s,top+1.708),.047,red if s<0 else teal)
 cyl((-1.776,0,top+1.77),.117,.059,silver,n=26)
 part('水体','同一艘船载重不变，驶入密度更大的水域时，只需排开更小体积的水就能维持漂浮，船身略微上浮。',(2.874,-1.237,zW-.413),(.273,.112,-.45),'086e91','resin')
 width=6.913
 # Moving ship and fixed water are separate rigid assemblies.
 box((0,0,zW-.738),(width,2.865,1.475),'449dce',.044,rounds=5)
 for j in [-1,1]:
  path=[(j*3.431,v,zW)for v in [-1.41,1.41]]
  bar(*path,.012,'8cdce8',9,kind='ice')
  bar((-3.437,1.421*j,zW),(3.437,1.421*j,zW),.013,'2cbbd8',9,kind='pearl')
  for i in range(39):
   a=rnd(-3.298,3.334);b=j*rnd(.878,1.369)
   brush([(a-.107,b+.018,zW+.008),(a,b,zW+.016),(a+.101,b+.018,zW+.008)],.01,'dbffff',6,'ice')
  for i in range(3):
   curve([(2.272-i*.054,j*(.581+.083*i),zW+.003),(2.722+i*.046,j*(.347+i*.089),zW+.022),(3.021+.098*i,j*.091,zW+.014)],.012,'d4f9fb',7,steps=6,kind='ice')
 plate((.0,.0,zW-1.671),7.117,3.039,.186,navy,'b5d6dd')
 part('水位参照','水面保持不动，模型演示大面积水域中的货轮。这里的水位刻度只用于比较船体高度，吃水请读船上的标尺。',(-2.989,-.882,-.311),(-.266,0,0),petrol,'steel',minor=True)
 pos=V((-3.061,-.836,zW))
 cyl(pos-Z*.314,.082,2.344,mark,n=23)
 for j in range(10):cyl(pos+Z*(j*.115-.268),.087,.114,ivory if j%2==0 else verm,n=18,b=.006)
 cyl(pos+Z*.889,.112,.082,brass,n=26)
 ball(pos+Z*.952,.073,verm,15,10)
 o.study('排水量 漂浮条件 阿基米德原理 载重 船舶吃水','同一艘货轮从河水驶入密度更大的海水，载重不变，吃水怎样变化？','漂浮时 ρ水gV排 = mg，等截面近似下吃水 h ≈ V排 / S',['吃水变浅','吃水加深','吃水始终相同'],'载重不变，船重和浮力不变。水的密度变大，所需排水体积减小，所以船身稍微上浮。空船按 1 000 t 计，水线面面积近似为 500 m²，g 取 10 N/kg。',
 controls=[knob('cargo','货物组数',0,6,3,'组'),pick('water','水域',['淡水 · 1000 kg/m³','海水 · 1025 kg/m³','高盐水 · 1200 kg/m³'])],
 steps=['将货物卸空，读出空船质量和吃水。','逐组装载，比较水面在船侧标尺上的位置。','让满载船驶入不同水域，比较浮力和排水体积。'],
 presets=[['空船',dict(cargo=0,part=2)],['满载出海',dict(cargo=6,water=1,part=2)],['高盐水',dict(cargo=6,water=2,part=4)]],layers=False,first=1,hint='点货舱装货 · 竖直拖动船体加载 · 点水面切换水域')
 o.export()

def gauge(x,y,z,r=.675,marks=5):
 # The gauge socket and stem stay with the metal body, not the live pointer.
 for a,b,d,c,t in [(-.084,.978,.273,navy,'enamel'),(.001,1,.12,alloy,'steel'),(.083,.982,.093,black,'rubber'),(.122,.913,.072,'e9f2ed','porcelain')]:
  cyl((x,y-a,z),r*b,d,c,FR,56,.021,kind=t)
 ring((x,y-.141,z),.936*r,.026*r,silver,68,9,FR,'steel')
 for i in range(marks*10+1):
  a=(218.-256*i/(marks*10))*pi/180
  h=r*(.136 if i%10==0 else .096 if i%5==0 else .052)
  box((x+(.876*r-h/2)*cos(a),y-.161,z+(.876*r-h/2)*sin(a)),(h,.011,.026*r if i%5==0 else .014*r),verm if i>=marks*9 else ink,0,rot(y=-a),kind='print')
 for j in [-1,1]:screw((x+.448*r*j,y-.168,z-.564*r),.351,FR)
def hand(x,y,z,r=.675):
 pointer((x-.217*r,y-.2,z),(x+.758*r,y-.2,z),verm,.058*r)
 cyl((x,y-.206,z),.118*r,.061,ink,FR,25,b=.011)
 screw((x,y-.242,z),r*.59,FR)
def bellVacuum():
 o=panel('bellVacuum','真空罩 · 声音的传播','声学','初中',(.243,.267,1),1.035)
 x=-1.572;z=-1.792
 part('电铃','电磁铁带动小锤撞击金属铃盖。抽去罩内空气后，小锤仍然可以振动，声音却很难传到罩外。',(x-.264,-.752,.653),(-.389,-.671,.023),'a35a23','gold')
 a=V((x,-.18,.436))
 lathe(a,[(.768,-.141),(.779,-.161),(.847,-.156),(.864,-.111),(.861,-.079),(.776,.067),(.714,.124),(.571,.195),(.325,.244),(.218,.243),(.156,.281),(.082,.283),(.085,.196),(.229,.18),(.514,.132),(.681,.047),(.771,-.093),(.768,-.141)],lambda u,v:mix('a95016','ffbe4a',.61+.32*sin(tau*u+v*.41)),81,FR,'gold')
 ring(a-FR*.121,.853,.031,'ffcb74',72,9,FR,'gold')
 for t,r in [(.196,.565),(.22,.455),(.232,.365)]:ring(a+FR*t,r,.006,'d99034',66,6,FR,'gold')
 bushing(a+FR*.266,.141,.114,FR)
 for k in range(20):
  h=k*tau/20
  cyl(a+V((.621*sin(h),-.182,.621*cos(h))),.019,.023,'945024',FR,n=9,b=0,kind='steel')
 part('小锤','点一下小锤，观察它敲击铃盖。试听只模拟经罩内空气传播的部分，忽略底座等固体传声。',(x-.706,-.233,-.365),(-.412,-.611,-.312),navy,'steel',minor=True)
 pt=(x-.125,-.216,-1.033);ball0=(x-.712,-.216,-.421)
 bar(pt,ball0,.037,mark,19)
 ball(ball0,.151,navy,27,16,kind='enamel')
 ring(ball0,.149,.014,silver,29,7,FR,kind='steel')
 bushing(V(pt),.104,.096)
 part('玻璃钟罩','玻璃罩和橡胶垫形成密封空间。接通抽气装置，减少罩内空气。真实条件下，罩壁和底座仍可能传声。',(x-.873,-.731,1.38),(-.089,0,.801),'036684','ice')
 profileJ=[(1.266,-1.516),(1.304,-1.466),(1.305,-1.418),(1.231,-1.356),(1.231,.932),(1.223,1.082),(1.19,1.218),(1.144,1.311),(1.046,1.429),(.891,1.534),(.709,1.604),(.466,1.674),(.197,1.69),(.146,1.749),(.146,1.912),(.0,1.931)]
 lathe((x,0,0),profileJ,glass,73,Z,kind='ice')
 for h,r,b,c in [(-1.464,1.298,.02,silver),(-1.406,1.276,.013,ivory),(1.761,.163,.026,alloy),(1.889,.178,.019,petrol)]:
  ring((x,0,h),r,b,c,59,8,kind='steel')
 cyl((x,0,1.733),.164,.133,mark,n=31,kind='steel')
 ball((x,0,1.919),(.243,.249,.16),'599bab',29,14,kind='enamel')
 for h,w in [(-1.309,.009),(-.78,.013)]:
  pts=[]
  for r,k in profileJ[3:-3]:pts.append((x+(r+.013)*cos(h),(r+.013)*sin(h),k))
  brush(pts,w,'e8fbff',8,'pearl')
 for h in [-3.016,-.185]:
  brush([(x+(r+.006)*cos(h),(r+.006)*sin(h),k) for r,k in profileJ[2:14]],.011,'7dabb9',7,'pearl')
 for i,a0 in enumerate([-.112,-2.601,-2.497]):
  brush([(x+(r+.007)*cos(a0),(r+.007)*sin(a0),k) for r,k in profileJ[3:13]],.021 if i!=2 else .009,'c7e7f0',7,'pearl')
 part('抽气活塞','竖直拖动活塞改变罩内气压。按下「抽气」时，小锤继续敲击，试听声逐渐减弱。气压数值为理想化示意。',(2.375,-.056,1.678),(.364,0,.526),'9b5018','enamel')
 u=2.359
 cyl((u,0,.793),.068,1.73,silver,n=32,b=.009,kind='steel')
 for h,r,d,c,t in [(1.474,.107,.121,brass,'gold'),(1.551,.152,.123,mark,'steel'),(1.699,.155,.257,teal,'enamel')]:
  cyl((u,0,h),r,d,c,n=32,b=.014,kind=t)
 cyl((u,0,1.69),.112,1.184,teal,X,27,.021,kind='enamel')
 for j in [-1,1]:
  grooved((u+j*.423,0,1.691),X,.147,.51,ink,26)
  cyl((u+j*.703,0,1.691),.134,.061,brass,X,25,.011,kind='gold')
  cyl((u+j*.211,0,1.691),.157,.044,silver,X,25,.009,kind='steel')
 part('气压表','密闭罩内的气压以千帕显示。图中把初始大气压取为 100 kPa，零点表示理想真空。',(.946,-.334,.891),(.187,-.485,.247),'ad3223','gold')
 gauge(.91,-.15,.335,.674)
 for j in range(6):
  a=radians(218-256*j/5)
  stamp((.91+.397*cos(a),-.328,.335+.397*sin(a)),str(20*j),.079,navy)
 for j in [-1,1]:box((.91+j*.091,-.337,.128),(.136,.012,.031),petrol,.009)
 part('表针','压力表示数越小，罩内空气越少。真空不能传播机械波，电铃仍有振动。',(.91,-.363,.335),(.19,-.604,.244),red,'enamel',minor=True)
 hand(.91,-.15,.335)
 part('抽气通道','通过这条通道改变钟罩内的空气量。可比较不同气压下的试听，用理想真空作极限推理。',(1.644,-.406,-1.231),(.368,0,-.239),navy,'rubber',minor=True)
 curve([(x+.86,-.763,-1.563),(.003,-.918,-1.532),(.449,-.776,-1.399),(.817,-.184,-1.237),(.931,-.179,-1.232),(1.45,-.179,-1.234),(2.069,-.119,-1.225)],.064,ink,14,steps=5)
 bar((.91,-.15,-1.437),(.91,-.15,-.187),.084,brass,18,'gold')
 for t in [-1.208,-.879,-.377]:
  cyl((.91,-.15,t),.126,.081,mark,n=23,kind='steel')
 cyl((.909,-.179,-1.232),.126,.319,brass,X,24,.009,kind='gold')
 for s in [-1,1]:
  cyl((.911+s*.177,-.179,-1.234),.095,.111,brass,X,22,.009,kind='gold')
 part('减振底座','用软垫减少固体传声。模型忽略残余空气、固体传声和环境噪声，试听音量只反映变化趋势。',(x,-1.38,-1.615),(0,.221,-.182),navy,'enamel',minor=True)
 plinth(6.473,2.949,z)
 for h,r,d,c,k in [(-1.679,1.379,.107,navy,'enamel'),(-1.619,1.396,.05,silver,'steel'),(-1.576,1.342,.067,ink,'rubber'),(-1.508,1.333,.062,petrol,'rubber')]:
  cyl((x,0,h),r,d,c,n=61,b=.018,kind=k)
 for i in range(6):
  a=i*tau/6;screw((x+1.049*cos(a),1.049*sin(a),-1.466),.518)
 box((x,.271,-.48),(.461,.161,1.861),mark,.078,kind='steel',rounds=5)
 cyl((x,.088,.443),.086,.805,navy,Y,n=32,kind='steel')
 box((x,.053,-1.401),(1.335,.852,.156),ink,.043,kind='rubber')
 for j in [-1,1]:
  t=x+j*.244
  cyl((t,0,-1.059),.16,.501,copper,n=26,kind='gold')
  for i in range(12):ring((t,0,-1.252+.032*i),.168,.019,'cd5522',23,6,kind='gold')
  for i in [-1,1]:cyl((t,0,-1.064+i*.238),.202,.062,ink,n=24)
  curve([(t,-.107,-1.244),(t+j*.17,-.334,-1.266),(t+j*.219,-.41,-1.434)],.021,'c12c1e' if j>0 else ink,8,6,kind='rubber')
 pedestal(u,0,-1.742,.692,1.077)
 cyl((u,0,-.465),.364,2.141,'bb6a26',n=52,b=.042,kind='gold')
 for h in [-1.279,-1.127,.265,.431]:
  cyl((u,0,h),.399,.072,navy,n=43,b=.016)
  ring((u,0,h+.039),.373,.018,brass,42,8,kind='gold')
 for j in range(22):
  a=j*tau/22
  bar((u+.366*cos(a),.366*sin(a),-1.075),(u+.366*cos(a),.366*sin(a),.203),.011,'fdc668',8,'gold')
 for h,r,d,c in [(.596,.363,.126,silver),(.684,.259,.148,navy),(.759,.218,.051,brass)]:
  cyl((u,0,h),r,d,c,n=43,kind='steel')
 o.study('电铃 真空不能传声 声的传播条件 抽气实验 推理法','理想真空中电铃仍在振动，忽略固体传声，罩外能否听见？','声音的传播需要介质，真空不能传声。',['听不见','声音更响','频率变成零'],'声源可以振动，但机械波需要介质传播。玻璃罩内气体越稀薄，靠罩内空气向外传出的声音越弱。音量是趋势示意。',
 steps=['点一下电铃或「敲铃试听」。','启动抽气，观察表针、小锤和声音的变化。','将气压设为零，讨论声源振动与声音传播的不同条件。'],
 controls=[knob('air','罩内气压',0,100,80,'kPa')],presets=[['接近常压',dict(air=100,part=4)],['稀薄空气',dict(air=15,part=1)],['理想真空',dict(air=0,part=0)]],layers=False,first=0,hint='点电铃试听 · 竖直拖活塞 · 转动表针调气压')
 o.export()

def newtonCradle():
 o=panel('newtonCradle','牛顿摆 · 动量与能量','力学','高中',(.233,.295,1),1.05)
 H=1.518;L=2.581;R=.326;z=-1.751
 labels=['左端钢球','第二颗钢球','中央钢球','第四颗钢球','右端钢球']
 notes=['向左拖起钢球。按下「释放」后，摆球下落，重力势能转化为动能。','把同时拉起的球数换成两颗。两球在同一高度同步释放，总动量和总动能都是单球的两倍。','理想情况下，中间各球接触时传递冲量。碰撞的短时间内，可近似忽略水平方向的外力冲量。','两颗一起撞来时，右侧的两颗以近似相同的速度离开。对照一颗球的情况观察。','碰撞后右端钢球摆起。小球等质量，碰撞近似弹性，峰值高度与左侧释放高度接近。']
 for j in range(5):
  x=(j-2)*2*R
  part(labels[j],notes[j],(x,-.163,H-L),((j-2)*.428,0,.116*j),['165a94',petrol,navy,petrol,'a25e22'][j],'steel',minor=j in [1,3])
  c=V((x,0,H-L))
  # Real hemispherical polish bands and smooth contact geometry, with the
  # thread pair converging towards each ball's centre.
  def steel(u,v):
   gleam=.53+.337*cos((v-.061)*tau*2)+.058*cos(u*tau*3)+.062*sin(v*tau*6)
   return mix('58738b','e4f1fc',unit(gleam))
  ball(c,R,steel,56,38,kind='steel')
  ring(c-Z*.013,.3251,.0034,'acc0c8',52,5,kind='steel')
  cyl(c+Z*.334,.065,.064,brass,n=22,b=.009,kind='gold')
  ring(c+Z*.396,.042,.009,mark,21,7,FR,'steel')
  for s in [-1,1]:
   a=V((x,.826*s,H))
   bar(c+Z*.392,a,.0098,ink,9,'rubber')
   bar(c+Z*.392,(x,.023*s,H-L+.456),.014,brass,9,'gold')
   ring(a,.036,.01,mark,20,6,FR,'steel')
 part('等长悬线','各球质量相同，球心都在同一高度。每球两根悬线组成三角形，使摆动基本限制在同一个竖直平面内。',(-.654,-.838,H+.004),(0,0,.432),navy,'steel')
 for s in [-1,1]:
  y=.826*s
  cyl((0,y,H+.101),.061,6.834,alloy,X,27,.01,kind='steel')
  for j in range(5):
   x=(j-2)*2*R
   cyl((x,y,H+.101),.102,.149,brass,X,29,.011,kind='gold')
   for dx in [-.066,.066]:ring((x+dx,y,H+.101),.092,.011,navy,22,6,X,'steel')
   screw((x,y,H+.195),.417)
   cyl((x,y,H+.041),.036,.099,brass,n=15,kind='gold')
  for j in [-1,1]:
   x=3.29*j
   cyl((x,y,H+.091),.105,.197,brass,n=28,b=.022,kind='gold')
   cyl((x+j*.101,y,H+.104),.092,.087,navy,X,n=21,kind='enamel')
   screw((x+.142*j,y,H+.104),.506,X*j)
   cyl((x,y,-.033),.067,3.157,silver,n=24,kind='steel')
   bar((x+.032,y-.048,-1.44),(x+.032,y-.048,H-.061),.012,ivory,7,'porcelain')
   for h in [-1.406,H-.031]:
    cyl((x,y,h),.089,.104,petrol,n=23,b=.018,kind='enamel')
    ring((x,y,h+.051),.084,.009,brass,22,7,kind='gold')
 part('水平底座','模型固定摆长 0.25 m，单球质量 100 g，g 取 9.8 m/s²。摩擦、声音和变形损耗忽略，展示理想的等质量弹性碰撞。',(1.676,-1.233,-1.884),(0,0,-.52),'784825','wood',minor=True)
 plate((0,0,z-.23),7.422,2.567,.219,navy,'9f663e')
 box((0,0,z-.019),(7.393,2.548,.144),'834122',.064,rounds=6)
 box((0,0,z+.033),(7.254,2.422,.077),'b1612a',.03,rounds=5)
 def grain(u,v):
  a=v+.028*sin(tau*u)+.019*cos(v*5+u*4)
  k=.385+.141*sin(44*a)+.19*cos(203*a)+.146*sin(316*a+sin(55*v))
  return mix('84401d','e6a662',unit(k))
 grid(33,83,lambda u,v:(7.177*(u-.5),2.335*(v-.5),z+.073),grain,loop=False,kind='wood')
 for s in [-1,1]:
  box((0,s*1.116,z+.077),(7.002,.024,.018),brass,.007,kind='gold')
  for j in [-1,1]:pedestal(3.29*j,.826*s,z+.073,.211,.64)
 box((0,-1.273,z-.031),(1.453,.046,.137),brass,.011,kind='gold')
 box((0,-1.302,z-.031),(1.194,.025,.083),ink,.003,kind='enamel')
 for j in range(5):cyl(((j-2)*.13,-1.321,z-.031),.029,.018,brass,FR,n=17,kind='gold')
 for i in [-1,1]:screw((i*.659,-1.301,z-.031),.377,FR)
 o.study('碰撞 机械能守恒 牛顿摆 冲量 动量守恒 非线性摆','两颗等质量钢球同时释放，理想情况下另一端会有几颗以相近速度摆出？','释放高度 h = L(1 − cosθ)，最低点速率 v = √(2gh)',['两颗','一颗，速度加倍','三颗，速度不变'],'等质量、近弹性的一维碰撞中总动量和总动能都要近似守恒。一颗以双倍速度摆出会使动能超出原来的值。动画为理想分段示意，实际会逐渐衰减。',
 steps=['拖起左端钢球，单击「释放」看它到达最低点。','改用两颗球，比较右侧摆出的数量和高度。','拖动相位到碰撞前后，比较钢球的能量与速率。'],
 controls=[pick('balls','拉起球数',['1 颗','2 颗']),knob('swing','释放角度',5,34,28,'°'),knob('phase','摆动相位',0,360,0,'°')],
 presets=[['双球齐发',dict(balls=1,part=1)],['到达最低点',dict(phase=90,part=2)],['另一端摆起',dict(phase=180,part=4)]],layers=False,first=0,hint='横拖钢球调起摆角 · 选择一颗或两颗 · 点释放')
 o.export()

def forkSympathy():
 o=panel('forkSympathy','音叉共振 · 隔空传振','声学','初中',(.247,.227,1),1.043)
 H=.018
 def fork(x):
  # A cold-formed U shaped strip, machined edge and matte inner facets.
  for i in range(36):
   a=pi*i/36;b=pi*(i+1)/36
   for y in [-.084,.084]:
    pts=[(x+cos(v)*r,y,H-sin(v)*r)for v,r in [(a,.315),(a,.477),(b,.477),(b,.315)]]
    geo(pts,[(0,1,2,3)],'a1b6c2',False,y>0,kind='steel')
  for r,c in [(.315,'a3b3bd'),(.477,'bacdd7')]:
   strip=[(r*cos(i*pi/36)+x,-.079,H-r*sin(i*pi/36))for i in range(37)]
   grid(36,1,lambda u,v:(x+r*cos(pi*u),v*.168-.084,H-r*sin(pi*u)),c,loop=False,kind='steel')
   for y in [-.078,.078]:pipe([(q[0],y,q[2])for q in strip],.009,silver,6,kind='steel')
  for s in [-1,1]:
   t=x+s*.396
   box((t,0,.898),(.162,.168,1.816),'a9c1d0',.019,rounds=3,kind='steel')
   box((t-.063,0,1.388),(.011,.168,.794),'e0edf3',.003,kind='steel')
   for h in [1.626,1.681]:box((t,-.085,h),(.141,.007,.017),mark,0,kind='print')
  cyl((x,0,-.591),.085,.41,mark,n=26,b=.01,kind='steel')
  for h,r,t,c in [(-.746,.182,.079,navy),(-.682,.124,.078,brass),(-.645,.101,.019,navy)]:
   cyl((x,0,h),r,t,c,n=31,b=.012,kind='steel')
 A=-1.417;B=1.047
 part('发声音叉','左叉被敲击后振动，周围空气随之振动。此处试听为单一频率，动画用慢动作表现振幅变化。',(A+.396,-.087,1.312),(-.288,0,.291),'185b94','steel')
 fork(A)
 part('接收音叉','两叉隔开，左叉振动使右叉受到周期性的驱动。频率接近右叉的固有频率时，右叉振幅显著增加。',(B+.396,-.084,.337),(.266,0,.227),'087656','steel')
 fork(B)
 part('调谐游码','沿叉股上下移动配重，比较不同固有频率下的响应。游码移向末端，右叉固有频率降低。刻度是简化的定性示意。',(B-.396,-.174,.626),(.093,-.406,.371),'a85e17','gold')
 for j in [-1,1]:
  x=B+.396*j
  box((x,0,.626),(.26,.263,.209),'df9a37',.037,rounds=4)
  for k in [-1,1]:box((x,0,.626+.077*k),(.263,.269,.016),navy,.006,kind='enamel')
  cyl((x,-.137,.626),.061,.067,brass,FR,23,.013)
  screw((x,-.174,.626),.622,FR)
 part('轻质小球','用小球把右叉微小的振动变成容易观察的位移。右叉振幅越大，小球被弹开的幅度越明显。',(1.636,-.04,1.26),(.358,0,0),red,'enamel')
 bar((1.635,0,2.173),(1.635,0,1.264),.009,ink,9,'rubber')
 ball((1.635,0,1.26),.113,'e75427',29,18)
 cyl((1.635,0,1.37),.037,.064,brass,n=18)
 part('橡皮锤','点击锤头敲击左侧音叉。可以把起始振幅调小，在相同敲击条件下逐次改变右叉频率。',(-2.195,-.114,1.328),(-.436,0,.097),navy,'wood',minor=True)
 p=V((-2.179,-.121,1.331));d=V((-.461,0,-1)).normalized()
 cyl(p+d*.963,.054,1.94,'c47f38',d,23,.013,kind='wood')
 grooved(p+1.732*d,d,.097,.659,petrol,26)
 ball(p,.233,'22445d',25,16,kind='rubber')
 ring(p,.232,.013,amber,28,8,d,'enamel')
 part('共鸣箱','木箱靠近的一端开口，内部空气能加强特定频率附近的声响。两只箱子在桌面上分开摆放。',(-1.079,-.556,-1.19),(0,0,-.498),'825124','wood',minor=True)
 for i,x in enumerate([A,B]):
  s=1 if i==0 else -1
  for j in [-1,1]:
   z=-1.232+j*.385
   box((x,0,z),(2.008,1.253,.115),'d59142',.026)
   box((x,j*.561,-1.23),(2.002,.124,.734),'ae6831',.019)
   for k in [-1,1]:
    cyl((x+.786*j,k*.455,-1.736),.102,.123,black,n=22,b=.026,kind='rubber')
   for k in [0,1,2,3]:
    brush([(x-.879,-.628,z-.036+k*.021),(x-.171,-.63,z-.043+k*.024),(x+.721,-.632,z-.025+k*.026)],.007,'b36a30',6)
  def grain(u,v):
   r=sin(tau*u*3+v*tau)*.036+v+u*.088
   return mix('944221','e5a051',unit(.52+.28*sin(r*29)+.137*cos(r*184)))
  grid(34,43,lambda u,v:(x+1.962*(u-.5),-.627,-1.522+.588*v),grain,loop=False)
  for a in [-1,1]:
   for b in [-1,1]:
    box((x+a*.924,-.632,-1.228+b*.325),(.141,.048,.156),brass,.018,kind='gold')
    screw((x+a*.923,-.653,-1.225+b*.334),.363,FR)
  box((x-s*.963,0,-1.237),(.078,1.126,.721),'9b5128',.012)
  box((x,-.641,-1.23),(.812,.043,.317),brass,.028,kind='gold')
  box((x,-.664,-1.23),(.744,.024,.256),navy,.015,kind='enamel')
  if not i:stamp((x,-.683,-1.23),'440',.155,ivory)
  else:
   for j in range(5):box((x+(j-2)*.091,-.683,-1.229),(.028,.011,.066+.076*cos(j*pi*.5)**2),ivory,0,kind='print')
  for u in [-1,1]:screw((x+.318*u,-.679,-1.227),.263,FR)
 pedestal(2.393,.03,-1.79,.381,.94)
 bar((2.393,.03,-1.621),(2.393,.03,2.267),.043,alloy,16,'steel')
 holder(2.393,.03,2.173,(1.546,0,2.173),teal,.029)
 o.study('声音 共鸣 振动 能量传递 振幅 受迫振动','隔开的两只音叉，左叉发声，哪种情况更容易让右叉产生较大振动？','驱动频率越接近固有频率，受迫振动的振幅通常越大。',['两叉频率接近','频率相差越大越好','只由两个共鸣箱的颜色决定'],'左叉通过空气把能量传给右叉。共振时接收端的振动更明显。模型用小球偏转表示响应强弱，数值为定性示意。',
 controls=[knob('freq','右叉固有频率',400,450,440,'Hz',2),knob('strike','敲击强度',10,100,82,'%')],
 steps=['使两只音叉同频，点击锤头。','比较两叉振动与小球运动的先后。','上移游码，保持敲击强度，判断小球偏转变化。'],presets=[['同频共鸣',dict(freq=440,part=3)],['明显失谐',dict(freq=400,part=2)]],hint='点锤头敲击 · 拖游码调频 · 慢动作示意',first=2,layers=False)
 o.export()

def screwGauge():
 o=panel('screwGauge','螺旋测微器 · 两尺合读','力学','高中',(.027,.036,1),1.016)
 z=.591;zero=-.174;origin=-2.828
 part('尺架与测砧','C 形尺架一端是固定测砧，另一端是可移动的测微螺杆。模型以 0.01 mm 为一格，演示整格读数。',(origin-.204,-.127,z),(-.296,0,-.206),navy,'enamel')
 x0=-3.342;x1=-.708
 for x in [x0,x1]:
  cyl((x,0,z),.34,.624,navy,X,43,.047)
  for j in [-1,1]:ring((x+.253*j,0,z),.334,.016,brass,42,7,X,'gold')
  box((x,0,z-.359),(.416,.462,.735),navy,.153,rounds=5)
 cyl((origin-.166,0,z),.146,.332,alloy,X,39,.007,kind='steel')
 cyl((origin-.026,0,z),.148,.054,mark,X,35,.011,kind='steel')
 # Cast horseshoe with an insulated handhold, its outline made from an
 # extruded section and several inset, bevelled loops.
 mid=(x0+x1)*.5
 def bow(a,b,depth,center,colour,kind):
  xl,xr,h=1.317,1.377,1.476
  def pt(u,v):
   theta=u*pi;thick,height=[(-a+b,-depth), (a-b,-depth),(a,-depth+b),(a,depth-b),(a-b,depth),(-a+b,depth),(-a,depth-b),(-a,-depth+b),(-a+b,-depth)][round(v*8)]
   return mid+(xl+thick)*sgnp(cos(theta),.781),center+height,z-.556-(xr+thick)*sgnp(sin(theta),.827)
  grid(54,8,pt,colour,loop=False,kind=kind)
 bow(.219,.037,.21,0,'075476','enamel')
 bow(.116,.011,.024,-.198,'147099','enamel')
 box((mid,-.212,z-1.947),(1.641,.137,.536),ink,.066,rounds=5,kind='rubber')
 box((mid,-.284,z-1.949),(1.413,.034,.414),'223d53',.014,kind='rubber')
 for j in range(18):box((mid+(j-8.5)*.059,-.301,z-1.95),(.023,.009,.281),mark,.003,kind='rubber',rounds=1)
 for j in [-1,1]:screw((mid+.704*j,-.311,z-1.947),.553,FR)
 part('测微螺杆','微分筒每转一整圈，螺杆前进或后退 0.50 mm。拖动螺杆，观察它和右边微分筒边缘的同步位移。',(origin+.178,-.141,z+.009),(.179,-.305,.215),'254f72','steel')
 cyl((origin+1.277,0,z),.126,2.554,silver,X,44,.009)
 cyl((origin+.029,0,z),.146,.058,mark,X,40,.009)
 for i in range(7):ring((origin+2.12+.061*i,0,z),.132,.012,'688393',23,7,X)
 part('固定套筒','先读微分筒左边缘已经越过的毫米和半毫米刻度。主线以下的短线每格表示额外的 0.50 mm。',(.498,-.303,z+.023),(0,0,.626),'0d6588','steel')
 cyl((.576,0,z),.369,2.134,'d1dfe6',X,71,.022)
 for u,r,d,c in [(-.386,.381,.162,mark),(-.305,.389,.034,silver)]:
  cyl((u,0,z),r,d,c,X,45,.008)
 # Uniform helical pitch with separate rows at integer and half millimetres.
 bar((zero-.069,-.372,z),(zero+1.757,-.372,z),.008,black,9,'print')
 for j in range(21):
  x=zero+.086*j
  a=0 if j%2==0 else -.384;b=.414 if j%2==0 else -.057
  if j%10==0:b=.56
  pipe([(x,-.374*cos(t),z+.374*sin(t))for t in np.linspace(a,b,5)],.009 if j%10==0 else .006,black,7,kind='print')
  if j%10==0:stamp((x,-.331,z+.237),str(j//2),.122,navy,0,bold=.066)
 part('微分筒','周向分成 50 等份，每格为 0.50 ÷ 50 = 0.01 mm。沿固定套筒的基准线向右读出对齐的格数。',(zero+.842,-.566,z+.211),(.226,0,.382),'a55118','steel')
 # Keep only the visible edge register animated around X. The thin head is
 # tapered out to the knurled grip. Real engraved digits rotate with the rim.
 p=V((zero,0,z))
 lathe(p,[(.378,0),(.425,0),(.433,.023),(.559,.588),(.565,.622),(.567,1.074),(.535,1.106),(.389,1.107),(.383,.014),(.378,0)],'bfcfda',96,X,'steel')
 for t,h in [(.019,.428),(.606,.562),(.654,.561),(1.047,.566)]:ring(p+t*X,h,.008,mark,71,7,X,'steel')
 # Mapped onto the cylinder instead of decals on the viewport.
 for j in range(50):
  a=j*tau/50
  M0=rot(x=-a)
  def face(t):return p+M0@V((t,-(.437+.212*t),0))
  bar(face(.006),face(.269 if j%5==0 else .136),.009,verm if j==0 else navy,7,'print')
  if j%5==0:
   out=o.body('print');n0=len(out.v)
   stamp((zero+.414,-.53,z),str(j),.106,verm if j==0 else navy,0,bold=.062)
   for k in range(n0,len(out.v)):
    pw=V(out.v[k])-p;pw.y-=.212*(pw.x-.414)
    out.v[k]=p+M0@pw
 grooved(p+X*.838,X,.568,.355,'567184',64,width=.026,kind='steel')
 # Mid-body is painted, with one index stripe to make rotation perceptible.
 cyl(p+X*1.331,.53,.497,teal,X,64,.043,kind='enamel')
 for j in [-1,1]:
  ring(p+X*(1.307+j*.205),.528,.022,brass,48,8,X,'gold')
 bar((zero+1.203,-.528,z),(zero+1.429,-.528,z),.023,ivory,10,'print')
 part('棘轮','测量时最后用棘轮轻轻旋进，使接触力大致稳定。这里点棘轮可前进一格，竖直拖动可作细调。',(zero+1.852,-.247,z),(.54,0,.214),'345168','rubber')
 for a,r,d,c in [(1.571,.418,.19,alloy),(1.731,.35,.14,brass),(1.946,.321,.321,ink),(2.106,.244,.075,silver)]:
  cyl(p+X*a,r,d,c,X,49,.017,kind='steel')
 grooved(p+X*1.936,X,.341,.312,navy,39)
 screw(p+X*2.134,1.125,X)
 part('被测薄片','此处的金属片可变宽，帮助练习不同的读数。模型不设零误差，也没有继续细分半格以下的估读。',(origin+.104,-.209,z-.387),(0,-.517,-.58),'a9660f','gold',minor=True)
 # Unit length blank extends right from the fixed anvil.
 box((origin+.5,0,z-.369),(1.,.463,1.203),'dba044',.041,rounds=5)
 for i in range(16):box((origin+.5,-.232,z+.087-.065*i),(.842,.011,.013),brass,.004,rounds=1)
 part('锁紧装置','读数前可锁定螺杆。固定套筒和微分筒的读数相加，有零误差时还需对读数作修正。',(x1-.099,-.277,z-.374),(0,-.389,-.249),petrol,'steel',minor=True)
 bushing((x1,-.348,z+.009),.132,.118)
 beam((x1,-.4,z),(x1-.323,-.4,z-.339),.104,.063,brass,kind='gold')
 grooved((x1-.311,-.396,z-.333),FR,.094,.138,ink,18)
 part('读数放大镜','放大两条刻度相接的位置。看微分筒边缘已越过哪一条半毫米线，再看哪一格对着主线。这个读数窗只用来放大，不改变仪器示值。',(1.573,-.18,-.887),(0,0,0),petrol,'steel',minor=True)
 peep(1.067,0,-1.139,1.041)
 p0=V((1.067,0,-1.139));u=V((.962,0,-.275)).normalized()
 for r,t,l,c in [(.143,1.105,.211,brass),(.112,1.309,.271,alloy),(.171,1.772,.859,'704128'),(.177,1.49,.082,brass),(.167,2.178,.091,mark)]:
  cyl(p0+u*t,r,l,c,u,32,.018,kind='gold' if c==brass else 'wood')
 for j in range(3):ring(p0+u*(1.687+.081*j),.171,.009,'b77234',27,6,u,'wood')
 o.study('长度 精密测量 螺距 主尺 螺旋测微器 千分尺','固定套筒为 5.50 mm，微分筒第 22 格对准基准线，读数是多少？','读数 = 固定套筒读数 + 对齐格数 × 0.01 mm',['5.72 mm','5.22 mm','7.70 mm'],'50 个分度对应 0.50 mm，每一分度就是 0.01 mm，所以是 5.50 + 0.22 = 5.72 mm。模型以整分度演示，不计零误差。',
 steps=['横拖微分筒，找到左侧刚刚露出的半毫米刻度。','找到对准横线的微分筒格数。','点一次棘轮，看看从第 49 格跨到第 0 格时主尺怎样变化。'],
 controls=[knob('length','薄片厚度',0,10,5.72,'mm',.01)],
 presets=[['检查零点',dict(length=0,part=0)],['即将转满',dict(length=4.99,part=3)],['薄金属片',dict(length=.87,part=5)]],first=2,layers=False,hint='横拖微分筒粗调 · 竖直拖棘轮细调 · 点击棘轮加一格')
 o.export()

# PHYLABS
if __name__=='__main__':
 for f in [compoundScope, lunarScope, pressureJar, cargoShip, bellVacuum, newtonCradle, forkSympathy, screwGauge]:
  if active(f.__name__):f()
 publish('phy','PrecisionPhysics','models-')

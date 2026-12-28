"""Animated mathematical reconstructions for projection; authoring plane x,z with +y away."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from countingLab import *
def apparatus(key,title,grade='高中',view=(.163,.328,1),fit=1.062,group='几何',orbit=True):
 o=museum(key,title,grade,group,view,fit,orbit);o.info['curves']=True
 return o


def graphFrame(w=6.412,h=5.241,x=0,z=0,c='ecf2ed'):
 plateFace((x,.38,z),w,h,.153,naval,brass,c)
 baseFrame((x,.294,z-h*.5-.114),w-.151,1.237)
def measureArm(c,cap=brass):
 bar((0,0,0),(1,0,0),.037,c,13,'enamel')
 bar((0,-.032,0),(1,-.032,0),.008,tint(c,1.69),7,'resin')
 for u in [.055,.923]:
  cyl((u,0,0),.057,.041,cap,X,19,.011,kind='gold')
def hyperbolaTrack():
 o=apparatus('hyperbolaTrack','双曲线 · 两段距离的差','高中',(.071,.152,1),1.041,'解析几何')
 part('坐标基板','每小格为 0.25 个单位。两条虚线是渐近线 y = ±4x/3。曲线向远处延伸时会越来越接近渐近线。',(-2.604,.203,1.567),(0,0,0),naval,'enamel',minor=True)
 graphFrame(6.296,5.185,0,0,'d8edee')
 for k in range(-11,12):
  x=k*.25
  for t,(a,b) in enumerate([(X,Z),(Z,X)]):
   if k==0 or (t and abs(k)>9):continue
   c='6097ab' if k%4==0 else'9fc6c6'
   u=V((0,.16,0))+a*x;n=2.81 if t else 2.281
   bar(u-n*b,u+n*b,.0048,c,6,'print')
   bar(u-.046*b,u+.046*b,.009,ink,6,'print')
   if k%4==0:numeral(u-(.099 if t else .125)*b+FR*.057,str(k//4),.102,ink)
 for a in [X,Z]:
  n=2.81 if a==X else 2.281
  bar(-n*a+Y*.143,n*a+Y*.143,.011,ink,9,'enamel')
  cyl((n-.011)*a+Y*.143,.043,.167,ink,a,17,.004,r2=.001,kind='steel')
 for j in [-1,1]:dash((-1.682,.145,-2.243*j),(1.682,.145,2.243*j),27,.013,'607d9b')
 for s,name,c in [(-1,'左焦点',green),(1,'右焦点',orange)]:
  x=s*1.5
  part(name,'固定点 F'+('₁（−1.5，0）'if s<0 else'₂（1.5，0）')+'。两焦点间距为 3。动点到两焦点距离差的绝对值为 1.8。',(x,-.293,0),(0,0,0),c,'enamel')
  cyl((x,-.016,0),.123,.44,steel,FR,28,.021,kind='steel')
  disk((x,-.231,0),.148,.075,c)
  ring((x,-.278,0),.136,.011,brass,29,8,FR,'gold')
  screw((x,-.28,0),.58,FR,'gold')
  numeral((x,.042,-.256),'F'+str(1 if s<0 else 2),.143,c)
 part('双支轨道','轨道满足 x²/0.81 − y²/1.44 = 1。顶点横坐标为 ±0.9。换到左支后，两段长度的大小顺序互换。',(-1.587,.029,1.744),(0,0,0),azure,'enamel')
 def q(y,s,d=0,f=.065):return V((s*.9*sqrt(1+(y/1.2)**2)+d,f,y))
 for s in [-1,1]:
  for y in fr(-2.164,2.164,24):
   bar(q(y,s,-.091,.085),q(y,s,.091,.085),.027,bronze,7,'gold')
   if abs(y)<.026 or abs(y)>2.12:
    cyl(q(y,s,0,.109),.081,.188,brass,FR,23,.016,kind='gold')
  for t in [-1,1]:
   pipe([q(y,s,.045*t)for y in fr(-2.188,2.188,106)],.029,azure,11)
   pipe([q(y,s,.045*t,.04)for y in fr(-2.188,2.188,106)],.008,'90d6df',6,kind='porcelain')
 part('动点 P','拖动小车沿轨道行进。每一位置同时读取两条量杆的长度，比较长度差的绝对值。',(0,-.354,0),(0,0,0),ruby,'enamel')
 for r,h,y,c in [(.127,.39,-.105,steel),(.184,.061,-.261,navy),(.146,.073,-.308,ruby)]:
  disk((0,y,0),r,h,c)
 ring((0,-.352,0),.117,.014,brass,33,7,FR,'gold')
 ball((0,-.35,0),.057,'fff9e8',17,11,kind='porcelain')
 for s,c in [(-1,jade),(1,peach)]:
  part(('左'if s<0 else'右')+'量杆','这根伸缩杆连接'+('左'if s<0 else'右')+'焦点和动点。长度就是两个端点在坐标平面中的直线距离。',(.514,-.04,0),(0,0,0),c,'enamel',minor=True)
  measureArm(c)
 standard(o,'双曲线定义 两个焦点 渐近线 距离之差 解析几何','双曲线 x²/0.81 − y²/1.44 = 1 上的点到两焦点的距离差的绝对值是多少？','|PF₁ − PF₂| = 2a，其中 a = 0.9，b = 1.2，c = √(a²+b²) = 1.5。','1.8','3','2.4','定义中的常数是 2a，而焦距为 2c。这里 2a = 1.8。',['拖动小车，读两个距离。','切换到左支，观察哪个距离较大。','播放往返，核对差的绝对值。'],[menu('sideY','轨道分支',['右支','左支']),slider('yPos','动点纵坐标',-2.16,2.16,1.42,.01)],[['右顶点',dict(yPos=0)],['左支',dict(yPos=1.68,sideY=1)],['第三象限',dict(yPos=-1.6,sideY=1)]],'拖动车轮沿轨道走 · 点轨道切换分支 · 点量杆看长度',first=4)



def dandelinPair():
 o=apparatus('dandelinPair','丹德林双球 · 椭圆焦点','高中',(-.718,.491,1),1.045,'解析几何')
 k=.435;h=2.25;m=.845;H=6.69
 D=sqrt(1+m*m);s=k/sqrt(1+k*k)
 q=(1-(k*m)**2);a=h*k/q;b=a*sqrt(q);x0=a*m*k
 def path(t):
  x=x0+a*cos(t)
  return V((x,b*sin(t),h+m*x))
 def planePoint(x,y):return V((x,y,h+m*x))
 o.info['ellD']=[k,h,m,b,a,x0]
 part('圆锥母线','一个斜平面切过圆锥并截出闭合曲线。蓝、橙两只球都与锥面相切，也都和这个斜平面相切。',(-2.311,.63,5.609),(0,0,0),naval,'enamel',minor=True)
 def point(z,t):return V((z*k*cos(t),z*k*sin(t),z))
 grid(96,17,lambda u,v:point(.021+v*(H-.021),u*tau),lambda u,v:mix('62cada','79b9ed',v),True,kind='ice')
 for i in range(10):
  t=tau*i/10
  bar(point(.15,t),point(H,t),.009 if i%5 else .015,'5ba3b6',7,kind='steel')
  ball(point(H,t),.046,brass,11,7,kind='gold')
 ring((0,0,H),H*k,.047,naval,106,12,kind='enamel')
 ring((0,0,H+.016),H*k-.039,.017,brass,102,7,kind='gold')
 for z,rr,d,c,kind in [(-.261,1.112,.153,navy,'enamel'),(-.165,1.051,.058,brass,'gold'),(-.103,.973,.083,azure,'enamel'),(-.023,.342,.151,silver,'steel'),(.043,.141,.274,brass,'gold')]:
  cyl((0,0,z),rr,d,c,n=59,b=.021,kind=kind)
 part('斜截面','此处截痕是椭圆。拖动动点 P，比较两球在截面上的切点到 P 的距离和。',path(-.881),(0,0,0),green,'enamel')
 corners=[planePoint(x,y)for x,y in [(x0-a-.718,-b-.397),(x0+a+.718,-b-.397),(x0+a+.718,b+.397),(x0-a-.718,b+.397)]]
 face(corners,'77dec1')
 edge_loop(corners,.021,jade,None)
 pipe([path(tau*i/109)for i in range(109)],.041,brass,12,True,kind='gold')
 for j in [-1,1]:
  bar(planePoint(x0+j*(a+.611),0),planePoint(x0+j*.121,0),.013,'067061',7,kind='enamel')
 for z0,(name,c,col) in enumerate([('下切球',h/(1+D*s),'f38d21'),('上切球',h/(1-D*s),'16a1cf')]):
  r=c*s;za=c/(1+k*k);C=V((0,0,c))
  part(name,'球与锥面沿一条水平圆相切。圆上与 P 共母线的点、斜截面上的切点，引出的两条切线段长度相等。',C+V((-.729*r,-.685*r,0)),(0,0,0),col,'resin')
  ball(C,r,lambda u,v:mix(tint(col,.866),tint(col,1.458),.4+.4*v+.199*cos(u*14)),64,42,kind='resin')
  ring((0,0,za),k*za,.033,'e76d14'if not z0 else'0864ad',80,10,kind='enamel')
  for u in range(8):
   t=u*tau/8
   pipe([C+V((r*cos(v)*cos(t),r*cos(v)*sin(t),r*sin(v))) for v in fr(-1.55,1.55,52)],.008,tint(col,.72),6,kind='enamel')
  for value in [-.64,0,.656]:
   ring(C+Z*r*value,r*sqrt(1-value*value),.009,tint(col,.822),65,6,kind='enamel')
  F=C-V((-m,0,1))*((c-h)/D**2)
  o.info['ellD'].extend([F.x,F.z,za])
  dash(C,F,11,.014,naval)
  hub(C,.046,brass)
 for j,c in enumerate([peach,azure]):
  x,z,_=o.info['ellD'][6+j*3:9+j*3]
  p=V((x,0,z));axis=V((-m,0,1)).normalized()
  part(['焦点 F₁','焦点 F₂'][j],'球在截平面上留下唯一切点。两球各有一个这样的切点，恰好是椭圆的两个焦点。',p,(0,0,0),c,'resin',minor=True)
  ball(p,.096,c,21,14)
  ring(p,.117,.013,brass,29,6,axis,'gold')
 part('动点 P','P 到两个焦点的线段分别与一只球相切。把它们的长度转移到同一条母线上，总长不变。',path(-1.241),(0,0,0),ruby,'resin')
 ball(path(-1.241),.108,'ec3218',23,15)
 ring(path(-1.241),.108,.019,ivory,36,7,axis,'porcelain')
 for j,c in enumerate([peach,azure]):
  part(['切线 PF₁','切线 PF₂'][j],'从 P 向同一只球作切线，各切点与 P 的距离相等。因此这一段的长度等于 P 沿母线到同侧切圆的距离。',(.533,0,0),(0,0,0),c,'enamel',minor=True)
  measureArm(c)
 part('两切圆间的线段','母线与上下切圆相交得到两端点。两切圆的位置固定，所以这段母线长为定值，它恰好等于 PF₁ 与 PF₂ 之和。',(.233,0,0),(0,0,0),copper,'enamel',minor=True)
 measureArm('d7352e')
 standard(o,'圆锥曲线 斜截 锥面 丹德林双球 椭圆 切线长定理 焦点','两球分别与斜截面相切，切点是 F₁、F₂。动点 P 在截痕上移动时，哪个量不变？','PF₁ + PF₂ = 两切圆之间的母线段长 = 2a（a 为椭圆半长轴）。','PF₁ + PF₂','PF₁ − PF₂','PF₁ / PF₂','两段切线长可分别替换为 P 到上下切圆的母线段长，相加是固定长度。',['旋转圆锥，找出两切球和斜面。','调低两球的不透明度，查看两个焦点。','拖动 P，比对两段切线及母线长度。'],[slider('orbitD','动点参数',-180,180,-71,1,'°'),slider('shellD','切球不透明度',5,100,38,1,'%'),menu('coneD','锥面',['只留骨架','半透明'],1)],[['双球位置',dict(shellD=81,coneD=0,part=3)],['露出焦点',dict(shellD=9,coneD=0,part=5)],['接近长轴端点',dict(shellD=16,orbitD=6,part=6)]],'拖动 P 走椭圆 · 拖切球改透明度 · 点锥面切骨架',first=6)



def tangentWheels():
 o=apparatus('tangentWheels','两圆的位置与公切线','初中',(.086,.167,1),1.029,'平面几何',False)
 part('定位底盘','透过两枚不同半径的圆环读它们在同一平面上的投影。滑动小圆，比较圆心距与半径的和、差。',(2.693,.114,1.606),(0,0,0),naval,'enamel',minor=True)
 graphFrame(6.721,4.481,0,-.095,'e9eee5')
 for x in fr(-2.752,2.75,22):bar((x,.171,-1.899),(x,.171,1.827),.0046,'a3bbbe',6,'print')
 for z in fr(-1.75,1.75,14):bar((-3.061,.171,z),(3.061,.171,z),.0046,'a3bbbe',6,'print')
 for x in [-2.994,2.994]:screw((x,.147,.118),1.121,FR,'gold')
 box((.445,.138,0),(3.989,.096,.151),ink,.036)
 for s in [-1,1]:bar((-1.416,.068,.094*s),(2.39,.068,.094*s),.02,silver,10,'steel')
 for j,r in enumerate([1.5,1]):
  x=j*1.69-1.279;y=.008-j*.119;c=[azure,orange][j]
  part(['大圆','小圆'][j],['大圆半径 R = 3，圆心固定。小圆心距离大圆心不到 1 时，小圆完全在大圆内部。','小圆半径 r = 2，圆心沿滑轨移动。当圆心距恰好为 1 或 5 时，两圆只有一个公共点。'][j],(x+(-.8 if j==0 else .8)*r,y-.052,r*.6),(0,0,0),c,'enamel')
  p=V((x,y,0))
  ring(p,r,.051,c,109,14,FR,kind='resin')
  ring(p+FR*.043,r,.009,'fff3c9',106,7,FR,kind='gold')
  for i in range(36):
   a=i*pi/18
   def v(u):return p+V((sin(a)*u,-.016,cos(a)*u))
   bar(v(r-.049),v(r-(.167 if i%3==0 else .098)),.008,c,7,'print')
  a=V((-.601,0,-.799)if j==0 else(.601,0,-.799))
  link(p,p+a*r,.039,c)
  for h in range(1,3-j):ring(p+a*.5*h,.054,.012,brass,21,7,a,'gold')
  cyl(p,.127,.128,silver,FR,34,.017,kind='steel')
  disk(p+FR*.062,.094,.048,c)
  screw(p+FR*.083,.616,FR,'gold')
 part('圆心距','滑块上的箭头指示当前圆心距 d。d = R − r 时内切，d = R + r 时外切。两处的红色刻线便于定位。',(.712,-.049,-1.896),(0,0,0),green,'enamel')
 box((.463,.088,-1.901),(4.11,.135,.399),brass,.043,kind='gold')
 box((.463,.018,-1.901),(4.018,.064,.352),ivory,.019,kind='porcelain')
 for i in range(71):
  x=i*.05-1.279;c=ruby if i==10 or i==50 else ink
  box((x,-.02,-1.78),(.013,.017,.112 if i%10==0 else .065 if i%5==0 else .031),c,.004,kind='print')
  if i%10==0:numeral((x,-.029,-1.937),str(i//10),.193,c)
 piece(2,'enamel')
 facet([(.291,-1.571),(.531,-1.571),(.411,-1.751)],-.056,.091,jade)
 part('几何关系窗','两圆外离时有 4 条公切线，外切有 3 条，相交有 2 条，内切有 1 条，内含时没有。可点此窗核对。',(-2.381,-.164,-1.926),(0,0,0),navy,'enamel',minor=True)
 box((-2.331,.024,-1.901),(1.304,.201,.468),navy,.045,kind='enamel')
 box((-2.331,-.054,-1.901),(1.242,.112,.413),brass,.038,kind='gold')
 for i in range(4):
  o.variant=i;bar((0,0,0),(1,0,0),.018,'107863'if i<2 else'b54273',10,'resin')
 o.variant=None
 standard(o,'两圆位置关系 外离 外切 相交 内切 内含 公切线条数','大圆半径 3、小圆半径 2，圆心距为 1 时有几条公切线？','当 d > R+r、d = R+r、R−r < d < R+r、d = R−r、d < R−r 时，公切线数依次为 4、3、2、1、0。','1 条','3 条','2 条','圆心距等于两半径之差，两圆内切，只有过切点的一条公切线。',['拖小圆，从同心逐渐移到外离。','分别定位到 d = 1 和 d = 5。','点几何关系窗，观察两组公切线合并。'],[slider('gapX','圆心距 d',0,7,3.4,.1),menu('edgeX','公切线',['隐藏','显示'],1)],[['外离',dict(gapX=6.2)],['外切',dict(gapX=5)],['内切',dict(gapX=1)],['同心',dict(gapX=0)]],'左右拖动小圆或标尺 · 点左下角窗口切换公切线',first=2)



def racingCurves():
 o=apparatus('racingCurves','直线与摆线 · 谁先到底','高中',(.304,.439,1),1.074,'曲线与运动')
 S=1.579;D=pi*S*.5
 part('双轨支架','起终点的水平距离均为 π 米，高差都为 2 米。两条轨道前后错开便于观察。滑珠视作无摩擦质点，重力加速度取 9.8 m/s²。',(-2.887,-.781,-.215),(0,0,0),navy,'enamel',minor=True)
 baseFrame((0,.141,-2.196),6.535,2.478)
 plate((0,.147,-2.017),6.284,2.209,.096,'1c6577')
 for s in [-1,1]:
  x=s*(D+.369);z=-S*s
  for k in [-1,1]:
   y=k*.712
   bar((x,y,-1.958),(x,y,z+.126),.086,navy,22,'enamel')
   for w in [-1.893,z-.112,z+.105]:
    cyl((x,y,w),.129,.113,brass,n=23,b=.022,kind='gold')
   if s<0:
    link((x,y,.457),(x+.982,y,-1.863),.047,steel,None,'steel')
    for i in range(21):
     box((x-.059,y-.089,-S+2*S*i/20),(.096 if i%5==0 else .059,.031,.018),ivory,.005,kind='print')
  link((x,-.716,z),(x,.716,z),.073,steel)
  for y in [-.389,.389]:
   elbow=(s*D,y,z)
   bar((x,y,z),elbow,.05,brass,16,'gold')
   ball(elbow,.092,naval,18,12,kind='enamel')
 for j,name in enumerate(['直线轨','摆线轨']):
  y=.389-.778*j;c=[azure,orange][j]
  def q(u):
   if j:
    t=u*pi
    return V((S*(t-sin(t))-D,y,S*cos(t)))
   return V(((2*u-1)*D,y,(1-2*u)*S))
  def norm(t):return (q(t+.0001)-q(t-.0001)).normalized().cross(Y)
  part(name,['从 A 到 B 的线段最短。沿直线的重力分力保持不变，珠子沿坡做匀加速运动。','半拱摆线先陡后缓。质点先较快下降，及早取得较大速度。此处长度为 4 米，比直线路径更长。'][j],q(.361 if not j else .71),(0,0,0),c,'enamel')
  pipe([q(t)for t in fr(0,1,136)],.056,c,13,kind='enamel')
  for h in [-1,1]:pipe([q(t)-norm(t)*.037+Y*.044*h for t in fr(0,1,127)],.017,silver,8,kind='steel')
  for t in fr(.083,.919,12):
   if j and t<.15:continue
   cyl(q(t),.064,.029,brass,norm(t).cross(Y),19,.005,kind='gold')
  for t in [.18,.57,.841]:
   p=q(t)
   link(p,p-Z*(p.z+1.873)-Y*(.141*(-1)**j),.022,'678a9d',None,'steel')
   ring((p.x,p.y-.141*(-1)**j,-1.88),.062,.022,brass,20,6,Z,'gold')
 for j,c in enumerate(['1c70cf','db4211']):
  p=V((-D,.389-.778*j,S))
  part(['蓝珠','橙珠'][j],['直线上所经路程与时间平方成正比。到达终点时重力势能转化为动能。','理想摆线上的动点可以用角参数 θ 表示。半径取 1 米时，θ = √g · t，到达 θ = π 即为底端。'][j],p+FR*.211,(0,0,0),c,'enamel')
  ball(p,.218,c,36,27,kind='resin')
  for t in [-.057,.057]:
   ring(p+Y*t,.213,.012,'fff2c8',38,7,Y,'gold')
  ball(p+FR*.204,.044,ivory,16,10,kind='porcelain')
 part('光电计时窗','两珠同时静止释放，路径较长的摆线用时更少。先到的珠子在终点被接住。显示的是首次到达时间，单位为秒。',(2.757,.645,1.62),(0,0,0),navy,'enamel')
 for j in [-1,1]:
  bar((1.992+j*.558,.973,-1.881),(1.992+j*.558,.973,1.464),.057,naval,13,'enamel')
  cyl((1.992+j*.558,.973,-1.844),.112,.135,brass,n=23,b=.015,kind='gold')
 plateFace((1.992,.846,1.027),1.806,1.529,.217,navy,brass,ink)
 standard(o,'最速降线 摆线 参数方程 曲线运动 重力势能对照','在两条轨道上同时从静止释放无摩擦质点，哪一条先到终点？','直线用时 √((π²+4)/9.8) 秒，半拱摆线用时 π/√9.8 秒。两者到达终点前的速率均为 √(2gh)。','摆线','直线','同时到达','到达时间还取决于运动中速率的变化。摆线开头较陡，先加速的优势超过路程增加的影响。',['观察起点和终点的高度。','按同时释放，观察前半段的垂直落差。','停在摆线刚到达的时刻，比较蓝珠的位置。'],[slider('clockR','经过时间',0,1.25,.649,.001,'s'),menu('delayR','回放速度',['原速','四分之一速'],1)],[['同时释放前',dict(clockR=0)],['橙珠到达时',dict(clockR=1.004,part=4)],['对照用时',dict(clockR=1.25,part=5)]],'拖动滑珠来回看 · 点计时窗调快慢 · 按同时释放从头播放',first=4)



def mirrorFlower():
 o=apparatus('mirrorFlower','双镜花盘 · 反射与旋转','初中',(-.184,2.248,1),1.048,'平面几何')
 part('分度底盘','每个小刻度相隔 5°。两条经过盘心的镜轴围成一片扇区。盘面示意镜轴反射后的几何位置。',(2.381,1.391,.139),(0,0,0),navy,'wood',minor=True)
 for r,z,d,c,k in [(2.981,-.234,.313,mahogany,'wood'),(2.919,-.106,.089,brass,'gold'),(2.853,-.052,.077,naval,'enamel'),(2.639,-.023,.065,navy,'enamel'),(2.531,-.008,.033,'0e3851','enamel')]:
  cyl((0,0,z),r,d,c,n=96,b=min(.058,d*.27),kind=k)
 for i in range(72):
  t=tau*i/72;v=V((cos(t),sin(t),0))
  bar(v*(2.673 if i%6==0 else 2.73 if i%3==0 else 2.789),v*2.839,.011,brass,6,'gold')
  if i%6==0:
   cyl(v*2.652,.068,.036,brass,n=15,b=.009,kind='gold')
   ball(v*2.652+Z*.019,(.048,.048,.026),jade,11,8,kind='resin')
 for r in [2.888,2.575,2.491,.453]:ring((0,0,.007),r,.017,brass,99,8,kind='gold')
 for j,y in enumerate([-.107,.106]):
  part(['第一镜轴','第二镜轴'][j],['原纹样关于两条镜轴交替反射。镜线两侧的对应点到镜轴的距离相等。','转动第二镜轴，调整两轴夹角。这里选取能把整圆分成偶数份的角度。'][j],(2.511,0,.511),(0,0,0),azure if j==0 else orange,'steel')
  c=jade if j==0 else copper
  box((1.431,0,.321),(2.293,.044,.493),'81dae9',.019,kind='ice')
  for z in [.044,.599]:bar((.273,0,z),(2.624,0,z),.024,c,10,'enamel')
  for a in [.282,2.617]:
   cyl((a,0,.329),.049,.631,brass,n=14,b=.011,kind='gold')
   knob((a,0,.664),Z,.583,c)
 def petal(p,q,w,c,scale=1):
  p=V(p);q=V(q);dir=q-p;side=Z.cross(dir).normalized()
  def pt(u,v):return p+dir*u+side*(sgnp(cos(v),.947)*(max(.001,sin(pi*u))**.76)*w)+Z*(sin(v)*w*.438*max(.001,sin(pi*u))**.717+.057*u)
  grid(15,16,lambda u,v:pt(v,u*tau),lambda u,v:mix(tint(c,.81),tint(c,1.161),v),True,True,kind='resin')
  pipe([pt(t,pi/2)+Z*.014 for t in fr(.074,.948,19)],.013*scale,'fcd281',7,kind='gold')
  for s in [-1,1]:pipe([pt(t,.062 if s>0 else pi-.062)for t in fr(.018,.986,21)],.015*scale,brass,6,kind='gold')
 def flower():
  petal((.391,-.005,.114),(2.187,.047,.131),.321,'087c86')
  petal((.811,-.01,.201),(1.977,.063,.231),.153,'8feac8',.845)
  petal((.577,-.068,.133),(1.419,-.359,.134),.121,'d3462d',.849)
  petal((1.112,.103,.159),(1.871,.449,.165),.124,'fb9a22',.841)
  for pos,rad,c in [((2.342,.037,.065),.106,'de4b26'),((2.089,-.349,.066),.082,'c1f2dc'),((.642,.053,.275),.08,'f4b455')]:
   ball(pos,rad,c,17,12,kind='resin')
   ring(pos,rad,.014,brass,19,6,kind='gold')
 part('原纹样','将这一瓣上的红、橙两枚侧叶当作方向标记。一次反射会改变朝向，连续做两次反射后朝向恢复。',(1.697,-.118,.349),(0,0,0),jade,'enamel')
 flower()
 part('相邻镜像','相邻扇区与原扇区关于公共镜轴对称。对比小红叶的位置，可以发现两片纹样的方向相反。',(1.559,.094,.348),(0,0,0),orange,'enamel')
 flower()
 part('连续两次反射','关于两条相交直线依次反射，合成效果是绕交点旋转。旋转角的大小是夹角的两倍。',(1.612,-.069,.301),(0,0,0),clay,'enamel',minor=True)
 flower()
 part('中心转轴','两镜的夹角为 45° 时，连续两次反射相当于旋转 90°。盘面可以放下 8 个扇区。',(0,0,.766),(0,0,0),brass,'gold')
 for r,h,z,c in [(.442,.107,.107,brass),(.351,.302,.296,cherry),(.309,.152,.524,brass)]:
  cyl((0,0,z),r,h,c,n=47,b=.037,kind='gold'if c==brass else'wood')
 for j in range(14):
  t=tau*j/14;ball((.278*cos(t),.278*sin(t),.611),.049,ivory,10,7,kind='porcelain')
 ball((0,0,.606),(.239,.239,.147),'028779',40,20,kind='resin')
 standard(o,'反射变换 轴对称 旋转对称 对称图案 相交直线 角度 万花筒','两面镜轴的夹角为 30°，按顺序各反射一次，合成的旋转角有多大？','相交镜轴夹角为 α，两次反射相当于旋转 2α。本盘取 360°/α 为偶数。','60°','30°','120°','点与像之间的方位角相对于每一条镜轴成对出现，两次反射的合成角是夹角的两倍。',['选择只看前三瓣，对照左右手性。','沿中心拖动，旋转原纹样和两条镜轴。','改变夹角，统计扇区数并核对旋转角。'],[menu('mirrorK','两轴夹角',['90°','60°','45°','36°','30°'],2),slider('dialK','花盘方位',-180,180,-45,1,'°'),menu('restK','镜像范围',['前三瓣','全盘'],1)],[['直角相交',dict(mirrorK=0,part=2)],['连续两次反射',dict(mirrorK=2,restK=0,part=5)],['十二等分',dict(mirrorK=4)]],'点镜轴换夹角 · 拖动花瓣转动花盘 · 点转轴切换范围',first=3)



def spherePath():
 o=apparatus('spherePath','球面航迹 · 大圆与纬线','高中',(.306,.841,1),1.017,'立体几何')
 R0=2.162;lon=64*pi/180
 def q(t,p,r=R0):return V((r*cos(p)*sin(t),-r*cos(p)*cos(t),r*sin(p)))
 part('经纬仪球','以球心为原点，半径按 6371 千米估算。两点都在北半球或赤道，东西经度相差 128°。经纬网每隔 10° 一线。',q(-.286,-.454),(0,0,0),naval,'enamel',minor=True)
 ball((0,0,0),R0,lambda u,v:mix('0a3b62','048b91',.3+.55*sin(v*pi)*(.64+.25*sin(u*16))),96,65,kind='resin')
 for deg in range(0,360,10):
  t=pi*deg/180
  pipe([q(t,p)for p in fr(-pi*.5,pi*.5,68)],.009 if deg%30==0 else .005,'8de6dd'if deg%30==0 else'4ba4b4',7,kind='print')
 for deg in range(-80,81,10):
  a=pi*deg/180
  ring((0,0,R0*sin(a)),R0*cos(a),.01 if deg%30==0 else .006,'85dfda'if deg%30==0 else'5fa8bf',94,7,kind='print')
 for z,r,h,c,k in [(-2.899,1.288,.221,mahogany,'wood'),(-2.793,1.213,.041,brass,'gold'),(-2.721,1.104,.118,cherry,'wood'),(-2.624,.742,.126,navy,'enamel'),(-2.545,.581,.061,brass,'gold'),(-2.482,.231,.536,navy,'enamel')]:
  cyl((0,0,z),r,h,c,n=63,b=.044,kind=k)
 for h in [-1,1]:
  cyl((0,0,h*2.284),.104,.415,silver,axis=Z,n=27,b=.013,kind='steel')
  knob((0,0,h*2.51),Z,1.316,brass)
  ring((0,0,h*2.144),.32,.027,brass,48,9,Z,'gold')
 for r,d,c in [(2.419,.048,brass),(2.342,.028,copper)]:
  pipe([q(pi,t,r) for t in fr(-pi*.5,pi*.5,84)],d,c,11,kind='gold')
 for k in range(-9,10):
  p=q(pi,k*pi/18,2.381)
  bar(p*.972,p*1.024,.011,brass,8,'gold')
 for t in [-lon,lon]:pipe([q(t,u,R0+.011)for u in fr(-pi*.498,pi*.498,73)],.016,'c6eff1',7,kind='porcelain')
 part('赤道','赤道所在平面穿过球心，所以是大圆。纬度调到 0° 时两条路线重合。',q(-1.403,0),(0,0,0),copper,'enamel',minor=True)
 ring((0,0,0),2.198,.027,brass,96,8,kind='gold')
 for i in range(144):
  t=i*tau/144
  bar(q(t,0,2.188),q(t,0,2.29 if i%6==0 else 2.234),.0088,brass,6,'gold')
 for i,c in enumerate([jade,'eb9223']):
  p=q(lon*(2*i-1),0,2.249)
  part(['起点 A','终点 B'][i],'沿着固定经线向北或向南拖动，两端保持相同纬度，经度差保持 128°。',p,(0,0,0),c,'enamel',minor=i==1)
  cyl(p,.115,.164,brass,p,26,.016,kind='gold')
  ring(p*1.038,.11,.022,ivory,27,7,p,'porcelain')
  ball(p*1.052,.087,c,18,13,kind='resin')
 for j,c in enumerate(['65dff2','f56b26']):
  part(['纬线航程','大圆短弧'][j],['沿同一纬线航行。纬度为 φ 时，这条平行圈的半径为 R cos φ，按 128° 的圆心角求弧长。','过起终点和球心作平面，得到一个大圆。两点间的大圆短弧给出球面上的最短距离。'][j],q(.234 if j else -.172,0,2.207),(0,0,0),c,'enamel')
  r=2.232 if j else 2.195
  pipe([q(t,0,r)for t in fr(-lon,lon,112)],.039 if j else .033,c,12,kind='resin')
  for k in range(-6,7):
   t=lon*k/7
   cyl(q(t,0,r),.047,.053,ivory,X*cos(t)+Y*sin(t),16,.008,kind='porcelain')
 part('航标','两航标同时走完各自路线的相同比例，以便比较中途经过的纬度。这里不假定它们的实际速度相同。',q(0,0,2.298),(0,0,0),ruby,'resin',minor=True)
 for j in range(2):
  o.variant=j
  ball(q(0,0,2.298),.093,[azure,ruby][j],24,15,kind='enamel')
  ring(q(0,0,2.298),.086,.019,ivory,21,7,axis=X,kind='gold')
 o.variant=None
 standard(o,'球面距离 大圆弧 弧长 空间角 弧度制 球体','起终点都位于赤道时，沿纬线短弧与沿大圆短弧的距离有何关系？','设公共纬度为 φ，经度差 Δλ 用弧度度量。纬线弧长 R cosφ · Δλ，大圆弧长 2R arcsin(cosφ sin(Δλ/2))。','相等','沿纬线更短','沿大圆更短','赤道本身是一个大圆，同一对非对跖点间的两条短弧重合。',['向上拖动起点，把共同纬度升到 40°。','转到北极上方，观察两条线的弯曲方向。','把纬度调回零，比较读数。'],[slider('latS','共同纬度',0,70,29,1,'°N'),slider('mileS','航行比例',0,100,55,1,'%')],[['赤道出发',dict(latS=0,part=1)],['中纬度',dict(latS=40,part=5)],['高纬度',dict(latS=63,part=4)]],'上下拖起终点改纬度 · 拖航标前进 · 旋转球体看航迹',first=5)



def inductionRow():
 o=apparatus('inductionRow','数学归纳法 · 倒下的第六块','高中',(-.35,.614,1),1.045,'逻辑与推理')
 part('传递轨道','每块牌代表一个依次编号的命题。只演示有限个相邻步骤。数学证明必须说明任意一步都成立。',(-2.083,-.756,-.285),(0,0,0),navy,'enamel',minor=True)
 baseFrame((0,0,-.417),7.117,2.655)
 plank((0,0,-.157),(7.019,2.611,.243),cherry,.087)
 box((0,.039,-.037),(6.702,2.347,.064),navy,.027,kind='enamel')
 for y in [-.089,.968]:
  bar((-3.344,y,.004),(3.311,y,.004),.016,brass,9,'gold')
 for j in range(12):
  x=(j-5.5)*.51-.238
  for h in [-.108,.999]:cyl((x,h,.028),.043,.034,ivory,n=17,b=.009,kind='porcelain')
  for t in [-1,1]:
   if j!=5:box((x+.139*t,.441,.006),(.009,.781,.014),'508193',.003,kind='print')
   if j in [0,11]:screw((x+.169*t,-.822,.016),.813,Z,'gold')
 for u in [-.136,.136]:box((-.493+u,-.194,.013),(.025,1.761,.021),brass,.008,kind='gold')
 for y in [.444,-.649]:
  box((-.493,y,.013),(.241,.746,.024),nut,.011,kind='wood')
 for x,mark in [(-1.623,'P (k)'),(.743,'P (k + 1)')]:
  cartouche(x,-1.299,-.198,1.021 if x<0 else 1.433,.329,navy,mark)
 for i,(title,note,k,pigment) in enumerate([
  ('第一块','起始命题要先成立。光有后续传递的条件，没有第一块被推倒，后面的牌也不会动。',0,'d73b25'),
  ('前段传递','如果第 k 块倒下能推倒下一块，就可以接着向后传递。这里展示第二至第五块。',3,'0c7cbb'),
  ('第六块','把第六块抽出来，看看第七块是否还能被推倒。传递中断模拟递推条件缺失，不能据此断定后面的命题为假。',5,'ea9419'),
  ('后段传递','第六块没有连接时，即使后半段的相邻关系都完好，它们也不会被前面的牌带倒。',8,'078e79'),
  ('最后一块','有限次演示只是类比。一般情形下，证明初始命题和从任意 k 到 k + 1 的蕴含，才能得到所有指定整数的结论。',11,'1b5671')]):
  part(title,note,((k-5.5)*.51-.238,.103,.686),(0,0,0),pigment,'enamel',minor=i in [1,3])
  for j in [[0],[1,2,3,4],[5],[6,7,8,9,10],[11]][i]:
   o.variant=j;x=(j-5.5)*.51-.238
   box((x,.442,.49),(.143,.654,.913),tint(pigment,.907+.051*(j%4)),.047,kind='enamel',rounds=4)
   for h in [-1,1]:
    a=x+h*.076
    box((a,.442,.489),(.029,.584,.837),'f5e8cf'if i!=4 else'90d3d0',.014,kind='porcelain',rounds=4)
    box((a+h*.018,.442,.486),(.009,.512,.026),pigment,.004,kind='print')
    dots=[[],[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(1,1),(0,0)],[(-1,-1),(1,1),(1,-1),(-1,1)],[(-1,-1),(1,1),(0,0),(1,-1),(-1,1)],[(u,v)for u in [-1,0,1]for v in [-1,1]]]
    for v,count in [(-1,(j+1)//2),(1,(j+2)//2)]:
     for t,b in dots[count]:cyl((a+h*.022,.442+t*.163,.487+v*.206+.099*b),.043,.016,pigment,X,18,.004,kind='enamel')
   box((x,.107,.491),(.101,.035,.546),navy,.012,kind='enamel')
   for t in [.241,.739]:disk((x,.081,t),.023,.017,brass,'gold')
   box((x,.449,.954),(.069,.423,.018),brass,.008,kind='gold')
  o.variant=None
 standard(o,'数学归纳法 递推 推理 逻辑命题 起始条件 传递条件','有了“对任意 k，若 P(k) 成立则 P(k+1) 成立”，要从 1 开始推出所有正整数情形，还缺什么？','P(1) 成立，且对每一个正整数 k 都有 P(k) ⇒ P(k+1)，则对所有正整数 n，P(n) 成立。','证明 P(1) 成立','再检查几个很大的数','只要最后一步成立','递推要有已经成立的起点。有限次验证不能直接代替对任意 k 的证明。',['先保持第六块在列，点第一块。','把第六块移开，重新推动第一块。','撤去初始推动，再谈两种条件各自的作用。'],[slider('stageI','传递进度',0,100,30,1,'%'),menu('startI','起始条件',['没有推动','推第一块'],1),menu('breakI','中途连接',['第六块在列','抽出第六块'])],[['缺少起点',dict(startI=0,stageI=100,part=1)],['中途断开',dict(breakI=1,stageI=100,part=3)],['全部传递',dict(stageI=100,part=5)]],'点第一块开始 · 点第六块移开或接回 · 左右拖动回看演示',first=3)


# CURVE
if __name__=='__main__':
 for f in [hyperbolaTrack, dandelinPair, tangentWheels, racingCurves, mirrorFlower, spherePath, inductionRow]:
  if active(f.__name__):f()
 publish('math','KineticCurves','curve-')

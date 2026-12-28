"""Cellular sections with modeled membranes, animated markers and classroom colour coding.
All geometry is generated locally. No biological procedures are involved.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flora import *
crimson='b72346';iris='7b367e';peacock='087584';sky='247db4';pine='246b46';rust='ba5721';honey='e99e32';plum='7e4c86'
def micro(key,title,view=(.226,.625,1),fit=1.042,g='初中',cat='细胞'):
 o=body(key,title,view,fit,g,cat);o.info['micro']=True;return o
def teach(o,tags,question,formula,answers,why,guide,controls,presets,hint,first=0,layers=True,**extra):
 o.study(tags,question,formula,answers,why,steps=guide,controls=controls,presets=presets,hint=hint,first=first,layers=layers,**extra)
 o.export()
def tint2(c,v=.08):return lambda u,t:tint(c,1+v*(sin(32*u+13*t)+.625*sin(18*u-24*t)+.45*sin(13*u+51*t)+.21*cos(84*u+35*t)))
def arcs(u,v,n):return [lerp(u,v,j/n) for j in range(n)]
def swirlBall(p,r,c,detail=22,e=1,k='resin',v=.088):
 ball(p,r,tint2(c,v),detail,max(7,round(detail*.611)),e=e,kind=k)
def crumbs(p,r,c,n=22,s=(.012,.036),weight=1):
 f=V(r if not isinstance(r,(int,float))else(r,r,r))
 for _ in range(n):
  d=V((rnd(-1,1),rnd(-1,1),rnd(-1,1))).normalized()*rnd(.52,1)**weight
  bead(V(p)+d*f,rnd(*s),R.choice(c)if type(c)==list else c)
def wrinkle(t,u):return .011*sin(t*12+u*2)+.018*cos(t*7-u*3)-.007*sin(t*24-u*4)+.007*cos(t*8+11*u)
def organelle(p,w,c='dd6a2b',m=1):
 x,y,z=p
 ball(p,(w,.61*w,w*.47),tint2(c),19,11,kind='pearl')
 for i in range(4):
  a=pi*i*.5
  pipe([(x+w*u,y+.611*w*sin(a+.251*cos(11*u))*sqrt(1-u*u),z+.471*w*cos(a+.251*cos(11*u))*sqrt(1-u*u))for u in arc(-.889,.837,17)],.023*w,tint(c,1.32),6,kind='resin')
def granule(p,r,color):
 ball(p,r,color,12,8,kind='pearl')
 ball(V(p)+V((.37,-.71,.411))*r,r*.237,mix(color,'ffffff',.738),9,6,kind='porcelain')


def ciliateBody():
 o=micro('ciliateBody','草履虫 · 纤毛与伸缩泡',(-.223,1.721,1),1.018)
 def pt(a,w,z):
  u=cos(a);v=sin(a)
  f=exp(-((u-.321)/.195)**2)if v<0 else 0
  return V((3.248*w*u,(1.056-.199*u+.214*u*u)*w*v+.204*u*u+.339*f*w-.116,.763*z+.061*cos(a*4+.66)*w+.034*sin(9*a-1)*w))
 part('表膜','体表薄膜界定了这个单细胞个体。沿剖面观察，运动、摄食、调节水分等活动都在同一个细胞中进行。',pt(.688,1,-.188),(.026,.017,-.744),peacock,'resin',minor=True)
 rows=[(.001,-.969),(.223,-.957),(.419,-.909),(.587,-.809),(.751,-.667),(.911,-.457),(.987,-.224),(1,.04),(.988,.134),(.977,.151),(.964,.139),(.957,.093),(.963,-.228),(.926,-.349),(.788,-.583),(.623,-.736),(.428,-.851),(.017,-.917)]
 profile(pt,rows,['186677','1e7a91','288793','167c89','18858c','07929b','17a6a6','38bdbc','88f7d5','b9ffdc','60d1bd','159d91','168787','187089','168d88','309da5','208da1','3099ad'],158,False,grain)
 for j in range(6):
  phi=.109+j*.152
  pipe([pt(t,cos(phi),-sin(phi)+.014*cos(21*t))for t in arcs(0,tau,156)],.008,'65bdb8',6,True,kind='pearl')
 part('细胞质','剖面中淡青色区域表示细胞质。食物泡会在其中移动，小颗粒和细胞器只示意其外观。',pt(2.304,.704,.101),(-.079,-.039,-.363),peacock,'wax',minor=True)
 grid(144,24,lambda u,v:pt(tau*u,.96*(1-v*.999),-.018-.031*cos(15*u+18*v)*sin(pi*v)),lambda u,v:mix('147c87','a5edc4',.31+.39*v+.093*sin(49*u+41*v)),True)
 for i in range(231):
  q=pt(rnd(0,tau),rnd(.14,.916),rnd(-.003,.193))
  if q.z<.016:q.z=.02
  bead(q,rnd(.008,.036),R.choice(['5b94b2','48c3af','ffe395','b7ecbc','5cac92','ecd978','eb8c64']))
 for i in [(-.89,-.514,.118),(.749,.649,.041),(1.906,.429,.114),(-1.018,.718,.069),(-2.663,-.194,.121),(.222,-.652,.067)]:
  organelle(i,.131,'dc7b2c')
 part('纤毛','体表排列着很多短纤毛。相邻纤毛协调摆动，使身体在水中移动，也能在口沟一侧形成水流。',pt(3.791,1.081,.163),(-.62,-.329,.427),'137c96','pearl')
 for j in range(3):
  for h,t in enumerate(arcs(0,tau,128)):
   q=pt(t,[.991,.957,.819][j],[.119,-.261,-.566][j]);neighbor=pt(t+.008,1,0)-pt(t-.008,1,0)
   u=neighbor.normalized();d=u.cross(Z).normalized()
   if j>0 and abs(sin(t))<.104:continue
   l=rnd(.169,.275)
   p=[q+u*(.09*s*s+.034*sin(t*8)*s)+d*(l*s)+Z*(.089-.145*j)*s for s in arc(0,1,6)]
   pipe(p,lambda v:.013*(1.049-.783*v),['196886','4fa8a9','3c99a8'][j],5)
   if not j:bead(q,.02,'13708a')
 part('口沟','体表的凹沟。纤毛把食物颗粒带向更深处，随后形成食物泡。',(1.207,-.763,.136),(.667,-.624,.041),'975733','pearl')
 def groove(t,a):
  return V((1.134-.259*t-.248*t*t+(.153*(1-t)+.139*t+.167*sin(pi*t))*a,-1.023+.932*t+.14*a*a*sin(pi*t)-.044*cos(7*t)-.155*abs(a)*t,.159-.117*(1-a*a)+.132*t+.039*a+.067*cos(t*pi*2)))
 faced(lambda u,v:groove(u,2*v-1),50,19,lambda u,v:mix('9c5861','ffac62',abs(v-.5)*1.517+.231*u))
 for a in [-1,1]:
  pipe([groove(t,a)for t in arc(0,1,35)],.039,'f7bc72',10)
  for t in arc(.061,.89,15):
   p=groove(t,a)
   curve([p,p+Z*.065-X*a*.047,p-X*a*(.079+.054*sin(6*t))+Y*.087+Z*.064],lambda u:.012*(1.25-u),'fdd697',6,4)
 for i in range(-6,7):
  brush([groove(t,i/7)for t in arc(.01,.896,16)],.007,'e9ac76',5)
 part('食物泡','正在形成或移动的泡状结构。颗粒可以在泡中被消化，不能消化的残渣会从胞肛排出。',(.77,-.184,.35),(.716,-.154,.637),rust,'ice')
 def vacuole(p,r):
  ball(p,r,'ffdf84',26,18,kind='ice')
  for w in [.086,-.16]:ring(V(p)+Z*(w*r),r*sqrt(1-w*w),.052*r,'fed378',30,7,kind='pearl')
  for j,t in enumerate(arcs(0,tau,5)):
   granule(V(p)+V((.52*cos(t),.459*sin(t),.16+.201*cos(t*3)))*r,r*(.21+.084*sin(j*7)),['c47722','a86c36','618c43','d69533','913f27'][j])
  granule(p,r*.291,'be7421')
 o.variant=1;vacuole((.739,-.119,.264),.239);o.variant=0
 for c,r in [((1.444,.486,.177),.178),((-1.398,-.349,.167),.188),((-.834,.676,.186),.149)]:vacuole(c,r)
 o.variant=None
 part('大核','体积较大的核，参与日常生命活动的调节。沿着内侧的凹陷，还可找到旁边的小核。',(-.417,.111,.429),(-.071,.337,.801),iris,'resin')
 def warp(u,v,p):
  x,y,z=p
  return x,y+.367*x*x+.131*exp(-11*x*x)*unit(-y*4),z*(1+.056*sin(18*x+4*y))
 ball((-.277,.064,.241),(.843,.356,.29),tint2('954592',.081),54,36,rot(z=-.04),warp=warp)
 for j in range(60):
  t=rnd(0,tau);b=rnd(.289,1.35)
  q=warp(0,0,(.833*cos(t)*cos(b),.359*sin(t)*cos(b),.29*sin(b)))
  bead(V((-.277,.064,.241))+rot(z=-.04)@V(q),rnd(.011,.029),'ba82b9')
 part('小核','小核靠近大核，体积小，在遗传物质的传递中有重要作用。示意图将两者涂成不同颜色。',(-.204,-.293,.289),(-.082,-.739,.598),'bd4971','pearl',minor=True)
 swirlBall((-.204,-.293,.251),.139,'ca3973',27)
 ring((-.204,-.293,.251),.138,.009,'ed9bb7',32,6,rot(x=.377)@Z)
 for j,(x,y)in enumerate([(-2.127,.11),(2.201,.061)]):
  p=V((x,y,.202))
  part(['前伸缩泡','后伸缩泡'][j],'淡水环境中不断有水进入。周围放射状小管汇集多余水分，伸缩泡周期性排出。拖动进度看充盈和收缩。',p,(.799*(2*j-1),.227,.509),sky,'resin',minor=j==1)
  for i in range(8):
   t=tau*i/8+j*.391;d=V((cos(t)*1.238,sin(t)*.876,-.103));side=V((-sin(t),cos(t),.012))
   for s in [-1,1]:
    curve([p+d*.397,p+d*.482+side*.034*s,p+d*.537+side*.092*s],lambda u:.024*(1-u*.822),'74e2ed',7,4)
   curve([p,p+d*.149,p+d*.295+side*.036,p+d*.399,p+d*.503],lambda u:.054+.026*sin(pi*u*1.544),'4faed9',10,5)
  o.variant=1
  swirlBall(p,(.264,.263,.223),'328bc9',29)
  ring(p,.246,.022,'9ce8fa',32,7,Z,kind='pearl')
  o.variant=None
 teach(o,'草履虫 单细胞生物 口沟 食物泡 纤毛 伸缩泡','淡水草履虫体内，哪一种结构能周期性排出多余水分？','纤毛协助运动，口沟和食物泡参与摄食，伸缩泡调节水分。',['伸缩泡','食物泡','小核'],'伸缩泡收集和排出多余水分，食物泡主要参与消化。',['在外缘点选纤毛，转动模型观察分布。','拖食物泡，对照它与口沟的关系。','切到排水演示，比较两端伸缩泡。'],[knob('cycleQ','生命活动进度',0,100,8,'%')],[['捕获颗粒',dict(cycleQ=3,part=3)],['食物泡移动',dict(cycleQ=61,part=4)],['调节水分',dict(cycleQ=88,part=7)]],'点结构看功能 · 拖食物泡沿体内移动 · 点伸缩泡切换充盈',first=5)



def lipid(p,t=Z,w=.126,index=0):
 mat=align(t,index*2.3999)
 def q(x,y,z):return V(p)+mat@V((x*w,y*w,z*w))
 ball(p,(w*.914,w*.892,w*.89),'239aca'if index%2 else'35b0be',13,8,mat,kind='resin')
 ball(q(.23,-.13,.55),w*.368,'82e0de',9,6,kind='pearl')
 for j in [-1,1]:
  points=[q(.36*j,.02,-.44),q(.537*j,.01,-1.428),q(.437*j,-.119,-2.13),q((.286 if j<0 else .513)*j,.085,-3.021),q(.512*j,.108,-3.76)]
  curve(points,w*.238,'eda647'if j<0 else'ffca5e',7,3)
  ball(points[-1],w*.24,'ffe09b',7,5)
def membraneRoute():
 o=micro('membraneRoute','细胞膜 · 三种运输方式',(.224,.438,1),1.037,'高中')
 def tide(x,y):return .061*sin(2*x+y*1.8)+.011*cos(5*x-y)
 part('磷脂双分子层','青色亲水头部朝向膜两侧的水环境，黄色疏水尾部相对。模型上方为细胞外，下方为细胞内。',(-2.821,-.604,.53),(0,0,-.251),peacock,'pearl')
 for j in range(-11,12):
  for m in range(-2,3):
   x=j*.277;y=m*.276+.029*sin(j*3)
   if min(hypot(x-v,y)for v in [.074,2.066])<.701:continue
   for s in [-1,1]:
    lipid((x+.019*s,y,.515*s+tide(x,y)),V((-.045*sin(5*x),.024*cos(4*y),s)),.137,j+8*m)
 part('自由扩散','以氧分子为例，小的脂溶性分子可直接穿过磷脂双分子层。这里画出净移动方向，不代表每个分子只朝一边运动。',(-1.956,-.218,1.176),(-.568,0,.36),crimson,'resin')
 def oxygen(p,r=.117):
  for s in [-1,1]:ball(V(p)+V((s*.795*r,s*.107*r,.215*s*r)),r,'e34732',16,10,kind='resin')
 for j in range(10):
  oxygen((rnd(-3.078,-1.134),rnd(-.52,.628),rnd(.877,1.62)if j<8 else rnd(-1.492,-.896)),.083)
 o.variant=1;oxygen((-1.883,-.091,1.648),.126);o.variant=None
 def lobe(x,j,n,c,r=.432):
  a=tau*j/n
  def locus(u,v):
   t=tau*u;h=v*2-1;az=a+.173*h+.074*cos(h*5+j*.9)
   rho=r*(1+.098*h+.071*cos(8*h+j*.611))+.048*h*h
   w=.272*(1+.213*sin(8*h+2*a)+.042*cos(t*3+11*h))*max(.001,1-abs(h)**4)**.434
   return (x+cos(az)*rho+w*cos(t+az),rho*sin(az)+w*sin(t+az),h*(.966+.119*cos(3*a))+.037)
  grid(24,35,locus,lambda u,v:tint(c,.858+.187*v+.101*cos(11*v+tau*u)+.027*sin(u*57+36*v)))
  for i in range(4):brush([locus(.084*i+.012*cos(6*v),v) for v in arc(.113,.944,24)],.008,tint(c,1.362),6)
 part('通道蛋白','蛋白质围出一条选择性通道。假定膜两侧电势相同，绿色离子沿浓度梯度通过，属于协助扩散。',(.328,-.416,.571),(0,0,.917),iris,'resin')
 for j in range(6):lobe(.074,j,6,['7f42a4','9750af','834da5'][j%3])
 part('经通道的离子','绿色小球代表一种能通过该通道的离子。净移动顺着电化学梯度，不直接消耗 ATP。',(.074,0,1.32),(0,0,1.327),pine,'resin',minor=True)
 for j in range(11):granule((rnd(-.663,.744),rnd(-.421,.641),rnd(1.128,1.816)if j<9 else rnd(-1.863,-1.164)),.086,'66be45')
 o.variant=1;granule((.074,0,1.662),.136,'90d12a');o.variant=None
 part('转运泵','右侧结构示意一种由 ATP 直接供能的转运蛋白。蛋白的构象随转运过程变化，示意球表示离子。',(2.458,-.226,.238),(.549,.046,.826),rust,'resin')
 for j in range(5):
  o.variant=j
  lobe(2.066,j,5,['b04335','e6682b','cd4f30','e88725','c85c39'][j],.337)
  x=2.066+.346*cos(tau*j/5);y=.343*sin(tau*j/5)
  ball((x,y,-.821),(.304,.254,.409),tint2('d97623'),21,13)
 o.variant=None
 part('逆梯度转运','示意把蓝色离子从浓度低的一侧移到浓度高的一侧。这里也假定没有膜电势差。该过程需要能量。',(2.066,-.086,-1.512),(.879,0,-.141),sky,'pearl',minor=True)
 for j in range(9):granule((rnd(1.383,2.856),rnd(-.623,.417),rnd(-1.805,-1.29)if j<7 else rnd(1.282,1.77)),.099,'387ed5')
 o.variant=1;granule((2.066,.003,1.672),.142,'3285cb');o.variant=None
 part('供能位置','这里标出 ATP 为泵供能的位置。比较三条轨迹，只有右侧一条需要直接耗能。',(1.421,-.406,-.95),(.14,-.519,-.541),'bc7213','resin')
 for j in range(3):
  p=(1.56-.224*j,-.409,-.947-.117*j)
  granule(p,.108,'eaa423')
  if j>0:bar(previous,p,.046,'f5ca4b',11)
  previous=p
 ball((.821,-.411,-1.309),(.15,.09,.197),'a96bc4',20,13)
 for j,x in enumerate([-1.883,.074,2.066]):
  piece([1,3,5][j],'resin')
  c=['de5349','52b537','4492da'][j]
  z=-1.371
  for m in range(4):
   bar((x,-.796,z+.397+.118*m),(x,-.796,z+.459+.118*m),.026,c,8)
  cyl((x,-.796,z+.307),.086,.206,c,-Z,20,.004,r2=.007)
 teach(o,'细胞膜 物质跨膜运输 磷脂双分子层 主动运输 协助扩散 自由扩散','假定膜两侧电势相同，把离子从低浓度侧运到高浓度侧需要哪种方式？','自由扩散直接穿膜。协助扩散依靠转运蛋白。逆电化学梯度的主动运输需要能量。',['主动运输','协助扩散','自由扩散'],'逆梯度转运需要能量，图示的泵由 ATP 直接供能。',['从磷脂头尾方向判断膜两侧。','拖进度，比较三类标记物的轨迹。','切到分层，辨认通道蛋白和供能的泵。'],[knob('gateM','转运进度',0,100,11,'%')],[['通道中段',dict(gateM=49,part=2)],['泵的内侧',dict(gateM=87,part=5)],['比较三类路径',dict(gateM=100,part=6)]],'上下拖动看三种转运 · 双击部件单独观察',first=2)



def nuclearWindow():
 o=micro('nuclearWindow','细胞核 · 双膜、核孔与核仁',(-.249,1.169,1),1.026,'高中')
 r=2.101;low=-.927;high=.243;span=tau/13;step=(high-low)/4
 def radial(t,lat,d):
  return V((d*cos(t)*cos(lat),d*sin(t)*cos(lat),d*sin(lat)))
 def zones():
  for j in range(4):
   for k in range(13):
    yield span*(k+.5),low+step*(j+.5)
 def patch(t,lat,z):
  N=24
  def q(a,v):
   x=cos(a);y=sin(a);s=1/max(abs(x),abs(y));radius=.049
   return radial(t+lerp(radius*x/cos(lat),x*s*span*.5,v),lat+lerp(radius*y,y*s*step*.5,v),z)
  return q
 for j,c in enumerate(['854885','9e6099']):
  rho=r-.148*j
  part(['核膜外层','核膜内层'][j],['核膜由两层膜围成。外层朝向细胞质，与内质网膜相连，有些位置可附着核糖体。','内层靠近核内物质，内外膜之间隔着狭窄的腔。分层后可观察两重边缘。'][j],radial(4.962 if j==0 else 2.523,-.261 if j==0 else .239,rho),(0,.046*j,-.61+j*.383),c,'resin',minor=j==1)
  # A ring-to-square map cuts a real opening in each membrane patch.
  for t,lat in zones():
   q=patch(t,lat,rho)
   grid(24,3,lambda u,v:q(tau*u,v),lambda u,v:mix(tint(c,.629),tint(c,1.274),.19+.76*v*grain(tau*u,.6)),True,j==0)
   pipe([q(s,.008)for s in arcs(0,tau,24)],.014,tint(c,1.35),6,True)
  grid(104,14,lambda u,v:radial(tau*u,lerp(-pi/2,low,v),rho),tint2(c),True,j==1)
  for u,v in [(0,.029),(-.012,.012),(-.07,.008)]:
   pipe([radial(t,high+u,rho)for t in arcs(0,tau,117)],v,'ebb8f8'if not u else'b768ca',9,True)
  if not j:
   for i in range(93):
    a,b=R.choice(list(zones()))
    bead(radial(a+rnd(.105,.198),b+rnd(-.113,.113),rho+.039),rnd(.027,.048),'da9d69')
 part('核孔复合体','孔贯穿两层核膜，膜在孔缘相接。环状结构帮助调控核内外的物质交换，图中凸起和间隙经过放大。',radial(3.625,.081,2.144),(-.701,-.326,.577),peacock,'pearl')
 for n,(a,b) in enumerate(zones()):
  o.variant=n
  unitP=radial(a,b,1);center=radial(a,b,2.023)
  q=patch(a,b,2.023)
  grid(24,5,lambda u,v:q(tau*u,0).normalized()*(1.936+.198*v),lambda u,v:mix('431e50','27949e',v))
  for s in [-1,1]:
   p=center+unitP*(.097*s)
   ring(p,.116,.024,'a3eae0'if s>0 else'8fc1e6',24,7,unitP)
   frame=align(unitP)
   for t in arcs(0,tau,8):
    d=frame@V((.114*cos(t),.114*sin(t),0))
    ball(p+d,.034,'58c0db'if s>0 else'7e92d9',8,5)
 o.variant=None
 part('染色质','较细的丝状物分布在核内，主要由 DNA 和蛋白质构成。这里强调间期松散的形态，没有画成分裂时的浓缩染色体。',(-1.082,-.384,.332),(-.038,.236,.923),'b04393','pearl')
 for j in range(21):
  a0=j*tau/21
  start=rnd(0,tau)
  def q(t):
   u=start+t*8.374;v=a0+t*1.272
   f=.999+.567*t+.118*cos(2.813*u)+.087*cos(5*u)
   z=-.932+1.122*t+.294*sin(2*u)+.128*sin(5*u)
   return V((cos(v)*f+sin(u)*.117,sin(v)*f+.108*cos(u),z))
  c=R.choice(['cc5482','a34da6','cf7ea9','7d326f','9962c2'])
  pipe([q(t)for t in arc(0,1,98)],.0221,c,7)
  for i in range(16):
   t=(i+.53)/16
   bead(q(t),rnd(.034,.043),mix(c,'f1b184',.691))
 part('核仁','核内颜色更深的致密区域。这里参与部分 RNA 的生成和核糖体亚基的组装，外面没有包裹它的膜。',(.091,.027,.443),(.432,.193,.634),'753784','resin')
 p=V((-.097,.099,-.067))
 swirlBall(p,(.739,.658,.632),'802781',56)
 for i in range(195):
  a=rnd(0,tau);h=rnd(-1.47,1.44)
  pos=p+radial(a,h,1)*V((.726,.651,.622))
  bead(pos,rnd(.027,.067),R.choice(['912b89','88398e','ad5398','c7578c','ad428e']))
 pinT=span*9.5;pinP=low+step*3.5
 part('交换示意','亮色小球示意经过一个核孔的物质。这里只演示位置变化，交换由核孔复合体选择性调节。',radial(pinT,pinP,2.51),(-.035,-.891,.12),rust,'resin',minor=True)
 d=radial(pinT,pinP,1)
 o.info['portal']=THREE(d)
 p=d*2.571
 granule(p,.084,'e66115')
 for i in range(6):
  u=tau*i/6
  bead(p+align(d)@V((cos(u)*.061,sin(u)*.061,.024)),.026,'ffb01e')
 teach(o,'细胞核 核膜 核孔 核仁 染色质 核质交换','模型中贯穿内外两层核膜的环形结构叫什么？','双层核膜围成细胞核，核孔调控核质交换。核仁和染色质位于核内。',['核孔复合体','核仁','染色质'],'双层核膜在孔缘相连，核孔复合体调控核内外物质的交换。',['转动剖面，寻找双层边缘与核孔。','单独放大核仁，和染色质作比较。','缓慢拖动亮色小球，看它从核孔经过。'],[knob('poreF','运输位置',0,100,13,'%'),knob('gapN','双膜间距放大',0,100,0,'%')],[['孔中位置',dict(poreF=50,part=5)],['内外两层',dict(gapN=93,part=1)],['核内结构',dict(part=4,layer=41)]],'拖亮点通过核孔 · 拖外膜拉开层间距离 · 双击放大',first=4)



def vesicleTraffic():
 o=micro('vesicleTraffic','分泌蛋白 · 囊泡的旅程',(.194,.513,1),1.022,'高中')
 # Stacked double-faced cisternae with a gently flared rim.
 def cis(x,z,w,d,c,defl,buckle,a=0):
  def q(u,v,h):
   s=cos(tau*u)*v;t=sin(tau*u)*v
   pos=V((s*w,t*d+.069*sin(8*s+4*z),defl*(s*s-.584)+.078*sin(4*s+3*t+z)+.103*sin(t*2+a)+h))
   return V((x,0,z))+rot(y=buckle)@pos
  for s in [-1,1]:
   grid(63,8,lambda u,v:q(u,.013+.979*v,s*(.043+.026*v*v)),lambda u,v:tint(c,.962+.118*cos(u*11+3*v)+.046*cos(u*47)+.092*s),True,s==1)
  pipe([q(u,.986,0)for u in arcs(0,1,77)],lambda v:.082+.019*sin(6*tau*v+.4),tint(c,1.244),10,True)
  return q
 part('粗面内质网','左侧蓝色扁囊表面附着核糖体。分泌蛋白在合成时进入内质网腔，随后通过小囊泡转运。',(-2.527,-.414,.291),(-.677,0,-.417),sky,'resin')
 ribs=[]
 for i in range(5):
  z=.385*i-.816
  q=cis(-2.386+.114*sin(i),z,1.102,.774,'206cb9',-.353,.041*i-.102,i*.5)
  for j in range(14):
   u=rnd(0,1);v=rnd(.41,.958)
   ribs.append(q(u,v,.142))
  if i<4:
   for j in range(2):
    x=-2.813+.489*j
    curve([(x,.168,z),(x+.145,.179,z+.177),(x,.078,z+.39)],.101,'227abc',13,4)
 part('附着的核糖体','粗面内质网上的小颗粒是核糖体。它是合成蛋白质的场所，示意图将颗粒大小放大。',ribs[-3],(-.449,-.32,.833),'bb492a','pearl',minor=True)
 for i,p in enumerate(ribs):
  ball(p,(.064,.06,.056),'f5aa69',12,8)
  ball(p+Z*.055-Y*.014,(.081,.072,.063),'cd562f',14,9)
 part('高尔基体','紫色扁囊靠近内质网的一面接收来自内质网的物质，另一端产生的囊泡将货物送往不同去处。',(.027,-.724,.06),(.069,.181,.39),iris,'resin')
 for i in range(5):
  q=cis(.32+i*.062,.365*i-.88,1.144-.082*i,.809-.052*i,'9b4d98',.382,.398,i*.255)
  for j in range(4):
   u=rnd(.0,1);p=q(u,rnd(1.018,1.175),rnd(-.134,.166))
   swirlBall(p,rnd(.061,.138),'cf6fb3',14)
 part('运输囊泡','运输囊泡由膜围成，从内质网出芽后送达高尔基体。图中用醒目的绿色标记一份货物，用于追踪不同位置。',(-1.194,-.078,.117),(-.168,-.685,.651),'288974','ice')
 def vesicle(p,r):
  ball(p,r,'50c2aa',29,18,kind='ice')
  for j in range(2):ring(p,r,.019,'55bc88',34,6,rot(x=.572+j*.903,y=j*1.07)@Z,kind='resin')
  for j in range(9):
   a=2.3999*j;d=V((.127*cos(a),.083*sin(a),.041*sin(a*3)))
   granule(V(p)+d*(r/.243),.057*r/.243,'87bb23'if j%3 else'c5d641')
 vesicle((-1.196,-.07,.128),.269)
 part('分泌囊泡','经高尔基体加工和分选后，分泌囊泡运向细胞膜。两段运输由不同的囊泡承担。',(1.912,-.127,.291),(.299,-.423,.426),'07896e','ice')
 vesicle((1.921,-.19,.357),.268)
 part('细胞膜','细胞膜是细胞与外界的分界。囊泡膜与它融合后，内含的分泌物释放到细胞外。',(2.981,-.345,.954),(.313,.656,-.053),peacock,'pearl')
 for i in range(13):
  for j in range(7):
   y=.174*(j-3);z=.195*(i-6)
   if hypot(z,y)<.324:continue
   x=2.823+.072*sin(z*3+y)
   for s in [-1,1]:lipid((x+.249*s,y,z),X*s,.083,j)
 ring((2.786,0,0),.342,.081,'3abcbb',45,10,X,'resin')
 ring((2.972,0,0),.323,.054,'86d3c6',45,9,X,'resin')
 part('胞外分泌物','胞吐释放的是囊泡内的物质。膜与膜融合之后，囊泡膜成为细胞膜的一部分。这里以静止小颗粒标出细胞外一侧。',(3.711,.103,.145),(.714,-.187,.123),'598b18','resin',minor=True)
 for i in range(14):granule((rnd(3.292,3.896),rnd(-.39,.42),rnd(-.562,.519)),rnd(.037,.094),'94bd32')
 part('追踪标记','黄色标记只用于指示分泌蛋白所在的区域。移动进度，观察标记从一层膜结构到另一层膜结构的路径。',(-1.078,-.536,.318),(.063,-.81,-.213),rust,'resin',minor=True)
 granule((0,0,0),.123,'fc9919')
 ring((0,0,0),.161,.016,'ffdd6a',31,8,-Y,'gold')
 teach(o,'细胞器 内质网 高尔基体 分泌蛋白 胞吐 生物膜系统','一条典型分泌蛋白从内质网出发后，通常先被运向哪个结构？','内质网 → 运输囊泡 → 高尔基体 → 分泌囊泡 → 细胞膜。',['高尔基体','叶绿体','中心体'],'经内质网初步加工的分泌蛋白通常由囊泡运到高尔基体，随后再被分选和转运。',['指认左侧蓝色扁囊和附着的核糖体。','拖动黄色标记，比较前后两段囊泡。','到达细胞膜时，辨认细胞内外。'],[knob('routeC','运输进度',0,100,33,'%')],[['出发位置',dict(routeC=4,part=0)],['加工分选',dict(routeC=53,part=2)],['分泌物释放',dict(routeC=98,part=6)]],'拖动囊泡跟随路线 · 点选结构分层查看',first=3)



def cellFamilies():
 o=micro('cellFamilies','酵母菌与细菌 · 细胞核辨认',(.064,1.461,1),1.019,'高中')
 def boundary(loop,col,rim,edge):
  rows=[(.016,-.811),(.298,-.786),(.464,-.721),(.706,-.59),(.865,-.452),(.96,-.291),(1,.024),(.998,.097),(.981,.138),(.939,.164),(.916,.153),(.89,.104),(.89,.066),(.875,.043),(.861,.032),(.849,.026),(.803,.024)]
  profile(loop,rows,[tint(col,.83)]*2+[col]*5+[tint(col,1.224),rim,tint(rim,1.211),rim,tint(col,.701),edge,tint(edge,1.251),edge,tint(rim,.82),rim],105,False,grain)
  for j in range(6):
   v=.042+j*.042
   pipe([loop(a,.997-.136*j*j*.01,-v+.011*cos(a*14-3*j))for a in arcs(0,tau,119)],.0063,tint(col,1.42),5,True)
 def yeast(a,t,z):
  return V((-1.767+1.352*cos(a)*t+.171*t*sin(a),1.716*t*sin(a),1.307*z+.047*t*sin(a*3+.8)))
 def bac(a,t,z):
  p=V((.932*sgnp(cos(a),.837)*t,1.924*sgnp(sin(a),.642)*t,z))
  return V((1.571,0,0))+rot(z=-.518)@p
 part('酵母菌细胞壁','左侧为酵母菌的剖面。它属于单细胞真菌，细胞壁内侧还有细胞膜。对照右侧时，注意细胞核的有无。',yeast(3.501,1,-.071),(-.437,.072,-.414),rust,'resin')
 boundary(yeast,'cc692e','ecb153','bf5c24')
 for j,(x,y,z) in enumerate([(-2.718,1.596,-.117),(-3.042,1.234,-.178)]):
  r=[.544,.308][j]
  swirlBall((x,y,z),(r,r*1.174,r),'e18641',29)
 for j in range(3):ring((-2.574,1.25,-.121+j*.043),.423-.011*j,.027,'ffd683',38,7,V((-.611,.658,.308)),kind='pearl')
 part('酵母菌细胞质','切面内可见大液泡和线粒体等。两幅模型分别放大，图中大小不可直接用来比较实际尺寸。',(-2.129,-1.148,.192),(-.399,.139,.241),honey,'wax',minor=True)
 grid(97,13,lambda u,v:yeast(tau*u,.848*v,.019+.021*cos(17*u+4*v)),tint2('f3bd67'),True,True)
 for _ in range(106):
  a=rnd(0,tau)
  bead(yeast(a,rnd(.341,.815),rnd(.047,.151)),rnd(.017,.044),R.choice(['c96e45','e8a241','e1671e','ffdb71','367069']))
 swirlBall((-2.191,.495,.188),(.614,.648,.462),'4ebec1',41)
 for x,y in [(-2.301,-.416),(-1.801,-1.094),(-1.174,.761),(-2.347,-.846)]:
  organelle((x,y,.183),.224)
 part('有膜包围的核','酵母菌的细胞核有核膜包围，属于真核细胞。中央较深的圆形结构表示核仁。',(-1.397,-.374,.518),(-.171,-.451,.951),iris,'resin')
 p=V((-1.41,-.317,.304))
 grid(55,21,lambda u,v:p+V((.524*cos(u*tau)*sin(1.969*v),.536*sin(u*tau)*sin(1.969*v),-.463*cos(v*1.969))),tint2('8f548e'))
 ring(p+Z*.176,.488,.029,'f190d3',55,8,Z,kind='pearl')
 for i in range(36):
  t=i*tau/36;v=[1.055,1.459][i%2]
  q=p+V((.529*cos(t)*sin(v),.539*sin(t)*sin(v),-.464*cos(v)))
  d=q-p;ring(q,.032,.009,'edd5a2',12,5,d)
 swirlBall(p-Z*.043,.216,'87206e',26)
 for i in range(4):
  pipe([p+V((cos(t)*(.281+.119*sin(9*t+i)),sin(t)*(.339+.073*cos(8*t+i)),.081*i-.089+.057*cos(5*t)))for t in arcs(0,tau,84)],.011,'c4529a',6,True)
 part('细菌细胞壁','右侧以具有细胞壁的杆状细菌为示例。两侧都有细胞膜、细胞质和核糖体，仅凭外形或细胞壁不能判断有没有细胞核。',bac(-.225,1,.071),(.496,.132,-.396),peacock,'resin')
 boundary(bac,'138892','53cebe','27789b')
 for j in range(53):
  t=rnd(0,tau)
  q=bac(t,1,-.049);d=q-bac(t,.771,-.049)
  curve([q,q+d*.312+Z*.027,q+d*.536+Z*.051+X*.064],lambda u:.014*(1.15-u),'0f8b8d',6,5)
 part('细菌细胞质','浅色小颗粒表示核糖体。右侧细胞没有由核膜包围的细胞核，仍含有遗传物质。',bac(-1.029,.659,.113),(.392,.098,.284),'39798d','wax',minor=True)
 grid(86,18,lambda u,v:bac(tau*u,.863*v,.031+.012*cos(7*u-9*v)),tint2('68cbb9'),True,True)
 for i in range(121):
  pos=bac(rnd(0,tau),rnd(.566,.827),rnd(.08,.146))
  bead(pos,rnd(.019,.043),R.choice(['c1ea9f','f8c869','6b9f7a','d36b59','edf5c2']))
 part('拟核区','细菌的遗传物质主要位于拟核区，它没有核膜包围。这是对照两种细胞时最重要的差异。',(1.565,.174,.436),(.363,-.472,1.041),'9b365e','resin')
 def cord(t):
  return V((1.571,0,.237))+rot(z=-.518)@V((.337*sin(15*t)+.093*cos(7*t),.981*cos(t)+.231*sin(14*t),.121*sin(7*t)+.058*cos(17*t)))
 for j,c in [(1,'8f325c'),(-1,'c44776')]:
  pipe([cord(t)+V((.026*cos(47*t)*j,.023*sin(47*t)*j,.024*cos(47*t)*j))for t in arcs(0,tau,426)],.026,c,8,True)
 part('鞭毛','有些细菌具有鞭毛。这里画出一根长鞭毛，只用于辨认结构。并非所有细菌都有鞭毛。',(.093,-2.096,.053),(.31,-.781,.311),peacock,'pearl',minor=True)
 p=bac(-pi/2,1,-.037)
 curve([p,p+V((-.157,-.348,-.086)),p+V((-.511,-.495,-.103)),p+V((-.792,-.431,.091)),p+V((-1.084,-.364,.062)),p+V((-1.384,-.615,-.089)),p+V((-1.713,-.729,.066))],lambda v:.031*(1-.726*v),'297a81',9,7)
 teach(o,'酵母菌 细菌 真核 原核 拟核 细胞壁 细胞核','观察左右两个单细胞时，哪项是区分真核与原核最直接的依据？','有无由核膜包围的细胞核，是区分这两类细胞的关键。',['是否有核膜包围的细胞核','是否有细胞壁','细胞形状是否像球'],'这两个示例都有细胞壁，细胞形态也各不相同。左侧有核膜包围的核，右侧没有。',['比较两侧外层，找出相似处。','将两侧内部的关键结构一起抬起。','分别单独放大有膜的核和拟核区。'],[knob('liftQ','抬起对比',0,100,15,'%')],[['外层对照',dict(part=3,liftQ=0)],['比较核区',dict(part=5,liftQ=86)]],'向上拖动核区同时抬起 · 双击放大观察',first=2)



def neuronTree():
 o=micro('neuronTree','神经元 · 树突、轴突和髓鞘',(-.141,.326,1),1.059,'初中','人体')
 C=V((-1.983,0,.033))
 def sprig(a):return V((cos(a),.156*sin(a*3),sin(a)))
 part('胞体','这里含有细胞核和主要的细胞器。模型展示一种多极神经元，各类神经元的外形会有差别。',C-Y*.478,(-.111,0,.684),'d67524','resin')
 def soma(u,v,p):
  x,y,z=p
  return x+.046*sin(z*15)*x,y*(1+.068*sin(x*11+z*7)),z+.063*cos(x*14+z*6)*z
 ball(C,(.596,.486,.579),tint2('f3933e'),48,35,warp=soma)
 nucleus=C+V((-.086,-.309,.056))
 swirlBall(nucleus,.365,'8c4585',33)
 granule(nucleus-Y*.289,.125,'6a2769')
 for i in range(12):
  a=tau*i/12
  t=C+sprig(a)*.419+V((.007,-.322,.003))
  bead(t,.04,'cf4c28')
  if i%2==0:
   for k in [0,1]:
    u=t+Y*k*.049
    curve([u-Z*.056,u+V((.046,.007,.016)),u+X*.006+Z*.054],.014,'b86724',6,5)
 part('树突','多分支的突起扩大了与其他神经元建立联系的范围。许多信号先在树突或胞体处被接收。',(-2.772,-.23,1.102),(-.686,.056,.36),rust,'resin')
 def twig(p,dir,d,r,level):
  side=Y.cross(dir).normalized()*rnd(-1,1)
  h=V((0,rnd(-.31,.311),0))
  tip=p+(dir+h)*d
  mid=p+(dir*.362+side*.093+h*.644)*d
  q=p+(dir*.725-side*.067+h*.61)*d
  curve([p,mid,q,tip],lambda t:r*(1-.554*t),lambda u,v:mix('d66120','ffc365',.215+.48*v),10 if level>1 else 7,4)
  if level>1:
   for a in [1,-1]:
    v=(dir*.878+Y.cross(dir).normalized()*rnd(.315,.888)*a+Y*rnd(-.265,.213)).normalized()
    twig(tip,v,d*rnd(.585,.851),r*.543,level-1)
   if level==3:
    twig(mid,(dir*.488+Y.cross(dir)*.66).normalized(),d*.447,r*.416,2)
  else:
   bead(tip,r*.932,'f09335')
   for u in [.244,.611]:
    s=mid.lerp(q,u)
    v=s+Y.cross(dir).normalized()*(u-.425)*.206
    bar(s,v,.008,'db7626',6);bead(v,.014,'ffa76b')
 for j in range(8):
  a=.968+j*.626+(.047 if j%2 else-.022)
  u=sprig(a).normalized()
  twig(C+.279*u,u,rnd(.494,.702),.163,4)
 part('轴突','从胞体伸出的一条长突起。图中的亮点标示信号传播的先后，神经信号并不是一颗沿管移动的实物。',(-.771,-.173,.046),(.062,-.234,-.466),'d97926','pearl')
 def port(x):return V((x,.039*sin(2.4*x),.133*sin(1.637*x)+.025*cos(6*x)))
 pts=[C+X*.128,C+X*.463,V((-1.312,0,-.085)),port(-1.092)]+[port(x)for x in arc(-.822,2.75,31)]
 curve(pts,lambda t:.103+.254*exp(-31*t),'e26b21',16,4)
 for j in range(5):
  a=j*tau/5
  pipe([port(x)+V((0,.104*cos(a+x*.7),.101*sin(a+x*.7))) for x in arc(-1.061,2.713,98)],.011,'ffc550',6)
 part('髓鞘','髓鞘像多层包裹在轴突外面的套管。把它抬起，能看到套管之间有短小的间隔。',(.23,-.153,.194),(.14,.208,.767),sky,'resin')
 for j in range(4):
  x=-1.04+j*.88;A=port(x);B=port(x+.721)
  axis=B-A;basis=align(axis)
  for m in range(3):
   r=.159+.049*m
   p=A.lerp(B,.5)
   L=axis.length*.5-.028*m
   rows=[(r-.038,-L+.011),(r-.01,-L),(r,-L+.029),(r,.268-.032*m),(r-.012,L-.011),(r-.023,L),(r-.035,L-.016),(r-.041,-L+.014)]
   lathe(p,rows,tint2(['59b7be','9ddaba','5cada9'][m],.04),39,axis,'resin',phi=-1.042 if j==2 else 0,span=tau-1.375 if j==2 else tau,finishEnds=j==2)
  for s in [1,-1]:
   p=A.lerp(B,.5)+s*axis*.376
   if j!=2:ring(p,.25,.015,'d0edd8',33,7,axis,'pearl')
  if j!=2:
   q=A.lerp(B,.534)+V((0,-.216,.098))
   ball(q,(.159,.084,.094),tint2('4e84a5'),17,10)
  for delta in [.16,.285,.705,.818]:
   vis=arc(.47,tau-1.176,34)if j==2 else arc(0,tau,38)
   pipe([A.lerp(B,delta+.026*sin(t*4))+basis@V((.253*cos(t),.253*sin(t),0))for t in vis],.0064,'367e90',6)
 part('郎飞结','相邻髓鞘之间露出的短段叫郎飞结。有髓神经纤维上的动作电位在结区依次再生。',port(.635)+V((0,-.136,0)),(-.047,-.276,-.248),'c84328','resin',minor=True)
 for j in range(3):
  x=-.242+j*.88;d=port(x+.037)-port(x-.037)
  for h in [-.034,.026]:ring(port(x+h),.111,.016,'ce5013',23,7,d)
 part('轴突末梢','轴突末端分支，膨大处是与其他细胞传递信息的部位。结合突触教具看两个细胞间的联系。',(3.169,-.118,.363),(.721,-.101,.056),'b83b35','resin')
 for j in range(5):
  a=j/4
  p=port(2.741);t=V((3.276+.274*sin(3*a),.179*cos(a*7),(a-.5)*1.582))
  mid=p.lerp(t,.519)+V((0,-.031,.15*cos(6*a)))
  curve([p,mid,t],lambda u:.067-.03*u,'ed8227',11,8)
  for s in [1,-1]:
   q=t+V((rnd(.242,.436),.191*s,(a-.5)*.41+.136*s))
   curve([mid.lerp(t,.635),t,q],.024,'d46516',8,6)
   ball(q,(.117,.092,.077),'df482c',19,11,rot(y=-.531*s))
   for i in range(3):bead(q+V((.064*sin(i*3),-.081,.047*cos(i*3))),.016,'ffcd63')
 part('传导示意','绿色标记只表示当前信号到达的位置。示意节奏减慢，轴突长度也经过压缩。',(-1.239,-.24,.044),(.211,-.582,.089),pine,'resin',minor=True)
 granule((0,0,0),.123,'7ccf18')
 ring((0,0,0),.141,.011,'ebff79',29,7,Y,'pearl')
 teach(o,'神经元 神经细胞 轴突 轴突末梢 郎飞结 树突 髓鞘 兴奋传导','这类神经元中，将神经冲动传离胞体的长突起是哪一个？','常见传递方向为树突或胞体接收信息，轴突传导，轴突末梢传出信息。',['轴突','细胞核','髓鞘'],'轴突传导神经冲动，髓鞘包在部分轴突外侧，胞体包含细胞核。',['点树突，查看多级分支。','抬起髓鞘，看它和轴突的位置关系。','拖绿色标记到末梢，辨认信号的传递方向。'],[knob('signalV','信号示意',0,100,34,'%'),knob('liftV','抬起髓鞘',0,100,16,'%')],[['起始位置',dict(signalV=0,part=1)],['辨认郎飞结',dict(signalV=60,liftV=58,part=4)],['到达末梢',dict(signalV=100,part=5)]],'拖标记看传导 · 向上拖髓鞘 · 双击查看分支',first=2)



def erythrocyte(p,r=1,mat=None,cut=False):
 # Paired concave surfaces joined continuously at the equator.
 p=V(p);mat=mat or M.Identity(3)
 def pt(u,v):
  t=(v-.5)*pi;a=u*tau;rho=cos(t)
  z=(.128+.794*rho*rho-.298*rho**4)*sin(t)
  return p+mat@V((r*rho*cos(a),r*rho*sin(a),r*z))
 grid(43 if cut else 51,33,lambda u,v:pt(u*.5 if cut else u,v),lambda u,v:mix('b90f26','fe5933',.149+.574*sin(pi*v)**2+.087*sin(12*pi*u+v)),not cut,kind='resin')
 if cut:
  def cross(t,h):
   x=sin(t);d=(.128+.794*x*x-.298*x**4)*cos(t)
   return p+V((r*x,0,r*d*h))
  grid(80,9,lambda u,v:cross(pi*(u-.5),2*v-1),lambda u,v:mix('96233e','ff8054',.354+.429*abs(2*v-1)),False,kind='wax')
  for h in [-1,1]:pipe([cross(t,h)for t in arc(-pi/2,pi/2,74)],.017,'ffb070',8,kind='pearl')
def bloodFilm():
 o=micro('bloodFilm','血液成分 · 形态对照',(-.182,.997,1),1.047,'初中','人体')
 C=V((-1.922,-.534,.197));B=V((.489,.447,.389))
 part('红细胞','成熟的人体红细胞呈双面凹的圆盘状，通常没有细胞核。切到侧剖可以看到中央较薄，边缘较厚。',C+Z*.234,(-.617,-.363,.613),'c7281f','resin')
 o.variant=0;erythrocyte(C,.927)
 o.variant=1;erythrocyte(C,.927,cut=True);o.variant=None
 part('其他红细胞','红细胞内的血红蛋白参与氧的运输。附近几枚红细胞取向不同，注意圆盘中央的浅凹。',(.011,-1.553,.028),(-.26,-.518,-.267),'db3726','resin',minor=True)
 for x,y,z,r,a,b in [(-2.446,1.07,.006,.638,.187,-.556),(-1.312,1.427,.336,.758,.39,.707),(-.115,-1.389,.109,.68,.41,-.172),(2.188,1.085,.166,.716,-.812,.506)]:
  erythrocyte((x,y,z),r,rot(x=a,y=b))
 part('白细胞','图中选取一种具有分叶核的白细胞作示例。白细胞种类很多，外形不都相同，都与机体防御等功能相关。',B+V((.824,-.171,.143)),(.043,.116,-.219),sky,'pearl')
 def wall(t,r,z):
  k=1+.043*cos(t*7+z*2)+.044*sin(t*5-z*8)+.022*sin(24*t+.317)
  return B+V((r*cos(t)*k,r*sin(t)*k,z+.059*r*sin(t*4)))
 rows=[(.018,-.889),(.275,-.856),(.579,-.715),(.798,-.562),(.99,-.236),(1.013,-.011),(.989,.236),(.946,.38),(.879,.421),(.837,.377),(.793,.19),(.477,.152),(.141,.151),(.003,.171)]
 profile(wall,rows,['368599','4597ac','71abb4','7fbec6','73bec1','77bcc9','a7d8d3','cdeace','cdf4d8','93cecb','8cafbd','698cba','6899ab','76a3bc'],108,False,grain)
 for j in range(311):
  t=rnd(0,tau);a=rnd(-1.37,.345);s=rnd(.026,.093);r=cos(a)
  q=wall(t,r,sin(a)*.961)
  ball(q,(s,s*.9,s*1.011),R.choice(['abd7ce','8bcfd8','68b5c7','93cbcf','bcd6db']),8,5)
 for j in range(98):
  t=rnd(0,tau)
  p=wall(t,rnd(.137,.811),rnd(.159,.282))
  bead(p,rnd(.014,.046),R.choice(['f29e53','98b5d2','c9ebd2','f3c278','6872a3']))
 part('分叶核','这里以中性粒细胞为例。紫色部分虽分成几叶，叶片之间仍由细丝相连，属于同一个细胞核。',B+V((-.21,-.127,.697)),(.046,.497,.676),iris,'resin')
 lobes=[]
 for j in range(3):
  t=tau*j/3+.41
  d=B+V((.367*cos(t),.351*sin(t),.338+.061*j))
  ball(d,(.251,.446,.271),tint2(['733986','824090','76408f'][j]),35,23,rot(z=t),.846)
  for i in range(24):
   a=rnd(0,tau);b=rnd(-.12,1.431)
   q=d+rot(z=t)@V((.249*cos(a)*cos(b),.443*sin(a)*cos(b),.271*sin(b)))
   bead(q,rnd(.012,.025),'ba75ba')
  if j:curve([lobes[-1],B+V((cos(t-1.047)*.542,sin(t-1.047)*.541,.486)),d],.038,'8e4b8b',9,5)
  lobes.append(d)
 part('血小板','比红细胞小的细胞碎片，参与止血。示意图区分了圆片状和带有少量突起的外形。',(2.198,-.754,.513),(.618,-.514,.372),rust,'pearl')
 for j,(x,y,z,s)in enumerate([(1.441,-.912,.283,.221),(2.189,-.689,.373,.292),(2.862,-.264,-.057,.216),(1.921,-1.266,.186,.159),(1.093,-1.496,.073,.153)]):
  p=V((x,y,z))
  ball(p,(s,s,s*.526),'df8631',26,17,rot(y=.519*j),warp=lambda u,v,q:V(q)*(1+.089*sin(17*u+8*v)*sin(v*pi)))
  crumbs(p,(s*.875,s*.87,s*.495),['ffcf62','b77235','ffe59e'],14,(.027,.041))
  if j==1:
   for h in range(7):
    t=h*tau/7;d=V((cos(t),sin(t),.216))*s
    curve([p+.529*d,p+1.091*d+Z*.048,p+1.227*d+Z*.106,p+1.427*d+Z*.082],lambda u:.043-.025*u,'e5a139',8,4)
 part('血浆','淡黄色部分代表液体环境，血细胞悬浮于其中。为了看清形态，模型特意减少了数量，不能据此推算各成分占比。',(-.537,1.911,-.616),(0,0,-.574),'be801a','ice',minor=True)
 def plasma(t,r,h):return (3.417*r*sgnp(cos(t),.847),2.307*r*sgnp(sin(t),.817),h+.095*r*cos(t*3))
 profile(plasma,[(.011,-.92),(.85,-.867),(.966,-.777),(1,-.663),(.991,-.609),(.854,-.556),(.126,-.553),(.003,-.551)],['efb04e','f6d283','fbc947','fed882','fff0a6','ffde81','fddd92','fee5a3'],119,False)
 for i in range(97):
  t=rnd(0,tau)
  bead(plasma(t,sqrt(rnd(.07,.916)),rnd(-.521,-.286)),rnd(.012,.045),R.choice(['e7ab4c','efce8d','e9d294']))
 teach(o,'血浆 红细胞 白细胞 血小板 血液组成 形态观察','哪一种成分呈双面凹圆盘状，成熟后通常没有细胞核？','人体血液包含血浆和有形成分。这里以红细胞、中性粒细胞和血小板为例。',['成熟红细胞','中性粒细胞','血浆'],'成熟人体红细胞中央较薄、边缘较厚。中性粒细胞含有分叶核。',['转动红细胞，看侧面和正面的不同。','点白细胞，再抬起紫色的分叶核。','找到较小的血小板，比较几种形状。'],[knob('tiltR','红细胞转角',-90,90,23,'°'),knob('raiseN','分叶核分离',0,100,0,'%'),pick('cutR','红细胞外观',['完整','剖开'])],[['红细胞正面',dict(tiltR=44)],['双面凹侧影',dict(tiltR=-45,cutR=1)],['查看分叶核',dict(raiseN=94,part=3)]],'拖红细胞看凹面 · 上拖分叶核 · 点血小板放大观察')



def airwayCilia():
 o=micro('airwayCilia','气管内壁 · 纤毛协作',(.378,.449,1),1.048,'初中','人体')
 def arch(x,y=0):return .153*sin(x*1.316)+.038*sin(y*4+.3*x)
 def slab(shape,h,rise,col,side,layer=.32):
  def q(t,v):
   x=shape[0]*v*sgnp(cos(t),.37);y=shape[1]*v*sgnp(sin(t),.379)
   return x,y,h+arch(x,y)
  def path(t,v,z):
   x,y,s=q(t,v)
   return(x,y,s+z+rise)
  profile(path,[(.012,-layer),(.389,-layer),(.729,-layer),(.923,-layer),(1,-layer+.062),(1,-.066),(.996,-.021),(.96,0),(.841,0),(.611,0),(.393,0),(.017,0)],[side]*4+[tint(side,1.124),col,tint(col,1.178),col]+[col]*4,127,False,grain)
 part('基底区域','气道上皮下方的支持结构。细胞的排列高度并不一致，示意图用不同颜色标出细胞核。',(1.916,-1.013,-1.226),(.141,-.061,-.647),crimson,'wax',minor=True)
 slab((2.796,1.159),-1.139,0,'eb9e87','be5275',.479)
 for i in range(29):
  x=rnd(-2.111,2.111);y=rnd(-.821,.863)
  pts=[]
  for j in range(6):
   x1=x+.406*(j/5-.5);y1=y+.126*sin(i+j*.593)
   pts.append((x1,y1,arch(x1,y1)-1.121))
  curve(pts,.019,'a33f5b',7,4)
 for j in range(7):
  x0=rnd(-2.281,1.829);L=rnd(.12,.61)
  q=[(x0+L*t,-1.141,-1.31+arch(x0+L*t,-1.141)+.082*sin(3.61*t+j))for t in arc(0,1,13)]
  brush(q,.023,'ad3153',7)
 part('纤毛细胞','长柱状上皮细胞的游离端朝向气道腔，顶部有许多能运动的纤毛。',(-1.789,-.994,-.027),(-.114,.124,-.181),'be674e','pearl')
 locks=[];goblets=[];kernels=[]
 for k in range(3):
  for j in range(11):
   x=(j-5)*.464+(k%2)*.077;y=(k-1)*.65
   z=arch(x,y)
   g=(j,k)in[(3,0),(8,0),(6,1),(1,2),(9,2)]
   if g:
    goblets.append((x,y,z));continue
   col=R.choice(['ffb993','e08c70','f59983','fbb795','ee8d78'])
   f=rnd(.93,1.14)
   def pt(u,v):
    r=max(.001,sin(pi*v))**.135
    return (x+.229*sgnp(cos(tau*u),.51)*r+.036*sin(8*v+3*k),y+.314*r*sgnp(sin(tau*u),.614),z-1.116+1.804*v+.039*sin(7*u)*r)
   grid(19,14,pt,lambda u,v:tint(col,.96+.126*v+.078*sin(u*23+v*4)))
   i0=-.378-(j%3)*.094+rnd(-.146,.157)
   kernels.append((x,y-.211,z+i0))
   p=V((x,y,z+.691))
   ball(p,(.249,.312,.113),tint2('efb995'),16,9,e=.558)
   for h in range(12):
    pt1=p+V((rnd(-.188,.182),rnd(-.25,.266),rnd(.059,.107)))
    locks.append(pt1)
 part('纤毛','许多相邻纤毛有节律地摆动，推动覆盖在上方的黏液向咽部移动。这里用起伏的波形表示摆动的先后。',(1.857,-.584,1.157),(.211,.127,.886),peacock,'resin')
 for p in locks:
  L=rnd(.279,.381);a=rnd(-.074,.063)
  curve([p,p+Z*(L*.327)+X*.014,p+Z*(L*.749)+X*.058+Y*a*.441,p+Z*L+X*.029+Y*a],lambda u:.022*(1-.546*u),lambda u,v:mix('347d91','7fe0da',v),6,4)
  bead(p,.029,'6fc5b6')
 part('杯状细胞','这些细胞顶部膨大，能分泌黏液。在外观上，可由顶部浅蓝色的小颗粒和较窄的下端辨认。',(-.914,-.942,.187),(-.576,-.381,.428),sky,'resin')
 for x,y,z in goblets:
  p=V((x,y,z))
  lathe(p,[(.023,-1.106),(.157,-1.058),(.159,-.87),(.137,-.573),(.16,-.394),(.232,-.238),(.272,.148),(.244,.527),(.197,.694),(.143,.71),(.106,.624),(.019,.547)],tint2('49aabd'),24)
  for j in range(32):
   t=rnd(0,tau);a=rnd(-.146,.726)
   d=V((.188*cos(t),.198*sin(t),a))
   ball(p+d,rnd(.054,.099),R.choice(['a8e5e6','95dddf','bae7e9','6dcccd']),9,6,kind='pearl')
  kernels.append((x,y-.127,z-.762))
 part('黏液层','浅青色的薄层可黏住部分灰尘。它在纤毛共同推动下移动，颜色和厚度均为示意。',(1.598,.461,1.251),(0,.286,1.368),peacock,'ice')
 slab((2.648,1.009),1.251,0,'92deda','64c6cc',.138)
 for j in range(32):
  x=rnd(-2.322,2.171);y=rnd(-.896,.782)
  ball((x,y,arch(x,y)+1.251),(.141,.091,.048),'aadee2',9,6)
 part('附着的微粒','这一簇棕黄色小点示意黏液黏住的灰尘。拖进度条，比较微粒和固定细胞的位置变化。',(-1.829,-.179,1.401),(-.042,.238,1.508),rust,'rock')
 for j in range(17):
  p=V((-1.932,-.213,1.339))+V((rnd(-.284,.249),rnd(-.161,.242),rnd(-.038,.101)))
  ball(p,rnd(.034,.097),tint2(R.choice(['7f472a','da8a25','8c5647'])),11,7,e=.658)
 part('细胞核','紫色细胞核高低错落，便于辨认柱状细胞的范围。这不是依据细胞核高度划分的多层结构。',kernels[7],(.369,-.694,.083),iris,'resin',minor=True)
 for p in kernels:
  ball(p,(.13,.135,.218),tint2('974379'),17,11,rot(y=rnd(-.228,.255)))
  bead(V(p)+V((.043,-.123,0)),.052,'803464')
 teach(o,'呼吸道 气管 纤毛 柱状上皮 杯状细胞 黏液','正常情况下，气管表面的纤毛摆动把黏液推向哪里？','杯状细胞分泌黏液，纤毛配合摆动将黏液和附着的微粒向咽部输送。',['向咽部','向肺泡深处','向气管壁内'],'在气管中，正常的纤毛清除方向朝向咽部。',['沿横切面找出带纤毛的细胞。','点杯状细胞，观察顶部的颗粒。','拖动黏液上的棕色微粒，观察纤毛怎样协作。'],[knob('sweepT','输送进度',0,100,24,'%')],[['起点',dict(sweepT=0,part=5)],['到咽部方向',dict(sweepT=100,part=2)],['分辨上皮',dict(layer=64,part=3)]],'拖微粒看向咽部运动 · 点选细胞 · 双击纤毛放大',first=2)



def logSlab(p=(0,0,-.629),L=5.213,d=1.677,h=1.142):
 a=V(p);r1=.5*d;r2=.5*h
 def pt(x,t,r=1):
  k=r*(1+.046*sin(9*t+2.1*x)+.024*sin(19*t+x)+.024*sin(31*t)+.009*cos(47*t+3*x))
  return a+V((L*(x-.5)+.017*sin(16*t)+.033*sin(6*t+x),r1*k*sgnp(cos(t),.543),r2*k*sgnp(sin(t),.462)-.036*cos(11*x)))
 grid(124,24,lambda u,v:pt(v,tau*u),lambda u,v:tint('854722',.948+.252*sin(43*tau*u+.327*tau*v)+.199*sin(25*tau*u+3.117*v)),kind='wood')
 for j in range(67):
  t=j*tau/67
  k=rnd(.32,.92)
  brush([pt(u,t+.022*sin(u*9+t)+.012*cos(11*t+28*u),1.027)for u in arc(k-.313,k+.071,23)],rnd(.011,.043),R.choice(['6b3b27','68391c','a56030','af693d','c78152']),6,'wood')
 for x in [0,1]:
  grid(119,9,lambda u,v:pt(x,tau*u,.001+.998*v),lambda u,v:tint('d6a163',.83+.144*sin(tau*u*13+v*13)+.134*sin(122*v)),True,x==1,kind='wood')
  for j in range(10):pipe([pt(x,a,(j+1)*.089+.021*cos(3*a)+.012*sin(7*a))for a in arcs(0,tau,92)],.011,'a75626',6,True,kind='wood')
  for t in [1.253,3.699,4.527]:brush([pt(x,t+.054*sin(u*27),u)for u in arc(.241,.913,31)],.019,'713314',6,'wood')
def toadHat(x,y,z,r,c,tilt=.03,lean=0,openSide=False,n=1):
 def q(t,u,h):
  k=u*(1+.041*sin(t*5)+.011*sin(t*18+2*u))
  f=h+u*(.076*cos(4*t)+.057*sin(7*t)+.013*cos(35*t))
  return V((x,y,z))+rot(x=tilt,y=lean)@V((r*k*cos(t),r*k*sin(t),r*f))
 rows=[(.001,.662),(.208,.641),(.372,.607),(.619,.493),(.785,.373),(.906,.229),(.99,.116),(1,.033),(.978,.006),(.917,.012),(.791,.103),(.596,.175),(.219,.207),(.018,.204)]
 col=[tint(c,1.26),tint(c,1.181),tint(c,1.059),c,tint(c,.941),tint(c,.81),tint(c,.71),'dba46b','f1d29f','eed8ad','f3dbb8','eacba4','edc784','ffdda5']
 profile(q,rows,col,128 if n==1 else 58,True,grain)
 for j in range(int(51*n)):
  a=tau*j/51/n
  brush([q(a+.02*sin(u*7+j),u,.667-.421*u*u-.114*u**4+.008)for u in arc(.479,.918,12)],r*.0048,tint(c,1.457),5,'pearl')
 for i in range(int(81*n)):
  t=rnd(0,tau);v=rnd(.103,.834);h=.662-.412*v*v-.145*max(0,v-.38)**1.15
  u=rnd(.006,.021)
  ball(q(t,v,h),(u*r,.71*u*r,.339*u*r),'f6cd83',8,5)
 return q
def fungusStem(a,b,w):
 a=V(a);b=V(b)
 def pt(t,v):
  k=w*(.969-.26*v+.151*cos(5*v)+.029*sin(13*t+v*5))
  return a.lerp(b,v)+V((k*cos(t)+.073*sin(6*v)*w,k*sin(t),0))
 grid(39,21,lambda u,v:pt(u*tau,v),lambda u,v:tint('e7c590',1.017+.113*cos(9*u*tau+v*4)+.013*sin(14*v)))
 for t in arcs(0,tau,28):
  brush([pt(t+.049*cos(5*v+t),v) for v in arc(.053,rnd(.68,.936),18)],w*.048,R.choice(['dc995a','f9e8c4','cd9858']),6)
def forestFungi():
 o=micro('forestFungi','蘑菇 · 子实体与菌丝体',(.477,.389,1),1.041,'初中','微生物')
 part('枯木','以生长在枯木上的腐生真菌为例。这里的木材为它提供有机物。并非所有真菌都以枯木为食。',(2.437,-.24,-.603),(.003,0,-.722),'855232','wood',minor=True)
 logSlab()
 for j in range(77):
  x=rnd(-2.201,2.213);y=rnd(-.733,.692)
  if abs(x+.41)<.598 and y<.098:continue
  p=V((x,y,-.068-.053*abs(y)))
  ball(p,(.109,.118,rnd(.033,.087)),R.choice(['536831','709128','8f9e39','374b1c']),11,7,kind='rock')
  for i in range(2):
   q=p+V((rnd(-.094,.09),rnd(-.074,.06),0))
   bar(q,q+Z*rnd(.041,.151),.012,'80aa35',6,'pearl')
 part('菌丝体','大量分枝的菌丝组成菌丝体。腐生真菌分解环境中的有机物，再吸收其中的养分。这里把内部延伸的细丝放到切面上显示。',(-.388,-.971,-.394),(.113,-.597,-.111),'ac7f35','pearl')
 def path(x,z,dx,dz,r,n):
  ex=min(2.44,max(-2.412,x+dx));ez=min(-.106,max(-1.164,z+dz))
  if abs(ex-x)+abs(ez-z)<.012:return
  pts=[(lerp(x,ex,t)+.012*cos(7*t),-.91-.025*sin(6*t+x),lerp(z,ez,t)+.029*sin(8*t+2*z))for t in arc(0,1,16)]
  pipe(pts,lambda u:r*(1-.534*u),'ffdda1',7)
  if n>1:
   for tt in [1,-1]:path(ex,ez,dx*.643+tt*.25*dz,dz*.48+tt*.233*dx+.072*cos(n*4+ex),r*.687,n-1)
 for j in range(11):
  t=(j-5)/5
  x=-.371+j*.071
  curve([(x,-.184,.236),(x+.125*t,-.413,.018),(x+.26*t,-.809,-.141),(x+.338*t,-.909,-.241)],.033,'ffdc99',8)
  path(x+.331*t,-.228,t*rnd(.614,1.161),rnd(-.429,-.137),.026,4)
 part('菌柄','支撑上方的菌盖，和菌盖一起构成肉眼常见的子实体。它并不是植物的茎。',(-.198,-.331,1.007),(-.156,.024,.184),'95573a','pearl')
 fungusStem((-.091,.011,-.117),(-.332,-.014,1.809),.382)
 part('菌盖','上方撑开的伞状部分。把菌盖抬起来，观察下方呈放射状的结构。',(-.645,-.753,2.241),(-.291,0,1.121),rust,'resin')
 q=toadHat(-.351,0,1.689,1.531,'bd5720',-.164,.181)
 part('菌褶','伞盖下排列着许多放射状薄片。在这类蘑菇中，菌褶表面是形成孢子的部位。',(.28,-1.093,1.626),(.251,0,.655),'b46828','pearl')
 for i,t in enumerate(arcs(0,tau,85)):
  l=.207 if i%2 else .451
  def pt(u,v):
   a=t+.016*cos(9*u+3*t);w=l+u*(.953-l)
   return q(a,w,.211-.215*w*w-v*.189*sin(pi*u)**.465)
  grid(15,3,pt,lambda u,v:mix('c79961','ffe5ae',v*.856+.14*sin(4*u+i)),False,False)
  pipe([pt(k,1)for k in arc(.001,.998,19)],.013,'f2d5a3',6)
 part('相邻子实体','长在同一段枯木上的多个子实体，不能只按可见伞盖数量判断有多少独立的真菌个体。',(1.658,-.507,.976),(.633,-.194,.186),crimson,'resin',minor=True)
 for x,y,z,w,s in [(1.506,-.219,.704,.749,.162),(-1.814,.156,.63,.604,-.341),(-1.344,-.478,.271,.391,-.164),(2.128,.261,.372,.357,.324)]:
  fungusStem((x,y,-.136),(x+s,y,z+.083),w*.247)
  q=toadHat(x+s,y,z,w,R.choice(['b84a16','ca6525','de7623']),-.129,s,n=.533)
  for t in arcs(0,tau,32):brush([q(t,u,.171-.179*u*u)for u in arc(.213,.961,11)],w*.022,'efd397',6)
 teach(o,'真菌 蘑菇 菌丝体 分解者 异养生物 腐生','图中埋在枯木里、主要负责吸收养分的是哪部分？','可见的伞状部分属于子实体，大量细长菌丝构成的菌丝体参与吸收养分。',['菌丝体','菌盖','菌褶'],'菌丝体分布在基质中，腐生真菌可分解枯木等有机物并吸收养分。',['点木材正面的浅色网络。','抬高主菌盖，比较下方的放射状菌褶。','将子实体和菌丝体分层对照。'],[knob('capF','菌盖上移',0,100,0,'%'),knob('flipF','翻看菌褶',0,100,0,'%')],[['伞盖下方',dict(capF=99,flipF=93,part=4)],['木中菌丝',dict(layer=58,part=1)]],'上拖分开菌盖 · 向右拖看菌褶 · 双击菌丝放大观察',first=3)



def lilyBlossom(p,sz=1,count=11):
 for k in range(3):
  for j in range(count):
   t=tau*(j+.251*(k%2))/count+.021*sin(j*5.171)
   d=V((cos(t),sin(t),0));w=Z.cross(d)
   def point(u,v):
    a=(v*2-1)
    wid=.194*sin(pi*u)**.756*(1-.092*k)
    return p+sz*(d*(.07+.637*u*(1-.227*k))+w*wid*a+Z*(.081+k*.056+(.135+.236*k)*u**1.532+(.054*a*a-.044)*sin(pi*u)))
   grid(18,7,point,lambda u,v:mix('fff0c6'if k>0 else'ec93b2','db427d' if k==0 else'ff82ad',u*.719+.23*abs(v-.5)),False)
   for x in [.197,.431,.647,.831]:brush([point(u,x)for u in arc(.023,.974,14)],sz*.006,'ffbfce',5,'pearl')
 for i in range(32):
  r=sz*rnd(.052,.221);t=tau*i/32
  a=p+V((r*cos(t),r*sin(t),sz*.156))
  b=p+V((r*cos(t)*1.207,r*sin(t)*1.207,rnd(.312,.469)*sz))
  bar(a,b,.011*sz,'f29d1e',7)
  ball(b,(sz*.019,sz*.023,sz*.057),'ffdb4b',10,7)
 ball(p+Z*(sz*.297),(.133*sz,.133*sz,.095*sz),'eb8a15',16,9)
def lilyPad(p,r,angle):
 def pos(a,v):
  t=angle+.183+tau*.934*a
  s=r*v*(.96+.094*cos((a-.5)*tau)+.019*sin(t*12.1))
  return p+V((s*cos(t),s*sin(t),r*(.079*v+.054*v*v*cos(6*t)+.015*v*sin(19*t))))
 grid(89,14,pos,lambda u,v:mix('11602e','9fc84b',.147+.341*v+.083*sin(24*pi*u)+.053*cos(32*pi*u+4*v)),False,True)
 for a in arc(.002,.998,16):
  pipe([pos(a,u)+Z*.006 for u in arc(.002,.996,18)],lambda u:.012*r*(1-.779*u),'a4d862',6)
  for i in range(1,6):
   t=.129*i
   for s in [-1,1]:brush([pos(a+u*.032*s,t+.094*u)+Z*.004 for u in arc(.01,1,6)],.004*r,'8bc659',4)
 pipe([pos(u,1)for u in arc(.001,.998,81)],r*.013,'92ba48',7)
 for j in [0,1]:pipe([pos(j,t)for t in arc(.001,1,17)],r*.015,'83b344',6)
 for i in range(5):
  q=pos(rnd(.107,.944),rnd(.338,.744))
  ball(q+Z*.028,r*rnd(.021,.053),'aeefeb',11,7,kind='resin')
def shoreDuo():
 o=micro('shoreDuo','大型褐藻与睡莲 · 水中形态',(.151,.66,1),1.083,'初中','植物')
 part('两种水域','左侧示意海中岩石上的大型褐藻，右侧示意淡水池底扎根的睡莲。两种环境并列比较，模型分别缩放。',(-2.707,-.271,-.284),(0,0,-.536),sky,'pearl',minor=True)
 for j in [-1,1]:
  x=j*1.711
  box((x,0,-1.366),(3.116,2.397,.563),'4c6b66'if j<0 else'704127',.177,rounds=5,kind='rock')
  box((x,0,-.038),(3.111,2.393,2.172),'37bcbf'if j<0 else'7fdbdd',.114,rounds=4,kind='ice')
  for h in range(42):
   u=rnd(-1.349,1.353);v=rnd(-1.071,1.057)
   if h%6==0:
    for l in range(3):
     ball((x+u+.058*sin(l*5),v,rnd(-.764,.624)),rnd(.021,.047),'a4ece3',9,5,kind='resin')
   r=rnd(.087,.218);c=R.choice(['365654','789276','967249','7d9791'])if j<0 else R.choice(['633c2b','96704e','766023','a58862'])
   ball((x+u,v,-1.081),(r,r*.751,r*.749),c,11,8,rot(rnd(0,.622),0,u),.636,kind='rock')
  for t in range(6):
   y=-1.129+.437*t
   pipe([(x+a,y+.021*cos(7*a+t),1.051)for a in arc(-1.419,1.419,35)],.007,'a9f1ea',6,kind='ice')
 part('固着结构','左侧的分支状固着结构贴在岩石上，主要起固定作用。外观像根，但不是真正的根。',(-1.711,-.494,-.583),(-.419,-.419,-.273),rust,'rock')
 ball((-1.756,0,-.926),(.934,.772,.431),tint2('606453'),26,15,e=.726)
 for t in arcs(0,tau,13):
  def q(r,z):return (-1.733+r*cos(t),r*.788*sin(t),z)
  curve([q(0,-.201),q(.257,-.401),q(.463,-.476),q(.611,-.537),q(.887,-.814)],lambda u:.051*(1-.577*u),'af7e1c',9)
  for k in [-1,1]:
   p=V(q(.487,-.494))
   curve([p,V(q(.589,-.552))+V((-.061*sin(t)*k,.168*cos(t)*k,0)),V(q(.831,-.776))+V((-.135*sin(t)*k,.216*cos(t)*k,0))],.019,'d3961d',7)
 part('褐藻的藻体','藻体上有细长的柄状部分和扁平的叶状部分，可以进行光合作用。与右侧的睡莲不同，它没有真正的根、茎、叶。',(-2.11,-.306,1.361),(-.439,.145,.433),'926b14','resin')
 for j in range(9):
  t=tau*j/9;long=1.599+.481*sin(j*7.243)+.286*cos(t*3)
  d=V((cos(t)*1.063,sin(t)*.684,0));side=Z.cross(d).normalized()
  q=V((-1.726,.061,-.267))
  a=q+d*.153+Z*(.217+.109*cos(j*2))
  curve([q-Z*.113,q,a],.039,'986d2a',8,5)
  def blade(u,v):
   m=v*2-1;w=.183*sin(u*pi)**.646*(1+.18*sin(31*u+t)+.069*cos(77*u))
   return a+d*(.966*(u+.139*sin(6*u+j)))+side*((.209*sin(u*7+t)+.121*cos(9*u))*u+w*m)+Z*(u*long+.098*m*cos(.12*j+12*u))
  grid(58,11,blade,lambda u,v:mix('715018','e2b930',.133+.451*u+.094*cos(v*44+t)+.11*cos(17*u+t)+.127*abs(v-.5)),False)
  pipe([blade(u,.5)for u in arc(.001,.988,56)],lambda u:.027*(1-.87*u),'bc8b32',8)
  for v in [0,1]:pipe([blade(u,v)for u in arc(.002,.999,56)],.009,'e3bb57',6)
 part('根和根状茎','睡莲是开花植物。根状茎分布在池底，向下长根，向上伸出长叶柄和花梗。',(1.475,-.417,-.819),(.416,-.443,-.244),'8c603d','wood')
 curve([(.838,.112,-.94),(1.039,-.07,-.867),(1.43,-.091,-.778),(2.188,0,-.811)],.157,'82502c',14)
 for j in range(13):
  x=1.036+j*.083
  ring((x,-.061,-.807),.155,.018,'a56a2e',20,7,X)
  for s in [-1,1]:
   u=rnd(.129,.265)
   a=(x,-.132,-.83)
   curve([a,(x+.07*s,-.446,-.869),(x+u*s,-.844,-.966),(x+2*u*s,-1.154,-1.139),(x+2*u*s+.036,-1.211,-1.367)],lambda t:.027*(1-.863*t),'dfc686',7)
 part('浮叶与叶柄','宽阔的睡莲叶片浮在水面，叶脉由叶柄连接处放射状伸出。叶柄把叶片和水下的根状茎相连。',(1.432,-.731,1.131),(.457,-.163,.413),pine,'resin')
 for w,(x,y,r,a) in enumerate([(.954,.117,.702,-1.714), (1.733,-.576,.622,-.707),(2.693,-.151,.537,2.981),(1.81,.669,.584,-1.316)]):
  base=V((x,y,1.088+.036*sin(x*5)))
  curve([(1.416+w*.11,-.026,-.74),(x*.5+.858,y*.26,-.342),(x+.06,y*.898,.257),base],.034,'4e9039',10)
  lilyPad(base,r,a)
 part('睡莲的花','粉色花瓣内有雄蕊等结构。能开花并形成种子的睡莲属于被子植物，大型褐藻不会开花。',(2.266,.192,1.716),(.29,.327,.612),'ca3574','pearl')
 p=V((2.198,.214,1.263))
 curve([(1.735,0,-.733),(1.986,.051,.214),p],.054,'5a8727',11)
 lilyBlossom(p,1.034)
 teach(o,'大型藻类 褐藻 睡莲 被子植物 水生植物 形态对照','下列哪一项适合区分模型中的睡莲和大型褐藻？','睡莲具有真正的根、茎、叶和花，褐藻的固着部分、柄状和叶状部分不是真正的根、茎、叶。',['是否有真正的根、茎、叶','是否生活在水中','能否进行光合作用'],'两者都能在水中进行光合作用，但只有睡莲具有真正的根、茎、叶。',['在水下对照固着结构和根状茎。','拖动藻体，观察弯曲的叶状部分。','抬起水面以上的结构，比较花和浮叶。'],[knob('waveK','水流摆幅',-70,70,-9,'%'),knob('clarityK','水体不透明度',0,60,17,'%')],[['水下部分',dict(clarityK=0,part=3)],['水流示意',dict(waveK=47,part=2)],['植物器官',dict(layer=68,part=4)]],'拖藻体调水流 · 点水体切换透明度 · 双击看细部',first=2)


# MICRO
if __name__=='__main__':
 for f in [ciliateBody, membraneRoute, nuclearWindow, vesicleTraffic, cellFamilies, neuronTree, bloodFilm, airwayCilia, forestFungi, shoreDuo]:
  if active(f.__name__):f()
 publish('bio','MicroscopicLife','studio-')

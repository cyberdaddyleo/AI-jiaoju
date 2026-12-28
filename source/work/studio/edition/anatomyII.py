"""Anatomical cutaways for projection. Coordinates indicate form, not clinical measurements."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from microWorld import *
FR=-Y
bone='f7dfa8';cream='ffedc3';tendon='e4d7bb';artery='d23225';vein='286cac';cord='f5ba4e';blood='b32d3f';muscle='c24435'
def organ(key,title,view=(.21,.416,1),fit=1.044,grade='初中'):
 o=body(key,title,view,fit,grade,'人体');o.info['organ']=True
 return o
def tissue(c,k=.087):
 return lambda u,v:tint(c,1+k*(.48*sin(23*u+14*v)+.61*sin(37*v-43*u)+.54*cos(u*113+v*63)+.43*cos(137*v+8*sin(u*46))))
def tube(q,r,c,n=14,steps=5):
 curve(q,r,tissue(c,.041),n,steps)
def hose(p,r,col,edge,inside,n=31,steps=8,both=True,w=.761):
 curve(p,r,tissue(col,.063),n,steps)
 for i in [-1,0]if both else[-1]:
  q=V(p[i]);d=(q-V(p[i+1 if i==0 else -2])).normalized()
  a=r(1 if i==-1 else 0) if callable(r) else r
  cyl(q+d*.012,a*.977,.033,edge,d,n,.016)
  cyl(q+d*.031,a*w,.033,inside,d,n,.011)
  ring(q+d*.033,a*.901,a*.091,tint(edge,1.213),n,7,d)
def sinuous(pts,w,c):
 curve(pts,lambda u:w*(1-u*.931),c,8,6)
def linesample(pts,n=5):
 ps=[V(p)for p in pts];out=[]
 for i in range(len(pts)-1):
  a=ps[max(0,i-1)];b=ps[i];c=ps[i+1];d=ps[min(len(ps)-1,i+2)]
  for j in range(n):
   u=j/n
   out.append((2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3)*.5)
 return out+[ps[-1]]


def cortex(side,at=None,col='f99c88',res=154,inner=True):
 # Sulcal map in anterior/posterior and inferior/superior coordinates.
 # Open paths define the primary sulci. The narrow ends meet the medial plane.
 paths=[
  [(25,23),(31,32),(42,33),(58,39),(67,41),(75,48)],
  [(44,35),(48,43),(46,53),(52,63),(53,72),(58,76),(58,91)],
  [(36,35),(39,46),(36,52),(42,58),(44,64),(45,74),(49,79),(47,98)],
  [(53,45),(55,55),(59,63),(59,70),(66,74),(66,89),(63,93)],
  [(56,55),(63,55),(68,58),(71,66),(79,70),(79,85),(83,94)],
  [(66,59),(68,51),(76,53),(81,47),(78,39),(82,36),(91,42)],
  [(74,63),(81,61),(86,54),(93,51)],
  [(67,83),(74,78),(73,71)],
  [(88,84),(85,76),(87,67),(95,63)],
  [(30,24),(40,25),(44,22),(51,26),(58,26),(64,33),(70,33),(76,39)],
  [(36,12),(43,16),(50,10),(56,16),(63,16),(69,23),(77,23),(81,29),(87,28)],
  [(42,5),(50,4),(54,7)],
  [(75,16),(71,10),(68,12),(62,8),(60,2)],
  [(24,28),(19,24),(15,27),(12,35),(16,40),(23,38),(30,42),(33,48),(40,45)],
  [(11,35),(6,32),(5,24)],
  [(8,53),(13,50),(22,53),(27,49),(31,54),(35,53)],
  [(7,64),(15,59),(22,62),(26,59),(28,64),(36,65),(42,60)],
  [(13,72),(20,70),(23,73),(31,71),(33,75),(39,75),(43,83)],
  [(30,72),(28,85),(38,85),(37,96)],
  [(19,84),(24,80)],
  [(23,41),(24,46),(28,49)],
  [(63,34),(62,40),(59,44)],
  [(55,53),(51,50),(47,51)],
  [(88,66),(82,66),(81,62)],
  [(17,52),(18,55),(18,58)],
  [(45,18),(47,21),(48,24)],
  [(81,16),(84,20),(89,18)],
  [(5,45),(8,46),(13,43)]]
 n=res;m=int(res*.754)
 u,v=np.meshgrid(np.linspace(0,1,n+1),np.linspace(0,1,m+1))
 a=(u+.011*np.sin(34*v+18*u*side)+.008*np.sin(49*u-24*v)+.006*np.cos(67*v+53*u))*100
 b=(v+.009*np.cos(35*u-29*v*side)+.013*np.sin(24*v+41*u)+.0061*np.cos(72*u+61*v))*100
 dist=np.full_like(a,94.)
 for j,ps in enumerate(paths):
  lines=linesample(ps,2)
  for p,q in zip(lines,lines[1:]):
   dx,dy=q-p;xx=a-p.x;yy=b-p.y
   z=np.clip((xx*dx+yy*dy)/(dx*dx+dy*dy),0,1)
   d=(xx-z*dx)**2+((yy-z*dy)*.826)**2
   dist=np.minimum(dist,d*(.456 if j==0 else .736 if j in (1,4) else 1))
 dist=np.sqrt(dist)
 recess=.04*np.exp(-dist**2*.037)+.106*np.exp(-dist**2*.559)
 gather=.594+.421*np.clip(dist/2.771,0,1)**.72
 def shell(x,f,s):
  t=(x-.5)*pi
  h=cos(t)**.742;ux=sgnp(sin(t),.917)
  r=1.033-h*s+.035*sin(13*x+f*9)+.014*cos(8*f+21*x)
  depth=1.657*h*max(.001,sin(f*pi))**.791
  # the temporal pole overhangs the brain stem, the occipital pole narrows
  base=.646+.182*cos(4*x+.9)+.163*sin(pi*f)+.231*x*x
  tip=.354*exp(-((x-.214)/.114)**2)*max(0,.424-f)/.424
  height=1.558*h*(1 if f>.5 else 1-.223*x*x)
  return V(((2.574-.031*cos(f*8))*ux*r,.039*side+side*depth*r,base-height*sgnp(cos(pi*f),.849)*r+tip+.113*sin(x*13)*(1-f)))
 def mapPt(p):return at(p)if at else p
 def pt(u,v):
  s=recess[round(v*m),round(u*n)]
  return mapPt(shell(u,v,s))
 def color(u,v):return tint(col,gather[round(v*m),round(u*n)]*(1+.047*sin(v*62-u*27)+.031*cos(u*117+v*16)))
 grid(n,m,pt,color,False,side>0)
 def middle(u,v):
  p=shell(u,v,-.009)
  return mapPt(V((p.x,.044*side,p.z)))
 for k in [0,1]:
  grid(n,4,lambda u,v:pt(u,k).lerp(middle(u,k),v),tint2(tint(col,.791)),False,(k==1)==(side==1))
  grid(m,4,lambda u,v:pt(k,u).lerp(middle(k,u),v),tint2(tint(col,.854)),False,(k==1)!=(side==1))
 grid(n,35,middle,lambda u,v:mix('ffe1b1',col,.124+.417*abs(2*v-1)+.067*sin(27*v+12*u)),False,side<0)
 if inner:
  # C-shaped white matter, facing the midline
  pts=[(-1.046,.714),(-1.288,1.019),(-1.086,1.309),(-.429,1.508),(.447,1.44),(1.006,1.21),(.927,.936)]
  curve([mapPt(V((x,side*.032,z)))for x,z in pts],.094,'ffeac6',14,7)
  curve([mapPt(V((x,side*.031,z-.13)))for x,z in pts[1:]],.028,'b6544b',9,6)
  def cortexMap(t,r,y=.028):
   x=.5+r*.459*cos(t);f=.54+r*.39*sin(t)
   pt=shell(x,f,-.009)
   return mapPt(V((pt.x,y*side,pt.z)))
  # Irregular intracortical boundary and small radial white-matter tracts
  def edge(t):
   return .981-.084*sin(13*t)-.041*cos(22*t)+.026*cos(t*29)
  grid(128,21,lambda u,v:cortexMap(u*tau,.01+v*.881*edge(u*tau),.033),lambda u,v:mix('efc293','ffecd4',.662+.24*cos(13*tau*u+.225*sin(v*9))+.044*sin(48*u+24*v)))
  for j in range(23):
   t=j*tau/23+.032*cos(j*5)
   q=[cortexMap(t+.052*sin(pi*w),w*.944,.017)for w in arc(.531,1,15)]
   brush(q,.054,'ffe7c9',8)
   brush([cortexMap(t+.126*w,.54+.252*w,.023)for w in arc(0,1,10)],.032,'ffe6c7',7)
   a=t+.084
   brush([cortexMap(a+.046*sin(w*4+j),.897+w*.151,.023)for w in arc(0,1,11)],.022,'bc5c4d',7)
  for x,y,z,r in [(0,.017,.879,.702),(.051,.011,.829,.574),(-.103,-.014,.763,.363)]:
   ball(mapPt(V((x,side*y,z))),(r,.052,r*.47),tissue('d48a62'if r>.5 else 'f3c198'),25,15,kind='pearl')
  line=[(-1.296,.411),(-.995,.28),(-.561,.317),(-.211,.367),(.284,.254),(1.052,.241),(1.467,.489)]
  curve([mapPt(V((x,-.016*side,z)))for x,z in line],.031,'bb6053',8,5)
def hindBrain():
 for j in [-1,1]:
  def q(t,f):
   rho=1+.043*cos(27*f+.713*sin(3*t))+.018*sin(7*t+13*f)
   return (1.093+.969*rho*cos(t)*cos(f),j*.514+.731*rho*sin(t)*cos(f),-.569+.686*rho*sin(f)-.138*cos(t))
  grid(63,74,lambda u,v:q(u*tau,(v-.5)*pi),lambda u,v:mix('9c413a','ef9d69',.441+.321*cos(27*(v-.5)*pi+.793*sin(u*tau*3))+.044*cos(21*u)))
  for k in range(-9,10):
   a=k*.151
   pipe([q(t,a+.023*sin(t*5+k*.126))for t in arcs(0,tau,62)],.012,'e3a078',6,True)
def lowerBrain():
 hose([(.364,.025,.471),(.293,.004,.073),(.196,.011,-.226),(.402,0,-.734),(.537,0,-1.146),(.616,.017,-1.463),(.662,.017,-1.916)],lambda t:.321+.112*cos(t*pi)-.021*sin(t*6.31),'e99878','edb585','c37a58',23,7,False)
 ball((.227,0,-.523),(.421,.382,.391),tint2('edac84'),37,24)
 for j in range(11):
  t=(j-5)*.061
  brush([(-.179+.096*(t/.33)**2+.168*q*q,q*.311,-.521+t+.037*cos(4*q+t))for q in arc(-1,1,23)],.013,'ffdaaa',7)
 for s in [1,-1]:
  for j in range(6):
   p=V((.264,.211*s,-.372-j*.186))
   sinuous([p,p+V((-.08,.21*s,-.116)),p+V((-.251,.404*s,-.156)),p+V((-.719,.531*s,-.21))],.035,cord)
def brainLayers():
 o=organ('brainLayers','脑 · 大脑、小脑与脑干',(.213,.195,1),1.092)
 for s in [-1,1]:
  part('大脑半球（近侧）'if s<0 else'大脑半球（远侧）','两侧大脑半球表面有沟和回，扩大了表面积。大脑皮层参与感觉、随意运动和复杂思维等活动。'if s<0 else'沿正中缝分开的另一侧半球。两半球之间有连接纤维，内侧浅色弧形结构示意胼胝体。',(-1.108,s*1.337,1.506)if s<0 else(1.449,s*.971,1.617),(0,.726*s,.941),'bd594d','pearl',minor=s==1)
  cortex(s)
 part('小脑','在大脑后下方。小脑参与调节运动、维持身体平衡和协调动作。横向密集的细褶和大脑表面的沟回形态不同。',(1.367,-1.237,-.675),(.791,0,-.636),'b65321','wax')
 hindBrain()
 part('脑干','位于大脑和脊髓之间，包含中脑、脑桥和延髓。观察向下延续到脊髓的部分。',(.215,-.339,-.654),(-.094,.031,-.434),'c36b3c','pearl')
 lowerBrain()
 part('间脑区域','大脑半球的深面。这里标出丘脑和下丘脑的大致位置，便于观察它们与脑干、垂体的相对关系。',(-.131,-.413,.529),(-.366,-.19,.047),'ae4736','resin',minor=True)
 for s in [-1,1]:
  swirlBall((-.108,s*.213,.623),(.511,.264,.304),'cb745e',34)
 swirlBall((-.357,0,.221),(.372,.348,.286),'e78254',29)
 tube([(-.431,0,.146),(-.477,.011,-.066),(-.574,0,-.257)],.062,'f6ad71')
 swirlBall((-.602,.026,-.231),(.143,.137,.129),'b84533',25)
 part('脊髓','脑干下方接脊髓，脊髓在椎管内向下延伸，这里只保留最靠近脑的短段。',(.611,-.174,-1.971),(-.166,0,-.721),'b98445','wax',minor=True)
 hose([(.661,.02,-1.818),(.642,.021,-2.055),(.613,.016,-2.411)],.212,'efc58d','f9dfaa','ce976e',26,6,False)
 for j in [-1,1]:
  for k in range(3):
   z=-1.913-.157*k
   tube([(.629,.163*j,z),(.608,.327*j,z-.071),(.59,.532*j,z-.149)],.033,cord,8)
 teach(o,'脑 大脑半球 小脑 脑干 脊髓 中枢神经系统 沟回','协调身体运动、维持姿势平衡，与哪部分关系密切？','大脑、小脑和脑干等共同组成脑。脑和脊髓构成中枢神经系统。',['小脑','脊髓末端','垂体'],'小脑在运动协调和平衡调节中起重要作用。',['从侧面比较沟回与小脑细褶。','分开半球，看内侧和脑干的位置。','依次点脑干和脊髓，沿连接向下看。'],[knob('openB','左右半球分离',0,100,0,'%')],[['小脑位置',dict(part=2)],['脑的深部',dict(openB=84,part=4)],['连接脊髓',dict(openB=32,part=5)]],'向上拖大脑看深部 · 拖空白旋转 · 双击放大',first=0)



def smallEye(origin,r):
 p=V(origin)
 def q(a,b,k):
  return p+V((-r*k*cos(a),r*k*sin(a)*cos(b),r*k*sin(a)*sin(b)))
 for (lo,hi,k,c) in [(.668,3.07,1,'eef2ea'),(.751,3.09,.916,'7e2f24'),(.811,3.082,.841,'f39d46')]:
  grid(47,36,lambda u,v:q(lerp(lo,hi,u),pi*(v-.5),k),tissue(c),False)
  for v in [-pi/2,pi/2]:
   pipe([q(a,v,k-.033)for a in arc(lo,hi,39)],r*.041,c,8,kind='pearl')
 for j in range(8):
  b=-1.422+j*.371
  sinuous([q(t,b+.061*sin(15*t),.787)for t in arc(3.019,1.349+j*.116,14)],.016,'b6392d')
 for s in [-1,1]:
  curve([p+V((-r*.83,0,s*r*.615)),p+V((-r*1.118,0,s*r*.34)),p+V((-r*1.219,0,0))],.026,'77d0eb',9,8)
  curve([p+V((-r*.73,0,s*r*.611)),p+V((-r*.741,0,s*r*.422)),p+V((-r*.801,0,s*r*.168))],.042,'235773',11,5)
 ball(p+V((-r*.557,0,0)),(r*.197,r*.449,r*.492),'95dfe6',23,16,kind='resin')
def visualRelay():
 o=organ('visualRelay','视觉通路 · 两眼怎样传信',(.083,.334,1),1.022)
 part('双眼剖面','从眼球到大脑的通路示意，左侧为两只眼球。光线穿过瞳孔和晶状体，落到视网膜上。',(-2.785,-.107,1.512),(-.251,.122,.179),sky,'pearl')
 for s in [-1,1]:
  p=V((-2.686,-.512,s*.989))
  smallEye(p,.743)
 part('视网膜','眼球内壁的感光层。光感受器把光刺激转化成信号，视网膜中还有其他参与处理信息的细胞。',(-2.302,-.511,-1.241),(-.103,-.616,.048),rust,'resin')
 for s in [-1,1]:
  p=V((-2.686,-.512,s*.989))
  for i in range(9):
   t=-1.083+i*.271
   d=V((cos(t),0,sin(t)))
   cyl(p+d*.591,.023,.094,'cc4423',d,10,.007)
   bead(p+d*.542,.027,'ffce56')
  for i in [-1,0,1]:
   loc=p+V((.563,-.103,.204*s))
   tube([p+V((-1.146,-.102,i*.314)),p+V((-.54,-.102,i*.112)),loc],.0074,'ffca57',6,3)
 part('视神经','神经纤维从每只眼球后方汇出，形成视神经，分别向中央的视交叉延伸。',(-1.389,-.566,.694),(-.479,-.348,.476),rust,'resin')
 def wire(s,across):
  f=s*(-1 if across else 1);d=-1 if across else 1
  return [(-2.122,-.521,s*(.989+.18*d)),(-1.88,-.538,s*(.968+.102*d)),(-1.418,-.651,s*(.724+.139*d)),(-.918,-.683,s*(.257+.136*d)),(-.64,-.693,.28*s if not across else 0),(-.369,-.679,f*(.222+.126*d)),(.347,-.579,f*.622),(.929,-.597,f*.657)]
 for s in [-1,1]:
  curve([(-1.982,-.489,.976*s),(-1.578,-.509,.832*s),(-1.063,-.578,.402*s),(-.786,-.596,.238*s)],.156,'f7bc59',21,6)
  for j in range(5):
   offset=-.052+.027*j
   curve([(-1.944,-.664,(.976+offset)*s),(-1.541,-.681,(.827+offset)*s),(-1.035,-.693,(.385+offset)*s)],.013,'edd277',7)
 part('视交叉','视网膜鼻侧来的纤维在这里交叉到对侧，颞侧纤维留在同侧。两种颜色区分两侧视束接收的信号。',(-.64,-.762,0),(-.173,-.516,-.316),'c64d30','pearl')
 for s in [-1,1]:
  for across in [True,False]:
   t=s*(-1 if across else 1)
   q=wire(s,across)
   color='27bdc4'if t>0 else'ec551b'
   curve(q,.057,color,12)
   for j in [-1,1]:
    curve([(x,y-.012,z+j*.064) for x,y,z in q],.012,tint(color,1.147),8)
 part('丘脑中继','视觉通路中的一处重要中继在丘脑。信号再经扇形展开的视放射，传往大脑后部。',(.931,-.712,-.672),(.454,-.436,-.213),iris,'pearl',minor=True)
 for s in [-1,1]:
  ball((.964,-.603,s*.664),(.239,.216,.189),tissue('96509d'),24,15)
  for j in range(11):
   d=j/10
   tube([(1.116,-.609,s*.664),(1.29,-.618,s*(.471+.413*d)),(1.771,-.647,s*(.464+.753*d)),(2.561,-.529,s*(.351+.639*d)),(3.143,-.313,s*(.157+.511*d))],.019,'2eaba7'if s>0 else'f48639',7)
 part('大脑视觉区','大脑后部的枕叶有处理视觉信息的重要区域。视网膜上产生感光信号，视觉体验的形成还需要脑的加工。',(3.116,-.437,.441),(.71,.179,.139),'ba4250','pearl')
 def local(q):return V((1.846+.691*q.x,.628+.715*q.z,-.906*q.y))
 for s in [-1,1]:
  cortex(s,local,'e68e7e',76,False)
  ball((3.074,-.076,s*.438),(.353,.346,.421),tint2('d9524b'),29,18)
  for j in range(6):
   a=j*pi/3+.112
   curve([(2.961,-.443,.427*s),(3.023+.189*cos(a),-.464,s*(.427+.168*sin(a))),(3.173+.171*cos(a),-.276,s*(.453+.267*sin(a)))],.022,'f79e6d',8,5)
 part('信号位置','演示任选一眼的一束代表性纤维。亮点到达视交叉时，留意鼻侧和颞侧两种路线的区别。',(-1.562,-.781,.811),(-.045,-.623,.079),pine,'resin',minor=True)
 granule((0,0,0),.106,'98d918')
 ring((0,0,0),.139,.016,'ecff8a',24,7,Y,'pearl')
 o.info['wiring']=[]
 for s in [1,-1]:
  for across in [True,False]:
   d=s*(-1 if across else 1)
   pts=wire(s,across)+[(1.57,-.684,d*.898),(2.176,-.64,d*.834),(2.716,-.569,d*.672),(3.129,-.446,d*.428)]
   o.info['wiring'].append([THREE(V(p)-Y*.126)for p in pts])
 teach(o,'视觉形成 视交叉 视网膜 视神经 丘脑 大脑皮层 视觉中枢','在视交叉处，哪组纤维会转向另一侧？','视网膜 → 视神经 → 视交叉 → 视束 → 丘脑中继 → 视放射 → 枕叶视觉区。',['视网膜鼻侧的纤维','视网膜颞侧的纤维','两组都不交叉'],'鼻侧纤维交叉，颞侧纤维仍在同侧，之后信号继续传向脑。',['看眼球内侧的感光层。','播放鼻侧纤维，追踪亮点经过视交叉。','切换到颞侧纤维，比较两条路线的终点。'],[pick('eyeE','眼球位置',['图中上方','图中下方']),pick('crossE','起始区域',['鼻侧','颞侧']),knob('relayE','传递进度',0,100,28,'%')],[['同侧路线',dict(crossE=1,relayE=47,part=3)],['到达大脑',dict(eyeE=1,relayE=97,part=5)]],'点视交叉换路线 · 拖亮点沿神经走 · 双击局部放大',first=3,layers=False)



def hearingCells():
 o=organ('hearingCells','耳蜗放大 · 振动怎样转成信号',(.518,.438,1),1.041)
 part('基底膜','声振动经中耳传入耳蜗，推动液体振动，在基底膜上形成行波。这里只取一小段感觉上皮，把运动放慢并放大。',(1.41,-1.178,-.991),(0,0,-.479),peacock,'resin')
 box((.064,0,-1.113),(5.396,2.476,.247),'0c8c8d',.106,rounds=5)
 for j in range(31):
  y=(j-15)*.077
  pipe([(x,y+.018*sin(5*x),-.979+.019*cos(x*2.31+j))for x in arc(-2.48,2.51,26)],.034,'6ec8b4'if j%2 else'94d5ba',7)
 for j in range(27):
  x=(j-13)*.196
  curve([(x-.052,-1.217,-1.137),(x+.011,-1.249,-1.079),(x+.037,-1.177,-.967)],.017,'8ddbc9',7,4)
 part('支持结构','柱细胞形成的拱形间隙位于内外毛细胞之间。周围的支持细胞与毛细胞共同随基底膜活动。',(-.346,-.781,.177),(.011,.48,.023),'167c82','pearl',minor=True)
 for j in range(-3,4):
  y=j*.304
  for s in [-1,1]:
   start=V((-.33+.548*s,y,-.856))
   end=V((-.319+.033*s,y,.644))
   tube([start,start+Z*.173,start.lerp(end,.612),end],lambda u:.077+.141*exp(-21*u**2)+.027*u,'4b9f9e'if s<0 else'75c8af',11,5)
   ball((start.x,y,-.838),(.216,.143,.141),tint2('7cc5a9'),14,8)
  ball((-.343,y,.65),(.182,.146,.089),tint2('84d8c1'),14,8)
  for ix,x in enumerate([-1.926,-1.685,.488,1.199,1.913,2.431]):
   tall=ix in [0,1,5]
   h=.728 if tall else .201
   ball((x,y,-.94+h),(.212,.143,h),tint2('68c9c6'if tall else'4ba6ae'),15,9,e=.677)
   if not tall:
    tube([(x+.048,y,-.683),(x+.313,y+.037,.047),(x+.301,y,.642)],.052,'68b6b4',9,5)
   if tall:ball((x,y-.089,-.542),(.102,.064,.19),'348290',12,9)
 part('内毛细胞','靠内的一列毛细胞是主要的听觉感受细胞。毛束的机械偏转使细胞的电状态发生变化，并影响相连的听神经纤维。',(-1.271,-.904,.214),(-.611,-.142,.131),rust,'resin')
 def hair(x,y,m):
  r=.25 if not m else .208;z=-.751 if not m else-.612
  p=V((x,y,0))
  def q(u,v):
   t=tau*u
   k=r*max(.003,sin(pi*v))**.241*(.933+.073*sin(6*v)-.088*v if not m else .925)
   return p+V((k*cos(t)-.081*m*(1-v),k*sin(t)*.913,lerp(z,.698,v)))
  grid(23,24,q,lambda u,v:mix('d7613f'if not m else'be668d','fbb477'if not m else'e78d9d',v+.09*sin(u*47)))
  ball((x,y,.661),(r*.961,r*.914,.056),'fbd393',19,11,kind='pearl')
  pos=V((x-.081*m,y-r*.739,z+.348))
  swirlBall(pos,(.127,.069,.161),'9b396d',19)
  for j in range(15):
   u=rnd(0,1);v=rnd(.18,.752)
   bead(q(u,v),.013,'ecb782')
 for j in range(4):hair(-1.234,(j-1.5)*.535,0)
 part('外毛细胞','图中浅红色的三列细胞位于外侧。它们通过长度的变化参与放大和调节基底膜的运动。',(1.919,-.96,.223),(.609,0,.192),'b33462','resin',minor=True)
 for x in [.522,1.236,1.944]:
  for i in range(5):hair(x,(i-2)*.436,1)
 part('静纤毛束','每个毛细胞顶部有一束阶梯状排列的静纤毛。它们随相对位移发生偏转，不主动摆动。',(.544,-.88,.941),(.08,-.154,.654),rust,'pearl')
 for j,x in enumerate([-1.234,.522,1.236,1.944]):
  for i in range(4 if j==0 else 5):
   y=(i-1.5)*.535 if not j else(i-2)*.436
   for a in range(3):
    for k in range(-3,4):
     p=V((x+.069*(a-1)+.028*abs(k)-.041,y+.043*k,.682))
     h=.132+a*.086+(.113 if j else .011)
     d=V((0,0,h))
     cyl(p+d*.5,.016,h,'e9b430'if not a else'fac658',n=8,b=.006,kind='resin')
     ball(p+d,.016,'dd932b',8,5,kind='resin')
     if a<2:bar(p+d,p+d+V((.066,0,.059)),.005,'fce399',6)
 part('盖膜','位于毛束上方。基底膜与盖膜之间的相对位移可使毛束偏转。抬起盖膜能看到下面的层次。',(-.964,-.274,1.321),(-.139,.076,1.036),sky,'ice')
 def cover(u,v,w):
  x=-2.611+5.122*u;z=1.144+.102*sin(pi*u)+w*(.159+.258*exp(-((u-.213)/.224)**2))-.161*u
  return x,(2*v-1)*1.133,z+.016*sin(v*tau*3+u*5)
 for j in [0,1]:
  faced(lambda u,v:cover(u,v,j),57,29,'9ce9ff',j==0)
  faced(lambda u,v:cover(u,j,v),56,3,'47adba',j==1)
  faced(lambda u,v:cover(j,u,v),26,4,'4ab7c7',j==0)
  pipe([cover(t,j,.02)for t in arc(0,1,44)],.018,'8edbdc',10,kind='resin')
 for j in range(17):
  v=(j+.51)/17
  pipe([cover(t,v,.953)for t in arc(.007,.973,41)],.006,'9acada',6,kind='ice')
 part('听神经纤维','感觉信号经听神经传入脑内。参与感受声音的毛细胞在耳蜗，听觉的形成还要经过脑的处理。',(-2.776,-.926,-.867),(-.536,-.134,-.449),'af6925','resin')
 for j in range(4):
  y=(j-1.5)*.535
  for k in range(4):
   p=V((-1.234+.074*(k-2),y-.025,-.688))
   ball(p,(.072,.046,.099),'eab033',15,10)
   tube([p,p-Z*.149,(-1.891+.05*k,y-.274,-.938),(-2.678,y-.163,-.844),(-3.159,-.559+.19*j,-.798+.033*k)],.028,'fbc76f',8,4)
 tube([(-2.766,-.254,-.816),(-3.066,-.324,-.762),(-3.44,-.337,-.603)],.153,'e69d46',17,5)
 teach(o,'听觉形成 耳蜗 毛细胞 静纤毛 基底膜 盖膜 听神经','内耳中直接感受耳蜗内机械刺激的是哪类细胞？','声振动进入耳蜗，引起膜的相对位移与毛束偏转，经毛细胞和听神经把信号传向中枢。',['毛细胞','气管纤毛细胞','红细胞'],'感觉上皮中的毛细胞参与把机械刺激转换成电信号，神经纤维把信号传向脑。',['先抬起盖膜，找到一列内毛细胞和三列外毛细胞。','点静纤毛束，观察阶梯状布局。','播放慢动作，把毛束偏转与膜的位置对应起来。'],[knob('cycleH','慢放相位',0,360,38,'°'),knob('coverH','盖膜上移',0,100,35,'%')],[['完整位置',dict(cycleH=0,coverH=0)],['抬起盖膜',dict(coverH=92,part=4)],['反向偏转',dict(cycleH=262,part=2)]],'拖毛束看偏转 · 向上拖盖膜 · 各结构经放大示意',first=2)



def pelvicSection():
 o=organ('pelvicSection','卵巢、输卵管与子宫 · 剖面',(.201,.25,1),1.073)
 # Isolated anatomical teaching specimen in frontal section.
 mid=linesample([(0,1.467),(1.031,1.309),(1.226,.786),(1.038,.043),(.627,-.841),(.556,-1.387),(.529,-1.783),(.408,-1.947),(.065,-1.91)],9)
 inner=linesample([(0,.778),(.981,.961),(.768,.549),(.579,.061),(.211,-.787),(.17,-1.311),(.149,-1.724),(.107,-1.839),(.062,-1.91)],9)
 def pos(t,s,d=1):
  f=t*(len(mid)-1);k=min(len(mid)-2,int(f))
  q=inner[k].lerp(inner[k+1],f-k).lerp(mid[k].lerp(mid[k+1],f-k),d)
  return V((s*q.x,-.03+.011*cos(14*t),q.y))
 part('子宫肌层','子宫位于中间。模型去掉了前半部，可见较厚的肌层、内侧的子宫内膜和中间的子宫腔。',(-.901,-.036,.367),(.123,.559,.161),'bf514a','pearl')
 def shell(t,u):
  q=pos(t,1);a=pi*u
  return V((q.x*cos(a),q.x*.711*sin(a)-.014,q.z))
 grid(112,55,shell,lambda u,v:mix('b8444a','fa9b82',.269+.34*v+.108*sin(92*u+v*23)),False,False)
 for s in [-1,1]:
  grid(99,21,lambda u,v:pos(u,s,.268+.732*v),lambda u,v:mix('d4595a','f6a88e',.441+.224*sin(u*77+v*11)+.164*cos(v*26-2*sin(71*u))),False,s<0)
  for k in range(13):
   t=.046+k*.067
   for j in range(5):brush([pos(u,s,.383+j*.127+.038*sin(51*u+j*3.41))+FR*.007 for u in arc(t,t+.061,16)],.009,'edb59a',5)
  pipe([pos(u,s,1)for u in arc(.003,.999,72)],.021,'f9c2a7',7)
  for j in range(3):
   def veinPath(t):
    q=pos(t,s,.881-.033*j)
    return q+FR*.019+X*s*.021*cos(94*t+j)
   t=.251+j*.186
   brush([veinPath(u)for u in arc(t,t+.183,41)],.023,'a63049'if j!=1 else'9b566b',7)
   for u in arc(t+.032,t+.154,5):
    q=veinPath(u)
    sinuous([q,q-s*X*.047+Z*.038,q-s*X*.091+Z*.047],.009,'bd3651')
 part('子宫内膜','位于子宫肌层的内侧，围绕子宫腔。模型把它单独着色，便于和外层区分。',(.361,-.106,-.607),(.079,-.594,.078),'c04249','wax')
 for s in [-1,1]:
  grid(71,11,lambda u,v:pos(u*.688,s,.281*v)+FR*(.029*sin(pi*v)+.019),lambda u,v:tint('bc3549',1+.135*sin(94*u+v*4)+.072*cos(77*u-v*11)),False,s<0)
  for i in range(37):
   t=i*.01729+.011
   brush([pos(t+.005*sin(7*u),s,.27*u)+FR*.051 for u in arc(.02,.99,11)],.012,'e6787c',6)
  pipe([pos(u,s,0)+FR*.044 for u in arc(.001,.694,63)],.019,'f49582',7)
 part('子宫腔','两侧上角与输卵管相通，向下连续到子宫颈管。此处特意拓宽腔隙以示位置。',(0,.334,.516),(-.407,.077,.338),'a02741','wax',minor=True)
 def lumen(t,u):
  q=pos(t,1,0)
  return V((q.x*cos(pi*u),q.x*.596*sin(pi*u),q.z))
 grid(77,35,lumen,tissue('883448'),False)
 part('子宫颈','子宫下端较窄的部分称为子宫颈。剖面中央较窄的通道是子宫颈管。',(-.29,-.121,-1.574),(0,.111,-.621),'b36656','wax',minor=True)
 for s in [1,-1]:
  grid(37,8,lambda u,v:pos(.653+u*.346,s,v*.356)+FR*.041,tissue('ed977d'),False,s<0)
  for j in range(13):
   a=.684+.019*j
   curve([pos(a+.014*u,s,.028+u*.317)+FR*.056 for u in [0,.5,1]],.013,'d06061',7)
 part('输卵管','两侧弯曲的管道，一端与子宫相通。靠近卵巢的一端呈漏斗状，并没有和卵巢封闭连成一条管。',(2.209,-.037,1.48),(0,.061,.791),'c35442','resin')
 def duct(s):
  return [(s*x,y,z)for x,y,z in [(.923,.016,.942),(1.382,.011,1.127),(1.776,.021,1.369),(2.224,.01,1.493),(2.597,.112,1.517),(2.963,.241,1.446),(3.214,.319,1.171),(3.361,.259,.848),(3.344,.057,.521)]]
 for s in [-1,1]:
  tube(duct(s),lambda u:.079+.113*u+.011*cos(14*u),'e07867',23,8)
  for j in range(5):
   a=j*.455-1.05
   pts=[]
   for i,p in enumerate(linesample(duct(s),8)):
    u=i/64;t=a+.167*sin(14*u+j);q=p+V((0,-cos(t),sin(t)))*(.081+.114*u+.011*cos(u*14))
    pts.append(q)
   brush(pts,.011,'ecaa83'if j%2 else'ba424e',6)
  tube([(s*.923,.333,.683),(s*1.374,.321,.388),(s*2.073,.21,.051)],.081,'d9a992',13,6)
 part('输卵管伞','展开的指状突起靠近卵巢，帮助把卵巢排出的卵细胞引向输卵管。留意两者之间的间隙。',(-3.222,-.14,.113),(-.234,-.383,.357),'c1314e','wax')
 for s in [-1,1]:
  p=V(duct(s)[-1])
  mat=align((-.369*s,-.638,-.717))
  lathe(p,[(.169,-.069),(.205,.019),(.323,.159),(.353,.211),(.286,.224),(.142,.113),(.079,-.042)],tint2('de7363'),32,mat@Z)
  for j in range(15):
   t=tau*j/15
   d=mat@V((cos(t),sin(t),0))
   a=mat@Z;v=rnd(.215,.481)
   pts=[p+a*.064+d*.241,p+a*.171+d*.287,p+a*.244+d*.413,p+a*(v+.14)+d*.42+Z*rnd(-.091,.038)]
   curve(pts,lambda k:.061*(1-.711*k),tissue(R.choice(['e56b75','eb856a','d34d5b'])),10,6)
 part('卵巢','成对分布在子宫两侧，能够产生卵细胞并分泌相关激素。图中用不同大小的圆形结构示意卵泡。',(2.324,-.497,-.132),(.157,-.492,-.398),'b07524','pearl')
 for s in [-1,1]:
  C=V((2.273*s,.01,-.104));mat=rot(y=-s*.217)
  ball(C,(.723,.46,.526),tissue('e8ad78'),39,26,mat,warp=lambda u,v,p:V(p)*(1+.026*sin(12*tau*u)*sin(11*v)))
  for j in range(22):
   t=tau*j/22;b=rnd(-.081,.516);r=rnd(.038,.097)
   p=C+mat@V((.685*cos(t)*cos(b),-.419*sin(b),.512*sin(t)*cos(b)))
   ball(p,r,tint2('efc08a'),12,8)
  for j in range(9):
   a=tau*j/9;r=.072+.059*(1+cos(j*.688))*.5
   at=C+mat@V((.479*cos(a),-.372,.311*sin(a)))
   ball(at,r,'db865e',18,12)
   ball(at-Y*r*.549,r*.697,'ffdc9e',19,11)
   ring(at-Y*r*.766,r*.653,.011,'fff2c9',22,7,Y)
 part('路径标记','标记由卵巢附近移至伞端，再沿管道进入子宫腔。大小、间隙和经过时间都为位置示意。',(2.705,-.416,.283),(.378,-.588,.038),'0c8d8d','resin',minor=True)
 granule((0,0,0),.099,'37b8a5')
 ring((0,0,0),.117,.016,'9bf0ec',29,7,Y,'pearl')
 o.info['tubePath']=[THREE(V(p))for p in [(2.693,-.451,.146),(2.872,-.396,.249),(3.107,-.257,.329)]+[(x,y-.222,z)for x,y,z in duct(1)[::-1]]+[(.537,-.177,.711),(.107,-.062,.371)]]
 teach(o,'卵巢 输卵管 输卵管伞 子宫 子宫内膜 结构关系','图中哪一处是卵巢与子宫之间的运输通道？','卵巢位于子宫两侧，输卵管伞靠近卵巢，输卵管向内与子宫腔相通。',['输卵管','子宫肌层','子宫内膜'],'输卵管一端通向子宫腔，另一端的伞状结构靠近卵巢。',['点卵巢和输卵管伞，看两者的间隙。','沿蓝色标记追踪通道。','分层观察子宫内膜和肌层。'],[knob('alongU','路径位置',0,100,22,'%'),pick('sideU','观察方向',['图中右侧','图中左侧'])],[['子宫壁层次',dict(layer=77,part=1)],['伞端',dict(alongU=12,part=5)],['另一侧',dict(sideU=1,alongU=66,part=4)]],'拖动标记看通道 · 选择左右侧 · 点部件读结构关系',first=6)



def renalHalf(origin,S=1):
 def place(t,r,y=0):
  d=sin(t);k=cos(t)
  x=1.227*k-.692*exp(-d*d*7.289)*max(0,k)+.036*d-.046*sin(3*t)
  z=1.658*d+.107*d*k-.012*cos(5*t)
  return V(origin)+V((-r*x,y-.053*d*r,r*z))*S
 def outer(u,v):
  a=pi*.5*v
  return place(tau*u,1.012*cos(a),.819*sin(a))
 grid(85,21,outer,tissue('9c362b'),True,True)
 pipe([place(a,1.012,0)for a in arcs(0,tau,93)],S*.028,'d05334',8,True)
 grid(103,17,lambda u,v:place(tau*u,.019+v*.987,-.011),lambda u,v:tint('eb7c5e',.84+.061*cos(47*u)+.062*cos(137*u+6*v)))
 pipe([place(a,.847,-.027)for a in arcs(0,tau,93)],S*.013,'f5a687',8,True)
 p=V(origin)
 for a in arc(.879,5.394,9):
  start=place(a,.316,-.021);end=place(a,.821,-.024)
  d=end-start
  cyl(start.lerp(end,.5),S*.071,d.length,'9a2930',d,17,.012,S*.236)
  for j in range(9):
   w=(j-4)/4
   def pos(t):
    v=w*lerp(.061,.166,t)*S
    return start.lerp(end,t)+FR*(S*lerp(.063,.239,t)*sqrt(1-.41*w*w))+V((sin(a),0,cos(a)))*v
   brush([pos(u)for u in arc(.016,.976,9)],S*.008,'f18b71',6)
  q=p+S*V((-.111,-.141,.168*cos(a)))
  tube([start,start-Y*.098*S,q+(start-q)*.443,q],S*.064,'ffdca6',10,4)
 tube([p+V((-.1,-.158,0))*S,p+V((-.591,-.207,-.166))*S,p+V((-.941,-.217,-.571))*S,p+V((-1.014,-.186,-1.814))*S],lambda u:S*(.103+.053*(1-u)),'f7d799',12,5)
def waterSignal():
 o=organ('waterSignal','水分平衡 · 从下丘脑到肾脏',(.128,.327,1),1.051,'高中')
 part('下丘脑','体液渗透压升高时，下丘脑的相关感受器受到刺激。下丘脑的神经分泌细胞合成抗利尿激素。',(-2.353,-.53,.442),(-.367,.172,.659),'d86122','pearl')
 def small(p):return V((-2.16+.639*p.x,.49+.472*p.y,.587+.693*p.z))
 cortex(1,small,'f7b99e',91,False)
 pos=V((-2.319,-.129,.469))
 swirlBall(pos,(.413,.381,.223),'ef882a',27)
 for j in range(-2,3):
  x=j*.107
  p=pos+V((x,-.342,.113))
  granule(p,.057,'ffce4f')
  curve([p,p-Z*.123,p+V((.021,-.012,-.386)),(-2.213+x*.621,-.367,-.133),(-2.123+x*.54,-.336,-.403)],.015,'ffe066',9)
 part('垂体后叶','图中的垂体后叶储存并向血液释放抗利尿激素。这里单独放大了垂体与下丘脑之间的联系。',(-2.076,-.429,-.419),(-.124,-.43,.063),iris,'pearl')
 tube([(-2.259,-.133,.377),(-2.178,-.197,.031),(-2.092,-.139,-.263)],.118,'de935d')
 swirlBall((-2.094,-.174,-.388),(.262,.223,.329),'ab589e',31)
 swirlBall((-2.404,-.163,-.392),(.249,.234,.328),'e8ae82',29)
 for i in range(9):
  s=i*.048
  t=V((-2.261+s,-.186,-.448))
  curve([t,t+V((-.129,-.187,-.224)),t+V((-.009,-.044,-.363)),t+V((.102,-.006,-.433))],.017,'bd3e51',8)
 part('血液通路','抗利尿激素随血液到达肾脏。连接线是调节关系的示意，不等同于单根解剖血管。',(-.698,-.193,-.762),(.125,-.194,-.393),crimson,'resin',minor=True)
 path=[(-2.876,0,-.821),(-2.477,.017,-.853),(-1.854,.009,-.779),(-.963,.021,-.73),(-.289,.011,-.55),(.368,-.002,.056),(.929,.02,.279),(1.539,-.011,.251)]
 hose(path,.138,'bd342b','ef8f6e','842f28',22)
 tube([(x,y+.049,z-.266)for x,y,z in path],.128,'3b82b7',19)
 for t in range(7):
  h=path[t]
  ring(h,.137,.006,'dc6f68',17,6,X)
 o.info['trace']=tuple(THREE(V(p)-Y*.186)for p in path[1:])
 part('肾脏','抗利尿激素参与调节肾小管和集合管对水的重吸收，影响最终排出的水量。',(2.39,-.192,.7),(.479,.276,.279),'bb493d','wax')
 renalHalf((1.989,0,.326),.844)
 part('集合管示意','左下方金黄色的管道代表肾脏中集合管的局部放大，旁边是毛细血管。蓝色水滴的数量只示意回到内环境的水量变化。',(-1.12,-.403,-2.174),(0,-.273,-.478),sky,'pearl')
 def channel(z,c):
  hose([(-2.831,-.274,z),(-1.667,-.309,z+.099),(-.316,-.311,z-.093),(.624,-.248,z+.013)],.157,c,tint(c,1.37),tint(c,.561),23)
 channel(-2.228,'de9f3d')
 channel(-1.411,'bf424f')
 for h in range(16):
  t=h/15;u=t*3.087-2.662
  a=V((u,-.414,-2.218+.063*sin(t*tau)))
  ball(a,(.111,.092,.123),tissue('ffd589'),14,8,e=.57)
  bead(a-Y*.084,.029,'cc7f28')
 part('重吸收的水','在其他条件相同时，抗利尿激素作用增强，水的重吸收增多，尿量减少。水滴方向从集合管指向周围内环境。',(-.95,-.464,-1.781),(-.205,-.499,-.273),sky,'resin',minor=True)
 for j in range(7):
  o.variant=j;x=-1.171+[0,1,-1,2,-2,3,-3][j]*.461
  p=V((x,-.469,-1.844))
  ball(p,(.087,.083,.126),'328ce1',17,11,warp=lambda u,v,a:(a[0]*(1.11-.461*v),a[1]*(1.11-.461*v),a[2]))
  bead(p+V((-.028,-.076,.043)),.021,'a4faff')
 o.variant=None
 part('激素路径标记','橙色小球标记激素信号的传递方向。图中三个状态只作定性比较，不给出实际浓度和尿量。',(-1.969,-.263,-.875),(.066,-.38,.331),rust,'resin',minor=True)
 granule((0,0,0),.079,'f6bf28')
 ring((0,0,0),.118,.012,'ffd95c',25,7,Y)
 teach(o,'体液调节 水盐平衡 抗利尿激素 渗透压 水的重吸收','其他条件相同，体液渗透压升高导致抗利尿激素释放增多时，水的重吸收有何变化？','渗透压上升 → 抗利尿激素释放增加 → 水的重吸收增多 → 尿量趋于减少。',['增多','减少','完全停止'],'肾小管和集合管对水的重吸收增加有助于减少水分丢失。',['点下丘脑与垂体后叶，辨别合成与释放的位置。','播放激素信号，观察目标器官。','切换渗透压状态，对照下方的水滴数量与尿量趋势。'],[pick('waterV','体液渗透压',['偏低','基准','偏高'],2),knob('endocV','信号进度',0,100,41,'%')],[['渗透压偏低',dict(waterV=0,part=5)],['基准状态',dict(waterV=1)],['释放增加',dict(endocV=83,part=1)]],'点下丘脑换状态 · 拖橙色标记 · 点水滴看重吸收',first=0,layers=False)



def looped(points,n):
 pts=[V(q)for q in points]
 return linesample([pts[-1]]+pts+pts[:2],n)[n:-n-1]
def cardiacPocket(x,z,shape,w,d,side,atr):
 # continuous elliptical epicardium, exposed cut and trabeculated endocardium
 outer=looped([(a,-.097,h)for a,h in shape],9)
 n=len(outer);C=V((x,-.099,z))
 def rib(i):return outer[round(i*n)%n]-C
 def spot(t,u,v):
  q=rib(t)
  return C+q*u+Y*(v+.011*sin(24*tau*t+v*3))
 cold=side==-1
 pink='da5145'if not cold else '916281'
 cut='ff866d'if not cold else 'c37e88'
 warm='b23137'if not cold else '41558a'
 def ext(t,h):
  a=h*pi*.5
  return spot(t,cos(a)*(1+.004*sin(81*t+4*h)),d*sin(a))
 grid(n,19,ext,tissue(pink),True,False)
 pipe(outer,.035,tint(cut,.862),9,True)
 def th(t):return w*(.94+.18*sin(3*tau*t)+.09*cos(7*tau*t))
 def ins(t):return 1-th(t)
 def inner(t,h):
  a=h*pi*.5
  return spot(t,ins(t)*cos(a),d*.72*sin(a)-.007+.032*sin(tau*17*t+h*5)*sin(4*h)**2)
 grid(n,16,inner,tissue(warm,.136),True,True)
 grid(n,8,lambda u,v:spot(u,1-v*th(u),-.012-.018*sin(pi*v)),lambda u,v:tint(cut,1+.092*sin(116*u+6*v)+.041*sin(u*239-4*v)+.04*sin(42*v+u*12)),True,True)
 for i in [0,1]:
  pipe([spot(t,1-th(t)*i,-.027)for t in arcs(0,1,n)],.024 if i else .015,tint(cut,1.14),8,True)
 for a in arcs(0,1,52):
  brush([spot(a+v*.012,1-v*th(a),-.039)for v in arc(.057,.953,6)],.007,mix(cut,pink,rnd(.19,.961)),5)
 for j,t in enumerate(arcs(.0,1,19 if atr else 23)):
  a=.117+rnd(0,.133)
  path=[inner(t+.024*sin(5*v+t*17)+.046*v,v)-Y*.015 for v in arc(a,rnd(.46,.846),11)]
  brush(path,rnd(.019,.055),mix(warm,cut,.383),7)
 for q in [.08,.357,.674]:
  xyz=[ext(q+.044*sin(6*r),r)for r in arc(.028,.879,14)]
  brush(xyz,.034,'f8b172',7)
  brush([a+Y*.022+Z*.013 for a in xyz],.022,artery,7)
def heartRooms():
 o=organ('heartRooms','心脏剖面 · 四腔与房室瓣',(.219,.285,1),1.029)
 part('右心房','面向心脏前面，人体的右侧在画面左边。来自全身的血液经上、下腔静脉回到右心房。',(-1.257,.18,.942),(-.452,0,.551),sky)
 cardiacPocket(-1.087,.905,[(-1.796,1.25),(-1.484,1.591),(-.681,1.571),(-.205,1.326),(-.161,.936),(-.348,.434),(-1.271,.226),(-1.838,.447)],.136,.982,-1,True)
 part('右心室','右心室将血液泵入肺动脉，血液随后流向肺。右心室壁通常比左心室壁薄。',(-.753,.112,-.516),(-.51,-.04,-.358),sky)
 cardiacPocket(-.691,-.607,[(-1.846,.426),(-.513,.472),(-.161,.542),(-.052,-.237),(.189,-1.268),(.738,-2.124),(.671,-2.363),(-.486,-1.942),(-1.512,-1.003)],.192,1.228,-1,False)
 part('左心房','来自肺部的富氧血经肺静脉回到左心房。图中红蓝用来区分相对含氧量。',(.869,.151,.901),(.464,.151,.591),crimson)
 cardiacPocket(.793,.948,[(-.134,1.233),(.392,1.569),(1.126,1.63),(1.674,1.182),(1.635,.566),(1.19,.363),(.213,.397),(-.184,.728)],.141,.922,1,True)
 part('左心室','左心室把血液泵入主动脉，推动体循环。注意心尖和左心室外侧壁的厚度。',(.989,.084,-.741),(.559,-.033,-.427),crimson)
 cardiacPocket(.883,-.817,[(-.213,.341),(.509,.47),(1.562,.494),(1.932,-.113),(1.925,-1.236),(1.616,-2.097),(1.128,-2.508),(.553,-2.311),(-.051,-1.133)],.364,1.371,1,False)
 for s in [-1,1]:
  x=.857*s;D=(-s*.233,0,.131)
  part('三尖瓣'if s<0 else '二尖瓣','位于'+('右'if s<0 else '左')+'心房和心室之间，保证血液由心房流向心室。瓣叶通过腱索连接到乳头肌。图中保留切面可见的瓣叶。',(x,-.272,.317),D,'a06b34','resin',minor=True)
  ring((x,-.153,.382),(.534,.143),.024,'df9973',34,7,Z)
  for j in [-1,1]:
   o.variant=(j+1)//2
   a=V((x+j*.531,-.249,.382));d=V((-j*.538,-.081,-.068))
   def wing(t,k):
    b=a+d*k
    return b+V((.037*sin(4*k)*j,.185*(t-.5),.016*cos(t*tau)+.078*sin(k*pi)+.033*sin(t*8+4*k)*k))
   grid(13,18,wing,tissue(cream),False,j>0)
   for t in [0,1]:
    pipe([wing(t,h)for h in arc(0,1,16)],.029,'f8d394',9)
   pad=V((x+.342*j+.155,-.177,-.743))
   tube([pad+.112*j*X+Y*.354-Z*.426,pad-Z*.137,pad],lambda u:.136-.069*u,'d95955',14,7)
   ball(pad,.067,'f07968')
   for k in range(5):
    tip=wing(k*.25,.566+.104*k)
    curve([pad,pad.lerp(tip,.42)+Y*.044,tip],.011,cream,6,4)
  o.variant=None
 part('上、下腔静脉','把体循环返流的血液送入右心房。旋转模型可见下腔静脉从下方连入心房。',(-1.284,.212,2.173),(-.687,.357,.529),sky,'resin',minor=True)
 hose([(-1.674,1.123,-1.501),(-1.368,.964,-.309),(-1.313,.641,.629),(-1.233,.531,1.763),(-1.374,.433,2.472)],.312,vein,'8fc2e2','173367')
 part('肺静脉','肺静脉把肺交换气体后的血液送回左心房。图中仅示意四个主要入口。',(1.937,.267,1.187),(.732,.342,.35),crimson,'resin',minor=True)
 for s in [-1,1]:
  for i in [0,1]:
   z=.779+.481*i
   hose([(.751,.731,.955),(.31+1.146*s,1.17,z), (1.836*s,.841,z),(2.332*s,.298,z+.141*i)],.169,artery,'ff9f82','6f1f29',19,both=False)
 part('主动脉','由左心室发出，弓形部分上方可见分支。转到背面看降主动脉，比较肺动脉与主动脉的走向。',(.679,.091,2.633),(.426,.251,.996),crimson,'resin',minor=True)
 hose([(.293,.551,-.032),(.169,.243,.988),(.074,.366,2.105),(.473,.477,2.579),(.952,.716,2.513),(1.321,1.186,1.876),(1.395,1.463,.511),(1.371,1.592,-1.21)],.341,artery,'fc8e76','781d2c',34,9,False)
 for j in range(3):
  x=.159+.339*j
  hose([(x,.52,2.374),(x+.061*(j-1),.512,2.941),(x+.113*(j-1),.369,3.282-.089*j)],.134 if j else .171,artery,'ff946d','721e2a',22,6,False)
 part('肺动脉','从右心室流出的血液经肺动脉去往肺，此时含氧量相对低。',(-.311,-.296,1.715),(-.283,-.516,.873),sky,'resin',minor=True)
 tube([(-.294,.114,.078),(-.391,-.102,.829),(-.265,-.081,1.567),(-.047,.069,1.939)],.243,vein,24,7)
 for s in [-1,1]:
  hose([(-.204,.142,1.822),(.391*s,.019,1.971),(.891*s,-.034,1.956),(1.641*s,-.031,1.866),(2.346*s,-.182,2.143)],.204,vein,'92d6f3','1f4d7e',23,7,False)
 part('室间隔','位于两心室之间的肌性隔壁，把两个心室分开。两边的心室同时收缩。',(.122,-.214,-1.164),(.061,-.492,-.298),blood,'pearl',minor=True)
 tube([(-.124,-.122,.373),(-.177,-.119,-.144),(.031,-.159,-.913),(.233,-.103,-1.539),(.61,-.062,-2.22)],lambda v:.091+.047*sin(3*v),'d85252')
 for h in range(5):
  x=(h-2)*.027
  brush([(-.129+x,-.191,.338),(-.17+x,-.224,-.211),(.04+x,-.287,-.913),(.222+x,-.224,-1.539),(.617+x,-.113,-2.198)],.013,'fa9383')
 teach(o,'心脏 体循环 肺循环 心肌 心脏瓣膜 房室瓣 血液循环','右心室中的血液离开心脏后首先进入哪条血管？','右房 → 右室 → 肺动脉。左房 → 左室 → 主动脉。',['肺动脉','肺静脉','主动脉'],'右心室连接肺动脉，左心室连接主动脉。动脉的共同特征是血液从心脏流出。',['先从正面区分图像左右与人体左右。','点二尖瓣，拖动并比较两侧房室瓣的开合。','把血管和心腔分层，追踪左、右两条路径。'],[knob('valveR','房室瓣开放程度',0,100,75,'%')],[['心室充盈',dict(valveR=94,part=4)],['心室射血',dict(valveR=0,part=3)],['分层追踪',dict(layer=89,part=8)]],'点瓣叶切换开合 · 上下拖心室 · 分层看血管',first=3)



def airway(q,r,k=1):
 path=linesample(q,8)
 pipe(path,(lambda t:r*(1-.131*t)),'ee9d76',23)
 for i,u in enumerate(arcs(.1,.99,k)):
  idx=round((len(path)-2)*u);v=path[idx+1]-path[idx]
  # bands of hyaline cartilage, gap on the posterior wall
  mat=align(v)
  ax=max(0.0001,r*(1-.131*u))
  a=atan2(mat.col[1].y,mat.col[0].y)
  pipe([V(path[idx])+mat@V((ax*cos(t),ax*sin(t),0))for t in arc(a+.501,a+tau-.501,22)],r*.148,'f3debd',7)
def chestCage():
 o=organ('chestCage','呼吸运动 · 胸廓与膈肌',(-.306,.225,1),1.036)
 part('气管','上部可见一排软骨环。气体经过气管和支气管进入肺，气管不会直接伸进膈肌。',(0,-.288,2.321),(.066,-.451,.83),rust,'pearl')
 airway([(0,-.095,2.746),(0,-.077,1.815),(.034,.011,.987)],.207,13)
 ring((0,-.095,2.746),.201,.029,'ffdcbb',30,9)
 cyl((0,-.095,2.751),.157,.019,'722a2e',Z,31)
 part('支气管','主支气管在肺内逐级分支。切换到支气管树视图，沿着分支由粗向细观察。',(-.717,-.103,.509),(.021,-.529,.262),peacock,'pearl',minor=True)
 for s in [-1,1]:
  P=lambda x,y,z:V((x*s,y,z))
  airway([(.034,.011,1.02),P(.348,0,.775),P(.889,.174,.263),P(1.169,.191,-.423)],.148,13)
  def fine(a,b,r,n):
   k=V((rnd(-.13,.13),rnd(-.071,.081),rnd(-.122,.131)))
   curve([a,a.lerp(b,.473)+k,b],lambda u:r*(1-.398*u),tissue('f1b887'),10 if n else 7,4)
   if n>0:
    for j in [-1,1]:
     w=V((s*j*.148,rnd(-.366,.366),rnd(-.294,.256)))
     dest=b+(b-a)*.466+w*(.77 if n==1 else 1)
     dest.x=s*max(.779,min(1.961,abs(dest.x)))
     fine(b,dest,.611*r,n-1)
  for a,b in [((.677,.147,.46),(.998,.041,1.215)),((.898,.144,.28),(1.476,-.123,.566)),((1.079,.175,.01),(1.48,.158,-.207)),((1.169,.191,-.423),(1.66,.011,-.928)),((1.169,.191,-.423),(1.11,-.123,-1.044))]:
   fine(P(*a),P(*b),.093,2)
 for s in [-1,1]:
  part('右肺'if s<0 else '左肺','右肺有上、中、下三叶。表面的沟纹表示相邻肺叶之间的裂隙。'if s<0 else '左肺有上、下两叶，靠近心脏的一侧留有心切迹。模型中为观察胸腔起伏略去了心脏。',(s*1.244,-.892,.439 if s<0 else -.346),(s*.774,0,.063),'bf5244','pearl')
  def lung(a,h):
   t=h*pi-.5*pi
   w=cos(t)**.696
   x=(1.233-.289*sin(t))+w*(.817-.187*sin(t))*cos(a)
   y=.105+.918*sin(a)*w+.073*sin(3*t+.09)
   z=.091+1.866*sgnp(sin(t),.946)-.383*w*cos(a)*(1-h)+.294*sin(a)*w*(1-h)
   if s>0:x+=.318*exp(-((z+.457)/.666)**2-((x-.47)/.43)**2-((y+.424)/.716)**2)
   return V((x*s,y,z))
  def lines(a):
   h=.426+.177*sin(a)-.017*cos(2*a)
   return [h,.492+.018*cos(a-.14)] if s<0 and sin(a)<.529 else [h]
  def groove(a,h):return min(abs(u-h)for u in lines(a))
  def surface(a,h,delta=0):
   d=V((cos(a)*s,sin(a),sin((h-.5)*pi)*.574))
   return lung(a,h)+d*(delta-.058*exp(-((groove(a,h)/.015)**2))+.01*sin(19*a+23*h)*sin(62*h-5*a))
  def colour(a,h):
   a*=tau
   m=.713+.287*unit(groove(a,h)*39)
   return tint(mix('e47162','f79d89',h),m*(1+.033*cos(11*a+35*h)+.068*sin(18*a+56*h)*cos(22*a-24*h)))
  grid(93,77,lambda u,v:surface(u*tau,v),colour,True,s<0)
  for j in range(2 if s<0 else 1):
   path=arcs(0,tau,78) if not j else arc(-pi-.528,.526,53)
   pipe([lung(a,lines(a)[j])for a in path],.014,'a14044',6,not j)
  for i in range(42):
   a=rnd(0,tau);h=rnd(.199,.814)
   path=[surface(a+.172*u+.01*sin(u*6),h-.127*u+.009*sin(u*4),.008) for u in arc(0,1,8)]
   brush(path,.007,tint('c05662',rnd(.949,1.26)),5)
 part('膈肌','吸气时膈肌收缩，顶部下降，胸腔容积增大。平静呼气时膈肌舒张，顶部上升。模型夸张了起伏幅度。',(-1.062,-.691,-1.831),(-.177,-.137,-.741),blood,'pearl')
 def dia(t,h):
  a=t*tau;x=2.497*h*cos(a);y=h*1.334*sin(a)
  z=-2.36+.782*(1-h**4)-.271*exp(-2*x*x)+.069*y
  return V((x,y+.039,z))
 grid(98,35,dia,lambda u,v:mix('f7dcc2','bd4035',unit((v-.276)*2.482)),True,True)
 pipe([dia(t,1)for t in arcs(0,1,91)],.049,'c24f45',9,True)
 for q in arcs(0,1,115):
  brush([dia(q+.009*sin(h*4),h)+Z*.012 for h in arc(.293,1,14)],.012,tint('fca38e',rnd(.88,1.162)),5)
 part('肋骨','人通常有十二对肋骨，后端连接胸椎。吸气时肋骨向上、向外运动，呼气时复位。可切换完整胸廓观察。',(-2.28,-.347,.214),(.024,.211,.199),'9b6828','wax')
 for j in range(12):
  z=2.014-j*.329
  w=[1.673,1.991,2.227,2.317,2.388,2.467,2.533,2.598,2.635,2.626,2.552,2.498][j]
  d=.873+w*.241
  for s in [-1,1]:
   t=.72 if j==10 else .58 if j==11 else 1
   u=.882-.008*j if j<8 else .779-(j-8)*.061
   def rib(x):
    a=x*pi
    return V((s*(.116+w*sin(a)**.821),(.92*d)*cos(a)-.077*x,z-(.444+j*.051)*(1-cos(a))*.498-.089*x-.098*sin(a*1.391)))
   o.variant=0
   pipe([rib(h)for h in arc(.0,min(.547,t),23)],lambda a:(.078,.092-.019*cos(pi*a)),tissue(bone,.069),13)
   ball(rib(.03),(.168,.101,.094),'efd8ad',10,6)
   o.variant=1
   if min(u,t)>.547:
    pipe([rib(h)for h in arc(.547,min(u,t),19)],.079,tissue(cream),12)
   if j<10:
    a=rib(u);b=rib(1) if j<=6 else rib(u+.068)+.41*Z
    tube([a,a.lerp(b,.65)+Z*.031,b],.068,'d8ba8e',9,4)
   o.variant=None
 part('胸骨','胸骨位于胸廓前方正中，由肋软骨等结构与肋骨相连。默认取去前半部，便于观察肺和膈肌。',(.006,-1.393,.973),(.15,-.594,.337),'976623','wax',minor=True)
 tube([(0,-1.126,1.843),(0,-1.291,1.372),(0,-1.406,.639),(0,-1.436,-.644),(0,-1.408,-1.023)],lambda q:(.097,.194-.101*q**4),bone,14)
 ball((0,-1.165,1.603),(.297,.172,.291),tissue(cream),21,13,e=.638)
 part('胸椎','胸廓后方正中的支撑骨。胸椎与肋骨构成关节，肋骨可以随呼吸小幅转动。',(0,1.711,.418),(.007,.79,-.196),'916630','wax',minor=True)
 for j in range(12):
  z=2.021-.33*j
  a=V((0,1.217+.177*sin(j/5),z))
  ball(a,(.277,.221,.158),tissue(bone),16,9,e=.528)
  ball(a-Z*.16,(.207,.211,.056),'ddb58b',15,7,e=.521)
  tube([a,a+Y*.247,a+.507*Y-.176*Z],lambda t:.123-.055*t,bone,10,4)
 teach(o,'呼吸系统 胸腔 呼吸运动 吸气 呼气 膈肌 肋骨 肺','平静吸气时，膈顶部怎样运动？','膈肌收缩、肋骨上提 → 胸腔容积增大 → 肺内压暂时低于大气压 → 气体进入。',['下降','上升','保持不动'],'膈肌收缩后弧度减小，膈顶下降，同时肋骨上提。',['拖动膈肌，观察膈顶与肺下缘的相对位置。','切换完整胸廓，比较肋骨倾斜的方向。','分别观察左右肺叶，再切换到支气管树。'],[knob('breathD','吸气进度',0,100,49,'%'),pick('ribView','结构层次',['开胸观察','完整胸廓','支气管树'])],[['呼气末',dict(breathD=0,part=4)],['吸气末',dict(breathD=100,part=5)],['支气管分支',dict(ribView=2,part=1)]],'上下拖动膈肌或肺 · 点肋骨显示胸廓',first=4,layers=False)



def jointBone(a,b,r,col,cap=False,broad=False,lean=0):
 a=V(a);b=V(b);W=align(b-a,lean);L=(b-a).length
 scale=.146 if broad else .117
 def profile(t):
  return .461+.36*exp(-((t-.136)/scale)**2)+(.413 if not cap else .103)*exp(-((t-.864)/.134)**2)+.043*sin(1.54*t*pi)
 def shape(u,t):
  rad=tau*u
  w=r*profile(t)*(.92+.045*sin(rad*3+11*t)+.032*cos(2*rad-6*t))
  q=.062+.875*t
  return a+W@V((cos(rad)*w,sin(rad)*w*.894+.181*r*sin(pi*q),L*q))
 grid(24,21,shape,tissue(col,.064))
 for j in [0,1]:
  xw=1.064 if not j and broad else .968
  g=V(a).lerp(b,min(.133,.71*r/L) if not j else max(.87,1-.742*r/L))
  if cap and j:
   ball(g,(r*.787,r*.489,L*.115),tissue(col),20,13,W,e=.774)
   ball(g-Z*.063,(r*.561,r*.556,L*.091),tissue(col),15,10,W,e=.693)
  elif not j:
   ball(g,(r*xw,r*.849,min(r*.695,L*.125)),tissue(col),20,11,W,e=.694)
  else:
   for s in [-1,1]:
    ball(g+W@V((s*r*.357,0,L*.013)),(r*.516,r*.849,min(.714*r,.119*L)),tissue(cream),18,10,W,e=.84)
   ball(g-W@Y*r*.327,(r*.736,r*.52,L*.117),tissue(col),18,10,W)
 for i in range(6):
  u=rnd(.1,1.0)
  brush([shape(u+.026*t,t) for t in arc(rnd(.161,.44),rnd(.64,.827),8)],r*.024,tint(col,.84),5)
def handBones():
 o=organ('handBones','手的骨骼 · 从腕骨到指骨',(.471,.416,1),1.009)
 part('腕骨','八块小骨组成两列。旋转到侧面，注意掌侧突出的豌豆骨。',(-.228,-.273,-2.743),(.08,0,-.679),'ac521c','wax')
 rows=[(-.564,.081,-2.774,.346,.277,.336),(-.011,.072,-2.879,.275,.23,.263),(.511,.094,-2.733,.321,.241,.278),(.67,-.222,-2.695,.174,.178,.189),(-.812,-.056,-2.441,.298,.282,.23),(-.397,.003,-2.233,.255,.242,.259),(.114,.0,-2.282,.289,.306,.352),(.632,-.026,-2.294,.301,.234,.244)]
 for j,(x,y,z,w,h,d)in enumerate(rows):
  def shape(u,v,q):return (q[0]*(1+.087*cos(u*tau*3)+.072*sin(v*22)),q[1]*(1+.137*sin(19*u+.5*j)+.052*cos(17*v)),q[2]*(1+.076*cos(14*u+18*v)))
  ball((x,y,z),(w,h,d),tissue('f3ce91'),23,13,rot(.018,rnd(-.4,.42),rnd(-.21,.23)),.716,shape)
 part('掌骨','五块掌骨由腕部伸向五指。每块掌骨远端与近节指骨形成掌指关节。',(.038,-.102,-1.202),(.065,.301,-.107),peacock,'wax')
 starts=[(-.917,-.068,-2.308),(-.573,.016,-2.127),(-.063,-.025,-1.963),(.397,-.022,-2.012),(.821,-.062,-2.128)]
 joins=[(-1.983,-.459,-.973),(-.917,.035,.143),(-.107,-.076,.287),(.637,-.081,.142),(1.308,-.193,-.297)]
 for j,(a,b) in enumerate(zip(starts,joins)):
  jointBone(a,b,.267 if j else .288,'efd398',False,True,.122)
  p=V(a).lerp(V(b),.51)
  brush([V(a)+V((.091,-.145,0)),p-Y*.122,V(b)-Y*.168],.019,'d0a673',6)
 o.info['joints']=[]
 for j,(w,d,L)in enumerate([(.23,-.623,[1.046,.862]),(.21,-.146,[1.329,.811,.683]),(.218,-.012,[1.524,.978,.75]),(.206,.133,[1.431,.86,.68]),(.177,.316,[1.017,.663,.559])]):
  v=V(joins[j]);line=[v]
  for i,l in enumerate(L):
   a=d*.943**i
   v=v+V((l*sin(a),-.096*l*i-.129*(j==0),l*cos(a)))
   line.append(v)
  o.info['joints'].append([THREE(p)for p in line])
  title=['拇指','食指','中指','环指','小指'][j]
  tip=['拇指只有近节和远节两块指骨，少了中节指骨。','食指由近节、中节、远节三块指骨组成。','中指通常较长，能看到两处指间关节先后弯曲。','环指又称无名指，观察它与第四掌骨的连接。','小指同样有三块指骨，长度相对较小。'][j]
  part(title+'骨',tip,tup(line[-2].lerp(line[-1],.543)-Y*.086),((j-2)*.192,-.112,.625-.099*abs(j-2)),'9c6130','pearl',minor=j in [1,3])
  for i in range(len(L)):
   o.variant=i
   jointBone(line[i],line[i+1],w*.886**i,'f9dda5'if i%2==0 else 'edcf96',i==len(L)-1,lean=d)
  o.variant=None
 teach(o,'人体运动 骨骼 手 指骨 掌骨 腕骨 骨连接 关节','一只手的五个手指共有多少块指骨？','8 块腕骨 + 5 块掌骨 + 14 块指骨 = 27 块骨。这里只统计典型手骨，不含额外籽骨。',['14 块','15 块','27 块'],'拇指有两块指骨，其余四指各三块，共 2 + 4 × 3 = 14 块。',['先看腕骨和掌骨，数出指骨。','点一根手指再拖动，观察掌指和指间关节。','切换五指联动，从侧面观察。示意屈曲，拇指对掌动作从略。'],[knob('bendF','手指屈曲',0,100,23,'%'),pick('jointF','联动范围',['五指','拇指','食指','中指','环指','小指'])],[['张开手掌',dict(bendF=0)],['单看拇指',dict(jointF=1,bendF=65,part=2)],['屈曲四指和拇指',dict(bendF=85,part=4)]],'点一根手指单独观察 · 上下拖动手指屈伸',first=2)



def muscleSpindle(a,b,r,side,colour):
 # Biceps/triceps spindle with strands along the long axis, sculpted tendinous ends
 a,b=V(a),V(b);d=b-a
 def axis(t):return a+d*t+X*(side*.219*sin(pi*t))-Y*(.179*sin(pi*t))
 def shape(u,t,extra=0):
  q=tau*u+side*.365*cos(3*t)
  mag=r*(.122+.894*(max(0,sin(pi*unit((t-.12)/.72))))**.596)
  mag*=1+.041*sin(q*5+t*4)+.024*cos(q*13+t*7)
  return axis(t)+V((cos(q)*mag,sin(q)*mag*.839,0))*(1+extra)
 def tinting(u,t):
  x=.57+.294*sin(tau*3*u)+.133*cos(u*tau*5)
  k=unit(min((t-.1*x-.097)*9.,(.97-t-.168*x)*8.))
  return tint(mix('ffdaa7',colour,k),1+.084*sin(13*tau*u+6*t)+.041*cos(tau*35*u+3*t))
 grid(56,43,shape,tinting,True,True)
 for x in arcs(0,1,28):
  brush([shape(x+.014*sin(9*t+x),t,.011)for t in arc(rnd(.01,.24),rnd(.719,.977),22)],.011,mix(colour,'ffdead',rnd(.179,.643)),5)
 for k in [-1,1]:
  tube([a,a.lerp(b,.08)+Y*(.136*k)+X*(.084*side),axis(.233)+.154*Y*k],.047,'ffdab3',9,6)
def elbowPair():
 o=organ('elbowPair','屈肘伸肘 · 拮抗肌',(.481,.465,1),1.059)
 E=V((-.948,0,-1.197))
 part('肱骨','上臂骨与前臂的尺骨、桡骨在肘部组成关节。模型中固定上臂。',(-.939,-.211,.476),(.009,.406,.288),'92652d','wax')
 top=V((-.946,.086,2.088))
 jointBone(top,E,.331,'f2d6a6',False,True)
 ball(top,(.375,.352,.357),tissue(bone),27,16)
 ball(top+V((-.18,.045,.12)),.301,tissue('f8e9c9'),20,13)
 tube([top+V((-.304,.117,.459)),top+V((-.482,.169,.251)),top+V((-.521,.279,-.147)),top+V((-.774,.551,-.672))],.122,bone)
 bar(E+Y*.307,E-Y*.321,.306,cream,22,bevel=.074)
 ball(E-Y*.313,(.278,.146,.289),tissue(bone),20,13,e=.77)
 part('桡骨','靠近拇指的一侧。肱二头肌的远端肌腱附着在桡骨上，收缩时可牵拉前臂屈曲。',(1.151,-.307,-1.087),(0,-.46,.016),'99652d','wax')
 jointBone(E+V((.201,-.197,.164)),E+V((3.341,-.137,.283)),.247,'f2d39e',False,True)
 cyl(E+V((.31,-.246,.104)),.198,.123,cream,X,22,.041)
 ball(E+V((.588,-.234,.118)),(.171,.143,.13),bone)
 ball(E+V((3.212,-.135,.271)),(.191,.259,.236),tissue(cream),21,12,e=.677)
 part('尺骨','靠近小指的一侧。近端向后突出的部分叫鹰嘴，伸肌腱止于此处。',(1.349,-.126,-1.401),(.026,.116,-.459),'946331','wax')
 jointBone(E+V((.038,.131,-.286)),E+V((3.26,.104,-.225)),.227,'f1d29e',False,True)
 tube([E+V((.693,.171,-.278)),E+V((.193,.163,-.299)),E+V((-.198,.104,-.238)),E+V((-.29,.063,-.059))],.149,bone,16,8)
 ball(E+V((-.297,.08,-.051)),(.149,.19,.19),tissue(cream),19,10)
 part('肱二头肌','上臂前方的肌肉。图中用前侧的红色肌腹示意，屈肘时缩短、隆起。',(-.354,-.55,.426),(.55,-.282,.32),crimson,'resin')
 muscleSpindle((-.667,-.187,2.157),(-.356,-.234,-1.079),.356,1,'bd2d2c')
 part('肱三头肌','上臂后方的肌肉。伸肘时可牵拉尺骨。简化演示一对主要的拮抗肌，实际动作还有其他肌肉参与。',(-1.502,-.366,.507),(-.561,.015,.203),'ba4818','pearl')
 muscleSpindle((-1.379,.124,1.978),(-1.245,.08,-1.248),.349,-1,'cc5133')
 part('肘关节','观察屈伸时前臂绕关节转动，拖动前臂比较两块肌肉的外形。用蓝色显示关节面附近的软骨。',(-.956,-.496,-1.236),(-.296,-.226,-.383),'197887','resin',minor=True)
 ball(E-Y*.419,(.227,.081,.226),tissue('8ccec8'),22,14)
 ring(E-Y*.457,.181,.017,'d2f2da',25,7,Y)
 teach(o,'运动 骨骼肌 拮抗作用 肌肉 关节 屈肘 伸肘','不负重缓慢主动屈肘时，上臂前方哪块肌肉可以收缩并缩短？','主动屈肘时肱二头肌等屈肌收缩，主动伸肘时肱三头肌等伸肌收缩。',['肱二头肌','肱三头肌','膈肌'],'骨骼肌收缩产生拉力，一组拮抗肌可分别使关节向相反方向运动。',['先认清肱骨、尺骨和桡骨。','拖动前臂并观察前后两侧肌腹的变化。','分层看肌腱的附着端，判断屈、伸时的牵拉方向。'],[knob('armA','屈肘角度',24,132,89,'°')],[['接近伸直',dict(armA=24,part=4)],['屈肘',dict(armA=118,part=3)],['肘部结构',dict(armA=87,part=5,layer=82)]],'上下拖动前臂 · 点前后两侧肌肉演示屈伸',first=3)



def spineColumn():
 o=organ('spineColumn','脊柱 · 生理弯曲与椎间盘',(.226,.59,1),1.038)
 def axis(i):
  x=-1.71+.196*cos((i-3)*.368)+.119*cos((i-22)*.325)
  return V((x,0,2.977-(.153*i if i<=7 else 1.071+.193*(i-7)if i<=19 else 3.387+(i-19)*.246)))
 for j,(k,n,c,delta,tag,txt) in enumerate([(0,7,'efd994',.766,'颈椎','共七块。颈段向前凸，第一颈椎为环状。模型的前方在屏幕右侧。'),(7,12,'edc083',.255,'胸椎','共十二块。胸段向后凸，与十二对肋骨相连。'),(19,5,'f0d9ac',-.316,'腰椎','共五块。腰椎椎体较大，腰段向前凸。右侧放大显示的是腰椎结构示意。')]):
  part(tag,txt,tup(axis(k+n//2)-Y*.169),(-.141,-.091,delta),['ae6834','954b2c','a16b23'][j],'wax')
  for i in range(k,k+n):
   p=axis(i);a=.128+.00466*i
   U=V((1,0,.06*sin(i*.368)))
   b=(.054 if i<=6 else .071 if i<=18 else .089)
   if i:
    ball(p,(a,a*1.07,b),tissue(c),21,13,rot(0,.06*cos(i/3),0),e=.601)
    if i>1:
     v=p.lerp(axis(i-1),.5)
     ball(v,(a*.857,a*.962,b*.468),tissue('87afa8'),15,7,e=.486,kind='resin')
   else:ring(p-X*.059,.207,.048,c,21,7,Z)
   if i==1:cyl(p+Z*.095,.058,.183,c,Z,12,.021,.046)
   h=p-X*(a+.064)
   for s in [-1,1]:
    q=h+Y*(.116*s)
    tube([p+Y*(a*.655*s),q,h-X*.122],(.062 if i>7 else .05),c,7,3)
    ball(q,(.061,.064,b*1.251),tissue(cream),10,7)
    tube([q,q-X*.075+Y*.115*s-Z*.011],lambda t:.046+.013*t,c,7,3)
   tube([h-X*.092,h-X*.211-Z*.019,h-X*(.262 if j==0 else .313)-Z*(.144 if j==1 else .091)],lambda t:.053+.012*t,c,7,3)
 part('骶骨与尾骨','骶段向后凸。成人的骶骨由五块骶椎融合而成，下方连接尾骨。',(-1.811,-.179,-2.047),(-.352,.08,-.738),rust,'wax')
 def sacrum(t):
  return axis(23)+V((-.413*sin(t*2.14)-.119*t,0,-1.044*t-.123))
 q=linesample([sacrum(h)for h in arc(0,1,7)],3)
 pipe(q,lambda u:(.213-.127*u,.403-.333*u),tissue('e8b679'),25)
 for j in range(5):
  p=sacrum(.152*j)
  for s in [-1,1]:
   ball(p+Y*s*(.294-.039*j),(.178,.144,.131),tissue(bone),13,9)
   if j<4:ball(sacrum(.152*j+.088)+Y*s*(.361-.045*j),(.063,.03,.043),'a36944',11,7)
 for j in range(4):
  ball(q[-1]+V((j*.053,0,-j*.071)),(.097-.013*j,.102-.014*j,.084-.012*j),tissue(bone),11,7)
 part('椎体','右侧的结构做了放大。椎体在前，椎弓在后，围出中央的椎孔。',(1.523,-.564,.662),(.076,-.288,.241),'945227','wax')
 def vertebra(z,a=1):
  P=lambda x,y,h=0:V((1.433+a*x,a*y,z+a*h))
  ball(P(0,-.401),(.863*a,.627*a,.336*a),tissue('e3bc83'),39,21,e=.583,warp=lambda u,v,q:(q[0]*(1-.068*cos(6*u*pi)),q[1]+a*.051*cos(2*tau*u),q[2]))
  for s in [-1,1]:
   tube([P(s*.560,-.209),P(s*.51,.462),P(s*.341,.801),P(0,.911)],lambda t:a*(.179+.049*sin(5*t)),bone,15,7)
   ball(P(s*.562,.524,.119),(.183*a,.169*a,.327*a),tissue('f1cf92'),19,10,rot(0,s*.212,.138))
   ball(P(s*.548,.475,.346),(.176*a,.129*a,.074*a),'f4f2da',17,9)
   tube([P(s*.497,.512),P(s*1.05,.617,-.039),P(s*1.369,.831,.064)],lambda t:a*(.151-.059*t+.074*t**5),cream,17,6)
  tube([P(0,.849),P(0,1.364,-.069),P(0,1.65,-.089)],lambda t:a*(.216-.118*t+.096*t*t),bone,17,6)
  for h in arc(-.192,.191,5):
   brush([P(.864*sgnp(cos(t),.583),-.405+.629*sgnp(sin(t),.583),h+.01*sin(4*t))for t in arc(-pi+.214,-.242,28)],.004,'efc790',5)
 vertebra(.347)
 part('椎间盘','位于相邻椎体之间，起连接和缓冲作用。分开上下两块腰椎，观察椎间盘位置。',(1.543,-1.087,-.165),(.24,-.349,-.036),peacock,'resin')
 ball((1.433,-.389,-.157),(.855,.688,.199),tissue('59a5ae'),40,17,e=.549)
 for h in [-.25,-.185,-.119,-.053]:
  ring((1.435,-.391,h),(.849,.68),.022,'b1e7dd',45,8)
 ball((1.433,-.407,.026),(.428,.313,.036),tissue('e7efde'),22,11)
 part('相邻腰椎','比较上下的两个椎弓。椎孔逐层对齐，形成椎管。',(1.277,-1.047,-.674),(.164,-.292,-.449),'886023','wax',minor=True)
 vertebra(-.687,1.058)
 part('神经通道','相邻的椎孔相连成为椎管。黄色束线示意穿行的神经结构和分出的神经根，图中省略了膜性包被。',(1.424,.197,1.171),(.141,.74,.084),honey,'resin',minor=True)
 for i in range(12):
  a=i*tau/12;r=.135+.029*sin(3*a)
  tube([(1.426+r*cos(a+.203*t),.426+r*sin(a+.203*t),t)for t in arc(-1.579,1.51,6)],.047,'f4b548',9,4)
 for s in [-1,1]:
  for k in [-1,0,1]:
   tube([(1.43+s*.144,.423+.047*k,-.043),(1.435+s*.571,.316+.048*k,-.236),(1.433+s*1.407,.261+.078*k,-.267)],.044,'fdbe46',9,6)
 teach(o,'骨骼 脊柱 脊髓 腰椎 颈椎 胸椎 椎间盘 椎管','侧面看正常成人脊柱，向前凸的是哪两段？','颈椎 7 块、胸椎 12 块、腰椎 5 块，另有骶骨与尾骨。',['颈段和腰段','胸段和骶段','胸段和腰段'],'颈、腰段向前凸，胸、骶段向后凸。生理弯曲和椎间盘共同参与缓冲。',['依照左侧模型从上向下找出四个生理弯曲。','上下拖动放大的腰椎，观察椎间盘。','旋转模型，从上面观察椎孔与神经通道的相对位置。'],[knob('vertebraGap','椎间分解',0,100,37,'%')],[['正常相邻',dict(vertebraGap=0,part=4)],['分解单节',dict(vertebraGap=86,part=5)],['神经通道',dict(part=7,vertebraGap=76)]],'拖动放大的腰椎 · 点椎间盘分开 · 转到俯视',first=5,layers=False)


# ORGAN
if __name__=='__main__':
 for f in [brainLayers, visualRelay, hearingCells, pelvicSection, waterSignal, heartRooms, chestCage, handBones, elbowPair, spineColumn]:
  if active(f.__name__):f()
 publish('bio','ComparativeAnatomy','count-')

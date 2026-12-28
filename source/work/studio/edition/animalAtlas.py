"""Marine animals and land fauna. Articulated wings, bodies and limbs for visual comparison."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anatomyII import *
ink='202036';night='142944';teal='157e95';ice='86d1dc';white='fff6d8';navy='283854'
def animal(key,title,view=(.233,.475,1),fit=1.052,g='初中',cat='动物'):
 o=body(key,title,view,fit,g,cat);o.info['animal']=True;return o
def pupil(p,r,d=-Y,iris='d49724',wide=1):
 p=V(p);d=V(d).normalized();W=align(d)
 if wide<.993:
  right=Z.cross(d).normalized();W=M([right,d.cross(right),d]).transposed()
 ball(p,(r,r,r*.802),ink,21,12,W)
 ball(p+d*.537*r,(.851*r,.851*r,r*.284),tint2(iris),21,11,W,kind='pearl')
 ball(p+d*.761*r,(.591*r*wide,.599*r,.219*r),'101523',18,11,W,kind='resin')
 ball(p+W@V((-.249,.318,.954))*r,r*.149,'feffff',11,6,kind='porcelain')
 bead(p+W@V((.331,-.086,.938))*r,r*.066,'ceefee')
def gradient(cols,t):
 k=unit(t)*(len(cols)-1);idx=min(len(cols)-2,int(k))
 return mix(cols[idx],cols[idx+1],k-idx)
def blended(c,k=1):return lambda u,v:tint(c,.996+.044*k*(sin(97*u+8*v)+.71*cos(23*u-41*v)+.44*cos(43*v+12*u)+.21*cos(37*u+59*v)))
def facet(p,q,W,d,c,back='38324f'):
 curve([p,V(p).lerp(V(q),.36)+V(d)*.67,V(p).lerp(V(q),.76)+V(d)*.815,q],lambda t:W*(.031+.97*sin(pi*t)**.753),c,13,6)

def medusaBell():
 o=animal('medusaBell','水母 · 辐射对称与搏动',(-.391,.421,1),1.012)
 part('伞部','从上方观察，伞部围绕中央轴线展开。模型突出水母的辐射对称，并把四组重复结构用颜色区分。',(-1.346,-.933,1.382),(.036,0,.833),teal,'ice')
 def dome(t,u,h=0):
  a=u*pi*.5
  r=1.939*sin(a)*(1+.017*cos(8*t)*u+.022*cos(24*t)*u**5)
  z=.511+1.23*cos(a)+.036*cos(24*t)*u+.04*cos(8*t)*u-.042*cos(t*4)
  return V((r*cos(t),r*sin(t),z+h))
 grid(176,42,lambda u,t:dome(u*tau,t),lambda u,t:tint(gradient(['97fcf1','4885eb','00bfc9','4547a8','c7f1ff'],t),1+.076*cos(16*tau*u+.108*sin(t*8))),True,True)
 group('resin')
 for h in [0,-.066]:
  pipe([dome(t,1,h)for t in arcs(0,tau,217)],.044 if not h else .022,'2c579b' if h else '63c8cf',9,True)
 for u in arcs(0,tau,16):
  pipe([dome(u+.027*sin(h*11),h,.003)for h in arc(.103,.957,33)],lambda v:.011+.027*(1-v)**2,'a0f0e8',7)
  for s in [-1,1]:
   brush([dome(u+s*.139*v**.731,.45+.471*v,.003)for v in arc(0,1,20)],.013,'bcfff9',6)
 for j in range(145):
  t=rnd(0,tau);u=rnd(.123,.89)
  bead(dome(t,u,.004),rnd(.011,.032),'e6f8ff')
 part('四组重复结构','四个马蹄形结构代表海月水母常见的生殖腺。转动模型，将相邻的结构进行比较。',(-.518,-.621,1.538),(.04,-.133,.13),'8a4794','pearl')
 for j in range(4):
  a=j*tau/4+pi*.25
  def curveAt(t,h):
   x=.779+.362*cos(t);y=.415*sin(t)
   return V((x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),1.531+.137*h-.101*cos(t)))
  path=[curveAt(t,0)for t in arc(-2.139,2.139,53)]
  pipe(path,lambda t:.066+.067*sin(t*pi),'af579e',17)
  for h in arc(.092,.893,27):
   t=(h-.5)*4.278
   v=curveAt(t,.752)
   ball(v,(.048,.051,.044),tissue('f9b3d8'),10,7)
  brush([curveAt(t,-.29)for t in arc(-2.139,2.139,29)],.069,'974595',9)
 part('口腕','四条较宽的口腕位于伞下，周缘弯曲起伏。仔细对照它们与边缘细触手的区别。',(-.531,-.506,-.847),(-.253,0,-.771),plum,'pearl')
 for j in range(4):
  a=tau*.25*j+pi*.261
  def oral(u,t):
   r=lerp(.091,.766,t)+(.21*sin(8*t+j*2)+.077*cos(5*t))*t
   phi=a+.38*sin(4*t+.117*j)+.083*t*sin(11*t)
   x=lerp(-.38,.38,u)*(.411+.67*sin(pi*t))
   q=V((r*cos(phi)-x*sin(phi),r*sin(phi)+x*cos(phi),.919-2.658*t))
   return q+V((cos(t*24+j),sin(t*24+j),cos(t*14)))*(.044+.081*cos(t*31))*abs(2*u-1)**2
  grid(9,89,oral,lambda u,v:gradient(['623d93','9d75ce','88cbe9','4090cf','77549e'],u),False)
  for u in [0,.5,1]:
   pipe([oral(u,t)for t in arc(0,1,87)],.035,'c7dcfa'if u else'7658af',7)
  for t in arc(.19,.951,17):
   for u in [0,1]:bead(oral(u,t),.043,'cb8acc')
 ball((0,0,.917),(.456,.456,.344),tissue('b24ba1'),22,13)
 part('触手','许多细长的触手分布在伞缘。拖动时注意它们沿周缘重复分布。',(1.363,-1.327,-.579),(.128,.014,-.418),sky,'resin')
 for i,a in enumerate(arcs(0,tau,72)):
  anchor=dome(a,1,-.056);L=rnd(.549,1.097)+.41*(i%3==0)
  def axis(q):
   d=V((.113*q*sin(7*q+2*a),.132*q*cos(6*q+4*a),-q*L))
   return anchor+d+.053*V((cos(a),sin(a),0))*sin(pi*q)*3
  pipe([axis(h)for h in arc(0,1,25)],lambda t:.009+.017*(1-t)**.714,tissue('4973bb'if i%3 else '2a9ea8'),6)
  if i%2==0:bead(anchor,.061,'fca258')
 part('中央轴线','打开参考轴与过轴的对称面，沿着轴线向下俯视。示意面可以绕轴转动，真实个体存在差异。',(0,0,2.114),(.01,.508,.123),'c86124','gold',minor=True)
 cyl((0,0,.057),.022,4.363,'ef891a',Z,17)
 for j in [-1,1]:ball((0,0,.057+2.17*j),.069,'ff9e28')
 box((0,0,.112),(4.611,.009,4.006),'69e9fb',0,kind='ice')
 for s in [-1,1]:
  bar((-2.31,0,.112+2.008*s),(2.31,0,.112+2.008*s),.013,'2596ba',10)
 teach(o,'刺胞动物 辐射对称 海月水母 伞 口腕 触手 体形 动物 对称面','海月水母围绕中央轴线重复排列的结构体现什么特征？','从伞顶向下观察，器官围绕中央轴排列，体现辐射对称。',['辐射对称','只有左右对称','完全不对称'],'辐射对称的动物，经过身体纵轴的多个平面可以把身体分成大致相等的两部分。',['转到俯视方向找四组马蹄形结构。','打开对称面，绕轴每转过约四分之一圈，比较对应位置。','播放搏动，比较伞部收缩和展开时的外形。'],[knob('beatJ','搏动相位',0,360,49,'°'),pick('planeJ','对称面',['隐藏','显示']),knob('cutJ','参考面方位',0,180,45,'°')],[['俯视对照',dict(planeJ=1,part=1)],['收拢伞部',dict(beatJ=180,part=0)],['下方口腕',dict(beatJ=0,part=2)]],'上下拖伞部 · 点马蹄形结构看对称面 · 左右转面',first=0)



def localBody(o,at,scale=1,angles=(0,0,0)):
 # local origin is a joint or the centre of each complete animal
 before={k:len(b.v)for k,b in o.bodies.items()}
 first=len(o.parts);p=V(at);W=rot(*angles)
 def m(q):return p+W@V(q)*scale
 def done():
  for k,b in o.bodies.items():
   n=before.get(k,0)
   if len(b.v)>n:b.v[n:]=[tuple(m(v))for v in b.v[n:]]
  for part in o.parts[first:]:
   x,z,h=part['pin']
   part['pin']=THREE(m((x,-h,z)))
 return done
def fishFan(a,b,c,d,W,col,border,n=15):
 a=V(a);b=V(b);c=V(c);d=V(d);W=V(W)
 def petal(t,u):
  p=a.lerp(b,t);q=c.lerp(d,t)+W*sin(pi*t)
  return p.lerp(q,u)+W*(.208*sin(pi*u)+.064*sin(pi*n*t)**2*u)
 grid(n*3,5,petal,lambda t,u:mix(col,border,.87*u+.121*sin(tau*t*n)),False)
 for t in arc(0,1,n):
  pipe([petal(t,u)for u in arc(0,1,7)],lambda u:.017-.012*u,tint(border,1.178),5)
 pipe([petal(t,1)for t in arc(0,1,n*3)],.011,border,6)
def carpBody(o,many=True):
 # X along lateral line, head at -X
 points=[(-2.077,.051,.03),(-1.756,.384,.377),(-1.171,.556,.664),(-.457,.636,.814),(.321,.562,.752),(.992,.382,.556),(1.452,.209,.327),(1.846,.128,.212)]
 tab=linesample(points,14)
 def surface(u,t,lift=0):
  a=u*(len(tab)-1.001);i=floor(a)
  x,w,h=tab[i].lerp(tab[i+1],a-i)
  return V((x,(w+lift)*cos(t),(h+lift)*sin(t)+.071*sin(pi*u)-.03))
 def color(u,t):
  k=.5+.5*sin(u*tau)
  return tint(gradient(['fef1bc','ffe6a4','f49e28','c4701b','83602d','295363'],k),.91+.098*sin(t*14+u*12)+.08*sin(u*24))
 grid(61,93,lambda u,t:surface(t,tau*u),color,True)
 group('resin')
 for s in [-1,1]:
  for j,theta in enumerate(arc(-1.16,1.169,10 if many else 6)):
   for i,t in enumerate(arcs(.284,.956,16 if many else 10)):
    def here(h,k=0):
     t0=t+.017*(j%2)+.035*h
     x=theta+k
     return surface(t0,pi-x if s<0 else x,.014)
    def edge(u,v):
     k=(2*u-1)*(.107 if many else .179)
     return here(-.471+.95*v*(1-.826*(2*u-1)**2),k)
    colorA=gradient(['ffe1a2','e2982e','c96621','686b31','375562'],unit(.47+.364*theta+.059*cos(18*t)))
    grid(5,2,edge,lambda u,v:tint(colorA,1.127-.21*v+.061*cos(u*3)),False)
    if many:brush([edge(u,1)for u in arc(0,1,7)],.008,'ffc66b',5)
  eye=surface(.17,pi-.397 if s<0 else .397,.017)
  ball(eye,.163,tissue('ffb532'),17,10)
  pupil(eye+Y*s*.07,.124,V((-.36,s,.279)))
  pipe([surface(.271+.026*cos(x*1.771),pi-x if s<0 else x,.029)for x in arc(-1.35,1.24,31)],.028,'fed487',9)
  curve([(-2.027,.121*s,.002),(-2.081,.277*s,-.09),(-2.011,.395*s,-.284),(-1.91,.442*s,-.341)],lambda t:.022-.016*t,'cf7813',7,4)
  fishFan((-.824,s*.515,-.319),(-.511,s*.517,-.39),(-.204,s*1.093,-.545),(.105,s*.924,-.518),(.08,s*.117,-.047),'eb801e','e95c19',9)
 ring((-2.038,0,-.026),(.161,.098),.036,'fd9d47',21,8,X)
 tubeShape((-2.061,-.15,-.025),(-2.061,.15,-.025),.066,.042,'8d4b21',14,7)
 fishFan((-.858,0,.777),(1.11,0,.526),(-.622,0,1.188),(1.339,0,.62),(.041,0,-.061),'f29726','b55020',21)
 fishFan((.859,0,-.476),(1.232,0,-.329),(1.106,0,-.759),(1.475,0,-.543),(.044,0,-.022),'f97f24','ad4817',9)
 fishFan((1.763,0,.178),(1.763,0,-.175),(2.672,-.056,.788),(2.626,.019,-.793),(-.376,.132,.047),'ffc440','cd4f18',18)
def marshFrog():
 ball((.226,.029,.463),(.909,.634,.443),blended('4f932b'),35,19,rot(0,.146,0))
 ball((-.127,0,.366),(.841,.542,.328),tissue('f7e99a'),28,16)
 ball((-.717,0,.652),(.704,.707,.397),tissue('65a932'),31,17,rot(0,-.146,0),.811)
 ball((-.767,0,.419),(.647,.656,.223),tissue('d7d675'),25,14,e=.725)
 for s in [-1,1]:
  def P(x,y,z):return V((x,y*s,z))
  p=P(-.807,.412,.927)
  ball(p,(.321,.283,.303),tissue('54982d'),19,11)
  pupil(p+P(-.106,.098,.014),.217,P(-.727,.682,.168),'dd9221',1.119)
  ball(P(-1.319,.214,.649),(.046,.038,.031),'273116',11,7)
  tube([P(-1.409,0,.538),P(-1.333,.423,.523),P(-1.034,.622,.526),P(-.542,.718,.616)],.017,'6e592c',7)
  ball(P(-.413,.669,.781),(.126,.034,.138),tissue('ab8537'),14,10,rot(0,0,.123*s))
  ring(P(-.413,.692,.781),.126,.012,'dacc6a',20,6,Y)
  for j in range(2):
   line=[P(-.429,.536,.45),P(-.292,.81,.217),P(-.92,1.011,.115)] if j==0 else [P(.672,.366,.551),P(.068,.806,.369),P(1.19,.929,.262),P(.624,1.217,.094)]
   if j:
    ball(P(.587,.691,.451),(.656,.332,.394),tissue('70aa2b'),26,14,rot(.121,.04,.124*s))
   for a,b in zip(line,line[1:]):
    tube([a,a.lerp(b,.473)+Z*.047,b],lambda t:.114+.044*sin(pi*t)-t*.027,'6ca82f',13,5)
    ball(b,.099,'9db634',13,8)
   if j:
    b=line[-2]
    ball(b+V((-.006,-.068*s,.014)),.159,tissue('609932'),15,10)
   for v in arc(-.513,.636,3+j):
    a=line[-1];b=a+P(-.338*cos(v),.438*sin(v),-.064)
    tube([a,b.lerp(a,.49)+Z*.025,b],lambda t:.057-.032*t,'98be38',8,4)
    ball(b,(.064,.058,.034),'b3cd50',10,6)
  tube([P(-.616,.495,.916),P(-.221,.411,.861),P(.326,.446,.804),P(.741,.372,.636)],.021,'e2d649',7,6)
 for _ in range(51):
  a=rnd(0,tau);t=rnd(-.159,1.3)
  q=V((.226,0,.463))+rot(0,.146,0)@V((.911*cos(a)*cos(t),.642*sin(a)*cos(t),.44*sin(t)))
  ball(q,(rnd(.03,.096),rnd(.031,.064),.033),R.choice(['b4ca36','335420','275630']),9,5)
def turtleBack():
 ball((0,0,.461),(1.457,1.093,.58),blended('635929'),31,17)
 ball((0,0,.236),(1.388,1.05,.198),tissue('dbc269'),33,13)
 def lid(x,y):
  return V((1.53*x,1.116*y,.393+.864*sqrt(max(.01,1-.93*(x*x+y*y)))))
 def platelet(P,col):
  seq=looped([(a,b,0)for a,b in P],3)
  q=sum(seq,V((0,0,0)))/len(seq)
  def edge(t,h):
   v=q.lerp(seq[round(t*len(seq))%len(seq)],h)
   return lid(v.x,v.y)+Z*(.046*cos(pi*h*.79)-.024*h**12)
  grid(len(seq),8,edge,lambda u,v:tint(col,1.041-.24*v**5+.179*cos(v*23)),True,True)
  for h in [.526,.939]:pipe([edge(a,h)for a in arcs(0,1,len(seq))],.009,'bda04a',5,True)
 for i in range(5):
  u=lerp(-.956,.956,(i+.5)/5);w=.196;h=.311-.091*u*u
  platelet([(u-w,-.609*h),(u,-h),(u+w,-.609*h),(u+w,.609*h),(u,h),(u-w,.609*h)],'82702c')
 for s in [-1,1]:
  for i in range(4):
   a=(i-2)*.427;b=a+.427
   c=s*.938*sqrt(1-a*a);d=s*.938*sqrt(1-b*b)
   platelet([(a,.239*s),(b,.239*s),(b,d),((a+b)/2,s*.932*sqrt(1-(a+.211)**2)),(a,c)],'77833a')
  for k in [0,1]:
   h=-1 if not k else 1
   a=V((.796*h,.671*s,.379));b=V((1.169*h,1.032*s,.116))
   tube([a,b.lerp(a,.496)+.091*Z,b],lambda t:.247-.103*t,'557239',16,6)
   foot=V((.086*h,s*.033,-.014))
   ball(b+foot,(.231,.207,.119),tissue('69873e'),18,12,rot(.047,.102*h,.14*s*h),e=.682)
   for j in range(4):
    pos=a.lerp(b,.088+.211*j)
    ring(pos,.209-.018*j,.013,'a0a84b',16,6,b-a)
   for m in [-1,0,1]:
    x=b+V((h*.259,s*.096*m,.007))
    tube([x,x+X*h*.093,x+V((.136*h,0,-.059))],lambda t:.045-.041*t,'ead491',7,4)
  for t in arcs(0,pi,13):
   c=cos(t);d=sin(t)*s
   ball(lid(c,d),(.162,.169,.078),tissue('837833'),12,8,rot(0,.07,t),.719)
 tube([(-1.06,0,.466),(-1.424,0,.337),(-1.79,0,.647)],.237,'6f7e37',17,6)
 ball((-1.78,0,.706),(.412,.317,.293),tissue('849d42'),24,14)
 for s in [-1,1]:
  pupil((-1.932,.236*s,.774),.128,V((-.556,s,.254)),'ecb348')
  pipe([(-2.168,.051*s,.633),(-2.096,.18*s,.623),(-1.957,.268*s,.653)],.018,'674c17',7)
  brush([(-1.951,.261*s,.678),(-1.68,.328*s,.663),(-1.538,.257*s,.577)],.031,'f8d778')
 tube([(1.042,0,.347),(1.626,0,.238),(1.903,0,.132)],lambda t:.136-.127*t,'82662b',12,6)
def tidalVertebrates():
 o=animal('tidalVertebrates','鱼、两栖动物与爬行动物',(-.211,.438,1),1.04)
 o.info['originA']=[]
 for i,(spot,f,angle,fun,name,detail,anchor,col) in enumerate([
 ((-.121,.147,1.144),.928,.078,lambda:carpBody(o),'鲤鱼','用鳃呼吸，借助鳍与身体的协调运动游泳。侧面可以看到鳃盖和成排的鳞片。',(-.372,-.611,.146),rust),
 ((-1.689,0,-1.942),.975,.719,marshFrog,'蛙','成蛙有四肢，后肢较强，主要用肺呼吸，皮肤也参与气体交换。',(-.247,-.673,.591),pine),
 ((1.843,0,-1.847),.876,.081,turtleBack,'龟','龟属于爬行动物，有角质的鳞和甲，用肺呼吸。生活在水中也要到水面换气。',(-.203,-.717,.859),'8b6b26')]):
  done=localBody(o,spot,f,(0,0,angle))
  part(name,detail,anchor,((i-1)*.299,.031,.411 if not i else -.263),col,'pearl')
  fun();done()
  o.info['originA'].append(THREE(V(spot)+Z*[.062,.591,.58][i]))
 teach(o,'两栖动物 爬行动物 鱼 鳃 肺 皮肤 运动 蛙 龟','生活在水中的龟为什么仍需要到水面呼吸？','鱼主要用鳃呼吸，成蛙用肺并借助皮肤，龟用肺呼吸。',['龟用肺呼吸','龟只能用皮肤呼吸','龟靠鳃呼吸'],'栖息地点不能单独决定动物的类别。应结合身体结构和呼吸方式判断。',['从鳍、四肢、体表找差异。三个模型分别放大，并不按体长比例展示。','点一个动物，观察它的结构。左右拖动可换角度。','返回三者对照，比较成蛙和幼体的呼吸差别。'],[pick('animalView','观察对象',['三者对照','鲤鱼','蛙','龟']),knob('angleV','转动角度',-110,110,0,'°')],[['对照观察',dict(animalView=0,part=0)],['看后肢',dict(animalView=2,part=1,angleV=-71)],['看龟甲',dict(animalView=3,part=2,angleV=42)]],'点模型切换对照与单体 · 左右拖转身',layers=False)



def anemonefish(o,p,scale=1,yaw=.074,tilt=.05):
 done=localBody(o,p,scale,(0,tilt,yaw))
 points=[(-1.306,.034,.057),(-1.161,.229,.318),(-.92,.345,.481),(-.406,.407,.598),(.028,.394,.575),(.46,.289,.482),(.907,.137,.261),(1.068,.107,.159)]
 tab=linesample(points,11)
 def shell(u,v):
  a=u*(len(tab)-1.001);i=int(a)
  x,w,h=tab[i].lerp(tab[i+1],a-i)
  return V((x,w*cos(v),h*sin(v)+.038*cos(u*3)))
 # Include every border in the meridian so the stripes follow the body without stair steps.
 def zebra(t,u):
  a=t*tau
  e=[0,.231+.016*cos(2*a-.45),.527-.045*exp(-((sin(a)-.167)/.293)**2),.879+.012*sin(2*a),1]
  edges=[(0,'fa6010')]
  for k in (1,2,3):
   w=[0,.053,.062,.031][k]
   for b,c in [(-w-.021,'fb6b0a'),(-w-.016,'242533'),(-w-.002,'19172b'),(-w+.003,'fff9dc'),(w-.003,'fff9dd'),(w+.002,'201c29'),(w+.016,'232132'),(w+.021,'f76610')]:
    edges.append((e[k]+b,c))
  edges.append((1,'e85c0e'))
  f=u*(len(edges)-1);j=min(int(f),len(edges)-2)
  x=lerp(edges[j][0],edges[j+1][0],f-j)
  c=mix(edges[j][1],edges[j+1][1],f-j)
  return shell(x,a),tint(c,1+.056*sin(t*209+44*x)+.041*cos(x*92+t*33))
 grid(59,100,lambda u,v:zebra(u,v)[0],lambda u,v:zebra(u,v)[1])
 def fin(q0,q1,q2,q3,w):
  def loc(u,v):
   return V(q0).lerp(V(q1),u).lerp(V(q2).lerp(V(q3),u)+V(w)*sin(pi*u),v)
  grid(27,25,loc,lambda u,v:'fff7cf'if v>.963 else '282330'if v>.81 else tint('fa7e0d',.999+.177*cos(29*u*pi)),False)
  for u in arc(.022,.971,10):
   brush([loc(u,v)for v in arc(.012,.815,6)],.007,'fac13d',5)
  pipe([loc(u,1)for u in arc(0,1,23)],.012,'fee3a5',6)
 for s in [-1,1]:
  pupil((-1.002,.283*s,.172),.146,V((-.306,s,.272)),'fd920d')
  fin((-.655,.37*s,.08),(-.628,.321*s,-.249),(-.218,.664*s,.161),(-.252,.588*s,-.264),(.091,.094*s,-.066))
  fin((-.47,s*.096,-.471),(-.192,.065*s,-.49),(-.391,.312*s,-.727),(-.14,.191*s,-.631),(.059,.05*s,-.097))
  pipe([(-1.288,.053*s,.043),(-1.273,.177*s,.024),(-1.163,.234*s,.049)],.012,'9e3722',6)
 fin((-.831,0,.455),(.123,0,.47),(-.641,0,.663),(.191,0,.601),(.068,0,.154))
 fin((.04,0,.468),(.951,0,.072),(.146,0,.596),(.836,0,.249),(.083,0,.13))
 fin((.038,0,-.43),(.873,0,-.164),(.222,0,-.66),(.839,0,-.317),(.052,0,-.114))
 fin((.961,0,.087),(.961,0,-.153),(1.456,0,.391),(1.488,0,-.457),(.174,.057,.023))
 done()
def reefPartners():
 o=animal('reefPartners','种间互利 · 小丑鱼和海葵',(.363,.49,1),1.026,'高中','生态')
 part('小丑鱼','小丑鱼在海葵的触手之间得到庇护。观察它从开放水域进入触手间隙时的位置变化。',(.792,-.427,1.238),(.466,-.246,.575),rust,'resin')
 anemonefish(o,(1.26,-.286,1.249),.842,-.076,.072)
 part('海葵触手','海葵是刺胞动物。触手帮助捕食和防御。特定小丑鱼能与相应海葵共处，这种关系具有选择性。',(-1.313,-.713,.313),(-.181,-.074,.598),'933597','pearl')
 base=V((-.867,-.131,-.287))
 for j,(h,n)in enumerate([(.27,9),(.57,13),(.826,19),(1.039,24),(1.194,26)]):
  for i,a in enumerate(arcs(0,tau,n)):
   a+=.14*j
   r=V((cos(a),sin(a),0));d=V((-sin(a),cos(a),0))
   H=rnd(.865,1.687)-.263*(j/4)
   L=.336*j/4+.133*rnd(.6,1.32)
   b=base+r*h-.067*j*Z
   jitter=rnd(-pi,pi);D=rnd(-.182,.182)
   width=rnd(.078,.133)
   def pos(t):
    return b+Z*(H*t)+r*(L*t*t+.131*sin(6*t+jitter))+d*(D*t+.105*sin(5*t+.41*i))
   pipe([pos(t)for t in arc(0,1,21)],lambda t:width*(1.26-.42*t+.492*exp(-((t-.89)/.097)**2)),lambda u,t:tint(gradient(['233479','176f97','34b4a9','48c3b7','73e0b7','e58285','ed679b'],t),1+.082*cos(5*u*tau+.4*i)),11)
   ball(pos(1),width*.998,tissue('fa92a4'),13,8)
   ball(pos(1)+Z*.656*width,width*.459,'ffcdaf',9,6)
 part('口盘与体柱','口盘四周长着触手，体柱下端有附着结构。小丑鱼还可驱赶部分啃食海葵的动物，海葵也能获益。',(-.845,-1.256,-.771),(-.576,-.246,.085),'9e3866','pearl')
 def trunk(u,v):
  r=.743+.57*v**2+.088*sin(11*v+3*u*tau)+.057*cos(u*tau*23)
  return base+V((r*cos(u*tau),r*sin(u*tau),-1.028+.811*v))
 grid(92,25,trunk,lambda u,v:tint(gradient(['7d3659','bf627a','ae4772','87447e'],v),1+.18*cos(21*tau*u+4*v)))
 for t in arcs(0,1,33):brush([trunk(t+.004*sin(v*9+17*t),v)for v in arc(.059,.96,13)],.018,'fc8792',7)
 ball(base-.243*Z,(1.327,1.3,.232),tissue('883c76'),31,17)
 ring(base,(.368,.229),.169,'fa94ab',27,9)
 part('礁体','海葵依附于合适的基底。这里用一小段礁石定位，比较生物之间的关系与生物和环境之间的关系。',(.641,-1.208,-1.621),(.012,.032,-.447),'814727','rock')
 for j in range(32):
  a=tau*j/32
  h=1.935+.146*cos(6*a)
  w=rnd(.331,.809)
  p=V((h*cos(a)*1.231,1.476*sin(a),-1.725+.178*sin(5*a)))
  ball(p,(w,w*.95,w*.556),blended(R.choice(['c48561','ac624b','d79869','e4a979','804e38'])),15,10,e=.741)
  for k in range(8):
   pos=p+V((rnd(-w*.511,w*.511),rnd(-w*.46,w*.46),w*.515))
   bead(pos,rnd(.018,.068),R.choice(['d6c489','844430']))
 ball((0,0,-1.719),(2.66,1.77,.516),tissue('ce9063'),38,17)
 for j in range(14):
  p=V((rnd(.692,1.99),rnd(-1.115,.648),-1.477))
  for k in range(4):
   z=rnd(.224,.672)
   end=p+V((rnd(-.231,.196),rnd(-.276,.313),z))
   d=end-p
   bar(p,end,.123,'da5d32',10)
   ring(end,.101,.029,'f4a44d',14,6,d)
   cyl(end,.069,.016,'8d3431',d,11)
 part('同类个体','两条小丑鱼之间属于同种生物的关系。辨析种内关系和种间关系时，先辨认相互作用的对象。',(-1.311,.227,1.48),(-.299,.146,.679),rust,'resin',minor=True)
 anemonefish(o,(-1.488,.483,1.189),.51,pi+.262,.013)
 teach(o,'生态系统 群落 种间关系 互利共生 小丑鱼 海葵 捕食','如果小丑鱼得到庇护，海葵的部分捕食者也被小丑鱼驱走，这属于什么关系？','两种生物在相互作用中均能获益，属于种间互利。',['互利','竞争','寄生'],'题设中两个物种都获益。观察对象变化时，关系的类别也可能改变。',['点触手和小丑鱼，说明各自的作用。','让前景的小丑鱼向海葵游去，观察位置。','分别选两条小丑鱼，再比较它们与海葵的关系。'],[knob('clownD','游近海葵',0,100,13,'%'),knob('anemoneD','触手摆动',0,360,66,'°')],[['开放水域',dict(clownD=0,part=0)],['触手之间',dict(clownD=94,part=1)],['同种个体',dict(part=4)]],'左右拖动小丑鱼 · 上下拖触手 · 分层看口盘',first=0)



def antenna(seed,end,curveBy,thick=1,c='4a3023'):
 a=V(seed);b=V(end);p=a.lerp(b,.525)+V(curveBy)
 tube([a,p,b],lambda t:thick*(.021-.009*t),c,8,5)
 ball(p,.029*thick,tint(c,1.392),8,5)
 ball(b,.026*thick,c,10,6)
def insectFoot(pa,pb,pc,pd,w,col,shaft,fur=False):
 seq=[V(q)for q in [pa,pb,pc,pd]]
 for i,(a,b)in enumerate(zip(seq,seq[1:])):
  r=w*(1.053 if i==0 else .849 if i==1 else .517)
  bend=V((.016,-.015,.036*min(1,w*18)))
  pipe([a.lerp(b,t)+bend*sin(pi*t)for t in arc(0,1,6)],lambda t:r*(.67+.425*sin(pi*t)),tissue(col if i<2 else shaft),8)
  ball(b,.692*r,shaft,9,5)
  if fur:
   for j in range(7):
    p=a.lerp(b,(j+.42)/7)
    u=V((.012,-w*.924,w*.521))
    brush([p,p+u,p+u*1.581+(b-a)*.053],.006,'c69545',4)
 a=seq[-1];d=(a-seq[-2]).normalized()
 for s in [-1,1]:
  tube([a,a+d*w*.791+X*s*w*.363,a+d*w*.99+X*s*w*.672-Z*w*.58],lambda t:w*(.318-.277*t),col,6,3)
def beeBody(mode):
 gold='f3a929';coco='422631';chest='623725';ebony='321f23';fuzz=['fcbf41','ffcc6b','dc822c','edb44e']
 ball((-.151,0,0),(.374,.329,.32),tissue(chest),23,14)
 ball((-.611,0,.003),(.23,.25,.257),tissue(ebony),21,13)
 for j in range(298):
  a=rnd(0,tau);b=rnd(-1.537,1.46)
  v=V((.375*cos(a)*cos(b),.319*sin(a)*cos(b),.316*sin(b)))
  p=V((-.146,0,0))+v
  side=V((.017,.014*cos(j),.016*sin(j)))
  brush([p,p+v*.091+side*.3,p+v*rnd(.148,.246)+side],rnd(.011,.021),R.choice(fuzz if j%4 else[coco]),4)
 L=1.55 if mode==0 else 1.046
 def shell(a,t):
  x=.011+L*t;R=(.301 if mode!=2 else .361)*sin(t*pi)**.623*(1+.167*cos(pi*t))+.024
  R*=1-.063*(.5+.5*sin(6*t*tau))**4
  return V((x,R*cos(tau*a),R*.984*sin(tau*a)-.086*t))
 def col(u,t):
  coat=gradient([gold,'ce7926','ce7926',ebony,coco,'703f28'],(t*6+.177)%1)
  return mix(coat,ink,(.341 if mode==2 else .048)+t**7*.53)
 grid(34,84,shell,col)
 for j in range(5):
  h=(j+.845)/6
  pipe([shell(a,h)for a in arcs(0,1,36)],.013,'ffc249'if not mode else 'e8a648',7,True)
 for s in [-1,1]:
  def P(x,y,z):return V((x,y*s,z))
  eye=P(-.68,.16,.071)
  ball(eye,(.159,.117,.25 if mode==2 else .186),tissue('201822'),23,12,rot(.11,.36,.074*s))
  for u in range(16):
   a=.312+u*.103
   bead(eye+P(-.16*cos(a),.116*sin(a),.044),.012,'744c33')
  ball(eye+P(-.082,.074,.103),.033,'fff6e4',9,5)
  antenna(P(-.731,.074,.166),P(-1.096,.471,.276),P(.061,-.049,.096),1.263,coco)
  for j in range(3):
   h=.228*j-.374
   a=P(h,.177,-.086)
   b=P(.254*(j-1)+h,.463+.043*j,-.151)
   c=P(h+.229*(j-1),.634+.063*j,-.353)
   d=P(h+.412*(j-1),.764+.049*j,-.341)
   insectFoot(a,b,c,d,.062 if j<2 else .084,coco,'844219',True)
   if j==2 and mode==1:ball(b.lerp(c,.49),(.138,.123,.165),tissue('fab812'),15,8,rot(.297,.041,0))
  for k in [1,0]:
   def ven(t,v):
    d=sin(pi*t)**.591
    return P(-.318+1.357*t+.218*k-.118*k*t,.223+t*(.962-.412*k)+(.232 if not k else .124)*v*d,.246+.098*t+.281*t*t+.036*d*v*v+.031*k)
   grid(6,26,lambda u,t:ven(t,u*2-1),lambda u,t:mix('8bd3ec','faf7e1',.181+.61*t),False,kind='ice')
   for u in [-1,-.144,.638,1]:
    pipe([ven(t,u)for t in arc(.004,.992,26)],.009,'7c6c4e',6)
   for q in [0,1,2]:
    t=.311+.192*q
    pipe([ven(t-.113*abs(h),h)for h in arc(-1,1,8)],.007,'817650',5)
def queenColony():
 o=animal('queenColony','蜜蜂社会 · 分工与协作',(.243,.359,1),1.033)
 for j,(name,detail,at,scale,theta)in enumerate([
 ('蜂王','蜂王的腹部较长，在正常蜂群中主要负责产卵。蜂群分工依靠成员之间的信息交流。',(-.112,-.793,.048),.976,-.217),
 ('工蜂','工蜂是雌蜂，承担育幼、护巢和采集等工作。观察后足外侧黄色的花粉团。',(-1.712,-.724,1.034),.762,.621),
 ('雄蜂','雄蜂复眼较大，主要与蜂王交配。比较三者腹部、眼睛和后足的外形。',(1.925,-.815,-.956),.711,.407)
 ]):
  done=localBody(o,at,scale,(1.348,theta,.021))
  part(name,detail,(.41,.001,.221),((j-1)*.543,-.199,(1-j)*.697),[rust,'9e5b29',teal][j],'pearl')
  beeBody(j);done()
 part('六角形巢房','许多巢房紧密相邻，有的储存食物，有的用于育幼。一个蜂群共同使用这些结构。',(-1.776,-.291,-.79),(.078,.678,-.199),'92621b','wax')
 r=.327
 for j in range(-4,5):
  for i in range(-5,6):
   x=(i+.5*(j%2))*sqrt(3)*r;z=j*r*1.5
   if (x/3.124)**2+(z/2.213)**2>1:continue
   t=rnd(.03,.97);c=gradient(['cb5d14','e2851e','efa635','e4b23e','f2bb56'],t)
   p=V((x,.023,z));h=rnd(.317,.355)
   def hub(k,a,y):return p+V((cos(a)*r*k,y,sin(a)*r*k))
   for a in arcs(pi*.5,2.5*pi,6):
    b=a+pi/3
    vs=[hub(w,t,y)for t in (a,b)for w,y in [(.861,.366),(.898,-h+.024),(.941,-h),(.988,-h),(.996,.365)]]
    geo(vs,[(l,l+5,l+6,l+1)for l in range(4)],['9b4313',c,'fee5a7','fece6d',c]*2,False)
   inside=t<.496
   cyl(p+Y*(-h+.124 if inside else .267),r*.834,.04,'f2960b' if inside else '782f0f',Y,6,.009,kind='resin')
   if t<.224:ball(p+Y*(-h+.086),(.224,.061,.224),blended('ffd563'),11,8,e=.711)
   elif inside:brush([p+V((.137*cos(v),-h+.094,.124*sin(v)))for v in arc(.161,2.171,10)],.02,'ffe176',6)
 teach(o,'社会行为 蜜蜂 昆虫 动物行为 群体 协作 分工','下列哪种现象更能体现群体内的分工合作？','蜂群中不同成员承担不同任务，个体之间还存在信息交流与协作。',['工蜂育幼和采集，蜂王主要产卵','多种昆虫同时飞向一盏灯','互不关联的昆虫停在一棵树上'],'在同一地点出现不一定存在社会行为。稳定的分工与协作是判断线索。',['点三种成员，比较腹部和复眼。','拖动工蜂，观察后足的花粉团。','展开蜂群，比较巢房和蜂群成员的作用。'],[knob('forageB','工蜂离巢',0,100,16,'%'),knob('droneB','雄蜂移动',0,100,19,'%')],[['巢面观察',dict(forageB=0,droneB=0,part=3)],['工蜂出巢',dict(forageB=88,part=1)],['成员对比',dict(part=2,layer=84)]],'点选辨认 · 拖动工蜂或雄蜂 · 双击放大',first=0)



def walkPairs():
 o=animal('walkPairs','瓢虫和跳蛛 · 逐对数足',(.148,.845,1),1.028)
 part('头部','七星瓢虫的头部有一对触角和复眼。触角不同于胸部伸出的步足。',(-1.709,-1.411,.581),(-.221,-.718,.421),navy,'resin')
 lacquer='17192a'
 B=V((-1.864,0,.044))
 ball(B+V((0,-1.036,.422)),(.456,.391,.29),tissue(lacquer),28,17)
 for s in (-1,1):
  P=lambda x,y,z:B+V((x*s,y,z))
  pupil(P(.347,-1.199,.464),.129,V((.363*s,-1,.12)),'56535b',.934)
  antenna(P(.164,-1.313,.519),P(.459,-1.792,.71),(.086*s,.024,.133),1.218,navy)
  ball(P(.456,-1.796,.72),(.037,.048,.051),ink,10,7)
  ball(P(.095,-1.369,.498),(.095,.078,.064),tissue('c48533'),10,7)
 part('胸部','瓢虫的步足都着生在胸部。黑色前胸背板与后面的红色鞘翅相邻。',B+V((-.155,-.714,.93)),(0,-.384,.519),'225165','resin',minor=True)
 ball(B+V((0,-.642,.526)),(.779,.628,.437),tissue(lacquer),33,18,e=.92)
 for s in [-1,1]:
  ball(B+V((.493*s,-.884,.762)),(.172,.221,.069),tissue(white),16,9,rot(.337,.579*s,.123*s))
 part('鞘翅','左右各一片硬化的前翅，覆盖在后翅与腹部上方。七个斑点中，缝线前端的一个跨过两片鞘翅。',B+V((.537,.301,1.067)),(.072,.294,.678),crimson,'porcelain')
 def shell(s,t,h,add=0):
  a=t*pi
  y=-cos(a);r=max(.0001,sin(a))**.737
  x=cos(h)*r*(1-.081*y)
  z=sin(h)*r
  return B+V((s*(x*(1.003+add)+.012),.346+y*(1.152+add),.361+(.871+add)*z))
 for j,s in enumerate([-1,1]):
  o.variant=j
  pig=lambda u,v:mix('be0f18','ff411b',.477+.373*sin(v*pi)+.086*cos(13*u+5*v))
  grid(43,39,lambda u,v:shell(s,v,u*pi*.5),pig,False,s>0)
  for h in [0,pi*.5]:
   pipe([shell(s,v,h)for v in arc(0,1,51)],.023,ink,8)
  for t,h,w in [(.334,.516,.221),(.514,1.031,.262),(.712,.655,.236),(.227,pi*.5,.143)]:
   def spot(u,v):
    return shell(s,t+w*.312*v*cos(u*tau),h+w*v*sin(u*tau)*(1 if h<1.56 else .04 if sin(u*tau)>0 else 1.412),.011)
   grid(33,7,spot,blended('151932'))
  pipe([shell(s,u,.069,.008)for u in arc(.06,.911,33)],.014,'fa9c29',6)
 o.variant=None
 part('三对步足','由前向后依次数出前、中、后三对足。点选后可切换为只看步足，对照蜘蛛。',B+V((-1.213,-.833,.138)),(-.667,-.064,-.214),rust,'resin')
 for j in range(3):
  for s in [-1,1]:
   a=P(.389,-.635+.494*j,.362)
   b=P(.958,-.94+.865*j,.466)
   c=P(1.148,-1.187+1.073*j,.123)
   d=P(1.343,-1.464+1.242*j,.047)
   insectFoot(a,b,c,d,.088,navy,'ac601d',True)
 part('瓢虫腹部','掀开鞘翅可以看到腹节。为便于观察，图中用贴在背面的浅色薄片表示收起的膜质后翅。',B+V((.012,1.341,.386)),(.063,.347,-.134),navy,'pearl',minor=True)
 for k in range(8):
  y=-.377+.222*k
  q=max(0,1-((y-.241)/1.129)**2)**.62
  ball(B+V((0,y,.339)),(.945*q,.244,.302*q),tissue('312534'),19,11,e=.783)
 for s in [-1,1]:
  ball(B+V((.367*s,.297,.574)),(.296,.889,.096),tissue('e2c497'),19,10,rot(.062,0,.13*s))
 C=V((1.767,.091,.019))
 part('头胸部','跳蛛没有触角，头胸部有多只单眼。嘴边的一对短附肢是触肢，并非步足。',C+V((.017,-1.092,.916)),(.168,-.58,.318),peacock,'wax')
 ball(C+V((0,-.567,.672)),(.655,.716,.512),blended('633b2b'),29,16,e=.835)
 for s in [-1,1]:
  P=lambda x,y,z:C+V((s*x,y,z))
  for k,(x,y,z,a)in enumerate([(.219,-1.154,.824,.221),(.503,-.994,.811,.112),(.629,-.654,.872,.066),(.549,-.289,.942,.078)]):
   p=P(x,y,z)
   ball(p,a*1.174,tissue('c08753'),16,10)
   pupil(p+V((.019*s,-.039,.066)),a,V((s*x,-.987+.263*k,.35)),'336675')
  tube([P(.29,-.98,.412),P(.448,-1.282,.333),P(.301,-1.476,.489)],lambda t:.099+.039*t,'d99642',11,4)
  ball(P(.102,-1.217,.486),(.112,.094,.164),tissue('186a69'),18,10,rot(-.285,.062,.056))
  for _ in range(121):
   a=rnd(.041,1.024);h=rnd(.08,2.942)
   d=V((s*cos(h)*cos(a),sin(h)*cos(a),sin(a)))
   x=P(cos(h)*cos(a)*.645,-.557-sin(h)*cos(a)*.741,.678+sin(a)*.512)
   brush([x,x+d*.074,x+d*.087+Y*.04],.011,R.choice(['e0a853','ffdea1','c6793b']),4)
 part('蜘蛛腹部','头胸部后方连接腹部。跳蛛没有昆虫那样的触角和翅。',C+V((.222,.572,1.222)),(.116,.739,.252),'854029','pearl')
 ball(C+V((0,.603,.72)),(.709,.976,.63),lambda u,v:gradient(['261c23','75402c','58302d','311e2b'],v),36,21,rot(-.167,0,0))
 for j in range(8):
  b=(j-4)*.273
  for s in [-1,1]:
   path=[]
   for t in arc(.03,.924,13):
    d=V((s*.692*cos(b)*sin(t),.988*sin(b),.638*cos(t)*cos(b)))
    path.append(C+V((0,.603,.724))+rot(-.167,0,0)@d)
   brush(path,.063-.026*j/8,'fdbe4e'if j%2 else 'f7e4ad')
 part('四对步足','每侧四条步足，全部长在头胸部。请从步足的根部数，别把触肢也算进去。',P(1.413,-.307,.887),(.626,.061,-.211),rust,'wax')
 for j in range(4):
  for s in [-1,1]:
   P=lambda x,y,z:C+V((x*s,y,z))
   a=P(.329,-.909+.259*j,.514);b=P(.802,-.81+.413*j,.618)
   c=P(1.309-.162*cos(j*2),-1.091+.739*j,.917)
   d=P(1.464,-1.416+.994*j,.341)
   e=P(1.337,-1.801+1.217*j,.052)
   tube([a,b,c],.087,'4e2e26',11,4)
   insectFoot(b,c,d,e,.094,'391f25','ad6a3b',True)
   for x,y in [(b,c),(c,d),(d,e)]:
    bar(x.lerp(y,.103),x.lerp(y,.264),.094,'db9845',11)
    ball(x,.099,'74412b',10,7)
 teach(o,'昆虫 蜘蛛 节肢动物 足 触角 昆虫纲 蛛形纲','怎样用步足数区分图中的两种动物？','七星瓢虫有三对足，跳蛛有四对步足。蜘蛛的触肢不计入步足。',['瓢虫三对，跳蛛四对','都有三对','瓢虫四对，跳蛛三对'],'昆虫的三对足长在胸部，蜘蛛的四对步足长在头胸部。',['从靠近身体的根部数左右两侧步足。','点步足暂时隐藏身体，检查是否把触肢算了进去。','拖动红色的鞘翅，看下方盖住的结构。'],[pick('legsOnly','比较范围',['完整身体','只看步足']),knob('lidX','鞘翅张开角',0,59,0,'°')],[['对照全身',dict(legsOnly=0,part=5)],['数足',dict(part=7,legsOnly=1)],['鞘翅下方',dict(lidX=54,part=4)]],'点步足切换对照 · 上拖红色鞘翅打开',first=3)



def monarchCycle():
 o=animal('monarchCycle','蝴蝶的完全变态 · 四个阶段',(-.127,.366,1),1.055)
 part('卵','可见纵向棱纹。卵与叶片的相对大小为便于观察作了放大。幼虫孵化后才开始在寄主植物上取食。',(-2.292,-.111,1.394),(-.464,.053,.44),'9c5a17','pearl')
 a=V((-3.365,.19,.763));d=V((2.131,-.207,-.203))
 bigleaf(a,d,.711,'46793d','abcc5c',-.648,.271,9,.014)
 q=V((-2.372,.075,1.142))
 def ova(u,v):
  r=.28*(1-.257*v)*cos((v-.5)*pi)**.728
  return q+V((r*cos(tau*u),r*sin(tau*u),.411*sin((.5-v)*pi)))
 grid(53,27,ova,blended('ffeca4'),True,True)
 for t in arcs(0,1,24):pipe([ova(t,h)for h in arc(.027,.969,22)],.009,'e3b755',5)
 for v in arc(.222,.717,8):pipe([ova(h,v)for h in arcs(0,1,41)],.005,'eff0b5',5,True)
 part('幼虫','幼虫有显著分节，黑、黄、白色相间。此时主要取食和生长。模型以帝王蝶为例。',(-2.192,-.295,-.997),(-.506,-.114,-.212),pine,'wax')
 bigleaf((-3.347,0,-1.369),(2.773,0,-.303),.653,'336a2a','99c750',-.469,.221,8,.027)
 centers=[]
 for j in range(13):
  t=j/12
  p=V((-3.105+2.079*t,-.016,-.891+.268*exp(-t*11)-.279*t-.092*sin(t*8)))
  centers.append(p)
  W=rot(0,.172 if j else .411,.056);w=.181+.089*sin(pi*t)**.52
  ball(p,(.154,w,w),tissue('201e2c'),16,12,W,e=.814)
  for l,(dt,c) in enumerate([(-.072,white),(-.024,ink),(.017,'fed64e'),(.069,'f3f5cc')]):
   ring(p+W@X*dt,w*(.954 if not l or l==3 else .991),.024,c,22,6,W@X)
  for s in [-1,1]:
   if j in [1,2,3,6,7,8,9,11]:
    path=[p+V((.016,s*w*.597,-.087)),p+V((-.054,s*w*.851,-.234)),p+V((-.079,s*w*.871,-.309))]
    tube(path,.039 if j<4 else .063,'2d2a36',7)
    bead(path[-1],.042,'f5cc64')
   if j in [1,11]:
    a=-1 if j==1 else 1
    seed=p+V((0,s*w*.711,.099))
    tube([seed,seed+V((.057*a,s*.119,.22)),seed+V((.237*a,s*.139,.374)),seed+V((.224*a,s*.188,.446))],lambda t:.024-.017*t,ink,7,4)
 ball(centers[0]-X*.112,(.135,.174,.151),tissue(ink),17,11)
 part('蛹','蛹悬垂在附着点下方。外观看似静止，内部继续发生结构变化。蛹期是完全变态的重要特征。',(.011,-.312,-1.211),(.066,.141,-.363),peacock,'pearl')
 stem=[(-.423,.075,-.133),(.021,.057,-.072),(.629,.144,.066)]
 tube(stem,lambda v:.057+.041*v,'665323')
 tube([(.062,.046,-.099),(.081,.031,-.218),(.032,.012,-.347)],.035,navy)
 path=linesample([(0,.062,-.236),(0,.183,-.53),(0,.368,-.833),(0,.306,-1.265),(0,.261,-1.631),(0,.042,-1.77)],10)
 def cocoon(u,t):
  x,w,z=path[round(t*(len(path)-1))]
  r=w*(1+.025*sin(u*tau*8+t*12))
  return V((r*cos(u*tau),r*sin(u*tau),z))
 grid(54,len(path)-1,cocoon,lambda u,v:gradient(['245d4b','68c792','208067','9ce2ad','7bcaa0','45a67e'],v),True,True)
 for u in arcs(0,1,18):
  ball(cocoon(u,.401),(.033,.031,.038),'fede45',9,6,kind='gold')
 for t in [.341,.367,.437,.683,.764]:
  pipe([cocoon(u,t)for u in arcs(0,1,46)],.012,'6c6738' if t<.42 else '8ee5ae',6,True)
 for s in [-1,1]:
  brush([cocoon(.75+s*.18*t,.419+t*.47)for t in arc(0,1,23)],.016,'387359',7)
  for ti in [.821,.913]:
   bead(cocoon(.75+s*.097,ti),.033,'efbc31')
 part('成虫','展开两对翅，比较成虫和幼虫的形态。典型完全变态经过卵、幼虫、蛹、成虫四个阶段。',(1.732,-.207,.469),(.551,.078,.179),'bf5924','pearl')
 done=localBody(o,(1.594,.097,.368),1.011,(-.113,.214,.046))
 for j in range(10):
  b=.279-.086*j
  ball((0,0,b),(.112-.004*j,.103,.124),tissue(ink),13,9)
  for s in [-1,1]:bead((.071*s,-.073,b+.043),.023,white)
 ball((0,0,.418),(.149,.136,.141),tissue(ink),15,11)
 for s in [-1,1]:
  pupil((s*.087,-.072,.438),.063,V((s,-.611,.084)),teal)
  antenna((.046*s,.014,.458),(.347*s,0,.983),(-.073*s,0,.022),.631,ink)
  for j in range(3):
   f=.224-j*.141
   tube([(.058*s,-.083,f),(.13*s,-.329,f+.063),(.243*s,-.377,f-.19+j*.056)],.017,night,7,3)
  for k in [1,0]:
   wing=[[(.1,.34),(.449,.786),(1.173,1.311),(1.753,1.421),(1.68,.807),(1.435,.284),(1.236,-.017),(.694,-.213),(.129,-.076)],[(.087,.147),(.732,.297),(1.161,.157),(1.38,-.228),(1.176,-.802),(.928,-1.068),(.494,-1.103),(.248,-.719),(.086,-.201)]][k]
   points=linesample([(x,0,z)for x,z in wing],13)
   def loc(t,v,h=0):
    k0=min(len(points)-1.001,t*(len(points)-1))
    x,_,z=points[floor(k0)].lerp(points[floor(k0)+1],k0%1)
    return V((s*lerp(.104,x,v),h+.089*k-.083*sin(pi*v)+.181*x*v+.013*sin(16*t),lerp(.272-.334*k,z,v)))
   def pigment(u,v):
    mag=.819+.052*sin(23*u+.55)
    if v>mag or u<.037 or u>.943:return ink
    if not k and u<.379 and v>.54+.211*cos(5*u):return ink
    return mix('e5520e','ffb426',v*.814+.156*cos(46*u+4*v))
   grid(63,34,loc,pigment,False,s<0)
   for h in [0,1]:
    pipe([loc(h,t)for t in arc(0,1,16)],.022,ink,6)
   pipe([loc(t,1)for t in arc(0,1,79)],.022,ink,7)
   for j in range(10):
    h=(j+.6)/11
    pipe([loc(h+.069*sin(4*t+h)*sin(pi*h),t,-.008)for t in arc(.02,.922,19)],.013,ink,6)
    for i in [0,1]:
     f=(j+.172)/11
     if f<.089:continue
     ball(loc(f,.89+.063*i,-.017),(.031,.012,.026),white,9,6)
    if not k and h<.378:ball(loc(h,.769,-.017),(.071,.013,.046),white,11,6,rot(0,-s*.612,0))
 done()
 teach(o,'动物发育 完全变态 帝王蝶 蝴蝶 卵 幼虫 蛹 成虫','相比蝗虫，蝴蝶的发育多了哪一阶段？','卵 → 幼虫 → 蛹 → 成虫。各阶段为结构示意，放大比例不同。',['蛹','卵','成虫'],'蝴蝶发育包含蛹期。蝗虫发育经过卵、若虫和成虫，没有蛹期。',['点卵，观察表面纵棱。','分步出现各阶段，观察幼虫与蛹的外形差异。','拖动成虫，最后一次对照四个阶段。'],[knob('butterStep','展示至第几阶段',1,4,4,'',1),knob('butterTwist','成虫转角',-75,75,9,'°')],[['幼虫前后',dict(part=1,butterStep=2)],['蛹期',dict(part=2,butterStep=3)],['完整生活史',dict(part=3,butterStep=4)]],'点阶段观察 · 左右拖成虫转动 · 逐步展示',first=3)



def interpol(table,v):
 q=unit(v)*(len(table)-1.0001);i=floor(q)
 return table[i].lerp(table[i+1],q-i)
def flipper(a,b,c,w,depth,col,crease=False):
 a,b,c=V(a),V(b),V(c)
 tangent=c-a;ref=V((0,-1,0))
 U=ref.cross(tangent).normalized();Vn=tangent.normalized().cross(U)
 def smooth(t,x,y):
  p=a*(1-t)**2+b*2*t*(1-t)+c*t*t
  mag=max(0,sin(pi*t))**.616
  return p+U*(x*w*mag*(1-.216*t))+Vn*(depth*mag*y)
 grid(19,25,lambda u,t:smooth(t,cos(tau*u),sin(tau*u)),blended(col))
 if crease:
  for t in arc(-.776,.776,5):
   brush([smooth(u,t,.951*sqrt(1-t*t))for u in arc(.387,.931,16)],.009,'677187',6)
 return smooth
def iceSwimmers():
 o=animal('iceSwimmers','企鹅和海豹 · 鳍状前肢与分类',(-.293,.293,1),1.036)
 part('企鹅的羽衣','企鹅属于鸟类，体表有羽毛。体形和鳍状的翅都适于游泳，与同样生活在海里的海豹分属不同类群。',(-1.92,-.673,.216),(-.421,.212,.201),navy,'pearl')
 O=V((-1.76,0,-1.871))
 sections=linesample([(.14,.036,.042),(.233,.413,.469),(.614,.711,.701),(1.332,.821,.854),(2.024,.782,.849),(2.647,.642,.67),(3.189,.451,.511),(3.589,.502,.499),(3.971,.392,.371),(4.119,.049,.075)],7)
 def pen(t,a,lift=0):
  z,w,d=interpol(sections,t)
  k=.361+.313*t
  return O+rot(0,0,k)@V(((w+lift)*sin(a),-(d+lift)*cos(a)-.276*t**2,z))
 def coat(t,a):
  z,w,d=interpol(sections,t)
  a=abs((a+pi)%tau-pi)
  cut=1.267+.087*sin(4*t)-.218*exp(-((t-.622)/.143)**2)
  if z<3.234 and a<cut:
   return gradient(['fffae7','f7f9ed','efe9c6','ffc02f'],unit((z-1.991)*.786))
  if 2.999<z<3.766 and .866+.172*cos(8*t)<a<1.551-.386*sin(17*t):
   return gradient(['ffe8a2','ffc112','ff911c'],unit((z-3.113)*2.17))
  return mix('101726','30435b',.24+.46*max(0,1-abs(z-1.781)/1.714))
 grid(98,84,lambda u,v:pen(v,u*tau),lambda u,v:tint(coat(v,tau*u),1+.028*cos(13*u+33*v)*sin(v*134)))
 for j in range(2042):
  t=rnd(.113,.914);a=rnd(0,tau)
  if .132<a%tau<1.389 or 4.93<a%tau:continue
  x=pen(t,a,.01)
  brush([x,pen(t-.009,a+.003,.015),pen(t-.021,a,.007)],.009,tint(coat(t,a),rnd(.821,1.264)),4)
 P=lambda x,y,z:O+rot(z=.785)@V((x,y,z))
 for s in [-1,1]:
  pupil(P(.309*s,-.551,3.683),.088,V((s+.761,-1.192,.306)),'ac8147')
  p=O+rot(z=.34)@V((.35*s,-.191,.226))
  for j in [-1,0,1]:
   tube([p,p+V((s*.031+j*.111,-.271,.002)),p+V((s*.061+j*.189,-.507,-.081))],lambda t:.1-.054*t,navy,9,6)
   ball(p+V((s*.069+j*.19,-.532,-.084)),(.051,.077,.039),tissue(ink),10,6)
  ball(p-Y*.277,(.27,.317,.089),tissue(navy),17,10)
 for j in range(4):flipper(O+V((.06*j,.37,.56)),O+Y*.638,O+V((.163*j-.271,.971,.048)),.136,.063,navy)
 part('喙','企鹅用喙取食。观察尖端、上下缘与头部羽色的分界。',P(0,-1.14,3.413),(.164,-.153,.442),rust,'resin',minor=True)
 for j in [0,1]:
  tube([P(0,-.542,3.572-j*.147),P(0,-1.026,3.486-j*.091),P(0,-1.418,3.317-j*.041)],lambda t:.161-.149*t,ink if not j else 'f67925',18,7)
 for s in [-1,1]:
  brush([P(.151*s,-.671,3.47),P(.103*s,-.879,3.406),P(.06*s,-1.18,3.342)],.029,'ffc641',6)
 part('企鹅的翅','企鹅的翅变得扁平，主要用于水下推进。它不会像普通飞鸟那样在空中飞行。',(-2.821,-.473,.087),(-.437,-.174,-.271),teal,'wax')
 wings=[]
 for j,s in enumerate([-1,1]):
  o.variant=j
  p=O+V((s*.542,-.16+s*.18,2.649));wings.append(THREE(p))
  loc=flipper(p,p+V((.548*s,-.264,-.494)),p+V((.671*s,.165,-1.652)),.253,.119,'26384d')
  for k in [-1,1]:
   brush([loc(t,.951*k,.271)for t in arc(.081,.918,23)],.02,'cfdee1',7)
 o.variant=None;o.info['flipper']=wings
 done=localBody(o,(.412,0,-.047))
 part('海豹的体表','海豹有体毛，用肺呼吸，雌性用乳汁哺育幼仔。这里以有斑纹的海豹为例。',(1.619,-.498,-.601),(.237,.017,-.123),'647183','wax')
 org=V((1.781,.056,-.779))
 body=linesample([(-1.094,.331,.641),(-.726,.619,.774),(-.221,.711,.341),(.041,.828,.169),(.65,.716,.134),(1.339,.582,.037),(1.88,.297,-.073),(2.13,.148,-.121)],8)
 def seal(t,a,h=0):
  x,r,z=interpol(body,t)
  return org+V((x,(r+h)*cos(a),z+(r*.973+h)*sin(a)))
 def color(a,t):return mix('dddacb','5f7685',.35+.32*sin(a)+.097*sin(3*a+6*t)+.063*cos(a*7-5*t))
 grid(48,49,lambda u,v:seal(v,u*tau),lambda u,v:color(u*tau,v))
 for j in range(249):
  t=rnd(.064,.942);a=rnd(0,tau)
  h=rnd(.011,.067)
  grid(9,3,lambda u,v:seal(t+.346*h*v*sin(u*tau),a+h*v*cos(u*tau)*2,.009),tint(color(a,t),rnd(.426,.844)),True)
 for s in [-1,1]:
  for i in range(4):
   p=org+V((1.831,.142*s,-.087));q=p+V((.978-i*.071,s*(.124*i+.065),.167*cos(i*1.071)))
   flipper(p,p.lerp(q,.491)+Z*.122,q,.122,.069,'4d6375')
 part('海豹的吻部','嘴边长有敏感的触须。注意它的外形与喙不同。',(.273,-1.172,.151),(-.379,-.421,.217),peacock,'pearl',minor=True)
 A=org+V((-1.088,-.159,1.014))
 H=lambda x,y,z:A+rot(0,-.163,-.453)@V((x,y,z))
 ball(A,(.693,.629,.58),tissue('adb2ae'),36,22,rot(0,-.163,-.453))
 for s in [-1,1]:
  pupil(H(.36*s,-.479,.115),.123,V((s*.63-.512,-1.03,.437)),'694a39')
  ball(H(s*.191,-.551,-.122),(.239,.219,.167),tissue('dfd7ba'),19,10,rot(0,-.05,-.454))
  for j in range(12):
   p=H(s*rnd(.129,.307),-.734,rnd(-.18,-.067))
   bead(p,.017,'514734')
   tube([p,p+V((s*.206,-.113,.013)),p+V((s*rnd(.344,.673),-.183,rnd(-.146,.179)))],lambda t:.009-.008*t,'84674e',5,5)
  for j in range(12):
   a=rnd(.231,.971);t=rnd(-.635,.417)
   p=H(s*.693*cos(a)*cos(t),-.629*sin(a)*cos(t),.58*sin(t))
   ball(p,.016,'6f797e',7,5)
 ball(H(0,-.743,.014),(.144,.088,.103),tissue('312734'),23,12,rot(0,-.38,-.451),.757)
 part('海豹的前肢','海豹的前肢也呈鳍状，但属于哺乳动物的前肢。可比较两种动物的运动结构和分类依据。',(1.663,-.926,-1.111),(.263,-.553,-.247),'396179','pearl')
 for j,s in enumerate([-1,1]):
  o.variant=j;p=org+V((-.614,.596*s,.516));wings.append(THREE(p))
  q=p+V((.649,s*.659,-1.073));flipper(p,p+V((.211,s*.366,-.876)),q,.273,.159,'637889',True)
 o.variant=None;done()
 o.info['flipper']=[q if j<2 else (q[0]+.412,q[1]-.047,q[2])for j,q in enumerate(wings)]
 teach(o,'鸟类 哺乳动物 海洋 企鹅 海豹 分类 前肢 鳍状肢','哪项证据更能支持海豹属于哺乳动物？','比较同样适合游泳的前肢，再用体表和育幼方式判断分类。',['用乳汁哺育幼仔','身体近流线形','前肢适合游泳'],'体形和游泳结构可能与适应水生环境有关。哺乳与体毛等特征更能支持类群判断。',['认出喙与触须，比较两种动物的体表。','拖动企鹅的翅和海豹的前肢，从侧面看鳍状结构。','比较外形的相似处和分类依据。两种摆动只用于观察活动范围。'],[knob('iceP','企鹅展翅',0,58,13,'°'),knob('iceS','海豹抬肢',0,55,12,'°')],[['收起前肢',dict(iceP=0,iceS=0)],['比较前肢',dict(iceP=42,iceS=49,part=5)],['分类依据',dict(layer=75,part=0)]],'分别拖动两种动物 · 双击放大局部',first=2)



def quill(a,b,w,col,tip='243956',border='142438',face=FR,offset=0,detail=12,pale=False):
 a,b=V(a),V(b);D=b-a;norm=V(face).normalized()
 side=D.cross(norm).normalized();norm=side.cross(D).normalized()
 def at(t,v):
  sz=sin(t*pi)**.678
  width=w*(.929+.183*t)*sz
  if t>.64:width*=1-.141*max(0,sin(t*56+offset))**6
  return a+D*t+side*width*(v+.131*t+.19*v*v)+norm*(.087*sin(t*pi)-.081*v*v*sz+offset*t)
 def pigment(u,v):
  f=abs(2*u-1)
  c=gradient([col,col,mix(col,tip,.48),tip,white if pale else tip],v)
  return tint(mix(c,border,.389*f**4+.06*cos(51*v+4*f)),.991+.14*cos(14*u+4*v))
 grid(7,28,lambda u,v:at(v,u*2-1),pigment,False)
 pipe([at(t,0)+norm*.004 for t in arc(.0,.951,21)],lambda t:w*.084*(1-.864*t),mix('d7dfd1',tip,.379),6)
 for s in [-1,1]:
  for j in range(detail):
   t=.091+.673*j/detail
   v=.993-.11*sin(j*4.613)
   brush([at(t+.147*q,q*v*s)+norm*.005 for q in arc(0,1,5)],.0046,mix(tip,'bdceca',.33),4)
 return at
def wingOrigin():
 o=animal('wingOrigin','分类观察 · 蝙蝠的翼与鸟的翼',(.081,.577,1),1.045,'高中','多样性')
 part('肱骨','蝙蝠与鸟类的翼都由前肢演变而来。图中肱骨靠近身体的一端，以两翼内侧的圆头表示。',(-.661,-.057,.102),(0,-.33,.222),'945736','wax')
 joints=[V((-.258,0,.112)),V((-1.021,.026,-.082)),V((-1.634,0,1.316)),V((.267,.015,.067)),V((1.109,0,-.154)),V((1.899,-.032,1.028))]
 a,b,c,d,e,f=joints
 for x,y in [(a,b),(d,e)]:
  jointBone(x,y,.129,bone)
  ball(x,.118,tissue(cream),16,9)
 part('前臂','比较两侧的前臂骨。模型以浅色强调骨骼轮廓，也省略了部分细小骨块。',(1.426,-.081,.327),(.088,-.308,.167),peacock,'wax',minor=True)
 for j,(x,y)in enumerate([(b,c),(e,f)]):
  jointBone(x,y,.091 if not j else .104,cream)
  s=1 if j else -1
  u=x+V((s*.138,0,-.008));v=(x.lerp(y,.387)+X*(s*.084)) if not j else y-.035*Z-X*.096
  tube([u,u.lerp(v,.687)+X*s*.041,v],lambda t:(.049 if not j else .065)*(.907-.322*t),bone,11,6)
  ball(y,.105,tissue(bone),17,10)
 part('伸长的指骨','图中左侧是蝙蝠的翼。多根细长指骨撑开翼膜，拇指短小并带爪。',(-2.653,-.072,.099),(-.117,-.38,.076),'b27b31','resin')
 lines=[]
 for j,(x1,z1,x2,z2)in enumerate([(-2.398,1.392,-3.447,.841),(-2.739,1.058,-4.267,.509),(-2.391,.516,-3.434,-1.344),(-1.723,.239,-1.942,-1.559)]):
  m=V((x1,-.063,z1));end=V((x2,-.093,z2))
  row=linesample([c,m,m.lerp(end,.507)+Z*.044,end],10)
  pipe(row,lambda t:.054-.031*t,tissue('f4ca83'),11)
  for p in row[10::10]:ball(p,.052,cream,11,6)
  lines.append(row)
 tube([c,c+V((.113,-.04,.294)),c+V((.204,-.022,.425)),c+V((.272,-.039,.376))],lambda t:.069-.057*t,'b98153')
 tube([lines[0][-1],lines[0][-1]+V((-.475,.012,-.098)),lines[1][-1]],.028,'c89053',7)
 part('翼膜','蝙蝠是哺乳动物，翼膜伸展在前肢、延长的指骨和身体等结构之间。',(-2.741,.121,-.331),(-.366,.591,-.719),plum,'pearl')
 def sheet(A,B,k):
  def skin(t,v):
   p=interpol(A,t);q=interpol(B,t)
   return p.lerp(q,v)+V((0,.063+.124*sin(pi*v)*sin(2.5*t)+.016*cos(48*v+3*t),.242*t**5*sin(pi*v)))
  grid(34,26,skin,lambda t,v:tint(mix('9b6082','5b4c75',v),.932+.136*sin(8*v+3*t)+.054*cos(59*v+6*t)),False)
  pipe([skin(1,v)for v in arc(0,1,27)],.023,'cf8c89',8)
  for v in arc(.077,.963,15):
   brush([skin(t,v)-Y*.006 for t in arc(.132,.896,16)],.009,'c38787',4)
  for t in [.457,.671]:
   brush([skin(t+.092*u+.026*cos(6*u),u)-Y*.003 for u in arc(0,1,14)],.009,'7b4255',5)
 for i in range(3):sheet(lines[i],lines[i+1],i)
 row=linesample([c,b,a,V((-.29,.038,-1.438))],10)
 sheet(lines[-1],row,3)
 part('鸟翼的手部','图中右侧是鸟翼。手部一些骨块愈合，部分指骨退化，手部远比蝙蝠的指骨紧凑。',(2.224,-.076,.941),(.324,-.384,.306),rust,'wax')
 q=f+V((.827,-.021,-.117));jointBone(f,q,.119,bone)
 tube([f,q.lerp(f,.477)-Z*.155,q,q+X*.317,q+X*.641-Z*.117],lambda t:.071-.043*t,cream,11,6)
 tube([f,f+X*.188+Z*.134,f+X*.351+Z*.149],.042,bone,9,4)
 part('飞羽','飞羽有羽轴和向两边展开的羽片。手部支撑初级飞羽，前臂支撑次级飞羽。',(3.175,.211,-.231),(.367,.503,-.693),'216692','pearl')
 for j in range(11):
  t=j/10
  p=f+V((1.135*t,.252,-.125*t))
  target=V((2.563+1.667*sin(1.628*t),.161-.314*t,-1.732+.926*t+.877*t**2))
  quill(p,target,.24,'217ead',tip=gradient(['1b4c83','1b486c','0b223e'],t),offset=-.051,detail=15,pale=j<4)
 for j in range(10):
  t=j/9
  p=e.lerp(f,t)+V((0,.227,.024))
  target=V((.528+1.823*t,.137,-1.53-.252*sin(t*1.982)))
  quill(p,target,.224,'087aa2','173e6b',detail=13,pale=True)
 for j in range(17):
  t=j/16
  p=(e.lerp(f,t*2)if t<.5 else f.lerp(q,(t-.5)*2))+Y*.129
  target=V((.902+2.494*t,.109,-.718+.714*t+.066*cos(6*t)))
  quill(p,target,.209,'45bcb7','1a6c9d',detail=7)
 teach(o,'分类检索 脊椎动物 蝙蝠 鸟类 哺乳动物 同源器官 前肢 适应','观察飞行动物的翼，下列哪项证据更支持它是蝙蝠？','两者前肢骨骼的基本排列相似。蝙蝠主要用翼膜，鸟翼具有飞羽。',['多根很长的指骨支撑翼膜','有成排的飞羽','前肢上只有一块骨'],'蝙蝠的指骨显著延长并支撑翼膜。仅凭能飞行不能把两者归为同一类。',['从内向外，依次指认肱骨和前臂。','向下拖动翼膜或飞羽，观察手部骨骼的差别。','关闭覆盖物，找出两种前肢的共同结构。'],[knob('skinWing','分开覆盖结构',0,100,0,'%'),pick('bonesWing','显示方式',['完整','只看骨骼'])],[['对照两翼',dict(bonesWing=0,skinWing=0)],['分层比较',dict(skinWing=94,part=5)],['只看骨骼',dict(bonesWing=1,part=2)]],'往下拖翼膜和飞羽 · 点指骨切换骨骼视图',first=2,layers=False)



def birdBreath():
 o=animal('birdBreath','鸟的呼吸 · 气囊与肺',(-.203,.336,1),1.034)
 part('身体切面','体腔前方接近头部。此模型保留一侧外形，另一侧打开以观察呼吸系统。可转到背面看羽色。',(-1.782,-.458,.757),(.076,.328,.218),'166797','pearl')
 # Kingfisher-inspired contour. Viscera are shown schematically, on the open side of the torso.
 body=linesample([(-1.989,.027,.026),(-1.891,.323,.761),(-1.487,.616,.982),(-.922,.802,1.019),(-.273,.849,.898),(.527,.677,.678),(1.223,.359,.421),(1.527,.089,.141)],11)
 def place(u,t,extra=0):
  x,w,h=interpol(body,t)
  z=-.387+.293*exp(-((x+2)/.986)**2)
  return V((x,(w+extra)*cos(u),(h+extra)*sin(u)+z))
 def cheek(a,t):
  return gradient(['bd431f','f28524','ffc662','eaca89','136d82','187f99','134574'],a)
 grid(52,71,lambda u,t:place((u-.5)*pi,t),cheek,False)
 for u in [0,1]:
  edge=[place((u-.5)*pi,t)for t in arc(0,1,61)]
  pipe(edge,.062,'d68537'if not u else '21969e',9)
  pipe([p-Y*.056 for p in edge],.027,'ffdfa9',7)
 for k in [0,1]:
  pipe([place(a,k)for a in arc(-pi*.5,pi*.5,29)],.035,'a97847',8)
 for j in range(431):
  a=rnd(-1.527,1.595);q=rnd(.031,.943)
  p=place(a,q,.008)
  brush([p,place(a*.986,q+.019,.026),place(a*.967,q+.044,.012)],.013,tint(cheek(a/pi+.5,q),rnd(.583,1.169)),4)
 # crown, eye-stripe and spear-like bill
 def mask(u,v):
  t=sin(u*tau)*cos((v-.5)*pi)
  return mix('1f7a99','074776',.5+.48*cos(u*22))if v>.496 else '15304b'if v>.329 else 'f6d59f'
 ball((-1.883,0,.513),(.731,.631,.617),mask,43,29,rot(0,-.17,0))
 for s in [-1,1]:
  pupil((-2.185,s*.518,.576),.148,V((-.46,s,.127)),'735439')
  ball((-1.721,s*.56,.392),(.291,.071,.121),tissue('c75c1a'),21,11,rot(0,.18,.147*s))
  ball((-1.513,s*.49,.503),(.241,.078,.078),tissue('ffe9c6'),21,12,rot(0,.14,-.249*s))
  for j in range(14):
   t=j/13
   p=V((-2.313+t*.969,s*(.435+.114*sin(t*pi)),.697+.089*sin(t*pi)-.121*t))
   brush([p,p+X*.112+Z*.048,p+X*.169+Z*.008],.023,'7bf3ee',6)
 for j in range(83):
  a=rnd(0,tau);t=rnd(.153,1.356)
  v=V((.709*cos(a)*sin(t),.618*sin(a)*sin(t),.616*cos(t)))
  p=V((-1.883,0,.513))+rot(0,-.17,0)@v
  brush([p,p+X*.084+Z*.033,p+X*.157-Z*.004],.014,R.choice(['66dde7','16aac6','4ecacc']),5)
 for k in [0,1]:
  tube([(-2.294,0,.426-.124*k),(-2.793,0,.451-.083*k),(-3.572,0,.325-.011*k)],lambda q:(.113-.109*q,.208-.199*q),navy if not k else 'c36729',21,7)
 part('飞羽与尾羽','飞羽和尾羽参与飞行。颜色与大小仅为示意，拖动蓝色翅面可观察翼的位置。',(1.146,1.316,1.318),(.251,.617,.528),'126486','resin',minor=True)
 o.variant=0
 for i in range(9):
  t=i/8
  p=V((1.013,.211-.253*t,-.271))
  b=V((3.344-.293*(2*t-1)**2,.727-1.416*t,-.644+.483*t))
  quill(p,b,.212,'137e9d','1d385f',face=Z,detail=7)
 o.variant=1
 for i in range(15):
  t=i/14
  p=V((-.893+.806*t,.419+.476*t,.045+.297*t))
  b=V((-.447+3.051*sin(t*1.679),1.678-.835*t,2.318-2.281*t*t))
  quill(p,b,.257,'1f829e','182b56',offset=-.121,detail=11)
 for i in range(13):
  t=i/12
  p=V((-.911+.348*t,.423,.119))
  b=V((-.51+2.119*sin(t*1.631),1.074-.353*t,1.442-1.388*t**1.672))
  quill(p,b,.216,'00a6ae','105790',offset=.094,detail=8,pale=True)
 o.variant=None
 for j in range(9):
  h=j/8
  quill((-.524,.19+h*.227,.294),(.631+1.023*h,.166+h*.513,.724-.39*h),.172,'097584','18466f',detail=6)
 part('气管','空气经气管进出呼吸系统。演示的标记只追踪一小团气体，实际有不同批次的空气同时在流动。',(-1.442,-.283,-.214),(-.478,-.367,.286),rust,'pearl')
 wind=[(-2.327,-.099,.382),(-1.979,-.071,.284),(-1.638,-.144,.051),(-1.376,-.153,-.246),(-.859,-.161,-.286)]
 airway(wind,.114,15)
 air=[(-.856,-.162,-.291),(-.416,-.153,-.507),(.238,-.102,-.624),(.531,-.064,-.675)]
 tube(air,.112,'5baaa5',12,5)
 part('后气囊','气囊与肺相通。简化示意中，一团新鲜空气经第一次吸气主要进入后气囊，呼气时被推向肺。',(.506,-.428,-.691),(.517,-.361,-.327),sky,'resin')
 def sac(n,p,w,c):
  ball(p,w,blended(c),27,16,rot(0,.14,0))
  for j in range(n):
   a=(j+.4)*pi/n
   d=V((-cos(a),-sin(a),0))
   path=[]
   for v in arc(-1.16,1.27,20):
    path.append(V(p)+rot(0,.14,0)@V((w[0]*d.x*cos(v),w[1]*d.y*cos(v),w[2]*sin(v)))*1.006)
   brush(path,.006,tint(c,1.224),5)
 for j in [-1,1]:
  sac(8,(.564,.237*j,-.671),(.617,.333,.324),'268ad5')
  sac(6,(.011,.266*j,-.803),(.344,.281,.271),'35becd')
  tube([(.782,.178*j,-.462),(.319,.176*j,-.326),(-.039,.169*j,-.107)],.098,'57acdd',11)
 part('肺','鸟肺是气体交换的主要场所。空气能在吸气和呼气中持续流过肺内的气体交换区域。',(-.193,-.498,.182),(-.022,-.469,.386),blood,'pearl')
 for j in [-1,1]:
  ball((-.387,j*.263,.024),(.709,.273,.331),tissue('b13239'),26,17,rot(0,.139,0))
  for i in range(15):
   a=-.963+.083*i
   u=(a+.387)/.704;w=sqrt(1-u*u)
   tube([(a+.082*v,j*(.24+.288*w*cos(v)),.026+.336*w*sin(v)-u*.123)for v in arc(-1.18,1.364,9)],.035,'f58377',7,2)
  for x in [-1,1]:
   branch([(-.941+.126*t,.525*j,.035+x*.039*sin(t)-t*.008)for t in range(9)],.039,vein if x<0 else artery)
 part('前气囊','第二次吸气时，这团流过肺的气体进入前气囊。接着呼气，气体经气管排出。气囊的作用是辅助通气。',(-1.198,-.393,-.674),(-.403,-.276,-.521),teal,'resin')
 for j in [-1,1]:
  sac(6,(-1.181,j*.227,-.676),(.407,.262,.382),'54c4b3')
  sac(6,(-.769,j*.209,-.904),(.346,.262,.273),'3daea5')
  tube([(-.929,j*.167,-.039),(-1.186,j*.166,-.263),(-1.186,j*.151,-.641)],.079,'60a992',11)
 part('气流标记','追踪四个阶段。为了分清前后气囊，省略了部分分支并将标记置于切面前方。',(-1.286,-.692,-.301),(.091,-.641,-.083),rust,'resin',minor=True)
 ball((0,0,0),.093,'ffb21e',17,11)
 ring((0,0,0),.139,.017,'ffe559',22,7,Y)
 segments=[wind+air[1:],[(.531,0,-.675),(.631,0,-.394),(.121,0,-.036),(-.453,0,.056)],[(-.453,0,.056),(-.966,0,-.097),(-1.13,0,-.409),(-1.194,0,-.88)],[(-1.194,0,-.88),(-.798,0,-.649)]+wind[::-1]]
 o.info['breaths']=[[THREE((x,-.722,z))for x,_,z in seg]for seg in segments]
 teach(o,'鸟类 呼吸 飞行 肺 气囊 双重呼吸 气体交换','鸟类呼吸系统中，气体交换的主要场所在哪里？','一团空气的简化路径为后气囊 → 肺 → 前气囊 → 排出。气囊主要帮助通气。',['肺','前气囊','后气囊'],'气囊帮助空气流过肺。鸟肺是进行气体交换的主要器官。',['点蓝色后气囊和青色前气囊，观察它们与肺的位置。','用橙色标记追踪一团空气走过两次呼吸的简化路径。','讨论为什么吸气和呼气时，空气都能流过肺。'],[knob('airQ','两次呼吸进度',0,100,19,'%'),knob('liftW','远侧翅抬起',-20,39,7,'°')],[['进入后气囊',dict(airQ=25,part=3)],['流过肺',dict(airQ=50,part=4)],['到达前气囊',dict(airQ=75,part=5)]],'拖气囊或标记追踪空气 · 上下拖远侧蓝翅',first=4)



def catHead(flavour):
 # rounded cheeks, shallow muzzle plane and a variable-width occipital curve
 tab=flavour==0;lion=flavour==1
 dark='412426'if not tab else'503832'
 base='d69442' if lion else 'ef8e24' if not tab else 'a48a74'
 patch='f8e4bd'if not tab else 'ffeccc'
 jaw=.092 if lion else .059 if not tab else 0
 def skin(a,t,w=0):
  h=t*pi*.5
  f=(.975+.075*exp(-((t+.174)/.287)**2)-.1*t)*cos(h)**.862
  return V(((f+w)*sin(a),-(f+w)*.871*cos(a),(.91+w)*sin(h)))
 def colour(u,v):
  t=2*v-1
  k=.091*cos(u*84+v*3.761)+.036*sin(v*84-9*u)
  c=mix(base,patch,unit(-.211-.96*t+.181*cos(u*tau)+.089*cos(3*u*tau)))
  return tint(c,1+k)
 if lion:
  for j in range(43):
   a=tau*j/43;d=V((cos(a),0,sin(a)))
   x=d*rnd(.768,1.018)
   x.z-=.09;x.y=rnd(-.091,.31)
   mag=.553+.077*cos(11*a)+rnd(-.058,.16)-.121*sin(a)
   tip=x+d*mag-Z*(.198+.12*sin(5*a))
   tone=R.choice(['793619','87421d','68321a','994417','863218','a74a14'])
   tube([x-d*.272,x+V((.045,-.11,.021)),x.lerp(tip,.572)-Y*.133,tip],lambda t:.026+.236*sin(pi*t**.874)**.819*(1.12-t*.36),tone,12,5)
   for k in [-1,0,1]:
    path=[x.lerp(tip,t)-Y*(sin(t*pi)**.62*.238+.081)+V((-.05*k*sin(a),-.061,.05*k*cos(a)))for t in arc(.013,.943,15)]
    brush(path,.021,tint(tone,1.369),5)
  ball((0,.143,-.184),(1.277,.572,1.339),tissue('733919'),33,21)
 grid(73,48,lambda u,v:skin(u*tau,2*v-1),colour)
 for s in [-1,1]:
  def P(x,y,z):return V((s*x,y,z))
  if not tab:
   p=P(.754,-.039,.631)
   for c,t,d in [(dark,0,.334),(base,-.066,.296),('754039',-.142,.249),('e9a66d',-.17,.157)]:
    ball(p+Y*t,(d,.117,d*1.133),blended(c),19,13,rot(.061,s*.365,0),.859)
  else:
   ringP=[(.348,.595),(.981,.403),(.898,1.301)]
   for j,c in enumerate([base,'60362b','d48c7c','edb79c']):
    w=.113*j
    A=P(.328+w,-.227-.046*j,.541+.159*w)
    D=P(1.015-w*.382,-.213-.046*j,.375+w*.65)
    Q=P(.904-w*.338,-.149-.059*j,1.298-w*.651)
    def lobe(u,t):
     return A.lerp(D,u).lerp(Q,t)-Y*((.116-.032*j)*sin(pi*u)*(1-t)+.092*sin(pi*t))
    grid(12,16,lobe,tissue(c),False)
    for a,b in [(A,Q),(D,Q)]:
     tube([a,a.lerp(b,.531)-Y*.078,b],lambda t:(.068-.033*t)if j==0 else .013,c,8,4)
   tube([P(.519,-.236,.613),P(.681,.109,.948),Q+Y*.169],lambda v:.221-.209*v,base,12,5)
  if not lion:
   if not tab:
    if s<0:brush([skin(.014*cos(7*h),h,.012)for h in arc(.247,.787,32)],.032,ink,7)
    for j in range(3):
     t=.331+.144*j
     brush([skin(s*u,t+.043*sin(pi*u*(1.239+.177*j))+.013*sin(8*u+j*.736),.012)for u in arc(.0,.491+.146*j,20)],.035 if j<3 else .041,ink,7)
    for j in range(11):
     p=skin(s*rnd(.45,1.019),rnd(.311,.529),.006)
     ball(p,.017 if j%2 else .029,ink,8,5)
   for j in range(4 if tab else 0):
    t=.021+j*.106
    trace=[skin(s*(t+.069*sin(7*v+j)+.111*v),.351+v*(.611-.031*j),.013) for v in arc(0,1,17)]
    brush(trace,.019+.017*j/4,dark if tab else ink,7)
   for j in range(4):
    a=.584+.121*j
    q=.282-j*.147
    pts=[skin(s*(a+.761*v),q+.184*v+.012*cos(v*9),.012) for v in arc(0,1,25)]
    brush(pts,.049 if j%2 else .071,dark if tab else ink,8)
    if j%2==0:brush([v+Z*.066 for v in pts[2:-4]],.031,patch,6)
  # Adjoining eye rims, medial bridge, lower cheeks, soft muzzle
  ball(P(.48,-.659,-.23),(.407,.298,.324),blended(mix(base,patch,.293)),21,11,rot(0,-s*.531,0))
  ball(P(.421,-.789,.153),(.326,.111,.192),tissue(patch),21,13,rot(0,-.276*s,.179*s))
  brows=[P(.154,-.876,.138),P(.364,-.921,.287),P(.559,-.812,.306),P(.752,-.661,.219)]
  tube(brows,lambda t:.018+.023*sin(t*pi),dark if not lion else '784224',11,5)
  p=P(.447,-.82,.119)
  ball(p,(.25,.109,.177),ink,23,13,rot(0,-.297*s,.191*s))
  pupil(p+P(-.007,-.029,.019),.18,P(.216,-1,.016),'75a35b'if tab else 'dc992f',.43 if tab else .921)
  ball(P(.252,-.923,-.31-jaw),(.329,.291+jaw,.281+jaw*.286),tissue(patch),29,17,rot(0,-.104*s,.264*s))
  for k in range(14):
   x=.277+(k%5)*.048
   y=-1.197-jaw+(.219*(x-.276)/.258)**2
   h=-.271-jaw-.052*(k//5)
   p=P(x,y,h)
   bead(p,.016,'866043')
   if k%3:
    v=P(1.236+.076*(k%4),-1.084+rnd(-.291,.143),h+rnd(-.32,.151))
    curve([p,p.lerp(v,.317)-Y*.088+Z*.062,v],lambda t:.009-.008*t,'ffe8b5',5,6)
  for j in range(82):
   a=rnd(.469,1.605);t=rnd(-.517,.297)
   p=skin(a*s,t)
   if p.z>-.193 and a<.957:continue
   brush([p,skin((a+.042)*s,t-.036,.044),skin((a+.14)*s,t-.13,.139)],.016,tint(patch if j%2 else base,rnd(.638,1.166)),4)
  brush([P(.161,-1.096-jaw,-.384-jaw),P(.341,-1.078-jaw,-.482-jaw),P(.559,-.943,-.409-jaw)],.017,dark,7)
 ball((0,-.824,-.493-jaw),(.378,.304,.219),tissue(patch),23,13)
 ball((0,-.855,-.041),(.239,.183,.316+jaw),blended(base),23,13,rot(-.211,0,0))
 for u in arc(0,1,8):
  w=.167*(1-u)+.037
  ball((0,-1.161-jaw+u*.032,-.166-jaw-.143*u),(w,.091,.048),tissue('76403d'if tab else '44292a'),15,8)
 for s in [-1,1]:
  ball(P(.113,-1.242-jaw,-.195-jaw),(.043,.022,.031),ink,13,7,rot(.111,.192*s,0))
  tube([P(0,-1.171-jaw,-.286-jaw),P(.014,-1.16-jaw,-.462-jaw),P(.153,-1.153-jaw,-.563-jaw),P(.343,-1.017,-.551-jaw)],lambda t:.018-.014*t,dark,7,6)
def bigCats():
 o=animal('bigCats','从种到科 · 猫科的分类',(-.021,.177,1),1.031,'初中','多样性')
 pts=[(-2.526,.027,-.119),(.029,.216,.221),(2.469,.089,-.059)]
 o.info['snouts']=[THREE(v)for v in pts]
 for j,(title,note,c) in enumerate([('家猫','家猫 Felis catus，猫属。家猫和狮、虎同属猫科，但与它们分属不同的属。',peacock),('狮','狮 Panthera leo，豹属。本例是一头具有鬃毛的成年雄狮。狮与虎是同属的不同种。',rust),('虎','虎 Panthera tigris，豹属。额部和两颊可见条纹。分类时还需要其他形态与亲缘关系证据。',crimson)]):
  done=localBody(o,pts[j], [.912,.833,.964][j],(0,0,[.236,0,-.207][j]))
  part(title,note,(.227,-.684,.391),(.317*(j-1),-.201*bool(j),.292*bool(j==1)),c,'wax')
  catHead(j);done()
 part('猫科','由种到属再到科，包含的生物类型逐渐增多。图中只选取了三个种，并不代表整个猫科。',(.031,.607,-1.978),(0,.38,-.32),peacock,'resin',minor=True)
 tube([(-2.516,.62,-1.242),(-2.516,.62,-1.677),(-2.382,.62,-1.923),(-1.973,.62,-1.953),(.226,.62,-1.953),(1.134,.62,-1.953),(1.291,.62,-1.561)],.029,'32958b',10,6)
 for x in [-2.51,1.291]:ball((x,.62,-1.225 if x<0 else -1.535),.078,'1f9981',15,9)
 ball((.031,.62,-1.955),.091,'117e77',14,9)
 part('豹属','这条较短的支线把狮和虎连接起来。属相同意味着两者所处的科也相同。',(1.272,.24,-1.368),(0,0,.172),rust,'resin',minor=True)
 tube([(0,.166,-1.191),(0,.194,-1.371),(.267,.194,-1.436),(2.273,.192,-1.436),(2.492,.194,-1.271),(2.492,.194,-1.166)],.029,'df7826',10,5)
 for x in [.017,2.483]:ball((x,.194,-1.134),.071,'ee8d22',14,9)
 tube([(1.278,.23,-1.436),(1.292,.62,-1.531)],.027,'cc812f')
 teach(o,'生物分类 科 属 种 猫科 猫属 豹属 亲缘关系','家猫、狮和虎中，哪两个物种同属豹属？','种 → 属 → 科。狮和虎同属豹属，家猫属于猫属，三者同属猫科。',['狮与虎','家猫与狮','家猫与虎'],'狮和虎的双名中，属名都是 Panthera。模型中的比例和花纹仅供辨认。',['先只看三个代表，比较形态并点击看学名。','显出属一级的连接线，找出亲缘更近的一组。','再显出科一级，判断共同范围怎样改变。'],[pick('rankCat','展开等级',['种','属','科'],2),knob('turnCat','观察方向',-78,78,0,'°')],[['三个种',dict(rankCat=0)],['同属',dict(rankCat=1,part=4)],['同科',dict(rankCat=2,part=3)]],'左右拖动头部 · 切换分类等级 · 双击放大',first=2,layers=False)


# ANIMAL
if __name__=='__main__':
 for f in [medusaBell, tidalVertebrates, reefPartners, queenColony, walkPairs, monarchCycle, iceSwimmers, wingOrigin, birdBreath, bigCats]:
  if active(f.__name__):f()
 publish('bio','AnimalAtlas','curve-')

"""Landscape teaching collection. Every terrain has a closed cut edge.
Coordinates X east, Y inland, Z up. Not to a common geographic scale.
Run in Blender's background mode with no lesson name to save the whole collection."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sculpt import *
from mathutils import noise
# fBm mixed with sun-facing scree. Colour is painted on the actual land mesh.
def fb(x,y,s=1,j=0):return noise.noise(V((x*s,y*s,j+.123)),noise_basis='PERLIN_ORIGINAL')
def hills(x,y,n=4):
 f=0
 for i in range(n):f+=fb(x+3.275,y-.777,2.13**i,4+i)*.506**i
 return f
def N(x,y):return .44*sin(x*8.9+3.53*y)+.296*cos(y*13.764-x*3.361)+.27*cos(21.783*x+16.419*y)
def smooth(a,b,x):
 u=unit((x-a)/(b-a))
 return u*u*(3-2*u)
def warmth(c,x,y):return tint(c,max(.75,1+.088*N(x,y)+.042*fb(x,y,13)))
def globe(name,title,theme='地形地图',school='高中',view=(.44,.69,1),fit=1.026):
 return Exhibit('geo',name,title,theme,school,view,fit)
def point(x,y,f):return (x,y,f(x,y))
def patch(fn,shade,x0=-3.06,x1=3.06,y0=-2.198,y1=2.198,m=92,n=74,kind='rock'):
 ps=[];fs=[];cs=[]
 for j in range(n+1):
  y=lerp(y0,y1,j/n)
  for i in range(m+1):
   x=lerp(x0,x1,i/m);z=fn(x,y)
   ps.append((x,y,z));cs.append(shade(x,y,z) if callable(shade) else shade)
   if i<m and j<n:
    t=j*(m+1)+i
    fs.append((t,t+1,t+m+2,t+m+1))
 geo(ps,fs,cs,True,kind=kind)
 idx=[*range(m),*(j*(m+1)+m for j in range(n)),*range((m+1)*(n+1)-1,n*(m+1),-1),*(j*(m+1) for j in range(n,0,-1))]
 return [ps[i] for i in idx]
layersRock=['485868','576774','7a8790','998879','ab8967','cfa678','b28254','ccab76','705949']
layersClay=['805034','bd6946','edb578','ac6043','a7744e','e5be88','be975d','e4ab66','856139']
layersLime=['776354','8b8e81','abac94','d8c699','bfa37b','d6ccac','95aa93','e8d2a8','746244']
def strata(edge,bottom=-.938,layers=layersRock,rough=.718,cap=True,uniform=False,kind='rock',cut=False):
 if len(layers)!=9:uniform=True
 # Each layer meets both neighbours exactly. Short corners receive a precise normal split.
 n=len(edge)
 def P(i,u):
  x,y,z=edge[i%n];amp=sin(pi*u)*rough
  v=u+amp*(.037*sin(x*1.81-y*2.38+.29*u)+.012*sin(7*x-5*y)+.012*sin(2.97*x+y*3.52+2*u)+.005*cos(28*x-19*y+5*u))
  d=1 if uniform else .46
  if uniform:h=lerp(bottom,z,v)
  else:
   h0=lerp(bottom,min(z,.12),v)
   h=lerp(h0,z,smooth(.55,1,v))
  return (x,y,h)
 levels=np.linspace(0,1,len(layers)+1) if uniform else [0,.197,.286,.437,.491,.663,.795,.867,.94,1.]
 for i,c in enumerate(layers):
  vs=[];cs=[];fs=[]
  for j in range(n):
   u=P(j,levels[i]);v=P(j,levels[i+1])
   vs.extend([u,v])
   a=j*2;b=(a+2)%(n*2);fs.append((a,b,b+1,a+1))
   cs.extend([tint(c,.913+.04*N(*u[:2])),tint(c,1.028+.039*N(*v[:2]))])
  geo(vs,fs,cs,True,kind=kind)
 if cap:geo([(x,y,bottom)for x,y,z in edge],[tuple(range(n-1,-1,-1))],layers[0],False,kind=kind)
def billet(x=0,y=0,w=6.115,d=4.386,bottom=-.938,c='424e56'):
 box((x,y,bottom-.065),(w+.012,d+.014,.154),c,.039,kind='rock',rounds=3)
 box((x,y,bottom-.122),(w+.016,d+.018,.034),'cfa55c',.01,kind='gold')
 box((x,y,bottom-.171),(w-.09,d-.09,.072),tint(c,.728),.026,kind='rock')
def cone(p,r,h,c,peak=.02,n=9):
 x,y,z=p
 lathe((x,y,z),[(.001,0),(r,0),(.993*r,.045*h),(peak,h),(.001,h)],c,n,kind='wax')
def fir(x,y,z,h,c=None):
 # Stylised conifer with three irregular tiers and exposed bole.
 q=rnd(.876,1.084)*h
 bar((x,y,z-.037),(x,y,z+q*.73),q*.056,'68432c',6,kind='wood')
 colors=c or R.choice([('115341','217856','3e9258'),('264d46','2f6343','4f863d'),('164642','186152','368365'),('365e35','538332','7a9d3c')])
 for j in range(3):
  w=q*(.221-.032*j)
  grid(9,4,lambda u,v:(x+w*(1.043+.141*cos(u*tau*4)+.062*sin(u*tau*3))*(1-v*.986)*cos(tau*u),y+w*(1+.168*cos(5*tau*u+j))*(1-v*.986)*sin(tau*u),z+q*(.178+.193*j+.433*v+.068*(1-v)*sin(u*tau*4))),lambda u,v:tint(colors[j],.93+.16*v),kind='wax')
def coppice(x,y,z,h,c='66983d'):
 bar((x,y,z-.043),(x,y,z+.704*h),.058*h,'665232',7,kind='wood')
 for i in range(5):
  a=i*2.411;w=.152*h*(i!=4);d=rnd(.145,.246)*h
  ball((x+w*cos(a),y+w*sin(a),z+(.479+.074*i)*h),(d,d*.86,d*1.143),tint(c,rnd(.812,1.316)),8,5,kind='wax')
def shingle(x,y,z,r,c='997757'):
 ball((x,y,z),(r,r*rnd(.551,.977),r*rnd(.57,.873)),c,n=8,m=5,rot=rot(.11,.23,rnd(.03,2.991)),e=.792,warp=lambda u,v,p:V(p)*(1+.126*sin(13*u+21*v)),kind='rock')
def homestead(p,k=1,c='b54028',az=0):
 x,y,z=p
 loc=pose(*p,rz=az,sz=k)
 def block(q,w,c,angle=0):
  box(loc(q),V(w)*k,c,.005*k,rot(angle,0,az),kind='rock',rounds=1)
 block((0,0,.093),(.355,.248,.22),'ffe6ac')
 for i in [-1,1]:
  block((0,.076*i,.245),(.396,.204,.044),c,-i*.72)
  block((.098*i,-.128,.118),(.066,.01,.073),'19475a')
 block((0,-.126,.094),(.077,.014,.168),'733e27')
 block((.091,.061,.284),(.056,.036,.196),'894332')
def foam(x,y,z,w,c='ecfbf6',ang=0):
 a=pose(x,y,z,rz=ang)
 brush([a((w*(.5-u),w*.036*sin(7*u),0)) for u in np.linspace(.01,.99,7)],.009,c,5,kind='resin')
def hydro(z=-.016,color='128cac',bottom=-.611,deep='065178',salt=0):
 # Flat-sided water volume with a separately shaded wave top.
 def ripple(x,y):return z+.0088*sin(y*11+1.43*cos(x*5))+.0048*cos(x*15-y*6)
 edge=patch(ripple,lambda x,y,h:mix(color,deep,unit(.16+.158*fb(x,y,1.43)+.176*salt*(1-y/2))),-3.055,3.055,-2.193,2.193,72,54,'ice')
 n=len(edge)
 vs=[];fs=[];cs=[]
 for j,(x,y,h) in enumerate(edge):
  vs.extend([(x,y,bottom),(x,y,h-.061),(x,y,h)])
  cs.extend([rgb(deep),rgb(color),mix(color,'aceadc',.6)])
  for a in [j*3,j*3+1]:
   b=(a+3)%(n*3);fs.append((a,b,b+1,a+1))
 geo(vs,fs,cs,True,kind='ice')
def spray(fh,z,qty=120):
 for i in range(qty):
  x=rnd(-2.942,2.942);y=rnd(-2.149,2.149);w=rnd(.055,.239)
  if fh(x,y)<z-.014:foam(x,y,z+.011,w,R.choice(['c1ece3','65d1d1','a8e0ec']),-.151)
def mountainTint(x,y,z):
 line=z+.118*N(x,y)+.206*hills(x,y,2)
 a=mix('809d42','345e41',smooth(.04,.461,line))
 b=mix('937450','6c7381',smooth(.116,1.371,line))
 return warmth(mix(mix(a,b,smooth(.404,.798,line)),'eef6fd',smooth(1.549,1.801,line)),x,y)
def contour(u,v,k):
 return .07*sin(u*13+.726*v)+.041*sin(18*u-13*v)+.03*cos(7*v+5*u)+.032*fb(u,v,k)
def glacierValley():
 obj=globe('glacierValley','冰川侵蚀与 U 形谷','地形地图','高中',(.306,.626,1))
 center=lambda y:.144*sin(1.46*y)
 width=lambda y:1.219+.081*sin(1.668*y+.582)
 def cut(x,y):
  d=abs(x-center(y))/width(y)
  floor=-.27+.054*y+.019*N(x,y)
  ridge=1.527+.177*y+.316*cos(x*2.62-y*1.521)+hills(x,y)*.626+.186*sin(7.763*x+1.3*y)
  return lerp(floor,max(.713,ridge),smooth(.307,1.528,d)**1.462)
 part('U 形谷','谷底较平宽，两侧陡峭。旋转到正面，再移出冰体，比较谷底和谷壁的形状。',(0,-2.184,-.265),(0,0,0),'826142','rock')
 def surface(x,y,z):
  d=abs(x-center(y))/width(y)
  a=mix('9b8870','646e76',smooth(.238,1.671,d))
  f=mix(a,'5e893d',smooth(1.254,1.889,d)*(1-smooth(.617,1.37,z)))
  return warmth(mix(f,'f0f7fc',smooth(1.344,1.591,z+N(x,y)*.125)),x,y)
 edge=patch(cut,surface,m=127,n=92)
 part('谷壁剖面','山谷经历冰川刨蚀与磨蚀后加宽加深。剖面中的彩带表示不同岩层，不按实际厚度绘制。',(-2.097,-2.201,.363),(0,0,0),'695345','rock')
 strata(edge,-1.376,layersRock)
 billet(bottom=-1.376)
 for _ in range(122):
  x=R.choice([-1,1])*rnd(1.61,3.005);y=rnd(-2.106,1.623)
  z=cut(x,y)
  if z<1.365 and (abs(x)>2.161 or y<-.617):
   fir(x,y,z-.025,rnd(.147,.388)) if rnd(0,1)>.21 else shingle(x,y,z,.077,'848677')
 part('冰舌','冰川在重力作用下缓慢向下游运动。前端收窄的部分称为冰舌。',(-.196,-1.223,.478),(0,.113,2.54),'087999','ice')
 def ice(u,v):
  y=lerp(-1.874,2.184,v);q=2*u-1
  x=center(y)+width(y)*(.734+.072*y)*q*min(1,.052+sqrt(v)*3.751)
  t=smooth(0,.179,v)**.38
  return (x,y,-.044+t*((.89+.191*y)*(1-.559*q*q)+.036*sin(x*19+y)+.033*fb(x,y,6)))
 def glacier(u,v):
  c=mix('439acd','daffff',unit(.316+.64*(1-abs(u*2-1))+.076*sin(u*38+v*12)))
  d=unit(.313+.264*cos(v*63+4*u))
  return mix(c,'f6feff',d*.494)
 grid(58,78,ice,glacier,False)
 for a in (0,1):
  def side(u,v):
   x,y,z=ice(a,u);return (x,y,lerp(-.222,z,v))
  grid(66,5,side,lambda u,v:mix('1478a2','82cee3',v),False,flip=a==0)
 for t in (0,1):
  grid(31,4,lambda u,v:(*ice(u,t)[:2],lerp(-.189,ice(u,t)[2],v)),lambda u,v:mix('327d9d','a4eff7',v),False,flip=t==1)
 for i in range(28):
  u=rnd(.028,.951);v=rnd(.231,.976);w=rnd(.039,.303)
  path=[V(ice(min(.983,max(.014,u+w*t)),v+.013*sin(t*6+i)))+Z*.009 for t in np.linspace(-.7,.7,10)]
  brush(path,rnd(.009,.024),'1c8ebf',5)
  brush([q+Y*.026 for q in path],.017,'ecffff',5)
 part('侧碛','谷壁崩落的岩屑可被带到冰川两边。冰川消融后，成列的碎石可保留在谷地侧面。',(1.081,-.637,.23),(0,.054,.173),'895021','rock')
 for d in [-1,1]:
  for i in range(84):
   y=rnd(-1.843,2.14);x=center(y)+d*width(y)*rnd(.831,.986)
   shingle(x,y,cut(x,y)+.029,rnd(.031,.126),R.choice(['856957','b2a089','576473','a37c51']))
 part('冰川融水','消融产生的水会从冰体表面、底部或末端流出，并可继续搬运颗粒。',(-.001,-2.05,-.096),(.081,-.13,0),'048ea1','ice',minor=True)
 grid(24,24,lambda u,v:((u-.5)*(.373+.416*v)+.058*sin(5*v),-2.174+v*.871,-.186+.112*v+.014*cos(6*u+13*v)),lambda u,v:mix('0b7299','5ad3dc',u),False)
 for i in range(8):foam(rnd(-.117,.118),-2.111+i*.042,-.148+.008*i,.126)
 obj.study('冰川 地貌 侵蚀 冰碛 U形谷 冰斗','移走模型中的冰体，典型冰川谷的横剖面更接近哪种形状？','冰川侵蚀 → 谷地加宽、加深 → 宽底陡壁',['U 形','窄 V 形','蘑菇形'],'冰川对谷底和谷壁都有侵蚀作用，可把原有河谷改造成宽底陡壁的 U 形谷。',layerName='移出冰体',splitTitle='裸露谷底',splitPart=0,first=2,steps=['转到迎面视角，先预测冰层下方的谷底形态。','拉动“移出冰体”，再点选谷壁剖面与侧碛。','比较山地河谷和冰川谷的横剖面。'])
 obj.export()


def karstCave():
 obj=globe('karstCave','喀斯特 · 从峰林到地下河','地形地图','初中',(.245,.373,1),1.019)
 def valley(x,y):
  h=.571+.047*N(x,y)+.095*hills(x,y)
  for a,b,w,z in [(-2.448,1.365,.624,1.504),(-1.791,1.596,.49,.893),(-1.765,.623,.714,1.19),(-.836,1.696,.841,1.912),(.011,1.642,.466,.967),(.612,.978,.678,1.388),(1.232,1.567,.706,1.295),(2.323,.918,.757,1.729),(2.662,-.014,.459,.582),(-2.275,-.293,.632,.819)]:
   r=hypot(x-a,y-b)/w
   h+=z*max(.0,1.01-r**2.72)**1.846
  return h+.036*sin(x*26+y*12)
 def crest(x,y,z):
  return warmth(mix('699941',mix('3a7839','819f54',unit(.5+N(x,y))),smooth(.656,1.643,z)),x,y)
 part('峰林','可溶性岩石长期受水的溶蚀，地表留下彼此分开的石峰。这里用绿色植被和浅色岩面标出起伏。',(-1.061,1.149,2.25),(0,0,1.432),'3b772a','rock')
 edge=patch(valley,crest,y0=-1.895,m=134,n=93)
 strata(edge,.154,layersLime,.631,True,True)
 for j in range(109):
  x=rnd(-2.952,2.882);y=rnd(-1.537,2.074)
  if hypot(x-.699,y+.664)<.89 or abs(x)<.58:continue
  h=valley(x,y)
  if h<1.4:coppice(x,y,h-.036,rnd(.155,.367),R.choice(['36743b','529c43','347959','71a143']))
 part('落水洞','地表水可沿裂隙流入地下，落水洞是地表水通往地下的入口之一。',(.697,-.739,.684),(0,0,1.432),'21817f','rock')
 def throat(u,v):
  r=.197+.501*v
  x=.683+cos(tau*u)*r;y=-.778+sin(tau*u)*r*.813
  return (x,y,valley(x,y)+.025+.136*(1-v)+.026*sin(12*tau*u)*v)
 grid(62,13,throat,lambda u,v:mix('594f3a','c2b783',v+.061*sin(11*tau*u)))
 cyl((.683,-.778,.713),.236,.078,'1a4b48',n=31)
 for i in range(6):
  x=-1.017+.321*i
  shingle(x,-.546,valley(x,-.546),.106,'a39878')
 curve([(-1.37,-.283,.681),(-.94,-.384,.718),(-.61,-.611,.729),(-.312,-.529,.761),(.188,-.73,.771),(.676,-.782,.806)],(.081,.061),'39aecc',n=12,kind='ice')
 part('溶洞','沿着岩层裂隙流动的水不断溶蚀岩石，地下空间逐渐扩大。正面为剖开的观察窗口。',(-2.301,-1.834,-.207),(0,0,.101),'a47133','rock')
 def floor(x,y):
  d=x-.384*sin(y*2.29)
  return -1.476+.334*smooth(.32,1.222,abs(d))+.123*hills(x,y)+.031*N(x,y)
 strata(patch(floor,lambda x,y,h:warmth('9e937a',x,y),m=89,n=42),-1.914,layersLime,.78,True,True)
 billet(bottom=-1.914)
 # Crescent of exposed cave walls behind and around the void.
 def back(u,t):
  a=-1.461+u*2.924;q=2.685+.219*sin(9*a+3*t)+.056*sin(a*61)
  return q*sin(a),-1.798+q*cos(a),lerp(-1.411,.224,t)
 grid(103,33,back,lambda u,v:tint('95795d',.65+.21*sin(v*28+.841*sin(11*u))+.28*v+.092*N(u*12,v*4)),False,flip=False)
 for sign in [-1,1]:
  for i in range(15):
   x=sign*(2.211+.629*rnd(0,1));y=rnd(-1.97,1.955)
   ball((x,y,-.434),(.202+rnd(0,.276),.399,.834),tint('ada280',rnd(.786,1.148)),13,9,e=.677,warp=lambda u,v,p:V(p)*(1+.114*sin(u*36+v*1.814)))
 for i in range(4):
  x=(i-1.5)*.471
  ball((x,.652,-.428),(.559,.317,.874),'776749',15,11,e=.566)
 part('钟乳石','含有溶解物质的水从洞顶渗出，在洞顶逐渐沉淀形成向下生长的钟乳石。',(-1.059,-1.459,-.532),(0,0,1.432),'ac6b26','rock')
 def spike(x,y,z,w,h,top):
  def stone(u,v):
   a=u*tau;r=w*(1+.065*cos(11*a+3*v)+.092*sin(5*a+v))*(.057+.943*(1-v)**(1.376 if top else .734))*(1+.072*cos(v*32))
   return (x+r*cos(a),y+r*sin(a),z+h*v)
  grid(16,11,stone,lambda u,v:tint(mix('a4794f','f8e1a6',v),.93+.091*cos(6*tau*u)),flip=top)
 for i in range(36):
  x=rnd(-2.539,2.367);y=rnd(-1.895,-.312);z=.216
  spike(x,y,z,rnd(.064,.236),-rnd(.382,.762),True)
 spike(-1.059,-1.459,.203,.242,-.821,True)
 part('石笋','水滴落到洞底也会发生沉淀。石笋由下向上长，若与上方钟乳石相连，就可能形成石柱。',(1.523,-1.751,-.691),(0,-.576,-.127),'9b652b','rock')
 for i in range(26):
  x=R.choice([-1,1])*rnd(.977,2.503);y=rnd(-2.01,-.295)
  spike(x,y,floor(x,y)-.104,rnd(.113,.236),rnd(.384,.791),False)
 spike(1.523,-1.751,floor(1.523,-1.751)-.096,.276,.736,False)
 part('地下河','地下水汇集后可沿洞穴流动。转动模型，观察洞顶、洞底和河道的相对位置。',(-.223,-2.064,-1.221),(0,-.151,-.089),'087c9a','ice')
 hydro(-1.24,'13989b',-1.652,'074774');spray(floor,-1.224,161)
 obj.study('喀斯特 岩溶 石灰岩 流水溶蚀 地下水 石柱','模型中哪一处从洞底向上生长？','溶蚀形成洞穴，沉淀形成钟乳石和石笋',['石笋','钟乳石','落水洞'],'同一种岩溶环境可以同时看到溶蚀和沉淀。区分钟乳石与石笋时，先看它们连接洞顶还是洞底。',first=3,layerName='抬起地表',splitTitle='看清洞内',steps=['俯视峰林，找到地表的落水洞。','抬起上方岩层，分别点选钟乳石和石笋。','对照生长方向，说说上下两部分可能怎样连成石柱。'])
 obj.export()
def volcanoCut():
 obj=globe('volcanoCut','复合火山内部结构','地形地图','初中',(.27,.441,1),1.02)
 def summit(x,y):
  r=hypot(x/1.163,y/1.052);a=atan2(y,x)
  cone=2.518*max(0,1-r*.414)**1.67+.06
  return max(.064,cone-.613*smooth(.396,.119,r)+.126*sin(16*a+r*.246)*min(.825,r)*max(0,1-r*.421)+.112*hills(x+.817,y))
 def shade(x,y,z):
  r=hypot(x,y)
  return warmth(mix(mix('50833c','756855',smooth(.103,.529,z)),'5a4950',smooth(.53,1.626,z)),x,y)
 # Surface split on a plane slightly south of the conduit.
 part('火山锥','多次喷发的熔岩和碎屑物可叠成层状山体。断面里的深浅条带代表不同的堆积层。',(-1.477,-.196,.826),(0,0,0),'945a37','rock')
 def edger(m=110,n=57):
  return patch(summit,shade,y0=-.129,m=m,n=n)
 edge=edger()
 # Different thickness in the cap, the lava beds and the low country rock.
 def ledges(edge):
  palette=['634447','805741','876249','ba7448','904b33','674e4d','c46b39','805337','d18555','6f5755','975439','685452','bb7757','815b4d','4d4c48']
  n=len(edge)
  def pt(j,i):
   x,y,z=edge[j];t=i/len(palette);f=t+.015*sin(4*x+2*y+8*t)*sin(pi*t)+.015*N(x,y)*sin(pi*t)
   h=lerp(-1.196,.04,unit(f*2.97)) if f<1/2.97 else lerp(.04,z,(f-.3367)/.6633)
   return (x,y,h)
  for i,c in enumerate(palette):
   vs=[];fs=[]
   for j in range(n):
    vs.extend([pt(j,i),pt(j,i+1)])
    a=j*2;b=(a+2)%(n*2);fs.append((a,b,b+1,a+1))
   geo(vs,fs,[warmth(c,x,y) for x,y,z in vs],True)
  geo([(x,y,-1.19)for x,y,z in edge],[tuple(reversed(range(n)))],palette[0],False)
 ledges(edge);billet(y=1.033,d=2.326,bottom=-1.191)
 for i in range(114):
  x=rnd(-2.938,2.957);y=rnd(-.089,2.147);z=summit(x,y)
  if z<.24:fir(x,y,z-.025,rnd(.165,.382))
  elif z<.694:shingle(x,y,z-.023,rnd(.051,.109),'88796d')
 part('岩浆储集区','地下富集岩浆的区域。它可能是多个相互连通的空间，模型将其简化成一个剖面。',(-.122,-.382,-.716),(0,-.368,-.492),'bf3d14','enamel')
 for i in range(3):
  d=1-i*.221
  ball((-.062,-.132-.084*i,-.688),(.894*d,.12,.371*d),['9f3619','f76119','ffbc26'][i],38,21,warp=lambda u,v,p:V((p[0]*(1+.094*sin(6*tau*u+3*v)),p[1],p[2]*(1+.041*cos(u*15)))))
 for i in range(15):
  q=i*2.39;r=rnd(.2,.8);bead((-.037+.677*r*cos(q),-.375,-.685+r*.249*sin(q)),rnd(.031,.077),'ffd04d')
 part('主通道','岩浆向浅部运移的主要通路。它在模型中与岩浆储集区、顶部火山口连通。',(.033,-.302,.819),(0,-.719,.305),'bf440e','enamel')
 for i in range(3):
  curve([(-.073,-.146-i*.064,-.62),(-.089,-.151-i*.064,-.187),(.074,-.146-i*.064,.419),(-.032,-.144-i*.064,1.021),(.032,-.141-i*.064,1.741)],.156-i*.047,['a43725','f46d15','ffd341'][i],14)
 part('侧通道','部分岩浆沿侧向的裂隙运移。若到达地表，可在火山侧翼形成喷出口。',(1.124,-.27,.514),(.762,-.331,.129),'ba481b','enamel')
 for i in range(2):
  curve([(.059,-.143-.068*i,.126),(.458,-.165-.068*i,.317),(.796,-.163-.068*i,.369),(1.146,-.157-.068*i,.544),(1.376,-.131-.068*i,summit(1.376,-.131))],.085-i*.041,['d84519','ffbd31'][i],14)
 part('火山口','火山顶部或侧部的喷出口。图中为顶部开口的剖面，实际形态随喷发和坍塌而改变。',(-.308,-.051,1.942),(-.162,-.149,.682),'ac3c10','rock')
 for j in range(5):
  pts=[]
  for a in np.linspace(-.241,pi+.244,45):
   r=.296+.039*j+.034*sin(a*7)
   x,y=1.108*r*cos(a),r*sin(a)
   pts.append((x,y,summit(x,y)+.046))
  pipe(pts,.048,['ea5220','ffab23','bc3919','8d4138','635044'][j],9)
 for j in range(22):
  a=rnd(.166,pi-.146);r=rnd(.036,.236)
  shingle(r*cos(a),r*sin(a),1.811,rnd(.039,.08),'ff9a19')
 part('熔岩流','岩浆到达地表后称为熔岩。顺着流动方向，比较坡顶和坡脚在高度上的差异。',(1.823,.146,.419),(.443,.1,.452),'c44011','enamel',minor=True)
 for side in (-1,1):
  def streamer(u,v):
   x=(.337+v*2.029)*side;y=.057+.27*sin(v*4.166+.326)**2+.122*(u-.5)*(1.149+.631*v)
   return (x,y,summit(x,y)+.03+.027*sin(pi*u))
  grid(12,67,streamer,lambda u,v:mix('a22617','ffb629',sin(pi*u)**1.12*(1-v*.556)),False,flip=side>0)
 obj.study('板块运动 岩浆 喷发 堆积 熔岩','岩浆到达地表并流动时，通常称为什么？','地下岩浆 → 沿通道上升 → 地表熔岩',['熔岩','地下水','岩层断面'],'岩浆位于地下，喷出地表后称为熔岩。实际岩浆运移和喷发过程远比该剖面复杂。',first=2,layerName='结构分离',steps=['从下往上点选岩浆储集区、主通道和火山口。','旋转到背面，找到坡面上凝固前的熔岩流。','用剖面解释不同堆积层为何可能交替出现。'])
 obj.export()


def deltaMouth():
 obj=globe('deltaMouth','入海口 · 三角洲与分汊','水文环境','初中',(.143,1.09,1),1.015)
 def main(y):return .223*sin(3.09*y+.258)+.111*y
 def arms(y):
  y0=.856
  if y>y0:return [(main(y),.201)]
  s=y0-y;f=.539*s+.337*s**.81;g=.18*sin(3.562*s);center=main(y0)
  arms=[(center-f+.098*sin(4.12*s),.132),(center+.42*s+g,.133),(center+.98*s+.098*sin(s*3.439),.118)]
  if s>1.658:arms.append((arms[0][0]+.607*(s-1.658),.073))
  if s>1.028:arms.append((arms[1][0]-.851*(s-1.028),.089))
  return arms
 def coast(x,y):return 1.674+y-.34*x*x+.188*sin(x*4)+.091*cos(y*3.15+x*8)+.141*hills(x,y,3)
 def dist(x,y):return min(abs(x-a)-d for a,d in arms(y))
 def level(x,y):
  d=dist(x,y);r=coast(x,y)
  j=.21*(smooth(-.085,.104,d)-1)
  h=.145+.023*hills(x,y,3)+.012*N(x,y)
  h+=.806*smooth(.643,2.89,y)*smooth(.421,1.633,abs(x))*(1+.223*sin(4.32*x)+.26*hills(x,y))
  return min(h+j if d>.14 else .146+j+.012*N(x,y),lerp(-.369,.247,smooth(-.47,.258,r)))
 def pigment(x,y,z):
  s=unit((z-.052)*13)
  c=mix('bb9654','f4ce84',unit(.4+.55*z))
  turf=mix('819a35','abbd4e',.5+.36*hills(x,y))
  return warmth(mix(c,mix(turf,'387544',smooth(.18,.692,z)),s),x,y)
 part('三角洲平原','河流进入较开阔的水域，流速往往减小。若沉积量长期超过侵蚀搬运量，河口的沉积体可向外扩展。',(-.689,-.57,.144),(0,0,0),'577d30','rock')
 e=patch(level,pigment,m=148,n=102);strata(e,-.778,layersClay,.245,uniform=True);billet(bottom=-.778)
 for j in range(79):
  x=rnd(-2.943,2.946);y=rnd(-.961,2.064);h=level(x,y)
  if h>.128 and dist(x,y)>.133 and coast(x,y)>.35:
   coppice(x,y,h-.021,rnd(.101,.30),R.choice(['468346','3c7736','467228','768f2c']))
 for x,y in [(-.609,1.073),(.996,1.064),(-1.169,-.017),(.932,-.56)]:
  if dist(x,y)>.19:homestead((x,y,level(x,y)),.752,'bd502e',-.22)
 fields(-1.957,.573,-.301,level,4,3)
 fields(-1.71,.955,-.301,level,5,2)
 fields(.07,-.52,.46,level,3,3,.14)
 fields(2.236,.642,-.236,level,4,3,.171)
 fields(-.964,.505,-.119,level,3,2,.139)
 # Surface flow divided at the bifurcation. Top surfaces are clipped by land.
 def tide(y):return .037+.006*sin(11*y)
 def sea(x,y):return tide(y)+.006*sin(5*x+11*y+.54*cos(x*4))
 def paint(x,y,z):return mix('118e9c','155d8f',1-smooth(-.99,-.024,coast(x,y)))
 part('近海','把水面升高，观察哪一带陆地最先被水淹没。模型只改变相对水位，不表示三角洲的实际演化速度。',(2.21,-1.601,.035),(0,0,0),'096689','ice')
 edge=patch(lambda x,y:sea(x,y),paint,-3.064,3.064,-2.202,2.202,m=104,n=74,kind='ice')
 for i,a in enumerate(edge):
  b=edge[(i+1)%len(edge)]
  geo([(*a[:2],-.481),(*b[:2],-.481),b,a],[(0,1,2,3)],['15587c','15587c',paint(*b),paint(*a)],kind='ice')
 spray(level,.054,85)
 sloop(2.657,-1.069,.061,.873,-.23)
 sloop(-2.435,-1.58,.059,.704,.58)
 part('河流干流','河流从上游携带泥沙来到河口。此处河道还没有分成多支。',(main(1.693),1.693,.049),(0,0,0),'095aa6','ice')
 def chart(y0,y1,s,n,color):
  def loc(u,v):
   y=lerp(y0,y1,v);a,w=arms(y)[s]
   x=a+(2*u-1)*(w+.085)
   return x,y,sea(x,y)+.004+.002*s
  grid(7,n,loc,lambda u,v:mix(color,'84ded2',.483*abs(2*u-1)),False,kind='ice')
 chart(.857,2.195,0,36,'158cb8')
 part('分流河道','干流在河口附近分成多条向外伸展的河道，把泥沙带往不同的出口。',(arms(-.56)[0][0],-.56,.057),(0,0,0),'00848f','ice')
 for s,end in enumerate([-1.074,-1.084,-.544]):chart(end,.856,s,45,'11a1bd')
 def fork(y0,y1,which):
  def loc(u,v):
   y=lerp(y0,y1,v);a,w=arms(y)[which]
   x=a+(2*u-1)*(w+.058)
   return x,y,sea(x,y)+.007
  grid(6,28,loc,'129ab8',False,kind='ice')
 fork(-1.47,-.804,3);fork(-1.683,-.174,-1)
 part('河口沙洲','水流绕过浅滩，泥沙可能在水流较弱处继续沉积。升高水位，比较低矮沙洲和远处丘陵。',(-.283,-1.724,.084),(0,0,0),'9b661a','rock')
 for x,y,k in [(-.284,-1.758,1.12),(.361,-1.975,.774),(-1.528,-1.485,1.02),(1.671,-.966,.836),(-1.131,-1.776,.72)]:
  ball((x,y,-.004),(.283*k,.111*k,.092),lambda u,v:mix('c48544','f6db99',v),19,9,rot=rot(z=x*.36),warp=lambda u,v,p:V(p)*(1+.134*sin(19*u+v*3)),kind='rock')
 obj.study('河口 地貌 河流堆积作用 沉积 海平面','长期推动三角洲向海一侧扩展的物质主要来自哪里？','流速减小 → 泥沙沉积 → 河口堆积体扩展',['河流携带的泥沙','近海的盐分','潮水中的气泡'],'河流输入泥沙并在河口堆积。波浪、潮汐和沿岸流又会把部分泥沙带走或重新分配。',first=3,layers=False,controls=[dict(key='sea',label='相对水位',min=0,max=14,step=1,start=0,unit='格')],presets=[['沙洲没入水下',dict(sea=7,part=4)],['低地被淹',dict(sea=13,part=0)]],steps=['从干流沿着不同的支流找到入海口。','点选最前方的河口沙洲，稍微升高水位。','继续升高水位，比较平原与山地，解释低地为何易受海水影响。'])
 obj.export()


def fields(x,y,angle,fn,nx=4,ny=3,k=.191,seed=0):
 # Raised field margins follow the land height so oblique views do not reveal floating assets.
 local=pose(x,y,0,rz=angle)
 for i in range(nx):
  for j in range(ny):
   px=-.5*nx+i;py=-.5*ny+j
   def corner(u,v,h=.01):
    a,b,_=local(((px+u)*k,(py+v)*k*.67,0))
    return a,b,fn(a,b)+h
   shade=R.choice(['899e31','adb93a','cab147','5b9b46','539b4a','a7b941','c89b38'])
   grid(4,3,lambda u,v:corner(.045+.91*u,.043+v*.914,.009),shade,False,kind='wax')
   for row in [.22,.46,.7]:
    brush([corner(.057+.885*u,row,.016) for u in np.linspace(0,1,4)],.0063,tint(shade,1.17),4,'wax')
def sloop(x,y,z,r,ang):
 loc=pose(x,y,z,rz=ang,sz=r)
 ball(loc((0,0,0)),(.281*r,.104*r,.059*r),'8f3e23',14,6,rot=rot(z=ang),kind='wood')
 ball(loc((0,0,.023)),(.239*r,.073*r,.046*r),'ffebcd',14,6,rot=rot(z=ang),kind='wood')
 bar(loc((-.023,0,.041)),loc((-.023,0,.456)),.012*r,'605644',7,kind='wood')
 for s,c in [(-1,'e65b31'),(1,'fff4c8')]:
  grid(7,5,lambda u,v:loc((-.023+(.021+(.175+.036*s)*u)*(1-v)*s,.067*sin(pi*u)*(1-v),.087+(.343-.024*s)*v)),c,False,kind='wax')
 for s in [-1,1]:brush([loc(q) for q in [(-.136,.072*s,.023),(-.32,.13*s,.024),(-.596,.169*s,.012)]],.018*r,'d1f4ea',6,'ice')

def alluvialFan():
 obj=globe('alluvialFan','冲积扇 · 从扇顶到扇缘','地形地图','高中',(.282,.847,1),1.027)
 def channel(y):return .122*sin(4.5*(y-.94))+.29*smooth(1,2.198,y)
 def basin(x,y):
  valley=max(0,abs(x-channel(y))-.061)
  k=smooth(.156,1.318,y+.131*x*x+.137*sin(3*x))
  return -.148+.051*hills(x,y)+.093*max(y,0)+.418*smooth(.166,.984,y)*smooth(.864,.086,valley)+k*min(2.21,2.69*valley+.229*valley**.5)*(.752+.126*hills(x,y)+.056*N(x,y))
 def soil(x,y,z):
  c=mix('598239','9ab751',.451+.304*hills(x,y))
  if z>.114:c=mix(c,'847b61',smooth(.133,1.38,z+.137*N(x,y)))
  return warmth(mix(c,'b9a986',smooth(1.06,2.067,z+.193*N(x,y))),x,y)
 part('山口','河道在山区狭窄，出山口后地势变缓，空间变宽，水流可分散开来。',(0,.866,.47),(0,0,0),'735333','rock')
 edge=patch(basin,soil,m=113,n=85)
 strata(edge,-.87,layersRock,.286);billet(bottom=-.87)
 for j in range(67):
  x=rnd(-2.846,2.874);y=rnd(.317,2.094)
  if abs(x)<.7 and y<1.11:continue
  h=basin(x,y)
  if h<1.03:fir(x,y,h-.013,rnd(.146,.333))
 def fan(u,v):
  a=(u-.5)*1.88;w=2.823*(1+.041*sin(a*17.24)+.023*cos(a*26.32))
  r=w*v;x=r*sin(a);y=1.037-r*cos(a)
  h=.447-.38*v-.227*v**3+.022*hills(x,y)+.027*sin(44*a+1.4*v)*sin(v*pi)
  return x,y,h
 def paint(u,v):
  x,y,h=fan(u,v)
  return warmth(mix(mix('a16d4d','e5ad60',v),mix('f2c772','bac154',v),v**1.7),x,y)
 part('冲积扇','多次洪水带来的沉积物在山口外堆积，容易形成向外张开的扇状地形。',(-.859,-.679,.231),(0,0,.816),'b66c16','rock')
 grid(113,49,fan,paint,False,True)
 for side in [0,1]:
  grid(48,1,lambda u,v:(*fan(side,u)[:2],lerp(-.232,fan(side,u)[2],v)),'bd8654',False)
 grid(106,1,lambda u,v:(*fan(u,1)[:2],lerp(-.292,fan(u,1)[2],v)),'ae7f4f',False)
 part('分汊河道','水流逐渐失去搬运能力。河床被抬高后，后续洪水可能改道，转向扇面上别处。',(.426,-.446,.23),(0,0,1.018),'08708c','ice')
 def upstream(t):
  y=1.035+1.158*t
  return (channel(y),y,.45+.09*t)
 pipe([upstream(t) for t in np.linspace(0,1,33)],.098,'1395ae',11)
 for i in [-2,-1,0,1,2]:
  v_end=[.715,.877,.93,.79,.68][i+2]
  def downstream(t):
   v=t*v_end
   u=.5+.187*i*smooth(0,.34,t)+.034*sin(v*12.4+2.45*i)+.011*sin(v*27+i)
   x,y,z=fan(u,v)
   return (x,y,z+.014)
  pipe([downstream(t) for t in np.linspace(0,1,47)],lambda t:(.071-.066*t)*(1 if i==0 else .77),'0c91ab' if i==0 else '2ba7b2',8)
 for i,(vx,title,note,pin,c) in enumerate([((.108,.365),'扇顶 · 砾石','扇顶靠近山口，常见粗大的砾石先沉积。放大可比较棱角、大小和排列。',(.306,.237),'8c5033'),((.383,.671),'扇中 · 砂砾','更细的颗粒可被水流带得更远。图中用石块大小示意沿程分选，并不代表每次洪水都严格分带。',(.723,.572),'845d42'),((.719,.891),'扇缘 · 细沙','扇缘坡度更缓。砂和粉砂等颗粒容易在此沉积，水源条件合适的扇缘也常见聚落和农田。',(.612,.841),'9d7717')]):
  x,y,h=fan(*pin)
  part(title,note,(x,y,h+.056),(0,0,1.113+i*.149),c,'rock')
  for j in range([69,119,202][i]):
   u=rnd(.036,.964);v=rnd(*vx)
   if min(abs(u-.5-.187*k-.034*sin(v*12.4+2.45*k)-.011*sin(v*27+k))for k in [-2,-1,0,1,2])<.035:continue
   x,y,z=fan(u,v)
   shingle(x,y,z+.014,rnd(.416,1.054)*[.087,.053,.023][i],R.choice([['745346','b88459','d6a175'],['ae7543','dac28b','ba8a58'],['d7aa4f','eed377','947932']][i]))
  shingle(fan(*pin)[0],fan(*pin)[1],h+.026,[.095,.062,.033][i],'b47947')
 part('扇缘聚落','山前平坦地带便于耕作和通行，地下水在一定条件下还会出露。选址也要避开山洪通道。',(2.135,-1.126,.018),(.224,-.164,.095),'427331','wax',minor=True)
 for x,y in [(-2.354,-1.726),(2.113,-1.67),(-1.626,-1.583),(1.785,-1.926)]:fields(x,y,-.181,basin,nx=3,ny=3,k=.2)
 for x,y in [(2.119,-1.089),(2.521,-1.012),(-1.99,-1.191),(-2.344,-1.061)]:
  homestead((x,y,basin(x,y)-.01),.837,'a84024',-.19)
 for i in range(43):
  x=R.choice([-1,1])*rnd(2.281,2.921);y=rnd(-1.243,-.111)
  coppice(x,y,basin(x,y),rnd(.149,.318),R.choice(['608f3c','467531','518c43']))
 obj.study('流水堆积 山前冲积扇 分选 颗粒 搬运','沿典型冲积扇从扇顶到扇缘，沉积物的平均粒径通常怎样变化？','地势变缓 → 搬运能力减弱 → 颗粒总体变细',['逐渐减小','逐渐增大','严格不变'],'粗大砾石需要较强水流才能被搬运，常先沉积，较细颗粒可被带到扇缘。实际沉积物也会混杂。',first=1,layerName='移出扇面',steps=['旋转到俯视位置，沿山口向外观察扇面的形状。','点选扇顶、扇中和扇缘，分别双击放大颗粒。','找出聚落附近相对平坦的区域，讨论水源与洪水的双重影响。'])
 obj.export()


def lighthouse(x,y,z,k=1):
 def pt(q):return(x+k*q[0],y+k*q[1],z+k*q[2])
 for i,c in enumerate(['eee8d6','c8412b','fff7e0','c73b29','ebe8de']):
  a=.183-.014*i
  cyl(pt((0,0,.082+i*.164)),k*a,.165*k,c,b=.003,r2=(a-.014)*k,n=24,kind='enamel')
 for h,w,d,c in [(.044,.205,.064,'c2ac85'),(.831,.175,.066,'303e48'),(.927,.11,.154,'327d94'),(1.013,.132,.057,'374657')]:
  cyl(pt((0,0,h)),k*w,k*d,c,b=.01,n=22,kind='steel')
 for i in range(10):
  a=tau*i/10
  bar(pt((.148*cos(a),.148*sin(a),.85)),pt((.148*cos(a),.148*sin(a),.953)),.007*k,'413d35',6)
 ring(pt((0,0,.951)),.148*k,.008*k,'3a3638',24,6)
 cone(pt((0,0,1.036)),k*.139,.093*k,'b6432b',.028*k,n=24)
 ball(pt((0,0,1.142)),k*.031,'d6982d',9,5)
 box(pt((0,-.179,.179)),(.094*k,.038*k,.21*k),'384349',.01)
 for i in range(2):box(pt((0,-.151+.023*i,.4+.244*i)),(.04*k,.023*k,.079*k),'1a475a',.004)
def seaArch():
 obj=globe('seaArch','海蚀拱桥与海蚀柱','地形地图','高中',(.275,.54,1),1.043)
 part('海浪','迎浪一侧，海水不断冲击、磨蚀岩岸。裂隙发育或较软的部位更容易先被侵蚀。',(.431,-1.445,.014),(0,0,0),'007587','ice')
 billet(bottom=-.68,c='1d525a');hydro(.009,'21afac',-.686,'0a597e',.972)
 spray(lambda x,y:-1,.029,173)
 for a in [-1,1]:
  for j in range(3):
   w=.618+j*.127;x=1.58*a+.22*j;y=-1.07-.268*j
   for q in range(2):
    brush([(x+w*u,y+.123*sin(u*3.442+a)+.057*q,.035+.014*sin(u*2.81)) for u in np.linspace(-1,1,22)],.016 if q==0 else .007,'cbf2ea' if not q else '8ce3dc',6)
 # Stratified limestone masses with a sea notch just above water.
 def tower(x,y,w,d,h,phase=0):
  def cliff(u,v):
   a=tau*u;r=(1-.087*v+.077*sin(a*4+phase)+.074*cos(a*6+1.41*v)+.049*cos(a*13+phase)+.11*sin(a*3+.2*v)+.031*sin(43*v+.5*cos(a*7)))
   r*=1-.193*math.exp(-((v-.189)/.09)**2)
   z=lerp(-.246,h,v)+v**2*(.051*sin(a*6)+.056*cos(a*3))
   return (x+w*sgnp(cos(a),.79)*r,y+d*sgnp(sin(a),.79)*r,z)
  def rock(u,v):
   x1,y1,z=cliff(u,v)
   base=mix('5c4a3b','b58e5f',smooth(-.13,.573,z))
   c=mix(base,'e2b578',.32+.198*sin(26*v)+.106*cos(57*v+fb(x1,y1)))
   return warmth(mix(c,'6f9434',smooth(.875,1,v)),x1,y1)
  grid(45,32,cliff,rock,kind='rock')
  def top(u,v):
   a,b,c=cliff(u,1)
   return lerp(a,x,v),lerp(b,y,v),lerp(c,h,v)+.041*sin(v*pi)
  grid(45,9,top,lambda u,v:warmth(mix('77982f','9baa43',v),*top(u,v)[:2]),kind='wax')
  for j in range(3):
   pts=[]
   for i in range(50):
    a=i/50;p,q,c=cliff(a,.111);s=1.02+.12*j
    pts.append((x+(p-x)*s,y+(q-y)*s,.036+.008*sin(a*27)))
   pipe(pts,[.022,.011,.008][j],['effff7','6ae1dc','92d8d1'][j],6,True,kind='ice')
 part('海蚀崖','崖脚受海浪侵蚀形成凹槽，上部岩石失去支撑可能崩落，崖壁逐渐后退。',(-1.92,.082,.836),(-.297,.116,.039),'865631','rock')
 def land(x,y):
  r=x+.336*y+.063*N(x,y)
  return lerp(1.601+.081*hills(x,y)+.144*y,-.514,smooth(-1.918,-1.416,r))
 edge=patch(land,lambda x,y,h:warmth(mix('a78255','85a443',smooth(1.233,1.581,h)),x,y),-3.048,-1.124,.347,2.184,46,45)
 strata(edge,-.54,layersLime,.366,uniform=True)
 tower(-1.942,.761,.91,.69,1.57)
 tower(-2.611,.312,.347,.533,1.19,3)
 lighthouse(-2.495,1.277,land(-2.495,1.277),.82)
 for i in range(11):
  x=rnd(-2.959,-2.63);y=rnd(.713,2.031)
  coppice(x,y,land(x,y),rnd(.114,.259))
 part('海蚀拱桥','海蚀洞沿软弱带不断扩大，贯通岬角后，残留的岩石顶部就像一座桥。围绕模型旋转，观察岩层如何跨过洞口。',(-.214,.338,1.584),(-.054,-.24,.315),'935821','rock')
 tower(.842,.551,.364,.422,.932,2)
 def arch(u,v):
  a=tau*u;b=.021+(pi-.036)*v
  f=.964+.068*sin(46*v+.45*cos(3*a))+.027*sin(71*v)+.047*cos(4*a)+.081*sin(9*v)
  r=1.053+.274*f*sgnp(cos(a),.803)
  return (-.243+r*cos(b),.527+.465*f*sgnp(sin(a),.805)+.058*sin(5*b),.244+1.195*r*sin(b))
 def ae(u,v):
  x,y,h=arch(u,v)
  c=mix('806048','d0a977',.52+.204*sin(h*18+1.481*x)+.086*cos(h*46-1.43*x)+.152*fb(x,y,1.712))
  return warmth(mix(c,'6f8b2f',smooth(1.562,1.783,h)),x,y)
 grid(37,86,arch,ae,kind='rock')
 part('海蚀柱','海蚀拱桥的顶部若发生坍塌，一端可能留下孤立在海中的岩柱。图中将不同阶段并列呈现。',(2.162,-.085,1.093),(.392,0,.15),'95592c','rock')
 tower(2.123,.018,.465,.412,1.511,2.42)
 tower(2.643,.216,.184,.153,.397,.99)
 tower(1.773,.557,.18,.267,.547,3.146)
 part('海蚀平台','海蚀崖向陆地方向后退，近岸可能留下略向海面倾斜的基岩平台。',(-1.815,-.737,.13),(-.067,-.432,.178),'686243','rock')
 def platform(x,y):
  q=((x+1.98)*.795)**2+((y-.118)*.833)**2
  return lerp(.168+.042*hills(x,y)+.029*N(x,y)+.05*y,-.156,smooth(.64,1.141,q+.11*hills(x,y,2)))
 edge=patch(platform,lambda x,y,z:warmth(mix('886f56','b7986a',smooth(.028,.19,z)),x,y),-3.047,-.515,-1.29,1.308,54,48)
 strata(edge,-.266,layersRock,.238,uniform=True)
 for j in range(38):
  a=rnd(-2.54,-.391);d=rnd(.879,1.257)
  x=-1.908+d*cos(a);y=.123+d*sin(a);h=platform(x,y)
  if x>-2.921:shingle(x,y,h,rnd(.042,.128),R.choice(['7c664e','947e68','b09272']))
 piece(0,'ice');sloop(.92,-1.399,.046,.969,.17)
 for j in range(4):
  x=rnd(.17,1.86);z=rnd(1.89,2.144);y=rnd(.07,.304)
  for a in [-1,1]:brush([(x,y,z),(x+.077*a,y+.016,z+.068),(x+.143*a,y+.023,z+.063)],.0174,'8a938e',6,'pearl')
 obj.study('海岸 岩岸 波浪侵蚀 海蚀洞 岬角','一座海蚀拱桥的顶部坍塌后，海上可能留下什么地貌？','海蚀洞贯通 → 海蚀拱桥 → 顶部坍塌后可能形成海蚀柱',['海蚀柱','三角洲','冰斗'],'海浪沿着岩石的薄弱地带侵蚀。顶部坍塌后，较坚硬的岩块可能暂时保留为孤立的岩柱。',first=2,layerName='分离地貌',steps=['从正面观察拱桥，转动到侧面，确认洞口是否贯通。','找到海蚀柱，尝试说出两者可能的演化联系。','比较崖顶与平台高度，解释平台形成的条件。'])
 obj.export()


def crescentDune():
 obj=globe('crescentDune','新月形沙丘与盛行风','地形地图','高中',(.64,.965,1),1.022)
 part('沙地','风力较强、地表干燥、沙源有限且风向相对稳定时，可发育孤立的新月形沙丘。',(-1.79,-1.344,.045),(0,0,0),'98632e','rock',minor=True)
 def ground(x,y):return .025+.033*hills(x,y,2)+.009*sin(17*x+2.7*cos(y*3.4))+.002*N(x,y)
 edge=patch(ground,lambda x,y,h:warmth(mix('ce8e42','f7ca78',.643+h*3),x*.57,y*.74),m=99,n=71)
 strata(edge,-.561,['8d5133','aa6c42','aa6836','c1813d','df994a','af723e','d0883b','d2924c','e8b561'],.524,uniform=True);billet(bottom=-.561)
 # Sculpt a barchan from the ridge to both toes. Horns extend leeward.
 def dune(q,t):
  # q = across, t = -1 windward toe, 0 crest, +1 lee toe
  a=abs(q);u=max(.0001,1-q*q)
  top=-.263+2.36*a**2.29+.037*sin(8*q)
  d=top+(1.412*u**.714 if t>=0 else 2.421*u**.729)*t
  topH=.938*u**.714
  z=.011+topH*((1-t) if t>=0 else 1-.51*t*t+.49*t)
  if t<0:z+=.011*sin(33.68*d+1.211*cos(6*q)+.687*sin(5*d))*sin(pi*abs(t))*.78
  return d,q*1.768,z
 def shade(q,t):
  x,y,h=dune(q,t)
  if t<0:
   r=.36+.42*(1+t)+.066*fb(x,y,3)+.088*sin(33.68*x+1.211*cos(6*q)+.687*sin(5*x))
   return mix('c87829','ffdb83',r)
  return mix('a04917','df8e3e',.22+.71*t+.044*N(x,y))
 def slab(q0,q1,t0,t1,m,n):
  def map(u,v):return (lerp(q0,q1,v),lerp(t0,t1,u))
  grid(m,n,lambda u,v:dune(*map(u,v)),lambda u,v:shade(*map(u,v)),False,kind='rock')
 part('迎风坡','沙粒沿较长而缓的迎风坡被风吹向丘顶。表面的细纹表示风形成的小沙纹。',dune(-.193,-.406),(0,0,0),'9b540d','rock')
 slab(-.7,.7,-1,0,93,40)
 part('背风坡','越过脊线后，气流减弱，沙粒下滑堆积。背风坡通常较陡，有时称为滑落面。',dune(-.055,.43),(0,0,0),'943f18','rock')
 slab(-.7,.7,0,1,17,40)
 part('两翼','沙丘两侧较低，向下风方向延伸成一对翼角。俯视沙丘，可以由两翼朝向判断当地的主要风向。',dune(-.877,-.038),(0,0,0),'ba6825','rock')
 for q0,q1 in [(-1,-.7),(.7,1)]:
  slab(q0,q1,-1,0,54,29);slab(q0,q1,0,1,17,29)
 part('脊线','迎风坡和背风坡在丘顶部相接。观察沙丘整体顺风移动时，脊线相对于地面标尺的位置。',dune(.215,0),(0,0,0),'a75c16','wax')
 pipe([dune(v,0) for v in np.linspace(-.987,.987,95)],lambda u:.007+.012*sin(pi*u),'ffdd8a',7)
 part('盛行风','青色箭头表示从左向右吹的风。调节迁移进度，只观察在风向基本稳定时沙丘整体的位移。',(-1.182,.278,1.499),(0,0,0),'007d89','resin')
 for i in [-1,0,1]:
  v=.65*i;h=1.389-.203*abs(i)
  def flow(u):return (-2.656+2.822*u,v+.29,h+.11*sin(pi*u)-.364*(1-u)**2)
  pipe([flow(u) for u in np.linspace(0,.897,28)],.024 if not i else .017,'0f929b',9)
  a=V(flow(.897));b=V(flow(1));cyl((a+b)/2,.091,(a-b).length,'0c8395',axis=b-a,n=21,b=.002,r2=.002)
  for k in range(12):
   t=rnd(.109,.826);x,y,z=flow(t)
   ball((x,y+rnd(-.036,.036),z-rnd(.052,.287)),(rnd(.02,.042),.019,.019),'db8a32',9,6)
 piece(0,'wax')
 for j in range(36):
  x=rnd(-2.871,2.871);y=rnd(-2.085,2.074)
  if abs(y)<1.837 and abs(x)<2.5:continue
  for k in range(3):shingle(x+.08*sin(k),y+.036*cos(k),ground(x,y)+.009,rnd(.022,.067),R.choice(['ae6329','705137','ab7a41']))
 for i in range(25):
  x=.21*i-2.52;y=-2.03
  bar((x,y,ground(x,y)),(x,y,ground(x,y)+(.102 if i%4==0 else .046)),.019 if i%4==0 else .011,'693b22',7)
 obj.study('风成地貌 搬运沉积 沙漠 沙纹 迎风坡 背风坡','在风向较稳定的地区，新月形沙丘两翼通常伸向哪里？','缓坡迎风，陡坡背风，两翼指向下风方向',['下风方向','上风方向','风向的正上方'],'沙粒顺风移动，沙丘低矮的两翼向下风方向延伸。图中整体位移仅用于判断方向，未按时间比例模拟。',layers=False,first=1,controls=[dict(key='drift',label='迁移进度',min=0,max=100,step=1,unit='%',start=0)],presets=[['顺风迁移后',dict(drift=100,part=3)]],steps=['转到侧面，比较迎风坡与背风坡的长度和坡度。','转到俯视角度，用两翼和箭头判断风向。','观察前方标尺，拖动迁移进度，判断沙丘整体位移方向。'])
 obj.export()


def riftValley():
 obj=globe('riftValley','地堑 · 拉张与断层位移','地形地图','高中',(.175,.573,1),1.065)
 # Positive central throw d moves the flanks out by d*tan(18°).
 # For a plane x(z)=w+s*z, x(z+d)=x(z)+s*d. The contacts therefore stay closed.
 slope=.317;w=.939
 z0=-1.148
 def surface(x,y):
  f=.72+.107*hills(x,y)+.092*sin(2.118*x-.93*y)
  return f+.527*smooth(-.707,1.951,y)*smooth(1.421,2.432,abs(x))+.253*smooth(1.178,1.982,y)
 def tone(x,y,z):
  return warmth(mix('91b249','3a814c',smooth(.482,1.464,z+.097*fb(x,y,1.543)+.253*N(x,y))),x,y)
 def seam(s,y):
  x=w
  for _ in range(7):x=w+slope*surface(s*x,y)
  return s*x
 def ends(s,y):
  if s<0:return(-2.928,seam(-1,y)-.005)
  if s>0:return(seam(1,y)+.005,2.928)
  return seam(-1,y),seam(1,y)
 def block(s):
  m=39 if not s else 34;n=62
  def pt(i,j):
   y=lerp(-1.783,1.783,j/n);a,b=ends(s,y);x=lerp(a,b,i/m)
   return (x,y,surface(x,y))
  grid(m,n,lambda u,v:pt(u*m,v*n),lambda u,v:tone(*pt(u*m,v*n)),False,kind='wax')
  edge=[*(pt(i,0) for i in range(m)),*(pt(m,j)for j in range(n)),*(pt(i,n) for i in range(m,0,-1)),*(pt(0,j)for j in range(n,0,-1))]
  def base(x,y,z,i):
   zz=[z0,-.86,-.672,-.541,-.302,-.201,-.098,.035,.237,.392,lerp(.392,z,.68),z][i]
   if 0<i<10:
    zz+=.056*sin(2.77*x+y*.861)+.012*cos(4.99*x+3.4*y)+.012*N(x,y)
   if abs(x)<2.34 and abs(abs(x)-w-slope*z)<.01:x=copysign(w+(0 if s==0 else .005)+slope*zz,x)
   return (x,y,zz)
  count=len(edge)
  for i,c in enumerate(['684a45','c98e60','e6c27e','8e5c3f','688379','f8d98b','547879','ba7641','d89d60','a77849','7b5936']):
   vs=[];fs=[];cs=[]
   for j,a in enumerate(edge):
    lo=base(*a,i);hi=base(*a,i+1);vs.extend([lo,hi])
    cs.extend([tint(c,.91+.04*N(*lo[:2])),tint(c,1.063+.036*N(*hi[:2]))])
    t=j*2;r=(t+2)%(count*2);fs.append((t,r,r+1,t+1))
   geo(vs,fs,cs,True,kind='rock')
  geo([base(*a,0)for a in edge],[tuple(range(count-1,-1,-1))],'59443e',False,kind='rock')
  for i in range(36):
   y=rnd(-1.606,1.669);a,b=ends(s,y);x=rnd(a+.137,b-.14)
   if not s and abs(x)<.617 or abs(x)>2.712 and y<-.57:continue
   if y<-.235 and i%3==0:continue
   z=surface(x,y)
   if y>-.4:fir(x,y,z-.022,rnd(.177,.412))
   elif i%2:coppice(x,y,z-.023,rnd(.132,.315),'619130')
  for y in [-1.79,1.783]:
   for sign in ([s] if s else [-1,1]):
    x=seam(sign,y);z=surface(x,y)
    pipe([(copysign(w+.317*aa,sign),y,aa)for aa in np.linspace(z0,z,6)],.021,'f9e5b1',8,kind='wax')
 part('中部岩块','两条向中部倾斜的正断层之间，岩块相对两侧下沉，形成地堑。观察浅色标志层的错位量。',(0,-1.787,-.043),(0,0,0),'a65519','rock');block(0)
 # River follows the valley floor.
 def creek(u,v):
  y=lerp(-1.782,1.782,v);x=.204*sin(3.781*y)+.074*cos(6.612*y)+(.138+.061*sin(2.011*y))*(u-.5)*2
  return x,y,surface(x,y)+.024
 grid(9,85,creek,lambda u,v:mix('1c8da7','56c1c6',abs(u-.5)*1.91),False,kind='ice')
 for x,y in [(.649,-.831),(-.486,.192),(-.581,.536)]:homestead((x,y,surface(x,y)-.017),.78,'b13e21',.29)
 part('左侧岩块','此处相对中部岩块较高。比较分开后的岩层，寻找原先相连的浅黄色标志层。',(-2.082,-1.79,-.034),(0,0,0),'985334','rock');block(-1)
 part('右侧岩块','两侧沿模型内的倾斜断面相对上升。这里以相对位移说明构造，不要求两侧绝对抬升。',(2.087,-1.79,-.03),(0,0,0),'9d5927','rock');block(1)
 part('左断层面','沿该面两侧岩层产生相对位移。对这条断层来说，位于倾斜断层面上方的中部岩块是上盘。',(-1.113,-.859,.541),(0,0,0),'85552c','rock')
 def face(s):
  def loc(u,v):
   y=lerp(-1.784,1.784,u);x=seam(s,y);z=lerp(z0,surface(x,y),v)
   return (s*(w+slope*z+.0027),y,z)
  grid(49,17,loc,lambda u,v:mix('8d5b42','d89862',.498+.18*cos(u*52.81+v*3)+.19*sin(u*136-v)),False,kind='rock')
  for i in range(14):
   u=rnd(.012,.987);v=rnd(.103,.693)
   pts=[V(loc(u+.01*t,v+.273*t))+V((-.006*s,0,0)) for t in np.linspace(0,1,8)]
   brush(pts,.012,'f1be7a',6,'rock')
 face(-1)
 part('右断层面','该断层面向左下方倾斜。当中部上盘相对下移时，两边的岩块也会水平拉开。',(1.113,-.978,.551),(0,0,0),'926032','rock');face(1)
 obj.study('构造地貌 断层 正断层 地堑 断陷谷 拉张 断块','两条向中部倾斜的正断层之间，岩块相对下沉时形成什么构造？','水平拉张 → 正断层位移 → 中部相对下沉形成地堑',['地堑','地垒','背斜'],'地堑中部岩块相对两侧下降。恢复初始状态时，断面两侧同一标志层大致齐平，位移后它们出现明显错断。',first=0,layers=False,controls=[dict(key='throw',label='相对断距',min=0,max=100,step=1,start=76,unit='%')],defaultTitle='断陷谷',presets=[['错动之前',dict(throw=0)],['最大位移',dict(throw=100,part=4)]],steps=['将相对断距拖到零，顺着浅黄色标志层从左向右辨认岩层。','逐渐增加断距，观察中部岩块怎样变化。','选择一个断层面，找出正断层的上盘和下盘，解释何为相对下降。'])
 obj.export()

# IV DRIVER
if __name__=='__main__':
 for fn in [glacierValley,karstCave,volcanoCut,deltaMouth,alluvialFan,seaArch,crescentDune,riftValley]:
  if active(fn.__name__):fn()
 publish('geo','Landforms')
# IV END

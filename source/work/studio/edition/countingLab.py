"""Instruments for arithmetic, probability and mathematical reasoning. No runtime image libraries."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometryLab import *
nut='3c1e16';cherry='84391e';mahogany='632512';board='0c374e';pale='e7ede4';clay='ca5621'
def case(key,title,grade='初中',view=(.189,.437,1),fit=1.04,group='代数',orbit=True):
 o=museum(key,title,grade,group,view,fit,orbit);o.info['counting']=True
 return o
def woodTurn(p,r,h,c,axis=Z):
 # alternating radial and longitudinal warm grain on the rim
 at=lambda k:(k[0]*r,k[1]*h)
 lathe(p,[at(k)for k in [(0,-.5),(.68,-.5),(.828,-.479),(.94,-.384),(.987,-.214),(1,0),(.983,.267),(.914,.417),(.79,.487),(.68,.5),(.01,.5)]],lambda u,v:tint(c,1+.057*sin(u*138.229+.615*sin(v*14))+.031*sin(77*v+11*u)),36,axis,kind='wood')
def cartouche(x,y,z,w,h,c,inscription,metal='d39a49'):
 box((x,y,z),(w+.042,.107,h+.054),metal,.039,kind='gold')
 box((x,y-.039,z),(w,.063,h),c,.028,kind='enamel')
 numeral((x,y-.074,z),inscription,min(h*.702,.398),pale)
def plank(p,size,c=mahogany,b=.038):
 x,y,z=p;w,d,h=size
 box(p,size,c,b,kind='wood',rounds=4)
 if min(w,h)<.14:return
 for j in range(13):
  if w>h:
   pts=[(x+(u-.5)*(w-2*b),y-d*.5-.001,z+(h-2*b)*((j-6)*.073+.008*sin(u*22+j*2.211)+.019*sin(j*1.173+u*7))) for u in fr(0,1,24)]
  else:
   pts=[(x+(w-2*b)*((j-6)*.073+.016*sin(17*u+j)),y-d*.5-.001,z+(u-.5)*(h-2*b))for u in fr(0,1,18)]
  brush(pts,.004,tint(c,1.087+.27*sin(j*2.352)),4,'wood')

def countingFrame():
 o=case('countingFrame','六档算盘 · 进位与退位','初中',(.081,.287,1),1.044,'数与运算')
 part('珠算框','这把一四珠算盘每档一颗上珠、四颗下珠。只数靠近中梁的珠子。两侧是包角，顶部的读数窗可以打开或盖住。',(-3.111,-.282,1.56),(0,0,0),cherry,'wood',minor=True)
 for s in [-1,1]:
  plank((s*3.061,0,0),(.389,.561,4.221))
  plank((0,0,s*1.911),(6.459,.561,.391))
  for t in [-1,1]:
   for z in [1.627,1.719,2.028]:
    box((s*3.075,-.012,t*z),(.4,.584,.057),brass,.016,kind='gold')
   box((s*3.081,-.289,t*1.889),(.388,.034,.404),brass,.014,kind='gold')
   box((s*2.843,-.291,t*1.889),(.283,.037,.298),brass,.015,kind='gold')
   for x in [2.801,3.133]:
    screw((s*x,-.326,t*1.895),.891,FR,'steel')
   box((s*3.066,0,t*1.878),(.401,.582,.355),nut,.014,kind='wood')
  bar((-2.736,-.285,s*2.031),(2.736,-.285,s*2.031),.012,'e8b861',7,'gold')
 for i in range(6):
  x=2.353-.941*i
  cyl((x,.012,0),.048,3.749,'d69049',n=18,kind='wood')
  for s in [-1,1]:
   cyl((x,.012,s*1.713),.116,.091,brass,n=22,b=.013,kind='gold')
  # brass sockets
  box((x,-.303,1.862),(.751,.062,.291),brass,.029,kind='gold')
  box((x,-.347,1.862),(.677,.059,.273),ink,.024,kind='enamel')
 part('中梁','各档从右向左依次为个、十、百、千、万、十万。每一档满十向左一档进一，直接拨珠只改变本档。',(-.021,-.286,.548),(0,0,0),copper,'wood')
 plank((0,0,.548),(5.898,.517,.281),cherry,.055)
 for x in [2.353-.941*j for j in range(6)]:
  cyl((x,-.261,.546),.083,.026,brass,Y,23,.007,kind='gold')
  cyl((x,-.282,.546),.054,.017,ivory,Y,23,.005,kind='porcelain')
 for h in [.444,.649]:bar((-2.941,-.251,h),(2.941,-.251,h),.009,'d19b59',6,'gold')
 for i in range(6):
  x=2.353-.941*i
  part(['个位','十位','百位','千位','万位','十万位'][i],'这一档一颗下珠表示 '+str(10**i)+'，一颗上珠表示 '+str(5*10**i)+'。拨动上珠或下珠，以中梁附近的珠数为准。',(x,-.396,.546),(0,0,0),clay if i%3==0 else cherry,'wood',minor=i not in [0,2])
  for j in range(5):
   o.variant=j
   z=1.492 if j==0 else -.471-.338*(j-1)
   color='953414'if j==0 else('50261e'if i%3 else '71301c')
   def grain(u,v):
    return tint(color,1+.111*sin(38*u+11*v)+.128*cos(19*v+13*u)+.087*sin(289*u))
   lathe((x,.012,z),[(.054,-.145),(.207,-.148),(.276,-.13),(.337,-.093),(.391,-.033),(.399,0),(.387,.041),(.339,.096),(.271,.139),(.174,.149),(.051,.142),(.051,-.146)],grain,34,kind='wood')
   for t in [-1,1]:ring((x,.012,z+t*.043),.386,.009,'efb147'if j==0 else'9e552b',36,6,kind='gold')
   if j==0:
    ring((x,.012,z),.398,.012,'f5c76e',38,7,kind='gold')
  o.variant=None
 for j,c in enumerate(['右起第 1 档','右起第 4 档']):
  piece(0,'wood')
  cyl((2.353-2.823*j,-.299,-1.894),.079,.067,'f6e7b2',Y,n=22,b=.018,kind='porcelain')
 standard(o,'珠算 十进位制 数位与位值 加减法 进位退位','把 999 加 1，哪一档会从 0 变成 1？','当前数值等于各档数字与对应计数单位乘积的和。','千位','百位','十位','个位、十位、百位依次满十向左进一，结果是 1000。',
 ['点下珠或上珠，认清每档靠梁的珠子。','选取连续进位预设，按加一，再按减一。','盖住数窗，请学生先读出数值再揭示。'],[slider('shu','盘面数值',0,999999,48073,1),menu('shutterQ','数窗',['盖住','显示'],1)],[['连续进位',dict(shu=999,part=2)],['连续退位',dict(shu=10000,part=6)],['隔位读数',dict(shu=100208,shutterQ=0)],['空盘',dict(shu=0)]],'点算珠靠梁或离梁 · 上下拖动拨珠 · 加减一看进退位',first=1)


def euclidTile():
 o=case('euclidTile','辗转相除 · 铺满矩形','初中',(.157,.251,1),1.08,'数与运算')
 part('铺砖底板','把 21 个单位长的矩形，按短边作最大正方形铺满。操作时每轮把上一轮剩余的长方形当作新的底板。',(-2.653,.034,1.743),(0,0,0),navy,'enamel',minor=True)
 plateFace((0,.232,0),5.863,4.431,.161,navy,brass,'204864')
 baseFrame((0,.162,-2.342),5.794,1.318)
 part('长边标尺','水平方向长 21 格。用 21 除以第一轮正方形的边长，商给出可铺的整块数，余数给出空下的宽度。',(-1.191,.036,1.932),(0,0,0),azure,'enamel')
 bar((-2.413,.001,1.839),(2.413,.001,1.839),.014,brass,9,'gold')
 for i in range(22):
  x=(i-10.5)*.23;t=i%3==0
  bar((x,.002,1.839),(x,.002,1.841+(.092 if t else .047)),.011,ivory,7,'print')
  if t:numeral((x,.007,2.026),str(i),.161,'ffe2a5')
 part('短边标尺','竖向每一小格同样长 1 个单位。换一种高度，观察能否整除，以及需要相除多少轮。',(-2.573,.002,.103),(0,0,0),jade,'enamel')
 short=[15,13,14,9];S=.23
 for j,H in enumerate(short):
  o.variant=j
  for i in range(H+1):
   x=-2.561;z=(i-H/2)*S
   bar((x,.026,z),(x+(.103 if i%3==0 or i==H else .046),.026,z),.012,ivory,6,'print')
   if i%3==0 or i==H:
    numeral((x-.081,.018,z),str(i),.137,'a2e8d3')
  bar((-2.561,.03,-H*S/2),(-2.561,.03,H*S/2),.012,brass,8,'gold')
  for i in range(H+1):
   z=(i-H/2)*S
   bar((-2.415,.039,z),(2.415,.039,z),.0041,'6190a4',5,'print')
  for i in range(22):
   x=(i-10.5)*S
   bar((x,.039,-H*S/2),(x,.039,H*S/2),.0041,'6190a4',5,'print')
 o.variant=None
 part('正方形拼块','同一轮的正方形一样大。最后一轮的边长能整除两条边，且等于两边的最大公因数。数字表示边长。',(1.542,-.192,.462),(0,0,0),copper,'enamel')
 groups=[]
 for j,H in enumerate(short):
  a=21;b=H;u=v=0;steps=[];k=0
  while a*b:
   d=min(a,b);q=max(a,b)//d;h=a>=b
   o.variant=10*j+k
   c=[azure,jade,'e38522','bf3f34','5270c5','af61a8'][k]
   for t in range(q):
    x=(u+(t*d if h else 0)+d/2-10.5)*S;z=(H/2-v-(t*d if not h else 0)-d/2)*S
    w=d*S-.018
    box((x,-.029,z),(w,.113,w),c,min(.038,w*.09),kind='enamel',rounds=4)
    box((x,-.087,z),(w-.04,.044,w-.04),tint(c,1.121),.018,rounds=2,kind='resin')
    if d>2:
     for X1 in [-1,1]:
      for T in [-1,1]:
       for s in [1,-1]:
        corner=V((x+X1*(w*.5-.066),-.115,z+T*(w*.5-.066)))
        bar(corner,corner-(X*X1 if s>0 else Z*T)*min(w*.191,.256),.0086,'f3d797',7,'gold')
     for pos in range(1,d):
      for t1 in [-1,1]:
       tx=x+(pos-d/2)*S
       bar((tx,-.114,z+t1*(w*.5-.033)),(tx,-.114,z+t1*(w*.5-.069)),.006,'e6edf5',6,'print')
    numeral((x,-.121,z),str(d),min(.573,.571*w),ivory)
    if t==0:steps.append([max(a,b),d,q,max(a,b)%d,x,z])
   if h:a-=d*q;u+=d*q
   else:b-=d*q;v+=d*q
   k+=1
  groups.append(steps)
 o.variant=None;o.info['tiling']=groups
 standard(o,'辗转相除法 欧几里得 最大公约数 公因数 余数','用边长相同且为整数的最大正方形无缝铺满 21 × 15 的矩形，正方形边长是多少？','a = qb + r，则 gcd(a, b) = gcd(b, r)。不断相除，直到余数为 0。','3','6','5','21 除以 15 余 6，15 除以 6 余 3，6 能被 3 整除，因此最大公因数是 3。',
 ['选择 21 × 15，看第一轮留下的窄条。','逐轮铺砖，将当前余数作为下一轮的除数。','换成 21 × 13，找出最后的小方砖。'],[menu('heightT','矩形尺寸',['21 × '+str(z)for z in short]),slider('divideT','铺砖轮次上限',1,6,3,1,'轮')],[['互质的一对',dict(heightT=1,divideT=6)],['两轮完成',dict(heightT=2,divideT=2)],['一轮铺两块',dict(heightT=3,divideT=1)]],'点拼块继续铺 · 点短边换矩形 · 左右拖动回看步骤',first=3)



def fractionDial():
 o=case('fractionDial','异分母相加 · 分数拼盘','初中',(.102,.245,1),1.017,'数与运算')
 pairs=[[1,2,1,3],[1,3,1,4],[2,5,1,2],[1,4,1,6],[1,2,2,4]]
 o.info['pairQ']=pairs
 def p(x,t,r=1.23,y=-.18):return V((x+sin(t)*r,y,.187+cos(t)*r))
 part('两个整体','两只盘的半径相等，分别看成一个整体。面积相等的扇形才能直接按份数累加。',(0,.032,1.783),(0,0,0),navy,'enamel',minor=True)
 plateFace((0,.391,0),6.493,4.044,.214,navy,brass,board)
 baseFrame((0,.31,-2.165),6.079,1.388)
 for x in [-1.558,1.558]:
  for rad,y,wide,c in [(1.48,.152,.163,'618993'),(1.423,.064,.025,brass),(1.395,.041,.051,ivory)]:
   cyl((x,y,.187),rad,wide,c,FR,85,.011,kind='porcelain'if c==ivory else'enamel')
  ring((x,.021,.187),1.472,.018,brass,85,7,FR,'gold')
  for i in range(60):
   a=i*tau/60;bar(p(x,a,1.413,.015),p(x,a,1.466 if i%5==0 else 1.439,.015),.008,ink,6,'print')
  box((x,.137,-1.593),(2.421,.103,.434),brass,.048,kind='gold')
  box((x,.043,-1.593),(2.366,.12,.397),navy,.032,kind='resin')
 for j,x in enumerate([-1.558,1.558]):
  part(['第一份','第二份'][j],['蓝色扇形从正上方向顺时针数。蓝色总面积保持不变，通分只改变它被分成几块。','橙色扇形可以移到左盘，紧接蓝色部分。移动时各块大小不变，观察左盘还剩几份空白。'][j],p(x,[1.53,4.28][j],.868,-.244),(0,0,0),[azure,orange][j],'enamel')
  for ix,(a,b,c,d) in enumerate(pairs):
   n,m=(a,b)if j==0 else(c,d)
   for u in [0,1]:
    o.variant=ix*2+u
    k=lcm(b,d)if u else m
    for h in range(n*k//m):
     ang0=((a/b if j else 0)+h/k)*tau+.007;ang1=ang0+tau/k-.014
     col=tint([azure,'f6841b'][j],1.17-.087*(h%2))
     # separated inner and outer fillets with a ceramic top
     lathe((x,-.061,.187),[(.048,-.051),(1.192,-.051),(1.231,-.028),(1.231,.048),(1.204,.087),(.053,.087),(.048,.065),(.048,-.051)],col,round(106/k)+5,FR,'enamel',phi=-ang1+pi,span=ang1-ang0,finishEnds=True)
     pipe([p(x,t,1.141,-.151)for t in fr(ang0+.041,ang1-.041,23)],.012,'ffe7ad',7,kind='gold')
     for t in [ang0,ang1]:bar(p(x,t,.132,-.151),p(x,t,1.194,-.151),.011,'e3f0e4',8,'print')
     ball(p(x,(ang0+ang1)/2,.863,-.152),(.063,.019,.063),'f9f5db',16,9,kind='porcelain')
   o.variant=None
 part('等分刻度','切换到通分，两个圆盘都会按分母的最小公倍数等分。每一小块都是相同的分数单位。',p(-1.558,-.799,1.336,-.037),(0,0,0),jade,'print')
 for ix,(a,b,c,d) in enumerate(pairs):
  for u in [0,1]:
   o.variant=ix*2+u
   for j,x in enumerate([-1.558,1.558]):
    n=lcm(b,d)if u else(d if j else b)
    for i in range(n):
     t=tau*i/n
     bar(p(x,t,.138,-.012),p(x,t,1.387,-.012),.011,'4a7684',7,'enamel')
     disk(p(x,(i+.5)*tau/n,1.321,-.014),.033,.021,jade)
 o.variant=None;piece(0,'enamel')
 for x in [-1.558,1.558]:
  disk(p(x,0,0,-.132),.132,.271,brass,'gold')
  knob(p(x,0,0,-.247),FR,.898,ink)
 standard(o,'异分母分数相加 分数单位 最小公倍数 通分 约分','1/3 + 1/4 通分后，等于 12 份中的几份？','通分到分母 m = lcm(b,d)，a/b + c/d = (am/b + cm/d) / m。','7 份','2 份','5 份','一个圆平均分 12 份，1/3 占 4 份，1/4 占 3 份。合盘后共占 7 份。',['对比两个完整圆盘的大小和刻度。','点等分刻度，找出共同的分数单位。','把橙色扇形拖入左盘，比较和与 1 的大小。'],[menu('setQ','两份大小',[f'{a}/{b} ＋ {c}/{d}'for a,b,c,d in pairs]),menu('commonQ','划分方式',['原分母','通分'],1),slider('joinQ','合盘进度',0,100,0,1,'%')],[['原来的分法',dict(commonQ=0)],['十二等分',dict(setQ=1,part=3)],['拼满整圆',dict(setQ=4,joinQ=100,part=2)]],'点刻度切换通分 · 左右拖橙色扇形合盘 · 点蓝块换例子',first=2)



def fibonacciTrace():
 o=case('fibonacciTrace','斐波那契数列 · 弧线接力','高中',(-.219,.401,1),1.07,'数列')
 rads=[1,1,2,3,5,8,13,21];S=.169
 arcs=[];x=-1;z=0
 def vec(t):return round(cos(t)),round(sin(t))
 for j,r in enumerate(rads):
  a=pi+j*pi/2;dx,dz=vec(a);u=x-r*dx;v=z-r*dz
  x=u-r*dz;z=v+r*dx;arcs.append([u,v,a,r])
 X0=(x+17);Z0=(z+10.5)
 # derive occupied bounds once, then convert to drawing coordinates
 ends=[(x,z)];pts=[]
 for u,v,a,r in arcs:
  for i in [0,1]:
   vx,vz=vec(a+i*pi/2);pts.append((u+r*vx,v+r*vz))
 X0=(max(z[0]for z in pts)+min(z[0]for z in pts))/2;Z0=(max(z[1]for z in pts)+min(z[1]for z in pts))/2
 def pos(x,z,y=0):return V(((x-X0)*S,y,(z-Z0)*S))
 part('黄铜镶框','由边长为 1、1、2、3、5、8、13、21 的八个正方形拼成一个长为 34、宽为 21 的矩形。',(-2.981,.136,.781),(0,0,0),navy,'wood',minor=True)
 plateFace((0,.419,0),6.232,4.044,.264,cherry,brass,nut)
 baseFrame((0,.317,-2.219),5.717,1.352)
 for h in [-1,1]:
  for i in range(35):
   x=(i-17)*S
   bar((x,.164,h*1.811),(x,.164,h*(1.897 if i%5==0 else 1.856)),.007,brass,6,'gold')
 part('递推方砖','添下一块时，边长等于前两项的和。拖动方砖抬高相邻两项和它们的和，直观看 8 + 13 = 21。',(1.886,-.028,.681),(0,0,0),jade,'porcelain')
 info=[]
 for j,(u,v,a,r) in enumerate(arcs):
  o.variant=j;dx,dz=vec(a);p=pos(u+(dx-dz)*r*.5,v+(dz+dx)*r*.5)
  w=r*S-.011;c=['de582d','e69925','b93140','995cbb','174679','199fa7','107672','16456f'][j]
  box(p+Y*.073,(w,.189,w),c,min(w*.099,.044),kind='enamel',rounds=3)
  box(p-Y*.02,(w-.024,.027,w-.024),tint(c,1.091),min(w*.093,.01),kind='resin',rounds=3)
  if r>=3:
   for k in range(1,r):
    for h in [-1,1]:
     for q in [0,1]:
      e,f=(X,Z)if q==0 else(Z,X)
      pt=p+e*((k-r*.5)*S)+f*h*(w*.5-.033)+FR*.037
      bar(pt,pt-f*h*(.074 if k%5==0 else .036),.0068,'72c5c0',6,'print')
  if r>1:numeral(p+FR*.049-(p-pos(u,v))*.356,str(r),min(w*.342,.524),'ffffe4')
  ctr=pos(u,v)
  info.append([ctr[0],ctr[2],a,r*S,r,p[0],p[2]])
 o.variant=None;o.info['fibonacci']=info
 part('四分之一圆弧','每个正方形内画一段四分之一圆，半径等于这一项。各段相切，但曲率分段变化，并非精确的对数螺线。',(-.537,-.089,.44),(0,0,0),orange,'gold')
 for j,(u,v,a,r) in enumerate(arcs):
  o.variant=j
  seq=[pos(u+r*cos(t),v+r*sin(t),-.07)for t in fr(a,a+pi/2,min(23+r*4,96))]
  pipe(seq,.039 if r>2 else .031,'fcb647',13,kind='gold')
  pipe([v+FR*(.035 if r>2 else .026)for v in seq],.009,'fff4bf',7,kind='porcelain')
  for p in [seq[0]]+([seq[-1]]if j==7 else[]):
   disk(p+FR*.021,.056,.067,brass,'gold');disk(p+FR*.064,.034,.031,pale)
 o.variant=None
 part('循迹珠','拖动小珠逐段走过八段圆弧。每段的弧长都是该段半径乘以 π/2。选中一段时可查看相邻两项的比值。',(0,-.18,0),(0,0,0),clay,'enamel')
 ball((0,-.19,0),.123,'d44317',28,18)
 ring((0,-.19,0),.121,.013,'ffe8b5',29,7,FR,kind='gold')
 standard(o,'递推关系 斐波那契数列 圆弧拼接 黄金比 近似','正方形边长按 1、1、2、3、5、8 排列，下一项是多少？','F₁ = F₂ = 1，Fₙ = Fₙ₋₁ + Fₙ₋₂（n ≥ 3）。每段弧长是 πFₙ/2。','13','16','21','相邻两项的和给出后一项，5 + 8 = 13。',['从两个单位正方形开始沿弧移动小珠。','抬高三项，对照连续的三个正方形。','比较 8/5、13/8、21/13 与黄金比的差。'],[slider('arcF','小珠位置',0,800,739,1),slider('liftF','抬起最近三项',0,100,0,1,'%')],[['递推的起点',dict(arcF=235,liftF=78,part=1)],['5、8 和 13',dict(arcF=661,liftF=95,part=1)],['完整曲线',dict(arcF=800,part=2)]],'拖动小珠看弧段 · 点方砖切换数项 · 拖方砖抬起三项',first=3)



def logRule():
 o=case('logRule','对数计算尺 · 加法怎样变乘法','高中',(.122,.214,1),1.083,'对数与函数')
 L=3.176
 part('定尺','下排的刻线按 log₁₀x 的大小安排。同样的长度代表相同的倍率。第一段为 1 到 10，第二段为 10 到 100。',(1.599,-.207,-.508),(0,0,0),mahogany,'wood')
 plank((0,.158,0),(7.097,.518,2.427),mahogany,.093)
 baseFrame((0,.155,-1.731),6.715,1.308)
 plank((0,.131,-1.369),(6.771,.496,.491),nut,.056)
 for n in [-1,1]:
  for k in range(6):
   box((n*(2.229+k*.166),-.117,-1.35),(.097,.061,.299),brass,.021,kind='gold')
 for s in [-1,1]:
  for x in [-3.417,3.417]:
   box((x,-.103,s*.603),(.209,.148,1.173),brass,.037,kind='gold')
   for k in [.186,1.045]:screw((x,-.217,k*s),1.01,FR,'steel')
  bar((-3.34,-.132,1.149*s),(3.34,-.132,1.149*s),.031,brass,12,'gold')
  bar((-3.34,-.271,.006*s),(3.34,-.271,.006*s),.021,'ceb179',8,'gold')
 box((0,-.155,-.538),(6.61,.126,.964),'ffedc5',.046,kind='porcelain',rounds=3)
 box((0,-.135,.583),(6.598,.089,.978),nut,.032,kind='wood')
 for z in [.839,.352]:
  bar((-3.294,-.194,z),(3.294,-.194,z),.051,silver,14,'steel')
  bar((-3.308,-.188,z+.091),(3.308,-.188,z+.091),.019,brass,9,'gold')
 def scaleScale(x,y,z,sign,k=1):
  for i in range(10,101):
   value=i/10;tx=x+L*log10(value)
   long=i%10==0;half=i%5==0
   width=.014 if long else .009 if half or i<19 else .0038
   if i>=59 and not half:continue
   l=.286 if long else .197 if half else .121
   c=(clay if i==10 or i==100 else ink)
   box((tx,y,z+sign*l*.5),(width*1.411,.011,l),c,.002,kind='print')
   if long and not (i==100 and sign<0 and k==1):
    numeral((tx,y-.008,z+sign*.394),str(i*k//10),.162 if k==1 or i<=60 else .119,c)
 scaleScale(-L,-.224,-.105,-1)
 scaleScale(0,-.224,-.105,-1,10)
 for i in range(2):
  x=L*(i-.5)
  bar((x-.933,-.232,-.736),(x+.933,-.232,-.736),.008,bronze,6,'gold')
  numeral((x,-.235,-.851),'1  -  10'if i==0 else '10  -  100',.119,clay)
 part('动尺','橙色三角所指为动尺的 1。左右拖动，将这个 1 对准下排的第一个因数 a。',(-1.77,-.348,.744),(0,0,0),jade,'wood')
 box((-L*.5,-.265,.551),(L+.243,.135,1.022),jade,.029,kind='enamel',rounds=4)
 box((-L*.5,-.344,.438),(L+.198,.03,.707),'edf3d9',.013,kind='porcelain')
 scaleScale(-L,-.365,.117,1)
 facet([(-L,.022),(-L-.058,.113),(-L+.058,.113)],-.377,.022,orange)
 for s in [-1,1]:
  for j in range(6):box((-L*.5+s*(1.122+j*.062),-.341,.918),(.027,.049,.172),'c5e4d4',.012,kind='steel')
  screw((-L*.5+s*1.526,-.358,.922),.766,FR,'gold')
 numeral((-L*.5,-.357,.932),'1  -  10',.144,ivory)
 part('游标','把红线移到上面动尺的 b 位置，在下方定尺读出乘积 ab。因为 log(ab) = log a + log b，两段长度可以相加。',(.035,-.611,.233),(0,0,0),ruby,'steel')
 for s in [-1,1]:
  box((s*.262,-.466,0),(.052,.097,2.421),'c69b57',.019,kind='gold')
  box((0,-.474,s*1.211),(.682,.175,.183),ink,.044,kind='enamel')
  for x in [-.237,.237]:screw((x,-.585,s*1.219),.679,FR,'gold')
  for n in range(5):bar(((n-2)*.053,-.569,s*1.147),((n-2)*.053,-.569,s*1.273),.012,silver,7,'steel')
  facet([(0,s*1.011),(.061,s*1.123),(-.061,s*1.123)],-.526,.022,peach)
 box((0,-.497,0),(.48,.011,2.36),'beedfa',.004,kind='ice')
 bar((0,-.509,-1.113),(0,-.509,1.113),.012,'e33316',9,'resin')
 part('读数窗','这里给出按滑块数值计算的准确乘积。盖住它，先沿刻线读出大约的结果，再打开核对。',(0,-.65,-1.395),(0,0,0),naval,'enamel',minor=True)
 box((0,-.329,-1.395),(1.614,.535,.412),brass,.025,kind='gold')
 box((0,-.612,-1.395),(1.529,.065,.356),navy,.018,kind='enamel')
 standard(o,'对数运算 常用对数 乘法 计算尺 函数图像','把动尺的 1 对准定尺的 4，红线对准动尺的 6，定尺应读多少？','等距对应等比。log₁₀(ab) = log₁₀a + log₁₀b，a 和 b 都为正数。','24','10','2','动尺原点平移 log₁₀4，再沿动尺向右 log₁₀6，定尺上的读数就是 4 × 6。',['把动尺的 1 对准下尺的第一个因数。','拖游标，对准动尺上的第二个因数。','从下尺读出近似值，点读数窗复核。'],[slider('facA','第一因数 a',1,10,3,.1),slider('facB','第二因数 b',1,10,5,.1),menu('shadeB','乘积窗',['盖住','显示'],1)],[['同样的倍率',dict(facA=2,facB=2,part=1)],['越过 10',dict(facA=4,facB=6,part=2)],['估读小数',dict(facA=2.8,facB=3.5,shadeB=0)]],'拖上尺调第一个因数 · 拖游标调第二个因数 · 点读数窗显隐',first=2)



def scatterBalls():
 o=case('scatterBalls','投点估算圆周率','高中',(.206,.286,1),1.062,'概率与统计')
 x=-1.052
 part('投点区域','正方形边长为 2，内切圆半径为 1。每次在正方形中均匀随机取一点，重复抽样，点位可以重叠。',(-2.929,.096,-1.739),(0,0,0),azure,'enamel',minor=True)
 baseFrame((0,.318,-2.411),6.642,1.581)
 plateFace((x,.311,0),4.462,4.512,.221,naval,brass,'193f57')
 for i in range(-10,11):
  for a,b in [(X,Z),(Z,X)]:
   p=V((x,.087,0))+a*i*.19
   bar(p-b*1.9,p+b*1.9,.0041,'385c75',6,'print')
 edge_loop([V((x+1.9*j,.067,1.9*t))for j,t in [(-1,-1),(1,-1),(1,1),(-1,1)]],.021,silver,None,'steel')
 for s in [-1,1]:
  for j in range(41):
   bar((x-1.9+j*.095,.067,1.941*s),(x-1.9+j*.095,.067,(2.036 if j%5==0 else 1.977)*s),.0085,'bad8de',5,'print')
 part('内切圆','若 x² + y² ≤ 1，就把该点记在圆内。圆的面积与正方形面积之比为 π/4。',(-2.271,.036,1.458),(0,0,0),'078f9e','enamel')
 disk((x,.084,0),1.9,.022,'0b696b')
 for i in range(-9,10):
  s=sqrt(1.9**2-(i*.19)**2)
  for a,b in [(X,Z),(Z,X)]:
   p=V((x,.06,0))+a*i*.19
   bar(p-b*s,p+b*s,.0041,'289593',6,'print')
 ring((x,.041,0),1.9,.022,brass,120,10,FR,'gold')
 part('最新落点','大圆点表示最近一次取样。浅金色表示圆内，橙红色表示圆外。换样本再试，比较同样点数下的波动。',(0,-.116,0),(0,0,0),orange,'porcelain')
 ball((0,-.092,0),.083,'f0fcfa',22,15)
 ring((0,-.121,0),.103,.017,'a3ffff',36,7,FR,'resin')
 part('记录器','估计值为圆内的点数除以总点数，再乘 4。增加点数通常会减小波动，单次误差不一定逐步减小。',(2.913,-.088,1.609),(0,0,0),navy,'enamel')
 for z in [1.113,-1.544]:
  for k in [.226,.81]:link((.713,k,z),(2.99,k,z),.089,steel)
 plateFace((2.267,.342,0),2.123,4.218,.289,naval,brass,'aec1c8')
 box((2.267,.038,.408),(1.81,.11,2.711),brass,.045,kind='gold')
 box((2.267,-.034,.408),(1.744,.121,2.64),ink,.038,kind='enamel')
 for j,k in enumerate([brass,'e64414']):
  x1=1.859+.809*j
  cyl((x1,-.112,-1.41),.214,.437,navy,FR,35,.027,kind='enamel')
  for i in range(21):
   a=i*tau/21
   cyl((x1+cos(a)*.223,-.203,-1.41+sin(a)*.223),.018,.231,steel,FR,8,.008,kind='steel')
  cyl((x1,-.334,-1.41),.185,.079,k,FR,35,.019,kind='resin')
  disk((x1,-.381,-1.41),.08,.022,ivory)
 standard(o,'几何概型 蒙特卡洛法 频率估计概率 圆周率','均匀取 1000 个点，有 790 个落入内切圆，用这些数据估算 π 得到多少？','P(在圆内) = π/4，π 的估计值 = 4 × 圆内点数 ÷ 总点数。','3.16','0.79','3.14','将 790 除以 1000 得到频率 0.79，再乘 4 得 3.16。',
 ['拖动样本数，先观察前 50 个点。','保持点数不变，换样本看估计值波动。','增加点数并观察趋势曲线。'],[slider('throwsP','投点数',1,3000,574,1,'点'),menu('seedP','随机样本',['甲','乙','丙','丁','戊'])],[['少量试投',dict(throwsP=50,part=2)],['大样本',dict(throwsP=3000,part=3)],['同量再试',dict(throwsP=3000,seedP=1,part=3)]],'点投点区加样 · 上下拖记录器调数量 · 点圆环换样本',first=1)



def chanceDrum():
 o=case('chanceDrum','两次取球 · 条件概率','高中',(.267,.328,1),1.022,'概率与统计')
 x=-1.341;z=0
 part('取球盘','盘里有三红两蓝，球的形状和材质相同。假设每个球等可能被选中。这里可以指定两次颜色来演示一条事件路径。',(x-.883,.097,1.471),(0,0,0),copper,'wood',minor=True)
 baseFrame((0,.381,-2.231),6.851,1.899)
 for w in [-1,1]:
  a=V((x+w*1.201,.56,-2.045));b=V((x+w*.07,.54,-.112))
  link(a,b,.141,steel)
  for v in [.09,.12,.163]:cyl(a.lerp(b,v),.169,.034,brass,b-a,22,.009,kind='gold')
  knob(a+FR*.134,FR,1.298)
 center=V((x,.318,z))
 for rr,d,y,c,k in [(1.862,.226,.083,cherry,'wood'),(1.788,.175,-.043,brass,'gold'),(1.679,.161,-.118,navy,'enamel'),(1.599,.143,-.154,board,'enamel')]:
  cyl(center+Y*y,rr,d,c,FR,79,.036,kind=k)
 for rr in [1.842,1.721,1.605,.514]:
  ring((x,.026 if rr<1.701 else .139,z),rr,.021,brass,86,8,FR,'gold')
 for i in range(50):
  t=tau*i/50
  def q(a,r,y):return (x+r*sin(a),y,z+cos(a)*r)
  if i%5==0:screw(q(t,1.726,.117),.831,FR,'gold')
  else:disk(q(t,1.716,.151),.019,.038,brass,'gold')
  if i%10==0:
   for rr,d,y,c,k in [(.555,.078,.068,'46a897','enamel'),(.522,.068,.047,brass,'gold'),(.464,.083,.03,coal,'enamel')]:
    disk(q(t,1.053,y),rr,d,c,k)
   a=t+tau/10
   bar(q(a,.592,.041),q(a,1.514,.041),.024,'8bb3af',9,'steel')
   disk(q(a,1.48,.017),.058,.063,brass,'gold')
 for n in range(3):
  cyl((x,.089-.14*n,z),.464-.12*n,.351,navy if n==0 else brass,FR,52,.043,kind='gold' if n else'enamel')
 knob((x,-.289,z),FR,1.531,green)
 part('第一球','第一球有 3/5 的概率为红色、2/5 的概率为蓝色。若选择放回，球会回盘，第一次的颜色记录留在上方。',(x,-.501,1.061),(0,0,0),ruby,'enamel')
 def drawball(a):
  p=V((x+sin(a)*1.053,-.209,z+cos(a)*1.053))
  ball(p,.421,'fefcfa',29,19,kind='enamel')
  ring(p,.417,.012,'fffbea',33,6,rot(z=.317)@V((1,0,1)),kind='porcelain')
 drawball(0)
 part('第二球','不放回时，第二次只从四个剩下的球中等可能抽取。分子要数剩下几个指定颜色的球，而不是盘中原有的数目。',(x+1.002,-.496,.318),(0,0,0),azure,'enamel')
 drawball(tau/5)
 part('其余三球','盘面仅突出本次选定的两个位置，颜色由路径决定。放回时两次抽到同一个球也有可能。',(x-1.037,-.618,.259),(0,0,0),naval,'enamel',minor=True)
 for i in range(2,5):o.variant=i;drawball(i*tau/5)
 o.variant=None
 part('路径记录','沿一条路径前进，将第一球的概率乘以在此条件下第二球的概率。更换取样方式，比较乘积。',(2.927,-.089,.361),(0,0,0),naval,'enamel')
 plateFace((1.898,.368,-.114),2.484,3.866,.213,navy,brass,'9bc0c3')
 for t in [-1,1]:
  p=V((1.904,.061,t*.81-.122))
  for rr,h,y,c,k in [(.663,.386,.001,cherry,'wood'),(.621,.132,-.196,brass,'gold'),(.56,.083,-.24,navy,'enamel')]:
   disk(p+Y*y,rr,h,c,k)
  ring(p+FR*.303,.497,.014,'95b9ca',43,7,FR,kind='enamel')
  box(p+FR*.574-Z*.489,(.799,.741,.112),brass,.051,kind='gold')
  for x1,txt in [(1.104,'1'if t>0 else'2')]:
   disk((x1,-.108,p.z),.214,.184,navy)
   ring((x1,-.206,p.z),.197,.013,brass,31,7,FR,'gold')
   numeral((x1,-.215,p.z),txt,.282,ivory)
  box((2.738,-.019,p.z),(.621,.27,.529),brass,.033,kind='gold')
  box((2.738,-.164,p.z),(.548,.05,.457),navy,.022,kind='resin')
 standard(o,'条件概率 乘法公式 有放回抽样 无放回抽样 古典概型','三红两蓝中连续两次取球，取出后不放回。两次都是红球的概率是多少？','P(A 且 B) = P(A) × P(B | A)。放回并重新混匀后，第二球的颜色概率与第一球无关。','3/10','9/25','1/2','第一次取红为 3/5。取走后只剩 2 红 2 蓝，第二次再取红为 2/4。相乘得到 3/10。',['点第一球指定颜色，看第一次的概率。','演示是否放回，数第二次取球前有几颗球。','保持同一路径，改为另一种取样方式再演示。'],[menu('returnB','取样方式',['不放回','放回']),menu('firstB','第一球',['红','蓝']),menu('secondB','第二球',['红','蓝'],1),slider('drawB','演示进度',0,100,57,1,'%')],[['两次红 · 不放回',dict(secondB=0,drawB=100,part=2)],['两次红 · 放回',dict(returnB=1,secondB=0,drawB=100,part=4)],['蓝后红',dict(firstB=1,secondB=0,drawB=100)]],'点两颗球选颜色 · 点记录器切换放回 · 拖球推进路径',first=1)



def hanoiBench():
 o=case('hanoiBench','汉诺塔 · 四层递归','高中',(.239,.602,1),1.047,'数列')
 part('操作台','把四枚圆盘从 A 柱移到 C 柱。每次移动最上面一枚，大盘不能压在小盘上。点一根柱或上面的盘，再点目标柱。',(2.418,-1.037,-.201),(0,0,0),navy,'wood',minor=True)
 baseFrame((0,0,-.417),7.09,2.504)
 plank((0,0,-.156),(6.991,2.421,.347),mahogany,.094)
 box((0,-1.292,-.239),(2.61,.193,.444),brass,.033,kind='gold')
 box((0,-1.391,-.239),(2.536,.069,.39),navy,.029,kind='enamel')
 for i in [-1,1]:
  for j in [-1,1]:
   screw((i*3.239,j*.988,.014),.851,Z,'gold')
   cyl((i*3.122,j*.906,-.521),.182,.134,navy,n=21,b=.019,kind='rubber')
 for ix,name in enumerate(['起点 A','过渡柱 B','终点 C']):
  x=(ix-1)*2.271
  part(name,['四个盘按大小顺序叠放。先借助 C 柱，把上面三个移到 B 柱，露出大盘。','移走最下面的大盘前，这根柱子要暂存三个较小的盘。中途也可把盘移回起点。','先接收最大盘，再把另外三个盘按从大到小的顺序叠好。'][ix],(x,0,1.877),(0,0,0),['167999','a88629','108468'][ix],'gold')
  for r,h,z,c,k in [(1.059,.052,.026,brass,'gold'),(1.025,.047,.064,'215371','enamel'),(.964,.018,.093,navy,'rubber')]:cyl((x,0,z),r,h,c,n=66,b=.008,kind=k)
  ring((x,0,.096),.998,.013,'c6e2dc',69,7,kind='porcelain')
  lathe((x,0,0),[(.101,.069),(.112,.118),(.087,.169),(.081,1.917),(.091,1.98),(.068,2.047),(0,2.063)],brass,30,kind='gold')
  for z in [1.912,1.949]:ring((x,0,z),.091,.009,nut,24,6,kind='wood')
  ring((x,0,1.814),.083,.013,silver,24,7,kind='steel')
  box((x,-1.082,.038),(.524,.248,.065),brass,.029,kind='gold')
  box((x,-1.091,.068),(.449,.233,.031),navy,.012,kind='enamel')
  # raised visible badge at foot of the rod
  disk((x,-1.081,.208),.177,.125,naval)
  ring((x,-1.145,.208),.161,.014,brass,32,6,FR,'gold')
  numeral((x,-1.151,.208),'ABC'[ix],.212,ivory)
 for i,c in enumerate(['1778b0','079576','f59d12','c93720']):
  s=.98-i*.179
  z=.293+i*.36
  part(['最大盘','三号盘','二号盘','一号小盘'][i],['最短解里，最大盘只在第 8 步从 A 移到 C。之前和之后分别是一个三层问题。','搬动三层盘，先把上面两个移到空柱，再搬第三盘，最后把两个小盘叠回去。','二层盘的最少移动次数为 3。最小盘先行一次、二号盘一次、最小盘再一次。','最小盘可放到任意空柱或大盘上。每轮搬完大盘，还需要把这枚小盘移回来。'][i],(-2.271,s*-.71,z+.133),(0,0,0),c,'enamel',minor=True)
  p=V((-2.271,0,z))
  lathe(p,[(.13,-.165),(s-.088,-.165),(s-.034,-.151),(s-.005,-.106),(s,.096),(s-.012,.127),(s-.047,.156),(s-.081,.165),(.16,.165),(.132,.14),(.13,-.165)],lambda u,v:tint(c,1+.051*sin(u*91+.71*sin(v*21))+.081*sin(u*11)),58,kind='enamel')
  for h in [-.074,.074]:ring(p+Z*h,s,.01,ivory,54,6,kind='porcelain')
  ring(p+Z*.164,s-.102,.011,'ffe190',54,6,kind='gold')
  ring(p+Z*.158,.143,.018,brass,32,6,kind='gold')
  for j in range(4-i):
   a=-pi/2+(j-(3-i)/2)*.099/s
   ball(p+V((cos(a)*s,sin(a)*s,0)),.031,ivory,12,7,kind='porcelain')
 route=[[0]*4]
 def walk(level,a,b,c):
  if level==4:return
  walk(level+1,a,c,b)
  state=route[-1][:];state[level]=c;route.append(state)
  walk(level+1,b,a,c)
 walk(0,0,1,2);o.info['routeH']=route
 fields=[slider('stepH','最短解进度',0,15,0,.1,'步')]+[dict(slider(k,title,0,top,val),hidden=True) for k,title,top,val in [('manualH','自由排列',81,81),('handH','选择柱子',3,0),('banH','操作提示',2,0),('countH','已操作',9999,0)]]
 standard(o,'汉诺塔 递归 递推数列 数学归纳 逻辑推理','按规则将 4 个圆盘从 A 柱搬到 C 柱，最少需要移动几次？','T₁ = 1，Tₙ = 2Tₙ₋₁ + 1，因此 Tₙ = 2ⁿ − 1。','15 次','8 次','16 次','上面三层最少需要 7 步让开，再移动最大盘，再用 7 步放回，共 15 步。',['先点 A 柱，再点 B 柱，尝试移动小盘。','播放最短解，在第 7 步停下查看。','对比第 7 步和最后 7 步的目标。'],fields,[['第一段结束',dict(stepH=7,part=2)],['最大盘移动',dict(stepH=7.5,part=4)],['完成',dict(stepH=15,part=3)]],'先点起点再点目标柱 · 拖底座看最短解 · 可自由摆放',first=1)


# COUNT
if __name__=='__main__':
 for f in [countingFrame, euclidTile, fractionDial, fibonacciTrace, logRule, scatterBalls, chanceDrum, hanoiBench]:
  if active(f.__name__):f()
 publish('math','NumberAndChance','count-')

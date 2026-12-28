"""Eight hand-constructed sections. Labels and moving parts share the same local coordinates."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sculpt import *
def profile(loop,rows,pig,n=128,reverse=False,texture=None):
 def row(u,v):
  return rows[round(v*(len(rows)-1))]
 def pt(u,v):return loop(tau*u,*row(u,v))
 def color(u,v):
  a=pig[round(v*(len(pig)-1))]
  return tint(a,texture(u*tau,v)) if texture else a
 grid(n,len(rows)-1,pt,color,flip=reverse)
def grain(a,v):
 return .97+.054*sin(a*21+6*v)+.047*cos(48*a+2*v)+.022*cos(8*a-25*v)
def plasmid(x,y,z,w=.285,h=.161):
 for s in (-1,1):
  def point(t):return (x+(w+s*.018*cos(16*t))*cos(t),y+(h+s*.018*cos(16*t))*sin(t),z+.038*sin(4*t)+.018*s*sin(16*t))
  pipe([point(tau*i/136) for i in range(136)],.012,'46cde4' if s==1 else '3458be',7,True)
def pearl(x,y,z,size=.04):
 bar((x,y,z),(x,y,z+size*1.44),size*.33,'ca7b28',7)
 ball((x,y,z+size*1.52),(size,size,size*1.138),'ffdb63',9,6)
def mitochondria():
 ob=Exhibit('bio','mitoCut','线粒体 · 膜与嵴','细胞','高中',(-.20,1.17,1),.989)
 def locus(a,f,h):
  x=2.66*f*cos(a);k=sin(a)*f;tw=.09*sin(3*a)+.028*sin(7*a)
  return x,(1.234+.125*sin(2.1*x)+.09*cos(4.1*x))*k+.098*x*x-.246+tw*f,.81*h+.075*x+.062*sin(4*a+.36)*f
 part('外膜','平滑的外层界面，和内膜之间留有膜间隙。先沿橙红色轮廓找一圈。',locus(4.02,1,-.24),(-.31,-.37,-.64),'cf4c1e','resin')
 rows=[(.014,-1),(.25,-.979),(.48,-.89),(.68,-.759),(.849,-.59),(.952,-.388),(.988,-.189),(1,.062),(.997,.181),(.991,.217),(.978,.237),(.961,.226),(.951,.194),(.949,.105),(.937,-.166),(.9,-.327),(.774,-.586),(.623,-.676),(.27,-.841),(.011,-.89)]
 profile(locus,rows,['873321','a4321d','be4223','d7471e','d7471e','d9461a','d64f19','e65021','ec5a1c','f7802d','ffd27c','ffb448','f18723','bb4825','aa471d','d0691d','c5481a','be4634','b53c21','ae3921'],176,False,grain)
 for j in range(7):
  coords=[locus(tau*i/176,.995-.011*j-.0044*j*j,-.062-.084*j+.026*sin(.29*i+j*.1)) for i in range(176)]
  pipe(coords,.005,'ec7c2e',5,True)
 for i in range(94):
  t=rnd(0,tau);h=rnd(-.46,.067);x,y,z=locus(t,.997-.371*h*h,h);bead((x,y,z),rnd(.012,.027),R.choice(['f58a38','f6934b','ae3219']))
 part('内膜','它包围基质，向内折叠的部分形成嵴。呼吸链和 ATP 合酶分布在内膜上。',locus(2.22,.875,.16),(-.22,.15,-.23),'cb6616','pearl')
 rows=[(.01,-.81),(.42,-.72),(.69,-.56),(.8,-.423),(.869,-.266),(.89,.065),(.884,.14),(.865,.166),(.846,.14),(.84,.05),(.82,-.14),(.676,-.46),(.42,-.63),(.01,-.73)]
 profile(locus,rows,['752625','a53723','8c301f','bc601d','d8651c','fd952c','ffc142','fff1a6','ffd567','eb8f2a','c1631d','a4561c','ab4d2c','a34235'],176,False,grain)
 part('基质','内膜包围的内部空间。丙酮酸进一步氧化等反应在这里进行。',(.06,-.35,-.01),(.06,.03,.024),'088581','wax')
 def inside(u,v):
  x,y,z=locus(tau*u,.824*(1-v*.999),-.088+.027*sin(tau*u*7+v*7)*sin(pi*v));return x,y,z
 grid(120,12,inside,lambda u,v:mix('206761','56b2aa',v**.35*.83+.069*sin(29*u+12*v)))
 for i in range(165):
  a=rnd(0,tau);f=.79*sqrt(R.random());x,y,z=locus(a,f,-.076)
  bead((x,y,z),rnd(.012,.043),R.choice(['55c5bc','92d9bf','3e969b','e3b853','4eaca6']))
 part('嵴','这些褶皱属于内膜。相同的外部体积里，褶皱能容纳更多与有氧呼吸有关的酶。',(-.718,.118,.349),(.28,.12,.49),'d65518','resin')
 tips=[]
 for i in range(10):
  s=1 if i%2==0 else -1
  x=-1.86+i*.405;f=x/2.66;lim=sqrt(.848**2-f*f)
  a=acos(f/.848)*s;bx,by,bz=locus(a,.858,-.02)
  ymid=.098*x*x-.246
  end=ymid-(by-ymid)*(.67+.17*cos(i*4))
  if i in [5,8]:end=ymid-(by-ymid)*.16
  # Flattened tubules of the inner membrane. Rounded cul-de-sac tips.
  def crest(v):
   k=(.11+.34*sin(v*2.4+.42))*lim+.066
   fx=x+.092*sin(v*4.43+i*2.1)+s*.021*v
   fy=lerp(by+(by-ymid)*.024,end,v);fz=x*.075+.055*sin(v*8+i)+k
   return fx,fy,fz
  def w(u,v):
   a=tau*u;x1,y1,z1=crest(v)
   f=.83+.17*cos(v*3.8+i)
   fac=.058+.942*sqrt(max(0,1-max(0,(v-.906)/.094)**2))
   return x1+.12*f*sgnp(cos(a),.62)*fac,y1,-.29+(z1+.29)*(.49+.51*sgnp(sin(a),.64)*fac)
  def paint(u,v):
   f=sin(u*tau)
   return mix('a53619','ffad35',.18+.72*(f+1)*.5) if f<.84 else mix('ffa93e','ffef91',(f-.84)/.16)
  grid(22,31,w,paint,flip=s<0)
  for side in (-1,1):
   stroke=[w(.25+side*.081,j*.986/23) for j in range(24)]
   pipe(stroke,.023,'ffdb6d',7)
  hot=[crest(.14+t*.152) for t in range(6)]
  tips.extend(hot)
 part('ATP 合酶','金色小颗粒是放大示意。质子经它回到基质侧时，驱动 ADP 和无机磷酸合成 ATP。',tips[39],(.52,.18,.83),'a36b06','gold')
 for q in tips:pearl(*q,rnd(.031,.044))
 part('线粒体 DNA','蓝色环线表示线粒体自身的 DNA，线粒体的多数蛋白质仍由细胞核基因编码。',(.684,-.812,.107),(.03,-.68,.58),'1075ba','resin',minor=True)
 plasmid(.59,-.833,.109,.161,.127)
 ob.study('双层膜 有氧呼吸 呼吸链 线粒体DNA','为什么线粒体内膜要向内折叠成嵴？','嵴增大内膜面积',['增加可容纳呼吸链等结构的膜面积','扩大细胞与外界接触的表面积','把线粒体分成许多个细胞核'],'嵴和内膜连续。内膜折叠让相同体积容纳更大膜面积，使更多相关酶和蛋白复合体可以分布在上面。')
 ob.export()
def chloroplast():
 ob=Exhibit('bio','chloroplastCut','叶绿体 · 类囊体与基粒','细胞','高中',(.223,.95,1),1.00)
 def locus(a,f,h):return 2.56*f*cos(a),1.447*f*sin(a)*(1+.045*cos(3*a)+.024*sin(5*a))+.061*cos(a*2)*f,.831*h-.083*f*cos(a)+f*.022*cos(6*a)
 part('外膜','叶绿体的最外层。沿剖面追踪它，可以看见内侧还有一层膜。',locus(4.56,1,-.16),(-.2,-.135,-.61),'42821b','resin')
 for j in range(2):
  f=1-.089*j
  if j:part('内膜','与外膜一起构成叶绿体的双层包膜，控制许多物质进出基质。',locus(2.68,.91,.145),(-.06,0,-.254),'509931')
  rows=[(.006,-.98),(.31,-.94),(.51,-.84),(.72,-.676),(.86,-.48),(.95,-.296),(.992,-.118),(1,.115),(.993,.174),(.978,.2),(.952,.186),(.94,.153),(.935,-.086),(.91,-.22),(.784,-.45),(.41,-.747),(.01,-.875)]
  profile(locus,[(r*f,h*f) for r,h in rows],['304829','436512','417d19','508012','5f8c1f','5c981a','6dab16','85be1f','b4da44','f4f88b','d8e759','b0c733','619114','789f22','63792e','62872a','80ad35'] if j==0 else ['485a20']*6+['668510','82ad25','c7d94a','e8ff97','c6eb61','acca3e','75a724','548116','478110','435b17','2d6d12'],147,False,grain)
 for i in range(125):
  a=rnd(0,tau);h=rnd(-.4,.06)
  piece(0,'resin')
  bead(locus(a,.999-.51*h*h,h),rnd(.01,.032),R.choice(['8dcc20','b4d72b','4e8918']))
 part('基质','由内膜包围的浅色区域。二氧化碳的固定等碳反应在这里进行。',(.33,-.931,-.06),(.02,0,.05),'518442','wax')
 grid(106,12,lambda u,v:locus(tau*u,.849*(1-v*.999),-.134),lambda u,v:mix('6f9f51','d4eaa7',min(1,v**.53+.082*sin(46*u+13*v))))
 for i in range(135):
  f=.813*sqrt(R.random());a=rnd(0,tau);x,y,z=locus(a,f,-.112)
  bead((x,y,z),rnd(.014,.037),R.choice(['ebd644','99ba6e','f8f0ad','93b466','7ca24d']))
 towers=[(-1.59,-.218,6),(-.954,.527,8),(-.52,-.614,5),(-.02,.106,7),(.62,.743,7),(.911,-.53,6),(1.608,.074,8)]
 part('基粒','一摞类囊体组成一个基粒。绿色小圆盘的膜上含有光合色素。',(-1.014,.476,.635),(-.335,.166,.404),'168649','resin')
 for i,(x,y,N) in enumerate(towers):
  for j in range(N):
   piece(3,'resin')
   d=.296+.017*sin(j*.94+i)-.012*cos(i)
   cx=x+.013*sin(j+i);cy=y+.019*cos(.86*j+i);z=-.07+.087*j-x*.04
   lathe((cx,cy,z),[(0,-.04),(d*.91,-.041),(d*.987,-.035),(d,-.007),(d,.017),(d*.945,.032),(d*.89,.036),(.012,.034)],['154637','1b5937','246826','218439','48ac32','9bdf3b','8fc92d','35842e'],36)
   if j==N-1:
    ring((cx,cy,z+.034),d*.81,.009,'69c54c',34,6)
    for k in range(13):
     a=tau*k/13
     bead((cx+.14*cos(a),cy+.14*sin(a),z+.038),.018,'a2d837')
 part('基质片层','基粒之间有伸展的膜结构，把不同基粒中的类囊体联系起来。',(-.472,.28,.275),(.03,.31,.667),'087768')
 for i,j in [(0,1),(0,2),(1,3),(2,3),(3,4),(3,5),(5,6),(4,6)]:
  a,b=towers[i],towers[j]
  for t in [.054,.23]:
   def at(u,v):
    dx=b[0]-a[0];dy=b[1]-a[1]
    return lerp(a[0],b[0],u)+dy*(.5-v)*.19,lerp(a[1],b[1],u)-dx*(.5-v)*.19,t+.05*sin(pi*u+.32)-.031*lerp(a[0],b[0],u)+v*.019
   grid(12,5,at,lambda u,v:mix('239746','a2da36',.39+.27*sin(v*12)),False,True)
   for edge in (0,1):pipe([at(j/10,edge) for j in range(11)],.016,'79c52f',6)
 part('淀粉粒','光合作用形成的部分有机物可暂时以淀粉的形式储存。',(.15,-.68,.029),(.547,-.531,.414),'bc801f')
 for x,y in [(.14,-.623),(-.254,.83),(1.375,.538),(-1.107,-.606)]:
  ball((x,y,.031),(.232,.14,.13),lambda u,v:mix('d0ba71','fcf3bb',v),24,12,rot(z=rnd(-.67,.59)))
 part('叶绿体 DNA','基质里也有少量 DNA。示意图把环状分子放大，以便与片层结构区分。',(.64,.061,.34),(.62,-.04,.7),'077ebf','pearl',minor=True)
 plasmid(.752,.071,.311,.278,.169)
 ob.study('光合作用 光反应 碳反应 基粒 片层','色素吸收光能的部位主要在哪里？','光反应发生在类囊体膜上',['类囊体膜','叶绿体外膜','淀粉粒内部'],'展开基粒后可以看到多层类囊体。膜上分布着光合色素和进行光反应的蛋白质复合体。')
 ob.export()




def leafSection():
 ob=Exhibit('bio','leafSection','叶片横切 · 组织与气孔','植物','初中',(.451,.486,1),1.01)
 span=2.62
 def curved(x):return .114*sin(x*1.64)+.041*cos(x*3.6)
 def brick(x,y,z,w,d,h,c,e=.39,lean=.056):
  ball((x,y,z+curved(x)),(w*.504,d*.504,h*.51),lambda u,v:mix(tint(c,.705),tint(c,1.154),v),12,8,rot(0,-.168*cos(x*1.64)+rnd(-lean,lean),rnd(-.09,.09)),e)
 part('表皮','透明的表皮细胞紧密排列。上方的角质层有助于减少水分散失。',(-1.87,-.521,1.079),(-.021,.08,.85),'408343','wax')
 for j in range(6):
  y=-.932+.376*j
  for i in range(12):
   x=(i-5.5)*.428
   brick(x,y,1.031,.42,.372,.228,R.choice(['82b858','77bb42','a3d65a','90c74f']))
   if not (i in (3,4,8,9) and j==0):brick(x,y,-.813,.427,.367,.24,R.choice(['94be57','8ec553','8ac24b']))
 grid(78,30,lambda u,v:((u-.5)*5.174,(v-.5)*2.25,1.193+curved((u-.5)*5.174)+.014*sin(pi*12*u)*sin(pi*6*v)),lambda u,v:mix('4ca347','abd852',.42+.27*sin(u*36+v)+.17*cos(63*v+u*11)),False)
 for i in range(3):
  pipe([(x,-1.13+i*1.13,1.193+curved(x)) for x in np.arange(-2.587,2.606,.066)],.019,'bcdb6f',5)
 part('栅栏组织','靠上表皮的一列长细胞排列紧密，含有许多叶绿体，适于接收光照。',(-.8,-1.102,.632),(-.093,0,.34),'38742a','pearl')
 for j in range(6):
  for i in range(16):
   x=(i-7.5)*.318;y=-.931+j*.37
   h=rnd(.715,.85)
   if abs(x)<.62:h=.487
   z=.918-h/2
   brick(x,y,z,.308,.362,h,R.choice(['afce52','98c04a','84c043','abcd5c','a2d465']),.59,.093)
   if not j or i in [15,0]:
    for k in range(9):
     a=k*tau/9
     u,v=(.072*cos(a),-.164) if not j else (.139 if i else -.139,.076*cos(a))
     ball((x+u,y+v,z+curved(x)+.343*h*sin(a)),(.037,.032,.067),'238438' if k%2==0 else '409522',9,5,rot(0,cos(a)*.93))
 part('海绵组织','细胞形状不规则，间隙连成气体通道，便于叶肉细胞与外界交换气体。',(1.42,-1.021,-.284),(.09,0,-.17),'498b68','wax')
 for k in range(3):
  for j in range(5):
   for i in range(12):
    x=(i-5.5)*.43+rnd(-.077,.087);y=-.893+j*.45+rnd(-.074,.07)
    if abs(x)<.696:continue
    z=-.531+.26*k+rnd(-.05,.05)+curved(x)
    ball((x,y,z),(.244,.218,.162),R.choice(['6fc056','71b85f','77b44e','86bf47','abd857']),12,8,rot(rnd(-.8,.8),rnd(-.71,.71),rnd(-.4,.4)),.81,lambda u,v,q:(q[0]*(1+.081*cos(6*pi*u)),q[1]*(1+.145*sin(6*pi*u)),q[2]*(1+.16*sin(8*pi*u))))
    if not j or i==11:
     for _ in range(4):
      a=rnd(0,tau)
      bead((x+.157*cos(a),y-.174,z+.101*sin(a)),rnd(.027,.039),'338432')
 part('木质部','在这片双子叶植物叶的维管束里，木质部靠近上表皮。导管把水和无机盐送进叶片。',(.11,-1.193,.111),(0,-.491,.126),'127aab','porcelain')
 for i,x in enumerate([-.332,-.127,.121,.349,-.248,-.046,.18]):
  z=.136 if i<4 else -.077
  a,b=(x,-1.12,z),(x,1.124,z)
  r=.107 if i in [1,2,5] else .086
  lathe((x,0,z),[(r,-1.126),(r,1.125),(.7*r,1.141),(.707*r,-1.121),(r,-1.126)],['79d9f7','3295b5','217fa5','177c9d','afedfa'],22,Y)
  ring(a,r*.93,.011,'c2f0fb',20,7,Y)
 part('韧皮部','在叶脉的下方，筛管等结构参与有机物运输。',(-.1,-1.122,-.327),(0,-.614,-.326),'a96118','pearl')
 for i in range(9):
  x=-.298+(i%5)*.15;z=-.268-.127*(i//5)
  bar((x,-1.139,z),(x,1.12,z),.072,'f0ac37' if i%2 else 'ffd55e',14)
  ring((x,-1.145,z),.061,.009,'ffeb92',15,6,Y)
 for i in range(18):
  a=tau*i/18
  bar((.549*cos(a),-1.102,-.102+.52*sin(a)),(.549*cos(a),1.076,-.102+.52*sin(a)),.09,'b6c258',12)
 part('气孔与保卫细胞','两枚保卫细胞围成气孔。气孔开闭调节气体交换和蒸腾失水。',(-1.13,-1.091,-.965),(.136,0,-.853),'007c69','resin')
 for x0 in [-1.075,1.712]:
  for side in [-1,1]:
   pts=[]
   for j in range(23):
    a=(j/22-.5)*pi
    x=x0+side*(.075+.159*cos(a));z=-.853+curved(x)-.054*cos(a)
    pts.append((x,-.944+.254*sin(a),z))
   pipe(pts,lambda v:.023+.113*sin(pi*v)**.53,'249756',14)
   for j in [2,5,9,12,15,18]:
    x,y,z=pts[j]
    bead((x,y-.05,z-.094),.041,'8acb38')
 ob.study('叶肉 表皮 叶脉 栅栏组织 海绵组织 蒸腾作用','从叶的上表皮向下观察，首先遇到的叶肉组织是什么？','典型双子叶植物叶的横切面',['栅栏组织','海绵组织','韧皮部'],'这种叶的上表皮内侧是一排排长形的栅栏组织细胞。向下才是较疏松的海绵组织。',first=1)
 ob.export()
def stemBundle():
 ob=Exhibit('bio','stemBundle','木质茎 · 年轮与运输','植物','初中',(.325,.816,1),1.02)
 def timber(theta,a,z):
  wob=.034*sin(4*theta+.14*z)+.022*sin(7*theta+.18*z)+.012*sin(12*theta)
  r=a*(1+wob)
  return r*cos(theta),r*sin(theta),z
 def shell(a,b,top,base,coat,cross,inner,rough=0):
  def wall(u,v):
   t=tau*u;z=lerp(base,top,v)
   return timber(t,b+rough*(.041*sin(48*t+sin(27*t+2*z))+.031*sin(19*t)),z)
  grid(156,8,wall,lambda u,v:tint(coat,.893+.092*sin(180*u+v)+.118*cos(370*u+8*v)+.076*v))
  grid(156,4,lambda u,v:timber(u*tau,lerp(b,a,v),top),lambda u,v:tint(cross,1-.084*v+.057*sin(87*u)))
  grid(156,1,lambda u,v:timber(u*tau,a,lerp(top,base,v)),inner)
  grid(156,1,lambda u,v:timber(u*tau,lerp(a,b,v),base),coat)
 def spiral(a,z,w,c):
  pipe([timber(tau*j/146,a,z) for j in range(146)],w,c,7,True)
 part('树皮','树皮包括形成层以外的组织。外侧粗糙的部分主要起保护作用。',timber(4.64,1.95,-.618),(-.215,-.16,-.75),'99441d','wood')
 shell(1.781,1.941,-.29,-1.26,'845135','b36e3c','563a24',1)
 for j in range(105):
  a=tau*j/105
  pts=[timber(a+.014*sin(k*.69+j*2),1.96+.036*cos(17*a),-1.226+k*.09) for k in range(11)]
  pipe(pts,(.058,.072),R.choice(['643b29','754529','925536','a86341','7c492e']),7)
 part('韧皮部','筛管运输有机物。在木本双子叶植物的茎中，韧皮部位于形成层外侧。',timber(3.88,1.731,-.037),(-.096,.031,-.379),'b1661a','wax')
 shell(1.546,1.778,.157,-1.26,'d5903f','f9c263','aa6e34')
 for j in range(100):
  a=tau*j/100
  bar(timber(a,1.765,-.34),timber(a,1.765,.149),.031,'e8b85d' if j%2 else 'ebb156',7)
  if j%3==0:bead(timber(a,1.65,.159),.039,'b87131')
 part('形成层','这一薄层的细胞分裂，向内形成新的木质部，向外形成新的韧皮部。',timber(5.64,1.526,.411),(.165,0,.037),'679636','resin')
 shell(1.456,1.557,.516,-1.246,'89a93c','d0de70','7baa3d')
 for j in range(152):
  a=tau*j/152
  bar(timber(a,1.552,.177),timber(a+.003,1.552,.505),.014,'b7cf52',7)
 spiral(1.512,.516,.023,'def196')
 part('木质部','导管负责运输水和无机盐。图中每一圈较疏和较密的木材来自同一个生长周期。',timber(2.9,1.177,1.014),(.035,.039,.422),'995722','wood')
 shell(.224,1.451,1.,-1.259,'c38440','f4cc88','ac6b42')
 for j in range(13):
  a=.298+j*.093
  spiral(a,1.003,.008 if j%2 else .017,'b8763f' if not j%2 else 'dba864')
  if j%2:continue
  for z in range(9):ball(timber(z*.736+j*.12,a+.029,1.008),(.014,.019,.012),'955526',7,4)
 for i in range(52):
  a=tau*i/52+.036
  pipe([timber(a,r,1.007) for r in (.235,.57,1,1.44)],.0049,'fff1ae',5)
  p=timber(a,1.433,.982)
  ring(p,.021,.008,'d39d54',10,5)
  bar(timber(a,1.442,.526),p,.012,'dfab5b',6)
 part('髓','中心的浅色区域由较薄壁的细胞构成，有储藏等作用。年轮位于它外面的次生木质部。',(-.091,.02,1.198),(.05,0,.846),'93692a','pearl')
 cyl((0,0,-.004),.226,2.481,'ebcc82',n=38,b=.035)
 for j in range(19):
  a=tau*j/19
  bar((.18*cos(a),.18*sin(a),1),(.18*cos(a),.18*sin(a),1.23),.023,'ffda8b',6)
 ob.study('木本植物 双子叶 运输组织 导管 筛管 茎的加粗','形成层向内分裂形成的组织是什么？','由外向内观察茎的横切面',['木质部','韧皮部','表皮'],'形成层位于木质部和韧皮部之间，向内产生木质部，向外产生韧皮部。颜色和各层高度经放大处理。',first=2)
 ob.export()



def corpuscle(q,a=1,mat=None):
 o=V(q);mat=mat or rot()
 def spot(u,v):
  y=-pi/2+v*pi;d=cos(y)
  return o+mat@V((a*d*cos(tau*u),a*d*sin(tau*u),a*sin(y)*(.195+.84*d*d)))
 grid(17,10,spot,lambda u,v:mix('aa2945','f34636',1-abs(2*v-1)))
def bubbles(start,end,c,n=6,r=.05):
 for j in range(n):
  q=lerp(V(start),V(end),j/(n-1))
  bead(q,r,c);bead(q+V((.91*r,.26*r,.1*r)),r,tint(c,.9))
def alveoli():
 ob=Exhibit('bio','alveoli','肺泡与毛细血管网','人体','初中',(.33,.4,1),1.03)
 part('肺泡管','空气沿细小的管道进入肺泡。肺泡像一簇小囊，增大了气体交换的面积。',(-.44,.021,1.6),(-.32,.14,.74),'bc6246','wax')
 path=[(-.621,.06,1.98),(-.521,.04,1.59),(-.33,.1,1.14),(-.17,.092,.86),(.22,.07,.69)]
 curve(path,.37,'d78465',30)
 for j in range(11):
  u=j/10;x=lerp(-.621,-.143,u**1.4);z=lerp(1.98,.88,u)
  ring((x,.075,z),.37,.027,'ffba93',30,7,(.4,0,-1))
 cyl(path[0],.331,.022,'a54e4b',(-.26,.03,1),28)
 for p in [[(-.22,.01,1.14),(-.802,0,1.05),(-1.197,0,.686),(-1.476,.043,.36)],[(-.18,.038,.97),(.44,.083,1.09),(1.09,.024,.866),(1.32,.1,.27)]]:
  curve(p,.253,'e48565',16)
 part('肺泡壁','图中剖开一个肺泡。其壁很薄，与毛细血管壁紧贴，缩短气体扩散距离。',(.294,-.85,.571),(.11,-.186,.18),'bc5452','pearl')
 center=V((.16,-.772,-.227));radius=.993
 sites=[(-1.67,.12,.01,.78),(-1.03,.24,.44,.65),(-1.2,.014,-.801,.72),(-.53,.275,-.347,.829),(.128,.468,-1.04,.67),(.57,.11,.404,.722),(1.41,.178,.203,.832),(1.59,.13,-.643,.755),(.94,.16,-.951,.727),(-1.448,-.682,-.314,.633)]
 for i,(x,y,z,r) in enumerate(sites):
  ball((x,y,z),(r,r*.943,r*1.03),lambda u,v:mix('d86f68','ffc196',.33+.64*v),29,18,warp=lambda u,v,q:(q[0]*(1+.054*cos(6*pi*v)),q[1],q[2]*(1+.062*cos(8*pi*u)*sin(pi*v))))
 # Cut along an oblique plane so the inside wall and surface mesh remain visible.
 plane=rot(-.34,0,-.235)
 def pos(t,b,r):
  return center+plane@V((r*sin(b)*cos(t),-r*cos(b),r*sin(b)*sin(t)))
 for j in range(2):
  grid(71,32,lambda u,v:pos(u*tau,lerp(.995,pi-.001,v),radius-.057*j),lambda u,v:mix('d96860' if j else 'e1867a','ffc7a7' if j else 'f6a986',.171+.479*(1-v)+.142*cos(32*u+17*v)*sin(28*v)),flip=j==0)
 pipe([pos(i*tau/74,.995,radius-.025) for i in range(74)],.046,'ffca94',10,True)
 for i in range(11):
  for k in range(6):
   a=(i+rnd(-.3,.3))*tau/11;b=1.21+.276*k
   bead(pos(a,b,.922),.031,'e78f75')
 part('毛细血管网','肺泡周围密布毛细血管。血液经肺泡周围时，氧含量增加、二氧化碳含量减少。',(-1.621,-.951,.251),(-.473,-.041,.129),'374f9f','resin')
 for i,(x,y,z,r) in enumerate(sites):
  shade=mix('3854ac','c52b40',unit((x+1.7)/3.18))
  def loc(s,v):
   d=r*(1.006+.026*sin(5*v+8*s))
   rotA=s+.156*sin(v*8+i+s*6)
   return (x+d*cos(rotA)*cos(v),y+d*.961*sin(rotA)*cos(v),z+d*1.015*sin(v))
  for j in range(6):
   a=tau*j/6+i*.81
   pipe([loc(a,-1.39+k*2.78/25) for k in range(26)],.0235,shade,7)
  for j in range(4):
   a=(j-1.5)*.608
   pipe([loc(k*tau/38,a+.082*sin(k*pi*8/38+i)) for k in range(38)],.019,shade,6,True)
 for j in range(16):
  a=j*tau/16;c=mix('484fb5','d0344d',cos(a)*.47+.5)
  pipe([pos(a+.088*sin(17*k/23),1.09+.97*k/23,1.01) for k in range(24)],.027,c,8)
 for j in range(4):
  for i in range(16):
   a=i*tau/16;b=1.17+.175*j
   pipe([pos(a+u*tau/16+.09*sin(17*(b-1.09)),b+.043*sin(u*pi),1.022) for u in np.arange(8)/7],.021,mix('4657b1','ca395c',.5+.46*cos(a)),7)
 part('流入的血液','蓝色示意含氧较少的血液。它经肺动脉分支进入肺泡周围的毛细血管。',(-1.289,-.402,1.269),(-.756,.06,.474),'1a74bb','resin')
 curve([(-1.04,.053,1.841),(-1.224,-.348,1.34),(-1.799,-.444,1),(-1.917,-.407,.51),(-1.81,-.537,.064)],lambda v:.168-.082*v,'225cc5',19)
 curve([(-1.06,.053,1.717),(-.735,-.351,1.051),(-.469,-.628,.522),(-.641,-.868,.242)],lambda v:.115-.072*v,'4364b9',15)
 part('流出的血液','红色示意含氧较多的血液。氧进入血液后大部分由红细胞中的血红蛋白携带。',(1.297,-.348,1.028),(.66,.114,.414),'c53c45','resin')
 curve([(-.065,-.017,1.847),(.339,-.165,1.499),(1.297,-.348,1.028),(1.679,-.594,.601),(1.974,-.576,.035)],lambda v:.162-.086*v,'ce3542',18)
 curve([(.064,-.11,1.72),(.549,-.593,.842),(.895,-.846,.441),(.944,-.964,.101)],lambda v:.109-.064*v,'d64434',16)
 part('气体交换','氧从肺泡内扩散进入血液，二氧化碳则从血液扩散进入肺泡。颗粒只表示运动方向。',(.237,-1.204,-.29),(.33,-.74,.045),'0c849d','pearl',minor=True)
 bubbles((.14,-1.09,.09),(.739,-1.465,-.536),'45bde5',6,.049)
 bubbles((-.455,-1.174,-.438),(.266,-1.03,-.26),'f9db55',6,.044)
 ob.study('气体交换 肺循环 呼吸 扩散','血液流过肺泡周围的毛细血管后，氧含量怎样变化？','气体通过薄壁扩散',['增加','减少','不变'],'通常肺泡内氧分压高于流入的血液，氧向血液扩散。动脉和静脉的名称依据流向，图中红蓝色表示含氧程度。',first=1)
 ob.export()
def synapse():
 ob=Exhibit('bio','synapticGap','突触 · 信息传递','人体','高中',(.367,.337,1),.994)
 def rim(t,a,h):
  return (a*cos(t),.801*a*sin(t)+.21,h+.091*cos(4*t)*a+.051*sin(2*t)*a)
 part('突触前膜','信号到达轴突末梢，囊泡与突触前膜融合，释放神经递质。',(-1.143,-.073,.124),(-.233,0,.468),'1478a3','resin')
 rows=[(.059,.048),(.67,.052),(1.35,.064),(1.72,.143),(1.856,.368),(1.83,.627),(1.601,.954),(1.161,1.226),(.77,1.373),(.533,1.6),(.423,2.08),(.376,2.07),(.434,1.571),(.664,1.28),(.994,1.17),(1.489,.897),(1.711,.576),(1.704,.291),(1.532,.196),(.969,.151),(.062,.149)]
 h=len(rows)-1
 def cut(u,v):
  a,z=rows[round(h*v)];return rim(lerp(-.19,pi+.32,u),a,z)
 grid(96,h,cut,lambda u,v:mix('146696','8cddeb',.57+.211*cos(23*v)+.06*sin(u*28)),False)
 for side in (0,1):
  pipe([cut(side,j/h)for j in range(h+1)],.043,'8de3eb',9)
 for i in range(56):
  t=i*pi/56;bead(rim(t,1.695,.153),.047,'4fa7c9')
 for j in range(2):
  pipe([(x,-.051+.016*k,.097+.062*j+.038*x*x+.011*cos(3*x)) for k,x in enumerate(np.linspace(-1.67,1.59,28))],.031,'3ca6c4',10)
 ball((.011,.229,.062),(1.762,.758,.121),'6acddc',42,11)
 part('突触小泡','囊泡内部贮存神经递质分子。突触小泡集中在突触前的末梢。',(-.77,-.221,.727),(-.691,-.176,.687),'ad6b18','pearl')
 for n,(x,y,z,r) in enumerate([(-1.271,.239,.514,.251),(-.747,.065,.783,.321),(-.166,.261,1.005,.214),(.299,.422,.558,.218),(.901,.118,.675,.299),(1.391,.247,.443,.17),(-.388,-.044,.341,.17),(.081,-.019,.268,.212)]):
  def sphere(u,v):
   a=tau*u;b=lerp(.789,pi,v)
   return x+r*cos(a)*sin(b),y-r*cos(b),z+r*sin(a)*sin(b)
  grid(26,12,sphere,lambda u,v:mix('da741c','ffe78c',v),flip=True)
  ring((x,y-r*.704,z),r*.702,r*.064,'ffdf75',21,7,Y)
  for i in range(11):
   a=i*2.38;d=.56*sqrt(R.random())*r
   ball((x+d*cos(a),y-rnd(.03,.526)*r,z+d*sin(a)),r*.163,R.choice(['fff383','ffd43a','f39436']),10,6)
 part('突触后膜','位于下方的膜上有受体。神经递质与相应受体结合，引起突触后细胞的反应。',(1.461,-.547,-.684),(.146,0,-.732),'7743af','resin')
 path=[(-2.032,.234,-1.39),(-1.68,.137,-1.271),(-.82,.163,-.995),(.126,.117,-1.001),(.973,.211,-1.038),(1.822,.21,-1.191),(2.23,.31,-1.368)]
 curve(path,lambda t:.346+.177*sin(pi*t),'9272bd',26,6)
 for j in range(4):
  pipe([(x,-.323,.068*x*x-.941-j*.095) for x in np.linspace(-1.769,1.773,32)],.017,'ab89d6',6)
 part('受体','受体与特定的递质相互作用。递质释放和受体分布的位置决定了典型化学突触的传递方向。',(-1.022,-.454,-.454),(-.478,-.537,-.284),'0e8089','resin')
 for k in range(6):
  x=-1.325+k*.503;z=-.511-.094*x*x;y=-.174
  for j in range(5):
   a=tau*j/5
   ball((x+.101*cos(a),y+.105*sin(a),z),(.081,.079,.207),'269a99',11,8,rot(.11*sin(a),.108*cos(a)),.69)
   ball((x+.127*cos(a),y+.121*sin(a),z+.167),.072,'5dcdba',10,6)
  ring((x,y,z-.053),.194,.031,'316f9d',16)
 part('突触间隙','黄色小球代表神经递质。它在狭窄的细胞间隙扩散，并不把两层膜直接接在一起。',(.349,-.246,-.176),(.671,-.211,.031),'a56c0b','gold')
 for i in range(24):
  xx=rnd(-.94,.98);zz=rnd(-.325,.01)
  if i<7: xx,zz=rnd(-.14,.144),rnd(-.161,.063)
  ball((xx,rnd(-.351,-.105),zz),rnd(.032,.049),'ffcc36',10,6)
 ob.study('反射弧 神经递质 兴奋 神经元','在典型化学突触中，递质从哪里释放？','电信号 → 化学信号 → 电信号',['突触前膜','突触后膜','突触间隙中的受体'],'递质贮存在突触小泡里。小泡与突触前膜融合，递质释放到间隙，再与突触后膜的相应受体结合。',first=1)
 ob.export()



def villus():
 ob=Exhibit('bio','villus','小肠绒毛 · 两条吸收通路','人体','初中',(.443,.312,1),1.007)
 def surf(a,z,d=0):
  t=(z+1.68)/3.72
  r=(1.016-.338*t)*sqrt(max(.005,1-max(0,(t-.752)/.248)**2))
  return ((r+d)*cos(a)-.491*(t-.5),(r+d)*.84*sin(a)+.09*cos(t*5),z)
 part('上皮细胞','小肠绒毛外有一层上皮细胞。吸收的物质先经过这一薄层。',surf(3.15,.408,.129),(-.26,.178,.01),'be5e38','wax')
 grid(71,41,lambda u,v:surf(lerp(-.714,3.48,u),lerp(-1.68,2.04,v)),lambda u,v:mix('e58264','e59f68',.5+.4*cos(8*v)),False)
 for j in range(18):
  z=-1.574+.199*j
  t=(z+1.68)/3.72
  n=round(17-6*t)
  for k in range(n):
   a=lerp(-.707,3.504,k/(n-1))
   x,y,h=surf(a,z,.09)
   mat=rot(z=a)
   ball((x,y,h),(.187,.128,.104),R.choice(['f09f61','f7b979','ee8764','f5b373']),12,7,mat,.589)
   if k in [0,n-1]:ball(surf(a+(-.154 if not k else .157),z,.081),(.071,.037,.059),'973f63',12,7,mat)
 part('微绒毛','上皮细胞朝向肠腔的一面有大量微绒毛，进一步增加吸收面积。',surf(.17,1.384,.358),(-.25,.31,.565),'c48623','pearl')
 for j in range(36):
  z=-1.62+.0999*j
  for i in range(23):
   a=-.762+i*.194
   if sin(a)>.437 and j%3:continue
   p=surf(a,z,.25);t=V((cos(a)*.092,sin(a)*.096,.16*max(0,z-1.16)))
   bar(p,V(p)+t,.022,'f7c070' if i%2 else 'f8d485',6)
 for i in range(40):
  a=tau*i/40
  bead((-.268+.289*cos(a),.033+.257*sin(a),1.914),.104,'f9b17a')
 part('毛细血管网','葡萄糖、氨基酸等被吸收后进入绒毛内的毛细血管，再随血液运输。',(-.473,-.34,.619),(-.701,-.211,.08),'ca3942','resin')
 for j in range(9):
  a=.099+j*tau/9
  nodes=[]
  for k in range(22):
   z=-1.983+.17*k
   s=a+.175*sin(z*6+.44*j)
   x,y,h=surf(s,z,-.163);nodes.append((x,y,z))
  pipe(nodes,.046 if j else .062,'e54e48' if j%2 else '4767c8',10)
 for j in range(7):
  z=-1.46+.463*j
  for i in range(9):
   a=i*tau/9+.1
   t=a+.175*sin(z*6+.44*i);u=a+tau/9+.175*sin(z*6+.44*(i+1))
   pts=[surf(lerp(t,u,s/10),z+.119*sin(s*.314)*cos(i*9+j*.7),-.157) for s in range(11)]
   pipe(pts,.026,'c54261' if i%2 else '6c59a6',8)
 for a in [4.05,4.85,5.67]:
  pipe([surf(a+.063*cos(v*4),v,-.15) for v in np.arange(-2.18,-.88,.09)],.072,'e03b49' if a<4.7 else '3e69be',11)
 part('中央乳糜管','多数长链脂肪酸的消化产物在上皮细胞内重新组装，以乳糜微粒的形式进入淋巴。',(.044,-.168,.399),(.668,-.279,.181),'11865f','resin')
 nodes=[(-.491*((i+1.68)/3.72-.5),0,i) for i in np.linspace(-2.22,1.53,37)]
 pipe(nodes,lambda t:.246-.099*t,'47c796',28)
 ball(nodes[-1],.145,'3cbe8c',27,13)
 for j in range(12):
  a=j*1.87;z=-1.647+j*.235
  x=-.131*z
  ring((x,0,z),.218-.072*j/12,.012,'8ce5b3',26,6,(.01,.26,1))
  bead((x+.19*cos(a),.18*sin(a),z+.04),.043,'f8f2a4')
 part('黏膜层','肠壁内表面有许多绒毛，图中将其中一根放大并剖开。',(.896,-.707,-1.824),(.03,0,-.56),'bd5654','wax')
 for k in range(3):
  cyl((.159,0,-2.065+.147*k),1.234+k*.055,.149,['b64249','ed7d6d','ed9f86'][k],n=76,b=.06)
 for j in range(83):
  a=j*tau/83
  bead((.159+1.21*cos(a),1.21*sin(a),-1.68),.073,'f4a174')
 ob.study('小肠 营养物质 吸收 淋巴 微绒毛','葡萄糖穿过小肠绒毛的上皮细胞后，主要进入哪里？','褶皱、绒毛和微绒毛共同扩大吸收面积',['毛细血管','中央乳糜管','绒毛外面的肠腔'],'小分子糖和氨基酸主要由毛细血管运走。长链脂质的消化产物被吸收后，通常先以乳糜微粒形式进入淋巴。',first=2)
 ob.export()
def ear():
 ob=Exhibit('bio','innerEar','耳的结构 · 从振动到听觉','人体','初中',(.217,.381,1),.992)
 part('耳郭','耳郭收集声波，把它们引入外耳道。模型按传声方向展开，各部分大小经过调整。',(-2.57,-.1,.614),(-.79,0,.24),'bf643c','wax')
 def shell(u,v):
  t=u*tau;r=v
  return -2.112+r*(.706*cos(t)+.148*sin(t)),.381-.408*r+.227*r*sin(t),.251+r*(1.336*sin(t)+.04*cos(2*t))
 grid(63,18,lambda u,v:shell(u,1-v*.994),lambda u,v:mix('e89b79','cc6349',v),flip=True)
 pipe([shell(i/65,1) for i in range(65)],lambda t:.11+.065*max(0,-sin(t*tau)),'eea081',16,True)
 for w in [.672,.49]:
  curve([shell((.04+j*.032),w) for j in range(19)],lambda v:.048+.046*sin(v*pi),'f9b594',13,3)
 ball((-2.157,.036,.009),(.268,.173,.38),'a84e3c',24,14)
 part('外耳道','声波经过外耳道到达鼓膜。这里用纵向剖开的管道显示传播通路。',(-1.342,-.328,-.159),(-.45,-.131,-.216),'b45927','wax')
 grid(43,21,lambda u,v:(-2.18+v*1.694,.361*cos(.567+u*5.22),.363*sin(.567+u*5.22)-.072+.069*sin(v*tau)),lambda u,v:mix('b45e48','ffc997',.49+.38*cos(7*u)),False)
 for j in [0,1]:
  t=.567+j*5.22
  pipe([(-2.18+v*1.69,.362*cos(t),.363*sin(t)-.07+.066*sin(v*tau)) for v in np.arange(22)/21],.052,'f1c291',11)
 for j in range(12):
  x=-2.078+.067*j
  bar((x,.031,.244+.05*sin(j*.23)),(x+.051,.043,.157+.05*sin(j*.23)),.01,'82402b',6)
 part('鼓膜','薄而有弹性的鼓膜在声波作用下产生相应的机械振动。',(-.526,-.183,.08),(-.05,-.261,.49),'d04638','pearl')
 axis=V((.951,-.401,.205))
 ring((-.483,0,-.073),.434,.059,'b15f49',43,9,axis)
 ball((-.47,0,-.077),(.416,.416,.082),'a4d2c9',32,15,align(axis))
 part('听小骨','锤骨、砧骨和镫骨接力传递振动，把鼓膜的振动传给内耳。',(.153,.048,.365),(.146,-.1,.824),'ae7631','pearl')
 curve([(-.478,-.11,-.118),(-.265,-.055,.188),(-.244,.04,.425),(-.096,.089,.537),(.077,.062,.458)],lambda v:.062+.068*sin(v*pi),'f2dda1',15,6)
 ball((-.077,.082,.542),(.172,.153,.161),'fff2c6',19,11)
 curve([(.089,.025,.422),(.133,.013,.546),(.317,.1,.523),(.368,.041,.263),(.6,.076,.185)],lambda v:.053+.079*sin(pi*v),'ebc67b',18,7)
 for j in (-1,1):
  curve([(.587,.064,.19),(.685,.023,.24+.098*j),(.824,.021,.245+.121*j)],.033,'f8e2a9',10)
 bar((.832,.024,.094),(.832,.024,.388),.058,'eacf86',11)
 part('半规管','三条半规管取向各异，感受头部旋转，与平衡有关，不属于听觉感受器。',(1.468,-.027,1.438),(.341,.327,.924),'07859c','resin')
 ball((1.223,.003,.194),(.429,.338,.359),'55bdc1',29,18)
 for i,(x,y,z,r,axis) in enumerate([(1.244,.094,.937,.617,(.035,-1,.13)),(1.75,.144,.738,.584,(1,.334,0)),(1.728,.101,.36,.601,(.02,.443,1))]):
  ring((x,y,z),r,.116,['4aafc5','67cee0','2798bf'][i],57,13,axis)
  ball((x,y,z-r),(.148,.126,.156),'4399bd',21,12)
 part('耳蜗','内部有感受声音刺激的毛细胞。振动在这里转化为神经信号，由听神经向中枢传递。',(1.65,-.53,-.578),(.573,-.307,-.379),'135eb3','resin')
 q=[]
 for i in range(151):
  t=i/150;ang=t*5*pi+1.893;r=.764*(1-t)+.043
  q.append((1.76+r*cos(ang),-.038-t*.521,-.551+r*sin(ang)))
 curve([(1.037,-.032,.232),(1.266,-.117,.051),q[0]],.196,'378bcb',15)
 pipe(q,lambda t:.206-.14*t,lambda u,v:mix('316cae','6edfe2',v),19)
 ball(q[-1],.066,'77cfe9',13,8)
 part('听神经','黄色纤维表示传入通路。听觉最终在大脑皮层的有关区域形成。',(2.658,.625,.142),(.873,.696,.142),'b87919','gold',minor=True)
 for i in range(12):
  a=i*tau/12
  curve([(1.331,.273,.035),(1.932,.54+.123*sin(a),-.109+.103*cos(a)),(2.453,.586+.127*sin(a),.112+.125*cos(a)),(2.888,.679+.155*sin(a),.359+.15*cos(a))],.042,'f2b93d' if i%2 else 'ffd269',8)
 ob.study('外耳 中耳 内耳 听觉 平衡 神经系统','听小骨传递的机械振动在哪里转变成听觉神经信号？','鼓膜 → 听小骨 → 内耳 → 听神经',['耳蜗内的感受器','耳郭','外耳道'],'耳蜗中的毛细胞受刺激后产生电信号，听神经把相关信息传给中枢。半规管主要感受旋转。',first=5)
 ob.export()


if __name__=='__main__':
 for fun,key in [('mitochondria','mitoCut'),('chloroplast','chloroplastCut'),('leafSection','leafSection'),('stemBundle','stemBundle'),('alveoli','alveoli'),('synapse','synapticGap'),('villus','villus'),('ear','innerEar')]:
  if fun in globals() and active(key):globals()[fun]()
 publish('bio','LivingSections')

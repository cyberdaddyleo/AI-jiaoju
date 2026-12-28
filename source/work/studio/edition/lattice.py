"""Crystal models, electron pair geometry, organic comparisons and glassware.
The numerical dimensions used for teaching are labelled as schematic ratios.
Coordinates describe the structure; atom sphere radii here are for legibility.
"""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sculpt import *
from itertools import permutations,product
chloride='38ae4d';sodium='3182dc';gold='f8aa31';cobalt='0e5ea9';teal='09868b';snow='ebf5f7';ink='162f45'
red='e23825';carbon='344252';violet='714cb3';magenta='b43268';blue='1961cd';pearl='e6edee'
def glasswork(key,title,group='微观',grade='高中',view=(.467,.537,1),fit=1.029,orbit=True):
 return Exhibit('chem',key,title,group,grade,view,fit,orbit)
def select(key,name,opts,v=0):return dict(key=key,label=name,items=opts,start=v)
def slider(key,name,mn,mx,s,u='',step=1):return dict(key=key,label=name,min=mn,max=mx,start=s,unit=u,step=step)
def atom(pt,r,col,n=28,m=18,kind='porcelain'):
 # The quiet gradient is fixed to each atom. Specular reflections are live.
 ball(pt,r,lambda u,v:mix(tint(col,.819),mix(col,'fcfeff',.122),.101+.847*sin(v*pi*.5)**1.78),n,m,kind=kind)
def join(p,q,w=.069,c='d2e4eb',n=17,k='steel'):
 bar(p,q,w,c,n,kind=k)
def bond(p,q,r=.076,a='788999',b='a7bbc7'):
 d=V(q)-V(p);m=V(p)+.5*d
 join(p,m,r,a,18,'enamel')
 join(m,q,r,b,18,'enamel')
def dashed(p,q,count=7,r=.015,col='338da8'):
 p=V(p);q=V(q)
 for i in range(count):join(p.lerp(q,(i+.17)/count),p.lerp(q,(i+.735)/count),r,col,7,'enamel')
def brace(points,color='3b91ca',r=.018):
 for i,p in enumerate(points):join(points[i-1],p,r,color,9,'enamel')
def chamber(a,colour='5c97a6'):
 nodes=[V(pt)*a for pt in product([-1,1],repeat=3)]
 for i,v in enumerate(nodes):
  for w in nodes[:i]:
   if (v-w).length<2.02*a:join(v,w,.018,colour,11,'steel')
def mark(p,d,a=.118,plus=True,col='f3fff4',th=.013):
 n=V(d);u=X if abs(n.y)>.999 else align(n)@X;v=n.cross(u)
 for vec in [u,v] if plus else [u]:
  bar(V(p)-vec*a,V(p)+vec*a,th,col,10,'porcelain')
def saltCell():
 obj=glasswork('saltCell','氯化钠晶胞 · 配位数与均摊','微观','高中',(.358,.527,1))
 L=1.365
 O=V((0,0,0))
 caps=[X,-X,Y,-Y,Z,-Z]
 part('体心 Na⁺','中心的蓝球完全属于当前晶胞。以它为参照，沿三个相互垂直的方向各向两侧找一个最近的氯离子。',(0,-.169,.161),(0,0,0),'1954ab','porcelain')
 atom(O,.293,sodium,42,26)
 mark((0,-.298,0),-Y)
 part('面心 Cl⁻','六个绿色面心离子与中心钠离子的距离相同，构成正八面体式配位。每个面心离子由两个晶胞共用。',(-L,0,0),(0,0,0),'107337','porcelain')
 for d in caps:
  p=L*d
  atom(p,.407,chloride,32,21)
  mark(p-Y*.411,-Y,.133,False)
 part('顶点 Cl⁻','8 个顶点均属于相邻 8 个晶胞，分摊给本晶胞的氯离子数为 8 × ⅛ = 1。',(L,-L,L),(0,0,0),'187836','porcelain')
 for s in product([-1,1],repeat=3):
  p=V(s)*L
  atom(p,.405,chloride)
  mark(p-Y*.408,-Y,.135,False)
 part('棱心 Na⁺','每个棱心离子由 4 个晶胞共用，12 条棱合计分摊 3 个钠离子。再加体心 1 个，共有 4 个。',(L,-L,0),(0,0,0),'135593','porcelain')
 for s in product([-1,0,1],repeat=3):
  if s.count(0)!=1:continue
  p=V(s)*L;atom(p,.288,sodium,25,17)
  mark(p-Y*.293,-Y,.097)
 part('最近邻连线','橙色连线只表示最近邻关系。氯化钠晶体中阴、阳离子依靠静电作用结合，没有独立的 NaCl 小分子。',(0,-.716,0),(0,0,0),'aa5907','gold',minor=True)
 for d in caps:
  join(O,d*L,.04,'fac745',14,'gold')
  for h in [.464,.747]:ring(d*h,.049,.013,'c26a22',18,7,d,kind='gold')
 part('晶胞边界','细边框圈出一个立方晶胞。顶点和面心合计分摊 4 个氯离子，棱心和体心合计 4 个钠离子。',(-L,-L+.484,L),(0,0,0),'3b677f','steel',minor=True)
 chamber(L)
 part('配位八面体','依次连接六个最近邻氯离子的中心，得到正八面体。八个面和六个配位离子是两个不同的计数。',(.403,-.531,.43),(0,0,0),'985927','ice',minor=True)
 for s in product([-1,1],repeat=3):
  vs=[d*L*k for d,k in zip([X,Y,Z],s)]
  geo(vs,[(0,1,2)],'efad3b',False,kind='ice')
 for i,d in enumerate(caps):
  for q in caps[:i]:
   if not q.dot(d):dashed(d*L,q*L,11,.014,'e9a72d')
 obj.study('晶胞 NaCl 离子晶体 均摊法 配位数 八面体','在图示氯化钠晶胞中，按均摊法实际含有几个 Na⁺？','Na⁺：1 + 12 × ¼ = 4　　Cl⁻：8 × ⅛ + 6 × ½ = 4',['4 个','6 个','13 个'],'蓝球表示钠离子，绿球表示氯离子。一个常规晶胞中钠离子和氯离子均为 4 个，每种离子周围都有 6 个异号最近邻。',first=0,layers=False,controls=[select('level','观察层次',['完整晶胞','最近邻','配位多面体','均摊计数']),slider('spacing','展示间距',85,145,100,'%')],presets=[['只看配位',dict(level=2,part=6)],['分摊计数',dict(level=3,part=3)]],hint='转动晶胞 · 查配位 · 点选离子看分摊',steps=['先数中心蓝球周围的等距绿球。','显示配位多面体，比较配位数、面数和顶点数。','回到完整晶胞，按各自被共用的份数计算两种离子数。'])
 obj.export()


def diamondWeb():
 obj=glasswork('diamondWeb','金刚石 · 四面体碳骨架','微观','高中',(.664,.314,1),1.026)
 # Alternating tetrahedral directions on the two interpenetrating FCC sublattices.
 u=.609
 step=[(1,1,1),(-1,1,-1),(-1,-1,1),(1,-1,-1)]
 start=(0,0,0);nodes={start:0};edges=set()
 for depth in range(3):
  for v,order in list(nodes.items()):
   if order!=depth:continue
   for a in step:
    w=tuple(k+b*(-1)**depth for k,b in zip(v,a))
    nodes.setdefault(w,depth+1)
    edges.add(tuple(sorted([v,w])))
 def center(v):return V(v)*u
 tets=[center(v)for v in step]
 part('中心碳原子','金刚石中每个内部碳原子与 4 个碳原子形成共价键。中央节点只用颜色强调，仍然是碳原子。',(0,-.208,.076),(0,0,0),'0e65ad','porcelain')
 atom(V((0,0,0)),.308,'1776b6',39,25)
 part('四个最近邻','四个最近邻碳原子位于正四面体的四个顶点。它们彼此之间并没有沿四面体的棱直接成键。',tets[2],(0,0,0),'077a87','porcelain')
 for v in tets:atom(v,.284,'128795',31,20)
 part('C—C 单键','金色短棒表示从中心向外的四根共价键。相邻两键夹角约为 109.5°，转动观察它们如何伸向空间。',tets[3]*.517,(0,0,0),'9a6310','gold')
 for v in tets:
  join((0,0,0),v,.071,'f4ac37',17,'gold')
  for a in [.318,.665]:ring(v*a,.069,.008,'ffe794',21,6,v,kind='gold')
 part('外层晶格','这种连接方式向空间反复延伸，形成三维网状结构。模型外缘被截断，未画出的键会连到更远的碳原子。',(-1.218,-1.218,0),(0,0,0),'345978','porcelain')
 for v,d in nodes.items():
  if d>=2:atom(center(v),.199 if d==2 else .171,'365573' if d==2 else '718196',19 if d==2 else 16,13 if d==2 else 10,'enamel' if d==2 else 'porcelain')
 for v,w in sorted(edges):
  d=max(nodes[v],nodes[w])
  if d>1:join(center(v),center(w),.056 if d==2 else .042,'7298a8' if d==2 else 'a9b9c9',13 if d==2 else 10,'steel' if d==2 else 'wax')
 part('辅助四面体','透明面与虚线用于显示空间方位。它们不是额外的化学键。隐藏辅助面，试着想象四面体的位置。',(-.191,-.232,-.154),(0,0,0),'226e93','ice',minor=True)
 for i,p in enumerate(tets):
  for q in tets[:i]:dashed(p,q,10,.014,'128fc7')
  geo([q for j,q in enumerate(tets)if j!=i],[(0,1,2)],'5bccea',False,kind='ice')
 obj.study('碳单质 同素异形体 共价晶体 四面体 键角 晶格','金刚石晶体内部，一个碳原子通过共价键直接连接几个碳原子？','每个内部碳原子连接 4 个最近邻　　键角约 109.5°',['4 个','3 个','6 个'],'金刚石中的碳原子采用四面体式的空间连接。最近邻构成的是用来定位的四面体，四面体的边并不都是碳碳键。',layers=False,first=1,controls=[select('shells','显示范围',['第一层邻居','加第二层','展开晶格'],2),select('frame','辅助四面体',['隐藏','显示'],0)],presets=[['局部配位',dict(shells=0,frame=1,part=2)],['骨架延伸',dict(shells=1,part=3)]],steps=['先仅保留中央与四个最近邻，显示辅助四面体。','转动模型找到真正相连的四根金色短棒。','逐层展开，比较金刚石与石墨中每个碳原子的最近邻数。'])
 obj.export()
def graphiteStack():
 obj=glasswork('graphiteStack','石墨 · 层内连接与层间滑动','微观','高中',(.405,.56,1))
 h=1.074;u=.531
 pts=[];links=set();centers=[]
 def index(v):
  for i,q in enumerate(pts):
   if (v-q).length<.002:return i
  pts.append(v);return len(pts)-1
 for i,j in product(range(-2,3),repeat=2):
  if abs(i+j)>2:continue
  c=V((u*1.5*i,u*sqrt(3)*(j+.5*i),0))
  centers.append(c)
  ids=[index(c+V((cos(k*tau/6),sin(k*tau/6),0))*u) for k in range(6)]
  for k in range(6):links.add(tuple(sorted([ids[k-1],ids[k]])))
 for i,(z,x,title,info,c,k) in enumerate([(h,0,'上层碳网','每个层内碳原子与三个最近邻相连，构成六边形铺展的网状骨架。结构内部每个位置都是碳原子。','245c70','1f648a'),(0,u,'中层碳网','把中层和上层对照。模型中有些碳原子对着相邻层的六元环中心，另一些对着碳原子。','9b6728','ad6b15'),(-h,0,'下层碳网','下层与上层在未滑动时相互对齐。不同着色只用来区分层次，三层都由同一种元素构成。','324551','305876')]):
  center=V((x-u*.5,0,z))
  part(title,info,center+pts[index(V((u,0,0)))],(0,0,(1-i)*.956),k,'enamel')
  for v in pts:atom(center+v,.132,c,14,9)
  for a,b in sorted(links):join(center+pts[a],center+pts[b],.041,mix(c,'dbeff4',.447),9,'steel')
 part('层间作用','不同碳层之间的作用比层内共价键弱得多。虚线仅标记层间对应位置，不代表层间存在同样的共价键。',(u*.5,0,h*.564),(0,0,0),'86682d','gold',minor=True)
 for v in pts:
  q=v-V((u*.5,0,0))
  if q.length<1.733 and any((q-p-V((u*.5,0,0))).length<.002 for p in pts):
   for j in [-1,1]:dashed(q+Z*.116*j,q+Z*(h-.116)*j,7,.011,'d89b44')
 part('六元环','上层标亮的六边形由六个碳原子围成。关闭其他层并俯视，可以数一数一个内部碳原子周围的邻居。',(-.131,-.461,h),(0,0,.956),'b24d0e','gold')
 center=V((-u*.5,0,h))
 vv=[center+V((cos(k*tau/6),sin(k*tau/6),0))*u for k in range(6)]
 for v in vv:ring(v,.146,.012,'fbb241',22,7,Z,kind='gold')
 for i,p in enumerate(vv):join(p,vv[i-1],.053,'e48b1d',11,'gold')
 obj.study('石墨 同素异形体 碳层 六元环 层状结构 层间作用力','为什么石墨的相邻碳层比较容易沿层面滑动？','层内共价键强，层间作用较弱',['层间相互作用较弱','层内没有共价键','相邻碳层由水隔开'],'石墨具有层状结构。同一层内的碳通过共价键连接，相邻碳层间作用相对较弱，因而容易发生层间滑移。',first=4,controls=[slider('glide','上层滑移',0,100,0,'%'),select('count','显示层数',['一层','两层','三层'],2)],layerName='层间分离',presets=[['俯视一层',dict(count=0,part=4)],['错层滑移',dict(glide=72,part=0)]],steps=['选择一层，找到金色六元环。','加回中层和下层，比较对齐和错位位置。','拖动上层滑移，比较层内结构有没有改变。'])
 obj.export()


def molecularShape():
 obj=glasswork('molecularShape','分子空间构型与键角','微观','高中',(.557,.519,1))
 part('中心原子','红色为氧、蓝色为氮、深灰色为碳。中心原子周围各电子域的排布影响分子的空间构型。',(0,-.444,.115),(0,0,0),'af3525','porcelain')
 part('外围原子','白色为氢、红色为氧。判断分子的空间构型时看原子核的相对位置，不能把孤电子对看成另一个原子。',(0,0,0),(0,0,0),'36667a','porcelain')
 part('共价键','一根短棒表示一个单键，平行的两根棒表示双键。在判断电子域数时，一处双键也只算一个电子域。',(0,0,0),(0,0,0),'295c81','steel')
 part('键角','以中心原子为顶点，取两个相邻化学键的夹角。模型中的数值为典型键角，旋转后投影角度不一定等于真实角度。',(0,0,0),(0,0,0),'a05708','gold')
 part('电子域示意','紫色瓣和一对小点示意中心原子的一对孤电子，虚线表示外围原子的相对位置。电子云没有这样的硬边界。',(0,0,0),(0,0,0),'7243a5','ice')
 var=[]
 names=['水 · H₂O','氨 · NH₃','甲烷 · CH₄','二氧化碳 · CO₂']
 for i,(name,angle,core,kind) in enumerate(zip(names,[104.5,106.7,109.47122,180],[red,blue,carbon,carbon],['V 形','三角锥形','正四面体形','直线形'])):
  obj.variant=i;length=1.434 if i!=3 else 1.57
  half=radians(angle*.5)
  if i==0:
   direct=[V((s*sin(half),0,-cos(half)))for s in [-1,1]]
   free=[V((0,.81649*s,.57735))for s in [-1,1]]
  if i in [1,2]:
   v=sqrt(max(0,(cos(2*half)+.5)/1.5));u=sqrt(1-v*v)
   direct=[V((u*sin(a),u*cos(a),-v))for a in [4*pi/3,2*pi/3,0]]
   free=[Z] if i==1 else []
   if i==2:direct.append(Z)
  if i==3:direct=[-X,X];free=[]
  locs=[V((0,-.456,.101)),direct[0]*length,direct[1]*.877]
  piece(0,'porcelain')
  atom((0,0,0),.545,core,47,29)
  piece(1,'porcelain')
  for v in direct:atom(v*length,.474 if i==3 else .359,red if i==3 else 'e6f0f3',35,24)
  piece(2,'steel')
  for v in direct:
   for s in ([-1,1]if i==3 else [0]):
    off=Z*.118*s
    bond(off,off+v*length,.063 if i==3 else .093,mix(core,ink,.162),red if i==3 else 'b8d9e3')
    ring(off+v*.714,.067 if i==3 else .097,.01,'f3f4eb',19,6,v,kind='steel')
  piece(3,'gold')
  e=-Z if i==3 else (direct[0]+direct[1]).normalized()
  def point(a,r):return r*(e*cos(a)+X*sin(a))
  pipe([point(a,.937) for a in np.linspace(-half,half,44)],.024,gold,9,kind='gold')
  for j in range(15):
   a=lerp(-half,half,j/14)
   join(point(a,.934),point(a,.801 if j==7 else .877),.009,'ec851d',7,'enamel')
  for s in [-1,1]:
   a=point(s*half,.937);b=point(s*(half-.166),.937)
   cyl((a+b)/2,.063,(b-a).length,gold,a-b,16,.004,r2=.008,kind='gold')
  locs.append(e*.921)
  piece(4,'ice')
  for d in free:
   Mat=align(d)
   def lobe(u,v):
    r=.426*sin(pi*v)**.674*(.541+.613*v)
    return Mat@V((r*cos(tau*u),r*sin(tau*u),.15+1.426*v))
   grid(32,21,lobe,'ab80f0',kind='ice')
   for s in [-1,1]:atom(d*1.158+X*s*.103,.067,'6631b1',16,10)
  if i in (1,2):
   for j,v in enumerate(direct):
    for q in direct[:j]:dashed(v*length,q*length,11,.013,'559cae')
  if i==3:
   for s in [-1,1]:dashed(X*s*1.994,X*s*2.557,4,.013,'598494')
   ring(V((0,0,0)),.643,.014,'a580c3',44,8,X,kind='enamel')
  locs.append(free[0]*1.113 if free else (direct[0]+direct[-1])*length*.5 if i==2 else -X*2.274)
  var.append(dict(pins=[THREE(p) for p in locs],angle=round(angle,1),shape=kind,lone=len(free)))
 for i,d in enumerate(obj.parts):d['pin']=var[0]['pins'][i]
 obj.study('价层电子对互斥 VSEPR 价电子 水 甲烷 氨 二氧化碳 键角 空间构型','下列分子中，中心原子有一对孤电子、分子呈三角锥形的是哪一个？','电子域排布 ≠ 只看原子位置的分子构型',['NH₃','CH₄','CO₂'],'NH₃ 的氮原子周围有三对成键电子和一对孤电子。只看四个原子核的位置，得到三角锥形。CH₄ 为正四面体形，CO₂ 为直线形。',layers=False,first=3,variants=var,controls=[select('form','分子',names),select('cloud','电子域示意',['隐藏','显示'],1)],presets=[['三角锥形 · 氨',dict(form=1)],['正四面体 · 甲烷',dict(form=2)],['直线形 · 二氧化碳',dict(form=3)]],steps=['先隐藏电子域示意，转动并比较原子核的位置。','显示紫色孤电子对，从甲烷切换到氨和水。','比较键角，再解释二氧化碳中双键的计数方式。'])
 obj.export()


def formula(p,word,h,c='f3fffa'):
 # A small raised chemical formula label. Each subscript sits on its own baseline.
 glyphs={'C':[[(.67,.861),(.54,.995),(.168,.995),(.014,.837),(.014,.173),(.182,.015),(.51,.015),(.67,.165)]],
         'O':[[(.176,.001),(.01,.176),(.01,.818),(.18,.996),(.51,.996),(.673,.837),(.673,.158),(.512,.001),(.176,.001)]],
         'H':[[(0,0),(0,1)],[(.666,0),(.666,1)],[(0,.514),(.666,.514)]],
         '3':[[(0,.871),(.156,1),(.541,1),(.67,.869),(.663,.606),(.53,.514),(.234,.514)],[(.52,.514),(.67,.375),(.67,.13),(.51,0),(.146,0),(.008,.124)]],
         '2':[[(0,.858),(.171,1),(.524,1),(.67,.871),(.67,.668),(.01,.124),(.01,0),(.69,0)]]}
 widths=[.71 if i.isdigit()else 1.061 for i in word];x=p[0]-.5*h*sum(widths)
 for ch,d in zip(word,widths):
  f=.684 if ch.isdigit() else 1
  for stroke in glyphs[ch]:pipe([(x+h*(.161+a*f),p[1],p[2]+h*(b*f-.468-(.178 if ch.isdigit()else 0)))for a,b in stroke],.053*h,c,7,kind='porcelain')
  x+=d*h
def isomerPair():
 obj=glasswork('isomerPair','乙醇与二甲醚 · 同分异构','有机','高中',(.113,.341,1),1.039)
 # Reuse the explicit hydrogen coordinates from the offline molecule set.
 data=json.loads((HERE.parent/'physical/species.json').read_text());axes=[]
 for i,name in enumerate(['ethanol','ether']):
  s=data[name];x=[-2.197,2.197][i]
  assert s['formula']=='C2H6O'
  P=[V((x,0,.374))+rot(z=(-.141 if not i else -.462))@V(row[1:])*.89 for row in s['atoms']]
  coords=[P[0],P[1],P[2]]
  if not i:
   part('乙醇的甲基','左侧模型中，甲基碳直接与另一个碳相连。转动这个甲基只改变空间取向，不会把乙醇变为二甲醚。',P[0],(0,0,0),'244e77','porcelain')
   part('亚甲基','这个碳原子连接两个氢、一个碳和一个氧。顺着骨架可读成 CH₃—CH₂—OH。',P[1],(0,0,0),'156078','porcelain')
   part('羟基 —OH','乙醇的氧直接连着一个氢，形成羟基。点选它，再对照右边二甲醚的氧连接的是哪两种原子。',P[2],(0,0,0),'b93625','porcelain')
   axes=[THREE(P[0]),THREE((P[1]-P[0]).normalized())]
   ids=[0,1,2,0,0,0,1,1,2]
  else:
   part('两个甲基','二甲醚中有两个甲基，分别接在氧的两侧。两个碳原子在这里不直接相连。',P[2],(0,0,0),'274e73','porcelain')
   part('醚键 C—O—C','二甲醚的氧连接两个碳。它没有乙醇中的氧氢键，这就是两者原子连接顺序的差别。',P[1],(0,0,0),'b24226','porcelain')
   ids=[3,4,3,3,3,3,3,3,3]
  for j,(atomrow,pos)in enumerate(zip(s['atoms'],P)):
   el=atomrow[0];piece(ids[j],'porcelain')
   atom(pos,dict(C=.391,O=.369,H=.254)[el],dict(C=carbon,O=red,H=snow)[el],32 if el!='H'else 24,21 if el!='H'else 16)
  for j,k,_ in s['bonds']:
   idx=ids[k] if j!=1 or k!=2 or not i else 4
   piece(idx,'steel'if s['atoms'][k][0]!='H'else 'wax')
   if ids[j]!=ids[k]and i:idx=4
   if j==2 and k==8 and not i:idx=2
   piece(idx,'steel')
   bond(P[j],P[k],.086,('d44b35' if s['atoms'][j][0]=='O'else '5d6d78'),('da3e28' if s['atoms'][k][0]=='O'else 'adc5cf'))
 part('相同分子式','每个分子都含 2 个碳、6 个氢和 1 个氧，分子式都是 C₂H₆O。模型下方标的是能体现连接顺序的结构简式。',(-2.159,-1.31,-1.114),(0,0,0),'186b71','enamel',minor=True)
 for i,x in enumerate([-2.197,2.197]):
  c=[teal,'2963a3'][i];L=1.898
  box((x,0,-1.18),(3.967,2.586,.482),ink,.163,kind='enamel',rounds=5)
  box((x,0,-1.201),(3.981,2.609,.111),c,.049,kind='enamel',rounds=4)
  box((x,0,-1.059),(3.777,2.467,.102),'718fa3',.041,kind='steel',rounds=4)
  box((x,-1.292,-1.164),(2.329,.131,.426),c,.06,kind='enamel',rounds=4)
  formula((x,-1.361,-1.17),['CH3CH2OH','CH3OCH3'][i],.239)
  for s in [-1,1]:
   screw((x+s*1.64,-1.311,-1.18),.716,-Y)
   screw((x+s*1.623,.895,-.929),.797,Z)
  for q in [1.263,1.422]:
   pipe([(x+q*cos(a),.51*q*sin(a),-.932)for a in np.linspace(0,tau,55,endpoint=False)],.012,gold,7,True,kind='gold')
 obj.study('有机化学 同分异构 结构简式 乙醇 二甲醚 醇 羟基 连接顺序','两个模型的分子式相同，哪一项可以直接用来区分乙醇与二甲醚？','C₂H₆O　　CH₃CH₂OH 与 CH₃OCH₃',['氧原子是否直接连氢','一个分子中的氧原子数','一个分子中的碳原子数'],'同分异构体分子式相同，结构不同。乙醇的氧连一个碳和一个氢，二甲醚的氧连两个碳。绕单键旋转不改变连接顺序。',first=2,layers=False,axis=axes,controls=[slider('twist','乙醇甲基转角',0,360,0,'°',5),select('rack','结构简式台',['隐藏','显示'],1)],presets=[['隐藏结构简式',dict(rack=0)],['转动乙醇甲基',dict(twist=60,part=0)],['对照醚键',dict(part=4)]],steps=['辨认深灰、白、红三种颜色对应的元素。','分别点选两个红色的氧，沿键找到与它相连的原子。','转动乙醇的甲基，说明转动前后分子的连接顺序是否改变。'])
 obj.export()

def benzeneRing():
 obj=glasswork('benzeneRing','苯环 · 共平面与离域 π 电子','有机','高中',(.361,.903,1))
 R=1.356;inner=[];outer=[]
 for i in range(6):
  t=tau*i/6
  d=V((cos(t),sin(t),0));inner.append(R*d);outer.append(2.448*d)
 part('六个碳原子','六个碳原子位于同一平面，构成正六边形。转动到侧面，还可以检查六个氢是否也落在这个平面内。',inner[2],(0,0,0),'245472','porcelain')
 for v in inner:atom(v,.333,carbon,32,20)
 part('六个氢原子','每一个碳还连接一个氢。6 个碳和 6 个氢构成苯分子。',outer[-1],(0,0,0),'376477','porcelain')
 for j,p in enumerate(outer):
  atom(p,.218,snow,27,17);bond(inner[j],p,.069,'5a6b7a','a3c2d8')
 part('等长碳碳键','苯环六条碳碳键等长。六边形内画一个圆，也可以提示其成键情况不同于单双键交替固定的图像。',(inner[0]+inner[-1])*.5,(0,0,0),'2b657d','steel')
 for j,p in enumerate(inner):
  q=inner[j-1];join(q,p,.106,'687989',21,'steel')
  ring((p+q)*.5,.104,.009,gold,23,6,p-q,kind='gold')
 part('离域 π 电子云','示意色带分布在环平面两侧，强调电子在多个碳原子之间离域。色带形状不代表确切的电子运动轨迹。',(R*cos(-1.798),R*sin(-1.798),.701),(0,0,0),'6b409d','ice')
 for s in [-1,1]:
  def density(u,v):
   a=u*tau;b=v*tau;r=R+(.461+.048*cos(6*a))*cos(b)
   return (r*cos(a),r*sin(a),s*(.653+.039*cos(6*a)+.286*sin(b)))
  grid(84,20,density,lambda u,v:mix('2c83c5','8e49ea',.419+.338*cos(tau*u*6))if s>0 else mix('128bbe','3bd4c9',.518+.214*cos(tau*u*6)),True,s<0,kind='ice')
 part('平行的 p 轨道','每个碳有一个与环平面垂直的 p 轨道。相邻轨道的侧向重叠有利于形成离域体系。上下两色只用于区分空间位置。',inner[4]+Z*.632,(0,0,0),'6d459e','ice',minor=True)
 for d in inner:
  for s in [-1,1]:
   grid(17,15,lambda u,v:(d.x+.368*cos(tau*u)*sin(v*pi)**.681*(.37+v),d.y+.368*sin(tau*u)*sin(v*pi)**.681*(.37+v),s*(.094+v*1.163)),'9364e9'if s>0 else '28bbb4',True,s<0,kind='ice')
 part('环平面','透明圆片是便于比较位置的辅助平面。观察苯分子中的 12 个原子是否都在这个平面上。',(1.489,1.341,0),(0,0,0),'167b88','ice',minor=True)
 cyl((0,0,0),2.482,.012,'7ec8db',n=72,b=.004,kind='ice')
 ring((0,0,0),2.481,.013,'5394a2',81,8,Z,kind='enamel')
 obj.study('芳香烃 苯环 C6H6 共平面 化学键 离域电子','关于苯分子中碳碳键的长度，下列哪项正确？','C₆H₆　　六条碳碳键等长，12 个原子共平面',['六条等长','三长三短交替固定','仅相对的两条等长'],'苯中存在离域 π 电子体系，六条碳碳键等长，不能简单看作固定的碳碳单键和双键交替。',first=3,layers=False,controls=[select('orbitals','成键示意',['只看骨架','分立 p 轨道','离域电子云'],2),select('plane','环平面',['隐藏','显示'])],presets=[['检查共面',dict(plane=1,orbitals=0,part=5)],['观察 p 轨道',dict(orbitals=1,part=4)]],steps=['先选择只看骨架，比较六条碳碳键。','打开辅助面，转至侧面判断原子位置。','切换 p 轨道与离域电子云，注意辅助颜色不表示电子的实际路径。'])
 obj.export()


def hydrationShell():
 obj=glasswork('hydrationShell','离子水合 · 水分子取向','溶液','高中',(.617,.484,1))
 part('中心离子','观察中心离子的电性。钠离子带正电，氯离子带负电。周围水分子的优先取向随之改变。',(0,-.47,0),(0,0,0),'175daf','porcelain')
 part('氧端 δ⁻','水分子中氧端带部分负电。靠近阳离子时，氧端倾向于朝向离子。δ 表示部分电荷。',(0,0,0),(0,0,0),'b82f19','porcelain')
 part('氢端 δ⁺','水分子的两个氢原子带部分正电。靠近阴离子时，水分子倾向于让氢端朝里。',(0,0,0),(0,0,0),'326282','porcelain')
 part('分子内 O—H 键','红白两球之间的短棒表示水分子内部的共价键。水分子取向改变时，分子本身没有拆成离子。',(0,0,0),(0,0,0),'3c7388','steel',minor=True)
 part('离子与水的作用','黄色虚线用来提示离子与水分子的静电作用，并非新生成的共价键。实际水合层会不断变化，图中只选六个水分子作示意。',(0,0,0),(0,0,0),'a56409','gold')
 variants=[]
 for i in [0,1]:
  obj.variant=i;piece(0)
  r=[.557,.675][i];atom((0,0,0),r,[sodium,chloride][i],42,27)
  for v in [-Y,X,Y,-X,Z,-Z]:mark(v*(r+.008),v,.147,not i,'ffffff',.022)
  dirs=[X,-X,Y,-Y,Z,-Z]
  allpos=[]
  for j,d in enumerate(dirs):
   w=align(d,[.573,-.369,1.234,1.109,1.833,.2][j])@X
   O=d*[1.507,1.91][i]
   H=[O+.661*(d*cos(radians(52.25))*(1-2*i)+s*w*sin(radians(52.25))) for s in [1,-1]]
   piece(1);atom(O,.28,red,28,19)
   for a in H:
    piece(2);atom(a,.186,snow,23,16)
    piece(3);bond(O,a,.059,'d45935','bed3db')
   piece(4)
   for q in (H if i else [O]):
    k=(q-d*r).normalized()
    dashed(d*r+k*.031,q-k*(.183 if i else .281),5,.019,gold)
   allpos.append([O,H[0],O.lerp(H[1],.54),d*.941])
  pins=[THREE((0,-r,0)),THREE(allpos[1][0]),THREE(allpos[4][1]),THREE(allpos[0][2]),THREE(allpos[5][3])]
  variants.append(dict(pins=pins))
 for i,d in enumerate(obj.parts):d['pin']=variants[0]['pins'][i]
 obj.study('水溶液 离子与水 水合作用 分子极性 电荷 偶极','钠离子附近的水分子更倾向以哪一端朝向 Na⁺？','Na⁺ 吸引氧端 δ⁻　　Cl⁻ 吸引氢端 δ⁺',['氧端','氢端','与离子电性无关'],'水分子是极性分子。离子与水分子之间存在静电作用，氧端带部分负电，因此更倾向朝向钠离子。',layers=False,first=1,variants=variants,controls=[select('ion','中心离子',['钠离子 Na⁺','氯离子 Cl⁻']),select('lines','作用虚线',['隐藏','显示'],1)],presets=[['阴离子周围',dict(ion=1,part=2)],['隐藏提示',dict(lines=0,part=0)]],steps=['观察钠离子，找出每个红色氧球相对于白色氢球的位置。','换成氯离子，说明优先取向如何改变。','分辨黄色虚线和水分子内部短棒的含义，避免把水合误读成断键。'])
 obj.export()


def distillation():
 obj=glasswork('distillation','蒸馏 · 从盐水中分离水','溶液','初中',(.249,.333,1),1.025,False)
 from machines import bench,digits,ivory,navy,alloy,brass
 x0=-2.143;z0=-.135;R=.839;x1=2.417
 def path(x):return V((x,0,1.216-.239*(x-x0)))
 a=path(-1.219);b=path(1.616);D=b-a;axis=D.normalized();normal=V((-axis.z,0,axis.x))
 def rim(p,w,r=.021,mat='78b7cc',axis=Z):
  ring(p,w,r,mat,44,7,axis,kind='porcelain')
 def support(x,y,z,width=.187):
  cyl((x,y,-1.58),width+.021,.124,navy,n=26,b=.011,kind='enamel')
  bar((x,y,-1.573),(x,y,z+.297),.056,'a1b5c2',15,'steel')
  for h in [-1.452,z]:
   cyl((x,y,h),.117,.142,navy,n=16,b=.017,kind='enamel')
   screw((x,y-.118,h),.736,-Y)
 # Whole rig kept open at the receiving end. For visual explanation only.
 part('蒸馏烧瓶','左侧烧瓶内是盐水。水汽化后可以沿支管进入冷凝管，盐在这一变化中大部分留在原液中。',(x0-.537,-.461,.283),(0,0,0),'16698a','ice')
 angles=np.linspace(-pi/2,acos(.273/.884),51)
 wall=[(.884*cos(q),.884*sin(q))for q in angles]
 wall+=[(.257,.862),(.25,.911),(.25,1.648),(.281,1.71),(.281,1.729)]
 lathe((x0,0,z0),wall,'c4e5ed',70,Z,kind='ice')
 rim((x0,0,z0+1.724),.278,.029)
 for i in range(9):
  z=-.276+.089*i
  w=sqrt(.886**2-(z-z0)**2)
  pipe([(x0+w*cos(a),w*sin(a),z) for a in np.linspace(-2.06,-1.897+.167*(i%4==0),10)],.012,'ebffff',6,kind='porcelain')
 for sign in [-1,1]:
  phi=-pi*.5+sign*1.033
  brush([(x0+.883*cos(q)*cos(phi),.883*cos(q)*sin(phi),z0+.883*sin(q))for q in np.linspace(-.457,1.04,19)],.0195,'d1f3fa',7,'porcelain')
 cyl((x0,0,1.599),.28,.22,ink,n=30,b=.021,r2=.316,kind='rubber')
 for z in [1.549,1.618,1.689]:rim((x0,0,z),.301,.009,'627486')
 part('盐水','蓝色只作识别标记。随着蒸馏进行，烧瓶内的液体逐渐减少，剩余溶液中盐的质量分数上升。',(x0+.241,-.52,-.467),(0,0,0),'0965a8','resin')
 liquid=[(R*cos(q),R*sin(q))for q in np.linspace(-pi/2,.148,29)]
 liquid +=[(liquid[-1][0]-.018,liquid[-1][1]-.008),(0,liquid[-1][1]-.008)]
 lathe((x0,0,z0),liquid,['1a559c' if i<5 else '1477c3'if i<22 else '269dd3'if i<29 else '44b8e1'for i in range(len(liquid))],61,Z,kind='resin')
 for i in range(43):
  phi=rnd(0,tau);d=rnd(.05,.68)
  x=d*cos(phi);y=d*sin(phi);z=rnd(-.511,.086)
  if x*x+y*y+z*z<.615:
   ball((x0+x,y,z0+z),rnd(.013,.048),'a2dfec',11,7,kind='wax')
 part('温度计','红色液柱用于标出温度计。它感受的是支管口附近的蒸气温度，图中未作温度标定。',(x0,-.056,1.956),(0,0,0),'a83b26','porcelain',minor=True)
 cyl((x0,0,1.715),.067,1.407,'adcbd1',n=27,b=.021,kind='ice')
 cyl((x0,0,1.706),.026,1.226,'db3e28',n=22,b=.011,kind='enamel')
 ball((x0,0,1.086),(.049,.049,.089),red,23,13,kind='enamel')
 for j in range(19):box((x0-.034,-.069,1.761+j*.033),(.066 if j%5==0 else .031,.01,.01),ink,0,kind='print')
 rim((x0,0,2.348),.068,.009,'1687b8')
 part('蒸气通道','水蒸气沿内部玻璃通道移动。金色小点只用来表示流动方向，实际水蒸气无色。',path(-1.584),(0,0,0),'a45a0c','ice')
 p0=path(x0+.188);p1=path(2.145)
 join(p0,p1,.117,'a0d8eb',34,'ice')
 for p in [p0,a-axis*.062,b+axis*.062]:
  rim(p,.126,.014,'8ed1dc',axis)
 # Tapered outlet adaptor remains clear of the receiver.
 curve([p1-axis*.081,p1,(x1-.041,0,.114),(x1,0,-.041),(x1,0,-.247)],lambda u:.118-.046*u,'aadde7',24,6,kind='ice')
 rim((x1,0,-.248),.074,.008,'76b2c5')
 for side in [-1,1]:
  join(p0+normal*.098*side,p1+normal*.098*side,.009,'abdeee',7,'porcelain')
 ball(tuple(p0+axis*.136),.066,'ffb12b',14,9,kind='gold')
 part('冷凝管','内管中的蒸气向外传热并凝结成水，外套管中的冷却水带走热量。两种液体没有直接混合。',a+D*.491-Y*.319,(0,0,0),'046593','ice')
 profile=[(.128,-.066),(.181,-.043),(.276,.056),(.319,.127),(.319,D.length-.128),(.288,D.length-.063),(.196,D.length+.034),(.129,D.length+.053)]
 lathe(a,profile,'77cce3',49,axis,kind='ice')
 for p in [a+axis*.192,b-axis*.178]:
  for q in [-1,1]:rim(p+axis*.037*q,.323,.019,'72adbd',axis)
  rim(p,.317,.056,navy,axis)
 for j in [-1,1]:
  delta=normal*.286*j-Y*.138
  join(a+delta+axis*.093,b+delta-axis*.099,.011,'abebf3',8,'porcelain')
 part('冷却水夹套','冷却水从套管低端流入、高端流出，使夹套内尽量充满水。蓝色箭头代表冷却水方向。',b-axis*.372-normal*.541,(0,0,0),'097589','ice',minor=True)
 for j in [-1,1]:
  p=(a+axis*.401 if j>0 else b-axis*.448);u=normal*j
  join(p+u*.267,p+u*.623,.084,'85cfde',22,'ice')
  rim(p+u*.516,.093,.012,'3c7f96',u)
  pts=[p+u*.513,p+u*.821,p+u*.946+Y*.183,p+u*.996+Y*.587,p+u*.961+Y*1.176]
  curve(pts,.068,'188dbe' if j<0 else '3eb1bc',14,6,kind='enamel')
  for o in [.542,.667]:rim(p+u*o,.078,.018,alloy,u)
 for j in range(3):
  p=b-axis*(.713+j*.596)-Y*.311+normal*.163
  bar(p,p-axis*.287,.014,'00719d',10,'enamel')
  cyl(p-axis*.304,.054,.111,'0078ad',-axis,18,.002,r2=.003,kind='enamel')
 part('接收瓶','冷凝得到的液态水汇入右侧容器。模型假设原溶液只有水与不挥发的盐，不表示实际产品的纯度。',(x1+.498,-.296,-1.253),(0,0,0),'137787','ice')
 neck=[(.004,-1.67),(.583,-1.67),(.654,-1.646),(.679,-1.588),(.665,-1.476),(.291,-.668),(.235,-.615),(.235,-.323),(.279,-.309),(.283,-.261)]
 lathe((x1,0,0),neck,'bcdeef',52,Z,kind='ice')
 for z,w in [(-1.642,.637),(-.297,.278),(-.274,.279)]:rim((x1,0,z),w,.016,'639db5')
 for j in range(7):
  z=-1.53+j*.099;r=.691-.458*(z+1.54)
  pipe([(x1+r*cos(a),r*sin(a),z)for a in np.linspace(-1.972,-1.736+.234*(j%3==0),11)],.011,'266882',6,kind='enamel')
 for i in [-1,1]:
  brush([(x1+r*.846*i,-r*.539,z)for r,z in neck[2:8]],.017,'d3f8fb',6,'porcelain')
 part('馏出液','接收瓶中的浅蓝色液体表示凝结后的水。停止演示时仍有盐水留在烧瓶中。',(x1-.253,-.259,-1.39),(0,0,0),'107ea4','resin',minor=True)
 lathe((x1,0,0),[(0,-1.619),(.558,-1.619),(.61,-1.571),(.62,-1.531),(.42,-1.126),(.383,-1.112),(0,-1.112)],['1883a8','128cbd','289fbf','28abc7','44c0d7','68ddee','9be6ec'],54,Z,kind='resin')
 ball((x1,0,-.316),(.043,.043,.088),'329ddd',17,11,kind='pearl')
 part('加热与支撑','外部热源提供汽化所需的能量。此处展示的是变化过程和相对位置，装置没有按真实尺寸绘制。',(x0,-.741,-1.388),(0,0,0),'455f83','steel',minor=True)
 bench(7.336,2.481,-1.956)
 for x,y,h,w in [(-3.217,.236,1.055,.125),(.673,.548,.456,.155)]:
  support(x,y,h,w)
 box((x0,0,-1.454),(1.91,1.677,.424),navy,.11,kind='enamel',rounds=4)
 box((x0,0,-1.281),(1.922,1.687,.086),'bacbcf',.036,kind='steel',rounds=4)
 cyl((x0,0,-1.123),.706,.213,ink,n=42,b=.041,kind='rubber')
 lathe((x0,0,0),[(.471,-1.097),(.802,-1.016),(.959,-.757),(.969,-.587),(.948,-.557),(.816,-.552),(.79,-.622),(.554,-.949),(.297,-.995)],ivory,49,Z,kind='porcelain')
 rim((x0,0,-.553),.846,.039,'e97e32')
 for q in [-1,1]:
  cyl((x0+q*.647,-.862,-1.46),.122,.106,alloy,-Y,27,.017,kind='steel')
  rim((x0+q*.647,-.919,-1.46),.066,.016,navy,Y)
 box((x0,-.842,-1.478),(.726,.042,.173),'113948',.017,kind='rubber')
 for j in range(6):box((x0-.236+.094*j,-.871,-1.477),(.049,.019,.079),'f79a3d' if j<4 else '455e68',.004,kind='enamel')
 # Support from behind the water jacket.
 join((-3.226,.243,1.04),(x0,.243,1.04),.065,alloy,14)
 rim((x0,0,.941),.277,.043,'3f5d74')
 q=path(.673)
 join((.673,.572,.452),q+Y*.321,.069,alloy,14)
 rim(q,.331,.036,'506474',axis)
 screw(q+V((0,-.322,.129)),.701,-Y)
 obj.study('分离 净化 蒸馏 蒸发 凝结 液化 沸点差 海水淡化','本模型把盐水中的水分离出来，水先后发生了哪两种物态变化？','液态水 → 水蒸气 → 液态水',['汽化、液化','液化、汽化','升华、凝华'],'在这一理想模型中，水汽化后进入内管，冷却液化为馏出液。盐大部分仍留在左侧容器中。虚拟装置仅用于原理演示。',layers=False,first=4,controls=[slider('progress','演示进度',0,100,58,'%')],presets=[['观察装置',dict(progress=0,part=0)],['蒸气进入冷凝管',dict(progress=27,part=3)],['观察馏出液',dict(progress=98,part=7)]],steps=['分别找到盐水、玻璃内管和冷却水夹套。','播放演示，分辨金色点与蓝色箭头表示什么。','比较左右容器中液量的变化，解释盐主要留在哪里。'])
 obj.export()

# IV DRIVER
if __name__=='__main__':
 for fn in [saltCell,diamondWeb,graphiteStack,molecularShape,isomerPair,benzeneRing,hydrationShell,distillation]:
  if active(fn.__name__):fn()
 publish('chem','MolecularStudies')
# IV END

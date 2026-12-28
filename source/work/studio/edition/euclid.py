"""Mathematical exhibition specimens. Editable rest geometry and joint annotations.
All numbers used for worked answers are derived from the same ratios as the solids.
Run this file from Blender. The interactive transformations live in optics.js.
"""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sculpt import *
jade='119588';arctic='75c5ec';sea='089ac2';denim='206fbb';lemon='ffc347';peach='f47827';ruby='d93929';ivory='f4f5ef';onyx='1a405c';bronze='cd8932';brass='e6a339'
def museum(key,name,grade='高中',kind='几何',view=(.496,.652,1),fit=1.028,orbit=True):return Exhibit('math',key,name,kind,grade,view,fit,orbit)
def slider(key,name,a,b,v,s=1,u=''):return dict(key=key,label=name,min=a,max=b,start=v,step=s,unit=u)
def menu(key,name,options,v=0):return dict(key=key,label=name,start=v,items=options)
def link(p,q,r=.034,c=denim,cap='gold',kind='enamel'):
 p=V(p);q=V(q);d=q-p
 bar(p,q,r,c,15,kind)
 if cap:
  for u in [.069,.931]:
   cyl(p.lerp(q,u),r*1.31,min(.077,r*1.304),brass,d,16,.008,kind=cap)
def hub(p,r=.08,c=brass,k='gold'):
 ball(p,r,c,18,11,kind=k)
def dash(p,q,count=13,r=.012,c=onyx):
 p=V(p);q=V(q)
 for i in range(count):bar(p.lerp(q,(i+.09)/count),p.lerp(q,(i+.69)/count),r,c,8,'enamel')
def edge_loop(vertices,r,col,cap=None,k='enamel'):
 for i,p in enumerate(vertices):
  link(p,vertices[(i+1)%len(vertices)],r,col,cap,k)
def face(points,tone,kind='ice'):
 geo(points,[tuple(range(len(points)))],tone,False,kind=kind)
def cube_frame(r,w=.036,rod=denim,gold=True):
 corners=[V(t)*r for t in itertools.product([-1,1],repeat=3)]
 for i,p in enumerate(corners):
  hub(p,w*2.23,brass if gold else rod,'gold' if gold else 'enamel')
  for q in corners[:i]:
   if (p-q).length<2.004*r:link(p,q,w,rod,'gold' if gold else None)
def cubeSlice():
 obj=museum('cubeSlice','正方体截面 · 从三角形到六边形',kind='空间向量',view=(.545,.637,1),fit=1.016)
 a=1.511
 part('正方体框架','正方体有 6 个面、12 条棱。沿一个固定方向移动截平面，观察它与哪些棱相交。',(a,-a,.844),(0,0,0),'1f6687','enamel')
 cube_frame(a,.042,'196aa5')
 for i in [-1,1]:
  for v in range(3):
   size=[a*2-.034]*3;size[v]=.015;p=[0,0,0];p[v]=i*(a-.009)
   box(p,size,'73c5d6',.004,kind='ice')
 part('体对角线','截平面始终垂直于这条体对角线。滑动百分数从一个顶点算起，50% 对应正方体中心。',(.948,.948,-.948),(0,0,0),'8e430a','gold')
 dash((a,a,-a),(-a,-a,a),21,.019,'69421f')
 for p in [-1,1]:
  for j in [1/3,2/3]:hub((a*p*j,a*p*j,-a*p*j),.046,brass)
 corners=[(-1,0,-1),(0,-1,-1),(1,-1,0),(1,0,1),(0,1,1),(-1,1,0)]
 # Points are written below in plane-aligned coordinates. n = (-1,-1,+1).
 corners=[(a*x,a*y,a*z)for x,y,z in corners]
 part('截面','截平面通过正方体中心且垂直于体对角线时，六个交点都是棱的中点，截面为正六边形。',(.019,-.751,-.732),(0,0,0),'ac590d','resin')
 normal=V((-1,-1,1)).normalized()
 for sign in [-1,1]:face([V(p)+sign*.016*normal for p in corners],['ef8a2b','ffbc35'][sign>0],'resin')
 for j,p in enumerate(corners):
  u=V(p);v=V(corners[(j+1)%6]);o=.016*normal
  face([u-o,v-o,v+o,u+o],peach,'enamel')
 edge_loop(corners,.033,'e26518')
 part('棱上交点','将平面移到靠近顶点的位置，交点会从 6 个变成 3 个。重合的交点只算一次。',corners[1],(0,0,0),'b74518','enamel')
 for point in corners:
  hub(point,.092,'cb4523','enamel')
  hub(V(point)+normal*.057,.047,'ffdf81','gold')
 part('截面中心','截平面和体对角线的交点。旋转到大致沿体对角线观察的方向，再判断截面各边是否相等。',(0,0,0),(0,0,0),'106f74','gold',minor=True)
 hub((0,0,0),.084,'167274','enamel')
 ring((0,0,0),.176,.017,ivory,32,7,normal,kind='porcelain')
 obj.study('立体几何 截面 对角线 三角形 正六边形 棱 中点','过正方体中心且垂直于一条体对角线的截面是什么图形？','截平面 ⟂ 体对角线　　过中心时交于六条棱的中点',['正六边形','正方形','正八边形'],'过中心时，截面依次连接六条棱的中点，得到等边且等角的正六边形。沿体对角线移近顶点后，截面可变成等边三角形。',first=2,layers=False,controls=[slider('cut','截面位置',5,95,50,1,'%'),menu('shell','表面',['仅框架','透明面'],1)],presets=[['靠近顶点',dict(cut=19,part=3)],['非正六边形',dict(cut=41,part=2)],['另一侧顶点',dict(cut=80,part=3)]],steps=['选靠近顶点，数出截面与棱的交点。','缓慢移向中心，看三条短边如何从顶点展开。','转到沿体对角线的方向，比较 41% 与 50% 处的截面。'])
 obj.export()


def sphereSection():
 obj=museum('sphereSection','球的截面 · 半径与距离',view=(.425,.471,1),fit=1.027)
 R=2.037
 part('球面','透明球面到球心的距离都为 R。球心和截面圆心一般不重合。',(-1.427,.613,1.306),(0,0,0),'146789','ice')
 ball((0,0,0),R,'8ad3e9',86,52,kind='ice')
 for a in [0,pi/2]:
  ring((0,0,0),R,.024 if not a else .015,'327ba1',80,7,(-sin(a),cos(a),0),kind='enamel')
 ring((0,0,0),R,.026,'25738f',85,7,Z,kind='enamel')
 for s in [-1,1]:
  hub((0,0,R*s),.072,brass)
  for alt in [.82,1.327,1.741]:
   r=sqrt(R**2-alt**2)
   for j in range(15):
    pipe([(r*cos(q),r*sin(q),alt*s) for q in np.linspace(tau*j/15,tau*(j+.51)/15,7)],.009,'3783a5',5,kind='enamel')
 for j in range(72):
  a=tau*j/72
  link((R*cos(a),0,R*sin(a)),((R-.069)*cos(a),0,(R-.069)*sin(a)),.011,brass,None,'gold')
 part('截面圆','过球心的截面最大，是大圆。使截平面靠近球面，观察圆的半径如何缩短。',(-1.031,-1.283,0),(0,0,0),'b96216','resin')
 cyl((0,0,0),R,.022,'ffb44e',n=85,b=.004,kind='ice')
 ring((0,0,0),R,.036,'fa8125',83,9,Z,kind='enamel')
 for i in range(12):
  a=tau*i/12
  link(((R-.091)*cos(a),(R-.091)*sin(a),.013),(R*cos(a),R*sin(a),.013),.015,lemon,None,'gold')
 part('球心距 d','从球心向截面作垂线，垂足是截面圆心。红色线段的长度就是球心到截面的距离。',(0,0,R*.5),(0,0,0),'b33723','enamel')
 bar((0,0,0),(0,0,R),.033,ruby,15,'enamel')
 part('截面半径 r','从截面圆心到截面圆周上一点，绿色线段与球心距垂直。两者构成直角三角形的两条直角边。',(.885,0,0),(0,0,0),'007f69','enamel')
 bar((0,0,.027),(R,0,.027),.039,jade,16,'enamel')
 part('球半径 R','斜边连接球心与截面圆周上一点，长度始终为 5 cm。这个直角三角形满足勾股定理。',(1.278,0,0),(0,0,0),'164fb1','enamel')
 bar((0,0,0),(R,0,0),.041,'195bc1',16,'enamel')
 hub((R,0,0),.087,lemon)
 hub((0,0,0),.088,onyx,'enamel')
 part('垂足','球心在截平面上的正投影就是这个截面圆的圆心。图中的小折角表示直角。',(0,-.057,0),(0,0,0),'167469','porcelain',minor=True)
 hub((0,0,0),.072,ivory,'porcelain')
 pipe([(0,-.05,-.173),(.173,-.05,-.173),(.173,-.05,0)],.014,onyx,8,kind='rubber')
 obj.study('球的性质 截面圆 勾股定理 球心距 半径','球半径为 5 cm，球心与截面圆心相距 3 cm 时，截面圆半径是多少？','R² = d² + r²　　S截 = πr²',['4 cm','2 cm','√34 cm'],'球心距、截面半径和球半径组成直角三角形。r² = 5² − 3² = 16，截面圆半径为 4 cm。',layers=False,first=3,controls=[slider('alt','球心距 d',0,4.9,3,.1,'cm'),menu('skin','球面',['轮廓','玻璃球面'],1)],presets=[['过球心',dict(alt=0,part=1)],['靠近球面',dict(alt=4.8)],['3、4、5 三角形',dict(alt=4,part=4)]],steps=['拖动球心距，观察截面圆大小和表示球半径的蓝线。','从侧面找出直角，再沿竖直方向看截面圆。','将球心距设为零，判断截面面积是否达到最大。'])
 obj.export()


def cylinderNet():
 obj=museum('cylinderNet','圆柱展开 · 从曲面到矩形','初中',view=(.371,.531,1),fit=1.042)
 R=1.386;H=R*5/6;limit=pi-.00093
 def pt(a,z,d=0):return ((R+d)*sin(a),-(R+d)*cos(a),z)
 for s in [1,-1]:
  name='上底面' if s>0 else '下底面'
  part(name,'两个底面都是半径 3 cm 的圆。展开时绕边缘的连接点转动，面积保持不变。',(0,0,s*(H+.03)),(0,0,0),'ae6416','enamel')
  cyl((0,0,s*H),R,.056,'ffbb35' if s>0 else 'f4a630',n=76,b=.018,kind='enamel')
  ring((0,0,s*H),R,.033,'cd6b0e',84,8,Z,kind='gold')
  for face in [1,-1]:
   z=s*H+.03*face
   ring((0,0,z),R-.099,.012,'fff0b3',72,6,Z,kind='porcelain')
   bar((0,0,z),(R,0,z),.024,'b3490d',9,'enamel')
   hub((0,0,z),.057,'b44812','enamel')
   for i in range(30):
    a=i*tau/30
    bar(pt(a,z,-.06),pt(a,z,-.127 if i%5 else -.189),.009,ivory,6,'porcelain')
 part('侧面','展开后侧面变成一个矩形。它的长等于底面周长 2πr，宽等于圆柱的高 h。',pt(-.693,.539),(0,0,0),'185d9b','enamel')
 for front,d in [(True,.002),(False,-.031)]:
  def pigment(u,v):
   c=mix('0574bf','14b3c8',.269+.619*v)
   return mix(c,'ffffff',.027*cos(u*18*pi)+(.182 if not front else .118))
  grid(127,12,lambda u,v:pt(limit*(2*u-1),lerp(-H,H,v),d),pigment,False,not front,kind='enamel')
 for s in [-1,1]:
  grid(125,1,lambda u,v:pt(limit*(2*u-1),s*H,-.031+.033*v),denim,False,kind='enamel')
  grid(1,6,lambda u,v:pt(limit*s,lerp(-H,H,v),-.031+.033*u),denim,False)
 for a in np.linspace(-pi*.91666,pi*.91666,23):
  for d in [.007,-.034]:bar(pt(a,-H,d),pt(a,H,d),.008,'5fc1dd',6,'enamel')
 for z in np.linspace(-H,H,6):
  for d in [.007,-.034]:
   pipe([pt(a,z,d)for a in np.linspace(-limit,limit,85)],.009,'81d5e6',6,kind='enamel')
 part('底面周长','沿着金色边线从一端走到另一端，正好绕底面一周。完全摊开时这条边是矩形的长。',pt(-.961,H,.02),(0,0,0),'ac590b','gold')
 for s in [-1,1]:
  pipe([pt(a,s*H,.018)for a in np.linspace(-limit,limit,128)],.031,'fbbe4f',8,kind='gold')
  for j in range(31):
   a=lerp(-limit+.022,limit-.022,j/30)
   bar(pt(a,s*(H-.092),.031),pt(a,s*H,.03),.014,'ffe8ab',6,'enamel')
 part('高 h','圆柱上下两个底面之间的垂直距离就是高。无论怎样摊开侧面，这根竖直线段的长度都不变。',pt(.782,-.264,.034),(0,0,0),'936009','enamel')
 for a in [.782]:
  link(pt(a,-H,.039),pt(a,H,.039),.038,lemon)
  for s in [-1,1]:hub(pt(a,s*H,.039),.056,ivory,'porcelain')
 part('侧面接缝','从背面沿红线剪开，原先相邻的两条边就变成展开图矩形的左边和右边。',pt(limit-.041,.214,.026),(0,0,0),'a9361a','enamel',minor=True)
 for s in [-1,1]:
  link(pt(s*(limit-.028),-H,.016),pt(s*(limit-.028),H,.016),.024,ruby,None)
  for i in range(6):bar(pt(s*(limit-.028),-H+i*H/3+.019,.031),pt(s*(limit-.028),-H+i*H/3+.142,.031),.017,'fff0c9',7,'porcelain')
 obj.study('圆柱 底面积 侧面积 表面积 展开图 弧长','底面半径为 3 cm、高为 5 cm 的圆柱，侧面展开后的面积是多少？','S侧 = 2πrh　　S表 = 2πr² + 2πrh',['30π cm²','15π cm²','48π cm²'],'圆柱的侧面展开为长 6π cm、宽 5 cm 的矩形，侧面积是 30π cm²。两个底面合起来是 18π cm²。',first=2,layers=False,controls=[slider('unroll','展开进度',0,100,13,1,'%'),slider('height','高 h',3,8,5,1,'cm')],presets=[['完整圆柱',dict(unroll=0)],['完全展开',dict(unroll=100,part=3)]],steps=['观察金色边线和红色接缝，找到两个圆形底面。','拖动展开进度，沿母线展开侧面，比较金色边线的长度。','改变圆柱的高，说明侧面积和底面积各有什么变化。'])
 obj.export()


def pyramidDivide():
 obj=museum('pyramidDivide','正方体三等分 · 棱锥体积',kind='空间向量',view=(.775,.669,1))
 a=1.224;tip=V((a,-a,a))
 set1=[('蓝锥','左侧',(-1,0,0),denim,'134796'),('橙锥','背面',(0,1,0),peach,'b13c08'),('绿锥','底部',(0,0,-1),jade,'087866')]
 for i,(title,side,axis,c,pig) in enumerate(set1):
  normal=V(axis);center=a*normal
  basis=align(normal);u=basis@X;v=basis@Y
  quad=[center+a*u*s+a*v*t for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  faceCenter=center+(-normal)*.58*a+tip*.204
  # Shrink the bevel towards the centre of each solid; the mathematical
  # interface still passes through all four base vertices and one common apex.
  middle=(center*3+tip)/4
  def inset(p):return V(p).lerp(middle,.009)
  part(title+' · '+side,'把正方体的'+side+'正方形作为底面，与公共顶点相连。它和另两个四棱锥全等，垂直高度都等于正方体的棱长。',inset((quad[i]+quad[i+1]+tip)/3),normal*1.731,pig,'enamel')
  face([inset(q) for q in quad],c,'enamel')
  for j in range(4):
   p=quad[j];q=quad[(j+1)%4]
   edge=[inset(vv) for vv in (p,tip,q)]
   face(edge,[tint(c,.956),mix(c,ivory,.22),tint(c,1.022)],'enamel')
   link(inset(p),inset(q),.025,mix(c,'ffffff',.43),None)
   link(inset(p),inset(tip),.027,mix(c,'ffffff',.524),None)
   hub(inset(p),.047,brass)
   for k in [1,2,3]:
    h=k/4
    link(inset(tip.lerp(p,h)),inset(tip.lerp(q,h)),.0073,mix(c,ivory,.436),None)
  for d in [-.666,0,.666]:
   for U,W in [(u,v),(v,u)]:
    link(inset(center+U*d-W*a),inset(center+U*d+W*a),.013,mix(c,'ffffff',.53),None)
  hub(inset(tip),.06,lemon)
  foot=tip+2*a*normal
  link(inset(tip),inset(foot),.033,lemon,'gold')
 obj.study('立体几何 体积 棱锥 等底等高 分割法','棱长为 6 cm 的正方体按模型分成三个全等的四棱锥，每个四棱锥的体积是多少？','V锥 = ⅓ × 底面积 × 高 = a³ / 3',['72 cm³','108 cm³','36 cm³'],'三块分别以互相垂直的三个正方形为底，另一个公共顶点到这三个面的距离均为 a。三锥全等且恰好拼成正方体，所以每个体积为 a³/3。',first=0,layerName='三锥分开',open=56,defaultTitle='拆开观察',controls=[slider('edge','棱长 a',3,12,6,1,'cm')],presets=[['拼回正方体',dict(layer=0)],['棱长加倍',dict(edge=12,layer=72,part=2)]],steps=['旋转后找到三个底面，注意锥顶原本在同一个顶点。','合拢四棱锥，观察是否刚好构成正方体。','棱长扩大为两倍，每个四棱锥的体积如何变化？'])
 obj.export()
def archimedesSet():
 obj=museum('archimedesSet','等径等高 · 锥、球、柱的容积',view=(.286,.493,1),fit=1.018)
 R=1.021;Z0=-R
 # These liquid profiles use a non-degenerate reference fill of 62.5%.
 t=.625
 def outline(i,u):
  if i==0:return 1-u
  if i==1:return sqrt(max(0,4*u*(1-u)))
  return 1
 for i,(x,c,key,desc) in enumerate([(-2.506,'1295d3','圆锥','倒满后圆锥体积为同底等高圆柱的三分之一。宽底在下，所以达到一半高度时，体积已经超过自身的一半。'),(0,'f48822','球','球的直径等于圆柱的高。全部装满时，球的体积是左右两个容积的差。'),(2.506,'12a88b','圆柱','横截面积保持不变，液体占自身的体积比例就等于液面相对高度。圆柱体积是底面积与高的乘积。')]):
  part(key,desc,(x-.16,-.347,-.236),(0,0,0),['0c6496','aa4f12','006553'][i],'resin')
  # Build each fill as a shaped wall, with end caps and a thin meniscus.
  def pt(u,v):
   r=R*outline(i,v*t)*.978
   return x+r*cos(tau*u),r*sin(tau*u),R*(2*v*t-1)
  grid(54,27,pt,lambda u,v:mix(tint(c,.814),mix(c,'ffffff',.127),v),kind='resin')
  for side in [0,1]:
   grid(54,3,lambda u,v:(x+(pt(u,side)[0]-x)*(1-v),pt(u,side)[1]*(1-v),pt(u,side)[2]),mix(c,'ffffff',.197*side),True,side==0,kind='resin')
  ring((x,0,R*(2*t-1)),R*outline(i,t)*.971,.014,tint(c,1.119),52,6,Z,kind='resin')
  def shell(u,v):
   r=R*outline(i,v)
   return (x+r*cos(tau*u),r*sin(tau*u),R*(2*v-1))
  grid(56,32,shell,'a3d9ed',kind='ice')
  for k in range(4):
   pipe([shell((k+.5)/4,v)for v in np.linspace(0,1,32)],.011,'5d8490',7,kind='steel')
  for v in [0,1]:
   if outline(i,v)>.2:ring((x,0,R*(2*v-1)),R*outline(i,v),.027,brass,59,8,Z,kind='gold')
   else:hub((x,0,R*(2*v-1)),.048,'c07e27')
  if i==1:ring((x,0,0),R,.008,'80aab3',57,7,Z,kind='steel')
  cyl((x,0,-1.173),1.139,.207,onyx,n=58,b=.034,kind='enamel')
  cyl((x,0,-1.068),1.102,.041,'869ea7',n=58,b=.012,kind='steel')
  ring((x,0,-1.142),1.13,.019,c,53,7,Z,kind='enamel')
  for j in range(5):cyl((x+.904*sin(j*tau/5),.904*cos(j*tau/5),-1.299),.097,.094,'162e3e',n=16,b=.012,kind='rubber')
 part('等高刻度','三个容器的高均为 6 cm。调节相对液面比较在同一高度下的液体体积，只有装满时三者的容积比才是 1 ∶ 2 ∶ 3。',(3.793,0,.383),(0,0,0),'3c5b79','enamel')
 box((3.758,.036,-.092),(.228,.141,2.376),'d4e4ea',.038,kind='steel')
 for i in range(31):
  box((3.738,-.042,Z0+2*R*i/30),(.139 if not i%5 else .074,.02,.018),onyx,.003,kind='print')
 bar((3.588,0,-1.167),(3.827,0,-1.167),.113,onyx,16,'enamel')
 part('共同液面','三只容器的液面同时上升，比较不同高度的横截面。数值按几何模型计算，忽略壁厚。',(3.599,-.061,.252),(0,0,0),'a04312','enamel',minor=True)
 cyl((3.582,-.118,.252),.071,.227,ruby,X,n=21,b=.004,r2=.003,kind='enamel')
 obj.study('球的体积 圆锥 圆柱 体积比 截面 容积','半径相等，且圆锥与圆柱的高都等于球的直径，三者装满后的容积比按锥、球、柱的顺序是多少？','V锥 ∶ V球 ∶ V柱 = 1 ∶ 2 ∶ 3（装满时）',['1 ∶ 2 ∶ 3','1 ∶ 1 ∶ 1','1 ∶ 3 ∶ 2'],'三个容器的半径均为 3 cm，高均为 6 cm。装满时的容积依次是 18π、36π、54π 立方厘米。相同高度的水量比例一般并不等于总容积比。',layers=False,first=1,controls=[slider('fill','液面高度',0,100,66,1,'%')],presets=[['半高处',dict(fill=50)],['刚好装满',dict(fill=100)],['空容器',dict(fill=0,part=3)]],steps=['比较三种透明容器的底面、高和直径。','拖动液面到半高处，观察三种形状的液体。','装满后记录体积，验证锥、球、柱的容积比。'])
 obj.export()


def conicBench():
 obj=museum('conicBench','双圆锥切片 · 圆锥曲线',kind='几何',view=(-1.082,.671,.711),fit=1.033)
 H=1.924;d=.442;angle=radians(60)
 for s in [1,-1]:
  t='上锥面' if s==1 else '下锥面'
  part(t,'上下两个直圆锥共用一个顶点和一条轴线。锥面向外无限延伸，这里只截取其中一段。',(s*1.215,-.66,s*1.383),(0,0,.483*s),'156891' if s>0 else '027164','ice')
  grid(92,8,lambda u,v:(v*H*cos(u*tau),v*H*sin(u*tau),s*v*H),'62c6e2' if s>0 else '41c5b4',flip=s>0,kind='ice')
  ring((0,0,s*H),H,.032,'1c6a94' if s>0 else '077a76',82,9,kind='enamel')
  for i in range(8):
   a=tau*i/8
   if i%2==0:hub((H*cos(a),H*sin(a),s*H),.054,brass)
   link((0,0,0),(H*cos(a),H*sin(a),H*s),.013,'439bc0' if s>0 else '1e998e',None)
 part('截平面','截平面始终经过轴线上同一个非顶点。调整它与水平面的夹角，观察截线从闭合变为不闭合。',(.978,-.938,d+sin(angle)*1.956),(0,0,0),'704aac','ice')
 o=V((0,0,d));mat=rot(y=-angle)
 box(o,(6.124,3.943,.029),'d1b0e9',.013,mat,kind='ice')
 for s in [-1,1]:
  for i in range(2):
   x,y=(3.061*s,1.963) if i==0 else (3.063,s*1.966)
   p=V((x,y,0));q=V((x,-y,0)) if not i else V((-x,y,0))
   link(o+mat@p,o+mat@q,.016,'8158a5',None,'enamel')
  for k in [-1,1]:hub(o+mat@V((s*3.061,k*1.966,0)),.04,'a586cd','enamel')
 part('相交曲线','截平面只与一侧锥面相交时，可得到圆、椭圆或抛物线。截平面同时切到双侧无限锥面时，得到双曲线。',(-.147,-.071,.151),(0,0,0),'c74814','enamel')
 for sign in [1,-1]:
  val=(1-sign*d/H)/tan(angle)
  q=acos(val)
  def tracer(u,v):
   a=lerp(q,tau-q,u) if sign>0 else lerp(-q,q,u)
   h=d/(1-tan(angle)*cos(a))
   r=h+.031*cos(tau*v)
   return r*cos(a),r*sin(a),h+.031*sin(tau*v)
  grid(11,156,lambda u,v:tracer(v,u),'fd6913',flip=sign<0,kind='enamel' if sign>0 else 'resin')
 part('母线','金色直线经过顶点并落在圆锥面上，本模型中它与水平面的夹角为 45°。截平面平行于它且不通过顶点时，可截得抛物线。',(1.121,0,1.121),(0,0,0),'926009','gold',minor=True)
 link((-H,0,-H),(H,0,H),.026,lemon,'gold','gold')
 dash((0,0,-H-.074),(0,0,H+.074),21,.014,'145781')
 hub((0,0,0),.087,onyx,'enamel');hub((0,0,d),.051,'8563ac','enamel')
 obj.study('圆锥曲线 解析几何 离心率 椭圆 抛物线 双曲线 轴截面','本模型的母线与水平面夹角为 45°。不经过顶点的截平面与水平面夹角也是 45° 时，截线是哪一种？','0° 为圆，锐角小于 45° 为椭圆，45° 为抛物线，大于 45° 为双曲线',['抛物线','椭圆','双曲线'],'本模型的截平面绕水平轴倾斜。倾角恰好为 45° 时它平行于金色母线，截得抛物线。画面只显示有限长度的锥面，曲线的分类按无限延伸的锥面判断。',first=3,layers=False,controls=[slider('incline','截面倾角',0,75,60,1,'°'),menu('plane','截平面',['隐藏','显示'],1)],defaultTitle='双曲线',presets=[['圆',dict(incline=0)],['椭圆',dict(incline=28)],['抛物线',dict(incline=45,part=4)],['双曲线 · 两支',dict(incline=65)]],steps=['选择圆与椭圆，对照是否形成闭合曲线。','选择 45°，比较截平面与金色母线的方向。','继续增大倾角，寻找另一支曲线。注意锥面在数学上无限延伸。'])
 obj.export()


def poly_hull(v):
 # Exhaust all supporting planes for these tiny exact point sets. Merge
 # coplanar triangles into a single regular polygon before taking its dual.
 hull=set()
 for i,j,k in itertools.combinations(range(len(v)),3):
  a,b,c=v[i],v[j],v[k];n=(b-a).cross(c-a).normalized()
  dst=[(p-a).dot(n)for p in v]
  if min(dst)<-1e-5 and max(dst)>1e-5:continue
  hull.add(tuple(x for x,d in enumerate(dst)if abs(d)<1e-5))
 faces=[];edges=set();dual=[]
 for ids in sorted(hull):
  center=sum((v[i]for i in ids),V())/len(ids);axis=center.normalized()
  dx=(v[ids[0]]-center).normalized();dy=axis.cross(dx)
  ids=sorted(ids,key=lambda j:atan2((v[j]-center).dot(dy),(v[j]-center).dot(dx)))
  faces.append(ids);dual.append(center)
  for j,p in enumerate(ids):edges.add(tuple(sorted([ids[j-1],p])))
 assert len(faces)+len(v)-len(edges)==2
 return faces,sorted(edges),dual
def platonicDual():
 obj=museum('platonicDual','五种正多面体与对偶','高中','空间向量',(.432,.546,1))
 phi=(1+sqrt(5))*.5
 initial=[(0,i,j*phi) for i,j in itertools.product([-1,1],repeat=2)]
 ic=[V(row[k:]+row[:k]).normalized()*2.01 for row in initial for k in range(3)]
 dc=[q.normalized()*2.01 for q in poly_hull(ic)[-1]]
 cube=[V(p).normalized()*2.01 for p in itertools.product([-1,1],repeat=3)]
 octa=[p.normalized()*2.01 for p in poly_hull(cube)[-1]]
 tet=[v for v in cube if v.x*v.y*v.z>0]
 shapes=[dc,ic,cube,octa,tet];names=['正十二面体','正二十面体','正六面体','正八面体','正四面体']
 part('顶点','金色节点标出原多面体的顶点。每个顶点周围的面数相同，可沿着相连的棱逐一清点。',(0,0,0),(0,0,0),'995814','gold')
 part('棱','蓝色杆是两个相邻正多边形面的公共边。把所有面的边数相加后，要除以 2 才等于总棱数。',(0,0,0),(0,0,0),'1967af','enamel')
 part('面','每个正多面体的所有面都是全等的正多边形。点开单独观察，可以从不同方向数面。',(0,0,0),(0,0,0),'0f7884','ice')
 part('面心','取原多面体每个面的中心，就得到对偶多面体的顶点。顶点的选取没有改变原多面体。',(0,0,0),(0,0,0),'ab4020','enamel')
 part('对偶棱','当原来的两个面共用一条棱时，把两个面心连接起来。这条线段是对偶多面体的一条棱。',(0,0,0),(0,0,0),'a0480a','enamel',minor=True)
 part('对偶面','原多面体一个顶点周围的各个面心，围成对偶多面体的一个面。原来的顶点数就等于对偶面的个数。',(0,0,0),(0,0,0),'ac5b11','resin',minor=True)
 examples=[]
 for ix,vs in enumerate(shapes):
  obj.variant=ix
  M=rot(.076,.138,.182)
  vs=[M@x for x in vs]
  faceList,edgeList,dual=poly_hull(vs)
  alt,sides,centers=poly_hull(dual)
  piece(0,'gold')
  for p in vs:hub(p,.093,'e2a437')
  piece(1,'enamel')
  for a,b in edgeList:link(vs[a],vs[b],.029,'116bb1')
  piece(2,'ice')
  for j,ids in enumerate(faceList):face([vs[i]for i in ids],['98dfea','6ababf','358abe'][j%3])
  piece(3,'enamel')
  for c in dual:hub(c,.073,'cd4522','enamel')
  piece(4,'gold')
  for a,b in sides:link(dual[a],dual[b],.024,'e6871f',None,'gold')
  piece(5,'resin')
  for j,ids in enumerate(alt):face([dual[i]for i in ids],mix('feb12d','f47721',.5+.351*sin(2.84*j)),'resin')
  dots=[vs,[(vs[a]+vs[b])*.5 for a,b in edgeList],dual,dual,[(dual[a]+dual[b])*.5 for a,b in sides],centers]
  pins=[]
  for i,locations in enumerate(dots):
   eye=V((.432,-1.0,.546)).normalized()
   w=V([(-.72,-.67,.61),(.963,-.481,.671),(-.225,-1.16,-.46),(.867,-.611,-.394),(.379,-1.092,.148),(-.427,-.822,.252)][i])
   p=max(locations,key=lambda a:a.dot(w)+a.dot(eye)*.291)
   pins.append(THREE(p))
   if not ix:obj.parts[i]['pin']=THREE(p)
  examples.append(dict(pins=pins,f=len(faceList),e=len(edgeList),v=len(vs),dual=names[[1,0,3,2,4][ix]]))
 obj.study('正多面体 正四面体 正方体 正八面体 正十二面体 正二十面体 对偶 欧拉公式','一个正十二面体有 12 个面、30 条棱，按欧拉公式它有多少个顶点？','V − E + F = 2　　对偶时 V、F 互换，E 不变',['20 个','12 个','18 个'],'正十二面体的顶点数为 2 + 30 − 12 = 20。12 个面心组成它的对偶正二十面体。这里的欧拉公式用于凸多面体。',first=3,variants=examples,layers=False,controls=[menu('solid','正多面体',names),menu('dual','观察方式',['只看原体','叠合对偶','只看对偶'],1)],presets=[['立方体与八面体',dict(solid=2)],['正四面体自对偶',dict(solid=4)],['二十面体与十二面体',dict(solid=1)]],steps=['选择只看原体，分别数顶点、棱和面。','切到叠合对偶，判断红色点在原来各个面的什么位置。','切换不同正多面体，观察哪些数在互换，哪个数保持不变。'])
 obj.export()


def galtonBoard():
 obj=museum('galtonBoard','高尔顿板 · 小球与二项分布','高中','统计概率',(.128,.178,1),1.023,False)
 from machines import digits
 width=.646
 # The same Bernoulli trials drive the drops, the readout and the handout.
 # Three reproducible samples. One byte holds 8 independent branch choices.
 runs=[]
 for p in [.25,.5,.75]:
  group=[]
  for seed in range(3):
   rng=random.Random('Galton.2026/'+str(seed))
   rows=[sum((1<<j)for j in range(8)if rng.random()<p)for i in range(64)]
   assert max(sum(q.bit_count()==k for q in rows)for k in range(9))<=36
   group.append(rows)
  runs.append(group)
 part('落球口','点按漏斗，释放一颗球。在模型的八层挡钉处，小球分别向左或向右移动半个格距。',(0,-.178,2.331),(0,0,0),'a74918','enamel')
 lathe((0,.044,2.109),[(.102,0),(.141,0),(.169,.194),(.576,.567),(.585,.618),(.546,.618),(.513,.556),(.112,.237),(.102,0)],'d05a21',43,Z,kind='enamel',phi=-.157,span=pi+.314)
 for h,r in [(2.145,.132),(2.714,.578)]:
  pipe([(r*cos(a),r*sin(a)+.041,h)for a in np.linspace(-.14,pi+.14,45)],.024,lemon,7,kind='gold')
 for s in [-1,1]:
  box((s*.445,.136,2.462),(.371,.19,.093),'a2814e',.011,kind='gold')
  screw((.542*s,-.013,2.459),.689,-Y)
 part('八层挡钉','每次向右的概率在一次试验中保持不变。这里用预先抽取的独立随机序列演示，并未对真实碰撞逐次求解。',(-.646,-.248,.94),(0,0,0),'995513','gold')
 for j in range(8):
  for i in range(j+1):
   x=width*(i-.5*j);z=1.739-j*.367
   cyl((x,.034,z),.059,.384,'cd8834',Y,n=18,b=.009,kind='gold')
   ring((x,.178,z),.094,.017,'1c5869',22,6,Y,kind='steel')
   cyl((x,-.174,z),.071,.054,brass,Y,n=15,b=.009,kind='gold')
   bead((x,-.205,z),.034,'fff3b0','porcelain')
 for s in [-1,1]:
  for j in range(8):
   x=s*(.286+j*width*.5);z=1.797-j*.367
   q=V((x,-.013,z));r=V((s*.319,0,-.367))
   box(q+r*.47,(.047,.328,.488),jade,.018,rot(y=-.718*s),kind='enamel')
 part('九个落点槽','下方槽位从左至右分别对应向右 0 到 8 次。向右 4 次会落在中间槽，有多种路径可到达。',(.983,-.122,-1.728),(0,0,0),'1d6893','enamel')
 for i in range(10):
  x=(i-4.5)*width
  box((x,-.074,-1.735),(.062,.506,1.403),'42748d',.014,kind='steel')
  box((x,-.335,-1.739),(.033,.024,1.379),'93c9d6',.009,kind='enamel')
  if i<9:
   c=x+width*.5
   box((c,-.036,-2.536),(width-.018,.523,.309),'27688d' if i!=4 else 'bd571d',.03,kind='enamel')
   digits((c,-.302,-2.53),i,.182,ivory)
   for j in range(1,10):
    box((c,.172,-2.377+j*.133),(width-.064,.003,.008),'c5d7d5',0,kind='print')
 box((0,-.298,-1.726),(5.856,.024,1.423),'7ed4ea',.011,kind='ice')
 part('试验小球','直观看到的是一批模拟试验的频数。换一组样本，单个槽内的小球数会变，但理论分布不变。',(0,-.073,2.441),(0,0,0),'cc6019','enamel',minor=True)
 ball((0,-.065,2.442),.065,'fff9dd',16,11,kind='enamel')
 part('分布参照','两边的刻线标出分层位置，最下方数字表示向右的次数。默认左右等可能，分布通常中间高、两侧低。',(2.55,-.204,.62),(0,0,0),'39637a','wood',minor=True)
 plate((0,.064,-3.044),6.756,1.819,.33,onyx,'d69f49','enamel')
 box((0,.384,.038),(6.315,.329,5.625),onyx,.144,kind='enamel',rounds=6)
 box((0,.218,.026),(6.157,.101,5.401),'ecf5f1',.048,kind='enamel',rounds=5)
 for s in [-1,1]:
  x=s*3.054
  box((x,-.022,.044),(.232,.576,5.56),'285678',.066,kind='enamel',rounds=4)
  box((x,-.329,.044),(.076,.039,5.254),brass,.017,kind='gold')
  for h in [-2.568,0,2.633]:screw((x,-.359,h),.791,-Y)
  box((x*.924,.122,1.154),(.162,.153,2.638),'92b9bf',.028,kind='steel')
  for i in range(9):
   h=2.308-i*.296
   box((x*.924,.031,h),(.113,.018,.027),'214d5a',.003,kind='print')
  # Motif of a branching tree engraved in each top shoulder.
  for j in range(3):
   for k in range(j+1):
    x0=s*(1.837+(k-j*.5)*.416)
    h=2.204-.374*j
    hub((x0,.114,h),.061,'167c87','enamel')
    if j!=2:
     for g in [-1,1]:bar((x0,.126,h),(x0+g*.208,.126,h-.374),.019,'87b3c0',7,'enamel')
 obj.study('概率与统计 二项分布 频率 频数 期望 独立重复试验 高尔顿板','每颗球独立经过八层，向右概率都为 50%。向右次数的数学期望是多少？','X ~ B(8, p)　　E(X) = 8p',['4 次','8 次','2 次'],'每层向右的概率均为 p，八层向右次数的期望为 8p。当 p = 0.5 时期望是 4，实际一批试验的均值可能与 4 有偏差。',first=1,layers=False,controls=[slider('balls','已落小球',0,64,43,1,'颗'),menu('right','向右概率',['25%','50%','75%'],1),menu('batch','试验样本',['第一组','第二组','第三组'])],runs=runs,hint='点漏斗落球 · 换概率和样本 · 比较频数分布',presets=[['从零开始',dict(balls=0,part=0)],['偏向左侧',dict(right=0,balls=64,part=2)],['偏向右侧',dict(right=2,balls=64,part=2)]],steps=['从零开始，点漏斗，沿一颗球的完整路径数右拐次数。','连放一批小球，对照 4 号槽的实际频数。','改变向右概率，比较分布的中心。再换样本看随机波动。'])
 obj.export()

# IV DRIVER
if __name__=='__main__':
 for fn in [cubeSlice,sphereSection,cylinderNet,pyramidDivide,archimedesSet,conicBench,platonicDual,galtonBoard]:
  if active(fn.__name__):fn()
 publish('math','SpatialReasoning')
# IV END

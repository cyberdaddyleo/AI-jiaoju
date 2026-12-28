"""Mathematical machines. Move each solid as a rigid body, or deform it
with the documented parameter transformation defined in optics.js."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from euclid import *
from machines import bushing,digits,beam
navy='133956';frost='e4f0f0';aqua='33c6bc';coal='193140';plum='864988'
FR=V((0,-1,0))
def fr(a,b,n=41):return [a+(b-a)*j/n for j in range(n+1)]
def spindle(p,r=.171,c='146798'):
 bushing(p,r,r*1.395,FR,c)
def plateFace(p,w,h,d,c='255c76',trim='cc944b',surface='e9f2ee'):
 x,y,z=p
 for q,t,b,a,k in [(.017,.194,0,c,'enamel'),(-.041,.102,.065,trim,'gold'),(-.055,.089,.103,navy,'enamel'),(-.069,.074,.172,surface,'porcelain')]:
  box((x,y+q,z),(w-b,t+d,h-b),a,min(.104,(d+t)*.387),kind=k,rounds=4)
 for i in [-1,1]:
  for j in [-1,1]:screw((x+i*(w*.5-.202),y-.085-.5*d,z+j*(h*.5-.191)),.947,FR,'gold')
def baseFrame(p,w=5.85,d=1.228):
 x,y,z=p
 for off,b,h,c,k in [(0,.033,.142,navy,'enamel'),(.064,0,.054,brass,'gold'),(.127,.057,.105,'2a5874','enamel'),(.172,.162,.04,'78a5b6','steel')]:
  box((x,y,z+off),(w-b,d-b,h),c,.041,kind=k,rounds=3)
 for s in [-1,1]:cyl((x+s*(w/2-.323),y,z-.107),.153,.114,coal,n=20,kind='rubber')
def facet(points,y,w,col,edge=None,kind='enamel'):
 # Polygon coordinates in teaching plane x/z. y is the back face.
 n=len(points)
 verts=[(x,y+t,z)for t in [0,-w]for x,z in points]
 face(verts[:n][::-1],tint(col,.614),kind)
 face(verts[n:],col,kind)
 for i in range(n):
  j=(i+1)%n
  face([verts[j],verts[i],verts[n+i],verts[n+j]],tint(col,.787),kind)
  if edge:bar(verts[n+i],verts[n+j],.011,edge,n=8,kind='enamel')
def disk(p,rad,d,c,k='enamel'):
 cyl(p,rad,d,c,FR,56,.011,kind=k)

def trammel():
 o=museum('trammel','椭圆规 · 两个滑块的轨迹','高中','几何',(.117,.142,1),1.018,False)
 A=2.5;B=1.5;D=A-B
 part('垂直导轨','两条滑槽互相垂直，交点作为坐标原点。横槽限制蓝色滑块，竖槽限制绿色滑块。',(-.385,.117,.082),(.054,.334,.011),'355376','enamel',minor=True)
 plateFace((0,.345,0),5.969,4.854,.202,'0c4a68','d5a658','194a69')
 for d in [-1,1]:
  for j in range(11):
   x=(j+1)*.249
   bar((x*d,.132,-2.219),(x*d,.132,2.219),.004,'c2d8d9',6,'print')
   if j<8:bar((-2.726,.132,x*d),(2.726,.132,x*d),.004,'c0d2d4',6,'print')
 for a in [0,pi/2]:
  ax=V((cos(a),0,sin(a)));up=V((-sin(a),0,cos(a)))
  def q(t,w=0,y=.106):return ax*t+up*w+Y*y
  length=1.642
  for s in [-1,1]:
   box(q(s*length*.5),(length,.083,.218),coal,.029,rot(y=-a),rounds=3)
   for sign in [-1,1]:
    beam(q(s*.122,.113*sign,.052),q(s*length,.113*sign,.052),.043,.068,'73929f',.018,'steel')
    bar(q(s*.144,.129*sign,.023),q(s*length,.129*sign,.023),.012,brass,8,'gold')
   for i in range(14):
    t=(i+3)*.1
    bar(q(s*t,.181,.133),q(s*t,.189+.047*(i%5==2),.133),.008,onyx,6,'print')
   screw(q(s*(length+.114),0,.126),.655,FR)
   box(q(s*(length+.003),0,.037),(.054,.117,.309),'237699',.011,rot(y=-a))
 baseFrame((0,.323,-2.523),5.75,1.151)
 for i,(title,note,c,t) in enumerate([('横槽滑块','只能沿横轴移动。它与笔尖的距离等于椭圆短半轴 b。',denim,D),('竖槽滑块','只能沿竖轴移动。它与笔尖的距离等于长半轴 a，本例固定为 5。',jade,0)]):
  part(title,note,(t,-.367,0),((1-2*i)*.235,-.246,-.202*i),c,'enamel')
  box((t,-.018,0),(.373,.194,.189),c,.038,rot(y=i*pi/2),rounds=4)
  for s in [-1,1]:box((t+s*(1-i)*.139,-.119,s*i*.134),(.031,.026,.112),brass,.008,rot(y=i*pi/2),kind='gold')
  disk((t,-.155,0),.122,.181,'c7dee6','steel')
  spindle((t,-.322,0),.129,c)
 part('刚性连杆','三点始终共线。改变滑块间距会改变短半轴，而从竖槽滑块到笔尖的距离固定。',(1.67,-.286,.024),(.127,-.512,.167),'926428','gold')
 box((1.271,-.223,.001),(2.708,.105,.207),'da9c38',.044,rounds=5)
 box((1.242,-.277,0),(2.389,.012,.129),'a66015',.006)
 for s in [-1,1]:bar((.03,-.269,s*.082),(2.493,-.269,s*.082),.021,'ffda6b',7)
 for j in range(49):
  x=(j+1)*.05
  bar((x,-.29,.053),(x,-.29,.053-(.077 if not (j+1)%5 else .025)),.006,ivory,6,'print')
 part('笔尖','向任意方向拖动红色笔尖。笔尖坐标满足 x = a cos θ，y = b sin θ，因此轨迹为椭圆。',(A,-.418,0),(.374,-.399,.196),'be3723','enamel')
 cyl((A,-.001,0),.076,.252,'384758',FR,15,b=.011,r2=.031,kind='steel')
 for y,w,r,c,k in [(-.104,.123,.104,'bf412e','enamel'),(-.191,.056,.152,brass,'gold'),(-.32,.107,.161,'094766','enamel'),(-.395,.086,.14,ruby,'enamel')]:
  disk((A,y,0),r,w,c,k)
 ball((A,-.432,0),(.083,.026,.083),'ff7940',24,12)
 part('椭圆轨迹','固定长半轴，比较改变 b 后的轨迹。长轴长 2a，短轴长 2b。短半轴越接近长半轴，图形越接近圆。',(-2.016,.111,-.884),(-.096,-.212,.058),'d95711','resin')
 ring((0,.119,0),(A,B),.029,'ff6a1a',189,9,mat=rot(x=pi*.5))
 for s in [-1,1]:
  for x,z in [(A*s,0),(0,B*s)]:disk((x,.114,z),.059,.027,'b4371d')
 o.study('椭圆 轨迹 参数方程 直角坐标系 椭圆规 滑块','将长半轴固定为 5，短半轴调成 3，笔尖走到短轴端点时，纵坐标的绝对值是多少？','x = a cos θ，y = b sin θ',
 ['3','5','8'],'竖槽滑块的横坐标为 0，横槽滑块的纵坐标为 0。由连杆投影可得 x = a cos θ，y = b sin θ，短轴端点满足 |y| = b。',
 first=4,layers=False,controls=[slider('turn','转角',0,360,42,1,'°'),slider('minor','短半轴 b',2.2,4,3,.1)],presets=[['长轴端点',dict(turn=0)],['短轴端点',dict(turn=90)],['比较扁度',dict(minor=4,turn=146)]],steps=['先看两个不同颜色的滑块各在哪个方向移动。','拖着笔尖走一周，检查它是否一直落在橙色轨迹上。','改变短半轴，比较连杆上两滑块的距离。'],hint='拖动笔尖或连杆转动 · 滑块沿各自的导轨移动')
 o.export()



def circleComb():
 o=museum('circleComb','圆的面积 · 扇形割补','初中','几何',(.151,.222,1),1.036,False)
 r=1.784
 part('蓝色半圆','将上半圆等分。每一小块都有两条长为 r 的直边。拖动蓝色扇形，观察圆弧怎样排成一排。',(.459,-.061,1.173),(.278,-.083,.09),'0963ab','enamel')
 part('橙色半圆','将另一半圆按相同份数等分，方向调转后与蓝色相间排列。移动中每块扇形的面积不变。',(-.618,-.061,-1.117),(-.212,.077,-.165),'bf4c11','enamel')
 # The individual wedges have independent pivots. One version visible in Blender.
 for j,n in enumerate([8,16,32,64]):
  for side in [0,1]:
   piece(side,'enamel')
   for i in range(n//2):
    o.variant=j*100+i
    step=tau/n
    a=pi*(side+1)-step*(i+1) if not side else pi+i*step
    c=mix('1658b9','168cce',.293+.463*(i%2)) if not side else mix('ed6317','ffb33b',.337+.46*(i%2))
    r1=r*.996;gap=.0013;seg=fr(a+gap,a+step-gap,max(4,round(166/n)))
    tri=[(r1*cos(v),r1*sin(v))for v in seg]
    pts=[(0,0),*tri]
    facet(pts,.123,.244,c)
    for x,z in [tri[0],tri[-1]]:bar((x,-.122,z),(0,-.122,0),.006,'fff2cf' if side else 'd3f5ff',6)
    for s,b in [(1,.013),(.937,.006)]:
     pipe([(x*s,-.129,z*s)for x,z in tri],b,'ffd672' if side else '85e4ff',6)
    if n<=16:
     t=a+step/2
     for dist in [.832,.866]:
      disk((dist*r*cos(t),-.135,dist*r*sin(t)),.018,.007,'ffefa6' if side else 'a1f5fa')
 o.variant=None
 part('半径尺','这段红色标尺等于半径。细分后，拼成的近似长方形越来越接近一条半径那么高。',(.01,-.218,.687),(.127,-.226,.106),'c53b2b','resin')
 bar((0,-.189,0),(0,-.189,r),.026,'df3624',12)
 for z in [0,r]:
  disk((0,-.211,z),.069,.093,'98241c')
  disk((0,-.261,z),.047,.018,'ffcf64')
 for j in range(15):
  z=r*(j+1)/16
  bar((.009,-.211,z),(-(.06 if j%4==3 else .019),-.211,z),.009,'fff6d4',5)
 part('半周长尺','金色标尺长为 πr。上边的弧长之和等于半个圆周长。分得越细，拼接后的水平长度越接近 πr。',(-1.213,-.243,-1.952),(.009,-.266,.09),'955607','gold')
 dist=pi*r*.5
 box((0,-.157,-1.956),(dist*2,.096,.096),'e1962f',.018)
 for j in range(73):
  x=lerp(-dist,dist,j/72)
  bar((x,-.218,-1.914),(x,-.218,-1.954-.047*(not j%6)),.008,'674222',6)
 for x in [-dist,dist]:
  box((x,-.159,-1.921),(.049,.142,.281),'ffe594',.018)
 part('拼合底座','分割与拼合不重叠、不遗漏时，总面积保持不变。有限次分割得到的上下边缘仍是弧线。',(1.788,-.23,-2.174),(.008,.053,-.391),'1c5b79','enamel',minor=True)
 baseFrame((0,.107,-2.249),6.279,.771)
 for x in [-dist+.181,0,dist-.181]:
  box((x,-.153,-2.084),(.075,.056,.161),'d9ae3c',.008)
 o.variant=0
 o.study('圆面积 割补 转化 扇形 圆周率 面积公式 极限思想','将等分的扇形交错排列，份数越来越多时，形成的近似长方形的长和宽分别趋近什么？','S = πr × r = πr²',
 ['πr 与 r','2πr 与 r','πr 与 2r'],
 '一半扇形的弧长之和为 πr，分得越细，弧和弦就越接近。拼合图形的长趋近 πr，宽趋近 r，面积不变。',
 first=0,layers=False,controls=[menu('cuts','等分份数',['8 份','16 份','32 份','64 份'],1),slider('spread','拼合进度',0,100,0,1,'%')],presets=[['交错拼合',dict(spread=100,cuts=0)],['增加份数',dict(cuts=2,spread=100)],['接近长方形',dict(cuts=3,spread=100,part=3)]],steps=['先看红尺与半径、金尺与半周长的关系。','播放拼合，观察蓝、橙扇形怎样交错。','把等分数从 8 增到 64，比较上下边缘和斜边的变化。'],hint='左右拖动扇形拼合 · 改变等分数比较弧与弦')
 o.export()



def squareProof():
 o=museum('squareProof','勾股定理 · 四块三角形的拼证','初中','几何',(.097,.162,1),1.021,True)
 k=.673
 def uv(x,z,y):return ((x-3.5)*k,y,(z-3.5)*k)
 part('大正方形','边长 7 的外框保持不动。四块直角三角形全等，每块两条直角边分别长 3 和 4。',uv(6.981,6.398,-.152),(.016,.011,.018),'316990','wood',minor=True)
 plateFace((0,.331,0),5.402,5.411,.19,'154455','eeae4a','cedbdf')
 for i in range(8):
  for a in [0,1]:
   bar(uv(0,i,.103)if not a else uv(i,0,.103),uv(7,i,.103)if not a else uv(i,7,.103),.012,'8bb0bb',7,'resin')
 for i in [0,1]:
  for j in [-1,1]:
   v=uv(3.5,j*3.5+3.5,0) if not i else uv(j*3.5+3.5,3.5,0)
   box(v,(7*k+.06,.214,.052),brass,.018,rot(y=i*pi/2),kind='gold')
   for l in range(8):
    x,y,z=uv(l,j*3.748+3.5,-.011) if not i else uv(j*3.748+3.5,l,-.011)
    box((x,.112,z),(.017,.042,.105),'224966',.004,rot(y=i*pi/2))
 for x,y,v in [(1.5,-.22,3),(5,-.22,4),(7.221,1.5,3),(7.221,5,4)]:digits(uv(x,y,.056),str(v),.156,'194360')
 # The two marked edges keep a 3+4 division throughout.
 for j,(name,c,xx,zz) in enumerate([('三角块甲','167f76',0,0),('三角块乙','f6a01d',7,0),('三角块丙','219e9b',7,7),('三角块丁','ef8b19',0,7)]):
  d=V((1,0)) if j==0 else V((0,1)) if j==1 else V((-1,0))if j==2 else V((0,-1))
  b=V((-d.y,d.x))
  def P(a,t,y):
   p=V((xx,zz))+a*d+t*b
   return uv(p.x,p.y,y)
  part(name,['把它沿左边框向上平移 3 个单位，和丙拼成长方形。','橙色乙块前后位置不变，和丁拼出另一块长方形。','它与甲块的斜边等长。沿上边框向左平移 4 个单位。','只要沿对角方向平移，就能和乙块沿斜边拼合。'][j],P(.79,1.143,-.158),((d.x+b.x)*.108,-.176,(d.y+b.y)*.108),c,'enamel',minor=j in (1,2))
  tri=[(.034,.034),(2.928,.034),(.034,3.902)]
  facet([(P(x,z,0)[0],P(x,z,0)[2])for x,z in tri],.072,.216,c,'fbe9c6')
  pipe([P(x,z,-.15)for x,z in [(.038,.37),(.371,.37),(.371,.038)]],.016,ivory,7)
  for t in fr(.152,.827,8):bar(P(t,.067,-.155),P(t,.132,-.155),.007,'f5d990',6)
  for t in fr(.19,.89,5):bar(P(.083,t*3.451,-.152),P(.146,t*3.451,-.152),.007,'f7ddb3',6)
  for i in range(1+j):disk(P(.332+i*.185,1.01,-.155),.026,.014,'fff3c6')
 part('斜边上的正方形','四条斜边围成边长为 5 的正方形。每边分为 5 份，共有 25 个小方格。',uv(3.538,3.352,-.085),(.034,-.442,.017),'1d5bc2','resin')
 def tile(init,theta,m,col):
  x,z=init
  d,e=cos(theta),sin(theta)
  for i in range(m):
   for j in range(m):
    p=uv(x+(i+.5)*d-(j+.5)*e,z+(i+.5)*e+(j+.5)*d,.012)
    box(p,(k-.009,.137,k-.009),tint(col,1+.038*((i+j)%2)),.039,rot(y=-theta),rounds=3)
 tile((3,0),atan2(3,4),5,'1e71df')
 part('边长 3 的正方形','拼合后，左下角空出的正方形边长 3，面积为 9。将它与右上角的正方形面积相加。',uv(1.281,1.442,-.059),(-.264,-.361,-.232),'bb4235','resin')
 tile((0,0),0,3,'e9513a')
 part('边长 4 的正方形','右上角空出的正方形面积为 4² = 16。它和左下角的 9 个小格合在一起，仍有 25 格。',uv(4.96,5.122,-.065),(.233,-.391,.138),'224db5','resin')
 tile((3,3),0,4,'225cc6')
 o.variant=0
 o.study('勾股定理 面积法 等积变换 拼图 拼证 直角三角形','拼合前后外框和四块全等直角三角形的面积都没有改变，可以推出什么关系？','3² + 4² = 5²',
 ['两小正方形面积之和等于原来中间正方形的面积','两个小正方形边长之和为 5','三角形的周长增加了'],
 '在边长为 a+b 的同一个正方形中，拿掉四个全等直角三角形。两种排法剩下的面积分别为 c² 和 a²+b²，因此 a²+b²=c²。',
 steps=['从蓝色区域读出斜边正方形的面积。','拖动三角块或播放拼合，留意各块只做平移。','数出最后两个正方形的格数，用等积法解释。'],
 first=5,layers=False,controls=[slider('shift','平移进度',0,100,0,1,'%')],presets=[['逐块移动',dict(shift=45,part=1)],['拼成两方',dict(shift=100,part=6)]],hint='上拖绿色三角块 · 一键播放拼合 · 点击色块看面积')
 o.export()



def rollingWheel():
 o=museum('rollingWheel','圆滚一周 · 轮缘点的摆线','高中','函数',(.107,.138,1),1.044,False)
 r=.848;z0=-.664;dz=z0+r;ox=-pi*r
 part('直轨','圆在轨道上做无滑动滚动。每转过一个角度，圆心前移的距离等于滚过的弧长。',(-1.612,.083,-.844),(-.048,.242,-.241),'215d7d','enamel')
 baseFrame((0,.096,-1.104),7.841,1.166)
 box((0,.063,-.791),(7.684,.463,.256),'1b5074',.057,rounds=4)
 box((0,.046,-.675),(7.677,.389,.034),'d6e0e2',.01,kind='steel')
 for j in range(65):
  x=ox+2*pi*r*j/64
  box((x,-.177,-.716-.028*(not j%8)),(.011,.021,.061+.062*(j%8==0)),ivory,.003)
 for x in [ox,-ox]:box((x,-.197,-.782),(.039,.022,.229),brass,.013)
 for s in [-1,1]:box((3.721*s,-.011,-.552),(.124,.294,.217),lemon,.033)
 part('滚动圆','车轮边缘的一点在接触轨道的一瞬间相对地面速度为零。注意向前平移和顺时针转动同时发生。',(ox-.577,-.183,dz+.563),(.126,-.067,.113),'1461a3','enamel')
 for rr,d,c,k in [(r,-.031,'23374e','rubber'),(r-.049,-.064,'346aa4','enamel'),(r-.087,-.091,'89d8ea','resin'),(r-.139,-.071,'16588d','enamel'),(r-.188,-.03,'246587','enamel')]:
  ring((ox,d,dz),rr-.023,.025,c,98,9,FR,kind=k)
 lathe((ox,0,dz),[(r-.173,-.104),(r,-.104),(r,.059),(r-.174,.06),(r-.173,-.104)],'30577d',92,FR)
 for j in range(12):
  a=tau*j/12
  def at(d,y):return (ox+cos(a)*d,y,dz+sin(a)*d)
  beam(at(.107,0),at(.719,0),.07,.128,brass if j%3==0 else '197ab4',.018,'gold'if j%3==0 else'enamel')
  screw(at(.732,-.117),.333,FR,'gold')
 for j in range(60):
  a=tau*j/60
  bar(at(.803,-.111),at(.778-.026*(j%5==0),-.111),.0065,'fbf3bd',5)
 part('转动中心','圆心离轨道的距离始终为 r。横向位移为 rθ，其中角度 θ 在公式里取弧度。',(ox,-.183,dz),(.027,-.345,.015),'1d6395','steel')
 spindle((ox,-.064,dz),.218,navy)
 part('轮缘点','红点同时随圆心前进、又绕圆心转动。转到半周时它达到最高点，高度为 2r。',(ox,-.239,z0),(-.031,-.361,.169),'bd3422','enamel')
 bar((ox,-.162,dz),(ox,-.162,z0),.026,'f25325',9)
 disk((ox,-.187,z0),.107,.058,'92271f')
 disk((ox,-.222,z0),.083,.026,'ff5424')
 ball((ox,-.244,z0),(.043,.019,.043),'ffe4b5',16,9)
 part('摆线','以红点最开始的接触位置为原点，向右为横轴正向。滚过一周，轨迹起点和终点相隔 2πr。',(-1.623,.17,.608),(.043,.176,.287),'ba611f','resin')
 def path(t,y):return ox+r*(t-sin(t)),y,z0+r*(1-cos(t))
 pipe([path(a,.171)for a in fr(0,tau,168)],.029,'ef8b19',10)
 for j in range(9):
  a=tau*j/8
  ball(path(a,.17),.049,'c05226',13,9)
 for t in range(4):box((0,.169,z0+.135+.422*t),(.012,.018,.204),onyx,.003)
 for x in [ox,-ox]:
  cyl((x,.142,z0),.047,.119,brass,Z,16)
 part('接触点','圆的最低点随时接触轨道。转动半周后，接触位置沿轨道移动了半个圆周长。',(ox,-.213,z0-.176),(.017,-.073,-.116),'057359','resin',minor=True)
 facet([(ox,z0-.04),(ox-.121,z0-.224),(ox+.121,z0-.224)],-.201,.062,'16d0ae','096f6e')
 o.variant=0
 o.study('参数方程 圆的滚动 摆线 旋轮线 轨迹 圆周长 旋转 平移','半径为 r 的圆向右无滑动滚动一周，圆心向右移动多少？','x = r(θ − sin θ)，y = r(1 − cos θ)',
 ['2πr','πr','2r'],
 '滚动一周相当于把圆周沿着直轨展开。圆心前进一个圆周长，轮缘上的标记点走出一拱摆线。这里 θ 用弧度表示。',
 first=3,layers=False,controls=[slider('roll','滚动角度',0,360,128,1,'°')],presets=[['初始接触',dict(roll=0)],['最高位置',dict(roll=180)],['一周后',dict(roll=360)]],steps=['确认红点从左端的接触位置出发。','向右拖动滚动圆，比较红点、圆心和接触点的轨迹。','停在半周和一周，比较红点高度与圆心位移。'],hint='横向拖动车轮 · 点击红点看坐标 · 可演示滚动一周')
 o.export()



def ruledTower():
 o=museum('ruledTower','直线织出的双曲面','高中','立体几何',(.346,.424,1),1.026,True)
 r=1.731;H=1.739
 part('固定底圈','底圈保持不动。蓝、橙两组线段的下端均匀落在圆周上。',(-.632,-1.68,-H),(.034,.073,-.203),'255679','enamel')
 for z,u,t,c in [(-2.073,2.186,.197,coal),(-1.966,2.173,.038,brass),(-1.921,2.14,.082,navy),(-1.859,1.933,.064,'497983')]:
  cyl((0,0,z),u,t,c,n=108,b=.023)
 ring((0,0,-1.791),r,.067,brass,112,9,kind='gold')
 for i in range(48):
  t=i*pi/24
  for rr in [1.992,2.061]:
   box((rr*cos(t),rr*sin(t),-1.869),(.064,.021,.012),ivory if i%4 else brass,.004,rot(z=t))
  if i%2==0:hub((r*cos(t),r*sin(t),-H),.054)
 part('转动上圈','拖动上圈改变偏转角。上端相对下端越偏，腰部越细。为显示两族直线，上端沿圆周向相反方向转动。',(.151,1.732,H),(.069,.022,.369),'156f8f','enamel')
 for z,b,w,c,k in [(1.739,r,.059,'caa149','gold'),(1.861,r,.087,navy,'enamel'),(1.945,r,.021,brass,'gold')]:
  ring((0,0,z),b,w,c,114,11,kind=k)
 for i in range(24):
  t=i*tau/24
  q=V((r*cos(t),r*sin(t),H))
  cyl(q,.064,.112,lemon,n=16,b=.012)
  screw(q+Z*.201,.537,kind='gold')
 for side in [1,-1]:
  c='1689c3' if side>0 else 'ec7d24'
  a=-1.571+(.524 if side==1 else -.785)
  part('蓝色母线' if side>0 else '橙色母线','这一组每一根都是直线段。注意端点都在圆周上，整组直线共同描出弯曲的面。' if side>0 else '用相反的偏转角得到另一组直线。两个方向的直线能落在同一个曲面上。',(r*cos(a),r*sin(a),side*.687),(side*.27,.04,.087),c,'resin')
  for j in range(24):
   angle=tau*j/24;u=r*cos(angle);v=r*sin(angle)
   bar((u,v,-H),(u,v,H),.026,c,12)
   for z in [-H+.079,H-.079]:
    cyl((u,v,z),.044,.125,'165568'if side==1 else 'b24117',n=12)
 part('腰圆','等高的一圈中点组成最小的截圆。若底圈半径为 R、偏转角为 θ，腰圆半径是 R cos(θ/2)。',(0,-r,0),(.049,-.199,.056),'ae451b','gold')
 ring((0,0,0),r,.037,'ffb72b',100,9)
 for s in [-1,1]:
  bar((.037*s,0,0),(r*s,0,0),.014,'d85423',9)
  hub((r*s,0,0),.074,'ffad21')
 part('中心轴','上下两圆共用同一根垂直轴。转动时它们之间的高度保持不变。',(0,0,.836),(.017,.01,.043),'525767','steel',minor=True)
 dash((0,0,-H),(0,0,H),20,.013,'5f6c82')
 hub((0,0,0),.061,ruby,'resin')
 o.variant=0
 o.study('直纹面 单叶双曲面 母线 圆截面 余弦 空间想象','上圈和下圈半径都为 2，顶点相对底点偏转 120° 时，腰圆半径是多少？','r = R cos(θ/2)',
 ['1','√3','2'],'从上方看，线段中点是圆上一条弦的中点。它与圆心的距离为 R cos(θ/2)，代入 θ=120° 得 1。',
 first=4,layers=False,controls=[slider('twist','相对偏转',0,150,111,1,'°'),menu('family','母线显示',['两组','只看蓝线','只看橙线'])],
 presets=[['直立圆柱',dict(twist=0,family=1,part=2)],['一组母线',dict(twist=95,family=1,part=2)],['半径减半',dict(twist=120)]],steps=['把偏转调到 0°，观察竖直的线段。','向右拖动上圈，确认蓝线依然笔直。','显示两组母线，转到顶视角检查腰圆半径与弦的关系。'],hint='横拖上圈改变角度 · 拖动空白处旋转 · 对照腰圆')
 o.export()

def cavalieri():
 o=museum('cavalieri','祖暅原理 · 等高截面与体积','高中','立体几何',(.475,.487,1),1.033,True)
 d=1.682;r=1.042;step=.118;H=step*24
 for j,x in enumerate([-d,d]):
  part('直柱体' if not j else '斜柱体','薄片竖直堆叠。每一层都与底面平行，半径相同。' if not j else '拖动上部改变每层的水平偏移。各水平薄片大小不变，整体变斜。这里只以有限层片示意连续的几何体。',(x,-.842,.622),(-.234 if not j else .209,0,.105),'1169bc' if not j else '07826a','resin')
  for i in range(24):
   h=(i+.5)*step-H*.5
   c=mix(*(['1669b4','68ccf4'] if not j else ['057a76','33dcc3']),.17+.627*i/24)
   cyl((x,0,h),r,step*.991,c,n=44,b=.011)
   ring((x,0,h-step*.317),r,.006,tint(c,1.195),45,5)
 for j,x in enumerate([-d,d]):
  part('左侧截面' if not j else '右侧截面','切面平行于底面，所截得的圆半径为 2 个单位，面积为 4π。'if not j else '与左侧保持同一高度。两截面全等、面积相等，随选取高度改变时仍相等。',(x,-1.061,0),(0,-.37,.425),'c56b1e','enamel',minor=(j==1))
  cyl((x,0,0),r+.035,.058,lemon,n=70,b=.008)
  ring((x,0,0),r+.048,.039,'ff8427',84,8)
  bar((x-r,.001,.029),(x+r,.001,.029),.015,'b05021',8)
 part('高度标尺','两柱体的垂直高度都为 6。右边的斜长会变，垂直高度不会随侧移改变。',(0,-.095,.123),(.068,-.094,.024),'a46618','steel')
 box((0,.022,0),(.171,.223,H+.074),navy,.031)
 for j in range(25):
  h=-H*.5+j*step
  box((-.038 if j%4 else 0,-.091,h),(.086 if j%4 else .174,.016,.017),lemon if not j%4 else ivory,.004)
 for h in [-H*.5,H*.5]:
  box((0,0,h),(.226,.224,.054),brass,.011)
 part('水平标记','标记左右两侧的同一高度。向上和向下移动它，比较一系列截面。',(0,-.161,0),(.033,.029,.119),'b2371c','enamel',minor=True)
 box((0,-.131,0),(.243,.064,.126),ruby,.019)
 box((0,-.173,0),(.181,.021,.018),ivory,.007)
 part('水平底座','底面所在的平面共面。相同高度处的截面积逐层相等，便能比较整个体积。',(-.721,-1.131,-1.562),(.02,.03,-.211),'314964','enamel',minor=True)
 baseFrame((.322,.077,-1.605),6.683,2.542)
 for x in [-d,d]:
  ring((x,0,-H*.5),r+.022,.027,'d1962b',57,7,Z,kind='gold')
 o.variant=0
 o.study('祖暅原理 体积 斜圆柱 平行截面 等积 剪切','把右侧每层圆片水平错开，层数和每层厚度不变，左右两边的体积关系是什么？','等高处截面积处处相等 ⇒ 体积相等',
 ['体积相等','右侧更大','右侧更小'],
 '两个几何体夹在同一对平行平面之间。用平行于它们的平面去截，若每一高度的截面积相等，则体积相等。模型的 24 片代表连续柱体的分层。',
 first=2,layers=False,controls=[slider('slant','水平侧移',0,100,71,1,'%'),slider('slice','截面高度',0,6,3.5,.25),menu('peel','观察方式',['全部层片','显示切面'])],presets=[['上下对齐',dict(slant=0,slice=4)],['底部截面',dict(slant=89,slice=1,peel=1)],['高处截面',dict(slant=100,slice=5.5,peel=1)]],steps=['把两个截面同步调整到任意高度。','水平拖动右侧柱体，只改变它的侧移。','选择「显示切面」，将截面从下移到上，对照两圆是否等大。'],hint='上下拖动截面 · 横向拖动右侧柱体 · 双击单独看截面')
 o.export()



def mobiusWalk():
 o=museum('mobiusWalk','莫比乌斯带 · 一只蚂蚁的两圈','初中','几何',(.181,.827,1),1.016)
 R0=2.029;w=.803
 def strip(t,s,n=0):
  a=t*.5;r=R0+s*cos(a)-n*sin(a)
  return V((r*cos(t),r*sin(t),s*sin(a)+n*cos(a)))
 part('半扭转纸带','把长条纸的一端旋转半圈，再和另一端接合，得到一张连续的单侧曲面。转动模型看看接合处。',strip(1.738,-.32),(-.015,.011,-.063),'067d96','pearl')
 for k in [-1,1]:
  def shade(u,v):
   t=u*tau
   return mix('0c53a4','25cfb0',unit(.481+.372*sin(t-.663)+.112*cos(t*4+v*7)+.106*abs(v-.5)))
  grid(154,21,lambda u,v:strip(tau*u,w*(2*v-1),k*.031),shade,False,k<0)
 for side in [-1,1]:
  grid(156,3,lambda u,v:strip(tau*u,side*w,.062*v-.031),'104e78',False)
 part('唯一的边界','从金色边缘任意位置出发，沿边一直走，不跨越纸带，可以遍历全部边缘。',strip(3.087,w),(.048,.038,.087),'aa671b','gold')
 pipe([strip(t,w)for t in fr(0,2*tau,289)[:-1]],.045,'ffbf48',10,True)
 for i in range(108):
  t=2*tau*i/108;q=strip(t,w)
  if i%6==0:ball(q,.057,'ffdb43',9,6)
 part('白色中线','沿中线走一圈就会回到相同的中线位置。仔细看蚂蚁朝向纸带外侧的方向，走两圈才回到最初姿态。',strip(2.638,0,.04),(-.048,-.036,.071),'225c86','enamel',minor=True)
 for j in range(112):
  t=2*tau*j/112
  pipe([strip(t+u,0,.039)for u in fr(.007,.077,4)],.016,'fff9cd',7)
 for i in range(12):
  t=2*tau*i/12+.263
  for s in [-1,1]:pipe([strip(t-.059,.068*s,.042),strip(t,0,.042)],.012,ivory,7)
 part('行走的蚂蚁','蚂蚁始终贴着同一张纸面前进。第一圈结束时它跑到了原处的背面，第二圈结束时才恢复起初的姿态。',(R0,-.049,.378),(.025,-.266,.297),'a63f20','resin')
 P=lambda x,y,z:V((R0+x,y,z))
 mahogany='7f2812';copper='ae4223';ony='32232d'
 ball(P(0,-.255,.202),(.187,.219,.18),lambda u,v:mix(mahogany,'dd571f',.28+.214*cos(34*u)*sin(10*v)),27,15)
 for y,r in [(-.31,.181),(-.382,.152)]:
  ring(P(0,y,.203),r,.013,'7a2917',22,7,Y)
 ball(P(0,-.065,.211),(.077,.112,.068),ony,15,9)
 ball(P(0,.039,.243),(.146,.167,.136),mahogany,24,14)
 ball(P(0,.26,.259),(.188,.185,.173),copper,28,16)
 for s in [-1,1]:
  ball(P(.115*s,.372,.29),(.079,.08,.088),ony,17,11)
  ball(P(.144*s,.411,.346),.021,'fffbea',11,8)
  curve([P(.063*s,.32,.379),P(.085*s,.451,.49),P(.17*s,.487,.569),P(.242*s,.542,.592)],lambda t:.024-.013*t,mahogany,8,4)
  ball(P(.245*s,.54,.592),.035,'ff961a',10,7)
  for j in range(3):
   y=-.086+.093*j
   a=P(s*.066,y,.221);b=P(s*(.262+.093*(j==1)),y+(j-1)*.115,.232)
   m=s*(.377+.079*(j==1));v=y+(j-1)*.197
   q=P(m,v,.045);z=P(m+.064*s,v+.021,.038)
   for u1,u2,r in [(a,b,.03),(b,q,.026),(q,z,.029)]:
    bar(u1,u2,r,ony,8);ball(u2,r*1.23,ony,9,6)
  conePt=P(.061*s,.436,.209)
  curve([conePt,P(.036*s,.479,.226),P(.013*s,.478,.233)],lambda t:.019-.013*t,mahogany,6,4)
 part('起点标志','两端相接处用亮色横线标明。在一圈和两圈处暂停，转到侧面或背面验证方向。',strip(0,.461,.044),(.167,.047,.087),'ac671c','wax')
 for k in [-1,1]:
  for a,c in [(-.041,'ffd851'),(0,'fffbd5'),(.041,'f38e37')]:
   bar(strip(a,-w+.03,k*.04),strip(a,w-.03,k*.04),.029,c,8)
 o.variant=0
 o.study('莫比乌斯带 纸带 曲面 拓扑 单侧曲面 边界','沿中线方向向前走，蚂蚁绕中心孔一周回到起点附近，此时它与开始时的姿态有什么区别？','一条边界 · 走两圈恢复原姿态',
 ['相对起点的上下朝向反了','位置移到另一条边界上','原姿态完全不变'],
 '纸带在接合前扭转了 180°，走一圈时上下的局部方向反转，再走一圈后才恢复。沿边界行走也能验证这里只有一条边界。',
 first=3,layers=False,controls=[slider('march','绕行角度',0,720,66,1,'°'),menu('clearStrip','纸带显示',['实色纸带','透明观察'])],presets=[['从起点出发',dict(march=0)],['刚好一圈',dict(march=360,clearStrip=1)],['刚好两圈',dict(march=720)]],steps=['从亮色接合线出发，沿着白色中线跟踪蚂蚁。','走一圈后转到纸带背面，也可以切换到透明观察。','再走一圈，比较姿态，并沿金色边界追踪一圈。'],hint='拖动蚂蚁行走 · 拖动空白处旋转 · 双击看局部')
 o.export()



def netsOfCube():
 # Generate all free hexominoes. Only trees whose 90 degree hinges
 # carry the squares into six different normal directions form a cube.
 walk=((1,0),(0,1),(-1,0),(0,-1))
 def norm(q):
  x=min(i for i,j in q);y=min(j for i,j in q)
  return tuple(sorted((i-x,j-y) for i,j in q))
 def allWays(t):
  return {norm([(x*s,y*b)if k else(y*s,x*b)for x,y in t])for k,s,b in itertools.product((0,1),(-1,1),(-1,1))}
 def basic(q):return min(allWays(q))
 blocks={((0,0),)}
 for i in range(5):
  blocks={basic(q+((x+a,y+b),))for q in blocks for x,y in q for a,b in walk if (x+a,y+b)not in q}
 nets=[]
 for t in sorted(blocks):
  arr=max(allWays(t),key=lambda p:(max(v[0]for v in p),p))
  def nbs(a):return [(a[0]+i,a[1]+j)for i,j in walk if(a[0]+i,a[1]+j)in arr]
  if sum(len(nbs(a))for a in arr)!=10:continue
  cx=sum(u for u,v in arr)/6;cy=sum(v for u,v in arr)/6
  p=min(arr,key=lambda v:(-len(nbs(v)),(cx-v[0])**2+(cy-v[1])**2))
  tree=[(p,1,2,3,-1,0,0)]
  used={p}
  labels={3:0,-3:5,1:1,-1:4,2:2,-2:3}
  for origin,a,b,c,_,_,_ in tree:
   for q in nbs(origin):
    if q in used:continue
    used.add(q)
    dx=q[0]-origin[0];dy=q[1]-origin[1]
    tree.append((q,c*dx if dx else a,c*dy if dy else b,-dx*a-dy*b,labels[c],dx,dy))
  if len({s[3]for s in tree})!=6:continue
  data=[[labels[c],j,dx,dy]for _,a,b,c,j,dx,dy in tree]
  nets.append(data)
 assert len(nets)==11
 return sorted(nets,key=lambda a:(-sum(d[1]==0 for d in a),a))
def cubeNets():
 o=museum('cubeNets','正方体的 11 种展开图','初中','立体几何',(.257,1.543,1),1.022,True)
 tree=netsOfCube();xy={}
 for i,parent,dx,dy in tree[0]:
  x,y=xy.get(parent,(0,0));xy[i]=(x+dx,y+dy)
 middle=[(min(t[j]for t in xy.values())+max(t[j]for t in xy.values()))/2 for j in [0,1]]
 xy={i:(x-middle[0],y-middle[1])for i,(x,y)in xy.items()}
 spots=[[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(0,0),(1,1)],[(-1,-1),(1,-1),(1,1),(-1,1)],[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],[(s,i)for s in [-1,1]for i in [-1,0,1]]]
 for i,c in enumerate(['1764c2','e59123','188b7d','dc5842','6355c7','1a9bc1']):
  x,y=xy[i]
  opposite=6-i
  part(f'{i+1} 点面',f'这块面与 {opposite} 点面相对。折叠后它们互相平行，不共用棱。试着展开后再找到这对面。',(x+.139,y-.089,.044),(0,.019,.077),c,'enamel',minor=i in [1,2,4])
  box((x,y,0),(.982,.982,.073),tint(c,.793),.034,rounds=4)
  for s in [-1,1]:
   box((x,y,s*.034),(.907,.907,.021),c,.01,rounds=3)
   for a,b in spots[i]:
    cyl((x+a*.246,y+b*.245,s*.048),.078,.011,tint(c,.451),n=19,b=.003)
    cyl((x+a*.246,y+b*.245,s*.055),.068,.015,'f2f9f6',n=25,b=.006,kind='porcelain')
   for k in [0,1]:
    for a in [-1,1]:box((x+.449*k*a,y+.449*(1-k)*a,s*.046),(.876,.009,.008),'e7d89c',.003,rot(z=pi*.5*k),kind='gold')
 o.study('正方体 展开图 相对面 立体图形 空间想象 六面体','在本模型每一种展开方式中，与标有 2 点的面相对的是哪一面？','6 个面 · 12 条棱 · 8 个顶点',
 ['5 点面','3 点面','6 点面'],'本教具把相对两面的点数之和设为 7。折叠过程中各面的连接关系确定，旋转或翻转后相同的展开图只计一次。',
 first=0,layers=False,nets=tree,origins=[xy[i]for i in range(6)],controls=[slider('close','折叠角度',0,90,18,1,'°'),menu('netIndex','展开样式',[f'展开图 {i+1:02d}'for i in range(11)])],
 presets=[['全部摊开',dict(close=0)],['沿棱折起',dict(close=52)],['完全合拢',dict(close=90)]],steps=['选择一种展开图，先猜一对相对面。','向上拖动面片，让各面沿公共棱折起。','转到背面核对，再换相邻关系不同的展开图复查。'],hint='上下拖动面片折叠 · 拖动空白处旋转 · 切换 11 种展开图')
 o.export()



def numeral(at,text,height,c):
 # Bake Blender's built-in outlines into the pigment mesh, no runtime font.
 ob=bpy.data.curves.new('Digit','FONT')
 ob.body=str(text);ob.align_x='CENTER';ob.align_y='CENTER'
 ob.extrude=.009;ob.resolution_u=5;ob.fill_mode='BOTH'
 tmp=bpy.data.objects.new('Digit',ob)
 bpy.context.scene.collection.objects.link(tmp)
 graph=bpy.context.evaluated_depsgraph_get()
 textmesh=bpy.data.meshes.new_from_object(tmp.evaluated_get(graph))
 vs=[v.co.copy()for v in textmesh.vertices]
 x0,x1=min(v.x for v in vs),max(v.x for v in vs)
 z0,z1=min(v.y for v in vs),max(v.y for v in vs)
 k=min(height/(z1-z0),.359/(x1-x0))
 coords=[V(at)+V((v.x-(x0+x1)*.5,-v.z,v.y-(z0+z1)*.5))*k for v in vs]
 geo(coords,[tuple(f.vertices)for f in textmesh.polygons],c,False,kind='print')
 bpy.data.objects.remove(tmp,do_unlink=True);bpy.data.curves.remove(ob);bpy.data.meshes.remove(textmesh)
def pascalPlate():
 o=museum('pascalPlate','杨辉三角 · 系数的递推','高中','代数',(.076,.109,1),.997,False)
 def p(n,k,y=-.149):return V(((k-n*.5)*.689,y,2.524-n*.586))
 def coin(a,r,h,c,d=0):
  x,y,z=a
  cyl((x,y+d,z),r,h,c,FR,32,.014)
 part('数阵底座','第一层记为第 0 行。每一行对应二项式展开的系数，数值关于中间对称。',(-1.697,.131,-.784),(.073,.257,.201),'365378','enamel',minor=True)
 poly=[(-3.28,-2.627),(3.28,-2.627),(.328,2.984),(-.328,2.984)]
 for s,c,h,y in [(1,navy,.337,.466),(.981,brass,.088,.137),(.957,'17496c',.062,.054)]:
  facet([(s*x,s*z)for x,z in poly],y,h,c,'f6bb58'if s>.97 else None)
 baseFrame((0,.198,-2.738),6.883,1.323)
 for n in range(1,9):
  for k in range(n+1):
   if k>0:bar(p(n,k,-.031),p(n-1,k-1,-.031),.017,'70a2ae',7)
   if k<n:bar(p(n,k,-.031),p(n-1,k,-.031),.017,'70a2ae',7)
 for j in range(6):
  for s in [-1,1]:screw((s*(.241+.565*j),-.016,2.69-1.024*j),.427,FR)
 part('数值圆片','直接点击圆片选数。边界都是 1，中间每个数来自它上方相邻两数的和。',p(8,1),(.096,-.331,.034),'215db2','enamel',minor=True)
 coins=[]
 for n in range(9):
  for k in range(n+1):
   num=comb(n,k)
   o.variant=len(coins)
   coins.append([n,k,num])
   a=p(n,k,-.066)
   coin(a,.288,.104,'102f4c')
   coin(a,.272,.077,'dcbb76',-.039)
   coin(a,.244,.064,'ecf7f7',-.071)
   numeral(p(n,k,-.176),num,.247 if num<10 else .215,navy)
 o.variant=None
 part('上方两数','金色轮廓标出上一行相邻的两个数。它们相加得到下方被选中的红圈数。',p(5,2,-.222),(-.102,-.216,.116),'a35118','gold',silent=True)
 for s in [-1,1]:
  q=V((.3445*s,-.182,.586))
  ring(q,.259,.039,'ffb91a',36,8,FR)
  bar(q*.439+V((0,-.114,.011)),q*.561+V((0,-.09,0)),.046,'f18c19',8)
 part('所选系数','红圈是当前项。对照下方的数据，读出行号、从左数的第几项以及对应的系数。',(.174,-.207,-.198),(.084,-.277,-.06),'bc352a','resin',silent=True)
 ring((0,-.189,0),.265,.043,'e94021',40,8,FR)
 part('左右边界','除了最上方的 1，每一行的最左边和最右边都是 1。它们对应各行的第一项和最后一项。',(2.796,-.038,-1.672),(.06,-.361,.076),'228a6a','wax',minor=True)
 for s in [-1,1]:
  for n in range(1,9):
   a=p(n,0 if s<0 else n,-.023)
   a.x+=s*(.349-.008*n)
   ball(a,(.048,.049,.045),'46c5a3',9,6)
 o.variant=0
 o.study('杨辉三角 二项式定理 组合数 递推 奇偶性','规定最上方为第 0 行。第 6 行正中间的 20 是由上一行哪两个数相加得到的？','C(n,k) = C(n−1,k−1) + C(n−1,k)',
 ['10 和 10','6 和 15','5 和 10'],'每一行的两端为 1。内部一个数是它上方相邻两数之和，由此可以逐层写出二项式展开系数。',
 first=3,layers=False,coins=coins,controls=[slider('token','圆片序号',1,len(coins),25),menu('pattern','着色方式',['递推关系','奇数与偶数'])],
 presets=[['边界项',dict(token=22,part=4)],['观察 35',dict(token=32)],['奇偶图案',dict(token=25,pattern=1)]],steps=['点击圆片查看这一项和行号，最上方为第 0 行。','选择一个内部圆片，核对金色两数之和。','切换奇偶着色，观察蓝色奇数与浅色偶数的分布。'],hint='直接点击任意数字 · 金圈相加得到红圈 · 切换奇偶着色')
 o.export()



def sierpinskiSolid():
 o=museum('sierpinskiSolid','四面体分形 · 相似与体积','高中','立体几何',(.677,.894,1),1.054)
 a=4.473;w=a/sqrt(3);h=a*sqrt(2/3);z=-h*.46
 corners=[V((-a*.5,-w*.5,z)),V((a*.5,-w*.5,z)),V((0,w,z)),V((0,0,h+z))]
 def tetra(v,col,k):
  for i,(j,l,m) in enumerate([(0,2,1),(0,1,3),(0,3,2),(1,2,3)]):
   face([v[j],v[l],v[m]],tint(col,[.815,.947,1.044,.893][i]),'enamel')
  for hi in range(3):
   for lo in range(hi+1,4):
    bar(v[hi],v[lo],.028/(1.571**k),mix(col,'fff8d8',.493),7,'pearl')
 def emit(v,c,n,k):
  if n==0:
   tetra(v,c,k);return
  for i in range(4):
   emit([lerp(v[i],q,.5)for q in v],mix(c,['6fc8ff','eab14d','71d0a8','2869be'][i],.137),n-1,k)
 for i,(p,c)in enumerate(zip(corners,['146ac8','d3561b','098c7c','8968cc'])):
  note=['同一个角上保留的小四面体，棱长都是上一级的二分之一。','相似比为二分之一，每个小四面体的体积是母体的八分之一。','四个角各保留一块。比较它们的大小与形状，中央空出了一个八面体。','对每个保留的小四面体重复相同的操作，每增加一级，小四面体数量乘以 4。'][i]
  part(['左下角','右下角','后侧角','顶角'][i],note,lerp(p,V((0,-.414,.216)),.16),p*.223,c,'enamel',minor=i==2)
  for k in range(4):
   o.variant=k;emit([lerp(p,q,.5) for q in corners],c,k,k)
 o.variant=None
 mid=[lerp(corners[i],corners[j],.5) for i,j in itertools.combinations(range(4),2)]
 part('中央八面体','第一次分割时，连接六条棱的中点，中央去掉一个正八面体。留下四个全等的小四面体，体积之和为原来的一半。',mid[0],(.143,-.083,.057),'976613','ice')
 def connect(i,j):return (mid[i]-mid[j]).length<.501*a
 for i,j in itertools.combinations(range(6),2):
  if connect(i,j):bar(mid[i],mid[j],.0215,lemon,7,'gold')
 for i,j,k in itertools.combinations(range(6),3):
  if all([connect(i,j),connect(i,k),connect(j,k)]):face([mid[i],mid[j],mid[k]],lemon)
 o.variant=0
 o.study('相似比 分形 递推 体积比 数列 四面体 迭代 正八面体','每个小四面体都继续一分为四并去掉中间部分。第二次分割后一共保留几个小四面体？','第 n 级有 4ⁿ 个，体积之和为原体积的 (1/2)ⁿ',
 ['16 个','8 个','64 个'],'每一步的棱长缩为原来的一半，小四面体数量扩大为 4 倍。保留的体积占上一级的 4 × (1/2)³ = 1/2。',
 first=3,layers=True,layerName='四角分离',controls=[slider('levelN','分割级数',1,4,2),menu('centerCut','第一层空隙',['隐藏八面体','显示八面体'])],presets=[['初次分割',dict(levelN=1,centerCut=1,part=4)],['分两次',dict(levelN=2)],['分四次',dict(levelN=4)]],steps=['先分一次，旋转观察中心空隙的形状。','拉开四个角，比较小四面体与原四面体。','连续增加分割级数，观察数量和体积之和怎样变化。'])
 o.export()
def parabolaMirror():
 o=museum('parabolaMirror','抛物面反射 · 焦点与平行线','高中','几何',(.39,.376,1),1.057,True)
 # Opening along +X. y²+z²=4p(x-x0), p=1.351; surface normal is analytical.
 x0=-2.288;focus=1.351;w=2.035
 def P(t,a,back=0):
  u=t*w
  return V((x0+u*u/(4*focus)-back,u*cos(a),u*sin(a)))
 part('抛物面','以抛物线为母线绕对称轴旋转形成这个曲面。沿着母线观察，越靠外，曲面离顶点所在平面越远。',P(.881,2.372),(-.347,.016,.066),'235897','steel')
 grid(116,41,lambda u,v:P(v,u*tau),lambda u,v:mix('90c9dd','fcfbf5',unit(.39+.127*cos(61*u)+.154*cos(tau*v*12)+.2*v)),True,True)
 grid(76,26,lambda u,v:P(v+.001,tau*u,.091),lambda u,v:mix('154970','4289ac',.441+.356*cos(tau*u*12)))
 for j in range(12):
  a=tau*j/12
  pipe([P(t,a,.137)for t in fr(.079,1,31)],.049,navy,9)
  pipe([P(t,a,-.006)for t in fr(0,1,31)],.009,'a0b3b1',6)
  for q in [.238,.503,.772,.962]:
   v=P(q,a,-.009)
   ball(v,.018,'426e91',12,6)
 for d,r,c in [(0,.035,'e7c15e'),(.064,.078,navy)]:pipe([P(1,a,d)for a in fr(0,tau,113)[:-1]],r,c,10,True)
 part('对称轴','中心虚线经过曲面顶点和焦点。只有与这条轴平行的入射光，才按理想反射关系会聚于焦点。',(.929,0,0),(.285,.121,-.095),'285871','resin',minor=True)
 dash((x0,0,0),(2.604,0,0),24,.014,'2b5e7d')
 part('焦点 F','光线与轴平行入射，经理想抛物面反射后都经过焦点。沿任意一个经过轴的平面剖开，都能看到抛物线。',(x0+focus,0,0),(.319,-.226,.239),'d53c20','enamel')
 hub((x0+focus,0,0),.11,'e7371b','resin')
 ring((x0+focus,0,0),.167,.016,'e96724',34,7,X)
 part('平行入射线','黄色线平行于对称轴。拖动光束改变它离轴的距离，观察与曲面交点位置的变化。',(1.923,-.813,1.41),(.012,-.047,.124),'b2720a','resin')
 for i in range(8):
  a=tau*i/8;q=P(.77,a)
  bar(q,(2.323,q.y,q.z),.022,'f6b61b',9)
  cyl((1.542,q.y,q.z),.077,.239,'d88a0f',-X,13,.005,.003)
 part('反射线','橙色线段表示反射方向。改变入射高度，沿橙色线追踪，交汇点仍为同一个 F。',(-1.46,-.803,0),(.197,-.11,-.12),'b33d13','resin')
 F=V((x0+focus,0,0))
 for i in range(8):
  a=tau*i/8;q=P(.77,a)
  bar(q,F,.025,'fb4f19',10)
  cyl(lerp(q,F,.417),.067,.178,'f04718',F-q,14,.007,.004)
  hub(q,.053,'ec3a25','resin')
 part('支架','模型只表示轴线、抛物面和光路的几何关系。支架用于保持反射面位置。',(-2.53,0,-1.418),(-.191,.014,-.233),'2c526e','enamel',minor=True)
 baseFrame((-1.587,.001,-2.314),2.781,1.463)
 box((-2.523,0,-1.095),(.213,.269,2.07),navy,.062)
 bar((-2.546,0,0),(x0,0,0),.186,'e09b2f',23,'gold')
 for y in [-.271,.271]:bar((-2.528,0,-1.281),(-2.204,y,-2.16),.044,brass,12,'gold')
 spindle((-2.519,-.091,-.053),.277,denim)
 o.study('抛物线 焦点 抛物面 反射性质 准线 卫星天线','对于理想抛物面，哪类入射光经反射后都通过焦点？','y² + z² = 4px，焦点为 (p, 0, 0)',
 ['平行于对称轴的光','平行于准线的任意光','从侧面任意入射的光'],
 '以顶点为坐标原点，轴为 x 轴。取过轴的剖面，利用抛物线的反射性质，可知平行于轴的光反射后会聚于焦点。',
 first=2,layers=False,controls=[slider('heightRay','入射半径',.444,1.936,1.567,.001),menu('rays','光束显示',['空间光束','轴向剖面'])],presets=[['接近中心',dict(heightRay=.684)],['边部入射',dict(heightRay=1.921)],['两条光线',dict(rays=1,part=4)]],steps=['确认黄色光束与轴线平行。','拖动光束，寻找橙色反射线的交点。','切到轴向剖面，观察两侧光线的对称关系。'],hint='上下拖动黄色光束 · 旋转观察焦点 · 点击查看说明')
 o.export()



def triangleCenters():
 o=museum('triangleCenters','三角形四心 · 动态作图仪','初中','几何',(.061,.102,1),1.024,False)
 a=1.68;z=-.698
 A=V((-a,0,z));B=V((a,0,z));C=V((-.737,0,1.759))
 part('定位盘','底边 AB 的中点是横向零点，底边向上为纵轴正向。数值按盘上长度单位显示。',(-2.588,.16,-1.516),(.027,.083,-.042),'375975','enamel',minor=True)
 plateFace((0,.29,0),6.281,5.915,.196,'224563','e5b340','eaf1ee')
 baseFrame((0,.208,-3.024),6.137,1.227)
 for j in range(-9,10):
  x=.3*j
  bar((x,.081,-2.714),(x,.081,2.697),.0044,'bed2d8',6,'print')
  if -.1<z+x+2.639:bar((-2.868,.081,z+x),(2.868,.081,z+x),.0044,'bbced4',6,'print')
 for j in range(27):
  a0=(j-13)*.2
  bar((a0,.059,z-.027),(a0,.059,z+.027),.007,onyx,6,'print')
 part('底边 AB','两个蓝色端点固定，拖动绿色的 C 点改变顶角。选择垂心时，可以试着把顶角拖成钝角。',(-1.652,-.105,z),(-.026,.043,.011),'176cc2','enamel')
 beam(A,B,.056,.097,'2066af',.02)
 for v in [A,B]:spindle(v-Y*.127,.136,denim)
 part('活动点 C','拖动顶点，改变三角形的形状。重心与内心总在内部，外心和垂心的位置与三角形的角有关。',C-Y*.139,(.032,-.066,.104),'098153','enamel')
 spindle(C-Y*.114,.154,'009776')
 part('两条斜边','比较 AC 和 BC 的长短。把顶点移到底边中垂线上，观察等腰三角形各中心的位置。',C.lerp(B,.51),(.099,-.057,.062),'127982','enamel',minor=True)
 for j,v in enumerate([A,B]):
  o.variant=j
  beam(v,C,.049,.094,'098587',.017,'enamel')
 o.variant=None
 part('三条辅助线','重心看中线，内心看角平分线，外心看三边的垂直平分线，垂心看三条高所在的直线。',(-.174,.021,.249),(.039,-.097,-.037),'195ca5','resin',minor=True)
 for i in range(3):
  o.variant=i
  dash((0,0,0),(1,0,0),14,.011,'1674be')
 o.variant=None
 part('交点','所选三条直线的交点。选择不同的中心，比较到边、到顶点的距离，以及交点在图形内外的位置。',(0,-.137,.196),(.01,-.222,.037),'c53a1c','resin')
 spindle((0,-.154,0),.115,ruby)
 disk((0,-.28,0),.056,.029,'ff441b')
 part('辅助圆','内切圆分别与三边相切，圆心是内心。外接圆通过三个顶点，圆心是外心。',(-1.103,.021,-1.351),(0,-.117,.073),'ae6b11','resin',minor=True)
 ring((0,.013,0),1,.014,'e7911c',126,8,FR)
 o.variant=0
 o.study('重心 外心 内心 垂心 圆 角平分线 垂直平分线 中线 高','要找一个到三角形三个顶点距离相等的点，需要作哪组直线？','外心到三顶点等距 · 内心到三边等距',
 ['三条边的垂直平分线','三条中线','三条内角平分线'],
 '线段的垂直平分线上的点到两端点等距，因此三边垂直平分线交于外心。三条内角平分线交于内心，三条中线交于重心，三条高所在直线交于垂心。',
 first=5,layers=False,controls=[menu('which','中心类型',['重心','内心','外心','垂心'],2),slider('apexX','顶点横向',-1.26,1.26,-.74,.01),slider('apexY','底边上的高',1.43,2.85,2.46,.01)],presets=[['等腰三角形',dict(apexX=0,apexY=2.14)],['顶角为直角',dict(apexX=0,apexY=1.68,which=3)],['顶角为钝角',dict(apexX=.13,apexY=1.45,which=2)]],steps=['选择外心，确认辅助圆通过三个顶点。','拖动绿色手柄，检查圆与三角形保持的关系。','选择其他中心，比较哪些可能移到三角形外。'],hint='拖动绿色顶点 · 点击交点切换四心 · 双击观察部件')
 o.export()


# METHODS
if __name__=='__main__':
 for f in [trammel, circleComb, squareProof, rollingWheel, ruledTower, cavalieri, mobiusWalk, cubeNets, pascalPlate, sierpinskiSolid, parabolaMirror, triangleCenters]:
  if active(f.__name__):f()
 publish('math','MathematicalMachines','models-')

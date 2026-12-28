"""Materials: working demonstrations of structure and properties.
The specimen groups retain chemical identity in compact layer and exploded views.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chemistry import *
from mathutils import Matrix
from machines import wheel as cog
from laboratories import grooved
from benches import lcdFrame
def sphereMark(v,r,col,d='ffffff',plus=False):
 atom(v,r,col,23,14)
 mark(V(v)-Y*(r+.006),-Y,r*.363,plus,d,r*.049)

def bondGallery():
 o=glasswork('bondGallery','离子键与共价键','微观','高中',(.145,.219,1),1.035)
 base=V((-1.807,0,.081))
 part('离子晶体','蓝色钠离子和绿色氯离子交替排列。晶体内的结合来自离子间的静电作用，不把相邻的一对当成独立小分子。',base+V((-.741,-.787,.802)),(-.391,.017,.202),teal,'porcelain')
 for s in product([-1,0,1],repeat=3):
  v=base+.757*V(s)
  if not any(s):continue
  if sum(s)%2:sphereMark(v,.408,chloride,plus=False)
  else:sphereMark(v,.291,sodium,plus=True)
 part('中心阳离子','点击中心钠离子，可在完整晶格和最近邻观察之间切换。黄色短线只是定位标记，不表示分子内的共价键。',base,(0,-.186,.025),'145dbe','porcelain',minor=True)
 sphereMark(base,.313,sodium,plus=True)
 for d in [X,-X,Y,-Y,Z,-Z]:join(base,base+.707*d,.035,gold,11,'gold')
 part('氢分子','两个氢原子的电负性相同，成键电子对对称分布。短棒表示 H—H 非极性共价键。',(2.49,-.164,1.036),(.157,0,.248),'236891','porcelain')
 for s in [-1,1]:atom((1.768+.669*s,0,1.058),.429,pearl,34,23)
 join((1.099,0,1.058),(2.436,0,1.058),.114,sil2)
 part('氯化氢分子','氯对共用电子的吸引更强。H 端带部分正电，Cl 端带部分负电。球的大小及电子位置只是示意。',(2.642,-.429,-.776),(.201,.048,-.251),moss,'porcelain')
 atom((.874,0,-.763),.412,pearl,36,22)
 atom((2.634,0,-.763),.649,chloride,43,28)
 join((.874,0,-.763),(2.634,0,-.763),.123,sil2)
 part('共用电子对','每组两颗橙色小球是路易斯模型中的一对成键电子。对比它们相对两核中点的位置，不把小球理解成静止的电子。',(1.869,-.241,-.619),(0,-.132,.122),'ab570d','gold')
 for x,z in [(1.768,1.058),(1.902,-.763)]:
  for s in [-1,1]:atom((x,-.173,z+.146*s),.107,'f1801b',23,16,'gold')
 part('电子云示意','半透明外形强调共用电子分布。氯化氢中共用电子对偏向氯原子一边。选择不同显示方式，对照上、下两幅。',(1.667,-.33,1.322),(0,.194,.073),'2261af','ice',minor=True)
 for x,z,s,t,c in [(1.768,1.058,1.204,.531,'83cbed'),(1.895,-.763,1.523,.732,'5bced0')]:
  def cloud(u,v):
   a=tau*u;k=pi*(v-.5);b=t*cos(k)*(.784+.32*sin(k)**2+(0 if z>0 else .246*sin(k)))
   return (x+s*sin(k),b*cos(a),z+b*sin(a))
  grid(43,34,cloud,c,kind='ice')
 part('偏移方向','箭头只表示共用电子对偏向氯的一侧。它并不表示氢原子把电子完全转移给了氯原子。',(1.43,-.17,-.021),(.367,-.093,.059),'b54e2c','enamel',minor=True)
 tinyArrow((.934,-.04,-.067),(2.454,-.04,-.067),.035,'ce591e','enamel')
 for s in [-1,1]:bar((1.032,-.04,-.067),(1.032,-.04,-.067+s*.122),.028,'ce591e',13,'enamel')
 o.study('离子键 共价键 化学键 极性 氯化氢 氢气 氯化钠','氯化氢和氢气分子中，哪一条关于共用电子对的说法正确？','H—H 为非极性共价键，H—Cl 为极性共价键。NaCl 晶体中没有独立的两原子分子。',['HCl 中共用电子对偏向氯','H₂ 中共用电子对偏向其中一个氢','HCl 的共用电子对完全转移给氯'],'HCl 的两原子吸引成键电子能力不同。电子分布偏向氯，但仍为共用。相同氢原子之间的共用电子对不偏向任何一端。',
 first=3,layers=False,controls=[select('densityView','电子表示',['电子对','电子云','重叠对照'],2),select('latticeCore','中心观察',['完整','透视'])],presets=[['两组成键电子',dict(densityView=0,part=4)],['中心钠离子',dict(latticeCore=1,part=1)],['云图',dict(densityView=1,part=5)]],
 hint='点电子对切换云图 · 点左侧晶体透视 · 拖动旋转',steps=['点左侧晶体，找出蓝色钠离子与邻近氯离子。','在右侧观察两组橙色电子对，比较其位置。','切换成半透明电子云图，解释极性与非极性。'])
 o.export()
def waterBridge():
 o=glasswork('waterBridge','氢键 · 两个水分子','微观','高中',(.192,.341,1),1.136)
 a=V((-1.722,0,.0));b=V((1.591,0,0))
 arm=1.143
 h0=a+X*arm
 ang=radians(104.5)
 h1=a+V((cos(ang),.293*sin(ang),sin(ang)*.9561))*arm
 ang2=radians(52.25)
 h2=b+V((cos(ang2),-.734*sin(ang2),.679*sin(ang2)))*arm
 h3=b+V((cos(ang2),.734*sin(ang2),-.679*sin(ang2)))*arm
 part('供体水分子','左侧水分子的一颗氢与氧以共价键相连。这个氢还能与邻近水分子的氧形成氢键。',a,(0,0,0),ruby,'porcelain')
 atom(a,.598,red,46,28)
 atom(h1,.35,pearl,32,20)
 bond(a,h1,.112,ruby,sil2)
 part('参与氢键的氢','这个氢同时靠近两个氧。左边的实线是分子内 O—H 键的一部分，右边的虚线示意分子间氢键。',h0,(0,0,0),'256ca1','porcelain')
 atom(h0,.37,pearl,34,22)
 part('分子内共价键','实线表示同一个水分子内的氧和氢之间的共价键。拉开两个分子时，这根键并不跟着拉长。',a*.425+h0*.575,(0,0,0),'3b5e72','steel',minor=True)
 bond(a,h0,.115,ruby,sil2)
 part('受体水分子','右侧氧原子可以用孤电子对参与氢键。水平拖动右边的水分子，比较实线和虚线。',b,(.425,0,0),ruby,'porcelain')
 atom(b,.612,red,48,28)
 for h in [h2,h3]:
  atom(h,.37,pearl,35,21);bond(b,h,.112,ruby,sil2)
 part('分子间氢键','青色虚线连接一个分子的氢和另一个分子的氧。这里用逐渐淡出的虚线表示分子拉远后相互作用减弱，不以虚线长短判断真实键能。',(.303,0,0),(.272,0,0),teal,'resin')
 dashed(h0+X*.309,b-X*.523,7,.053,'079eaa')
 part('孤电子对','右侧氧上用成对的橙色点标出两个孤电子对。点的位置是空间示意，并非电子运动轨迹。',b+V((-.658,0,.199)),(.471,-.128,.209),'b05615','gold',minor=True)
 for p in [b+V((-.652,-.195,.115)),b+V((-.187,-.511,-.423))]:
  for s in [-1,1]:atom(p+V((.008,.031,.112*s)),.084,'ffba3b',16,10,'gold')
 part('电子分布','蓝色外层是水分子所占空间的近似示意。演示间距和轮廓只用于分辨分子内外。',(-2.322,-.201,-.456),(0,0,0),'277faf','ice',minor=True)
 for k,(v,i,j)in enumerate([(a,h0,h1),(b,h2,h3)]):
  o.variant=k
  for p,r in [(v,.813),(i,.531),(j,.531)]:ball(p,r,'4aa8dc',28,18)
 o.variant=None
 o.study('水 氢键 共价键 孤电子对 分子间作用力 受体 供体','把两个水分子拉开，首先明显减弱的是图中的哪种作用？','O—H···O 中实线代表分子内共价键，虚线代表分子间氢键。',['水分子之间的氢键','水分子内的 O—H 共价键','氧原子核内的作用'],'分子间的相对距离增加，分子间氢键会明显减弱。水分子内部的 O—H 键不因此变成两条分子间的键。',
 first=4,layers=False,controls=[slider('apart','拉开距离',0,100,4,'%'),select('envelope','空间外形',['隐藏','显示']),select('pairs','孤电子对',['隐藏','显示'],1)],presets=[['两分子分离',dict(apart=100,part=3)],['空间对照',dict(envelope=1,part=6)]],steps=['数出两个水分子里的氧原子和氢原子。','拖动右侧水分子，留意虚线与实线各怎样变化。','开启空间外形，比较分子内部与分子之间的连接。'],hint='横拖两分子分离 · 点击虚线观察变化 · 拖空白转动')
 o.export()

def dispersionPair():
 o=glasswork('dispersionPair','氩原子 · 瞬时偶极与色散力','微观','高中',(.302,.276,1),1.086)
 for j,s in enumerate([-1,1]):
  x=1.623*s
  part('瞬时偶极' if not j else '诱导偶极','电子分布在某一瞬间可能偏向一侧，使原子出现瞬时偶极。整个氩原子仍不带净电荷。' if not j else '邻近的瞬时偶极使电子分布相应改变，出现诱导偶极。两者的相关涨落体现了色散作用。',(x,-.236,.207),(0,0,0),cobalt if not j else violet,'porcelain')
  atom((x,0,0),.382,'3d659b' if not j else '6b399c',41,24)
  mark((x,-.389,0),-Y,.137,True,'e7fcff',.024)
 for j,s in enumerate([-1,1]):
  x=1.623*s
  part('左侧电子云' if not j else '右侧电子云','蓝色或紫色外形和微点表示电子密度，不表示数百个电子。拖动电子云，比较它与原子核位置的相对关系。',(x+s*.521,-.404,.802),(0,0,0),blue if not j else violet,'ice',minor=j==1)
  ball((x,0,0),1.121,['2862da','9552db'][j],43,27,kind='ice')
  for k in range(367):
   a=rnd(-1,1);b=rnd(0,tau);t=1.09*pow(R.random(),.51);u=t*sqrt(1-a*a)
   p=(x+u*cos(b),u*sin(b),t*a)
   if t>.436:ball(p,rnd(.014,.029),R.choice(['175dc4','267cec','468abb'])if not j else R.choice(['7e46cc','5a319b','9b6cdd']),6,4,kind='resin')
  for k in [0,1]:ring((x,0,0),1.118,.009,'739fef' if not j else 'b091e2',67,6,axis=Z if k else Y,kind='resin')
 part('相互吸引','黄箭头强调两原子间的相互吸引。宏观观察不存在永远固定的两极。这里省略了距离很近时的排斥。',(0,-.182,.0),(0,0,0),'af5d11','gold')
 for s in [-1,1]:tinyArrow((s*.521,-.302,.018),(s*.062,-.302,.018),.046,gold)
 o.study('氩气 分子间作用力 瞬时偶极 诱导偶极 范德华力 稀有气体','两颗中性的氩原子之间，为什么仍可能有相互吸引？','电子分布的瞬时涨落与邻近原子中的诱导效应相关，产生色散作用。',['电子分布的瞬时涨落会引起相关的极化','每颗氩原子总带一个正电荷','两个氩原子之间形成了氢键'],'中性原子也能出现瞬时偶极。相互关联的电荷分布涨落带来色散力，不能把瞬时偏移理解为永久带电。',
 controls=[slider('phaseD','瞬时偏移示意',-100,100,78,'%'),slider('clearance','两核间距',0,100,15,'%')],layers=False,first=2,hint='横拖电子云 · 选择另一瞬间 · 空白处转动',
 steps=['先把偏移拉到零，辨认核与云。','切换两个方向的偏移，比较左右两团电子云。','增大间距，观察邻近电子云的示意偏移减弱。'],
 presets=[['相反瞬间',dict(phaseD=-89)],['近似对称',dict(phaseD=0)],['拉远',dict(clearance=100,part=3)]])
 o.export()
def alloyRack():
 o=glasswork('alloyRack','金属与合金 · 齿轮、钢梁和铜线','物质','初中',(.215,.451,1),1.047)
 part('黄铜齿轮','黄铜是以铜、锌为主要成分的合金。它便于切削成形，可以制成仪器中的齿轮。拖动轮缘，观察齿形。',(-3.114,-.134,.591),(-.382,0,.164),'a06019','gold')
 x=-2.449;z=.078
 cog(x,0,z,24,.1,0,'c98624','gold')
 cyl((x,0,z),.302,.473,'d8901c',Y,30,.048,kind='gold')
 cyl((x,-.222,z),.198,.126,'ab691a',Y,29,.022,kind='gold')
 ring((x,-.293,z),.166,.021,'ffe37a',30,7,Y,'gold')
 cyl((x,-.278,z),.097,.068,indigo,Y,23,.007,kind='steel')
 part('钢梁','钢是以铁为主的合金。工字形截面把材料分布到离中间层较远的位置，使构件在给定方向有较好的抗弯能力。',(0,-.012,.177),(0,.232,.219),'2b5875','steel')
 for s in [-1,1]:
  box((0,0,.145+s*.756),(1.341,2.041,.184),'718b9b',.034,kind='steel')
  box((0,-1.021,.145+s*.756),(1.319,.026,.129),'a3c5c8',.01,kind='steel')
  for a in [-1,1]:
   box((.556*a,0,.146+s*.822),(.036,1.978,.041),'c7d3d6',.01,kind='steel')
   box((.097*a,0,.15+s*.636),(.099,1.971,.102),'718b9b',.026,rot(0,.718),kind='steel')
 box((0,0,.143),(.162,2.041,1.491),'718b9b',.026,kind='steel')
 box((0,-1.026,.143),(.147,.018,1.409),'abd1d7',.008,kind='steel')
 for i in range(29):
  for s in [-1,1]:
   r=rnd(-.578,.58);v=rnd(-.974,.818)
   bar((r,v,.996),(r+rnd(-.038,.038),v+rnd(.03,.13),.996),.003,R.choice(['84a1ab','89acb9']),5,'steel')
 part('铜芯','铜有良好的导电性和延展性。多股铜丝束在一起，仍是同一种金属，外部包上绝缘层也不会变成合金。',(2.559,.117,.976),(.449,0,.195),'b5551c','gold')
 x=2.678
 for i in range(19):
  a=0 if not i else i*tau/(6 if i<7 else 12)
  rho=0 if not i else (.186 if i<7 else .369)
  def point(t):
   b=a+.516*t
   r=rho*(1+.573*max(0,(t-.125)/1.181)**1.6)
   return x+r*sin(b),r*cos(b),t
  top=1.342-.083*(i%4)
  pipe([point(lerp(-1.045,top,j/20))for j in range(21)],.084,'da6c2a',13,kind='gold')
  cyl(point(top),.077,.011,'ffb764',Z,17,.005,kind='gold')
 part('绝缘外皮','蓝色外皮与金属芯承担不同作用。拖动外皮露出更多铜股，对比组合材料与合金。',(2.683,-.548,-.324),(.449,0,-.168),teal,'rubber')
 lathe((x,0,-1.06),[(.468,0),(.574,0),(.594,.041),(.594,1.485),(.577,1.538),(.468,1.538),(.462,1.502),(.462,.023),(.468,0)],'117ab1',54,Z,'rubber')
 for j in range(7):
  a=tau*j/7
  bar((x+.592*sin(a),.592*cos(a),-.994),(x+.592*sin(a),.592*cos(a),.427),.012,'39b6cf',6,'rubber')
 for t in [-.963,-.888,.389,.456]:ring((x,0,t),.576,.017,pearl,41,7,Z,'resin')
 part('展架','标签概括的是代表性成分，实际工程材料可含少量其他元素。点击不同实物，先说用途，再说材料性质。',(1.398,-1.057,-1.411),(0,0,-.168),indigo,'enamel',minor=True)
 plinth(8.322,2.513,-1.492)
 for j,x in enumerate([-2.449,0,2.678]):
  plate((x,0,-1.482),2.022,1.921,.289,indigo,'c58a24')
  for s in [-1,1]:
   if j!=2:
    box((x+.432*s,0,-1.117),(.163,.791,.268),sil2,.041,kind='steel')
   else:screw((x+s*.711,.377,-1.179),.681)
  lcdFrame(x,-1.043,-1.292,1.753,.364,t=.091,r=.061)
 cyl((-2.449,.453,.078),.123,.884,sil2,Y,26,.011,kind='steel')
 box((-2.449,.723,-.589),(.488,.222,1.491),indigo,.081)
 cyl((2.678,0,-1.119),.681,.157,sil2,Z,38,.054,kind='steel')
 o.study('合金 黄铜 铜 铁 钢 导电性 延展性 金属材料','下列哪一项属于合金？','合金是由一种金属与其他金属或非金属结合形成的具有金属特性的材料。',['黄铜齿轮中的黄铜','只含铜的细丝','铜丝外的塑料绝缘层'],'普通黄铜主要由铜和锌构成。铜丝被塑料外皮包起来，仍能辨清各自部分，不是形成了合金。',
 controls=[slider('rimDeg','齿轮转角',0,360,0,'°'),slider('stripBack','铜芯露出',0,100,42,'%')],first=0,layerName='展品间距',presets=[['看铜芯',dict(part=2,stripBack=92)],['看钢梁',dict(part=1)]],
 hint='拖动黄铜轮缘 · 下拉绝缘层 · 转动看截面',steps=['转动齿轮观察精细齿形。','转动展台，从正前方辨认钢梁截面。','下拉绝缘外皮，说明铜芯和外皮各自的作用。'])
 o.export()

def waferDie():
 o=glasswork('waferDie','硅晶圆 · 从裸片到封装','物质','高中',(.237,1.021,1),1.078)
 x=-2.153;z=.181
 part('单晶硅晶圆','圆片主体是硅单质。表面的薄层和布线使晶圆呈现不同颜色。左侧一格代表一颗未切下的裸片。',(x-1.171,.407,z+.071),(-.163,0,.093),'116b9b','steel')
 cyl((x,0,z),1.917,.113,'38424b',Z,112,.029,kind='steel')
 ring((x,0,z+.0495),1.891,.014,'a5baa9',116,8,Z,'steel')
 cyl((x,0,z+.055),1.868,.017,'33455a',Z,108,.006,kind='resin')
 # Each field is a chip position with a saw lane border. The enlarged die is at right.
 for col,a in enumerate(range(-7,8)):
  for row,b in enumerate(range(-6,7)):
   u=.236*a;v=.281*b
   if hypot(abs(u)+.116,abs(v)+.137)>1.861 or a==4 and b==0:continue
   h=(a+b+73)%8
   ink1=['177ab9','536cae','264b71','067774','2b9cac','6065a5','39446e','0a4e74'][h]
   ink2=R.choice(['339abb','d99c3b','346f83','a78bba','82c4c9'])
   box((x+u,v,z+.066),(.219,.267,.016),ink1,0,kind='enamel')
   box((x+u-.042,v-.01,z+.079),(.081,.192,.009),ink2,0,kind='steel')
   box((x+u+.053,v-.056,z+.078),(.069,.098,.009),tint(ink1,.645),0,kind='resin')
   for j in range(3):box((x+u+.053,v+j*.031+.021,z+.077),(.071,.014,.011),ink2,0,kind='gold' if h in [2,7] else 'enamel')
 part('切割单元','单击框内小片，沿示意路径提起。在计算机芯片里，许多元件和线路集成在这样一小块硅上。',(x+.944,.006,z+.072),(0,0,.459),'a56413','enamel')
 a=x+.944
 box((a,0,z+.062),(.217,.267,.031),'4279ba',.014)
 for s in [-1,1]:
  box((a+s*.125,0,z+.086),(.038,.332,.044),'ffc349',.016,kind='gold')
  box((a,s*.153,z+.086),(.266,.038,.044),'ffc349',.016,kind='gold')
 for j in range(4):box((a+(j-1.5)*.037,0,z+.09),(.017,.193,.012),'fcce69',0)
 x=2.141
 part('封装基板','基板在裸片与外部电路之间分配电信号。切换分层距离，辨认连接焊盘、线路和下方的接点。',(x-.961,-.919,-.431),(0,0,-.561),'00644e','enamel')
 box((x,0,-.437),(3.346,3.024,.126),'0b6e57',.056,rounds=5)
 box((x,0,-.38),(3.297,2.982,.022),'09503e',.011)
 for i in range(10):
  for j in range(9):
   u=x+(i-4.5)*.299;v=(j-4)*.293
   if 2<i<7 and 2<j<6:continue
   cyl((u,v,-.514),.093,.054,gold,n=13,b=.007,kind='gold')
   ball((u,v,-.554),.078,sil,10,7,kind='steel')
 for s in [-1,1]:
  for j in range(17):
   u=(j-8)*.088
   for p in [0,1]:
    def Q(d,w,t):return (x+(w if p else d*s),d*s if p else w,t)
    box(Q(1.041,u,-.359),(.081,.052,.019)if not p else(.052,.081,.019),'f3bb43',.005,kind='gold')
    pipe([Q(1.078,u,-.356),Q(1.166,u,-.356),Q(1.322,u*1.42,-.356),Q(1.369,u*1.42,-.356)],.008,'5ba385',6)
    cyl(Q(1.385,u*1.42,-.361),.026,.024,gold,n=9,b=.004,kind='gold')
    if j in [2,6,9,14]:
     box(Q(.854,u,-.309),(.149,.079,.131)if not p else (.079,.149,.131),sil,.016,kind='steel')
     box(Q(.854,u,-.292),(.109,.079,.139)if not p else (.079,.109,.139),'baa57e',.01)
 for s in [-1,1]:
  for k in [-1,1]:
   cyl((x+s*1.46,k*1.309,-.361),.076,.022,'9ea870',Z,17,.006,kind='gold')
   cyl((x+s*1.46,k*1.309,-.346),.041,.019,indigo,Z,16,.002)
 part('硅裸片','右侧放大观察芯片裸片。晶体硅是半导体，硅单质与二氧化硅的组成和用途不同。连线与色块用于辨认层次，不是芯片版图。',(x-.181,.218,-.104),(0,0,.803),'2367bc','enamel')
 box((x,0,-.257),(1.458,1.407,.161),ink,.032,rounds=4)
 box((x,0,-.182),(1.402,1.351,.047),'718493',.019,kind='steel')
 box((x,0,-.158),(1.321,1.263,.038),'242f46',.014)
 for i in range(8):
  for j in range(8):
   a=x+(i-3.5)*.156;b=(j-3.5)*.149
   if 2<=i<=5 and 2<=j<=5:continue
   box((a,b,-.142),(.145,.139,.027),R.choice(['2c88ab','12567e','4c69a3','204a92']),.008)
   for k in range(4):box((a+(k-1.5)*.026,b,-.123),(.013,.092,.015),'2eb5bf',0)
 box((x,0,-.127),(.579,.571,.041),'284765',.018)
 for j in range(8):
  for i in range(4):
   box((x+(i-1.5)*.135,(j-3.5)*.066,-.105),(.113,.061,.014),'39a2b4' if i in [0,3] else 'cd9949',.006,kind='steel')
 part('金属引线','金色细线把裸片焊盘与基板触点相连。分层时同步拉开，便于观察连接关系。此处用引线键合封装作示例。',(x+.918,-.008,-.174),(0,0,.112),'ab660c','gold')
 for s in [-1,1]:
  for j in range(17):
   u=(j-8)*.077
   for p in [0,1]:
    def W(t):
     d=lerp(.692 if not p else .662,1.042,t);w=u*lerp(1,8/7,t)
     return (x+(w if p else d*s),d*s if p else w,-.148-.191*t+.168*sin(pi*t)**.781)
    pipe([W(k/11)for k in range(12)],.009,'e9ad4c',6,kind='gold')
    for tt in [0,1]:bead(W(tt),.017,'f5cb67','gold')
 part('透明观察盖','为展示内部结构，这里采用可升起的透明观察盖。实际封装也可使用不透明保护层。',(x+1.138,.542,.119),(0,0,1.253),petrol,'ice',minor=True)
 box((x,0,.087),(2.377,2.336,.111),'55c9cc',.049,rounds=4,kind='ice')
 for s in [-1,1]:
  box((x+s*1.213,0,.051),(.081,2.459,.203),indigo,.032,kind='steel')
  box((x,s*1.189,.051),(2.424,.083,.203),indigo,.032,kind='steel')
  for a in [-1,1]:screw((x+s*1.203,1.179*a,.149),.415)
 o.study('芯片 单晶硅 晶体 半导体 新材料 硅单质 二氧化硅','以下哪种材料常用作集成电路的半导体衬底？','硅单质用 Si 表示，常作半导体材料。二氧化硅用 SiO₂ 表示，常用于绝缘层、石英玻璃等。',['高纯单晶硅','普通钠钙玻璃','金属铜'],'常用半导体衬底是硅单质。晶圆上的一颗裸片经分割、连接和保护成为封装器件。图中在不同放大倍数下展示。',
 first=3,open=39,controls=[slider('takeDie','提起小片',0,100,12,'%')],layerName='封装分层',splitPart=4,presets=[['完整封装',dict(layer=0,takeDie=0)],['晶圆单元',dict(layer=59,part=1,takeDie=100)]],hint='拖动右侧透明盖分层 · 点左边小片 · 转动看焊点',steps=['找到晶圆中黄框圈出的区域。','点击黄框，观察被提起的一颗裸片。','分开右侧基板、金属线和裸片，说明哪些材料承担导电、绝缘、半导体功能。'])
 o.export()

def fiberCable():
 o=glasswork('fiberCable','石英光纤 · 纤芯与包层','物质','高中',(.363,.458,1),1.06)
 z=.325
 part('石英纤芯','常见玻璃光纤的主要材料是高纯二氧化硅。石英玻璃纤芯传导光信号，与半导体硅单质的用途不同。',(2.424,.081,z+.231),(.176,0,0),teal,'ice')
 cyl((.016,0,z),.352,6.952,'5ac7f2',X,55,.018,kind='ice')
 for x in [-3.45,3.479]:ring((x,0,z),.339,.012,'2296ad',44,7,X,kind='resin')
 part('包层','这种阶跃型光纤的包层折射率略小于纤芯。光在纤芯中以适当角度到达界面时发生全反射。图中角度和直径均作放大示意。',(1.536,.312,.659),(.269,.073,.125),'115da7','porcelain')
 def sleeve(r,R,start,end,c,k,sgn=1):
  rz=[(r,start),(R-.027,start),(R,start+.03),(R,end-.03),(R-.027,end),(r+.019,end),(r,end-.016),(r,start)]
  lathe((0,0,z),rz,c,57,X,k,phi=0,span=pi if sgn!=0 else tau,finishEnds=sgn!=0)
 sleeve(.355,.546,-3.37,2.291,'2687cb','porcelain')
 for h in [-.357,.357]:bar((-3.349,0,z+h),(2.286,0,z+h),.015,'4dddeb',8,'resin')
 part('涂覆层','聚合物涂覆层保护细而脆的玻璃，缓冲外部影响。它的功能与负责光学约束的包层不同。',(.742,.257,1.026),(-.162,-.08,.335),'b67a1d','resin')
 sleeve(.552,.756,-3.342,1.262,'f6bb45','resin')
 sleeve(.761,.812,-3.339,1.096,'d78212','enamel')
 for h in [-.655,.655]:
  bar((-3.312,-.008,z+h),(1.252,-.008,z+h),.019,'ffd170',7,'gold')
 part('加强纱','护套内用成束的纱线分担拉力。这里画出加强纱，不把它误认为传输信号的玻璃芯。',(-.142,-.384,1.083),(-.317,-.138,.315),'b87a23','wax',minor=True)
 for j in range(128):
  a=rnd(-.697,3.739);r=rnd(.849,.949)
  s=rnd(-.4,.539);k=rnd(.04,.144)
  def yarn(t):
   d=a+.06*t+.134*t*t
   u=r+.208*t**6+sin(t*8+a)*.012
   return (lerp(-3.412,s,t),u*sin(d),z-u*cos(d)+k*t**6)
  pipe([yarn(j/18)for j in range(19)],rnd(.012,.024),R.choice(['d89817','f9d267','e9ac35','ffe089','f9bb49']),6)
 part('外护套','蓝黑色的外护套抵挡日常弯折和刮擦。拖动外护套或点分层，比较各层边界。',(-2.186,-.94,z+.26),(-.429,0,0),indigo,'rubber')
 sleeve(.962,1.104,-3.632,-1.153,'123e66','rubber',0)
 for x in [-1.239,-1.327,-3.367,-3.463]:
  ring((x,0,z),1.101,.015,'63ced8',62,8,X,'porcelain')
 for i in range(27):
  a=tau*i/27
  bar((-3.361,1.101*sin(a),z-1.101*cos(a)),(-1.453,1.101*sin(a),z-1.101*cos(a)),.009,'2a6080',6,'rubber')
 for j in range(6):
  bar((-2.936+j*.207,-1.104,z+.035),(-2.847+j*.207,-1.104,z+.238),.021,sil,8,'resin')
 part('光脉冲','红色亮点表示一束光沿纤芯传播。横向拖动亮点可以慢看它在两侧界面间的路径。光纤为剖开示意，光路按完整结构绘制。',(0,0,z),(.176,0,0),ruby,'resin')
 ball((0,0,z),(.146,.096,.096),'ff581d',28,15,kind='resin')
 ball((0,-.091,z),(.081,.031,.036),'ffe987',17,9,kind='porcelain')
 part('示意光路','为突出纤芯内的多次反射，这里放大了横向尺寸，折线角度不用于直接读出临界角。',(.894,-.025,.652),(.176,0,0),ruby,'resin',minor=True)
 pts=[(-3.482,.012,z-.057)]
 for i in range(7):pts.append((-2.89+i*.955,.012,z+(.337 if i%2==0 else -.337)))
 pts.append((3.484,.012,z-.115))
 for p,q in zip(pts,pts[1:]):bar(p,q,.024,'ffab17',9,'gold')
 for p in pts[1:-1]:ball(p,.054,'ffcd6e',13,8,kind='gold')
 o.info['lightTrace']=[THREE(p)for p in pts]
 o.study('玻璃光纤 二氧化硅 石英玻璃 新材料 全反射 化学与生活','在示意的阶跃型玻璃光纤中，纤芯和包层谁的折射率较高？','纤芯折射率大于包层折射率。真实光路还须满足全反射的角度条件。',['纤芯','包层','二者必须相等'],'光从折射率较大的纤芯射向折射率较小的包层，入射角大于临界角时可以发生全反射。石英玻璃的主要成分为 SiO₂。',
 first=0,layerName='剥离观察',controls=[slider('signal','可见段进度',0,100,45,'%',.2)],presets=[['剖面入口',dict(signal=0,part=4)],['纤芯出光',dict(signal=99,part=5)]],splitPart=3,
 hint='横拖光脉冲 · 点选纤芯慢放 · 拖动护套分层',steps=['从外面到里面辨认护套、加强纱、涂覆层、包层和纤芯。','点击纤芯看光脉冲沿路径移动。','转动模型观察剖面，比较光纤和硅晶圆的主要成分。'])
 o.export()

def glassCloth():
 o=glasswork('glassCloth','玻璃钢 · 纤维与树脂','物质','高中',(.558,.693,1),1.135)
 w=4.996;d=3.312
 def weave(j,s,k=1):
  count=9 if j==0 else 13
  n=45 if j==0 else 30
  span=4.895 if j==0 else 3.336
  for c in range(count):
   delta=c-(count-1)*.5
   for b in range(6):
    r=(b-2.5)*.0471
    def F(u):
     x=(u-.5)*span;y=.373*delta+r
     h=.071*cos(pi*(x/.373+delta))*(-1 if j else 1)+.009*sin(b*2.71)
     return (x,y,s+h)if not j else(y,x,s+h)
    a=R.choice(['2c92ad','5fd3e6','71c4dc','70b9bf']) if not j else R.choice(['477da6','1c7289','286b8d','3b81b0'])
    pipe([F(l/n) for l in range(n+1)],(.0232,.0351),a,6,kind='porcelain')
    for end in [0,1]:
     cyl(F(end),.025,.019,'b6faff' if not j else '8dd8ef',Y if j else X,8,.003,kind='resin')
 for j in range(2):
  part('经向纤维束' if j==0 else '纬向纤维束','浅蓝色表示经向玻璃纤维束，沿一个方向贯通。把树脂隐藏，可以辨认交织时上下起伏的纹路。' if j==0 else '深蓝色是另一组玻璃纤维，横跨经向纤维。图中用平纹玻璃纤维布为例，纤维和树脂保持各自的材料特征。',(-1.369,.373,.524)if not j else(1.122,-1.119,.483),(0,0,.69 if not j else .219),'146d90' if not j else '134581','porcelain')
  weave(j,.362)
 part('树脂基体','浅琥珀色区域表示树脂基体。它包围玻璃纤维束，传递载荷，并使材料保持一定的形状。',(-1.664,-1.641,.241),(0,0,-.041),'af5f0e','ice')
 box((0,0,.384),(w,3.429,.453),'e6ac4e',.081,kind='ice',rounds=4)
 for x in [-1,1]:
  box((x*2.479,0,.411),(.052,3.234,.247),'eab666',.022,kind='ice')
 part('下层纤维布','玻璃钢的层数、方向和铺层次序可按用途改变。这一层把每束中的许多根玻璃纤维合并表示。',(1.927,-1.715,-.301),(0,0,-.428),'137278','porcelain')
 for n in range(2):
  for j in range(2):
   span=4.992 if not j else 3.443
   for k in range(9 if not j else 13):
    d=k-(4 if not j else 6)
    def W(u):
     a=(u-.5)*span;b=.373*d
     z=-.039-.348*n+.075*pow(-1,j)*cos(pi*(a/.373+d))
     return (a,b,z)if not j else(b,a,z)
    pipe([W(j/46)for j in range(47)],(.066,.154) if not j else (.066,.154),['2a999c','23719d'][j],10)
 part('复合层切面','这里的“钢”来自俗称。材料中承担增强作用的是玻璃纤维，不是混进钢丝，也不是玻璃和钢的合金。',(-.697,-1.743,-.379),(0,0,-.827),'97540f','ice',minor=True)
 box((0,0,-.219),(5.041,3.455,.726),'e7972b',.054,kind='ice',rounds=4)
 box((0,0,-.621),(5.061,3.474,.106),'cc7321',.039,kind='resin',rounds=4)
 for j in range(45):
  box(((j-22)*.107,-1.742,-.619),(.053,.011,.053),'efb352',.006,kind='gold')
 o.study('无机非金属材料 复合材料 玻璃钢 玻璃纤维 树脂 玻璃纤维增强塑料','玻璃钢中，起增强作用的材料通常是什么？','玻璃钢是玻璃纤维增强的树脂基复合材料。',['玻璃纤维','铁碳合金','金属玻璃'],'玻璃纤维承担增强作用，树脂是基体。两种组分在复合材料中发挥的作用不同。',
 controls=[slider('matrix','树脂可见度',0,100,44,'%')],layerName='展开层距',first=0,open=51,splitPart=1,hint='拖动编织层 · 点选树脂改变透明度 · 转动模型看端面',
 presets=[['观察交织',dict(layer=0,matrix=0)],['成品切面',dict(layer=0,matrix=75,part=4)]],
 steps=['将层距调小，辨认琥珀色树脂与蓝色纤维。','展开分层，区分布的两组纤维。','调低树脂可见度，转到侧面，找出交叉处的上下起伏。'])
 o.export()

def sugarModel(key,title,twin):
 rows=json.loads((HERE/'sugars.json').read_text())
 rows=rows[:3] if twin else rows[3:]
 o=glasswork(key,title,'有机','高中',(.099,.195,1),1.048)
 part('成环的碳','深灰色或蓝绿色球是环上的碳。环上的碳和氧合起来，才是环的元数。不同颜色可用于区分两个结构片段。'if twin else'蓝绿色球是环上的碳，环上还有一个红色氧。单击环可以逐步显示侧基与氢。',(0,0,0),(0,0,0),petrol,'porcelain')
 part('环内的氧','红色球位于环内。沿相邻原子走一周，计数时也要把这个氧算进去。比较几种糖的成环方式。',(0,0,0),(0,0,0),ruby,'porcelain')
 if twin:part('糖苷桥氧','金色短棒突出连接两个糖单元的 C—O—C 结构。中间仍是红色氧，糖苷桥氧与环内氧位置不同。',(0,0,0),(0,0,0),'b0620f','porcelain')
 else:part('环外的碳','银灰色球是环外碳。在所选葡萄糖结构中有一个环外碳，在所选果糖结构中有两个。环大小不同，仍可含同样多的碳。',(0,0,0),(0,0,0),indigo,'porcelain')
 part('含羟基的侧基','沿碳骨架寻找外伸的羟基氧。选“含氢”看氧上连接的氢。图中每种糖选取一种成环形式和构象。',(0,0,0),(0,0,0),ruby,'porcelain',minor=True)
 part('氢原子','浅白色的小球是氢。切换成环骨架只是省略部分原子，不表示分子发生了反应。',(0,0,0),(0,0,0),sea,'porcelain',minor=True)
 variants=[]
 desc=['两个六元环，糖苷键连接两个葡萄糖单元。','葡萄糖的六元环与果糖的五元环相连。','半乳糖和葡萄糖各贡献一个六元环。']if twin else['五个碳与一个氧成环，另有一个环外碳。','四个碳与一个氧成环，另有两个环外碳。']
 for j,row in enumerate(rows):
  o.variant=j
  pts=row['points'];el=row['el'];rings=row['rings'];bridge=row['bridge']
  region=set(k for r in rings for k in r)
  members=[[]for i in range(5)]
  sx,sy,sz=np.ptp(np.array(pts),axis=0)
  factor=min(7.13/(sx+.93),4.831/(sz+1.24))
  positions=[V(p)*factor for p in pts]
  mapping=[]
  for i,(p,s) in enumerate(zip(positions,el)):
   m=4 if s=='H' else (0 if s=='C' else 1) if i in region else (2 if i in bridge or not twin and s=='C' else 3)
   members[m].append(i);mapping.append(m);piece(m,'porcelain')
   r=(.262 if s=='H' else .474 if not i in bridge else .523)*factor
   c='f2f6fa' if s=='H'else 'e03322' if s=='O' else '118998' if i in rings[0] else carbon if twin else '677e90'
   atom(p,r,c,19 if s=='H' else 28,12 if s=='H' else 17)
  for i,k in row['bonds']:
   if i in region and k in region:m=0
   else:m=max(mapping[i],mapping[k])
   if i in bridge or k in bridge:m=2
   piece(m,'steel')
   a,b=positions[i],positions[k]
   u=.093 if m!=4 else .062
   bright=m==2
   join(a,b,factor*u,'efaa34'if bright else sil2,12,'gold'if bright else 'steel')
   if bright:
    for q in [.437,.579]:ring(a.lerp(b,q),factor*.103,.019*factor,'ffd879',17,6,b-a,kind='gold')
  def selectPin(m):
   cand=[positions[k]for k in members[m]]
   target=max(cand,key=lambda p:(-p.y*.407+abs(p.x)*.112+(p.z if m==1 else -p.z)*.827))
   return THREE(target)
  pins=[selectPin(i)for i in range(5)]
  if twin:
   pins[0]=THREE(max((positions[k]for k in rings[0]if el[k]=='C'),key=lambda p:-p.x-.14*p.y-.208*p.z))
   ptsO=[positions[k]for k in rings[1] if el[k]=='O'];pins[1]=THREE(ptsO[0])
  variants.append(dict(name=row['name'],rings=[len(r)for r in rings],formula='C₁₂H₂₂O₁₁' if twin else 'C₆H₁₂O₆',pins=pins,text=desc[j]))
  if j==0:
   for a,p in zip(o.parts,pins):a['pin']=p
 o.variant=None
 if twin:
  qa=('麦芽糖 蔗糖 乳糖 糖苷键 羟基 分子式 水解 糖类','哪一种图示二糖由一个六元环和一个五元环的糖单元相连？','三种图示二糖的分子式均为 C₁₂H₂₂O₁₁，所含糖单元及连接方式并不完全相同。',['蔗糖','麦芽糖','乳糖'],'蔗糖由一个葡萄糖单元和一个果糖单元构成。麦芽糖与乳糖的图示结构都含两个六元环。')
 else:
  qa=('葡萄糖 果糖 五元环 六元环 羟基 六碳糖 同分异构','β-D-呋喃果糖是五元环结构，整个分子中有几个碳原子？','C₆H₁₂O₆。展示的是各自的一种环状结构，并不代表溶液中只有这种结构。',['6 个','4 个','5 个'],'呋喃型果糖的环由四个碳和一个氧组成，两个碳在环外，合计六个碳。')
 o.study(*qa,first=2,layers=False,sugars=True,variants=variants,controls=[select('compound','结构',[d['name'] for d in variants]),select('sugarView','显示层次',['主骨架','非氢原子','含氢'],1)],
 defaultTitle=rows[0]['name'],presets=[[r['name'],dict(compound=i)]for i,r in enumerate(rows)if i]+[['完整结构',dict(sugarView=2,part=4)]],
 hint='点环逐层显示原子 · 拖动转方向 · 比较环内和环外的氧',
 steps=['先看主骨架，把环里的氧也算入环大小。','打开非氢原子，找出环外的碳和氧。','显示氢后确认羟基的位置，切换分子比较。'])
 o.export()
def hexoseBridge():sugarModel('hexoseBridge','二糖 · 氧桥与环的大小',True)
def cyclicHexoses():sugarModel('cyclicHexoses','单糖 · 葡萄糖与果糖的环',False)


def sulfurValence():
 o=glasswork('sulfurValence','含硫物质 · 结构与化合价','物质','高中',(.037,.321,1),1.032)
 L=V((-1.872,-.221,.038));R0=V((1.73,0,.171))
 t=radians(119.5/2);u=1.393
 points=[L+u*V((i*sin(t),.267*cos(t),.9637*cos(t)))for i in [-1,1]]
 mat=rot(z=-1)@rot(y=.34)
 tet=[R0+mat@V((0,0,1))*1.453]+[R0+mat@V((sqrt(8)/3*cos(tau*i/3+pi/2),sqrt(8)/3*sin(tau*i/3+pi/2),-1/3))*1.453 for i in range(3)]
 part('二氧化硫 · S','SO₂ 是中性分子。氧的化合价为 −2，两个氧共计 −4，硫为 +4 价。',L,(-.127,0,0),'99510b','porcelain')
 atom(L,.481,'efa826',38,23)
 part('弯曲的分子','SO₂ 的三个原子共面，两个 S—O 方向之间约为 119.5°。模型中的细棒仅标记相连关系。',points[0],(-.233,0,.537),ruby,'porcelain')
 for j,q in enumerate(points):
  atom(q,.367,'e3381e',29,19)
  t=(q-L).normalized()
  join(q,L,.097,'a1c3cf')
  for s in [.367,.628]:
   cyl(L.lerp(q,s),.106,.057,'ffd659'if s<.5 else 'ed6030',t,16,b=.006,kind='gold')
 part('硫酸根 · S','SO₄²⁻ 整体带两个单位负电荷。设硫为 x 价，x + 4 × (−2) = −2，可得 x = +6。',R0,(.086,-.138,0),'99510b','porcelain')
 atom(R0,.481,'efa826',38,23)
 part('四面体的顶点','四个氧在正四面体的四个顶点附近，硫位于中心。化合价是推算出的数值，不等于硫原子周围小棒的数量。',tet[0],(.138,0,.291),ruby,'porcelain')
 for i,q in enumerate(tet):
  atom(q,.379,'e3381e',31,19)
  join(q,R0,.09,'a0b7ca')
  for s in [.369,.659]:cyl(R0.lerp(q,s),.103,.057,'ffd45f'if s<.5 else 'e74529',q-R0,18,b=.01,kind='gold')
 part('空间参照','橙色细弧表示二氧化硫的键角。青色线框用于辨认硫酸根的空间形状，氧原子之间并未用这些线成键。',tet[0].lerp(tet[2],.458),(0,.113,.255),petrol,'enamel',minor=True)
 for i,q in enumerate(tet):
  for j in range(i):dashed(q,tet[j],14,.018,'159397')
 pipe([L+.781*V((sin(t),.267*cos(t),.9637*cos(t)))for t in np.linspace(-radians(119.5/2),radians(119.5/2),25)],.021,'dc6c17',9)
 part('硫的化合价','点选中心原子会同时显示两种结构中硫的化合价。由 +4 价升到 +6 价，在这个变化中硫元素被氧化。',(1.638,-.932,-1.535),(0,0,-.163),sea,'enamel',minor=True)
 for x,i,c in [(L.x,4,'0d667a'),(R0.x,6,'197482')]:
  box((x,-.644,-1.524),(1.146,.261,.59),indigo,.099,rounds=5)
  box((x,-.758,-1.524),(1.117,.104,.554),gold,.045,rounds=4,kind='gold')
  box((x,-.811,-1.524),(1.076,.093,.516),c,.042,rounds=4)
  stamp((x+.218,-.865,-1.524),str(i),.343,'f8fff1',kind='porcelain',bold=.073)
  mark((x-.166,-.865,-1.524),-Y,.117,True,'f8fff1',.024)
  for j in [-1,1]:screw((x+j*.461,-.865,-1.524),.357,-Y)
 o.study('含硫物质 化合价 氧化还原 二氧化硫 硫酸根','SO₂ 中的硫转变为硫酸根中的硫，硫元素发生了什么反应？','SO₂ 中硫为 +4 价，SO₄²⁻ 中硫为 +6 价。化合价代数和等于微粒所带电荷数。',['氧化反应','还原反应','化合价未变'],'硫被氧化，化合价由 +4 升至 +6。硫酸根的化合价代数和为 −2。',
 controls=[select('revealValence','化合价显示',['先推算','显示'],1),select('guideShape','空间参照',['隐藏','显示'],1)],
 first=2,layerName='拆解位置',hint='点击底部标牌隐藏化合价 · 旋转比较两个结构',
 steps=['关闭化合价显示，观察两种结构中的氧原子数。','分别写出中性分子和带电原子团中各元素化合价的代数和。','推算硫的化合价，再点对应的中心原子显示标牌。'],
 presets=[['推算化合价',dict(revealValence=0)],['只看球棍',dict(revealValence=0,guideShape=0)]])
 o.export()



def emberPair():
 o=glasswork('emberPair','空气与氧气中的燃烧','物质','初中',(.176,.249,1),1.041)
 part('耐热观察台','两边选用同样大小、同种材料的木条。固定其他条件，观察周围气体差异带来的影响。仅供屏幕观察。',(0,-1.134,-1.724),(0,0,-.408),sea,'enamel',minor=True)
 plinth(6.168,2.236,-1.68,.236,inlay='a2b3be')
 for x in [-1.435,1.435]:
  cradle(x,0,-1.653,1.019)
  for i in range(4):
   cyl((x+cos(pi/4+tau*i/4)*1.11,sin(pi/4+tau*i/4)*1.11,-1.638),.094,.018,'3f6278',n=19,b=.005)
   screw((x+cos(pi/4+tau*i/4)*1.11,sin(pi/4+tau*i/4)*1.11,-1.618),.439)
 part('等大的木条','先看木条的炭化端。木材是可燃物，氧气支持它燃烧。图中只示意旺盛程度，不按时间预测燃烧速度。',(-1.435,-.131,-.47),(0,-.081,0),'8f5115','wood')
 for x in [-1.435,1.435]:
  cyl((x,0,-1.401),.434,.139,'d5e3e2',n=49,b=.021,kind='porcelain')
  cyl((x,0,-1.31),.339,.098,'98aab4',n=48,b=.018,kind='steel')
  for j in range(12):
   a=tau*j/12
   box((x+.337*cos(a),.337*sin(a),-1.33),(.015,.035,.059),ink,.006,rot(z=a))
  box((x,0,-.72),(.212,.211,1.123),'b78958',.022)
  for k in range(8):
   u=(k-3.5)*.023
   brush([(x+u+.007*sin(2.31*j+k),-.107,-1.257+.128*j)for j in range(9)],.0051,rnd(0,1)>.4 and '8e5928'or'e6c68c',6)
   brush([(x+.107,u+.007*sin(2.31*j+k),-1.257+.128*j)for j in range(9)],.0051,'a57143',6)
  box((x,0,-.195),(.216,.216,.33),'3c2630',.027,kind='rock')
  for i in range(13):
   a=tau*i/13;z=rnd(-.324,-.179)
   pipe([(x+cos(a)*.131,sin(a)*.131,z+j*.046)for j in range(R.randrange(3,6))],.009,['ec6117','251f2a','ff951a'][i%3],5,kind='wax')
  ball((x,0,-.089),(.139,.157,.089),'ff8917',21,10,kind='resin')
 for ix,x in enumerate([-1.435,1.435]):
  part(('左室火焰','右室火焰')[ix],('空气中氧气的体积分数约为 21%。相同木条在空气中的火焰相对小。点火焰切换右室气体条件。','其余条件相同，木条在氧气中燃烧更旺。点火焰切换右侧气体。火焰的形状和高度只作定性示意。')[ix],(x,0,.564),(0,-.062,.151),['b4530c','b43914'][ix],'ice')
  for j,(ox,oy,r,h,s,k,c0,c1) in enumerate([(0,0,.414,1.471,.084,'ice','ffb600','ff3a0b'),(-.126,-.089,.247,1.169,-.118,'resin','ffec6d','ffa417'),(.12,-.109,.179,.89,.163,'resin','ffd32d','ff7212'),(-.011,-.238,.236,.91,.022,'porcelain','ffffe7','ffee76')]):
   def pt(u,v):
    a=tau*u;d=r*sin(pi*v**.677)**.836*(1.-.369*v)*(1.+.097*sin(4*a+12*v)+.052*cos(7*a-9*v))
    return x+d*cos(a)+ox*(.24+sin(pi*v))+.066*sin(v*7.24)*v+s*v**2,.896*d*sin(a)+oy*(.465+.68*sin(pi*v)),h*v-.159
   grid(31,26,pt,lambda u,v:mix(c0,c1,v**1.18),kind=k)
 for ix,x in enumerate([-1.435,1.435]):
  part(('左侧观察室','右侧观察室')[ix],('左侧始终为空气，作为对照。对比时关注燃烧现象，不能仅凭火焰颜色判断是哪种气体。','看底部的标识，确定右边的观察室当前处于哪一种气体条件。点玻璃外壁可切换观察室的透明度。')[ix],(x+.912*(-1 if not ix else 1),0,1.031),((ix-.5)*1.135,.429,.814),petrol,'ice',minor=True)
  lathe((x,0,0),[(0,-1.541),(.88,-1.541),(.931,-1.525),(.971,-1.469),(.977,-1.391),(.977,1.177),(.971,1.246),(.951,1.299),(.91,1.334),(.791,1.388),(.746,1.437),(.743,1.608),(.771,1.631)],'a2ddee',72)
  for z,rad in [(-1.47,.976),(-1.386,.982),(1.182,.977),(1.451,.743),(1.595,.745),(1.621,.766)]:
   col='4c90aa' if z in [1.451,-1.47] else 'a5d4e1'
   ring((x,0,z),rad,.016 if z<1.62 else .031,col,66,9,kind='pearl')
   ring((x,0,z+.014),rad+.009,.006,'fcffff',65,6,kind='porcelain')
  for a in [.379,3.654,5.406]:
   brush([(x+cos(a)*.982,sin(a)*.982,-1.431+j*.213)for j in range(13)],.016,'e3f9fe',6,'porcelain')
  for j in range(5):
   a=-.734
   pipe([(x+cos(a+t)*.98,sin(a+t)*.98,-1.171+j*.487) for t in np.linspace(-.062,.062,6)],.011,sil2,7,kind='print')
 part('气体标识','比较面前两块标识，确认两边气体相同还是不同。氧气支持燃烧，木条提供可燃物。',(1.435,-1.186,-1.45),(0,-.376,-.35),sea,'enamel',minor=True)
 for x in [-1.435,1.435]:lcdFrame(x,-1.127,-1.51,1.446,.453,.151,.078)
 o.study('氧气与燃烧 空气 助燃 可燃物 对照实验','木条在氧气中比在空气中燃烧更旺，可以说明什么？','相同条件下，木条在氧气中比在空气中燃烧更旺。',['氧气能支持燃烧','氧气是木条燃烧的燃料','空气中没有氧气'],'氧气支持木条燃烧。空气中也含有氧气，但氧气的体积分数较低。',
 first=3,controls=[select('atmos','右室气体',['空气','氧气'],1),select('freezeFlame','观察方式',['动态','定格']),slider('clarity','外壁可见度',0,100,52,'%')],
 hint='点火焰更换右室气体 · 拖动玻璃外壁改变透明度',layerName='观察室拆分',splitPart=5,
 presets=[['相同气体',dict(atmos=0)],['对比定格',dict(atmos=1,freezeFlame=1)]],
 steps=['让两室都显示空气，比较两边木条和火焰。','保持左室不变，把右室气体改为氧气。','定格查看差别，用一句话区分可燃物和助燃物。'])
 o.export()



def meniscus(x,r,z,h,green=False):
 c='08a8c1'if not green else '0baf90'
 q='72d7fe'if not green else'8fead1'
 # The flat core and the wet wall are separate. The central tangent remains
 # exactly at the calibrated height when the water is raised or lowered.
 lathe((x,0,z),[(0,0),(.97*r,0),(r,.017),(r,h-.028),(r,h),(0,h)],['1b80a8',c,c,q,q,q],56,kind='resin')
 peak=r*.168
 lathe((x,0,z+h),[(0,.0),(.43*r,.0),(.62*r,.004*r),(.78*r,.023*r),(.85*r,.038*r),(.94*r,.089*r),(.985*r,.13*r),(r,peak),(r,-.013*r),(0,-.013*r)],['a8efff',q,q,'c3f8ff',q,c,c,q,'09799e','107c95'],61,kind='enamel')
 ring((x,0,z+h+peak),r,r*.013,c,60,7,kind='enamel')
def cylinderEye():
 o=glasswork('cylinderEye','量筒 · 凹液面与视差','实验','初中',(.036,.078,1),1.033,False)
 x=-2.064;r=.63;b=-1.509;d=.061;h=28.6*d;top=b+h
 part('量筒','量筒标识的单位为 mL。在这个 50 mL 量筒的相邻两个整数刻度之间，距离代表 1 mL。',(x+.591,-.218,1.517),(0,0,0),sea,'ice',minor=True)
 jug(x,0,b-.011,r,3.391,div=0)
 lathe((x,0,b-.223),[(.051,.0),(.863,0),(.907,.016),(.91,.069),(.881,.093),(.71,.102),(.674,.155),(.644,.213),(.61,.241),(0,.244)],'c8e4ee',8,kind='ice')
 cyl((x,0,b-.213),.931,.103,'1b6a8a',n=8,b=.026,kind='enamel',s=False)
 ring((x,0,b-.015),.622,.01,'446481',55,6,kind='steel')
 part('1 mL 刻度','自下向上数，刻度值逐渐变大。先看相邻两条长刻线的差，再数其中分成了几个相同的小格。',(x-.261,-.616,b+40*d),(0,0,0),petrol,'print')
 for j in range(3,51):
  z=b+j*d;a=.157 if j%10==0 else .035 if j%5==0 else -.086
  pipe([(x+sin(k)*.644,-cos(k)*.644,z)for k in np.linspace(-.394,a,9)],.011 if j%5==0 else .0067,indigo,6)
  if j%5==0:stamp((x-.374,-.544,z),str(j),.102,indigo,-.548)
 part('凹液面最低处','水在洁净的玻璃壁附近上弯。观察时抓住液面中间最低处，保持视线与它相平。拖动蓝色液体可改变读数。',(x,-.18,top),(0,0,0),teal,'enamel')
 meniscus(x,.607,b,h)
 part('视线位置','上下拖动橙色瞄准标，比较视线和液面最低处的高度。俯视时会读得偏大，仰视时会读得偏小。',(x+.816,-.664,top),(0,0,0),'b7490a','enamel')
 bar((x+.06,-.67,top),(x+.812,-.67,top),.015,'ff5a0b',9)
 for j in [-1,1]:bar((x+.042,-.671,top),(x+.161,-.671,top+j*.074),.019,'e73c0a',9)
 cyl((x+.835,-.651,top),.171,.184,'07506c',-Y,32,.023,kind='steel')
 cyl((x+.835,-.746,top),.153,.077,'f36a19',-Y,36,.018)
 ring((x+.835,-.793,top),.113,.01,'ffd77b',33,7,-Y,'gold')
 ball((x+.835,-.798,top),(.081,.028,.081),'ffe8be',21,9,kind='porcelain')
 part('液面放大镜','右侧将液面附近的刻度展开。橙色视线与左侧前壁刻度相交，上下改变瞄准方向时液体体积并没有改变。',(1.295,-.287,.281),(0,0,0),indigo,'enamel',minor=True)
 lcdFrame(1.14,-.174,.179,3.597,2.774,.152,.12)
 for j in [-1,1]:
  box((1.14+1.256*j,.035,-1.453),(.22,.266,.417),sil2,.062,kind='steel')
  box((1.14+1.256*j,-.058,-1.697),(.37,.568,.131),indigo,.046)
  screw((1.14+1.256*j,-.244,-1.622),.476)
 part('水平底座','比较读数时，量筒应保持竖直，放在水平面上。桌面倾斜也会使读数失去依据。',(.154,-.954,-1.791),(0,0,0),indigo,'enamel',minor=True)
 plinth(6.838,1.982,-1.783,.176,inlay='c4d0d3')
 o.study('量筒 体积 刻度 读数 仰视 俯视 弯月面 估读','对同一筒水，由上向下俯视凹液面的最低处，读数会怎样？','量筒的刻度向上增大。平视时，读数对应水的凹液面最低处。',['偏大','偏小','与视线高度无关'],'俯视时，通向液面最低处的视线在前壁与偏高的刻度相交。量筒刻度向上增大，所以读数偏大。',
 controls=[slider('fillMl','实际体积',10,43,28.6,'mL',.1),slider('tiltEye','视线高度',-4,4,0,'格',.1),select('checkMl','显示读数',['隐藏','显示'],1)],layers=False,first=2,
 hint='上下拖动蓝色液体 · 移动橙色瞄准标 · 点放大镜回到平视',
 presets=[['俯视',dict(tiltEye=2.4,part=3)],['仰视',dict(tiltEye=-2.4,part=3)],['独立估读',dict(fillMl=34.3,checkMl=0)]],
 steps=['看量筒上的数字变化，判断分度值。','点放大镜平视，寻找凹液面最低处。','保持体积不动，将橙色瞄准标拖到水面上方，比较读数。'])
 o.export()

def buretteScale():
 o=glasswork('buretteScale','滴定管 · 初读数和终读数','实验','高中',(.102,.098,1),1.046,False)
 x=-1.841;z=2.194;d=.1211;r=.214;bottom=-1.102;h=z-17.54*d-bottom
 part('带刻度的管身','这一支 25 mL 滴定管的零刻度在上方。刻度自上向下增大，每小格是 0.1 mL，读数估读到 0.01 mL。',(x,-.236,z-.283),(0,0,0),teal,'ice',minor=True)
 lathe((x,0,0),[(.098,-1.233),(.114,-1.114),(r,-1.053),(r,z+.191),(.224,z+.312),(.239,z+.374)],'79c7ef',48)
 ring((x,0,z+.375),.239,.019,rim,39,7,kind='pearl')
 for j in [-1,1]:
  brush([(x+.214*j,-.039,bottom+.289*i)for i in range(13)],.011,'6098ac',7,'pearl')
 for j in range(251):
  k=j*.1
  width=.079 if j%10 else .226
  pipe([(x+sin(t)*.219,-cos(t)*.219,z-k*d)for t in np.linspace(-.25,-.25+width*2.28,4)],.0033 if j%10 else .0075,'284355',6,kind='print')
  if j%50==0:stamp((x-.121,-.205,z-k*d),str(j//10),.081,indigo,-.461,bold=.052)
 for theta in [1.015,3.304]:brush([(x+r*cos(theta),r*sin(theta),bottom+.529*i)for i in range(7)],.007,'cef6ff',5,'porcelain')
 part('终读数液面','拖动液面看右边的终读数。管内液面下降，刻度值反而增大。示意图保持尖嘴内充满液体。',(x,-.061,z-d*17.54),(0,0,0),sea,'enamel')
 meniscus(x,.196,bottom,h)
 part('初读数标记','金色细环留下了初始液面的高度。初读数未必为零，计算时要扣除它。',(x+.248,-.208,z-d*1.68),(0,0,0),'a0570c','gold')
 ring((x,0,z-d*1.68),.239,.023,gold,46,9)
 box((x+.276,-.112,z-d*1.68),(.19,.081,.073),'f18d17',.021)
 part('初读数放大','读水样的凹液面最低处。相邻的整数刻度相差 1 mL，之间分成十个小格。',(.548,-.167,.872),(0,0,0),'9b671a','enamel',minor=True)
 partA=(.48,2.671)
 lcdFrame(partA[0],-.14,.412,1.901,2.557,.118,.102)
 part('终读数放大','读数保留到小数点后两位。此处蓝色为观察辅助色，用来突出透明液体的凹液面。',(2.92,-.167,.748),(0,0,0),teal,'enamel',minor=True)
 lcdFrame(partA[1],-.14,.412,1.901,2.557,.118,.102)
 part('玻璃活塞','横向旋钮与尖嘴相连。示意图中可点击它慢放至下一个刻度区间，重点是比较起止两个位置。',(x+.321,-.126,-1.238),(0,0,0),indigo,'porcelain',minor=True)
 cyl((x,0,-1.245),.128,.827,'e8eff4',X,31,.009)
 for j in [-1,1]:
  cyl((x+.354*j,0,-1.245),.131,.099,'3890ae',X,30,.008,kind='enamel')
  ring((x+.321*j,0,-1.245),.133,.011,sil,37,6,X,'steel')
 box((x+.47,0,-1.246),(.102,.122,.517),indigo,.042,kind='enamel')
 lathe((x,0,-1.267),[(.02,-.395),(.043,-.337),(.069,-.185),(.069,.001)],'72bfcf',29,kind='ice')
 cyl((x,0,-1.444),.041,.272,'46b1ce',n=23,kind='resin')
 part('承接杯','右侧两次读数之差，是本次放出的液体体积。其他损失忽略不计，锥形瓶或烧杯的粗刻度不用于这个差值计算。',(x+.453,-.339,-2.274),(0,0,0),indigo,'ice',minor=True)
 jug(x,0,-2.366,.559,.671,div=0)
 fluid(x,0,-2.35,.54,.391,'0e92b9','62cdee','resin',False)
 part('仪器台','左右两个观察窗同步放大所选范围。滴定管刻度在竖直状态下读取。',(-2.813,.036,-.465),(0,0,0),sea,'enamel',minor=True)
 plinth(7.742,1.558,-2.434,.193)
 clampRod(-2.926,.011,-2.392,2.31)
 holder(-2.926,.011,1.178,(x,0,1.178))
 ring((x,0,1.178),.237,.032,'203749',41,8,kind='rubber')
 for h in partA:
  box((h,.083,-1.637),(.256,.186,1.57),sil2,.036,kind='steel')
  box((h,.073,-2.257),(.594,.536,.31),indigo,.068)
 lcdFrame(1.578,-.091,-1.431,3.668,.673,.154,.107)
 o.study('滴定管 刻度 分度值 估读 体积','初读数 1.68 mL，终读数 17.54 mL，本次放出多少液体？','放出体积 = 终读数 − 初读数。这里的滴定管每小格为 0.1 mL。',['15.86 mL','17.54 mL','19.22 mL'],'终读数减去初读数，差为 15.86 mL。滴定管的零刻度在上方。',
 first=1,layers=False,controls=[slider('startMl','初读数',0,4,1.68,'mL',.01),slider('endMl','终读数',4,25,17.54,'mL',.01),select('checkMl','显示差值',['隐藏','显示'],1)],
 hint='向下拖动液面放液 · 移动金环设置起点 · 点活塞继续放液',
 presets=[['起点在零刻线',dict(startMl=0,endMl=13.56)],['自主读数',dict(startMl=3.24,endMl=21.77,checkMl=0)]],
 steps=['先辨认 0 刻度在上方还是下方。','分别读取放大窗内的两条凹液面最低处，估读至 0.01 mL。','把读数相减，点击下方的结果窗核对。'])
 o.export()



def saltLamp():
 o=glasswork('saltLamp','溶液导电性 · 自由移动的离子','实验','初中',(.223,.307,1),1.04,True)
 x=-1.539;m=1.651
 part('观察杯','切换三杯溶液，保持两极间距、浸入深度等条件相同。杯中粒子已放大，水分子和少量自偶电离形成的离子未画出。',(x-1.13,-.384,-.058),(0,0,0),sea,'ice',minor=True)
 plinth(6.595,2.669,-1.654,.243)
 cradle(x,0,-1.628,1.203)
 jug(x,0,-1.499,1.199,2.083,div=0)
 part('待测液体','点杯中液体，更换种类。蔗糖溶于水后主要以中性分子存在，食盐溶于水后主要以水合离子存在。',(x-.51,-1.052,-.431),(0,0,0),teal,'resin',minor=True)
 fluid(x,0,-1.457,1.169,1.61,'34c4d3','85e6ed')
 part('探头','上下拖动整组电极，观察电极是否与液体接触。即使换成可导电的溶液，也得先检查回路是否接通。',(x,-.284,.741),(0,0,0),indigo,'enamel')
 box((x,0,.744),(2.756,.547,.238),'214a63',.066,rounds=5)
 box((x,0,.834),(2.716,.518,.071),'31728b',.029)
 for i,c in [(-1,'b5301e'),(1,indigo)]:
  a=x+i*.754
  box((a,0,-.151),(.168,.49,1.693),'4a565e',.032,kind='rock')
  for j in range(8):
   box((a+.085*i,.058*j-.204,-.173),(.006,.007,1.484),'7b8c96',.003)
  cyl((a,0,.819),.192,.167,c,n=36,b=.026,kind='rubber')
  cyl((a,0,.931),.103,.133,sil,n=24,b=.023,kind='steel')
  cyl((a,0,.999),.146,.119,c,n=25,b=.021)
  screw((a,0,1.047),.67)
  screw((x+i*1.278,0,.877),.647)
 part('导线','导线中有自由电子，电解质溶液中有可移动的离子。两处携带电荷移动的粒子种类不同。',(.164,-.282,1.17),(0,0,0),indigo,'rubber',minor=True)
 for i,c in [(-1,'be3322'),(1,'1c3342')]:
  a=x+i*.754
  q=m+i*.708
  y=.92 if i==1 else -.865
  curve([(a,0,.989),(a,y*.3,1.215),(a+.254,y,1.564),(a+.765,y+.125,1.663),*([(0.26,1.071,1.419),(.54,1.191,.464),(.849,1.188,-.551),(1.711,1.215,-.726),(q+.392,1.114,-.738),(q+.607,.874,-.704)] if i>0 else [((q+a)*.5,y*1.021,1.34),(q-.096,y,.151)]),*([(q+.678,.074,-.683),(q+.616,-.586,-.706)] if i>0 else []),((q if i<0 else q+.377),-.929,-.838),(q,-1.032,-.882),(q,-.917,-.982),(q,-.699,-.982)],.044 if i<0 else .041,c,10,7,kind='rubber')
 part('钠离子','蓝色球示意 Na⁺。食盐水中的钠离子能移动并携带正电荷，静止画面只展示少量代表粒子。',(x-.394,-.76,-.711),(0,0,0),cobalt,'porcelain',minor=True)
 pos=[(-.394,-.76,-.711),(.675,.658,-1.255),(.306,-.699,-1.177),(-.44,.351,-.149),(-.309,-.153,-1.266),(.19,-.226,-.716)]
 for a,b,d in pos:sphereMark((x+a,b,d),.151,'2383d6',plus=True)
 part('氯离子','绿色球示意 Cl⁻。两种离子同时参与导电。氯化钠溶液中，钠离子和氯离子的数目相等。',(x+.558,-.685,-.449),(0,0,0),moss,'porcelain',minor=True)
 for a,b,d in [(.558,-.685,-.449),(-.672,.372,-1.202),(-.355,-.695,-1.17),(.667,.638,-.142),(-.171,.218,-.81),(.042,-.88,-.285)]:sphereMark((x+a,b,d),.196,'4bb956')
 part('蔗糖分子','浅色的两瓣形状示意电中性的蔗糖分子，省略原子结构。溶解不一定意味着形成大量可移动的离子。',(x-.394,-.76,-.711),(0,0,0),'914815','porcelain',minor=True)
 for i,(a,b,d) in enumerate(pos):
  u=V((x+a,b,d));v=V((.791*cos(i*2),sin(i*2),.571)).normalized()
  atom(u-.113*v,.174,'e6ae65',19,11);atom(u+.136*v,.151,'ffcd85',17,11)
 part('指示灯','灯亮表示回路中有足够电流。看不出发光只能说明电流太小或回路未接通，不能由此断定绝对没有离子。',(m,-.341,.893),(0,0,0),'b56409','enamel')
 for z,r,h,c in [(-.211,.561,.21,indigo),(-.076,.428,.123,sil),(.01,.334,.091,'8d6c3b'),(.129,.275,.186,sil2)]:
  cyl((m,0,z),r,h,c,n=48,b=.019,kind='steel')
 for j in range(6):ring((m,0,.05+.045*j),.287,.022,sil,39,8,kind='steel')
 lathe((m,0,.266),[(.239,0),(.263,.102),(.341,.217),(.54,.414),(.619,.594),(.641,.781),(.606,.978),(.507,1.172),(.362,1.302),(.226,1.369),(.114,1.407),(0,1.413)],'e1eef1',57,Z,'ice')
 for i in [-1,1]:
  curve([(m+i*.096,0,.199),(m+i*.08,0,.582),(m+i*.223,0,.897),(m+i*.209,0,.966)],.012,sil2,8,4,kind='steel')
 pipe([(m+.431*(j/86-.5),.039*sin(.848*j),.965+.042*cos(.848*j))for j in range(87)],.011,'bf7723',8,kind='wax')
 for j in range(11):
  u=V((cos(pi*j/10),0,sin(pi*j/10)));a=V((m,0,.994))
  bar(a+.729*u,a+(.955 if j%2 else .827)*u,.022,'ffad18',8,kind='gold')
 part('检测器','指示灯只用于定性比较，亮度不表示实测的电导率。点显示屏更换待测液体，判断亮灯需要哪些条件。',(m,-.74,-.748),(0,0,0),petrol,'enamel',minor=True)
 box((m,0,-.953),(2.161,1.319,1.301),indigo,.061,rounds=4)
 box((m,-.629,-.959),(2.097,.098,1.223),'2b6579',.046)
 for i,c in [(-1,'bd381f'),(1,'152d3c')]:
  q=m+i*.708
  cyl((q,-.707,-.982),.171,.112,sil,-Y,26,.023,kind='steel')
  cyl((q,-.784,-.982),.134,.173,c,-Y,25,.023,kind='rubber')
  for j in [-1,1]:
   screw((m+i*.948,-.676,-.959+j*.515),.451,-Y)
   box((m+i*.705,j*.413,-1.589),(.197,.244,.068),'294055',.019,kind='rubber')
 lcdFrame(m,-.689,-.867,.944,.773,.128,.055,'376677')
 for j in range(7):box((m+.101*(j-3),-.689,-1.414),(.041,.021,.114),indigo,.008)
 o.study('溶液的导电性 电解质 非电解质 氯化钠 蔗糖 自由移动的离子','同一检测器中，食盐水能让灯明显发亮，主要是因为什么？','溶液里的电流与可自由移动的带电粒子有关。灯光只显示定性差异。',['溶液中有大量可移动离子','食盐水中有金属钠','所有可溶物质都会生成自由电子'],'氯化钠在水中解离成离子。蔗糖分子溶于水后基本不产生离子，蒸馏水本身的导电性也很弱。',
 controls=[select('fluidChoice','溶液',['蒸馏水','蔗糖水','食盐水'],2),slider('heightProbe','提起探头',0,100,0,'%'),select('particles','粒子示意',['隐藏','显示'],1)],first=2,layers=False,
 hint='拖动探头 · 点杯中液体切换溶液 · 点指示灯观察变化',
 presets=[['蒸馏水',dict(fluidChoice=0)],['蔗糖水',dict(fluidChoice=1,part=6)],['提起探头',dict(heightProbe=100)]],
 steps=['比较三种液体，记录灯是否明显发亮。','打开微观粒子示意，对照氯化钠和蔗糖在水中的存在形式。','选食盐水再提起探头，区分回路状态和导电能力。'])
 o.export()



def silicaCorner():
 o=glasswork('silicaCorner','二氧化硅 · 共用顶点的四面体','微观','高中',(.227,.276,1),1.025)
 c=V((0,0,0))
 rot0=rot(x=.126,y=-.136,z=-.064)
 directions=[rot0@V(t).normalized()for t in [(1,-1,1),(-1,1,1),(1,1,-1),(-1,-1,-1)]]
 L=.944
 points=[d*L for d in directions]
 part('中心硅','每个硅原子与四个氧原子相连，四个氧分布在一个四面体的顶点附近。点选硅看一个单元。',c,(0,0,0),'12618f','porcelain')
 atom(c,.309,'2770bd',36,26)
 def link(a,b):
  m=V(a).lerp(V(b),.5)
  join(a,m,.062,'5d8cb3',16,'resin')
  join(m,b,.062,'d3957d',16,'resin')
  cyl(V(a).lerp(V(b),.558),.073,.093,sil,b-a,16,.008,kind='steel')
 part('共用的氧','红色的顶点氧连接两个硅原子，成为相邻两个四面体的公共顶点。一个氧由两个硅氧四面体共用。',points[0],(0,0,0),ruby,'porcelain')
 for q in points:
  atom(q,.217,'e74723',29,16);link(c,q)
 part('硅氧四面体','半透明面是空间辅助线面。SiO₄ 表示一个硅周围有四个氧的局部结构，不能直接当作二氧化硅的化学式。',points[1].lerp(points[3],.47),(0,0,0),teal,'ice',minor=True)
 def unitFaces(coords,c,edge):
  for i,a in enumerate(coords):
   for b in coords[:i]:bar(a,b,.011,edge,8,'enamel')
  geo(coords,[(0,1,2),(0,3,1),(0,2,3),(1,3,2)],c,False,kind='ice')
 unitFaces(points,'55e4d1',petrol)
 # Fold each adjacent tetrahedron about a different Si–O–Si bridge. The
 # directions are representative, not an assignment to a silica polymorph.
 for j,a in enumerate(directions):
  line=a.cross(Y).normalized()
  alpha=.576*[-1,1,1,-1][j]
  axis=Matrix.Rotation(alpha,3,line)
  h=points[j]+L*(axis@a)
  orient=Matrix.Rotation(radians(34+j*18),3,axis@a)
  nodes=[h-L*(orient@(axis@d)) for d in directions]
  part('相邻四面体'+['一','二','三','四'][j],['顺着一根硅氧连接看过去，桥氧连接两个硅，交接处形成折角。','相邻四面体共用一个氧。模型中的外层结构只保留一小段，不代表有独立分子边界。','局部结构在空间中继续延伸。数原子之比时要考虑每个顶点氧被两个硅共用。','每个硅周围有四个氧，每个氧被共用两次，平均对应 4 × ½ = 2 个氧。'][j],h,(0,0,0),['945c14',sea,moss,petrol][j],'porcelain',minor=j!=0)
  atom(h,.288,'2774b3',31,18)
  for k,b in enumerate(nodes):
   if k!=j:atom(b,.184,'df4628',23,14)
   link(h,b)
  unitFaces(nodes,['ffd086','87bafc','97e2ac','7feada'][j],'d4881d'if not j else '739ead')
 basis=rot(3.098286,-.243799,1.289358)
 for obj in o.bodies.values():obj.v=[basis@V(k) for k in obj.v]
 for q in o.parts:
  x,z,y=q['pin']
  q['pin']=THREE(basis@V((x,-y,z)))
 o.study('二氧化硅 晶体 四面体 结构 共价 共享氧 硅氧骨架','每个硅周围有四个共用的氧。硅、氧原子个数之比是多少？','硅氧四面体由顶点相连。每个顶点氧计 ½，Si∶O = 1∶2。',['1∶2','1∶4','2∶1'],'图中画出的是网络片段。按共用关系计数，每个硅平均对应两个氧。',
 controls=[slider('neighbors','相邻单元',0,4,4,'个'),select('facesSi','辅助面',['隐藏','显示'],1)],first=1,layers=False,
 presets=[['一个单元',dict(neighbors=0)],['共用一个氧',dict(neighbors=1)],['两侧展开',dict(neighbors=2)]],hint='点中心硅看单元 · 点红色桥氧连接相邻结构',
 steps=['先看一个单元，数蓝色硅周围红色氧的个数。','逐个连接四面体，找出同时属于两个四面体的氧。','隐藏辅助面，沿硅氧键观察空间延伸方向。'])
 o.export()

def alloyCell():
 o=glasswork('alloyCell','合金的微观结构 · 置换与间隙','微观','高中',(.139,.493,1),1.039)
 centers=[V((-1.965,0,0)),V((1.965,0,0))];r=.449;D=.674
 examples=[[(u,v,w)for u,v,w in product(range(-2,3),range(-1,2),range(-1,2))if (u+v+w)%2==0],[(u,v,w)for u,v,w in product(range(-2,3),range(-1,2),range(-1,2))if (u+v+w)%2]]
 for k,C in enumerate(centers):
  body=[('表层金属原子','基体原子的排布用铜色球表示。观察同一层中的银色原子，它占据了原本属于基体原子的位置。'),('表层铁原子','以面心立方排列的铁原子为例。浅蓝色用来突出上层。分开三层后，留意蓝绿色小球与阵列间隙的位置。')][k]
  part(*body,C+V((-.674 if not k else .674,0,.674)),(0,0,.923),('9f450f' if not k else sea),'steel',minor=True)
  part(['置换原子','间隙原子'][k],['银色球与铜色球大小接近，占据了原先的金属原子位置。这里以置换型固溶体作示意。','小球位于周围六个铁原子形成的八面体间隙，示意碳进入奥氏体的间隙位置。为便于辨认，原子大小和数量比例经过调整。'][k],C+V((0,-.674,.674 if not k else 0)),(0,0,.923 if not k else 0),['435968',teal][k],'porcelain')
  part('中间金属层'if not k else'中间铁原子层','本层和上下两层错开。旋转模型看不同高度的原子排布。计数时注意表面截断的部分。',C+V((-.674,-.674,0)),(0,0,0),sea,'steel',minor=True)
  part('下层金属原子'if not k else'底层铁原子','沿竖直方向逐层对齐。新原子是替换已有位置，还是进入空隙，可以用相邻各层来判断。',C+V((0,-.674,-.674)),(0,0,-.923),sea,'steel',minor=True)
  for u,v,w in examples[0]:
   # Only the two highlighted substitution sites share the upper layer.
   alt=not k and (u,v,w)in[(0,-1,1),(-1,0,1)]
   piece(k*4+(1 if alt else [2,0,3][w]),'steel')
   pos=C+V((u,v,w))*D
   metal='e8eef2'if alt else (['aa5326','de883f','c86324'] if not k else ['7895ac','98c1d3','6d8a9d'])[w]
   ball(pos,r*(.96 if alt else 1),metal,24,15)
   if alt:ring(pos,r*.966,.018,'3e8394',34,6,-Y,'enamel')
  if k:
   piece(5,'porcelain')
   for u,v in [(0,-1),(-1,0),(1,0)]:
    pos=C+V((u,v,0))*D
    atom(pos,.189,'00c492',24,16)
 part('间隙周围的六个位置','连线只显示几何关系。将小球与邻近的六个中心相连，可以看到三个方向、每个方向各两个邻居。',centers[1]-X*D+Z*.415, (0,0,0),moss,'gold',minor=True)
 C=centers[1]-X*D
 for u in [-X,X,-Y,Y,-Z,Z]:
  bar(C,C+u*D,.027,gold,10,'gold')
 o.parts[5]['pin']=THREE(centers[1]-X*D)
 o.study('合金 固溶体 置换 间隙 奥氏体 铁 碳 金属结构','同样是向金属中引入其他原子，间隙型固溶体的特点是什么？','置换型占据原有阵列位置，间隙型占据原子间的空隙。',['新原子进入基体原子的空隙','所有新原子都替换基体原子','各原子形成一个独立分子'],'右图小球在周围铁原子之间。两幅图按结构示意，不能据此估算实际材料的含量。',
 controls=[slider('metalSize','金属球径',36,100,82,'%'),select('connectSix','间隙连线',['隐藏','显示'],1)],
 open=37,layerName='层间距离',first=5,splitPart=1,hint='拖动金属层 · 点小球看间隙 · 缩小球径辨认位置',
 presets=[['紧密排列',dict(metalSize=100,layer=0,connectSix=0)],['定位间隙',dict(metalSize=47,layer=29,connectSix=1,part=8)]],
 steps=['观察左边银色球，看它与周围金属球是否在同一层。','把层间距离拉大，寻找右边比铁原子小的球。','缩小金属球径，辨认围绕间隙的六个位置。'])
 o.export()



def micelleCut():
 o=glasswork('micelleCut','胶束剖面 · 亲水端与疏水端','物质','高中',(.111,.246,1),1.047)
 N=115;out=[];front=[];aft=[]
 # Regularly distributed representative single-tail surfactants.
 for j in range(N):
  z=1.-(2*j+1)/N
  a=j*pi*(3-sqrt(5))
  d=V((sqrt(1-z*z)*cos(a),sqrt(1-z*z)*sin(a),z))
  if d.dot(V((.232,-.948,.223)))>.387:front.append(d)
  else:aft.append(d)
 def latticeTail(d,j):
  u=d.cross(Y).normalized();v=d.cross(u).normalized()
  points=[d*(1.704-.102*r)+u*(.067*(1 if r%2 else -1)) + v*(.06*sin(r*.592+j)) for r in range(10)]
  points[0]=d*1.691
  pipe(points,.039,'d5761e',8)
  for n in [2,4,6,8,9]:ball(points[n],.054,'faab37',8,5)
 def crown(d):
  atom(1.765*d,.217,'269be5',19,12)
  ring(1.587*d,.128,.022,'115990',18,6,d,'enamel')
 d=max(aft,key=lambda p:p.z-.339*p.x)
 part('亲水头部','蓝色头部易与水作用。球形胶束中，它们朝向外部水相。点选头部，观察原来被遮住的外表面。',d*1.784,(0,0,0),cobalt,'porcelain')
 for a in aft:crown(a)
 d=min([d for d in aft if d.y<-.34],key=lambda p:p.x+.47*p.z)
 part('疏水尾部','橙色折线是烃链的简化符号，朝胶束内部聚集。它们和外围水接触的机会因此减少。',d*1.278,(0,0,0),'ad560e','resin')
 for j,a in enumerate(aft):latticeTail(a,j)
 part('疏水内区','黄色团块代表被增溶的少量油性物质。这里展示一种可能的聚集形态，胶束本身不需要有油才能形成。',(-.094,-.483,.12),(0,-.103,.087),'86530a','resin')
 for j in range(5):
  u=j*2.51
  ball((.264*cos(u),.277*sin(u),.138*sin(u*4)),(.343,.304,.381),['ffbe18','e78e0e','ffb72b','f58503','ffcb2e'][j],24,15,rot(x=.471*u,y=.858*u),e=1.128,warp=lambda u,v,q:V(q)*(1+.068*sin(u*tau*4)*sin(pi*v)**2))
 part('外侧分子层','这部分结构可以移开，方便从里面看分子排列。切面是观察方式，胶束在水中并没有这样一扇门。',max(front,key=lambda p:p.x)*1.748,(0,0,0),teal,'porcelain',minor=True)
 for j,a in enumerate(front):
  group('porcelain');crown(a)
  group('resin');latticeTail(a,j)
 part('周围的水','红白色小分子代表水。水位于胶束周围。这里只画出几处水分子来交代方向，不代表它们的真实数目。',(-2.37,-.309,.66),(0,0,0),ruby,'porcelain',minor=True)
 for j,pos in enumerate([(-2.37,-.309,.66),(-2.194,.015,-1.106),(-1.742,-.417,1.708),(2.384,.041,-.877),(2.375,.267,.694),(1.796,.222,1.64),(-2.691,-.262,-.21),(2.786,.033,.034)]):
  a=V(pos);atom(a,.154,'e95235',21,13)
  for k in [-1,1]:
   b=a+rot(z=j*.77,x=j*.52,y=j*.88)@V((.206*sin(k*radians(52.25)),0,.206*cos(radians(52.25))))
   atom(b,.099,'eef6fa',16,9);join(a,b,.044,sil)
 o.study('表面活性剂 胶束 乳化 亲水 疏水 油污 增溶','球形胶束分散在水中时，哪一部分主要朝向外侧的水？','在水中形成的球形胶束，亲水头部朝外，疏水尾部朝内。',['亲水头部','疏水烃链末端','二者都只朝向中心'],'亲水头朝向水相，疏水尾聚集在内部。胶束可能容纳少量油性分子。',
 first=2,layers=False,controls=[slider('cutMicelle','打开剖面',0,100,100,'%'),select('cargoMicelle','内区',['无油','含油'],1),select('waterMicelle','示意水分子',['隐藏','显示'],1)],
 presets=[['完整外表面',dict(cutMicelle=0,part=3)],['无油胶束',dict(cargoMicelle=0,part=1)],['移开外层',dict(cutMicelle=74,part=3)]],
 steps=['复原外侧分子层，辨认与水接触的头部。','移开一部分分子，找到橙色尾部的指向。','切换内区状态，想一想疏水性的物质容易停留在哪里。'],
 hint='点蓝色头部开合剖面 · 拖动外层分子 · 旋转比较内外')
 o.export()
def rubberNetwork():
 o=glasswork('rubberNetwork','橡胶 · 交联与拉伸','有机','高中',(.195,.335,1),1.035)
 L=2.046;radius=.242;freq=tau*5.43/(2*L)
 def pos(u,row):
  x=L*u;h=freq*x
  return V((x,radius*sin(h)+(.114 if row==1 else -.112),radius*cos(h)+.923*(1-row)))
 cols=['2077b6','14928c','405e9b']
 for i in range(3):
  part(['上层分子链','长链的弯曲','下层分子链'][i],[
  '一条彩色长线示意一条柔性的高分子链。每颗珠子表示一小段链，并不对应单个原子。',
  '拉开两端时，链段沿受力方向伸展。这里用规则弯曲的链代替真实材料中复杂的无规缠绕形态。',
  '撤去外力后，适度交联的链网通常能恢复接近原来的形状。模型只表现可逆形变的几何趋势。'][i],pos(-.23 if i!=1 else .35,i),(0,0,0),cols[i],'enamel',minor=i==2)
  pts=[pos(u,i)for u in np.linspace(-1,1,174)]
  pipe(pts,.06,cols[i],10)
  for j in range(55):
   u=j/27.-1
   a=pos(u,i)
   ball(a,.095,tint(cols[i],1.068 if j%3 else .896),13,8)
   if j%3==2:
    ring(a,.069,.015,'ade6fb',14,5,pos(u+.002,i)-a,'resin')
 part('含硫交联桥','金黄色短桥在不同长链之间建立连接，限制链间相对滑动。桥内黄色球只表示连接部位，并未指定每座桥的硫原子数。',pos(5/9,0).lerp(pos(5/9,1),.52),(0,0,0),'a6520d','gold')
 for i in range(2):
  for j in range(-3,4,2):
   u=(4*j+3-6*i)/27
   a,b=pos(u,i),pos(u,i+1)
   q=[a.lerp(b,j/5)+V((.0,-.064*(j%2)*sin(pi*j/5),0)) for j in range(6)]
   pipe(q,.051,'de8015',8)
   for t in q[1:-1]:atom(t,.081,'ffac11',12,8)
 for k in [-1,1]:
  part(('左夹具'if k<0 else'拉伸夹具'),('夹住一组链段的末端。两端可以对称分开，也可松开复原。'if k<0 else'向外拖动夹具，观察链段变得更平直。图中的伸长率对应夹具间距相对于初始间距的增加量。'),(k*(L+.247),-.316,.027),(0,0,0),indigo,'enamel',minor=k<0)
  q=k*(L+.196)
  box((q,0,0),(.456,.856,3.076),indigo,.083,rounds=4)
  box((q,-.417,0),(.384,.108,2.961),('1a8e8f'if k<0 else 'e87520'),.052,rounds=4)
  for j in [-1,1]:screw((q,-.479,1.239*j),.825,-Y)
  for j in range(13):box((q,-.48,.115*(j-6)),(.237,.038,.037),sil,.012,kind='steel')
  for i in range(3):
   a=pos(k,i)
   for j in [-1,1]:
    box((k*L,a.y,a.z+j*.105),(.099,.291,.102),sil,.023,kind='steel')
 o.study('有机高分子 天然橡胶 硫化 交联 弹性 形变 分子链','硫化时，在不同大分子链之间形成的桥起什么作用？','适度交联把多条长链连成网络，限制链之间的相对滑动。',['把长链连成网络','把橡胶完全分解成小分子','去除所有的碳原子'],'适度的交联既能限制链间滑动，又保留了部分链段改变构象的能力。',
 first=3,layers=False,controls=[slider('strainR','相对伸长',0,75,29,'%'),select('linkR','交联标记',['隐藏','显示'],1)],
 hint='拖动夹具 · 点金色桥观察连接 · 点长链拉开或复原',
 presets=[['自然状态',dict(strainR=0)],['拉伸状态',dict(strainR=75)],['单看链段',dict(strainR=14,linkR=0,part=1)]],
 steps=['在自然状态找到由一条长链通向另一条的黄色短桥。','拉开两端，观察长链沿夹具方向的伸展。','复原夹具，检查交联位置是否仍连接在相同的链段上。'])
 o.export()



def poreAdsorb():
 o=glasswork('poreAdsorb','活性炭 · 孔隙与吸附','物质','初中',(.149,.332,1),1.042)
 x=-2.098
 part('有色溶液','杯内的蓝色表示某种可被吸附的色素。拖动液体，比较吸附前后的颜色深浅。颜色变浅不表示所有杂质都已除尽。',(x-.128,-.756,-.212),(0,0,0),cobalt,'enamel')
 jug(x,0,-1.278,.959,2.217,up=50)
 fluid(x,0,-1.236,.925,1.672,'0045ae','0f97ef','resin',False)
 part('多孔碳的放大剖面','向内凹入的孔洞使材料具有很大的可接触表面积。碳块放大后示意孔壁，孔径和分布不代表实测样品。',(1.962,-.736,1.065),(0,0,0),indigo,'rock')
 # A continuous scalloped tessellation, with each depression cut separately.
 rng=random.Random(3238)
 centers=[];sites=[]
 def key(i,j):
  a=.572;b=.528
  return V((-.314+a*i+.028*sin(j*4+i),-.631+.055*sin(2.719*i)*cos(3.12*j),-1.166+b*j+.053*sin(.816*i+1.79*j)))
 def jitter(i,j,r,s):
  return (key(i,j)+(key(i+1,j)-key(i,j))*r+(key(i,j+1)-key(i,j))*s+
   (key(i+1,j+1)-key(i,j+1)-key(i+1,j)+key(i,j))*r*s)
 bd=[]
 for y in range(5):
  for k in range(6):
   edges=[key(k,y),key(k+1,y),key(k+1,y+1),key(k,y+1)]
   inn=jitter(k,y,rng.uniform(.408,.602),rng.uniform(.393,.616))
   def side(u):
    j=int(u*4)%4;s=(u*4)%1
    return edges[j].lerp(edges[(j+1)%4],s)
   if y==0:bd.append((k,edges[0]))
   if k==5:bd.append((y+6,edges[1]))
   if y==4:bd.append((16-k,edges[2]))
   if k==0:bd.append((21-y,edges[3]))
   vlen=rng.uniform(.301,.98);s0=rng.uniform(0,tau);dry=rng.uniform(.3,.836)
   centers.append(inn)
   def pt(u,v):
    f=1+.096*sin(tau*5*u+s0)+.146*sin(tau*3*u-.1*s0)+.043*cos(tau*7*u)
    a,h=[(.002,vlen),(.224*dry,vlen*.971),(.393*dry,vlen*.918),(.668*dry,vlen*.476),(.801*dry,.018),(.893*dry,-.044),(.953*dry,-.059),(1.,0.)][round(v*7)]
    point=side(u)
    if v==1:return point
    vec=point-inn
    return inn+vec.normalized()*vec.length**.35*.49*f*a+Y*(h+.032*sin(u*44+s0))
   colors=['152336','192433','242e40','26344c','304051','425461','354557','3d4b56']
   grid(28,7,pt,lambda u,v:tint(colors[round(v*7)],.956+.091*cos(tau*7*u+s0)),kind='rock')
   for n in range(4):
    u=rng.random();a=pt(u,6/7)
    ball(a,(.051,.034,.061),['3c4a52','4b5660','344553','627788'][n],8,4,rot(x=rng.random(),z=s0),kind='rock')
   u=(y*7+k*3)*.067%1
   grain=pt(u,4/7)-Y*.029
   sites.append(grain)
 boundary=[p for i,p in sorted(bd)]
 n=len(boundary)
 def rimpt(u,v):
  a=boundary[int(round(u*n))%n]
  q=a.copy();q.y=.659+.056*cos(tau*u*7)
  return a.lerp(q,v)+V((.031*sin(57*v+7*u),0,.017*cos(33*v-8*u)))*sin(pi*v)
 grid(n,17,rimpt,lambda u,v:tint('344557',1+.078*sin(98*v+22*u)+.155*cos(tau*u*8)),flip=True)
 geo([rimpt(j/n,1)for j in range(n)],[tuple(range(n))],'273547',False,True)
 part('色素微粒','蓝色小球代表色素。把滑块向右推，追踪它们从水中到孔表面的去向。球的位置仅表示吸附前后，不按比例描述运动过程。',sites[16],(0,0,0),cobalt,'porcelain')
 points=[]
 rows=list(range(len(sites)));rng.shuffle(rows)
 for index,k in enumerate(rows):
  j=index//6;t=tau*(index%6+j*.2)/6
  pt=V((x+.619*cos(t),.642*sin(t),-1.078+.333*j))
  dest=sites[k]
  o.variant=index
  atom(dest,.079,'36a9ff',15,9)
  points.append([THREE(pt),THREE(dest)])
 o.variant=None
 o.parts[2]['pin']=points[2][1]
 part('内部孔壁','吸附发生在表面，孔隙让更多内部表面也能接触溶质。单击标记比较孔洞内部和外缘。',sites[15]+V((-.082,0,.0)),(0,0,0),'a44f12','gold',minor=True)
 for j in [5,15,19]:
  ring(centers[j]-.093*Y,.264,.014,'ffa633',36,6,-Y)
  for a in range(6):
   p=V((cos(a*pi/3),0,sin(a*pi/3)))
   bar(centers[j]-.093*Y+p*.221,centers[j]-.093*Y+p*.265,.011,'ffba4e',7)
 part('观察架','杯和放大的孔壁并列，只用于追踪色素去向。吸附效果与材料表面、被吸附物等因素有关。',(1.142,-.721,-1.359),(0,0,0),petrol,'enamel',minor=True)
 plinth(7.213,2.263,-1.426,.186)
 cradle(x,0,-1.385,.977)
 for u in [-.13,2.941]:
  box((u,0,-1.224),(.245,1.567,.338),indigo,.042)
  box((u,-.721,-1.215),(.229,.186,.455),sil2,.034,kind='steel')
  screw((u,-.819,-1.198),.673,-Y)
 o.study('活性炭 吸附现象 表面积 色素 净水','活性炭的孔洞多，为什么有利于吸附部分色素？','孔隙提供较大的接触表面积。色素从溶液中转移到表面。',['可供吸附的表面积较大','色素一定都转变成了水','含有更多氧气，所以一定能杀菌'],'这里示意吸附和转移。水样看上去变清，并不能证明其他杂质已全部除去。',
 first=1,layers=False,trails=points,controls=[slider('loadedCarbon','吸附进度',0,100,67,'%'),select('showPore','标出孔隙',['关','开'],1)],
 presets=[['吸附前',dict(loadedCarbon=0)],['更多微粒被吸附',dict(loadedCarbon=100)]],
 hint='拖动微粒追踪去向 · 点有色溶液开始或暂停 · 转动剖面观察孔壁',
 steps=['先看左边杯中的色素，再看右边的孔隙。','点杯子追踪一部分色素的去向，比较颜色变化。','从侧面观察孔洞深度，分析孔隙与可接触表面积的关系。'])
 o.export()



def isotopeArc():
 o=glasswork('isotopeArc','同位素分离 · 质谱仪的偏转区','微观','高中',(.137,.218,1),1.029,False)
 b=-2.391;z=-.45
 part('偏转区','带正电的离子从下方垂直进入匀强磁场。圆点代表磁场垂直面板向外。这里仅展示速度选择之后的偏转区。',(.136,.439,1.47),(0,0,0),indigo,'enamel',minor=True)
 box((0,.661,.837),(6.459,.437,3.291),indigo,.129,rounds=5)
 box((0,.456,.834),(6.264,.157,3.198),'1d6175',.077,rounds=5)
 box((0,.371,.833),(6.116,.116,3.021),'13475d',.054,rounds=4)
 for i in range(14):
  for j in range(7):
   x=-2.751+i*.421;w=z+.221+j*.393
   ring((x,.313,w),.052,.005,'62adb5',17,5,-Y,'print')
   cyl((x,.306,w),.014,.009,'b9e6e6',-Y,10,.002,kind='print')
 for i in [-1,1]:
  for j in [-1,1]:screw((i*2.995,.329,.821+j*1.438),.613,-Y)
 part('入射狭缝','两种氖离子带相同的正电荷，入射速度相同，开始运动时方向也相同。点狭缝重放。',(b,-.247,-.773),(0,0,0),petrol,'steel',minor=True)
 for j,r,d,c in [(-2.047,.349,.242,indigo),(-1.749,.301,.392,sil),(-1.448,.271,.298,sea),(-1.04,.224,.548,sil2),(-.789,.266,.134,copper),(-.615,.166,.281,sil)]:
  cyl((b,0,j),r,d,c,n=34,b=.016)
 for j in range(6):ring((b,0,-1.689+.108*j),.306,.031,indigo,36,7)
 for q in [-1,1]:box((b+q*.246,0,-.487),(.256,.533,.092),gold,.023,kind='gold')
 for i,r in enumerate([2.163,2.3793]):
  color=['51f0e8','ffc54f'][i]
  def pt(t):return V((b+r*(1-cos(pi*t)),-.013-.018*i,z+r*sin(pi*t)))
  part(['质量数 20 的轨迹','质量数 22 的轨迹'][i],['青色轨道对应 ²⁰Ne⁺，半径较小。图中以质量数近似两种同位素的相对质量。','金色轨道对应 ²²Ne⁺。同速、同电荷条件下，质量较大者在同一磁场中的轨道半径较大。'][i],pt(.284+.354*i),(0,0,0),[teal,'ac5f0f'][i],'resin')
  pipe([pt(t)for t in np.linspace(0,1,134)],.021,color,8)
  for j in range(1,8):tinyArrow(pt(j/8-.018),pt(j/8),.022,color,'porcelain')
  part(['²⁰Ne⁺','²²Ne⁺'][i],['半圆的长度正比于半径。轻离子先到达接收板，落点离狭缝也近一些。','氖的这两种同位素具有相同的质子数和不同的中子数。右侧亮点对应较重的离子。'][i],pt(.49),(0,0,0),[petrol,'9f5312'][i],'porcelain',minor=True)
  atom(pt(.49),.112,color,24,14)
  mark(pt(.49)-Y*.115,-Y,.054,True,indigo,.009)
  part(['近落点','远落点'][i],'从狭缝沿水平量到这里，对应轨道的直径。拖动落点可以同步改变两个半圆的大小。',pt(1)-Z*.117,(0,0,0),['1c6087','b74c1c'][i],'enamel',minor=True)
  for h,r0 in [(-.091,.081),(-.138,.131)]:
   cyl(pt(1)+Z*h,r0,.063,color,n=29,b=.019)
  box(pt(1)+V((0,-.211,-.196)),(.169,.128,.215),color,.021)
 part('接收阵列','同一磁场中，若各离子以相同速度垂直入射，落点间距可以反映质荷比之差。调强磁场后，两个落点都靠近狭缝。',(1.826,-.263,-.763),(0,0,0),sea,'enamel')
 box((1.138,0,-.743),(3.795,.51,.336),sil2,.069,kind='steel')
 for j in range(33):box((-.652+.111*j,-.016,-.56),(.086,.441,.077),indigo,.013,kind='rubber')
 box((1.112,-.249,-.804),(3.723,.045,.052),'112937',.019)
 part('半径对照窗','匀强磁场力提供向心力。半径之比近似为 20∶22。改变磁场强弱影响半径，但不影响两者之比。',(.371,-.397,-1.546),(0,0,0),indigo,'enamel',minor=True)
 lcdFrame(.519,-.318,-1.454,4.751,.931,.208,.128)
 plinth(6.882,1.899,-2.206,.174)
 for j in [-1,1]:
  box((j*2.652,.569,-1.413),(.353,.319,1.793),sil,.067,kind='steel')
  box((j*2.652,.531,-2.07),(.593,.488,.228),indigo,.084)
 o.study('同位素 质谱法 半径 质荷比 磁场 氖离子','一价正离子以相同速度垂直进入同一匀强磁场，哪一种的轨道半径更大？','r = mv / (|q|B)。入射速度相同，半径与质量和电荷量绝对值之比成正比。',['²²Ne⁺','²⁰Ne⁺','半径相同'],'同为一价正离子，²²Ne⁺ 的质量更大，轨道半径也更大。',
 first=5,layers=False,controls=[slider('fieldMag','相对磁感应强度',92,165,100,'%'),slider('progressIon','飞行进度',0,100,54,'%'),select('guideArc','轨迹指引',['关闭','显示'],1)],
 presets=[['落点对照',dict(progressIon=100,part=8)],['磁场增强',dict(fieldMag=154,progressIon=100)],['隐藏轨迹',dict(guideArc=0,part=9)]],
 hint='点狭缝重放 · 拖动接收阵列改变磁场 · 比较两个落点',
 steps=['保持速度相同，比较两条彩色轨迹的半径。','播放偏转过程，观察到达接收板的先后顺序。','增大磁感应强度，比较半径如何变化。'])
 o.export()


# MATERIALS
if __name__=='__main__':
 for f in [bondGallery, waterBridge, dispersionPair, alloyRack, waferDie, fiberCable, glassCloth, hexoseBridge, cyclicHexoses, sulfurValence, emberPair, cylinderEye, buretteScale, saltLamp, silicaCorner, alloyCell, micelleCut, rubberNetwork, poreAdsorb, isotopeArc]:
  if active(f.__name__):f()
 publish('chem','MaterialsLab','studio-')


"""Work, energy and transfer stations, plus optical/acoustic benches.
Each working assembly is labelled and detachable in the classroom renderer.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from laboratories import *

def ribbedCable(a,b,r,c,n=12):
 a=V(a);b=V(b);d=b-a
 bar(a,b,r,c,n,'rubber')
 for u in [.04,.96]:
  trim(a+u*d,d,r*1.476,r*2.5,mark,'steel',14)
  trim(a+(u-.015 if u>.5 else u+.015)*d,d,r*1.562,r*.396,brass,'gold',16)
def gantry(center,width,depth,height,c=mark):
 x,y,z=center
 for s in [-1,1]:
  box((x+s*width/2,y,z+.5*height),(.128,depth,height),c,.021,kind='enamel')
  for u in [-1,1]:
   bar((x+s*(width*.5-.074),y+.338*depth*u,z+.059),(x+s*(width*.5-.074),y+.338*depth*u,z+height-.059),.018,silver,8,'steel')
 box((x,y,z+height),(width+.123,depth,.128),navy,.021,kind='steel')
 for a in [-1,1]:
  for b in [-1,1]:screw((x+a*.461*width,y+b*.306*depth,z+height+.066),.57)
def beltBench():
 o=panel('beltBench','皮带传动 · 转速比','力学','高中',(.18,.264,1),1.054)
 A=-1.668;B=1.278;h=.042;r1=.686;r2=r1*2
 for j,(x,r,c,number)in enumerate([(A,r1,'0b77a8',5),(B,r2,'b65d21',7)]):
  part(['主动轮','从动轮'][j],['小轮半径 10 cm。拖动小轮，注意开口带两只轮的转动方向。','大轮半径 20 cm。无滑动时两轮边缘接触皮带处的线速度相等，半径大的转得慢。'][j],(x+.591*(r-.071),-.153,h+.80666*(r-.071)),((2*j-1)*.592,-.112,.147),'0a6194' if not j else '97531c','enamel')
  at=V((x,0,h))
  profile(x,0,h,r-.154,r-.012,.24,c,'enamel',n=73)
  for s in [-1,1]:
   profile(x,.128*s,h,r-.139,r+.023,.036,alloy,'steel',n=68,bevel=.007)
   ring((x,.143*s,h),r-.108,.021,brass,65,7,FR,'gold')
   ring((x,.154*s,h),r-.034,.012,c,69,6,FR,'enamel')
  for i in range(number):
   a=pi/2+i*tau/number
   direction=V((cos(a),0,sin(a)))
   tip=at+direction*(r-.181)
   beam(at,tip,.107 if j==0 else .145,.137,c,.023)
   beam(at+direction*.15-Y*.073,tip-Y*.073,.034,.031,'ffe098' if j else 'b1def8',.009,kind='gold')
   ball(tip,(.147,.097,.147)if j else (.092,.081,.093),c,19,10,kind='enamel')
   screw(tip+FR*.094,.687 if j else .436,FR)
   if i==0:cyl(at+direction*(r-.068)+FR*.163,.055,.043,verm if not j else petrol,FR,24,.011)
  bushing(at,.24 if j else .19,.337)
  # Concentric woodruff key and indicator dot.
  ring(at+FR*.253,.101,.011,brass,33,7,FR,'gold')
 part('开口带','上下两条带边分别与轮缘相切。黄色标记随带走一圈，在大小轮上经过的弧长与皮带经过的长度相同。',(-.349,-.002,1.022),(0,0,.599),navy,'rubber')
 # Exact external tangent, with short and long wrap on the two pulleys.
 slope=asin((r2-r1)/(B-A));alpha=pi*.5+slope
 pts=[]
 for j in range(44):
  a=-alpha+j*alpha*2/43
  pts.append((B+r2*cos(a),0,h+r2*sin(a)))
 for j in range(30):
  a=alpha+j*(tau-2*alpha)/29
  pts.append((A+r1*cos(a),0,h+r1*sin(a)))
 pipe(pts,lambda u:(.041,.094),ink,12,closed=True)
 for y in [-.077,.077]:
  pipe([(q[0],y,q[2])for q in pts],.014,'576775',7,closed=True,kind='rubber')
 part('皮带标记','选一个固定的黄色标记，比较同一段时间内两轮轮缘通过的距离。模型不计皮带厚度、滑动和拉伸。',(A+r1*cos(alpha),-.039,h+r1*sin(alpha)),(0,.0,.603),'af6313','enamel',minor=True)
 tag=V((A+r1*cos(alpha),0,h+r1*sin(alpha)))
 box(tag,(.178,.169,.099),gold,.019,rounds=3)
 for j in [-1,1]:box(tag+V((j*.043,0,.049)),(.018,.146,.012),black,.004)
 part('同轴轮毂','同一刚体上各点的角速度相同。红点到转轴的距离比轴套大，所以它的线速度也更大。',(A,-.357,h),(0,0,0),navy,'steel',minor=True)
 cyl((A,-.314,h),.13,.121,brass,FR,28,.013,kind='gold')
 box((A,-.387,h+.068),(.027,.026,.093),verm,.008,kind='enamel')
 screw((A,-.393,h),.573,FR)
 part('轴承座','支撑两根互相平行的转轴。观察时固定轴心距和半径，只改变主动轮的转速与转角。',(1.216,.65,-1.408),(.0,.447,-.509),navy,'enamel',minor=True)
 # A coaxial fine scale behind the driven shaft.
 for j,(x,r)in enumerate([(A,r1),(B,r2)]):
  profile(x,.359,h,.337*r,.52*r,.184,navy,'enamel',52)
  for u in range(28):
   a=tau*u/28
   p=V((x+.418*r*cos(a),.262,h+.418*r*sin(a)))
   box(p,(r*.127 if u%7==0 else r*.072,.01,.018),brass if u%7==0 else silver,0,rot(y=-a),kind='steel')
  cyl((x,.378,h),.116,.88,mark,Y,29,b=.009)
 plinth(5.988,1.746,-1.68,x=.12,y=.368)
 for x in [A,B]:
  for j in [-1,1]:
   beam((x+j*.399,.628,-1.559),(x+j*.066,.628,h),.16,.234,'205270',.036)
   beam((x+j*.399,.487,-1.559),(x+j*.066,.487,h),.048,.034,silver,.012,'steel')
   box((x+j*.39,.61,-1.565),(.414,.571,.141),navy,.034,rounds=4)
   screw((x+j*.541,.481,-1.484),.71)
  cyl((x,.708,h),.254,.42,petrol,Y,36,b=.022,kind='steel')
  bushing((x,.52,h),.24,.194)
  box((x,.623,-1.008),(.659,.117,.112),mark,.021,kind='steel')
 # Compact drive motor at the left shaft.
 cyl((A,.94,h),.441,.479,teal,Y,43,.047)
 for j in range(12):
  a=j*pi/6
  bar((A+.437*cos(a),.731,h+.437*sin(a)),(A+.437*cos(a),1.131,h+.437*sin(a)),.021,navy,8,'steel')
 o.study('皮带传动 圆周运动 角速度与线速度 半径转速比','小轮每分钟转 120 圈，大轮半径是小轮的两倍。无滑动时大轮每分钟转几圈？','v = ω₁r₁ = ω₂r₂，n₂ / n₁ = r₁ / r₂',['60 圈','120 圈','240 圈'],'开口带使两轮同向转动。接触线速度相同，半径越大，角速度越小。动画为慢放，转速读数按实际参数计算。',
 steps=['拖动小轮恰好转一圈，对照轮缘色点。','按「慢放」，观察皮带标记与轮缘。','改变转速，再算两轮接触位置的线速度。'],
 controls=[knob('angle','小轮转角',0,1440,65,'°'),knob('speed','小轮转速',30,180,120,'转/分',5)],
 presets=[['从零开始',dict(angle=0,part=0)],['小轮一圈',dict(angle=360,part=1)]],layers=False,hint='转动两轮或拖标记 · 观察同一段皮带的路程')
 o.export()

def solarBench():
 o=panel('solarBench','太阳电池 · 入射角与功率','电学','高中',(.229,.256,1),1.031)
 a=.824;beta=-.542;N=V((0,-sin(a),cos(a)));long=V((0,cos(a),sin(a)))
 center=V((-.996,.14,.004));F=rot(x=a)
 def Q(x,y,z=0):return center+X*x+long*y+N*z
 part('光伏组件','光伏电池把一部分光能转化为电能。绕支架调节面板，让光尽量垂直入射。模型按有效面积 1.5 m²、转换效率 20% 计算。',Q(.411,-.337,.118),(-.304,-.355,.327),'005992','steel')
 for t,w,h,d,c,k in [(-.082,3.422,2.114,.173,mark,'steel'),(-.021,3.437,2.116,.092,alloy,'steel'),(.032,3.354,2.035,.056,black,'rubber'),(.073,3.284,1.96,.035,silver,'steel')]:
  box(Q(0,0,t),(w,h,d),c,.021,F,kind=k,rounds=5)
 # Si wafers with clipped corners, conductive fingers and main busbars.
 for i in range(7):
  for j in range(4):
   x=(i-3)*.465;y=(j-1.5)*.48
   c=['183981','224b96','1b3888','20579b','113f85'][(i+3*j)%5]
   points=[Q(x+q*.222,y+w*.227,.1)for q,w in [(-.81,-1),(.81,-1),(1,-.81),(1,.81),(.81,1),(-.81,1),(-1,.81),(-1,-.81)]]
   geo(points,[(0,1,2,3),(0,3,4,5),(0,5,6,7)],c,False,kind='enamel')
   for s in [-1,1]:
    box(Q(x+.08*s,y,.106),(.008,.478,.006),'96c7d5',0,F,kind='steel')
   for k in range(8):box(Q(x,y+(k-3.5)*.048,.104),(.411,.004,.005),'557fb7',0,F,kind='print')
 for i in [-1,1]:
  for j in [-1,1]:
   screw(Q(1.684*i,1.019*j,.043),.372,N)
   bar(Q(1.705*i,.93*j,.017),Q(1.705*i,1.003*j,.017),.021,ink,8)
 part('法线','法线垂直于面板。入射角是入射光与法线的夹角，垂直照射时入射角等于 0°。',Q(0,0,1.761),(.058,0,.325),teal,'resin')
 for i in range(10):bar(Q(0,0,.125+.153*i),Q(0,0,.22+.153*i),.022,'12edac',8,'enamel')
 pointer(Q(0,0,1.628),Q(0,0,2.189),'08bd88',.07,'enamel')
 for t in [0,.176]:
  bar(Q(t,0,.111),Q(t,0,.285),.01,teal,8)
 bar(Q(0,0,.285),Q(.176,0,.285),.01,teal,8)
 part('太阳光','入射光束的方向保持不变。图中的光照强度指垂直于光束的单位面积接收的功率。模型忽略云层与温度的影响。',Q(-1.624,0,2.812),(-.4,.136,.38),'bf5a0f','resin')
 S=N*cos(beta)+X*sin(beta);C=center+S*3.272
 ball(C,.409,lambda u,v:mix('ec5926','ffde44',.46+.366*sin((v-.12)*pi)+.069*cos(21*v+sin(u*87))),37,23,kind='resin')
 for j in range(16):
  v=V((cos(j*tau/16),0,sin(j*tau/16)))
  bar(C+v*.454,C+v*(.656 if j%2==0 else .566),.022,'eea124',9,'enamel')
 for k in [-1,0,1]:
  pt=center+long*(k*.537)
  bar(pt+S*.247,pt+S*(2.733 if k==0 else 2.457),.016,'fdaf24',9,'resin')
  pointer(pt+S*1.237,pt+S*.761,'ef811d',.054,'resin')
 part('转轴与支架','转轴通过面板中心，面板可以在同一光照下改变朝向。拖面板或点下方的「转向光源」，对比输出。',Q(0,-1.195,0),(.108,.324,-.531),navy,'steel',minor=True)
 plinth(6.833,2.661,-1.881,x=.063,y=.037)
 cyl(center,.064,2.54,silver,long,n=22)
 for j in [-1,1]:
  c=Q(0,1.219*j)
  pedestal(c.x,c.y,-1.839,.28,.747)
  bar((c.x,c.y,-1.714),c,.071,mark,24,'steel')
  cyl((c.x,c.y,-1.412),.114,.561,teal,n=31)
  for d in [-1.681,-1.147]:ring((c.x,c.y,d),.122,.014,brass,28,7,kind='gold')
  bushing(c,.177,.155,long*j)
 part('直流功率计','理想模型用 P = ηEA cosθ 估算最大可输出功率，E 表示法向光照强度。扬起面板时，查看示数怎样变化。',(2.872,-.549,-.693),(.471,-.251,0),'035573','enamel')
 box((2.071,0,-1.124),(1.991,.912,1.239),navy,.141,rounds=6)
 box((2.071,-.461,-1.124),(1.898,.137,1.058),alloy,.054,rounds=5,kind='steel')
 box((2.071,-.518,-.962),(1.637,.125,.52),ink,.049,rounds=5)
 for k in [-1,1]:
  x=2.058+k*.57
  grooved((x,-.551,-1.417),FR,.146,.116,red if k<0 else black,21)
  screw((x,-.633,-1.417),.634,FR)
  for t in [-1,1]:screw((2.071+.862*k,-.538,-1.132+.431*t),.427,FR)
  for t in [-1,1]:cyl((2.071+.671*k,.252*t,-1.737),.136,.161,mark,n=19,b=.014)
  curve([Q(0,-.302,-.237),Q(.009,-.226,-.734),(.288,-.129+k*.221,-1.731),(.942,-.702+k*.105,-1.768),(x-.155,-.928-.124*k,-1.704),(x,-.812,-1.417),(x,-.651,-1.417)],.031,red if k<0 else black,8,7,kind='rubber')
 for j in range(9):
  box((2.063+.069*(j-4),-.54,-1.431),(.028,.023,.113),ink,.009)
 part('用电器','灯的亮度示意可获得的电功率。图中没有蓄电池，调到无光时，灯熄灭。',(2.078,-.387,.569),(.08,.041,.614),'954918','ice',minor=True)
 for h,r,d,c in [(-.476,.467,.128,silver),(-.403,.402,.113,navy),(-.317,.284,.072,brass),(-.203,.227,.211,'7b91a5')]:
  cyl((2.061,0,h),r,d,c,n=34,kind='steel')
 for i in range(5):ring((2.061,0,-.286+.049*i),.226,.023,silver,31,8,kind='steel')
 lamp=[(.184,-.118),(.211,-.033),(.215,.039),(.298,.169),(.439,.343),(.513,.493),(.525,.601),(.501,.782),(.433,.908),(.307,1.028),(.183,1.088),(.0,1.131)]
 lathe((2.061,0,0),lamp,'ffe491',52,Z,'ice')
 for s in [-1,1]:bar((2.061+.057*s,0,-.127),(2.061+.166*s,0,.553),.022,mark,10,'steel')
 pipe([(2.061+.344*(j/63-.5),.026*sin(j*.661),.548+.026*cos(j*.661))for j in range(64)],.019,'ff8e21',7,kind='wax')
 for j in range(9):
  q=V((cos(j*pi/8),0,sin(j*pi/8)))
  bar(V((2.061,0,.6))+q*.619,V((2.061,0,.6))+q*(.827 if j%2==0 else .736),.018,'ffc72b',9,'wax')
 o.study('光能 电功率 光生伏特效应 光伏发电 能源 转换效率','当入射角从 0° 变为 60°，光强和效率都不变，模型预测输出功率怎样变化？','P = ηEA cosθ（理想平行光，效率固定）',['减为一半','变为两倍','保持不变'],'垂直于光束的等效受光面积为 A cosθ。cos60° = 0.5，所以理想输出功率是正对太阳时的一半。',
 steps=['找出绿色法线和橙色入射光之间的夹角。','拖动面板，比较 0° 和 60° 两个角度的功率。','固定入射角，改变光照强度后再读功率。'],
 controls=[knob('tilt','入射角',0,85,36,'°'),knob('sun','光照强度',0,1000,800,'W/m²',20)],
 presets=[['正对光源',dict(tilt=0,part=1)],['斜射 60°',dict(tilt=60,part=4)],['关灯对比',dict(sun=0,part=5)]],layers=False,first=0,hint='左右拖面板调入射角 · 上下拖太阳调光照')
 o.export()

def acDynamo():
 o=panel('acDynamo','交流发电机 · 线圈与滑环','电学','高中',(.256,.443,1),1.019)
 x=-1.122;z=.054;bottom=-1.54
 part('旋转线圈','线圈绕水平轴转动，穿过线圈的磁通量随之改变。此处用 7 圈铜线代表 100 匝线圈，面积按 0.01 m² 计算。',(x,.171,z+.847),(-.091,0,.844),'a84e17','gold')
 for j in range(7):
  t=x+(j-3)*.044
  r=.131;vs=[]
  for a in range(4):
   for h in range(7):
    ang=(a+h/6)*pi/2
    vs.append((t,.163+(.797-r)*(1 if a in [0,3]else -1)+r*cos(ang),z+(.87-r)*(1 if a in [0,1]else -1)+r*sin(ang)))
  pipe(vs,.022,'cb5b1d' if j%2 else 'e18434',9,closed=True,kind='gold')
 cyl((x,.02,z),.071,2.879,silver,Y,n=26,b=.01,kind='steel')
 for j in [-1,1]:
  y=.163+j*.796
  box((x,y,z),(.373,.127,.319),navy,.049,kind='enamel',rounds=4)
  cyl((x,y+j*.073,z),.114,.073,brass,Y,23,.011,kind='gold')
  box((x,.116,z+j*.871),(.343,.231,.091),teal,.02,kind='enamel')
  bar((x+j*.121,-.661,z+j*.096),(x+j*.121,-.807,z+j*.069),.022,'d3682b',11,'gold')
 part('磁极','气隙内磁感线方向从 N 极指向 S 极，图中忽略边缘效应。磁感应强度取 0.5 T。',(x-1.842,-.736,.602),(-.686,.0,.04),'ac391f','enamel')
 for j in [-1,1]:
  t=x+j*1.524;c='cb3926' if j<0 else '1763bc'
  box((t,.151,-.901),(.729,1.356,1.04),mark,.066,kind='steel')
  box((t,.168,-1.431),(.938,1.678,.16),navy,.047)
  for s in [-1,1]:
   screw((t+.311*s,-.456,-1.349),.631)
   box((t+.294*s,.161,-.931),(.051,1.372,1.021),alloy,.012,kind='steel')
  box((t,.142,z),(.837,1.659,1.431),c,.075,rounds=5)
  for i in range(6):
   box((t+j*.418,.146,z+.182*(i-2.5)),(.149,1.552,.121),alloy,.021,kind='steel')
  for h in [-1,1]:box((t+j*.19,.132,z+h*.681),(.066,1.729,.099),mark,.016,kind='steel')
  # Embossed pole letters.
  def letter(seq):
   for a,b in zip(seq,seq[1:]):bar((t+a[0],-.73,z+a[1]),(t+b[0],-.73,z+b[1]),.036,ivory,12,'porcelain')
  if j<0:letter([(-.156,-.241),(-.156,.243),(.156,-.243),(.156,.243)])
  else:letter([(.149,.161),(.076,.232),(-.087,.232),(-.151,.139),(-.138,.071),(.089,-.039),(.155,-.126),(.133,-.19),(.069,-.236),(-.126,-.215),(-.157,-.146)])
 for s in [-1,1]:
  pointer((x-.997,.489,z+s*.366),(x+.99,.489,z+s*.366),'56b8bd',.043,'enamel')
 part('集流环','两只完整的导电滑环分别连到线圈两端，随线圈一起旋转，互相绝缘。没有使用能自动换向的分裂环。',(x+.141,-1.122,z+.128),(0,-.442,.469),'9d6319','gold')
 for y in [-.913,-1.212]:
  cyl((x,y,z),.148,.218,navy,Y,n=33,b=.018,kind='rubber')
  cyl((x,y,z),.198,.146,'cd752f',Y,n=42,b=.009,kind='gold')
  for s in [-1,1]:ring((x,y+.061*s,z),.201,.009,'fec77e',39,7,FR,'gold')
  bar((x,y-.081,z+.116),(x,y-.081,z+.186),.012,ivory,7,'print')
 part('固定电刷','电刷抵住旋转的滑环，把线圈的两端接到外电路。观察刷子和滑环，一个固定，另一个转动。',(x-.366,-.932,z-.012),(-.081,-.45,-.308),navy,'steel',minor=True)
 for i in [-1,1]:
  y=-.913 if i<0 else -1.212;t=x+i*.53
  cyl((t,y,-.732),.064,1.426,alloy,n=27)
  box((x+i*.305,y,z),(.218,.104,.122),black,.013,kind='rubber')
  box((t,y,z),(.257,.211,.261),mark,.028)
  screw((t,y-.104,z),.718,FR)
  for y0,r,c in [(-.279,.084,ink),(-1.179,.108,brass),(-1.402,.128,navy)]:cyl((t,y,y0),r,.16,c,n=21)
  path=[(t,y,-.279),(t-.034*i,y-.162,-.931),(t,y-.261,-1.339),(.41,y-.247,-1.462),(1.688,y-.167,-1.379),(2.31+.354*i,-.681,-1.276),(2.314+.354*i,.027,-.76)]
  curve(path,.029,red if i>0 else black,10,6,kind='rubber')
 part('手摇柄','旋转摇柄，比较线圈法线平行和垂直磁场时的感应电动势。调节转速，观察峰值随转速的变化。',(x+.336,-1.611,.448),(0,-.569,0),petrol,'enamel')
 p=V((x,-1.447,z));u=p+V((.372,0,.48))
 beam(p,u,.133,.091,mark,.027,'steel')
 bushing(p,.139,.129)
 cyl(u+FR*.128,.099,.296,brass,FR,22,b=.014,kind='gold')
 grooved(u+FR*.23,FR,.106,.331,petrol,27)
 screw(u+FR*.408,.721,FR)
 part('电压示数','表针表示理想开路电压的瞬时值，中央为零。线圈每转半周，电动势方向改变，峰值与转速成正比。',(2.275,-.357,.249),(.27,-.366,.321),'ac3a21','steel')
 hand(2.317,-.207,.257,1.018)
 part('实验底座','外电路以高内阻电压测量为例。演示忽略滑环接触电阻与线圈内阻，动画作慢放处理。',(2.083,.051,-1.233),(.34,.122,-.351),navy,'enamel',minor=True)
 plinth(7.381,3.519,bottom,x=0,y=-.105)
 gauge(2.317,-.207,.257,1.018,4)
 for j in range(5):
  a=radians(218-256*j/4)
  stamp((2.317+.593*cos(a),-.387,.257+.593*sin(a)),str(-10+j*5),.128,navy)
 for i in [-1,1]:
  bar((2.317+i*.082,-.388,.089),(2.317,-.388,-.094),.019,ink,9)
  bar((2.317+.379*i,.027,-.717),(2.317+.379*i,.027,-1.406),.095,mark,18,'steel')
  pedestal(2.317+.379*i,.027,bottom+.037,.263,.694)
  for a1,r,c in [(-.946,.121,navy),(-1.109,.135,red if i>0 else black)]:
   cyl((2.317+.379*i,.027,a1),r,.139,c,n=22,b=.012)
  q=V((x,1.322,z))
  bar(q+V((0,0,-.05)),q+V((i*.37,0,-1.49)),.069,mark,16,'steel')
 bushing(q,.193,.238,Y)
 o.study('发电机 电磁感应 交流电 峰值 感应电动势 法拉第电磁感应定律','线圈转速加倍，其他条件相同，感应电动势的峰值怎样变化？','e = NBSω sinθ，θ 为线圈法线与磁场方向的夹角',['峰值加倍','峰值减半','峰值不变'],'峰值等于 NBSω。频率与转速成正比，电动势峰值也随角速度成正比变化。表针标明理想瞬时值，电压单位为 V。',
 controls=[knob('angle','线圈转角',0,360,71,'°'),knob('speed','线圈转速',0,180,90,'转/分',5)],presets=[['电压过零',dict(angle=0,part=5)],['正峰值',dict(angle=90,part=5)],['负峰值',dict(angle=270,part=5)]],
 steps=['拖动线圈，留意两只完整滑环与固定电刷。','选择正峰值与负峰值，对照两种姿态。','改变转速，读出频率和电压峰值。'],layers=False,hint='转动手摇柄 · 点慢放看表针换向 · 调整转速观察峰值')
 o.export()

def mast(x,y,z,h=2.16):
 def p(m,s,t):
  w=.283*(1-m)**1.71+.037
  return V((x+s*w,y+t*w,z+h*m))
 for a in [-1,1]:
  for b in [-1,1]:
   pad=p(0,a,b)
   box(pad,(.174,.154,.101),alloy,.016,kind='steel')
   bar(pad,p(1,a,b),.018,mark,8,'steel')
   for j in range(7):
    u=j/7;v=(j+1)/7
    bar(p(u,a,b),p(v,-a,b),.008,alloy,7,'steel')
    bar(p(u,a,b),p(v,a,-b),.009,mark,7,'steel')
    if a>0:bar(p(u,a,b),p(u,-a,b),.011,mark,7,'steel')
 for r,d in [(.803,.617),(.958,.448)]:
  bar((x-d,y,z+h*r),(x+d,y,z+h*r),.026,navy,11,'steel')
  for s in [-1,1]:
   bar((x,y,z+h*(r-.142)),(x+d*s,y,z+h*r),.016,mark,8,'steel')
   for j in range(5):cyl((x+d*s,y,z+h*r-.051-.033*j),.038,.026,teal,n=8,b=.006,kind='porcelain')
def damSection():
 from earthworks import patch,strata,fir,fb,hills,foam,homestead,shingle
 o=panel('damSection','水电站 · 水头与功率','电学','高中',(.344,.462,1),1.049)
 floor=-1.875;water=-1.197;h=1.053;x1=-3.471;x2=3.457;front=-1.514;rear=1.717
 part('上游水库','水头取上下游水面的高度差，模型忽略管道损失。上下拖动上游水面，观察功率怎样变。',(-2.54,-.108,h),(-.461,0,.191),'036c99','ice')
 edge=patch(lambda x,y:h+.017*sin(21*y+sin(7*x))+.006*sin(27*x),lambda x,y,z:mix('0f86a7','4eccc5',unit(.36+.24*fb(x,y,1.93)+.19*sin(9*x-3*y))),x1,-1.184,front,1.241,36,39,'ice')
 n=len(edge)
 for i,(a,b)in enumerate(zip(edge,edge[1:]+edge[:1])):
  for j,(h0,h1)in enumerate([(-.612,.172),(.172,.987),(.987,1.053)]):
   p,q=V((a[0],a[1],h0)),V((b[0],b[1],h0))
   t,u=V((b[0],b[1],h1 if j<2 else b[2])),V((a[0],a[1],h1 if j<2 else a[2]))
   geo([p,q,t,u],[(0,1,2,3)],(['0c5578','0b577f','0589ae','0589ae'],['0589ae','0589ae','32c0cf','32c0cf'],['32c0cf','32c0cf','baf8ed','baf8ed'])[j],False,kind='resin')
 for j in range(46):foam(rnd(x1+.207,-1.462),rnd(front+.089,1.132),h+.013,rnd(.068,.36),'bcece9',.02)
 part('拦水坝','坝体维持上下游水位差。水经过进水口进入压力管道，从上游流向低处。',(-.976,-.881,1.432),(0,.107,.495),navy,'rock')
 # Gravity dam with a narrowed crest, elevator house and intake bridge.
 sec=[(-1.339,floor),(.122,floor),(-.861,1.949),(-1.219,1.95)]
 for y,v in [(front,1),(1.43,0)]:geo([(x,y,z)for x,z in sec],[(0,1,2,3)],'a8b7b6',False,v==0)
 for a,b in zip(sec,sec[1:]+sec[:1]):
  pts=[(x,y,z)for y in [front,1.438]for x,z in [a,b]]
  geo(pts,[(0,2,3,1)],'a9b6b6',False)
 for y in [-1.193,-.426,.331,1.104]:
  beam((-.811,y,1.875),(.131,y,-1.716),.113,.147,'c3cbc6',.029,'rock')
  bar((-1.246,y,2.113),(-.833,y,2.113),.026,brass,12,'gold')
 for j in range(8):
  x=-1.212+.158*j
  d=1.834-max(0,x+.85)*3.88
  bar((x,front-.011,floor+.016),(x,front-.011,d),.012,'7f8f92',7,'steel')
 box((-1.049,-.01,1.982),(.56,3.071,.106),alloy,.02,kind='steel')
 for s in [-1,1]:
  x=-1.046+.245*s
  for j in range(15):bar((x,-1.396+.207*j,2.03),(x,-1.396+.207*j,2.203),.013,navy,8,'steel')
  bar((x,-1.444,2.198),(x,1.507,2.198),.021,brass,10,'gold')
 homestead((-1.047,.983,2.033),.678,'b5482c',pi/2)
 part('压力管道','水流携带能量进入水轮机。拖动管道调节流量 Q，单位为每秒通过的立方米数。',(-.648,-1.697,-.321),(-.212,-.376,.262),petrol,'steel')
 path=[(-1.674,-.62,.011),(-1.678,-1.321,.011),(-1.461,-1.657,.011),(-1.103,-1.697,-.011),(-.673,-1.699,-.314),(-.145,-1.698,-.662),(.496,-1.695,-.914)]
 curve(path,.144,'366588',16,6,kind='steel')
 for j in range(7):
  a=V(path[2]) if j==0 else V(path[3]).lerp(V(path[-1]),(j-1)/5)
  if j:a.z-=.057*sin((j-1)*pi/5)
  d=X if j==0 else V((1,0,-.621))
  cyl(a,.173,.069,alloy,d,22,.011,kind='steel')
  ring(a,.176,.012,brass,25,7,d,kind='gold')
 for a in [(-1.427,-1.674,.018),(-.65,-1.709,-.317),(.011,-1.695,-.718)]:
  p=V(a)+FR*.185
  pointer(p,p+V((.187,0,-.113)),gold,.026,'gold')
 part('水轮机','水流推动叶片，带动轮轴与发电机转子。金色叶轮在这里做慢转演示，转速只表示运行状态。',(.971,-1.636,-.376),(.16,-.546,.079),'a4510f','gold')
 t=V((.982,-1.483,-.752));profile(*t,.46,.571,.203,brass,'gold',61)
 for j in range(12):
  a=j*tau/12
  def blade(u,v):
   r=.094+.421*u;theta=a+.578*u-.106*sin(pi*v)
   return t+V((r*cos(theta),.22*(v-.5),r*sin(theta)))
  grid(9,4,blade,lambda u,v:tint('e29536',.78+.24*cos(pi*v)),loop=False,kind='gold')
  pipe([blade(i/11,0)for i in range(12)],.018,'ffd078',7,kind='gold')
 bushing(t+FR*.079,.169,.213)
 part('发电机','转子和定子发生相对运动，利用电磁感应发电。图中把水轮机和发电机的总效率设为 80%。',(1.369,-.359,-.247),(.255,.442,.18),teal,'enamel')
 cyl((.982,-.128,-.659),.591,1.69,teal,Y,48,.104)
 cyl((.982,-1.229,-.752),.117,.901,silver,Y,23,kind='steel')
 for j in [-1,1]:
  y=-.128+j*.694;cyl((.982,y,-.659),.617,.102,navy,Y,41,.016)
  ring((.982,y,-.659),.615,.019,brass,43,8,Y,'gold')
 for i in range(16):
  a=tau*i/16
  bar((.982+.596*cos(a),-.709,-.659+.596*sin(a)),(.982+.596*cos(a),.493,-.659+.596*sin(a)),.026,alloy,9,'steel')
 box((.982,-.199,.003),(.547,.849,.227),navy,.04)
 for i in [-1,1]:
  for j in range(4):cyl((.982+i*.145,-.223,.119+.049*j),.054,.038,silver,n=12,kind='steel')
 box((.97,-.07,-1.342),(1.375,1.654,.422),navy,.068)
 part('输电线路','电能通过输电线路送往用电区域。功率和发出的电能需要区分，总发电量还要看运行时间。',(2.68,.661,.962),(.438,0,.417),'344e6e','steel')
 mast(2.664,.65,-.972,2.251)
 for s in [-1,1]:
  a=2.664+.617*s
  curve([(.982+s*.145,-.223,.293),(1.642+.49*s,-.097,.516),(a,.65,.698)],.013,ink,8,6)
 part('下游河床','下游水面是测量水头的另一个基准。上下游水位差变小，可利用的重力势能随之减少。',(2.539,-.918,water),(.17,0,-.269),'186687','rock',minor=True)
 plate((0,.093,floor-.154),7.151,3.551,.149,ink,'9caab0')
 def rise(x,y):
  a=-.612 if x<-1.239 else -1.589
  if y>=1.171:a+=.214+.381*max(0,y-1.17)+.172*hills(x,y)
  return a
 strata(patch(lambda x,y:-.607+.029*hills(x,y),'9b9971',x1,-1.237,front,rear,24,18),floor,rough=.522)
 strata(patch(lambda x,y:-1.04+.052*hills(x,y),'92a450',-.119,x2,.129,rear,37,14),floor,rough=.29)
 strata(patch(lambda x,y:water+.011*sin(x*21+y*11),'148fa9',-.106,x2,front,.16,49,22,'ice'),floor,['085473','126e96','158eaf','3ab8ca'],.044,kind='resin')
 strata(patch(lambda x,y:rise(x,y)+.61+.097*fb(x,y,2.1),'64864c',x1,-1.237,1.223,rear,26,11),floor,rough=.45)
 for j in range(7):fir(-3.23+j*.28,rnd(1.33,1.52),.236,rnd(.381,.684))
 for j in range(12):
  x=rnd(.272,3.341);y=rnd(1.087,1.591)
  fir(x,y,-1.039,rnd(.237,.643))
 for j in range(21):
  x=rnd(1.561,3.32);shingle(x,rnd(-.039,.142),water+.023,rnd(.044,.147),'84755b')
  foam(x,rnd(-1.461,-.137),water+.019,rnd(.103,.266))
 o.study('水力发电 电功率 能量转换 水头 水轮机 重力势能','流量、效率不变时，水头由 20 m 提高到 40 m，估算输出功率怎样变化？','P = ηρgQH，η 取 80%，ρ 取 1 000 kg/m³，g 取 9.8 N/kg。',
 ['约为原来的两倍','约为原来的四倍','保持不变'],'每秒有质量 ρQ 的水通过，单位质量的水减少重力势能 gH。两者相乘并乘效率，就是简化模型的输出功率。',
 controls=[knob('head','有效水头',20,40,30,'m'),knob('flow','通过流量',0,30,18,'m³/s'),knob('phase','叶轮转角',0,360,31,'°')],
 steps=['沿水库、管道、水轮机、发电机找到能量传递的顺序。','保持通过流量，拖动水面比较水头和功率。','把流量调为零，观察水库有水时能否继续发电。'],
 presets=[['高水位',dict(head=40,part=0)],['小流量',dict(flow=6,part=2)],['停机',dict(flow=0,part=3)]],layers=False,first=3,hint='上下拖动上游水面 · 横拖管道调流量 · 点击启动')
 o.export()

def lightMix():
 o=panel('lightMix','三色灯 · 色光的合成','光学','初中',(.074,.302,1),1.046)
 order=[('红光灯','d3312c','f23728'),('绿光灯','157844','26c964'),('蓝光灯','195fb1','2468cb')]
 targets=[(-.689,.783),(0,-.249),(.689,.783)]
 for j,(name,tone,col)in enumerate(order):
  x=(j-1)*1.935
  a=V((x,-1.151,-.897))
  b=V((targets[j][0],1.052,targets[j][1]))
  d=(b-a).normalized()
  part(name,['红光与绿光重叠时可以得到黄光。关闭蓝光灯，观察中央重叠区域。','绿光与蓝光等强叠加时，重叠部分接近青色。单独调节绿灯，观察色彩的变化。','蓝光与红光等强叠加时，重叠处接近品红色。再加入适量绿光，观察中央重叠区域。'][j],a-d*.313,((j-1)*.32,-.233,0),tone,'enamel')
  pedestal(x,-1.156,-1.587,.332,.832)
  cyl((x,-1.156,-1.246),.081,.338,mark,n=27,kind='steel')
  cyl((x,-1.156,-1.173),.139,.208,col,n=31,b=.021)
  for k,r,w,c,f in [(-.374,.367,.158,ink,'rubber'),(-.112,.334,.487,col,'enamel'),(.189,.373,.092,mark,'steel'),(.276,.311,.163,navy,'enamel'),(.358,.278,.038,silver,'steel')]:
   cyl(a+d*k,r,w,c,d,44,.021,kind=f)
  grooved(a+d*.081,d,.344,.136,mark,34,kind='steel')
  grooved(a-d*.302,d,.366,.119,ink,36)
  for t in [-.394,-.238,.162,.302]:ring(a+t*d,.351 if t<.18 else .297,.012,brass,36,7,d,'gold')
  ball(a+d*.353,(.248,.244,.097),col,30,16,rot=align(d),kind='resin')
  ring(a-d*.459,.28,.03,col,35,8,d,'resin')
  for i in range(5):bar(a-d*.472+X*.148+V((0,0,(i-2)*.061)),a-d*.472-X*.148+V((0,0,(i-2)*.061)),.014,'9baeba',7,'steel')
  # Elliptic frustum maps a lens aperture to a circle on the screen.
  def illum(u,v):
   ang=u*tau;v=v**1.24
   start=a+.387*d+align(d)@V((.214*cos(ang),.214*sin(ang),0))
   end=b+V((1.121*cos(ang),0,1.121*sin(ang)))
   return start.lerp(end,v)
  grid(36,6,illum,col,kind='ice')
 part('混色光屏','三束色光同时照在同一区域时，屏上各处接收的光相加。等强的红、绿、蓝光在中心能合成白光，不同于颜料混合。',(2.305,1.08,.787),(0,.231,.335),navy,'enamel')
 box((0,1.31,.202),(5.83,.288,3.793),navy,.114,rounds=6)
 box((0,1.182,.202),(5.673,.103,3.708),alloy,.041,rounds=4,kind='steel')
 box((0,1.103,.202),(5.595,.094,3.616),ink,.042,rounds=4)
 for s in [-1,1]:
  for k in [-1,1]:
   screw((s*2.819,1.142,.202+1.779*k),.468,FR)
  box((s*2.76,.985,-1.663),(.383,.73,.168),mark,.041,kind='steel')
 part('调光面板','灯具的旋钮可以分别控制三个通道。试着关掉其中两盏灯，再点亮另一盏，观察光屏。',(2.277,-1.576,-1.591),(.309,-.227,-.176),petrol,'steel',minor=True)
 plinth(6.245,3.749,-1.644,x=0,y=-.045)
 for s in [-1,0,1]:
  z=-1.626
  t=s*1.934
  box((t,-1.773,z),(.877,.336,.226),navy,.053,kind='enamel')
  cyl((t,-1.906,z),.108,.102,alloy,FR,n=21,b=.018)
  grooved((t,-1.992,z),FR,.105,.091,order[s+1][2],19,kind='enamel')
  box((t,-2.043,z+.064),(.016,.015,.062),ivory,.003)
  for j in [-1,1]:screw((t+.332*j,-1.946,z),.494,FR)
 o.study('光学 三原色 色光混合 光照 强度 RGB','红光和绿光等强照在白色光屏同一处，通常看到什么颜色？','光屏上 RGB 三通道的光按强度叠加。',['黄色','蓝色','黑色'],'红光和绿光在光屏上叠加为黄光。再叠加相当强度的蓝光，可接近白光。显示颜色和亮度按屏幕通道作近似演示。',
 controls=[knob(k,t,0,100,100,'%',5)for k,t in zip(['red','green','blue'],['红光','绿光','蓝光'])],layers=False,first=3,
 steps=['点一盏灯切换亮灭，分辨每束光照到的位置。','只开红灯、绿灯，看两束光相交处。','打开三色灯，减小一个通道的强度，观察中心颜色。'],
 presets=[['红与绿',dict(blue=0,part=0)],['红与蓝',dict(green=0,part=2)],['绿与蓝',dict(red=0,part=1)]],hint='点击灯筒开关灯 · 竖直拖动分色调光')
 o.export()

def liftDynamometer():
 o=panel('liftDynamometer','电梯测力 · 超重与失重','力学','高中',(.215,.205,1),1.045)
 A=-1.311;B=.05;H=2.129;C=(A+B)*.5;r=(B-A)/2;L=-2.446
 # Twin-sheave drive, lifted mass, instrumented floor and a travelling counterweight.
 part('轿厢','拖动轿厢查看行程。每次运行共 6 秒，先加速 1.5 秒，再匀速 3 秒，最后减速 1.5 秒。图中行程与轿厢比例做了压缩。',(A-.77,-.421,-.268),(-.456,0,.0),petrol,'enamel')
 box((A,.482,-.04),(1.662,.108,1.968),'9dbec6',.038,rounds=3)
 for s in [-1,1]:
  for v in [-1,1]:
   x=A+s*.842;y=.437*v
   box((x,y,-.075),(.078,.098,2.058),'216582',.023,kind='enamel')
   box((x+.027,y-.049,-.086),(.013,.013,1.791),silver,.004,kind='steel')
  box((A+s*.822,0,-.077),(.078,.924,1.961),glass,.025,kind='ice')
  box((A,-.024,-.078+s*1.036),(1.874,1.177,.151),navy,.039,rounds=4)
  box((A,-.037,-.078+s*1.049),(1.904,1.18,.053),brass,.021,kind='gold')
  box((A+s*.721,-.611,.958),(.19,.019,.098),teal,.009)
  for j in [-1,1]:
   box((A+s*.937,.051,-.045+.718*j),(.189,.342,.161),mark,.029,kind='steel')
   cyl((A+s*.956,-.129,-.045+.718*j),.071,.028,alloy,Y,17,.011,kind='steel')
  for j in range(6):box((A+s*.622,.408,.37-.129*j),(.114,.038,.042),alloy,.006,kind='steel')
 # Positive travel shrinks the lift strand and extends the return strand.
 part('承重钢绳','两边钢绳绕过同一曳引轮，一侧上升，另一侧下降。这里假定钢绳不伸长、不打滑。',(A,-.006,1.592),(0,0,0),navy,'steel',minor=True)
 for i in [-1,0,1]:bar((A,i*.058,1.037),(A,i*.058,H),.024,'485966',9)
 part('对重','对重与轿厢反向运动，用来平衡一部分负载。它不改变判断物体超重和失重所依据的加速度方向。',(B,-.197,.031),(.367,0,0),'916519','steel')
 for j in range(8):
  t=(j-3.5)*.131
  box((B,0,t),(.498,.514,.118),'cf8828',.019,kind='gold')
  box((B,-.264,t),(.29,.022,.036),navy,.007)
 for i in [-1,1]:
  box((B,.0,i*.594),(.578,.524,.108),navy,.029,kind='enamel')
  box((B+i*.191,-.26,.0),(.044,.046,1.122),silver,.008)
  screw((B+i*.181,0,.654),.547)
 part('回程绳段','在绳长不变的近似下，对重与轿厢在同一时间内经过相等的路程。',(B,0,1.468),(0,0,0),navy,'steel',minor=True)
 for i in [-1,0,1]:bar((B,i*.058,.624),(B,i*.058,H),.024,'485966',9)
 part('曳引轮','转动轮缘带动两侧的钢绳。看轮缘的橙色标记，改变运行方向时转向也随之改变。',(C,-.157,H+.518),(0,0,.281),navy,'steel',minor=True)
 profile(C,0,H,.459,r-.028,.246,mark,'steel',66)
 for j in [-1,1]:profile(C,.113*j,H,.508,r+.014,.054,teal,'enamel',56)
 ring((C,-.159,H),.592,.019,alloy,61,8,FR,'steel')
 for j in range(6):
  a=tau*j/6
  beam((C,0,H),(C+.502*cos(a),0,H+.502*sin(a)),.098,.096,mark,.021,'steel')
  screw((C+.498*cos(a),-.148,H+.498*sin(a)),.389,FR)
 cyl((C,-.18,H+.588),.069,.027,amber,FR,n=17,b=.008,kind='enamel')
 bushing((C,-.033,H),.192,.226)
 part('测力台','箱子随轿厢一起运动。支持力的大小就是测力台示数，等于物体对台面的压力大小。保持运动方式，换用不同质量的箱子。',(A,-.553,-.855),(.0,-.327,0),'006e92','steel',minor=True)
 for h,w,d,t,c,k in [(-.972,1.397,1.044,.144,alloy,'steel'),(-.871,1.244,.937,.072,teal,'enamel'),(-.801,1.072,.861,.079,mark,'steel')]:
  box((A,-.04,h),(w,d,t),c,.026,kind=k)
 for u in [-1,1]:screw((A+u*.583,-.553,-.962),.341,FR)
 part('箱内重物','向上加速或向下减速时，支持力大于重力。向下加速或向上减速时，支持力小于重力。质量和重力都没有改变。',(A,-.409,-.345),(0,-.777,.272),'a35313','wood')
 box((A,0,-.38),(.946,.745,.784),'b1612b',.062,rounds=4)
 for j in range(5):
  box((A,-.379,-.652+j*.139),(.866,.023,.132),['cc7a38','ecaa60','d99351'][j%3],.011)
  box((A,.123*(j-2),.008),(.86,.121,.021),'dc9244',.007)
 for s in [-1,1]:
  box((A+s*.291,0,-.369),(.071,.811,.824),navy,.028,kind='steel')
  for h in [-.081,-.681]:screw((A+.292*s,-.418,h),.313,FR)
 box((A,-.401,-.308),(.341,.026,.235),milk,.008,kind='print')
 pointer((A,-.423,-.379),(A,-.423,-.222),teal,.028,'enamel')
 part('支持力方向','绿色箭头表示测力台对物体的支持力。箭头长度随力的大小变化，蓝色箭头代表同一箱子的重力。箭头错开放置以便比较大小，不标实际作用点。',(A+.309,-.456,.428),(0,0,0),'006a51','resin',minor=True)
 pointer((A+.281,-.476,-.691),(A+.281,-.476,.421),'089764',.069,'resin')
 part('重力方向','重力总是指向地面，与运动方向无关。模型取 g = 10 N/kg。',(A-.382,-.523,-.121),(.0,0,0),'175eb4','resin',minor=True)
 pointer((A-.298,-.481,.413),(A-.298,-.481,-.699),'126cca',.069,'resin')
 part('测力表示数','读表比较不同阶段的压力。向下运动也可以处于超重状态，要看加速度方向，不能只看速度方向。',(2.01,-.327,.209),(.301,-.156,.093),'ab3c1d','steel')
 hand(1.974,-.154,.211,1.169)
 part('机架与表盘','表盘单位为牛，表示乘梯物体的视重。加速度为零时，读数回到重力大小，静止和匀速运动都满足这一点。',(-2.485,.457,.149),(0,.19,-.278),navy,'steel',minor=True)
 plinth(6.129,1.987,L,x=.281,y=.091)
 for t in [A-1.049,A+.994,.414]:
  box((t,.233,.032),(.096,.17,4.901),mark,.018)
  box((t,.148,.032),(.036,.008,4.903),ivory,.003,kind='steel')
  box((t,.232,L+.14),(.248,.384,.249),navy,.027,kind='enamel')
  for j in range(16):box((t,.14,-1.94+j*.272),(.081,.013,.016),brass,.004,kind='gold')
 box((-.959,.412,2.152),(3.024,.384,.26),navy,.035,kind='enamel')
 cyl((C,.36,H),.337,.54,teal,Y,n=37,b=.052)
 for i in [-1,0,1]:pipe([(C+r*cos(a),i*.058,H+r*sin(a))for a in np.linspace(0,pi,45)],.024,mark,8)
 gauge(1.974,-.154,.211,1.169,5)
 for j in range(6):
  a=radians(218-256*j/5)
  stamp((1.974+.708*cos(a),-.351,.211+.708*sin(a)),str(j*200),.128,navy)
 for a,b in zip([(-.11,-.28),(-.11,.022),(.113,-.287)], [(-.11,.022),(.113,-.287),(.113,.022)]):
  bar((1.974+a[0],-.358,.211+a[1]),(1.974+b[0],-.358,.211+b[1]),.017,ink,9)
 pedestal(1.974,.077,L+.051,.744,1.409)
 cyl((1.974,.078,-1.415),.186,1.319,mark,n=36,b=.022,kind='steel')
 box((1.974,-.164,-1.423),(1.944,.465,.665),navy,.081,kind='enamel',rounds=6)
 box((1.974,-.393,-1.423),(1.876,.053,.583),alloy,.023,kind='steel',rounds=5)
 o.study('牛顿第二定律 电梯 超重与失重 视重 弹力','电梯正在向下运动并逐渐变慢，物体对测力台的压力怎样？','向上为正，N − mg = ma，视重 N = m(g + a)',['大于重力','等于重力','小于重力'],'向下减速时加速度向上，支持力比重力大。测力台读数增大，物体处于超重状态。模型按分段匀变速和匀速运动计算。',
 controls=[pick('travel','运行方向',['上行','下行']),knob('elapsed','运行时间',0,6,1,'s',.05),knob('load','物体质量',40,80,60,'kg',5)],
 steps=['选择上行，依次拖到启动、匀速和制动阶段。','观察表针、支持力和重力箭头。','换成下行，对比开始和结束时的加速度方向。'],
 presets=[['上行匀速',dict(elapsed=3,part=9)],['向上减速',dict(elapsed=5,part=9)],['向下减速',dict(travel=1,elapsed=5,part=9)]],layers=False,first=9,hint='拖动轿厢定位行程 · 点重物切换质量 · 启动观察读数')
 o.export()

def thermalStrip():
 o=panel('thermalStrip','双金属片 · 热膨胀','热学','初中',(.217,.372,1),1.041)
 left=-2.179;right=1.636;y=-.025;height=.441;floor=-1.409;L=right-left
 for i,(name,c,accent,note)in enumerate([('上层黄铜片','cc8732','a25d13','黄铜的线膨胀系数比钢大。单独受热时，同样长度的黄铜伸长得更多。两层粘合时，黄铜在弯曲的外侧。'),('下层钢片','8fa9b9',navy,'模型中的钢线膨胀系数较小。升温时双金属片向钢片一侧弯曲，降温时向黄铜一侧弯曲。')]):
  j=1-2*i;z=height+j*.079
  part(name,note,(left+(1.209 if not i else 2.658),y-.314,z),(0,0,j*.367),accent,'gold' if i==0 else 'steel')
  # Indexed solid strip. Runtime bends every cross-section around its own
  # neutral tangent, with no need to rebuild meshes as the temperature changes.
  def band(u,v):
   h,w=[(-1,.857),(-.917,1),(.917,1),(1,.857),(1,-.857),(.917,-1),(-.917,-1),(-1,-.857),(-1,.857)][round(u*8)]
   return left+v*L,y+h*.347,z+w*.079
  grid(8,77,band,lambda u,v:tint(c,(1+.029*cos(v*24))*(.768 if u>.55 else .982)),kind='gold' if i==0 else 'steel')
  for k in [0,1]:geo([band(j/8,k)for j in range(8)],[tuple(range(8))],c,False,k==1)
  for s in [-1,1]:
   for a in [-1,1]:
    pts=[(left+L*j/61,y+s*.324,z+a*.077)for j in range(62)]
    pipe(pts,.007,tint(c,1.219),6)
  for num in range(4):
   path=[(left+L*h/52,y+(num-1.5)*.146,z+.079*j)for h in range(53)]
   pipe(path,.004,tint(c,.911),5)
  for k in range(13):
   x=left+.364+.257*k
   bar((x,y-.35,z-.039),(x,y-.35,z+.039),.009,navy,6,'print')
 part('自由端','自由端可以上下偏转。红色指针显示相对初始位置的变化方向。为了看清弯曲，弧度已放大，不能用图上的位移读取实际伸长量。',(right+.112,-.147,height),(.213,0,0),red,'enamel')
 box((right-.01,y,height),(.12,.756,.352),ink,.029,rounds=5)
 box((right+.041,y,height),(.047,.635,.303),alloy,.016,kind='steel')
 for j in [-1,1]:screw((right-.011,y-.382,height+j*.083),.296,FR)
 pointer((right,y-.096,height),(right+.391,y-.096,height),verm,.089,'enamel')
 part('参照标尺','中线表示 20 °C 的起始位置。向下偏转时黄铜处在弧的外侧，向上偏转时钢片处在弧的外侧。',(2.308,.18,.439),(.458,.132,0),'245675','enamel',minor=True)
 for a,b,d,c in [(0,.309,2.332,navy),(-.025,.242,2.271,silver),(-.058,.183,2.189,ivory)]:
  box((2.303,.171+a,.116),(b,.193,d),c,.031)
 for i in range(-12,8):
  h=height+i*.088
  box((2.254,.003,h),(.233 if i==0 else .106 if i%4==0 else .057,.023,.018 if i%4==0 else .01),verm if i==0 else navy,.003,kind='print')
 cyl((2.315,.191,-1.141),.079,.472,alloy,n=28,kind='steel')
 pedestal(2.315,.191,floor+.05,.276,.779)
 part('固定端','两片金属薄片沿长度方向贴合。固定一端，让另外一端在温度变化时能自由偏转。',(-2.445,-.427,.581),(-.382,0,.144),navy,'enamel',minor=True)
 plinth(5.949,2.046,floor)
 box((-2.481,.017,-.566),(.467,.851,1.519),mark,.079,kind='steel')
 box((-2.437,-.407,-.555),(.338,.053,1.417),teal,.019)
 for j in [-1,1]:
  box((-2.412,.006,height+.264*j),(.692,.987,.22),navy,.057,rounds=4)
  for k in [-1,1]:screw((-2.419+.231*k,-.499,height+.264*j),.479,FR)
  bar((-2.412,.403*j,.167),(-2.412,.403*j,.961),.059,silver,16,'steel')
  grooved((-2.412,.403*j,.886),Z,.134,.134,mark,24,kind='steel')
  screw((-2.412,.403*j,.972),.817)
 for j in range(8):
  h=-1.031+.107*j;box((-2.436,-.438,h),(.198,.022,.034),navy,.007)
 part('恒温台','用旋钮设置两片金属的共同温度。初始长度同为 0.50 m，分别展示两片若可自由伸缩时的长度变化量。',(.835,-.844,-1.061),(0,0,-.367),teal,'steel')
 for h,w,d,t,c in [(-1.269,3.277,1.537,.141,navy),(-1.064,3.232,1.442,.383,alloy),(-.845,3.182,1.402,.091,ink),(-.769,3.046,1.308,.109,'cfcebf')]:
  box((-.139,0,h),(w,d,t),c,.041,rounds=5)
 box((-.259,-.734,-1.065),(1.456,.103,.358),ink,.039,kind='enamel')
 for i in [-1,1]:
  grooved((-.256+i*1.063,-.765,-1.069),FR,.227,.113,teal if i<0 else verm,28)
  screw((-.256+i*1.063,-.834,-1.068),.789,FR)
  for j in range(4):box((-.26+i*1.409,-.726,-1.196+.084*j),(.162,.013,.027),navy,.006)
 for j in range(9):
  box((-1.494+.342*j,0,-.711),(.218,1.109,.034),'f49942',.016,kind='wax')
 o.study('热胀冷缩 膨胀系数 双金属片 温控器','两种金属牢固贴合，温度升高后向哪一侧弯曲？','自由伸长量 ΔL = αL₀ΔT。黄铜和钢的 α 分别取 19×10⁻⁶/K 与 12×10⁻⁶/K。',
 ['向线膨胀系数较小的钢片一侧','向线膨胀系数较大的黄铜一侧','两层均匀伸长而不弯曲'],'升温时黄铜想伸长得更多。两片贴合使黄铜在较长的外弧、钢在内弧。真实曲率还与材料弹性和厚度有关，动画把弯曲程度放大。',
 controls=[knob('temp','设定温度',-20,100,68,'°C')],steps=['回到 20 °C，找出两种金属和指针。','拖动自由端，比较两片金属的自由伸长量。','在低温下观察弯曲反向，用内外弧长短解释。'],
 presets=[['室温初态',dict(temp=20,part=2)],['升温',dict(temp=95,part=0)],['降温',dict(temp=-18,part=1)]],layers=False,first=0,hint='上下拖自由端 · 横拖温控台调温 · 弯曲已放大')
 o.export()

def echoSounder():
 from earthworks import patch,strata,foam,shingle,hills
 o=panel('echoSounder','回声测深 · 海底剖面','声学','初中',(.136,.349,1),1.054)
 X0=-1.45;WH=1.123;origin=.798;floor=-1.697;xl=-3.526;xr=.596
 part('测量船','沿水平方向拖动测量船，观察换能器下方的海底起伏。示意模型只计算正下方海底的回波。',(X0-.14,-.211,WH+.416),(0,-.233,.386),navy,'enamel')
 # Cutwater hull with a hard chine and rubber rubbing strake.
 def hull(u,v):
  a=tau*u
  l,b,h=[(.778,.141,-.188),(.886,.239,-.149),(.972,.292,-.072),(1,.334,.096),(1.008,.347,.134),(.978,.322,.176),(.901,.301,.184),(.01,.01,.169)][round(v*7)]
  return X0+l*sgnp(cos(a),.784),b*sgnp(sin(a),.67)*(1-.649*max(0,cos(a))**3),WH+h+.086*max(0,cos(a))**4
 grid(47,7,hull,lambda u,v:[red,'b43619','d65d26',navy,ink,ivory,silver,alloy][round(v*7)])
 box((X0-.097,0,WH+.347),(1.019,.498,.349),ivory,.052,rounds=4)
 for j in [-1,1]:
  for k in range(4):
   box((X0-.441+.228*k,j*.248,WH+.36),(.168,.031,.178),'194764',.011,rounds=3)
  for k in range(8):
   x1=X0-.67+k*.19
   bar((x1,j*.281,WH+.16),(x1,j*.281,WH+.273),.008,silver,7,'steel')
  bar((X0-.69,j*.281,WH+.273),(X0+.688,j*.281,WH+.273),.009,brass,8,'gold')
  ring((X0-.659,j*.311,WH+.238),.069,.026,verm,21,7,FR,'rubber')
  box((X0+.415,j*.109,WH+.358),(.027,.184,.166),navy,.009)
 box((X0-.118,0,WH+.551),(1.14,.624,.091),verm,.034)
 cyl((X0-.213,0,WH+.789),.025,.46,alloy,n=14,kind='steel')
 box((X0-.217,0,WH+.911),(.33,.146,.067),ivory,.017,kind='porcelain')
 cyl((X0+.227,0,WH+.648),.073,.102,mark,n=21)
 ball((X0+.227,0,WH+.706),.082,ivory,19,11,kind='porcelain')
 bead((X0-.213,0,WH+1.036),.039,red)
 for j in [-1,1]:
  for i in range(6):foam(X0-.617+.207*i,.412*j,WH+.018,.181,'f3fffd',.031)
 part('收发换能器','换能器发出超声脉冲，随后接收回波。以换能器为深度的测量起点，忽略船底距水面的距离。',(X0,-.132,origin+.081),(.0,-.371,.022),petrol,'steel',minor=True)
 for h,r,t,c in [(.125,.166,.078,mark),(.062,.218,.06,brass),(.027,.177,.056,teal)]:
  cyl((X0,0,origin+h),r,t,c,n=27,kind='enamel')
 part('超声脉冲','点击「发出脉冲」，观察信号从船底传到海床再返回。动画放慢了传播过程，实际往返时间按声速计算。',(X0,0,0),(.128,-.247,0),'a45314','enamel')
 for j in range(3):
  profilePts=[(X0+.53*sin(w),-.049,-.53*(cos(w)-1)+.071*j)for w in np.linspace(-.526,.526,31)]
  pipe(profilePts,.014,'ffaf18',8,kind='resin')
 ball((X0,-.049,.034),.043,'ff7232',17,9)
 part('海底反射面','海底会反射一部分声波。海底越深，脉冲在水中传播的往返时间越长。',(X0,-.056,-.732),(0,0,-.276),'8d6125','rock')
 def ground(x,y):
  return -.732-.68*max(-.858,min(.927,x-X0))+.273*y*y+.117*abs(y)*hills(x*1.56,y)
 def pigment(x,y,z):return mix('8c6740','efca7a',unit(.682+.246*abs(y)+.318*hills(x*3,y*2)))
 strata(patch(ground,pigment,xl,xr,-1.163,1.203,75,43),floor,['455364','705b4a','a27550','ae8761','d4aa75','e8c07a'],rough=.38,uniform=True)
 for j in range(85):
  x=rnd(xl+.132,xr-.113);y=rnd(.164,1.061)*R.choice([-1,1])
  shingle(x,y,ground(x,y),rnd(.026,.126),R.choice(['606156','a79871','998463','635944']))
 for j in range(15):
  x=rnd(xl+.185,xr-.127);y=rnd(.351,1.052)*R.choice([-1,1]);z=ground(x,y)
  for k in range(6):
   length=rnd(.111,.401);w=rnd(-.141,.161)
   def leaf(u,v):return (x+.084*k*.117+v*w+.028*sin(v*6.28)+.035*(u-.5)*sin(v*pi),y+.024*k+.038*v,z+length*v)
   grid(3,8,leaf,lambda u,v:mix('1d5a41','8fa644',v),loop=False,kind='wax')
 part('海水','模型中的声速可在 1 450 到 1 550 m/s 之间调整。海水温度、盐度和压强都会影响声速。',(-3.126,-.696,.499),(-.378,.165,.28),'017c9b','ice',minor=True)
 box(((xl+xr)*.5,.021,(WH-1.568)*.5),(xr-xl-.02,2.331,WH+1.568),'399fd4',.039,rounds=5)
 grid(53,34,lambda u,v:(lerp(xl,xr,u),lerp(-1.167,1.184,v),WH+.017*sin(v*54+u*13)+.012*cos(u*46+v*8)),'5acade',loop=False,kind='resin')
 for j in range(47):
  x=rnd(xl+.21,xr-.183);y=rnd(-1.091,1.091)
  bar((x-.112,y,WH+.011),(x+.112,y-.012,WH+.017),.007,'ddf7fa',7,'pearl')
 for s in [-1,1]:
  y=1.175*s
  bar((xl,y,WH),(xr,y,WH),.01,'59cada',8,'pearl')
  for q in [xl,xr]:bar((q,y,ground(q,y)),(q,y,WH),.008,'5cb0c2',7,'pearl')
 part('回波记录仪','两次波峰之间是声波往返的时间差。游标表示本次传播进度，读数时要除以 2 才得到单程深度。',(2.323,-.398,.874),(.338,0,.096),navy,'enamel')
 plinth(7.572,2.682,floor-.032,x=.004)
 x=2.126
 box((x,0,.044),(2.566,.781,2.113),navy,.141,rounds=6)
 box((x,-.357,.213),(2.456,.232,1.619),mark,.092,kind='steel',rounds=5)
 box((x,-.473,.212),(2.314,.053,1.491),black,.021,kind='rubber',rounds=4)
 for s in [-1,1]:
  box((x+s*.836,0,-1.19),(.224,.359,.75),mark,.051,kind='steel')
  box((x+s*.836,-.033,-1.548),(.704,1.197,.232),navy,.046)
  screw((x+s*.836,-.465,-1.412),.672)
  grooved((x+.914*s,-.448,-.77),FR,.172,.156,teal if s<0 else amber,23,kind='enamel')
  screw((x+.914*s,-.551,-.77),.65,FR)
 for j in range(12):box((x+(j-5.5)*.101,-.393,-.773),(.045,.029,.177),ink,.009,kind='rubber')
 o.study('回声测距 声音传播 超声波 声呐 海底剖面','声速为 1 500 m/s，发射与接收相隔 120 ms。测得多深？','深度 h = vt / 2，t 为声波来回一次的时间。',['90 m','180 m','45 m'],'120 ms 等于 0.12 s，声波总路程为 180 m。经历了去、回两段，因此单程深度为 90 m。',
 controls=[knob('distance','测线位置',0,300,150,'m',5),knob('velocity','水中声速',1450,1550,1500,'m/s',5),knob('pulse','传播进度',0,100,25,'%')],
 steps=['点击发射，跟踪波纹到达海底的时刻。','对照两次脉冲间的时间差，换算成秒。','横拖船到另一位置，再比较深度与往返时间。'],
 presets=[['浅水测点',dict(distance=0,pulse=50,part=3)],['深水测点',dict(distance=300,pulse=100,part=5)]],layers=False,first=2,hint='横拖船身换测点 · 点击发出脉冲 · 竖直拖动波纹')
 o.export()

# TRANSFORM
if __name__=='__main__':
 for f in [beltBench, solarBench, acDynamo, damSection, lightMix, liftDynamometer, thermalStrip, echoSounder]:
  if active(f.__name__):f()
 publish('phy','EnergyAndWaves','series-')

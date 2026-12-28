"""Cutaway teaching instruments. Blender Z up, the student looks along positive Y.
Blender authors the stable geometry, hole profiles and contact shadows. Animated
shaft and pivot constraints in mechanics.js use the same dimensions.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sculpt import *
FR=-Y
navy='1b3954';ink='162c41';alloy='9bacb5';silver='d9e4e8';ivory='f5f4eb';sapphire='156fbe';teal='078683';amber='ee8e22';verm='d34827';brass='dd9f3a';coal='213544';copper='ca6228'
def panel(name,title,theme='力学',grade='初中',view=(.227,.249,1),fit=1.049):
 return Exhibit('phy',name,title,theme,grade,view,fit,orbit=False)
def knob(key,label,a,b,start,unit='',step=1):return dict(key=key,label=label,min=a,max=b,step=step,start=start,unit=unit)
def pick(key,label,items,start=0):return dict(key=key,label=label,items=items,start=start)
def bushing(p,r,d,axis=FR,col=navy):
 a=V(axis).normalized();p=V(p)
 for k,h,t,c,z in [(1,.62,-.02,col,'enamel'),(.879,.32,.393,alloy,'steel'),(.752,.269,.534,ink,'rubber'),(.621,.161,.655,brass,'gold'),(.41,.157,.689,silver,'steel')]:
  cyl(p+a*d*t,r*k,d*h,c,a,30,.022*r,kind=z)
 screw(p+a*d*.758,r*3.85,a)
def beam(a,b,w,d,c,r=.023,kind='enamel'):
 v=V(b)-V(a)
 # Broad face in the illustration plane, thickness along the optical axis.
 box((V(a)+V(b))*.5,(w,d,v.length),c,r,rot(y=atan2(v.x,v.z)),kind=kind,rounds=3)
def grad(x,y,z,r,a0=0,a1=tau,n=60,f=5):
 for i in range(n+(a1-a0<tau-.001)):
  a=lerp(a0,a1,i/n);w=.101 if not i%f else .048
  box((x+(r-.5*w)*cos(a),y,z+(r-.5*w)*sin(a)),(w,.01,.017 if i%f else .027),ink,0,rot(y=-a),kind='print')
def pointer(p,to,c,w=.05,kind='enamel'):
 a=V(p);b=V(to);d=b-a;t=d.normalized()
 if d.length>4*w:bar(a,b-t*3.61*w,w*.544,c,16,kind)
 cyl(b-t*1.944*w,w*1.51,w*3.9,c,t,21,w*.039,r2=.0021,kind=kind)
def axle(x,z):
 cyl((x,.228,z),.243,.767,navy,Y,39,.035,kind='steel')
 ring((x,.482,z),.277,.047,silver,35,9,Y,kind='steel')
def bench(w=5.48,d=1.56,z=-1.667):
 plate((0,0,z),w,d,.245,'213e54','ca9b4a','enamel')
 box((0,0,z+.251),(w-.275,d-.165,.038),'cadde3',.016,kind='steel')
 for s in [-1,1]:
  for a in [-1,1]:screw((s*(w*.5-.287),a*(d*.5-.235),z+.26),.698)
def profile(x,y,z,ri,ro,depth,c,finish='steel',n=72,bevel=.02):
 b=min((ro-ri)*.29,depth*.196,bevel);a=depth*.5
 lathe((x,y,z),[(ri+b,-a),(ro-b,-a),(ro,-a+b),(ro,a-b),(ro-b,a),(ri+b,a),(ri,a-b),(ri,-a+b),(ri+b,-a)],c,n,FR,kind=finish)
def wheel(x,y,z,n,m,phase,colour,finish):
 # Full-depth involute gears, pressure angle 20 deg. Both share the same module.
 pitch=n*m/2;root=pitch-1.25*m;outside=pitch+m;pa=radians(20);base=pitch*cos(pa)
 def inv(p):return tan(p)-p
 def thick(r):
  t=acos(min(1,base/r))
  return pi/(2*n)+inv(pa)-inv(t)-.012*m/pitch
 points=[]
 for i in range(n):
  a=phase+tau*i/n;dr=max(base+.0002,root+.0118)
  # Fillet the run-out where the involute terminates.
  left=[(root,-pi/n),(root,-thick(dr)-.256*m/pitch),(root+.004,-thick(dr)-.1*m/pitch)]
  flank=[(q,-thick(q)) for q in np.linspace(dr,outside-.006,6)]
  left+=flank+[(outside,-thick(outside)+.003/pitch)]
  points += [(r,a+b)for r,b in left]+[(r,a-b)for r,b in left[:0:-1]]
 band=root-.146;d=.125;N=len(points)
 def pos(u,v):
  r,a=points[round(u*N)%N]
  R,h=[(band+.008,-d),(band,-d+.01),(band,d-.01),(band+.011,d),(r-.008,d),(r,d-.011),(r,-d+.011),(r-.009,-d),(band+.008,-d)][round(v*8)]
  return x+R*cos(a),y-h,z+R*sin(a)
 grid(N,8,pos,lambda u,v:tint(colour,1.081 if v in [.5,.625] else .958),flip=True,kind=finish)
 profile(x,y-.019,z,band-.051,band+.081,.229,tint(colour,.958),finish,n=68)
 for s in [-1,1]:
  ring((x,y-s*.149,z),band+.042,.0137,'f4cf77' if n>20 else '8bd2fd',67,7,FR,kind=finish)
 count=6
 for i in range(count):
  a=i*tau/count+phase
  def q(r,t=0):return(x+r*cos(a),y-t,z+r*sin(a))
  w=.145 if n<21 else .217
  beam(q(.119),q(band+.043),w,.162,colour,.034,finish)
  if n>20:
   beam(q(.298,.087),q(band-.061,.087),.087,.022,tint(colour,.779),.01,finish)
   screw(q(band-.118,.101),.415)
   for turn in [-1,1]:beam(q(.582),(x+(band-.011)*cos(a+turn*.151),y,z+(band-.011)*sin(a+turn*.151)),.079,.132,colour,.026,finish)
  else:screw(q(band-.068,.091),.329)
 cyl((x,y,z),.237+(n>20)*.06,.302,colour,Y,39,.018,kind=finish)
 ring((x,y-.151,z),.196+(n>20)*.069,.016,tint(colour,1.247),39,7,Y,kind=finish)
 # One contrasting top-dead-centre tab, mechanically attached to the wheel.
 box((x,y-.154,z+band+.071),(.071,.045,.153),ivory,.009,kind='enamel')
def gearTrain():
 obj=panel('gearTrain','齿轮传动 · 转向与转速比','力学','初中',(.156,.222,1),1.045)
 left=-1.485;right=.783;h=.216
 part('主动轮 · 18 齿','蓝色小齿轮和手柄固定在同一根轴上。拖动摇柄，使小齿轮的白色标记转一圈。',(left-.413,-.166,h+.281),(0,0,0),'0d64a8','enamel')
 wheel(left,0,h,18,.084,0,'1772bd','enamel')
 part('从动轮 · 36 齿','外啮合的两个齿轮转向相反。大齿轮齿数是小齿轮的两倍，因此转速是小齿轮的一半。',(right+.88,-.149,h+.736),(0,0,0),'a15f08','gold')
 wheel(right,0,h,36,.084,pi/36,'e89d29','gold')
 part('手摇输入轴','抓住橙色握柄绕蓝色轮心转动，也可按下方按钮让主动轮转过一周。观察两个白色刻度的位置。',(left,-.671,h+.457),(0,0,0),'b23e26','enamel')
 cyl((left,-.178,h),.165,.258,'c1cbd3',Y,40,.02,kind='steel')
 beam((left,-.358,h),(left,-.358,h+.467),.173,.133,'e5edf1',.031,'steel')
 bushing((left,-.312,h),.138,.135)
 cyl((left,-.341,h+.461),.111,.243,alloy,Y,24,.011,kind='steel')
 lathe((left,-.416,h+.461),[(0,0),(.096,0),(.121,.04),(.097,.109),(.095,.301),(.112,.346),(.117,.377),(.1,.407),(.067,.424),(0,.424)],'dc542b',32,FR,kind='enamel')
 for j in range(4):ring((left,-.552-.039*j,h+.461),.096,.006,'8e371a',23,5,Y,kind='rubber')
 screw((left,-.819,h+.461),.504,FR)
 part('输出轴','与从动轮同轴转动。理想传动时输出转矩较大，转速较低，传递的功率不会凭空增加。',(right,-.301,h),(0,0,0),'25577b','steel')
 bushing((right,-.201,h),.218,.246)
 box((right,-.397,h+.083),(.031,.012,.097),'f45021',.004,kind='enamel')
 part('轴承支架','两根轴由支架固定，分度圆相切。点击上方刻度，可比较大轮转过的角度。',(1.966,.19,-1.409),(0,0,0),'456072','enamel',minor=True)
 bench(5.381,1.612,-1.773)
 for x,k in [(left,.79),(right,1.56)]:
  for a in [-1,1]:beam((x+a*.374,.514,-1.481),(x,.514,h),.161,.14,'295572')
  box((x,.451,-1.467),(1.064,.469,.119),navy,.034)
  for a in [-1,1]:screw((x+a*.412,.382,-1.399),.58)
  cyl((x,.501,h),.346,.194,'294c67',Y,36,.029)
  axle(x,h)
  profile(x,.357,h,k+.078,k+.181,.094,'d8e7e9','enamel',n=76,bevel=.009)
  grad(x,.301,h,k+.176,0,tau,72 if x>0 else 36,6 if x>0 else 3)
  pointer((x,.266,h+k+.248),(x,.266,h+k+.071),'c74621',.05)
 obj.study('机械 齿轮 传动比 主动轮 从动轮 角速度 转矩','主动轮正转两圈，从动轮如何转动？','n₁ / n₂ = z₂ / z₁ = 36 / 18 = 2',['反向一圈','同向一圈','反向四圈'],'同一时间经过啮合点的齿数相等，两个外啮合齿轮方向相反。18 齿主动轮转两圈，36 齿从动轮恰好转一圈。',controls=[knob('angle','主动轮转角',0,720,0,'°')],first=0,presets=[['主动轮转一圈',dict(angle=360,part=1)],['主动轮转两圈',dict(angle=720,part=1)]],layers=False,hint='拖动齿轮或手柄 · 点选部件 · 双击放大',steps=['认准两只轮缘上的白色刻度。','拖动小齿轮转一圈，比较两处刻度的方向。','再转一圈，用两轮通过的齿数解释读数。'])
 obj.export()


def digits(p,s,k=.13,c=ink):
 # Recessed calibration markings rendered as real geometry, readable offline.
 coords=[((-.265,.5),(.265,.5)),((.28,.48),(.28,.02)),((.28,-.03),(.28,-.48)),((.265,-.5),(-.265,-.5)),((-.28,-.48),(-.28,-.02)),((-.28,.02),(-.28,.48)),((-.263,0),(.263,0))]
 signs=['012345','12','01643','01623','5612','05623','056234','012','0123456','056123']
 s=str(s)
 for i,k1 in enumerate(s):
  x=p[0]+(i-.5*(len(s)-1))*.815*k
  for j in signs[int(k1)]:
   a,b=coords[int(j)]
   beam((x+a[0]*k,p[1],p[2]+a[1]*k),(x+b[0]*k,p[1],p[2]+b[1]*k),.089*k,.009,c,.001,'print')
def shell(p,r,h,c):
 x,y,z=p
 lathe((x,y,z),[(r,-h/2),(r+.087,-h/2),(r+.114,-h/2+.03),(r+.114,h/2-.043),(r+.091,h/2),(r,h/2),(r,-h/2)],[silver,c,c,c,c,silver,'acbec9'],42,Z,kind='steel',phi=-.29,span=pi+.58)
 for s in [-1,1]:
  bar((x+s*(r+.06)*cos(.29),y-(r+.06)*sin(.29),z-h/2),(x+s*(r+.06)*cos(.29),y-(r+.06)*sin(.29),z+h/2),.049,'ecf3ef',9,kind='steel')
def manometer(x,y,z,r):
 for radius,d,w,c,k in [(1,.211,.126,navy,'enamel'),(.972,.11,.006,'b5c7ce','steel'),(.927,.051,-.033,ink,'rubber'),(.861,.016,-.064,'f9f6ed','porcelain')]:
  cyl((x,y+w,z),r*radius,d,c,Y,55,.013,kind=k)
 ring((x,y-.058,z),.884*r,.028,'bbbfb7',61,9,Y,kind='steel')
 for j in range(41):
  a=radians(210-j*6);l=[.109,.053][j%2]
  col='b3351c' if j>=34 else '144468'
  box((x+(r*.838-.5*l)*cos(a),y-.077,z+(r*.838-.5*l)*sin(a)),(l,.011,.022 if j%5==0 else .011),col,0,rot(y=-a),kind='print')
  if not j%10:digits((x+.434*r*cos(a),y-.08,z+.473*r*sin(a)),j*5,.093,col)
 for sign in [-1,1]:screw((x+sign*.192*r,y-.094,z-.574*r),.326)
def hydraulicPress():
 obj=panel('hydraulicPress','液压举升 · 力和距离','力学','初中',(.16,.28,1),1.067)
 # 4 and 16 cm² pistons. One world unit equals 10 cm of longitudinal travel.
 left=-1.904;right=1.597;bottom=-1.134;origin=.339;out=-.254
 def piston(x,r,h,col,length,cap):
  cyl((x,0,h+.08),r-.003,.159,alloy,n=48,b=.011,kind='steel')
  for s in [.023,.083,.136]:ring((x,0,h+s),r-.009,.016,coal if s!=.083 else brass,39,8,Z,kind='rubber')
  cyl((x,0,h+.155),r-.037,.075,navy,n=42,kind='enamel')
  cyl((x,0,h+.198),.556*r,.095,col,n=36,b=.019,kind='enamel')
  cyl((x,0,h+length*.5+.13),r*.364,length-.181,'bfd3dc',n=40,b=.012,kind='steel')
  for i in range(4):ring((x,0,h+length-.031*i),r*.379,.012,navy,32,6,Z,kind='steel')
  cyl((x,0,h+length+.05),r*.531,.128,'9dabb4',n=38,b=.024,kind='steel')
  cyl((x,0,h+length+.161),cap,.131,col,n=54,b=.023,kind='enamel')
  ring((x,0,h+length+.136),cap-.007,.012,silver,52,7,Z,kind='steel')
  for j in range(3):ring((x,0,h+length+.226),(.917-.19*j)*cap,.009,tint(col,.71),45,6,Z,kind='rubber')
 part('小活塞 · 4 cm²','橙色端是输入端。拖动它向下移动，注意两端排开和得到的液体体积相等。',(left,-.157,origin+1.62),(0,0,0),'b34d16','steel')
 piston(left,.31,origin,verm,1.46,.509)
 pointer((left,0,origin+1.99),(left,0,origin+1.72),'e03922',.068)
 part('大活塞 · 16 cm²','面积是小活塞的 4 倍。同样的压强增量能产生 4 倍的输出力，换来的是只有四分之一的上升距离。',(right,-.351,out+1.23),(0,0,0),'007463','steel')
 piston(right,.62,out,teal,1.036,.829)
 pointer((right,0,out+1.322),(right,0,out+2.113),'078276',.09)
 part('密闭液体','压强变化可通过密闭液体传向各处。这里忽略液位差、摩擦和液体压缩，蓝色表示液体。',(left,-.291,-.697),(0,0,0),'096aa4','resin')
 cyl((left,0,(bottom+origin)/2),.305,origin-bottom,'1589bd',n=36,b=.007,kind='resin')
 part('大缸液体','大缸得到的体积等于小缸排出的体积。大缸更宽，因此液面和活塞上升距离更短。',(right,-.579,-.617),(0,0,0),'056a94','resin',minor=True)
 cyl((right,0,(bottom+out)/2),.617,out-bottom,'1d9dbd',n=44,b=.009,kind='resin')
 part('压力表指针','表盘单位为千帕。改变输入力，观察压强增量怎样变化。改变行程只演示排液体积关系。',(-.295,-.241,.525),(0,0,0),'b0301a','enamel')
 center=V((-.326,-.281,.387));pointer(center-V((.169,0,0)),center+V((.604,0,0)),verm,.041)
 bushing(center,.096,.094,FR,navy)
 part('缸体与连通管','圆筒前侧剖开便于观察。金属管使两缸相通，外加压强增量在两端相同。',(.064,-.084,-1.201),(0,0,0),'405e74','steel')
 bench(5.57,1.816,-1.75)
 for x,r in [(left,.31),(right,.62)]:
  shell((x,0,-.324),r,1.62,'255479')
  cyl((x,0,-1.271),r+.154,.296,navy,n=52,b=.033,kind='enamel')
  for z in [-1.329,-1.2]:ring((x,0,z),r+.151,.018,alloy,42,8,kind='steel')
  for q in [-1,1]:
   bar((x+q*(r+.054),.068,-1.299),(x+q*(r+.054),.068,.554),.052,'9eafb2',12,kind='steel')
   screw((x+q*(r+.057),.068,.56),.871,Z)
  for i in range(17):
   sx=(-1 if x<0 else 1);w=.081 if not i%4 else .043
   box((x+sx*(r+.093),-(r+.06)*sin(.29)-.064,.34-i*.083),(w,.011,.017),navy,0,kind='print')
 bar((left,0,-1.246),(right,0,-1.246),.142,'527e98',29,'steel')
 bar((left,0,-1.246),(right,0,-1.246),.012,'cbdbe3',9,'steel')
 for x in [-1.294,-1.18,.59,.672]:cyl((x,0,-1.246),.182,.079,brass,X,16,.011,kind='gold')
 bar((-.326,.001,-1.261),(-.326,.001,-.204),.081,alloy,18,'steel')
 for z in [-1.124,-.497,-.391]:cyl((-.326,0,z),.143,.123,brass,n=6,b=.011,kind='gold',s=False)
 manometer(-.326,-.151,.387,.836)
 obj.study('帕斯卡原理 压强 液压机 液体 做功 力的放大','忽略损耗，小活塞下降 12 cm 时，大活塞上升多少？','Δp = F₁ / S₁ = F₂ / S₂　　S₁h₁ = S₂h₂',['3 cm','12 cm','48 cm'],'密闭且近似不可压缩的液体满足体积守恒。大活塞面积为小活塞的 4 倍，位移为其四分之一，两端做功大小相同。',layers=False,first=0,controls=[knob('stroke','小活塞下降',0,12,4,'cm',.1),knob('force','输入力',0,80,40,'N',1)],presets=[['尚未下压',dict(stroke=0,force=0)],['压到最低',dict(stroke=12,part=1)],['加倍用力',dict(force=80,part=4)]],hint='拖动活塞上下移动 · 调输入力看表针',steps=['拖动橙色活塞向下，再把绿色活塞拉回原位。','保持行程，改变输入力，对照表盘读数和输出力。','把输入力乘以下降距离，再与输出力乘以上升距离比较。'])
 obj.export()


def fourStroke():
 obj=panel('fourStroke','四冲程汽油机 · 透明剖面','热学','初中',(.254,.147,1),1.036)
 # Unit crank at angle 0 = top dead centre. Angular conventions match mechanics.js.
 z0=-1.073;r=.663;L=1.986;low=z0+L-r;high=z0+L+r;top=2.046
 a=V((0,0,z0))
 def fastener(x,y,z):
  cyl((x,y,z),.079,.056,'e6b958',n=6,b=.008,s=False,kind='gold')
  screw((x,y,z+.03),.57)
 def drum(x,y,z,r,d,c,k='steel'):
  cyl((x,y,z),r,d,c,Y,n=46,b=min(.026,d*.137),kind=k)
 def poppet(side,col):
  x=side*.396
  cyl((x,0,top-.029),.217,.066,col,n=39,r2=.182,b=.012,kind='enamel')
  lathe((x,0,top-.012),[(.143,0),(.131,.036),(.078,.082),(.049,.154),(.048,.781),(0,.781)],silver,n=24,kind='steel')
  cyl((x,0,top+.741),.144,.106,col,n=34,b=.017,kind='enamel')
  for i in range(2):ring((x,0,top+.665-i*.036),.082,.013,alloy,25,6,Z,kind='steel')
 # The cast perimeter, cooling fins, flywheel bearings and mounting feet.
 part('气缸体','真实气缸四周密闭。这里移去前半侧，便于看到活塞、气门和燃烧室容积的变化。',(-.763,.113,1.37),(0,0,0),'3d5b79','enamel',minor=True)
 bench(3.981,2.119,-2.597)
 for s in [-1,1]:
  x=1.19*s
  box((x,.028,-2.27),(.863,1.439,.186),'214568',.053,kind='enamel')
  for y in [-.511,.511]:fastener(x,y,-2.129)
  beam((s*1.273,.229,-2.191),(s*.682,.229,-.099),.258,.871,'1c5986',.079)
  beam((s*1.298,-.219,-2.196),(s*.693,-.219,-.083),.131,.061,'48839f',.019)
  beam((x-.208*s,.711,-2.149),(.132*s,.711,z0),.342,.241,navy,.047)
  for h in [-.341,-1.688,-2.032]:screw((s*(.718+(-h-.08)*.313),-.254,h),.807,FR)
 shell((0,0,(top-.104)/2),.691,top+.104,navy)
 for i in range(11):
  z=i*.17+.03
  lathe((0,0,z),[(.707,-.052),(.949,-.042),(.987,-.025),(.983,.025),(.934,.041),(.711,.047)],['316892','386278','b7d0df','5388a4','3b7382','254452'],33,Z,'steel',phi=-.183,span=pi+.366)
  for s in [-1,1]:box((s*.855,-.14,z),(.246,.104,.076),'497087',.022,kind='steel')
 for s in [-1,1]:
  bar((s*.803,-.184,-.036),(s*.803,-.184,2.163),.044,alloy,11,'steel')
  for z in [.012,1.797]:cyl((s*.803,-.184,z),.081,.083,brass,n=6,b=.011,kind='gold',s=False)
  for y in [.176,.505]:fastener(.684*s,y,2.279)
  sideCol='246991' if s<0 else 'ab4221'
  path=[(s*x,.317,z)for x,z in [(.404,2.083),(.443,2.201),(.664,2.248),(1.031,2.31),(1.287,2.39),(1.641,2.39)]]
  curve(path,.205,sideCol,n=26,steps=4,kind='enamel')
  for x,z in [(1.323,2.392),(1.561,2.393)]:
   cyl((s*x,.317,z),.254,.096,alloy,X,n=34,b=.017,kind='steel')
   ring((s*x,.317,z),.257,.011,navy,32,6,X,kind='rubber')
  tubeShape((s*1.625,.317,2.391),(s*1.685,.317,2.391),.19,.19,ink,24,8,kind='rubber')
  cyl((.396*s,0,2.263),.102,.195,'375069',n=24,kind='steel')
  pipe([(.396*s+.108*cos(u),.108*sin(u),2.342+.353*u/(tau*4.32)) for u in np.linspace(0,tau*4.32,87)],.022,'8197a2',7,kind='steel')
 box((0,.241,2.095),(1.839,.588,.329),'45667b',.061,kind='steel')
 box((0,.186,1.978),(1.976,.643,.059),'daa549',.021,kind='gold')
 box((0,.186,2.227),(1.86,.643,.059),silver,.014,kind='steel')
 # Front bridge and flywheel are aft of the rotating connecting rod.
 drum(0,.583,z0,.285,.477,alloy)
 for x in [-.84,.84]:beam((x,.664,-.128),(0,.664,z0),.243,.219,'1d5984',.064)
 part('飞轮与曲柄','飞轮随曲轴旋转并储存动能，帮助机构越过上、下止点，维持其他三个冲程。',( .934,.352,z0-.246),(0,0,0),'955316','steel')
 profile(0,.337,z0,.837,1.084,.258,'c38632','gold',n=69,bevel=.039)
 for s in [-1,1]:ring((0,.337+s*.135,z0),.991,.017,'f3c278',71,6,Y,kind='gold')
 for i in range(8):
  b=i*pi*.25
  def loc(d):return(d*cos(b),.336,z0+d*sin(b))
  beam(loc(.131),loc(.875),.143,.161,'b7752b',.037,'gold')
  screw((.942*cos(b),.174,z0+.942*sin(b)),.587,FR)
 drum(0,.283,z0,.286,.278,'c28e3d','gold')
 drum(0,.05,z0,.192,.424,alloy)
 beam((0,-.051,z0-r*.663),(0,-.051,z0+r),.478,.237,'224661',.071)
 drum(0,-.067,z0-.386,.349,.217,'305471','enamel')
 drum(0,-.142,z0,.224,.184,'264969','enamel')
 bushing((0,-.231,z0),.166,.134,FR)
 box((0,.181,z0+.972),(.049,.049,.183),verm,.009,kind='enamel')
 part('连杆','连杆上端跟着活塞往复运动，下端跟着曲柄转动。连杆长度始终不变。',(0,-.314,high-L*.5),(0,0,0),'395569','steel')
 # The neutral rod is vertical above the crank centre; animation maps both endpoints.
 A=z0+r;B=high
 beam((0,-.312,A),(0,-.312,B),.236,.167,'adbfc9',.042,'steel')
 beam((0,-.404,A+.205),(0,-.404,B-.144),.093,.033,'597b94',.012,'steel')
 for h,q in [(A,.235),(B,.174)]:
  drum(0,-.31,h,q,.181,'acbbc5')
  bushing((0,-.426,h),q*.741,.071,FR,'2f5373')
  for s in [-1,1]:screw((q*.809*s,-.414,h),q*1.71,FR)
 part('活塞','活塞在气缸内上下运动。曲轴转两圈，活塞完成四个单向冲程，混合气做功一次。',(-.427,-.435,high+.114),(0,0,0),'32608b','steel')
 lathe((0,0,high),[(.358,-.218),(.628,-.218),(.657,-.193),(.659,.257),(.635,.286),(0,.288)],'c4d4da',48,Z,kind='steel')
 # Clear the connecting rod at the exposed small end.
 for i in range(3):ring((0,0,high+.113+i*.057),.659,.017,navy,45,8,Z,kind='rubber')
 drum(0,-.614,high-.018,.151,.129,alloy)
 bushing((0,-.682,high-.018),.123,.044,FR,'587085')
 part('气缸内气体','颜色示意过程。蓝色为吸气，金色为压缩，橙色为做功，灰色为排气。实际温度和压强不按颜色定量表示。',(.172,-.559,top-.374),(0,0,0),'bd4f13','resin')
 cyl((0,0,top-.47),.66,.94,'fff9ee',n=51,b=.012,kind='resin')
 part('进气门','吸气冲程中开启，活塞下行，新的混合气进入气缸。为便于辨认，气门按理想时刻开闭。',(-.396,0,top+.634),(0,0,0),'096ca5','steel');poppet(-1,'1682c5')
 part('排气门','排气冲程中开启，活塞上行把废气排出。压缩与做功冲程的两个气门均关闭。',(.396,0,top+.644),(0,0,0),'b13f19','steel');poppet(1,'bc4726')
 part('火花塞','压缩末期，火花塞放电点燃混合气。燃气膨胀推动活塞向下运动。',(0,-.109,2.419),(0,0,0),'93581f','porcelain',minor=True)
 for z,h,w,c,kind in [(2.116,.31,.113,'ced6d6','steel'),(2.319,.127,.164,brass,'gold'),(2.523,.342,.079,ivory,'porcelain'),(2.738,.161,.055,alloy,'steel')]:
  cyl((0,-.242,z),w,h,c,n=6 if c==brass else 22,b=.011,kind=kind)
 for i in range(5):ring((0,-.242,2.424+i*.049),.079,.016,ivory,20,6,Z,kind='porcelain')
 curve([(0,-.242,2.812),(-.051,-.131,2.896),(-.239,.181,2.943),(-.889,.344,2.756),(-.966,.553,2.292)],.036,navy,11,5,kind='rubber')
 obj.study('冲程 曲柄 连杆 热机 汽油机 能量转化 内能 活塞 气缸','四冲程汽油机的曲轴转过两圈，单个气缸完成几次做功冲程？','两圈曲轴转动 = 四个冲程 = 一次做功冲程',['1 次','2 次','4 次'],'一个完整工作循环依次包括吸气、压缩、做功、排气。每个冲程曲轴转半圈，四个冲程共两圈。',layers=False,first=3,controls=[knob('crank','曲轴转角',0,720,442,'°')],presets=[['吸气冲程',dict(crank=94,part=5)],['压缩冲程',dict(crank=299,part=4)],['做功冲程',dict(crank=436,part=3)],['排气冲程',dict(crank=628,part=6)]],hint='拖动飞轮 · 转动一个循环 · 比较两个气门',steps=['按「循环 / 暂停」，观察曲轴、连杆与活塞如何配合。','使用四种冲程预设，比较进、排气门的开闭。','把曲轴角度从 0 拖到 720°，数出活塞单向运动和做功的次数。'])
 obj.export()


def bindpost(p,c=verm):
 x,y,z=p
 for w,h,q,color,finish in [(.115,.047,.024,alloy,'steel'),(.084,.166,.116,c,'enamel'),(.091,.031,.201,brass,'gold')]:
  cyl((x,y,z+q),w,h,color,n=18,b=.008,kind=finish)
 screw((x,y,z+.22),.519)
def cellPack(x,y,z,col):
 box((x,y,z),(.959,.512,.411),col,.049,kind='enamel',rounds=3)
 box((x,y,z+.196),(1.012,.539,.101),coal,.029,kind='rubber')
 box((x,y-.258,z),(.646,.022,.234),ivory,.011,kind='enamel')
 for s in [-1,1]:
  box((x+s*.18,y-.275,z),(.129,.012,.026),verm if s>0 else navy,.004,kind='print')
  if s==1:box((x+.18,y-.275,z),(.026,.012,.129),verm,.004,kind='print')
  bindpost((x+.318*s,y,z+.224),verm if s>0 else navy)
def relayCut():
 obj=panel('relayCut','电磁继电器 · 小电流控灯','电学','初中',(.18,.339,1),1.037)
 x=-.531;ax=-1.241;h=.667
 part('电磁铁','控制电路接通，铜线圈产生磁场，软铁芯把衔铁吸下。开关断开后，弹簧将衔铁拉回。',(x,-.469,-.298),(0,0,0),'ad441a','gold')
 cyl((x,0,-.297),.318,1.533,'778c99',n=33,b=.03,kind='steel')
 for z in [-.94,.339]:
  cyl((x,0,z),.51,.091,navy,n=42,b=.021,kind='enamel')
  ring((x,0,z),.504,.009,'bcd7d8',47,7,Z,kind='steel')
 cyl((x,0,-.286),.383,1.136,'954120',n=39,b=.011,kind='gold')
 turns=15
 pipe([(x+.413*sin(tau*u*turns),-.413*cos(tau*u*turns),-.857+1.109*u)for u in np.linspace(0,1,turns*32+1)],.043,copper,8,kind='gold')
 for z in [-.857,.252]:
  curve([(x,-.408,z),(x-.107,-.507,z),(x-.244,-.51,z-.054)],.042,copper,10)
 box((x,0,-1.185),(1.111,.996,.339),'445c69',.047,kind='steel')
 for s in [-1,1]:screw((x+s*.434,-.404,-1.017),.693)
 part('衔铁','左边的支点固定，右端随衔铁向下转动。衔铁和工作电路的弹性触片之间有绝缘连接。',(-.701,-.147,h),(0,0,0),'325576','steel')
 beam((ax,0,h),(.342,0,h),.178,.506,alloy,.037,'steel')
 box((x,0,h-.122),(.589,.477,.104),'4d6471',.024,kind='steel')
 bushing((ax,-.241,h),.142,.183,FR,'1e506e')
 box((.301,0,h),(.206,.486,.246),ivory,.039,kind='porcelain')
 box((.646,0,h),(.607,.312,.103),'ecb053',.023,kind='gold')
 cyl((.827,0,h-.096),.126,.139,'a3aeb1',n=28,b=.019,kind='steel')
 bar((.359,.156,h),(.164,.312,h),.038,brass,11,'gold')
 part('复位弹簧','断开控制电路，电磁铁吸力显著减弱，弹簧把衔铁拉起，使两个触点分开。',(-.096,0,1.227),(0,0,0),'366688','steel')
 pipe([(-.08+.091*cos(t),.091*sin(t),.819+.81*t/(tau*8.971)) for t in np.linspace(0,tau*8.971,166)],.021,alloy,8,kind='steel')
 for z in [.796,1.678]:
  ring((-.046,0,z),.062,.019,alloy,18,7,Y,kind='steel')
 part('常开触点','两触点平时分开。衔铁被吸下时，上触点与下方固定触点接触，工作电路闭合。',(.83,-.113,.457),(0,0,0),'9e701b','gold')
 cyl((.827,0,.416),.128,.17,alloy,n=29,b=.017,kind='steel')
 cyl((.827,0,-.371),.073,1.516,brass,n=24,b=.014,kind='gold')
 for z in [.255,-.921]:
  cyl((.827,0,z),.164,.161,ivory,n=22,b=.019,kind='porcelain')
 cyl((.827,0,-1.119),.237,.511,navy,n=31,b=.032,kind='enamel')
 screw((.827,-.167,.235),.613,FR)
 part('控制开关','点按左边的红色手柄控制线圈通断。蓝色电源负责控制回路，绿色电源单独给灯泡供电。',(-2.274,-.173,-.594),(0,0,0),'b83215','enamel')
 beam((-2.863,-.079,-.699),(-1.886,-.079,-.699),.086,.155,'e4a83c',.023,'gold')
 box((-2.318,-.079,-.633),(.513,.261,.166),verm,.047,kind='enamel')
 for j in range(6):box((-2.511+j*.076,-.079,-.543),(.019,.218,.013),'942d25',.005,kind='rubber')
 screw((-2.855,-.212,-.699),.845,FR)
 part('灯丝','工作电路闭合后灯丝发光。两个电路由机械触点联系，电流不直接从控制线圈流进灯泡。',(2.166,-.055,.586),(0,0,0),'ad6b0a','gold')
 pipe([(2.163+.514*(u-.5),.034*sin(2*pi*14*u),.585+.034*cos(2*pi*14*u)-.034*sin(u*pi))for u in np.linspace(0,1,169)],.013,'c57026',7,kind='gold')
 part('灯泡与灯座','灯座的两个接线柱接入工作电路。观察断开控制开关时，灯泡会不会仍然发光。',(2.26,-.214,-.483),(0,0,0),'1f596f','porcelain',minor=True)
 x1=2.163
 lathe((x1,0,0),[(.002,-1.388),(.787,-1.388),(.836,-1.311),(.836,-1.118),(.701,-1.084),(.655,-1.016),(.429,-.91),(.436,-.726),(.364,-.601),(0,-.601)],['284559',navy,navy,navy,ivory,ivory,ivory,ivory,ivory,alloy],44,Z,kind='porcelain')
 for i in range(6):ring((x1,0,-.601+i*.069),.323,.051,'a49870',38,7,Z,kind='steel')
 for s in [-1,1]:
  bindpost((x1+s*.586,-.303,-1.09),navy if s<0 else verm)
  curve([(x1+.084*s,0,-.259),(x1+.089*s,0,.062),(x1+.251*s,0,.311),(x1+.258*s,0,.591)],.014,coal,9,kind='steel')
 lathe((x1,0,0),[(.282,-.354),(.321,-.277),(.341,-.039),(.384,.037),(.489,.153),(.586,.274),(.648,.413),(.661,.586),(.639,.763),(.554,.924),(.412,1.053),(.259,1.138),(.116,1.169),(0,1.18)],'c4e8f5',46,Z,kind='ice')
 part('两组电源','控制线圈与电灯各自接到独立的电源。导线只表示连接关系，电源和触点均为课堂示意。',(2.241,-1.137,-1.116),(0,0,0),'226e65','enamel',minor=True)
 bench(6.871,2.78,-1.699)
 cellPack(-2.154,-.997,-1.17,sapphire);cellPack(2.259,-1.04,-1.17,teal)
 box((-2.302,-.108,-1.226),(1.56,.661,.341),ivory,.047,kind='porcelain')
 for x2 in [-2.852,-1.913]:
  box((x2,-.094,-.911),(.154,.238,.421),brass,.028,kind='gold')
  screw((x2,-.232,-.738),.673,FR)
 box((ax,.046,-.297),(.226,.346,1.942),navy,.04,kind='enamel')
 cyl((ax,0,h),.152,.491,'abc1c8',Y,23,.014,kind='steel')
 box((ax,0,-1.274),(.442,.689,.213),navy,.042,kind='enamel')
 curve([(-1.31,.286,.228),(-1.309,.286,1.426),(-1.082,.286,1.75),(-.22,.224,1.75),(-.054,0,1.75)],.063,'315976',11,6,kind='enamel')
 def wire(c,*pts):curve(pts,.036,c,9,steps=5,kind='rubber')
 wire(navy,(-2.456,-1.01,-.761),(-2.902,-.985,-.751),(-3.132,-.41,-.812),(-2.861,-.064,-.856))
 wire('b53823',(-1.836,-.977,-.76),(-1.561,-.929,-.826),(-1.379,-.758,-1.044),(-.801,-.507,-.908))
 wire(verm,(-1.918,-.117,-.838),(-1.78,-.372,-.34),(-1.634,-.412,.275),(-1.246,-.433,.343),(-.77,-.511,.195))
 wire('14615c',(2.591,-1.029,-.751),(2.903,-.764,-.621),(2.952,-.394,-.866),(2.749,-.299,-.944))
 wire('206b66',(1.937,-1.062,-.728),(1.1,-1.074,-1.174),(.368,-.73,-1.18),(.266,.185,-.021),(.232,.306,.665))
 wire('453536',(1.574,-.317,-.941),(1.428,-.323,-.694),(1.321,-.111,.22),(.837,-.083,.263))
 obj.study('磁场 通断 自动控制 工作电路 控制电路 电磁铁 继电器','常开触点的继电器正常工作时，断开控制开关后灯泡怎样变化？','控制回路通断 → 磁性变化 → 触点通断',['熄灭','更亮','保持原亮度'],'断开控制开关后，线圈不再通电。弹簧把衔铁拉起，常开触点分离，工作电路断开，灯泡熄灭。',layers=False,first=1,controls=[pick('switchOn','控制开关',['断开','闭合'],0)],presets=[['吸合点灯',dict(switchOn=1,part=3)]],hint='点按红色手柄或切换开关 · 双击部件放大',steps=['观察控制开关断开时两个触点的位置。','点按红色手柄，依次观察电磁铁、弹簧、衔铁和灯泡。','关闭控制开关，从两个回路的关系解释灯泡为什么熄灭。'])
 obj.export()


def periscopeRay():
 obj=panel('periscopeRay','潜望镜 · 两次反射','光学','初中',(.141,.181,1),1.062)
 x=.286;top=1.258;base=-1.196
 def mirror(z):
  C=V((x,0,z));d=V((1,0,-1)).normalized();n=V((1,0,1)).normalized();a=-1 if z>0 else 1
  beam(C-d*.853,C+d*.853,.172,.896,navy,.036)
  # A polished glass strip and a bevel of silver over a sturdy frame.
  beam(C-d*.791+n*.108*a,C+d*.791+n*.108*a,.051,.809,'83d1e2',.018,'ice')
  beam(C-d*.833-FR*-.448,C+d*.833-FR*-.448,.037,.027,alloy,.009,'steel')
  for o in [-1,1]:
   beam(C+d*(o*.776),C+d*(o*.886),.229,.979,'dc9533',.026,'gold')
   screw(C+d*(o*.83)+FR*.494,.55,FR)
  bushing(C-V((0,.483,0)),.101,.061,FR,'407c8b')
 def light(a,b,colour='f69716'):
  p=V(a);q=V(b)
  bar(p,q,.0197,colour,12,'enamel')
  t=(q-p).normalized()
  for f in [.451,.802]:
   u=p.lerp(q,f);cyl(u,.067,.135,colour,t,17,.003,r2=.002,kind='enamel')
  ball(q,.039,'ffcf3c',13,7,kind='enamel')
 part('上平面镜','物体发来的水平光束在上镜反射。微调上镜角度，直观观察反射光方向如何改变。',(x+.355,-.446,top-.355),(0,0,0),'127392','steel')
 mirror(top)
 part('下平面镜','下镜固定。两镜平行且各与水平线成 45° 时，出射光与水平入射光平行。',(x-.377,-.464,base+.377),(0,0,0),'0f789a','steel')
 mirror(base)
 part('入射光','从左边航标灯发出的光进入观察筒。模型只追踪其中一条水平光线。',(-1.273,-.341,top),(0,0,0),'ba6911','enamel')
 light((-2.212,-.336,top),(x,-.336,top))
 part('第一次反射','光线在上镜处改变传播方向。上镜转过一个小角度，第一束反射光将转过两倍的角度。',(x,-.336,.26),(0,0,0),'bd500a','enamel')
 light((x,-.336,top),(x,-.336,base),'fe641b')
 part('出射光','第二次反射后，光沿新方向传播。若代表光线偏离了眼睛，就不能沿这条光路观察。',(1.47,-.336,base),(0,0,0),'ac5a09','enamel')
 light((x,-.336,base),(2.29,-.336,base),'e7830b')
 part('观察端','当两面镜子相互平行时，观察者能在遮挡物下方接收到由高处入射的光。',(2.533,-.476,base),(0,0,0),'346889','porcelain',minor=True)
 ball((2.616,-.302,base),(.399,.366,.351),'eee9d4',38,22,kind='porcelain')
 for d,w,c in [(2.278,.196,'173e57'),(2.245,.168,'288dab'),(2.222,.119,'152e3c')]:
  ball((d,-.309,base),(.064,w,w),c,24,16,kind='ice')
 ball((2.188,-.39,base+.072),.035,'ffffef',9,7,kind='porcelain')
 part('遮挡物','墙体挡住视线，经过平面镜反射的光仍能绕过墙顶。拖动上平面镜，让光线抵达观察端。',(-1.312,-.45,.306),(0,0,0),'9a5130','rock',minor=True)
 for j in range(11):
  for i in range(3):
   box((-1.336,(i-1)*.414+.055,-1.881+j*.239),(.347,.401,.228),R.choice(['b96d47','a85d41','c88055','bf6a41']),.014,kind='rock')
 box((-1.336,0,.705),(.479,1.326,.141),'e3c49a',.029,kind='rock')
 for i in range(8):box((-1.336,-.604,-1.839+.314*i),(.385,.197,.29),'c5764e' if i%2 else 'b45e3d',.019,kind='rock')
 # Navigation light on the other side of the wall.
 part('航标灯','橙黄色光源位于遮挡物另一侧。选择分步光路，从光源开始追踪每次反射。',(-2.41,.005,1.236),(0,0,0),'9c5715','enamel',minor=True)
 bench(6.51,1.527,-2.371)
 for dx,h,d,rad,c in [(0,-1.92,.402,.453,verm),(0,-1.28,.907,.369,ivory),(0,-.468,.856,.326,verm),(0,.322,.859,.283,ivory),(0,.864,.215,.377,navy),(0,1.254,.606,.159,'fed046'),(0,1.599,.104,.308,navy)]:
  cyl((-2.44+dx,.031,h),rad,d,c,n=36,b=.018,r2=rad*.92 if h<.72 else rad,kind='enamel')
 for i in range(9):
  a=i*tau/9
  bar((-2.44+.226*cos(a),.031+.226*sin(a),.944),(-2.44+.226*cos(a),.031+.226*sin(a),1.594),.021,navy,8,'steel')
 cyl((-2.44,.031,1.702),.322,.196,verm,n=29,r2=.039,b=.014,kind='enamel')
 for h in [-1.308,-.423,.313]:
  box((-2.44,-.299,h),(.12,.136,.232),navy,.038,kind='enamel')
  box((-2.44,-.372,h),(.072,.019,.18),'8ad0e8',.009,kind='ice')
 part('观察筒','筒壁和支架固定两块镜子的相对位置。前方剖开用于展示光路，镜面用浅蓝色表示。',(.941,.131,.167),(0,0,0),'175278','enamel',minor=True)
 box((x,.536,.034),(1.31,.091,3.884),'a7d5db',.031,kind='enamel')
 for s in [-1,1]:
  h=.616 if s==1 else -.592
  box((x+.698*s,.112,h),(.141,.906,2.796),'146486',.042,kind='enamel')
  box((x+.699*s,-.351,h),(.061,.032,2.746),'68abbe',.012,kind='steel')
  for v in [-1,1]:screw((x+.697*s,-.349,h+v*1.287),.518,FR)
  h=2.041 if s==1 else -1.986
  box((x,.083,h),(1.557,.966,.133),'105b7b',.035,kind='enamel')
  box((x-.751*s,.47,h-.693*s),(.131,.164,1.351),'2d799b',.02,kind='enamel')
  for sign in [-1,1]:box((x-.759*s,-.305,h-.691*s+sign*.665),(.066,.766,.165),brass,.02,kind='gold')
 for i in range(9):
  z=top-.573-i*.16
  box((x+.33,.474,z),(.134 if not i%4 else .067,.012,.02),'4d99a8',.002,kind='print')
 obj.study('潜望镜 平面镜 反射定律 光路 反射角 入射角','一束水平光经过两次反射，两块平面镜相互平行时，出射方向如何？','入射角 = 反射角，平行双镜使出射光与入射光同向',['与入射光同向','与入射光垂直','必定沿原路返回'],'按反射定律，两次关于平行镜面的反射使光线恢复原来的方向，但光路在空间上发生平移。',first=0,layers=False,controls=[knob('tilt','上镜偏转',-4,4,0,'°',.5),pick('phase','光路',['只看装置','入射','一次反射','完整光路'],3)],presets=[['上镜抬高',dict(tilt=3,part=3)],['上镜压低',dict(tilt=-3,part=4)]],hint='拖动上镜调角度 · 分步查看光路',steps=['先看装置，从灯塔向墙后追踪光线。','依次显示入射、一次反射和完整光路。','上镜偏转 2°，对照反射光方向和出射位置的变化。'])
 obj.export()


def speakerMotion():
 obj=panel('speakerMotion','动圈扬声器 · 从电到声','声学','初中',(.741,.376,1),1.041)
 top=.19;axis=V((0,0,top))
 def at(x):return (x,0,top)
 # For an X-axis revolved profile, local angle zero points along -Z.
 def sleeve(x,shape,col,finish):
  lathe(at(x),shape,col,58,X,kind=finish,phi=-.277,span=pi+.554)
  # Cap both sides of the section rather than leaving an open shell.
  for a in [-.277,pi+.277]:
   vs=[(x+d,r*sin(a),top-r*cos(a)) for r,d in shape[:-1]]
   geo(vs,[tuple(range(len(vs)))],col if type(col)==str else col[0],False,a<0,kind=finish)
 part('永磁体','固定磁体和导磁结构在音圈所在的狭窄间隙内建立磁场。前侧切开，用于观察内部。',(-1.612,-.195,top+.622),(0,0,0),'a5392d','enamel')
 sleeve(-1.493,[(.477,-.312),(.869,-.312),(.891,-.284),(.891,.283),(.861,.313),(.477,.313),(.477,-.312)],'bb4333','enamel')
 for h in [-1.827,-1.157]:
  sleeve(h,[(.419,-.06),(.868,-.06),(.893,-.046),(.893,.021),(.869,.069),(.419,.069),(.419,-.06)],'557185','steel')
 cyl(at(-1.909),.895,.131,'273e54',X,47,.019,kind='steel')
 cyl(at(-1.532),.291,1.133,'9caeb8',X,39,.027,kind='steel')
 for k in range(5):ring(at(-1.94-.043*k),.722-.046*k,.039,ink,43,7,X,kind='rubber')
 part('音圈','导线绕成音圈，通入交变电流后在磁场中往复运动。调节相位，观察它和振膜的联动。',(-1.144,-.364,top+.073),(0,0,0),'aa4b17','gold')
 profileX=[(.309,-1.631),(.344,-1.631),(.344,-.157),(.31,-.157),(.309,-1.631)]
 lathe(at(0),profileX,'b5803e',39,X,kind='gold')
 pipe([(-1.54+.753*u,-.364*cos(2*pi*19*u),top+.364*sin(2*pi*19*u)) for u in np.linspace(0,1,551)],.022,'e36726',8,kind='gold')
 for j in [-1,1]:curve([(-1.11,-.324,top+j*.181),(-1.29,-.621,top+j*.291),(-1.592,-.816,top+j*.244),(-1.759,-.963,-.193+.132*j)],.019,'984920',8,4,kind='gold')
 part('振膜','音圈带动锥形振膜来回振动，附近空气随之发生疏密变化。振幅在模型中作了放大。',(.375,-.826,top+.226),(0,0,0),'086587','enamel')
 lathe(at(0),[(.335,-.248),(.343,-.237),(.414,-.14),(.613,.139),(.836,.362),(1.15,.572),(1.38,.704),(1.404,.727),(1.406,.779),(1.378,.788),(1.132,.657),(.886,.488),(.604,.223),(.391,-.052),(.337,-.133),(.335,-.248)],['13294a','215378','26739b','248bb3','166fa4','16548b','1c5084','1b4983','28679d','318ac6','1f84bb','1978b0','17649b','135881','0d4762','143359'],82,X,kind='enamel')
 for r,x in [(.517,.153),(.643,.285),(.859,.494),(1.04,.62),(1.227,.716),(1.331,.779)]:
  ring(at(x),r,.013,'1e6086',62,6,X,kind='wax')
 ball(at(.069),(.243,.47,.47),ink,38,23,kind='rubber')
 ring(at(.036),.463,.021,'7daaba',49,8,X,kind='steel')
 ring(at(.745),1.389,.05,'1b3544',69,8,X,kind='rubber')
 part('悬边与盆架','外框保持固定，柔软的悬边和弹性支撑让振膜能够沿轴线往复运动。',(.711,-.944,top+1.32),(0,0,0),'335a79','steel')
 bench(4.81,2.254,-1.981)
 for x,z,h in [(-1.49,-1.119,1.147),(.594,-1.594,.301)]:
  box((x,0,z),(.411,.962,h),navy,.038,kind='enamel')
  box((x,0,-1.664),(.892,1.261,.122),'214961',.039,kind='enamel')
  for s in [-1,1]:screw((x-.336,s*.465,-1.59),.731,Z)
 lathe(at(.713),[(1.404,-.083),(1.656,-.11),(1.699,-.065),(1.699,.036),(1.67,.09),(1.405,.09),(1.404,-.083)],'38536a',71,X,kind='steel')
 ring(at(.734),1.485,.112,'1a3042',81,11,X,kind='rubber')
 ring(at(.806),1.677,.014,brass,74,7,X,kind='gold')
 for i in range(9):
  a=tau*i/9
  def place(x,d):return (x,d*sin(a),top-d*cos(a))
  screw(place(.818,1.615),.588,X)
  if i in (5,6,7):continue
  curve([place(-1.039,.699),place(-.693,.889),place(.071,1.286),place(.269,1.434),place(.667,1.587)],.093,'355269',10,4,kind='steel')
  bar(place(-.891,.773),place(.54,1.508),.034,'587080',8,'steel')
 for i in [-1,1]:
  cyl((-1.767,-.889,-.188+i*.132),.079,.373,verm if i==1 else ink,FR,18,.009,kind='enamel')
  screw((-1.767,-1.082,-.188+i*.132),.654,FR)
 part('声波','空气中的质点在平衡位置附近振动，疏密变化向外传播。弧线仅示意波面，图示距离不代表实际波长。',(2.448,-.233,top+.643),(0,0,0),'078790','resin')
 for i in range(3):
  r=1.464+i*.423
  def wave(t):return (1.188+(r-.589)*cos(t),-.197,top+r*.894*sin(t))
  pipe([wave(q) for q in np.linspace(-.505,.505,32)],lambda u:(.017+.032*(sin(u*pi)**.444)),['14aaae','23b6b9','35b2be'][i],9)
 obj.study('扬声器 电流 磁场 音调 响度 振动 振幅 波长','其他条件相同时，振膜的振动频率升高，听到的声音通常怎样变化？','f 越大，音调越高　　λ = v / f',['音调升高','音调降低','音调不变'],'振膜带动空气振动。频率影响音调，振幅与响度有关。模型以慢动作示意振动，试听为短暂单频音，波长按声速 340 m/s 估算。',first=1,layers=False,controls=[knob('frequency','振动频率',160,640,320,'Hz',10),knob('amp','相对振幅',0,100,58,'%',1),knob('phase','振动相位',0,360,35,'°',1)],presets=[['高音',dict(frequency=550,amp=46)],['低音',dict(frequency=210,amp=46)],['静止',dict(amp=0)]],hint='拖动振膜 · 放慢观察振动 · 试听单频音',steps=['以相同振幅试听高音与低音，注意不要把音调与响度混淆。','慢放一个周期，找出音圈和振膜的位置关系。','将振幅调为零，观察并验证它能否发声。'])
 obj.export()


def vernierGauge():
 obj=panel('vernierGauge','游标卡尺 · 读数与对齐','力学','初中',(0,.073,1),1.048)
 z=.151;x0=-2.276;unit=.103;lead=-.147
 def jaw(seq,lo=-.106,hi=.128,c='9fb5c3'):
  # Chamfered outline from hardened tool steel.
  n=len(seq)
  vs=[(x,y,z)for y in [lo,hi]for x,z in seq]
  faces=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]
  normals=[(i,n+i,n+(i+1)%n,(i+1)%n)for i in range(n)]
  geo(vs,faces+normals,c,False,kind='steel')
  for y in [lo,hi]:pipe([(x,y,z)for x,z in seq],.009,'bacdd8',6,True,kind='steel')
 def jaws(s,front):
  def p(x,z):return(x0+s*x,z)
  jaw([p(.015,.076),p(.015,-.601),p(0,-.672),p(0,-1.551),p(.159,-1.551),p(.387,-1.025),p(.521,-.489),p(.528,.026)],front,front+.248)
  jaw([p(0,-.669),p(0,-1.566),p(.11,-1.566),p(.11,-.669)],front-.015,front+.267,'d7e2e6')
  jaw([p(0,.648),p(0,1.361),p(.073,1.361),p(.268,1.081),p(.311,.649)],front,front+.249)
  bar((x0+s*.23,front-.005,-.547),(x0+s*.128,front-.005,-1.127),.019,'4d677a',8,'steel')
 part('主尺','每一小格是 1 mm。先看游标零线左侧最近的整毫米刻线，再看哪条游标线对齐。',(2.401,-.113,.512),(0,0,0),'134e75','steel')
 box((.064,.048,.29),(6.208,.325,.674),'aec5d3',.047,kind='steel')
 box((.064,-.106,.304),(6.116,.039,.571),'e1e9ea',.015,kind='enamel')
 for h in [.572,-.039]:box((.064,-.117,h),(6.06,.02,.022),alloy,.003,kind='steel')
 for i in range(52):
  x=x0+i*unit;length=.316 if i%10==0 else .236 if i%5==0 else .15
  box((x,-.132,.107+length*.5),(.014 if i%5 else .02,.012,length),ink,0,kind='print')
  if i%5==0:digits((x,-.131,.491 if i%10==0 else .418),str(i),.099)
 for i in [-1,1]:screw((3.083,-.123,.302+.119*i),.567,FR)
 part('固定量爪','测量外部长度时，左侧固定量爪与试件一侧相贴。刻线按正常使用的零点对齐。',(x0-.269,-.116,-.913),(0,0,0),'285d79','steel')
 jaws(-1,-.139)
 box((x0-.308,-.159,.268),(.568,.118,.733),navy,.029,kind='enamel')
 for a in [-1,1]:screw((x0-.311,-.23,.292+.204*a),.792,FR)
 part('游标尺','10 个游标小格对应主尺 9 mm，分度值为 0.1 mm。读数取对齐线序号乘以分度值，再加主尺整毫米数。',(x0+.76,-.22,-.197),(0,0,0),'0c7889','enamel')
 box((x0+.504,-.109,-.157),(1.463,.222,.512),'b0c6ce',.04,kind='steel')
 box((x0+.503,-.221,-.096),(1.339,.033,.369),'f1f7f5',.013,kind='enamel')
 for j in range(11):
  x=x0+j*unit*.9;l=.201 if not j%5 else .134
  box((x,-.245,.082-.5*l),(.017 if j%5 else .021,.011,l),'00626d',0,kind='print')
  if not j%5:digits((x,-.246,-.192),str(j),.09,'005e6e')
 for x in [x0-.143,x0+1.132]:screw((x,-.255,-.192),.395,FR)
 box((x0+.533,.258,.257),(1.306,.178,.921),alloy,.041,kind='steel')
 box((x0+.514,.08,.661),(1.31,.533,.168),navy,.031,kind='enamel')
 cyl((x0+.722,.021,.816),.157,.154,alloy,n=33,b=.017,kind='steel')
 for i in range(20):bar((x0+.722+.158*cos(tau*i/20),.021+.158*sin(tau*i/20),.768),(x0+.722+.158*cos(tau*i/20),.021+.158*sin(tau*i/20),.877),.009,navy,6,'steel')
 part('活动量爪','试着左右拖动，游标尺、活动量爪和滚轮组成的滑动部分一起平移。',(x0+.246,-.146,-.732),(0,0,0),'2c607a','steel')
 jaws(1,-.138)
 box((x0+.741,-.011,-.436),(.781,.439,.21),navy,.034,kind='enamel')
 cyl((x0+.79,-.068,-.602),.179,.511,'8d9ea3',X,46,.031,kind='steel')
 for i in range(18):
  cyl((x0+.612+.0217*i,-.068,-.602),.183,.01,'48687d',X,26,.001,kind='steel')
 part('对齐刻线','橙色提示线同时覆盖一条游标刻线和与它对齐的主尺刻线。关掉提示后，先自己估读，再打开核对。',(x0,-.265,.117),(0,0,0),'ac490e','enamel')
 box((x0,-.273,.102),(.021,.017,.302),verm,.004,kind='enamel')
 for sign in [-1,1]:
  cyl((x0,-.257,.107+sign*.217),.033,.082,verm,-sign*Z,16,.003,r2=.003,kind='enamel')
 part('示意量块','改变示意量块的宽度，量爪同步夹紧。用于读数练习，模型没有计入量具的零点误差。',(x0+.854,-.122,-1.188),(0,0,0),'a25b11','gold',minor=True)
 box((x0+.929,0,-1.176),(1.858,.413,.622),'dba444',.052,kind='gold',rounds=4)
 for i in range(2):box((x0+.929,-.207,-1.353+i*.342),(1.588,.014,.018),'f8ce72',.005,kind='gold')
 obj.study('长度 测量 分度值 游标卡尺 读数 主尺 刻度','这种游标卡尺的主尺读数为 12 mm，第 7 条游标线对齐，应读作多少？','测量值 = 主尺整毫米数 + 对齐序号 × 0.1 mm',['12.7 mm','12.07 mm','19.0 mm'],'每一游标小格比主尺小格短 0.1 mm，第 7 条线对齐说明超过整毫米 0.7 mm。游标零线正好对齐时，小数为 0。',layers=False,first=2,controls=[knob('scale','量爪开口',0,36,18.7,'mm',.1),pick('aid','对齐提示',['隐藏','显示'],1)],presets=[['零点校对',dict(scale=0,part=0)],['自主读数',dict(scale=22.6,aid=0,part=2)],['第 9 条对齐',dict(scale=31.9,part=4)]],hint='左右拖动活动量爪 · 放大观察对齐刻线',steps=['先选择零点校对，确认游标和主尺零线的位置。','选自主读数，放大刻度或用放映功能，找到对齐序号。','打开对齐提示，验证整数与小数部分。'])
 obj.export()


def windRotor():
 obj=panel('windRotor','风力发电 · 扫风面积与功率','电学','高中',(-.948,.34,1),1.045)
 # Direct drive synchronous generator. Rotor radius 2 m.
 H=.711;x0=-1.933
 def axis(x):return x,0,H
 part('风轮叶片','三片翼型叶片旋转，扫过一个半径为 2 m 的圆。风速变为两倍，单位时间穿过该面积的空气质量也变为两倍。',(x0,-.062,H+1.456),(0,0,0),'187495','enamel')
 for sign in range(3):
  Mat=rot(sign*tau/3)
  def map(u,v):
   r=.298+1.702*v;beta=.721-.598*v**.697
   t=tau*u
   p=.213*(.62+.634*sin(pi*v**.537))*(1-.37*v)
   # Rounded airfoil, twisted from root to tip, rounded pressure and suction faces.
   l=.5-.5*cos(t);a=(l-.468)*2.178*p+.103*v**2
   b=(.049*(1-1.42*l)*cos(t)+.031*sin(t)*(.49+1.18*(1-l)))*(1-.37*v)
   return V(axis(x0))+Mat@V((b*cos(beta)-a*sin(beta),a*cos(beta)+b*sin(beta),r))
  def pigment(u,v):
   if v>.892:return 'eb6f2d' if v>.925 else '183e5b'
   return mix('a7ceeb','fafbfa',.513+.298*cos(u*tau)+.131*v)
  grid(29,49,map,pigment,True,True,kind='enamel')
  for v in [0,1]:geo([map(i/29,v)for i in range(29)],[tuple(range(29))],pigment(.1,v),False,v==0)
  q=Mat@Z
  cyl(V(axis(x0))+q*.289,.122,.244,silver,q,27,.019,kind='steel')
  for y in [.219,.293,.35]:ring(V(axis(x0))+q*y,.121,.018,'195582',23,7,q,kind='enamel')
 part('传动轴','轮毂与发电机转子通过轴直接相连，省略齿轮箱。风轮转一圈，转子也转一圈。',(-1.002,-.108,H),(0,0,0),'295877','steel')
 lathe(axis(x0),[(0,-.611),(.067,-.596),(.191,-.484),(.272,-.331),(.316,-.112),(.327,.196),(.307,.243),(0,.243)],['124069','197db4','4396c7','e3eef2','d6e4e9','99b7ca','598aac','1a4c67'],54,X,kind='enamel')
 ring(axis(x0-.322),.269,.018,'177bb3',48,7,X,kind='enamel')
 cyl(axis(-.248),.107,3.151,alloy,X,46,.017,kind='steel')
 for x in [-1.581,-1.211,-1.117,-.88,-.81,-.24,.001,1.09,1.192]:
  cyl(axis(x),.151,.043,navy,X,31,.012,kind='enamel')
 beam((-1.308,-.086,H+.091),(-.161,-.086,H+.091),.027,.031,brass,.007,'gold')
 part('永磁转子','轴带动交替排列的磁极旋转，穿过固定线圈的磁通量随时间变化。这里将机舱切开以展示转子。',(.688,-.352,H+.063),(0,0,0),'be4e20','steel')
 cyl(axis(.587),.269,1.387,'728fa0',X,45,.026,kind='steel')
 for i in range(10):
  a=tau*i/10;q=rot(a)
  box(V(axis(.578))+q@V((0,0,.307)),(1.189,.159,.097),verm if i%2 else sapphire,.023,q,kind='enamel',rounds=3)
  for x in [.045,1.098]:
   screw(V(axis(x))+q@V((0,0,.357)),.41,q@Z)
 for x in [-.085,1.242]:cyl(axis(x),.369,.064,alloy,X,45,.011,kind='steel')
 part('定子绕组','铜线绕组相对机舱固定。磁通量变化在线圈中产生感应电动势，接入负载后才能连续向外供电。',(.749,.116,H+.58),(0,0,0),'a24a16','gold')
 # Back half only. The open window exposes alternating rotor poles and a radial air gap.
 for j in range(8):
  a=(-.22+j*.517);q=rot(-a)
  p=V(axis(.61))+q@V((0,0,.534))
  box(p,(1.592,.193,.281),'4c5c63',.034,q,kind='steel')
  for a0 in np.linspace(-.614,.614,17):
   pipe([p+q@V((a0,.143*sgnp(cos(tau*u),.554),.186*sgnp(sin(tau*u),.582)))for u in np.linspace(0,1,20,endpoint=False)],.035,'e8762b',7,True,kind='gold')
 for x in [-.239,1.452]:
  lathe(axis(x),[(.407,-.049),(.695,-.049),(.725,-.036),(.737,.031),(.718,.058),(.411,.058),(.407,-.049)],'153950',47,X,'enamel',phi=-.48,span=pi+.91)
 part('轴承与机舱','轮毂和主轴旋转，轴承座、定子和机舱固定在塔架上。图中轴承与支架尺寸为教学示意。',(-1.38,-.338,H-.206),(0,0,0),'3d5d78','steel',minor=True)
 for k in [-1.382,-.468,1.657]:
  cyl(axis(k),.283,.26,'255a79',X,32,.016,kind='steel')
  for x in [k-.117,k+.119]:
   ring(axis(x),.213,.046,silver,32,7,X,kind='steel')
  box((k,0,H-.504),(.247,.375,.643),'345978',.036,kind='enamel')
  for zz in [-1,1]:screw((k,zz*.188,H-.684),.601,FR)
 box((.317,0,H-.832),(3.868,1.142,.163),'a7cadd',.055,kind='steel')
 for i in range(4):box((1.826+.102*i,0,H+.066),(.082,1.187,1.361),'609fc4',.039,kind='enamel')
 box((2.232,0,H+.039),(.171,1.208,1.419),'e4eef3',.071,kind='enamel')
 box((.43,.647,H),(3.575,.204,1.569),'c6dfe9',.074,kind='enamel')
 # Fixed rear support and a short section of the tower. Meridian controls the visible frame.
 part('塔架与电缆','塔架承受机舱和风轮的载荷。线圈引出的电能经电缆向下传输，图中只画一小段塔架。',(.769,-.309,-1.373),(0,0,0),'185f76','enamel',minor=True)
 plate((.692,0,-2.156),3.944,2.394,.223,navy)
 lathe((.716,0,0),[(0,-1.924),(.667,-1.924),(.631,-1.811),(.479,-1.732),(.312,-.456),(.386,-.361),(.509,-.29),(.512,-.203),(0,-.202)],['758590','7f9da9','e8ede9','c5d6d7','e8eeef','cbd9da','486477','1f4b60','254454'],48,Z,kind='enamel')
 for h,r in [(-1.843,.635),(-1.757,.525),(-.301,.503),(-.426,.383)]:ring((.716,0,h),r,.027,'24658a',39,8,Z,kind='enamel')
 for j in range(11):
  a=j*tau/11
  screw((.716+.771*cos(a),.771*sin(a),-1.923),.716,Z)
 for i in range(3):
  x=1.416+.07*i
  curve([(x,-.224,.239),(x+.024,-.674,-.076),(x-.036,-.698,-.374),(1.329,-.372-i*.054,-.743),(1.035,-.207-i*.05,-.975)],.024,[verm,navy,teal][i],8,5,kind='rubber')
 obj.study('风电 风力发电 电磁感应 动能 可再生能源 功率','若扫风面积和空气密度不变，风速从 4 m/s 上升到 8 m/s，穿过扫风面的风功率变成原来的多少？','P风 = ½ρAv³　　P电 = ηP风',['8 倍','2 倍','4 倍'],'空气密度取 1.2 kg/m³，半径取 2 m，扫风面积为 4π m²。风功率与风速的三次方成正比。此处总转换效率固定为 30%，不模拟起动、限功率与停机。',first=0,layers=False,controls=[knob('wind','风速',3,12,6,'m/s'),knob('az','风轮转角',0,360,21,'°')],presets=[['风速 4 m/s',dict(wind=4)],['风速 8 m/s',dict(wind=8,part=2)]],hint='拖动叶片看传动 · 慢放旋转 · 对照风功率与电功率',steps=['拖动叶片，看看轮毂与永磁转子是否同步。','切换两档风速，记录穿过相同面积的风功率。','用估算电功率除以风功率，验证设定的总转换效率。转速仅做慢放示意。'])
 obj.export()

# IV DRIVER
if __name__=='__main__':
 for fn in [gearTrain,hydraulicPress,fourStroke,relayCut,periscopeRay,speakerMotion,vernierGauge,windRotor]:
  if active(fn.__name__):fn()
 publish('phy','Mechanisms')
# IV END

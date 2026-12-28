"""Hand-held and bench instruments for the offline analytical chemistry room.
The model parameters describe illustrations only. All motion is in structures.js.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lattice import *
sil='b2ced7';sil2='7890a6';fresh='2496b6';sea='236b87';ruby='bb321a';indigo='173655';rim='98cada';hue='9ad9ed'
cream='fff4da';copper='d77831';moss='107557';petrol='095f6d';cyan='00a6c2';dust='ecedea'
# Single-stroke numerals are physical meshes, hence sharp along an oblique beaker wall.
DIGITS={
 '0':'abcedf','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgecd','7':'abc','8':'abcdefg','9':'abfgcd','-':'g',' ':''
}
def stamp(p,word,h=.093,c=indigo,theta=0,kind='print',bold=.044):
 p=V(p);u=V((cos(theta),sin(theta),0));v=Z;w=.574
 paths=[(0,1,w,1),(w,1,w,.5),(w,.5,w,0),(0,0,w,0),(0,0,0,.5),(0,.5,0,1),(0,.5,w,.5)]
 for i,ch in enumerate(word):
  o=p+(i*.925-len(word)*.4625+.184)*h*u-.5*h*v
  for k in DIGITS[ch]:
   a,b,d,f=paths[ord(k)-97]
   bar(o+u*a*h+v*b*h,o+u*d*h+v*f*h,h*bold,c,6,kind)
def jug(x,y,z,r=.81,h=1.89,line='416b85',up=1,div=4,side=1):
 a=V((x,y,z))
 # Fire-polished flared pouring lip, heel, rolled highlights, single clear wall.
 def pt(u,v):
  b,high=[(0,0),(.924,.0),(.97,.005),(.995,.014),(1,.038),(1,.975),(1.007,.991),(1.021,1)][round(v*7)]
  t=tau*u;d=max(0,side*cos(t))**76*max(0,(high-.77)/.23)
  return a+V(((b+.154*d)*r*cos(t),b*r*sin(t)*(1+.17*d),(high-.02*d)*h))
 grid(72,7,pt,'94d5ec',kind='ice')
 edge=[pt(u/96,1)for u in range(96)]
 pipe(edge,.018*r+.005,rim,9,True,kind='pearl')
 pipe([q+V((0,0,.016*r))for q in edge],.007*r,'f9ffff',6,True,kind='porcelain')
 ring(a+Z*.026,r*.975,r*.018,'6794ac',60,7,kind='steel')
 ring(a+Z*.043,r*.982,r*.009,'dcf7ff',60,7,kind='pearl')
 for t in [.49,5.715]:
  q=V((cos(t),sin(t),0))*r*1.001
  brush([a+q+h*Z*(.124+k*.157)for k in range(6)],.0085*r,'ecfafc',7,'pearl')
 if not div:return
 theta=side*.569
 for i in range(2,div*5+1):
  d=(.23 if i%5==0 else .132 if i%2==0 else .076)
  k=h*(.058+.789*i/(div*5));angle=theta-pi/2
  pipe([a+V((1.012*r*cos(angle+side*d*j/3),1.012*r*sin(angle+side*d*j/3),k))for j in range(4)],.009*r,line,6,kind='print')
  if not i%5 and up:
   t=theta+side*(d+.204)
   stamp(a+V((1.021*r*sin(t),-1.021*r*cos(t),k)),str(i//5*up),.098*r,line,t)
def fluid(x,y,z,r,h,bottom,top,kind='resin',mark=True):
 rz=[(0,0),(r*.96,0),(r,.018),(r,h-.018),(r,h+.011),(r*.977,h+.008),(r*.949,h+.003),(r*.891,h),(r*.45,h),(0,h)]
 col=[tint(bottom,.92),tint(bottom,.887),bottom,mix(bottom,top,.56),top,mix(top,snow,.41),top,mix(top,snow,.08),top,mix(top,snow,.2)]
 lathe((x,y,z),rz,col,n=61,kind=kind)
 if mark:ring((x,y,z+h+.008),r*.971,.012,top,57,7,kind=kind)
def cradle(x,y,z,r,c=indigo):
 cyl((x,y,z+.021),r+.089,.059,c,n=56,b=.023,kind='rubber')
 cyl((x,y,z+.062),r+.081,.059,sil,n=58,b=.022,kind='steel')
 cyl((x,y,z+.089),r+.048,.046,'335267',n=58,b=.016,kind='rubber')
 ring((x,y,z+.112),r+.032,.009,sil2,55,6,kind='steel')
def plinth(w,d,z=-1.55,h=.212,c='173751',inlay='c6d6de',x=0,y=0):
 plate((x,y,z-h),w,d,h,c,'d49e4c')
 box((x,y,z+.013),(w-.11,d-.11,.052),inlay,.024,rounds=5,kind='enamel')
 for a in [-1,1]:
  box((x+a*(w/2-.147),y,z-.061),(.294,d+.023,.195),'32576d',.043,kind='enamel')
  for b in [-1,1]:screw((x+a*(w/2-.147),y+b*(d/2-.181),z+.044),.64)
def clampRod(x,y,z0,z1):
 cyl((x,y,(z0+z1)/2),.047,z1-z0,sil,n=22,kind='steel')
 cyl((x,y,z1+.009),.049,.037,indigo,n=20,kind='rubber')
 cyl((x,y,z0+.038),.19,.071,indigo,n=28,kind='enamel')
 cyl((x,y,z0+.117),.104,.111,sil2,n=23,kind='steel')
 cyl((x,y,z0+.119),.108,.021,gold,n=24,kind='gold')
 for i in range(3):screw((x+.14*cos(tau*i/3),y+.14*sin(tau*i/3),z0+.074),.292)
def holder(x,y,z,end,cy=indigo,th=.04):
 cyl((x,y,z),.095,.269,cy,n=23,b=.021,kind='enamel')
 for s in [-1,1]:cyl((x,y,z+s*.117),.099,.019,sil,n=22,b=.004,kind='steel')
 a=V(end)-V((x,y,z))
 bar((x,y,z),end,th,sil,18,'steel')
 for u in [.112,.167]:cyl(V((x,y,z))+a.normalized()*u,th*1.45,.058,sil2,a,n=18,kind='steel')
 bar((x,y-.218,z),(x,y,z),.028,sil,14,'steel')
 cyl((x,y-.189,z),.081,.044,cy,-Y,21,.015,kind='enamel')
 box((x,y-.232,z),(.042,.061,.233),cy,.018,rot(y=-.613),kind='enamel')
 screw((x,y-.25,z),.388,-Y)
def tinyArrow(a,b,r=.029,c=gold,kind='gold'):
 a,b=V(a),V(b);u=(b-a).normalized();h=min((b-a).length*.55,r*5)
 bar(a,b-u*h,r,c,13,kind)
 cyl(b-u*.5*h,r*2.35,h,c,u,17,b=.001,r2=.001,kind=kind)

def daniellCell():
 obj=glasswork('daniellCell','锌铜原电池 · 电子与离子','能量','高中',(.262,.325,1),1.029)
 layer=(0,0,0)
 left,right=-1.584,1.584
 z=-1.345
 yl=.768
 part('锌片 · 负极','锌原子失去电子，形成 Zn²⁺ 进入左侧溶液。闭合回路后，锌电极质量逐渐减小。',(-1.98,-.19,.602),layer,'1c647f','steel')
 for side,t,k,h in [(-1,sil,indigo,'d0eaf4'),(1,'c56331',ruby,'f9af61')]:
  x=1.958*side
  if side>0:part('铜片 · 正极','右侧溶液中的 Cu²⁺ 得到电子并沉积到铜片上，铜片质量增加。与外电路相连的铜片为正极。',(1.93,-.18,.494),layer,'974021','steel')
  box((x,-.113,-.166),(.621,.113,2.082),t,.038,rounds=5)
  for j in [0,1]:
   box((x,-.184,.51+j*.069),(.411,.015,.012),h,.006,kind='gold' if side>0 else 'enamel')
  for u in range(44):
   a=rnd(-.291,.291);b=rnd(-1.156,-.082)
   ball((x+a,-.169,b),(rnd(.009,.029),.004,rnd(.009,.034)),tint(t,rnd(.61,1.19)),9,5,kind='steel')
  ring((x,-.176,.331),.13,.012,k,31,7,-Y,kind='enamel')
  mark((x,-.178,.331),-Y,.073,side>0,k,.013)
  # Insulated crocodile clip with two jaws and visible spring pin.
  for v in [-1,1]:
   box((x,-.107+v*.097,.768),(.218,.052,.275),sil2,.02,rot(x=v*.131))
   for j in range(4):
    box((x,-.108+v*.062,.68+j*.043),(.225,.043,.021),sil,.005,rot(x=v*.61))
   box((x,-.105+v*.129,.935),(.254,.112,.207),k,.032,rot(x=-v*.38),kind='rubber')
  cyl((x,-.1,.869),.073,.351,sil,X,n=18,kind='steel')
  cyl((x,-.136,1.061),.108,.189,k,n=26,b=.032,kind='rubber')
  for j in range(4):ring((x,-.136,1.062+j*.024),.108-j*.002,.009,'485d73' if side<0 else 'e96343',22,6,kind='rubber')
 part('盐桥','盐桥提供离子迁移的通道，维持两边溶液近似电中性。放电时阴离子向锌侧迁移，阳离子向铜侧迁移。',(0,.078,.885),layer,'9a5c12','ice')
 path=[(-.994,.078,-.405),(-.994,.078,.428),(-.994,.078,.627)]
 for i in range(1,13):
  a=pi-.5*pi*i/12;path.append((-.744+.25*cos(a),.078,.627+.25*sin(a)))
 path.extend([(-.281,.078,.877),(.281,.078,.877)])
 path+=[(-x,y,z)for x,y,z in reversed(path[:-2])]
 pipe(path,.143,'7ba9c2',28)
 pipe(path,.108,'f5d57d',23,kind='pearl')
 for s in [-1,1]:
  x=.994*s
  cyl((x,.078,-.389),.119,.11,cream,n=31,kind='rubber')
  ring((x,.078,-.401),.139,.023,sil,26,8,kind='steel')
  tinyArrow((.13*s,-.089,.877),(.633*s,-.089,.877),.026,teal if s<0 else ruby,'enamel')
  mark((.095*s,-.089,.881),-Y,.048,s>0,indigo,.012)
 part('硫酸锌溶液','模型给无色的硫酸锌溶液加了浅色轮廓。放电时锌离子浓度增大，来自盐桥的阴离子向左侧补入。',(-1.32,-.679,-.634),layer,'215b8a','resin')
 for s in [-1,1]:
  x=left if s<0 else right
  if s>0:part('硫酸铜溶液','溶液的蓝色来自水合铜离子。铜离子在正极被还原，浓度逐渐减小，溶液的蓝色变浅。',(1.54,-.671,-.726),layer,'115eb4','resin')
  fluid(x,0,z+.066,.808,1.119,'68c3da' if s<0 else '0864ae','c7eff1' if s<0 else '149bdc')
  jug(x,0,z,.851,1.623,side=s,up=50)
 part('外电路','闭合后，电子经导线从锌片流向铜片。金属导线中传递电荷的是电子，盐桥内传递电荷的是离子。',(-1.173,-.065,1.436),layer,'123d65','rubber')
 route=[]
 for s in [-1,1]:
  col=ruby if s>0 else '20334c'
  q=[(s*1.958,-.136,1.13),(s*1.958,-.136,1.409),(s*1.742,-.136,1.55),(s*1.481,-.118,1.522),(s*.95,.09,1.36),(s*.661,.205,1.322)]
  curve(q,.041,col,12,6)
  if s<0:route+=q
  else:route+=q[::-1]
  tinyArrow((s*1.515-.181,-.193,1.798),(s*1.515+.183,-.193,1.798),.026,'1465a8','gold')
  cyl((s*.662,.205,1.322),.098,.171,col,X,23,b=.013,kind='rubber')
  cyl((s*.691,.205,1.322),.102,.047,sil,X,23,kind='steel')
 # Explicit rim-shadow inset and two-colour scale on analog galvanometer.
 part('电流表','断路时没有持续电流，指针回到零位。闭合后指针偏转表示回路内有电流。这里演示偏转，不换算实际电流。',(.09,-.023,1.649),layer,'995315','enamel')
 box((0,.338,1.504),(1.221,.475,.947),indigo,.102,rounds=7)
 for y,w,d,c,k in [( .071,1.173,.859,sil,'steel'),(.034,1.116,.813,'324e63','rubber'),(.012,1.063,.746,snow,'porcelain')]:
  box((0,y,1.522),(w,.081,d),c,.038,rounds=7,kind=k)
 for i in range(41):
  a=-.849+i*1.698/40;t=V((sin(a),0,cos(a)))
  col=indigo if i<31 else ruby
  bar(V((0,-.041,1.277))+t*(.526 if i%5==0 else .572),V((0,-.041,1.277))+t*.596,.009 if i%5==0 else .005,col,6,'print')
 for x,s in [(-.433,False),(.433,True)]:mark((x,-.052,1.307),-Y,.047,s,indigo if not s else ruby,.009)
 stamp((-.334,-.043,1.587),'0',.071)
 pipe([(-.045,-.043,1.442),(0,-.043,1.559),(.045,-.043,1.442)],.008,indigo,7,kind='print')
 bar((-.032,-.043,1.492),(.032,-.043,1.492),.008,indigo,7,'print')
 for i in [-1,1]:screw((i*.53,-.019,1.197),.314,-Y)
 cyl((0,-.1,1.277),.072,.098,indigo,-Y,26)
 cyl((0,-.161,1.277),.042,.031,gold,-Y,28,kind='gold')
 tinyArrow((0,-.092,1.232),(0,-.092,1.856),.014,ruby,'wax')
 for s in [-1,1]:
  cyl((s*.417,.432,-.019),.046,2.24,sil,n=17,kind='steel')
  cyl((s*.417,.432,-1.249),.131,.367,indigo,n=21,kind='enamel')
  ring((s*.417,.432,-1.095),.131,.013,gold,17,7,kind='gold')
 plinth(5.758,2.105,-1.504,.184,inlay='b8d0d8')
 for s in [-1,1]:cradle(s*1.584,0,-1.457,.85)
 part('电荷移动示意','小蓝球代表导线中的电子。电子从负极流出，与外电路中约定的电流方向相反。离子不沿金属导线移动。',(-1.958,-.136,1.13),layer,'184d98','porcelain',minor=True)
 atom((0,0,0),.078,'2466c2',16,11);mark((0,-.081,0),-Y,.05,False,'ffffff',.009)
 part('回路开关','按下开关闭合表内回路，电流表指针发生偏转。再次轻点，指针回到零位。',(.003,.276,2.096),layer,'197264','rubber',minor=True)
 cyl((0,.281,1.996),.199,.109,indigo,n=36,b=.022,kind='steel')
 ring((0,.281,2.04),.172,.018,sil,32,7,kind='steel')
 cyl((0,.281,2.057),.149,.189,'16977c',n=32,b=.031)
 ring((0,.281,2.154),.095,.009,'caf4cc',34,7)
 bar((0,.21,2.154),(0,.281,2.154),.012,'e4fff6',8,'rubber')
 obj.study('原电池 氧化还原 电子流向 盐桥 正极 负极 锌铜','闭合锌铜原电池，电子经外电路流向哪里？','负极　Zn → Zn²⁺ + 2e⁻　　 正极　Cu²⁺ + 2e⁻ → Cu',['由锌片流向铜片','由铜片流向锌片','经盐桥流回锌片'],'锌在负极失去电子，铜离子在正极得到电子。外电路有电子的定向运动，内电路靠离子迁移形成通路。',first=2,layers=False,controls=[select('circuit','回路',['断开','闭合'],1),slider('discharge','放电进程',0,100,26,'%')],presets=[['回路断开',dict(circuit=0,discharge=0,part=6)],['放电后期',dict(discharge=88,part=4)]],steps=['先断开回路，辨认锌片、铜片和盐桥。','接通回路，沿两条导线追踪蓝色电子。','比较两侧溶液和两块金属片的变化。'],route=[THREE(v)for v in route])
 obj.export()



def paperBands():
 obj=glasswork('paperBands','纸色谱 · 色带的分离','溶液','高中',(.301,.262,1),1.035)
 n=(0,0,0)
 pz=-1.036
 part('层析纸','纸条下端接触展开剂。溶剂受毛细作用在纸上向上移动，样品随展开剂一起迁移。浅褐色区示意已润湿部分。',(.915,-.042,1.27),n,'78572b','wax')
 # Paper edge fibres and steel suspension clamp.
 box((0,0,.115),(2.494,.046,3.279),'fff3d2',.018)
 for side in [-1,1]:
  for j in range(14):
   x=side*(1.235+rnd(.0,.015));k=rnd(-1.41,1.462)
   bar((x,-.025,k),(x,-.025,k+rnd(.021,.117)),.003,'c5ad8f',5,'wood')
 box((0,0,1.71),(2.811,.214,.186),indigo,.044,rounds=4,kind='enamel')
 box((0,-.116,1.721),(2.58,.044,.076),sil,.014,kind='steel')
 for i in (-1,1):
  x=i*1.027
  screw((x,-.143,1.727),.491,-Y)
  box((x,0,1.901),(.079,.081,.252),sil,.018,kind='steel')
  ring((x,-.068,1.878),.074,.011,sil,18,7,-Y,kind='steel')
 part('点样基线','黑色横线是起点，位于初始液面上方。左侧三段短线依次对应蓝、紫红、黄三种标准物质。右侧宽列放含三种组分的混合样品。',(-.942,-.051,pz),n,'394c61','print')
 box((0,-.059,pz),(2.336,.011,.015),indigo,.002)
 for x in [-.913,-.552,-.187,.642]:
  box((x,-.067,pz),(.197 if x<0 else .61,.014,.027),'405267',.002)
  ring((x,-.067,pz),.045,.007,'855a32',16,6,-Y,kind='print')
 box((.155,-.051,.129),(.008,.014,2.638),'927452',0,kind='wood')
 for j in range(3):stamp((-.913+.363*j,-.049,pz-.171),str(j+1),.113,petrol)
 # 10 cm graduated ruler mounted next to the sheet.
 box((-1.471,0,.203),(.314,.113,3.12),'f5c96d',.028,kind='wood')
 for k in range(51):
  x=-1.313;z=pz+k*.048
  length=.146 if k%5==0 else .063
  box((x-length/2,-.059,z),(length,.013,.013 if k%5==0 else .009),indigo,.001)
  if k%5==0:stamp((-1.529,-.068,z),str(k//5),.071)
 for i in [-1,1]:screw((-1.469,-.064,.197+i*1.422),.461,-Y)
 part('展开剂前沿','测量从基线到润湿前沿的距离，而不是量到纸条的上缘。当前刻度单位为厘米。',(.154,-.039,1.364),n,'05698a','pearl')
 box((0,-.029,.164),(2.478,.012,2.4),'e8d49d',.005)
 for k in range(14):
  x= -1.231+k*.176
  bar((x,-.045,1.364),(x+.133,-.045,1.364),.0095,'068c9d',7,'enamel')
 for i,(name,col,c1,ratio) in enumerate([('蓝色组分','1256ca','183f78',.25),('紫红组分','c01654','9a1d47',.5),('黄色组分','f39809','98560d',.81)]):
  part(name,'比较标准列与混合列中对应色带的中心位置。本次示意的 Rf 值约为 '+str(ratio)+'。在展开剂和固定相确定时，比较各组分的相对迁移距离。',(.638,-.147,pz+2.4*ratio),n,c1,'wax')
  for x,w in [(-.913+i*.363,.123),(.64,.387)]:
   # Concentric vertex colours for paper diffusion.
   for k in [0,1]:
    def pt(t,y):
     a=t*tau;d=y*(1+.018*sin(a*17)+.037*sin(a*6+i)+.05*sin(a*3))
     return (x+d*w*cos(a)*(1-.057*k),-.078-.008*i-.002*k-d*.002,pz+d*(.083+.038*k)*sin(a)+.012*sin(2*a)*y)
    grid(61,9,pt,lambda u,v:mix(tint(col,1.021),('e8d49d' if k else 'f4daaa'),unit((v-.306)*1.44)**2),kind='wax')
 part('展开缸','玻璃缸上方封闭，有助于减少展开剂蒸发。液面须低于基线，样品不会直接浸入底部溶液。',(1.73,-.453,-1.413),n,'0a7282','ice')
 box((0,0,.135),(3.862,1.33,3.847),'a7d9ec',.052,rounds=5)
 box((0,0,-1.529),(3.771,1.275,.416),'58bbd6',.048,rounds=4,kind='resin')
 box((0,-.657,-1.322),(3.723,.026,.016),'51acc5',.008,kind='porcelain')
 for x in [-1,1]:
  for y in [-1,1]:
   bar((x*1.914,y*.643,-1.722),(x*1.914,y*.643,2.074),.013,rim,9,'pearl')
   if x==1:bar((x*1.898,y*.646,-1.666),(x*1.898,y*.646,2.067),.008,'ffffff',9,'pearl')
 box((0,0,2.051),(3.956,1.471,.123),'254a62',.04,kind='enamel')
 box((0,0,2.111),(3.931,1.442,.037),sil,.014,kind='steel')
 box((0,0,2.139),(3.817,1.345,.047),indigo,.019,kind='enamel')
 for s in [-1,1]:
  cyl((s*1.457,0,2.194),.186,.071,sil,n=31,kind='steel')
  cyl((s*1.457,0,2.241),.144,.079,teal,n=30,kind='enamel')
 plinth(4.281,1.727,-1.814,.231)
 obj.study('纸层析 色谱法 分离 混合物 Rf','当前沿移动 10 cm，某色带中心移动 5 cm 时，它的比移值是多少？','Rf = 组分中心移动距离 ÷ 溶剂前沿移动距离',['0.50','2.00','5.00'],'两段距离都从同一基线量起。这个例子中三个组分在固定相和流动相之间的分配不同，迁移的相对距离也不同。',layers=False,first=2,controls=[slider('front','前沿距离',0,10,8.7,'cm',.1)],steps=['观察横向基线和底部液面，辨认三列对照与一列混合样品。','播放展开过程，观察混合列中的斑点如何分开。','取同一基线，比较各色带中心与前沿走过的距离。'],presets=[['刚点样',dict(front=0,part=1)],['读数',dict(front=10,part=4)]],hint='上下拖动湿润区域控制展开 · 对照左侧刻度读数')
 obj.export()



def sandFilter():
 obj=glasswork('sandFilter','过滤 · 滤纸与滤液','溶液','初中',(.358,.639,1),1.058)
 n=(0,0,0)
 b=-1.892
 part('铁架台','铁圈托住漏斗。支架位置固定，能够看清滤纸、漏斗颈和接收容器的相对位置。',(-1.615,.002,.907),(-.51,.03,0),'244963','steel',minor=True)
 plinth(4.479,2.135,b,.214,x=-.142)
 clampRod(-1.605,0,b+.036,1.574)
 holder(-1.605,0,.878,(-.707,0,.878))
 ring((0,0,.878),.678,.049,'3a5367',64,9,kind='enamel')
 for s in range(3):
  k=s*tau/3
  pipe([(.674*cos(k+j*.047),.674*sin(k+j*.047),.878)for j in range(-3,4)],.061,'344853',10,kind='rubber')
 part('玻璃漏斗','上端是锥形，下端为细管。观察下端的斜切口，它靠近接收烧杯内壁，让滤液沿壁流下。',(-.817,-.52,1.483),(-.16,0,-.04),'1c6689','ice')
 # A 60° cone. Stem bore and oblique end are independent surfaces.
 lathe((0,0,0),[(.087,-.241),(.087,-.179),(.092,-.142),(.111,-.093),(1.144,1.694),(1.161,1.699)],'a1ddf7',81)
 ring((0,0,1.695),1.151,.025,'9fc7d7',80,10,kind='pearl')
 ring((0,0,1.711),1.148,.008,snow,80,7,kind='enamel')
 grid(36,2,lambda u,v:(.087*cos(u*tau),.087*sin(u*tau),lerp(-.593+.083*cos(u*tau),-.22,v)),'a1def5')
 pipe([(.083*cos(tau*i/32),.083*sin(tau*i/32),-.593+.083*cos(tau*i/32))for i in range(32)],.011,rim,8,True,kind='pearl')
 for d in [-.081,.082]:
  bar((d,0,-.593+d),(d,0,-.178),.009,'96c4d5',7,'pearl')
 for a in [.466,2.104,3.327,5.735]:
  brush([(r*cos(a),r*sin(a),-.258+1.701*r)for r in [.119,.369,.7,.903,1.132]],.013,'f6ffff',kind='pearl')
 part('滤纸','滤纸紧贴漏斗内壁，边缘略低于漏斗口。水和已经溶解的物质可以通过孔隙，较大的不溶颗粒会留下。',(-.326,-.908,1.41),(0,0,.516),'795537','wax')
 def paper(u,v):
  a=u*tau;r=.013+.979*v+.005*sin(43*a+.4)*v
  return (r*cos(a),r*sin(a),-.186+1.666*v+.011*sin(15*a)*v)
 grid(113,19,paper,lambda u,v:mix('dac391','fff9db',.38+.129*sin(tau*(u*49-.358*v))+.083*sin(u*817+v*227)+.212*v))
 pipe([paper(j/113,1)for j in range(113)],.012,'fff4d0',7,True,kind='wax')
 for k in range(3):
  a=2.185+.027*k
  bar((0,0,-.17),(.991*cos(a),.991*sin(a),1.471),.009,'c19259',7,'wood')
  pipe([paper(j/113+1/4,1-.011*k)for j in range(56)],.007,'cfaa73',6,kind='wood')
 for j in range(340):
  u=rnd(0,1);v=rnd(.041,.998)
  p=V(paper(u,v))
  bar(p,p+V((.002,.001,.012)),.004,['b88f59','fffbdb'][j%2],4,'print')
 part('玻璃棒','由棒引流，可让液体缓慢到达滤纸。棒的下端靠在三层滤纸的一侧。转动模型，找到滤纸重叠的边。',(.273,.582,1.663),(.804,0,.43),'3b8294','ice')
 # Lower tip touches the three-layer side of the paper.
 a=V((-.226,.423,.709));d=V((.748,.733,2.564))
 bar(a,d,.054,'71c5cd',26)
 for q in (a,d):ball(q,.053,'7acbde',18,10,kind='pearl')
 bar(a-Y*.048,d-Y*.048,.015,'acdcea',8,'pearl')
 bar(a-X*.043,d-X*.043,.009,'f8ffff',8,'pearl')
 part('滤渣','未溶解的砂粒留在滤纸表面。若原混合液含有溶解的盐，这些盐大部分随水透过滤纸。',(.437,.423,.921),(0,.051,.622),'9c5c19','rock')
 for j in range(328):
  r=.726*sqrt(R.random());a=rnd(0,tau)
  v=.008+.032*sqrt(R.random());z=-.118+1.678*r+v*.546
  ball((r*cos(a),r*sin(a),z),(v*1.15,v*.81,v),R.choice(['9f632c','e5b164','b17838','eaa44f','c59b66','86664e']),7,5,rot(rnd(-1,1),a,0))
 part('悬浊液','液面应低于滤纸边缘。观察悬浊液体积变小，区分留在滤纸上的固体和进入接收容器的物质。',(.564,-.168,1.191),(.046,0,.99),'97431a','resin',minor=True)
 lathe((0,0,-.156),[(.001,0),(.81,1.41),(.778,1.415),(.738,1.398),(.11,1.398),(0,1.398)],['a15a31','d78737','fbb65a','bc7231','f6c882','eaaa64'],66)
 for i in range(57):
  z=.184+1.186*rnd(0,1);rad=.511*z*sqrt(R.random());a=rnd(0,tau)
  bead((rad*cos(a),rad*sin(a),z-.156),rnd(.009,.028),'956025','rock')
 part('接收烧杯','漏斗下端贴近烧杯内壁。注意接收容器中心与漏斗轴线的偏移，液滴沿内壁汇入底部。',(.919,-.697,-.788),(.551,0,-.123),'206181','ice',minor=True)
 cradle(.674,0,b+.042,.823)
 jug(.674,0,b+.154,.811,1.444,up=50)
 part('滤液','接收烧杯中留下的是滤液。液体变澄清只能说明较大的悬浮颗粒被除去，不能说明其中没有可溶物。',(.67,-.574,-1.452),(.551,0,-.129),'0b7696','resin')
 fluid(.674,0,b+.221,.773,.533,'249caf','89e6ee')
 ball((-.049,0,-.661),(.035,.037,.083),'2aadc9',18,11,kind='pearl')
 obj.study('粗盐提纯 分离 过滤 悬浊液 滤纸 滤渣 滤液','过滤含有砂粒的食盐水，哪种物质主要留在滤纸上？','混合物 → 不溶性滤渣 ＋ 滤液',['砂粒','溶解的食盐','水分子'],'滤纸能截留大于孔隙的不溶颗粒。食盐以水合离子形式留在滤液中，过滤不等于把全部溶质都除去。',first=2,controls=[slider('passage','过滤进度',0,100,54,'%')],layerName='拆开观察',presets=[['刚开始过滤',dict(passage=0,part=5)],['对照滤渣和滤液',dict(passage=100,part=7)]],steps=['先从侧面观察三处边缘和液面的位置。','播放过滤，让液面从滤纸上方向接收烧杯转移。','拆开漏斗和滤纸，分辨滤渣和滤液中各有什么。'])
 obj.export()



def phaseTap():
 obj=glasswork('phaseTap','分液漏斗 · 两种液体的分层','溶液','高中',(.394,.309,1),1.097)
 n=(0,0,0);x=.239
 part('分液漏斗','中间宽，两端窄。观察两种互不相溶的液体静置后的分层。下方活塞可控制较重一层的流出。',(x-.644,-.478,1.363),n,'245575','ice')
 pt=V((x,0,0))
 # Smooth bore integral used by structures.js to preserve the two volumes.
 points=[(.142,.083),(.204,.113),(.547,.356),(.832,.589),(1.087,.758),(1.327,.815),(1.491,.817),(1.697,.786),(1.914,.681),(2.07,.543),(2.168,.416),(2.225,.269),(2.267,.159),(2.533,.162)]
 curvePoints=[]
 for i,((z,r),(z2,r2)) in enumerate(zip(points,points[1:])):
  vz0,vr0=points[max(0,i-1)];vz3,vr3=points[min(len(points)-1,i+2)]
  for j in range(5):
   u=j*.2
   k=r*(1-3*u*u+2*u**3)+r2*(3*u*u-2*u**3)+(z2-z)*((r2-vr0)/(z2-vz0)*u*(1-u)**2+(vr3-r)/(vz3-z)*u*u*(u-1))
   curvePoints.append((k,lerp(z,z2,u)))
 curvePoints.append((.162,2.533))
 lathe(pt,curvePoints,'78c8ea',79)
 for a in [-.409,1.379,3.953,5.311]:
  brush([pt+V((r*cos(a),r*sin(a),z)) for r,z in curvePoints[2:-3]],.01,'dfedf6',7,'pearl')
 ring(pt+Z*2.531,.174,.029,rim,37,9,kind='pearl')
 cyl(pt+Z*2.366,.155,.195,'d8efec',n=39,b=.024,kind='pearl')
 cyl(pt+Z*2.551,.128,.134,'e8f7f8',n=32,b=.013,kind='porcelain')
 box(pt+Z*2.683,(.431,.175,.136),'2a7487',.042,rounds=4,kind='enamel')
 for j in [-1,1]:ring(pt+Z*(2.403+j*.083),.168,.022,rim,37,7,kind='pearl')
 # Outer liquid footprint. JS positions the same ring samples at equal height steps.
 for i in [0,1]:
  part(*[('上层油相','本例油相密度较小，停留在水层上方。随着下层液体流出，油相整体下移，体积不变。'),('下层水相','本例水相的密度较大，先从底部流出。观察分界面向下移动，颜色仅用于区分两层。')][i],(x+(-.431 if i==0 else .397),-.436,[1.694,.811][i]),n,['b9650a','055f99'][i],'resin')
  z0,z1=[(1.233,1.942),(.142,1.233)][i]
  color,glow=[('e77f0e','ffc044'),('078cae','35cfdf')][i]
  # Unit radius storage avoids geometry mismatch at a nearly empty meniscus.
  def rad(z):return float(np.interp(z,[b for _,b in curvePoints],[a for a,_ in curvePoints]))-.032
  rz=[(0,z0)]+[(rad(z),z)for z in np.linspace(z0,z1,43)]+[(0,z1)]
  lathe(pt,rz,lambda u,v:mix(color,glow,v**.694),64)
  ring((x,0,z1),rad(z1),.012,glow,57,7,kind='porcelain')
 part('活塞','点击蓝色旋钮切换流出和暂停。通过透明侧面可以观察两液相界面。模型在水相流尽时自动停止。',(x,-.379,.04),n,'165274','enamel')
 cyl(pt+Z*.033,.144,.832,sil,-Y,31,b=.021,kind='steel')
 for s in [-1,1]:
  cyl(pt+Z*.033+s*Y*.363,.166,.101,'ecf0e8',Y,30,b=.023,kind='porcelain')
  ring(pt+Z*.033+s*Y*.41,.136,.015,sil,24,8,Y,kind='steel')
 cyl(pt+Z*.033-Y*.456,.104,.104,sea,-Y,31,b=.018)
 box(pt+Z*.033-Y*.527,(.551,.083,.145),'17647c',.039,rounds=5)
 box(pt+Z*.033-Y*.57,(.431,.017,.021),snow,.007)
 screw(pt+Z*.033-Y*.591,.527,-Y)
 cyl(pt+Z*.033+Y*.493,.107,.084,'d2763b',Y,32,b=.01,kind='gold')
 lathe(pt,[(.037,-.698),(.059,-.644),(.059,-.129),(.073,-.11)],'80d1d5',34,kind='ice')
 ring(pt-Z*.687,.041,.008,rim,20,7,kind='pearl')
 bar(pt+X*.046-Z*.673,pt+X*.046-Z*.102,.009,rim,8,'pearl')
 part('接收容器','接收的是下层的水相。对照漏斗内外的蓝色体积，观察分液前后两相总量的变化。',(x+.412,-.446,-1.604),n,'147f85','ice')
 jug(x,0,-1.908,.719,1.128,side=1,up=0)
 cradle(x,0,-2.023,.719)
 part('流出的水相','下层液体先通过活塞，再顺着漏斗管进入下方容器。上层油相仍留在漏斗内。',(x,-.277,-1.56),n,'0682a9','resin',minor=True)
 fluid(x,0,-1.857,.683,.712,'148ba8','40cad6')
 ball((x,0,-.73),(.032,.032,.079),'24b7c9',16,10,kind='pearl')
 bar((x,0,.182),(x,0,-.664),.028,'1898bf',14,'enamel')
 part('铁圈与支架','铁圈与漏斗锥形的下半段接触，支架留出放置接收容器的空间。',(-1.112,.174,.87),n,'355377','enamel',minor=True)
 plinth(3.654,2.329,-2.068,.212)
 clampRod(-1.112,.174,-2.027,2.063)
 holder(-1.112,.174,.872,(-.361,.174,.872))
 ring((x,0,.872),.641,.036,'213b52',62,9,kind='enamel')
 for a in range(3):
  q=a*tau/3
  pipe([pt+V((.64*cos(q+j*.064),.64*sin(q+j*.064),.872))for j in range(-3,4)],.044,'213749',10,kind='rubber')
 obj.study('分液 萃取 密度 油水 混合物 液液分离','本例下层水相先流出，直接原因是什么？','油、水不互溶　　 本例 ρ油 < ρ水',['水相比油相密度大且出口在底部','水相比油相沸点高','油相不受重力作用'],'能静置分层是分液的前提。本例密度较大的水相位于下层，底部出口先接触水相。不能把所有有机相都当成上层。',layers=False,first=2,controls=[slider('drained','水相流出比例',0,100,28,'%')],profile=[[round(k-.032,6),round(z,6)]for k,z in curvePoints],steps=['看清油水两层的边界，判断哪一层离底部出口近。','点按活塞或上下拖水层，观察两液面的下降速度。','水相流尽后，比较上层油相的高度与体积。'],presets=[['静置分层',dict(drained=0,part=1)],['分液完成',dict(drained=100,part=4)]],hint='点蓝色活塞开始或暂停 · 拖动水层改变进度')
 obj.export()



def lightPath():
 obj=glasswork('lightPath','丁达尔效应 · 光路从哪里看','溶液','高中',(.309,.411,1),1.089)
 n=(0,0,0)
 z=-1.052
 part('入射光','两束同样的单色光从后方射入。沿着光路观察前方的白色屏，再从侧面观察液体，区分透射光与散射光。',(-1.28,.904,.37),n,'185c81','steel')
 plinth(5.698,3.936,z,.228)
 for x in [-1.281,1.281]:
  for j,a in enumerate([-1,1]):
   box((x+.927*a,.144,z+.061),(.033,3.358,.039),'63778b',.006,kind='steel')
   for k in range(8):
    box((x+.929*a,.684-.198*k,z+.082),(.067 if k%2==0 else .041,.013,.011),ink,.002,kind='print')
  box((x,1.457,-.909),(1.516,.689,.185),indigo,.033,kind='enamel')
  for s in [-1,1]:
   screw((x+.623*s,1.43,-.811),.716)
   cyl((x+.378*s,1.567,-.425),.048,.763,sil,n=18)
  box((x,1.497,.283),(.971,.821,1.27),indigo,.093,rounds=4,kind='enamel')
  for i in range(11):
   box((x-.356+i*.071,1.466,.921),(.038,.452,.023),'425a71',.009,kind='enamel')
  for i,(k,r,h,c)in enumerate([(1.12,.377,.181,sil),(1.042,.329,.169,ink),(.95,.267,.144,sil2),(.909,.221,.122,indigo),(.852,.171,.058,teal)]):
   cyl((x,k,.382),r,h,c,-Y,30,b=.019,kind='steel' if i%2==0 else 'enamel')
  for v in [-1,1]:
   for u in [-1,1]:screw((x+v*.375,1.078,.315+u*.453),.43,-Y)
 part('真溶液','左杯代表真溶液。在本演示条件下，侧面看不到明显光柱，但屏上仍能看见透射光斑。',(-1.143,-.531,-.052),n,'1a6995','ice')
 for i,x in enumerate([-1.281,1.281]):
  if i:part('胶体','右杯含有能明显散射可见光的分散质微粒。即使液体看起来比较澄清，也可能观察到光路。',(1.517,-.499,-.122),n,'116875','ice')
  cradle(x,0,z+.048,.824)
  jug(x,0,z+.161,.796,2.206,div=0,side=-1 if x<0 else 1)
  fluid(x,0,z+.231,.766,1.651,['83d2de','7ba6ad'][i],['b3e3e5','bedad9'][i])
  for j in range(2):ring((x,0,z+.293+j*1.598),.792,.012,rim,46,7,kind='pearl')
  # Transparent windows interrupted only in the lower band.
  for j in range(11):
   u=-pi/2-.25+.05*j
   bar((x+.798*cos(u),.798*sin(u),-.716),(x+.798*cos(u),.798*sin(u),-.669+(.068 if j%5==0 else 0)),.006,'1d5362',7,'print')
  stamp((x,-.805,-.437),'0'+str(i+1),.167,'185475',0,'print')
 part('散射光路','胶体颗粒把一部分光散射到侧方，光束经过的路径因此变得可见。金点是散射示意，尺寸与数量均放大。',(1.281,.078,.382),n,'ae5310','gold')
 lathe((1.281,0,.382),[(0,-.759),(.034,-.759),(.079,.759),(0,.759)],'fff9b6',24,-Y)
 lathe((1.281,0,.382),[(.091,-.749),(.188,.744)],'ff7d06',24,-Y,'ice')
 for j in range(207):
  y=rnd(-.742,.736)
  r=rnd(.034,.137);k=rnd(0,tau)
  bead((1.281+r*cos(k),y,.382+.746*r*sin(k)),rnd(.003,.021),R.choice(['ffea9d','ffb241','fff6cc']),'porcelain')
 for j in range(7):
  u=tau*j/7
  v=V((cos(u),0,sin(u)));a=V((1.281,rnd(-.401,.493),.382))
  tinyArrow(a+.117*v,a+v*rnd(.323,.414),.012,'ffa62a','wax')
 part('接收屏','开灯后，两块屏上都可以出现光斑。比较同样入射条件下液体内部的光路，判断哪杯出现了明显散射。',(-1.65,-1.482,.126),n,'314f76','enamel')
 for i,x in enumerate([-1.281,1.281]):
  # Offset small target to distinguish on-axis light from side-scattered path.
  box((x,-1.363,-.948),(1.159,.642,.129),indigo,.042)
  for s in [-1,1]:
   screw((x+s*.45,-1.423,-.873),.551)
   cyl((x+s*.245,-1.365,-.457),.041,.881,sil,n=17,kind='steel')
  box((x,-1.381,.378),(.936,.117,.916),indigo,.052,rounds=6)
  box((x,-1.445,.378),(.864,.043,.841),snow,.019,kind='porcelain')
  box((x,-1.312,.378),(.864,.025,.841),snow,.01,kind='porcelain')
  for ringr in [.167,.29,.366]:ring((x,-1.472,.38),ringr,.007,'7697a1',38,7,-Y,kind='print')
  for s in [-1,1]:
   bar((x+s*.156,-1.473,.381),(x+s*.356,-1.473,.381),.007,'7898aa',7,'print')
   bar((x,-1.473,.38+s*.156),(x,-1.473,.38+s*.356),.007,'7898aa',7,'print')
  for y in [-1.481,-1.281]:
   lathe((x,y,.382),[(0,0),(.05,.014),(.114 if i else .137,.002)],['fffef1','ffc151','ff8714'],34,-Y,kind='gold')
  cyl((x,.823,.382),.116,.064,'ffd14a',Y,29,kind='gold')
 part('光源开关','点击开关，比较开启和关闭光源时的侧向光路。两侧仍保留相同的环境照明。',(0,-1.669,-.851),n,'ad4223','enamel',minor=True)
 box((0,-1.516,-.926),(.544,.592,.206),indigo,.041)
 cyl((0,-1.497,-.817),.201,.079,sil,n=31,kind='steel')
 cyl((0,-1.497,-.737),.147,.099,ruby,n=31,b=.026,kind='rubber')
 ring((0,-1.497,-.684),.086,.012,snow,21,6,kind='rubber')
 bar((0,-1.498,-.681),(0,-1.379,-.681),.018,snow,7,'rubber')
 # More side-on view exposes beam through the glass.
 obj.study('胶体 分散系 光束 散射 丁达尔现象 透射','两块屏上都有光斑，哪一项能说明右杯出现了明显的丁达尔效应？','侧向观察　胶体微粒散射可见光',['从侧面看见一条发亮的光路','正面看见接收屏发亮','光可以穿过烧杯'],'在本模型的光照条件下，右杯内可见的光路来自侧向散射。屏上的光斑说明有光透过，并不能单独区分胶体和真溶液。',layers=False,first=3,controls=[select('lit','光源',['关闭','开启'],1),slider('light','相对亮度',15,100,93,'%')],steps=['关灯，对照两个玻璃杯。','打开光源，先从正面看两块屏。','拖动装置到侧面，比较两杯中可见的光路。'],presets=[['光源关闭',dict(lit=0,part=1)],['对比接收屏',dict(lit=1,part=4)]])
 obj.info['view']=(.929,.636,1)
 obj.export()



def buckminster():
 obj=glasswork('buckminster','富勒烯 C₆₀ · 笼形碳骨架','微观','高中',(.129,.268,1),1.044)
 g=(1+sqrt(5))/2
 ico=[]
 for a in [-1,1]:
  for b in [-1,1]:
   for j in range(3):
    xyz=[0,a,g*b]
    ico.append(V(xyz[j:]+xyz[:j]))
 edges=[(i,j) for i,a in enumerate(ico) for j,b in enumerate(ico) if abs((a-b).length-2)<.001]
 coords={e:(2*ico[e[0]]+ico[e[1]])*.386 for e in edges}
 hexes=[]
 for i,j in edges:
  if i>j:continue
  for k in range(j+1,12):
   if (k,i) in edges and (k,j)in edges:
    hexes.append([(i,j),(j,i),(j,k),(k,j),(k,i),(i,k)])
 pents=[]
 for i,p in enumerate(ico):
  mat=align(p).transposed()
  def az(e):
   d=mat@coords[e];return atan2(d.y,d.x)
  pents.append(sorted([e for e in edges if e[0]==i],key=az))
 mid=lambda l:sum([coords[e]for e in l],V())/len(l)
 assert len(coords)==60 and len(hexes)==20 and len(pents)==12
 # Frontmost pentagon and neighbouring hexagon point in different directions.
 front=sorted(pents,key=lambda l:mid(l).dot(V((.181,-1,.57))))[-1]
 face=sorted([f for f in hexes if len(set(f)&set(front))==2],key=lambda f:mid(f).dot(V((.755,-1,-.097))))[-1]
 a=mid(front).normalized();b=mid(face).normalized()
 n=(0,0,0)
 part('碳原子','每个顶点是一个碳原子。一个碳原子连接三个邻近碳原子，属于一个五边形面和两个六边形面。',coords[max(front,key=lambda x:coords[x].z)],n,'0f5d80','porcelain')
 for e,q in coords.items():
  col='164f68' if e in front else '087e86' if e in face else '303f56'
  atom(q,.189,col,22,14)
 part('五、六元环共边','60 条边连接五元环与六元环。在常用的局域成键示意中，这一类边画为单键。',mid([front[-1],front[0]]),n,'1b7086','steel',minor=True)
 for pent in pents:
  for i,t in enumerate(pent):
   p,q=coords[pent[i-1]],coords[t]
   join(p,q,.061,'6d94a0',13,'steel')
   for k in [.29,.71]:ring(p.lerp(q,k),.062,.007,'d8e6ec',13,6,q-p,kind='steel')
 part('六元环之间','共有 30 条边为相邻两个六元环共用。金色短棒强调这一类较短的碳碳键，双棒是局域双键的示意。',mid(face[:2]),n,'a96414','gold')
 for i,j in edges:
  if i>j:continue
  p,q=coords[(i,j)],coords[(j,i)]
  u=(p+q).normalized()*.052
  for t in [-1,1]:join(p+t*u,q+t*u,.036,'e4a347',13,'gold')
 for ix,(label,note,lst,focus,tone)in enumerate([
   ('五元环','沿橙色轮廓数顶点，可以数到 5 个。整个碳笼有 12 个五元环，这些五元环没有共边。',pents,front,'e98021'),
   ('六元环','沿青色轮廓数顶点，可以数到 6 个。20 个六元环和 12 个五元环共同围成闭合笼状结构。',hexes,face,'129290')]):
  unit=mid(focus).normalized();out=V((-.614 if ix==0 else .61,-.266,.42 if ix==0 else -.34))
  part(label,note,mid(focus)+unit*.108,out,['a94e0c','006b71'][ix],'resin')
  for f in lst:
   nor=mid(f).normalized()
   featured=f==focus
   pts=[coords[e]+nor*(.122 if featured else .018)for e in f]
   if (pts[1]-pts[0]).cross(pts[2]-pts[1]).dot(nor)<0:pts.reverse()
   geo(pts,[tuple(range(len(f)))],tone,False,kind='pearl' if featured else 'ice')
   if featured:pipe(pts,.034,tone,11,True,kind='enamel')
 obj.study('碳单质 富勒烯 足球烯 笼状结构 五边形 六边形 多面体','一个 C₆₀ 分子中共有多少条碳碳连接边？','60 × 3 ÷ 2 = 90　　60 − 90 ＋ 32 = 2',['90 条','60 条','180 条'],'每个碳原子连接三个相邻碳原子，每条边会被两个顶点重复计数。笼面是 12 个五边形和 20 个六边形，欧拉关系也成立。',first=3,layers=False,controls=[select('faces','显示面',['仅骨架','各取一面','全部五边形','全部六边形','完整多面体'],1)],presets=[['数五边形',dict(faces=2,part=3)],['看六边形',dict(faces=3,part=4)],['核对欧拉关系',dict(faces=4,part=0)]],steps=['先只看骨架，从一个顶点数出三条边。','选一对相邻的多边形，看一条边属于哪两个面。','显示完整多面体，核对顶点、棱和面的数量。'])
 obj.export()



def leftRight():
 obj=glasswork('leftRight','手性中心 · 镜像与重合','有机','高中',(.178,.519,1),1.049)
 n=(0,0,0)
 # A tetrahedron with two substituents in the yz plane. After reflection across
 # the mirror x=0, translating the two carbons together matches just two bonds.
 names=['手性碳','氢原子 H','氟原子 F','氯原子 Cl','溴原子 Br']
 notes=['溴氯氟甲烷的中心碳原子连接四个不同的原子。金色套环标出碳中心。比较两侧的连接顺序。','白球表示氢。试着固定氢原子和氟原子的方向，再检查其余两个位置。','青色表示氟。在这对镜像的初始方向上，氢和氟所在的方向相同。','绿色球是氯。当两侧碳、氢、氟分别对齐时，左侧氯原子的位置对应右侧的溴。','暗红球表示溴。转动模型只能改变观察角度，不能使镜像分子在不交换原子的条件下完全重合。']
 span=1.829
 s=sqrt(8)/3
 dirs=[V(),Z,V((0,-s,-1/3)),V((s*sqrt(.75),.5*s,-1/3)),V((-s*sqrt(.75),.5*s,-1/3))]
 for i,(label,tone,r,dist)in enumerate(zip(names,[carbon,'edf6ff','29bfc7','61bb3e','b34724'],[.366,.247,.296,.362,.398],[0,1.062,1.215,1.355,1.443])):
  pin=X*(span if i==4 else -span)+dirs[i]*dist
  if i==4:pin.x=2*span-pin.x
  part(label,notes[i],pin,n,['203d5c','526f88','057989','2b741b','9e3e24'][i],'porcelain',minor=i==0)
  for side in [-1,1]:
   obj.variant=0 if side<0 else 1
   loc=X*side*span
   q=dirs[i]*dist;q.x*=-side;q+=loc
   atom(q,r,tone,32,22)
   if i:
    bond(loc,q,.074,'7d8c9e','a3baca')
    ring(loc.lerp(q,.489),.077,.011,tone,16,7,(q-loc),kind='resin')
    if side==1:
     for d in [X,Y,Z]:ring(q,r+(.113 if i>=3 else .037),.018,tint(tone,.887),35,7,d,kind='wax')
   else:
    ring(q,.373,.025,gold,32,7,kind='gold')
 obj.variant=None
 part('镜面','想象在两组模型之间放一面竖直的镜子。右边是左边的镜像。合拢对齐时，右侧原子的外圈代表它原来的轮廓。',(0,-1.307,.844),n,'1a6c83','ice')
 box((0,0,.131),(.026,2.694,3.22),'85deee',.012)
 for s in [-1,1]:
  box((0,1.347*s,.131),(.048,.049,3.291),sil2,.011,kind='steel')
  box((0,0,.131+s*1.616),(.051,2.711,.052),sil,.012,kind='steel')
  for a in [-1,1]:ball((0,1.347*s,.131+a*1.616),.052,'c68a2a',11,7,kind='gold')
  box((0,.961*s,-1.524),(.457,.224,.131),indigo,.037,kind='rubber')
 for i in range(-5,6):
  bar((0,-1.329,.19*i+.131),(0,1.329,.19*i+.131),.0044,'d2f2fc',5,'pearl')
 obj.study('对映异构体 手性碳 卤代烃 空间构型 镜像','什么特征使这个碳原子成为手性中心？','C 与 H、F、Cl、Br 四种不同原子形成四面体构型',['连着四个不同的原子','碳是黑色的','碳原子总能与其镜像重合'],'将两分子的中心碳重合，再对齐两个相同的取代基，另外两个仍然互换位置。这两个分子互为不能重合的镜像。',layers=False,first=3,controls=[slider('merge','叠合进度',0,100,0,'%'),slider('rotate','右侧绕轴转动',0,360,0,'°'),select('mirror','镜面',['移去','放入'],1)],presets=[['对齐 C、H、F',dict(merge=100,mirror=0,part=4)],['转动右侧',dict(merge=18,mirror=0,rotate=90)]],steps=['比较左右两组在镜面两侧的相对位置。','叠合两组，使碳、氢、氟分别对齐。','转动右组，跟踪绿球与红球，尝试让各组同时重合。'],hint='拖动原子合拢模型 · 转动右侧分子检验能否重合')
 obj.export()

def alkenePair():
 obj=glasswork('alkenePair','顺反异构 · 2-丁烯','有机','高中',(.109,.349,1),.979)
 n=(0,0,0)
 # 2-Butene conformers from the local atom library. The carbon double bonds are
 # aligned to x; carbons 0,1,2 define the xz plane in both specimens.
 species=json.loads((HERE.parent/'physical/species.json').read_text())
 records=[]
 for index,key in enumerate(['cis','trans']):
  m=species[key]
  q=[V(v[1:])for v in m['atoms']]
  center=(q[1]+q[2])*.5
  u=(q[2]-q[1]).normalized()
  v=(q[0]-q[1]).cross(u).normalized()
  w=u.cross(v)
  axes=M([u,v,w])
  coords=[axes@(a-center)*.734 for a in q]
  records.append((m,coords))
 for ix,(m,q) in enumerate(records):
  o=V((3.986*(ix-.5),0,0))
  for i,(word,note)in enumerate([
   (['顺式 · 甲基同侧','反式 · 甲基异侧'][ix],['左边两个甲基位于双键的同一侧。观察甲基连接的碳原子，甲基上的氢不必都在双键平面内。','右边两个甲基分别位于双键两侧。比较两端甲基所在的方向，分子式与顺式相同。'][ix]),
   ('C＝C 双键',['两个碳之间的双棒代表双键，不能把其中一端像单键那样自由转动。','反式也有相同的双键和相同的原子连接次序，但取代基的空间位置不同。'][ix]),
   ('双键上的氢','两个双键碳各连着一个氢和一个甲基。若同一双键碳上有两个相同基团，就没有这组顺反异构。')]):
   part(word,note,o+[q[0 if ix==0 else 3],V(),q[7]][i],n,['14726f' if ix==0 else 'b5561f','164e7f','485d7c'][i],'porcelain',minor=i==2)
   for j,(el,*raw)in enumerate(m['atoms']):
    if j in [[0,3,4,5,6,9,10,11],[1,2],[7,8]][i]:
     atom(o+q[j],.257 if el=='C' else .159,'f2f6f4' if el=='H' else carbon if i==1 else ['0c818b','c76724'][ix],26,17)
   for a,b,k in m['bonds']:
    if k==2:
     if i==1:
      for d in [-1,1]:join(o+q[a]+Z*.091*d,o+q[b]+Z*.091*d,.052,'47738d',14,'steel')
    elif i==(2 if b in [7,8]else 0):
     bond(o+q[a],o+q[b],.061)
 part('双键参考平面','双键碳和各自直接连接的原子近似共面。半透明平面只用于显示相对位置，沿双键方向看更加清楚。',(-.902,0,-.962),n,'197a8c','ice',minor=True)
 for i in [-1,1]:
  pt=X*1.993*i
  box(pt,(3.201,.025,2.458),['fdd09b','84dacc'][int(i<0)],.009)
  for s in [-1,1]:
   dashed(pt+X*.459*s,pt+X*1.592*s,6,.01,indigo)
   bar(pt+Z*s*1.231-X*1.611,pt+Z*s*1.231+1.611*X,.011,teal if i<0 else 'e58c37',7,'pearl')
 obj.study('烯烃 顺反异构 双键 立体异构 2-丁烯','哪个模型中的两个甲基位于碳碳双键同一侧？','CH₃—CH＝CH—CH₃　　C₄H₈',['左侧的顺式','右侧的反式','两者都在同一侧'],'两个分子只在双键两端取代基的相对位置上不同。双键限制绕键轴自由转动，因此可形成顺反异构体。',first=0,layers=False,controls=[select('flat','参考平面',['隐藏','显示'],1),slider('elev','整体绕双键轴',-90,90,0,'°')],presets=[['沿平面观察',dict(elev=-28,part=6)],['只看球棍模型',dict(flat=0,part=3)]],steps=['沿水平方向找到两条碳碳双键。','对照两边颜色强调的甲基，比较它们在双键两侧的位置。','转动两分子，验证相对位置并未改变。'])
 obj.export()



def iceHex():
 obj=glasswork('iceHex','冰晶 · 水分子的氢键网络','微观','高中',(.311,.868,1),1.06)
 # Two puckered six-membered rings of ideal hexagonal ice, with four O neighbours
 # for every oxygen in the central rings. Ice rules are satisfied inside the cut.
 rad=sqrt(8)/3
 pos={};adj={};edges=[];n=(0,0,0)
 def site(k,p):
  pos[k]=p;adj[k]=[]
 def link(a,b):
  assert abs((pos[a]-pos[b]).length-1)<.003
  edges.append((a,b))
  adj[a].append((pos[b]-pos[a],True));adj[b].append((pos[a]-pos[b],False))
 for layer in (0,1):
  sign=1-2*layer
  for j in range(6):
   a=pi*j/3;w=sign*(-1)**j
   d=V((rad*cos(a),rad*sin(a),0))
   p=d+Z*(sign*2/3+w/6)
   site((layer,j),p)
   site((layer,j+6),p+d-Z*w/3)
   if not j%2:site((layer,j+12),p+Z*w)
 for layer in (0,1):
  for j in range(6):
   i=(layer,j)
   link(i,(layer,(j+1)%6))
   w=(1-2*layer)*(-1)**j
   if w==1:link((layer,j+6),i)
   else:link(i,(layer,j+6))
   if not j%2:
    if layer:link((layer,j+12),i)
    else:link(i,(layer,j+12))
   if not layer and j%2:link((1,j),i)
 for k,x in adj.items():
  if k[1]<6:
   assert len(x)==4 and sum(j for v,j in x)==2
   assert all(abs(a.dot(b)+1/3)<.006 for i,(b,_) in enumerate(x) for a,xtra in x[:i])
 def water(node):
  a=pos[node];l=adj[node];don=[d for d,t in l if t]
  if len(l)==1:
   d,t=l[0];u=align(d)@X;v=d.cross(u)
   for j in range(2-int(t)):
    z=.432+j*tau/3
    don.append(-d/3+(u*cos(z)+v*sin(z))*rad)
  atom(a,.164,'df412c',20,13)
  for d in don:
   end=a+d*.353
   join(a,end,.051,'91a8b8',12,'steel')
   atom(end,.092,'e8f6ff',15,11)
 def links(view):
  for a,b in edges:
   if not view(a,b):continue
   p=pos[a];q=pos[b];d=q-p
   dashed(p+.447*d,q-.164*d,4,.022,'f0a421')
 part('上层六元环','氧原子环不在同一平面上，六个水分子近似呈椅式排列。红球是氧，白球是氢。',pos[0,3],(0,0,.509),'b54425','porcelain')
 for j in range(6):water((0,j))
 part('下层六元环','转到侧面，可以看到下层环与上层环的起伏方向不同。两环之间也由氢键连接。',pos[1,5],(0,0,-.509),'8c3630','porcelain')
 for j in range(6):water((1,j))
 part('分子间氢键','金色虚线表示氢键，联系一个分子的氢与邻近分子的氧。单个水分子内灰色短棒表示共价键。',(pos[0,4]+pos[0,5])*.5,(0,0,.509),'a25b0f','gold')
 links(lambda a,b:max(a[1],b[1])<6 and a[0]==b[0]==0)
 part('层间氢键','相邻环之间的虚线说明氢键还沿着上下方向延伸。在晶体内部，每个水分子可与四个邻居形成氢键。',pos[1,3]+Z*.563,n,'036a77','gold',minor=True)
 links(lambda a,b:max(a[1],b[1])<6 and a[0]!=b[0])
 part('邻近水分子','补上外围分子后，选中六元环上一颗氧，数一数与它通过氢键相连的近邻。边缘仅展示晶体的一部分。',pos[0,6],n,'2069ae','porcelain')
 for k in pos:
  if k[1]>=6:water(k)
 links(lambda a,b:max(a[1],b[1])>=6)
 part('开放空间','青色轮廓强调六元环中的空隙。常压冰的这种开放结构使冰的密度小于接近熔点的液态水。',(0,0,.721),n,'046981','ice')
 cyl((0,0,0),.506,1.901,'2bd7cb',n=45,b=.032)
 for s in [-1,1]:
  ring((0,0,s*.93),.506,.023,teal,36,7,kind='pearl')
  for k in range(3):
   a=tau*k/3
   dashed((.505*cos(a),.505*sin(a),0),(.505*cos(a),.505*sin(a),s*.89),5,.011,'25c6bd')
 part('下层环内氢键','转动模型，沿六元环逐一追踪相邻水分子，比较环内与环间的氢键。',(pos[1,4]+pos[1,5])*.5,(0,0,-.509),'985213','gold',minor=True)
 links(lambda a,b:max(a[1],b[1])<6 and a[0]==b[0]==1)
 obj.study('氢键 水分子 分子晶体 六方冰 空隙 密度','常压下，接近熔点的冰为什么能浮在液态水上？','开放的氢键网络 → 相同质量占据更大体积 → 密度较小',['氢键形成较疏松的晶体结构','结冰使水分子质量减小','水分子的共价键全部断裂'],'冰中的水分子在氢键作用下形成较为开放的结构。融化后这种有序结构部分破坏，分子间平均排列更紧密。模型采用理想四面体方向，键长和角度有所简化。',layers=False,first=2,controls=[select('extent','晶体范围',['单环','上下双环','近邻网络'],2),select('hollow','空隙轮廓',['隐藏','显示'])],presets=[['观察六元环',dict(extent=0,part=0)],['对照上下两层',dict(extent=1,part=3)],['找出空隙',dict(extent=1,hollow=1,part=5)]],steps=['先看单环，辨别分子内的共价键和分子间的氢键。','逐渐补全上下层，数中心区域一个水分子的近邻。','显示空隙轮廓，再从上方沿通道观察。'])
 obj.export()



def atomicOrbitals():
 obj=glasswork('atomicOrbitals','原子轨道 · 形状与取向','微观','高中',(.503,.499,1),1.018)
 n=(0,0,0)
 part('原子核','原点是原子核所在位置，大小经过放大。外面的曲面来自轨道角向函数，不表示电子沿曲面绕核运动。',n,n,'774419','gold')
 atom(n,.117,'ffbd38',29,20)
 part('直角坐标轴','以相互垂直的 x、y、z 三个方向比较轨道的空间取向。红、绿、蓝分别表示三根坐标轴。',(0,0,1.924),n,'254874','steel')
 for k,(d,tone)in enumerate([(X,'c14837'),(Y,'238349'),(Z,'315aac')]):
  tinyArrow(-d*2.231,d*2.279,.023,tone,'enamel')
  for s in [-1,1]:
   for u in range(1,5):
    cyl(d*s*.509*u,.044,.015,tone,d,n=13,b=.003,kind='steel')
  m=d*2.414
  if k==0:
   for t in [-1,1]:bar(m-X*.096-Z*.086*t,m+X*.096+Z*.086*t,.016,tone,9,'print')
  elif k==1:
   for t in [-1,1]:bar(m,m+X*.091*t+Z*.117,.018,tone,9,'print')
   bar(m-X*.049-Z*.13,m,.017,tone,9,'print')
  else:pipe([m+V(v)for v in [(-.092,0,.081),(.092,0,.081),(-.092,0,-.081),(.092,0,-.081)]],.016,tone,8,kind='print')
 part('正相位','蓝色表示所选角向函数取正号的部分。轨道的整体符号可以同时翻转，颜色不是正负电荷。',(.6,.12,.15),n,'1461a2','resin')
 part('负相位','橙色表示函数取负号的部分。蓝、橙两部分属于同一条轨道，并非两个电子。',(-.6,.12,.15),n,'a14d11','resin')
 part('角节点','半透明区域示意角向函数为零的位置。p 轨道有一个节面，d 轨道有两个角节点，d z² 对应两个圆锥面。',(.64,0,.526),n,'168c8d','ice',minor=True)
 specs=[('1s',0,Z,None),('2p(x)',1,X,None),('2p(y)',1,Y,None),('2p(z)',1,Z,None),('3d(xy)',2,X,Y),('3d(xz)',2,X,Z),('3d(yz)',2,Y,Z),('3d(x²−y²)',3,X,Y),('3d(z²)',4,Z,None)]
 variants=[]
 def leaf(d,tone,length,order):
  ax=align(d)
  if order==1:
   ball(d*.899,(.736,.736,.921),lambda u,v:mix(tint(tone,.823),tone,.1+.79*sin(pi*.5*v)),38,23,ax)
  else:
   # A schematic polar lobe tapers toward a nodal direction.
   def pt(u,v):
    a=pi/4*(1-v);r=length*max(.001,cos(a*2))**.7
    return ax@V((sin(a)*r*cos(u*tau),sin(a)*r*sin(u*tau),cos(a)*r))
   grid(35,19,pt,lambda u,v:mix(tint(tone,.884),tone,v))
 def plane(q):
  mat=align(q);box(n,(3.556,3.556,.013),'91d9cf',.005,mat,kind='ice')
  pipe([mat@V(v)for v in product([-1.778,1.778],[0],[0])],.008,teal,7,kind='pearl')
  pipe([mat@V((x*1.778,y*1.778,0))for x,y in [(-1,-1),(-1,1),(1,1),(1,-1)]],.013,teal,8,True,kind='pearl')
  return mat@V((1.329,1.242,0))
 for i,(name,mode,d,e)in enumerate(specs):
  obj.variant=i
  a='1776ce';b='ed6a25';u=v=w=V()
  if mode==0:
   piece(2,'resin');ball(n,1.369,a,54,34);u=V((.433,-1.091,.574))
  if mode in [1,2,3,4]:
   u=d;v=-d
   if mode==1:
    for l,t,s in [(u,a,2),(v,b,3)]:piece(s,'resin');leaf(l,t,1.817,1)
    piece(4,'ice');w=plane(d)
   if mode in [2,3]:
    u,v=((d+e).normalized(),(d-e).normalized())if mode==2 else (d,e)
    for l,t,s in [(u,a,2),(v,b,3)]:
     piece(s,'resin')
     for sign in [1,-1]:leaf(l*sign,t,1.826,2)
    piece(4,'ice')
    w=plane((v+u).normalized());plane((v-u).normalized())
    if i==4:u=-u
    if i==7:v=-v
   if mode==4:
    v=V((.411,-.855,0))
    piece(2,'resin')
    for sign in [-1,1]:
     limit=acos(1/sqrt(3))
     def sample(q,s):
      k=limit*(1-s);r=1.831*max(.0001,(3*cos(k)**2-1)/2)**.734
      return (r*sin(k)*cos(q*tau),r*sin(k)*sin(q*tau),sign*r*cos(k))
     grid(43,19,sample,a,flip=sign<0)
    piece(3,'resin')
    ring((0,0,0),.791,.296,b,57,21)
    piece(4,'ice')
    for sign in [-1,1]:
     lathe((0,0,0),[(.003,0),(1.831,1.831/sqrt(2))],'98ddd1',49,Z*sign)
     ring((0,0,1.831/sqrt(2)*sign),1.831,.014,'248e89',52,7,kind='pearl')
    w=V((1.621,0,1.621/sqrt(2)))
  variants.append(dict(name=name,level=[1,3,5,5,5][mode],nodes=min(mode,2),pins=[THREE(p)for p in [n,Z*1.919,u,v,w]]))
 obj.study('电子云 原子轨道 s p d 取向 节面 相位','同一 p 能级共有几个独立的原子轨道？','s　1 个轨道　　p　3 个轨道　　d　5 个轨道',['3 个','2 个','6 个'],'三个 p 轨道的空间取向不同，每个轨道最多容纳两个自旋相反的电子。曲面只示意形状、方向与相位，没有按概率密度或实际尺寸绘制。',layers=False,first=2,controls=[select('orb','轨道取向',[k[0]for k in specs],4),select('node','显示角节点',['关','开']),select('axes','坐标轴',['隐藏','显示'],1)],presets=[['球形 s 轨道',dict(orb=0)],['沿 z 轴的 p 轨道',dict(orb=3,node=1)],['带环形区的 d 轨道',dict(orb=8,part=3)]],variants=variants,steps=['从球形 s 轨道开始，转动模型，观察外形。','依次切换三个 p 轨道，比较相对坐标轴的取向。','显示角节点并切换五个 d 轨道，区分相位与电荷。'])
 obj.export()



def cubicCell():
 obj=glasswork('cubicCell','立方晶胞 · 切分与均摊','微观','高中',(.606,.546,1),1.021)
 L=1.125;n=(0,0,0)
 centers=[L*V(x)for x in product([-1,1],repeat=3)]
 sides=[L*d for d in (X,Y,Z,-X,-Y,-Z)]
 part('晶胞边界','这个细框给出一个立方晶胞的边界。切到单胞剖切，只显示球体落在立方体内部的片段。',(-L,-L,-.221),n,'185271','steel')
 chamber(L,'294976')
 part('角上的原子','8 个顶点各有 1 个原子。一个顶点由 8 个晶胞共用，8 个顶点合计分摊 1 个原子。',(L,-L,L),n,'a75a16','porcelain')
 part('体心原子','体心位置只有体心立方保留一个完整球。位于晶胞内部的原子完全由这一个晶胞占有。',n,n,'1d5895','porcelain')
 part('面心原子','面心立方的每一个面上都有一个原子。每个面由两个晶胞共用，6 个面心一共分摊 3 个。',(0,-L,0),n,'026d74','porcelain')
 def corner(p,rad,c):
  d=V([-copysign(1,a)for a in p])
  def vertex(u,v):
   a=u*pi/2;b=v*pi/2
   return p+V((d.x*rad*cos(a)*cos(b),d.y*rad*sin(a)*cos(b),d.z*rad*sin(b)))
  grid(17,16,vertex,c,loop=False,flip=d.x*d.y*d.z<0)
  for f in [lambda t:vertex(t,0),lambda t:vertex(0,t),lambda t:vertex(1,t)]:
   pts=[p]+[f(i/18)for i in range(19)]
   normal=(pts[1]-p).cross(pts[-1]-p)
   geo(pts,[tuple(range(len(pts)))],mix(c,'ffe1a8',.39),False,normal.dot(d)>0,kind='enamel')
   pipe(pts,.012,'966035',6,True,kind='gold')
 def half(p,r,c):
  mat=align(-p)
  def vertex(u,v):
   a=tau*u;b=.5*pi*v
   return p+mat@V((r*cos(a)*cos(b),r*sin(a)*cos(b),r*sin(b)))
  grid(35,11,vertex,c)
  pts=[vertex(j/35,0)for j in range(35)]
  geo(pts,[tuple(reversed(range(35)))],mix(c,'91e5c9',.408),False,kind='enamel')
  pipe(pts,.018,'168889',7,True,kind='gold')
 # Full balls (scaled in JS) and cut sectors (different radii per cell).
 piece(1,'porcelain');obj.variant=0
 for p in centers:atom(p,.411,'d78538',22,15)
 piece(2,'porcelain');atom(n,.411,'2863b8',34,21)
 piece(3,'porcelain')
 for p in sides:atom(p,.411,'0d9295',23,16)
 for j,rad in enumerate([L,L*sqrt(3)/2,L/sqrt(2)]):
  obj.variant=j+1
  piece(1,'porcelain')
  for p in centers:corner(p,rad,'d78228')
  if j==1:
   piece(2,'porcelain')
   atom(n,rad,'2368b4',32,22)
  if j==2:
   piece(3,'porcelain')
   for p in sides:half(p,rad,'0c9094')
 obj.variant=None
 obj.study('立方晶胞 原子计数 顶点 体心 面心 空间利用率 铜 铁 均摊','面心立方晶胞按均摊法折算，总共含几个原子？','顶点 × ⅛　＋　面心 × ½　＋　体心 × 1',['4 个','6 个','14 个'],'面心立方有 8 个顶点原子和 6 个面心原子，按照共享关系折算为 8 × ⅛ ＋ 6 × ½ ＝ 4。色彩只区分位置，球体均代表同种原子。',layers=False,first=1,controls=[select('lattice','晶胞类型',['简单立方','体心立方','面心立方'],2),select('section','展示方式',['缩球观察','相切模型','单胞剖切','摊开计数'],2)],presets=[['简单立方',dict(lattice=0,section=2)],['体心立方',dict(lattice=1,section=3,part=2)],['面心立方',dict(lattice=2,section=3,part=3)]],steps=['用缩球模式比较三种晶胞里原子中心的位置。','切换为相切模型，观察相邻两个球在哪里接触。','剖切后摊开，逐一数角上的八分之一球和面心的半球。'])
 obj.export()



def blueCrystal(origin,mat,s,detail=True):
 # Six unequal lateral faces, two oblique terminations and growth striations.
 r=V(origin)
 pt=lambda v:r+mat@V(v)*s
 section=[(-.406,-.224),(-.266,-.351),(.288,-.342),(.479,-.124),(.264,.292),(-.34,.282),(-.489,.102)]
 def loc(i,w,k=1):
  x,y=section[i%len(section)]
  h=lerp(.025*y-.061*x,1.717+.484*x-.311*y,w)
  return pt((x*k+.119*y+.08*h,y*k-.163*h,h))
 tinting=rnd(.786,1.129)
 for j in range(len(section)):
  tones=['19509b','078ad8','46c7ed','0d70cd','278dad','104a9e','0f80ce']
  col=tint(tones[j],tinting)
  for a,b,bot,top in [(0,.079,.866,1),(.079,.897,1,1),(.897,.988,1,.846),(.988,1,.846,.815)]:
   pts=[loc(j,a,bot),loc(j+1,a,bot),loc(j+1,b,top),loc(j,b,top)]
   c0=mix(tint(col,.736),col,b)
   c1=mix(col,'7ee7fa',.848 if b==1 else .319 if b>.897 else .088)
   geo(pts,[(0,1,2,3)],[c0,tint(c0,.89),c1,mix(c1,col,.231)],False,kind='resin')
  if detail:
   bar(loc(j,.079),loc(j,.897),.005*s,mix(col,'fcffff',.369),7,'pearl')
   for k in range(7):
    u=rnd(.113,.848);a=rnd(.02,.41);e=rnd(.65,.983)
    q,t=loc(j,u,1.002),loc(j+1,u,1.002)
    bar(q.lerp(t,a),q.lerp(t,e),s*rnd(.0008,.0036),tint(col,rnd(.869,1.271)),5,'pearl')
 for i,(h,f)in enumerate([(0,.866),(1,.815)]):
  vs=[loc(j,h,f)for j in range(len(section))]
  geo(vs,[tuple(range(len(vs)))],[mix('0955aa','53c3e9',j/len(vs))for j in range(len(vs))],False,i==0,kind='resin')
  if i and detail:
   for j in range(4):
    pts=[loc(t,h+.006,f-.016-j*.091)for t in range(len(section))]
    pipe(pts,s*.003,tint('40bee1',rnd(.847,1.3)),6,True,kind='pearl')
def crystalSeed():
 obj=glasswork('crystalSeed','结晶 · 晶种与晶面','溶液','初中',(.341,.525,1),1.056)
 n=(0,0,0);x=-1.385
 part('母液','左边透明容器中的液体用来示意硫酸铜溶液。晶体析出时，仍有部分溶质留在液体中。',(x-.639,-.671,-.317),n,'1956a5','ice')
 plinth(5.984,2.914,-1.43,.22,inlay='d9ddd7')
 cradle(x,0,-1.382,1.081)
 jug(x,0,-1.269,1.052,2.434,up=50,side=-1)
 fluid(x,0,-1.186,1.012,1.763,'0e67b0','53cbee')
 for i in range(29):
  a=rnd(.0,tau);r=rnd(.433,.911)
  bead((x+cos(a)*r,sin(a)*r,rnd(-1.144,.41)),rnd(.009,.025),'66c4ef','pearl')
 part('悬线与晶种','蓝色小晶体悬在溶液中。选「观察晶种」时可以看到起始大小。它与长出的晶体是同一种晶型。',(x,0,.909),n,'3c6775','rubber')
 cyl((x,0,1.256),.078,2.563,'bc7840',axis=X,n=27,kind='wood')
 for k in [-1,1]:
  cyl((x+k*1.225,0,1.256),.09,.111,'975225',axis=X,n=29,kind='wood')
  ring((x+k*1.181,0,1.256),.088,.011,gold,22,7,X,kind='gold')
 bar((x,0,1.231),(x,0,-.254),.011,sil2,9,'steel')
 for i in [-1,0,1]:ring((x+.018*i,0,1.256),.084,.01,'e9e0c4',21,7,X,kind='rubber')
 part('生长中的晶体','拖动晶体，观察不同晶面向外扩展。示意按比例放大轮廓，不代表真实的生长速率或溶解度曲线。',(x+.124,-.282,-.337),n,'144c8a','resin')
 blueCrystal((x-.12,.048,-1.03),rot(-.182,.046,.48),.795)
 part('晶簇','多个晶体长在一起，形成不同的朝向。观察较大晶体的棱角如何与周围小晶体相互遮挡。',(1.891,-.47,-.181),(.417,0,.24),'154f93','rock')
 center=V((1.32,0,-.996));offset=V((.071,.213,.217))
 cyl((1.318,0,-1.256),1.333,.229,'213d51',n=72,b=.043,kind='enamel')
 cyl((1.318,0,-1.134),1.294,.072,'a7bcc2',n=71,b=.024,kind='steel')
 ring((1.318,0,-1.186),1.302,.022,'ecba66',68,8,kind='gold')
 for i in range(66):
  t=i*2.399962;r=.984*sqrt((i+1)/66)
  p=center+V((r*cos(t),r*sin(t),rnd(-.026,.054)))
  ball(p,(.251,.25,rnd(.141,.206)),R.choice(['3c566a','667280','697684','859495','9fa7a5']),7,5,rot(.033,.216,t),.768,kind='rock')
 for i in range(54):
  t=2.39996*i;r=rnd(.718,1.092);s=rnd(.065,.226)
  blueCrystal(center+V((r*cos(t),r*sin(t),.128)),rot(rnd(-.43,.49),rnd(-.31,.56),t),s,False)
 for a,s,b,h in [(.04,.749,.541,.448),(.84,.635,.509,.716),(1.83,.906,.336,.593),(2.751,.692,.477,.549),(3.684,.756,.381,.563),(4.118,.515,.496,.679),(4.98,.467,.517,.724),(5.45,.603,.611,.612),(2.025,.481,.514,.726)]:
  blueCrystal(center+V((h*cos(a),h*sin(a),.084)),rot(.088,b,a),s)
 part('晶面与棱','平整的表面是晶面。两相邻晶面相交的线是晶棱。转动晶体，看各晶面反射的亮度怎样变化。',(1.503,-.232,1.212),(.39,0,.839),'075a84','resin')
 blueCrystal(center+V((-.083,.034,.097)),rot(.012,.067,.534),1.312)
 obj.study('过饱和 析晶 胆矾 硫酸铜 晶体 晶种','晶体析出以后，剩下的母液中是否还有原来的溶质？','母液中的部分溶质 → 晶体',['通常还有','一点也没有','母液中只剩晶体'],'析出晶体并不意味着溶质全部离开溶液。模型中的蓝色晶簇示意五水硫酸铜，右边的标本用来放大观察晶形。',first=4,layers=False,controls=[slider('grow','晶体生长',0,100,78,'%')],presets=[['观察晶种',dict(grow=0,part=1)],['晶体长大',dict(grow=100,part=2)]],steps=['把进度调到起点，找出悬线下端的晶种。','观察晶体长大，区分上面的母液和固体。','单独放大右边的晶体，辨认面和棱。'],hint='拖动左侧晶体控制生长 · 点选晶面看细节')
 obj.export()



def panel(x,y,z,w=3,h=2.4,d=.257,foot=-2.031):
 # Surface datum (x,y,z) is the centre of active LCD pixels.
 for i,(k,h2,c,b,m) in enumerate([(.414,.266,indigo,.084,'enamel'),(.329,.057,sil,.026,'steel'),(.256,.063,'1b354d',.029,'rubber'),(.136,.041,ink,.016,'enamel'),(.033,.026,'0c2038',.012,'print')]):
  yp=[.223,.095,.062,.037,.019][i]
  box((x,y+yp,z),(w+k,h2,h+k),c,b,kind=m,rounds=5)
 for s in [-1,1]:
  for t in [-1,1]:screw((x+s*(w/2+.105),y+.027,z+t*(h/2+.091)),.448,-Y)
  for j in range(20):
   box((x+s*(w/2+.204),y+.246,z+(j-9.5)*h*.042),(.017,.113,.027),'5d768d',.007,kind='enamel')
  box((x+s*.29*w,y+.256,foot+.063),(.654,.862,.133),indigo,.041,rounds=4,kind='enamel')
  screw((x+s*.29*w,y-.024,foot+.139),.65)
  H=z-.287*h-foot
  box((x+s*.29*w,y+.226,foot+H/2),(.172,.187,H),sil2,.024,kind='steel')
 for k in range(3):
  cyl((x+w/2-.35-k*.139,y+.012,z-h/2-.124),.033,.026,['07c39a','156183','ea9c12'][k],-Y,14,b=.008,kind='resin')
def acidCurve():
 obj=glasswork('acidCurve','强酸强碱滴定曲线','溶液','高中',(.211,.272,1),1.071)
 n=(0,0,0);x=-1.671
 part('滴定管','管内示意 0.10 mol/L 的一元强碱。刻度从上向下增大，随滴加体积增加，管内液面下降。',(x,0,1.341),n,'286692','ice')
 plinth(6.231,2.103,-2.06,.244)
 clampRod(-2.624,.107,-2.013,2.178)
 for z in [1.827,.389]:
  holder(-2.624,.107,z,(x-.203,0,z))
  ring((x,0,z),.194,.024,'2e506d',32,8,kind='enamel')
  bar((x-.214,-.267,z),(x-.211,.196,z),.025,sil,12,'steel')
  cyl((x-.214,-.241,z),.066,.11,teal,-Y,23,kind='rubber')
 lathe((x,0,0),[(.058,-.065),(.062,.031),(.131,.109),(.138,.176),(.138,2.404),(.143,2.449)],'4287ae',37)
 ring((x,0,2.452),.142,.016,rim,39,8,kind='steel')
 for k in range(41):
  z=2.274-k*.05
  y=.135
  bar((x+.013,-y,z),(x+.096 if k%5==0 else x+.06,-y,z),.006,'1d4a6b',6,'print')
  if k%5==0:stamp((x-.058,-.159,z),str(k),.063,ink)
 for direction in [-1,1]:bar((x+direction*.134,0,.132),(x+direction*.134,0,2.405),.007,rim,8,'pearl')
 fluid(x,0,.135,.126,2.139,'2a9ac0','66d4f5')
 part('控制阀','点这里滴加到化学计量点。计量点前后改用小步进，对比每多加 0.1 mL 后 pH 的变化。',(x,-.231,-.091),n,'28527a','enamel')
 cyl((x,0,-.092),.106,.479,'f5efe1',-Y,26,b=.016,kind='porcelain')
 ring((x,-.221,-.092),.111,.019,sil,27,7,Y,kind='steel')
 cyl((x,-.275,-.09),.069,.111,sil,-Y,n=29,kind='steel')
 box((x,-.343,-.091),(.449,.088,.109),teal,.029,rounds=5)
 box((x,-.394,-.091),(.334,.018,.022),cream,.006)
 screw((x,-.406,-.09),.464,-Y)
 cyl((x,0,-.331),.035,.284,rim,Z,24,b=.005,r2=.058,kind='ice')
 ball((x,0,-.556),(.033,.035,.055),'13a6cf',21,12,kind='pearl')
 part('锥形瓶','起始酸溶液体积为 20 mL。加碱后总体积增加。颜色只用来提示酸碱性，实际的无色酸、碱需通过指示剂或仪器判断。',(x-.478,-.246,-1.596),n,'955226','ice')
 cradle(x,0,-2.01,.745)
 profile=[(.012,-1.893),(.641,-1.893),(.714,-1.882),(.745,-1.844),(.755,-1.786),(.722,-1.676),(.226,-.896),(.211,-.852),(.212,-.694),(.258,-.661)]
 lathe((x,0,0),profile,'9cd3ee',66)
 ring((x,0,-1.863),.73,.014,rim,63,7,kind='pearl')
 ring((x,0,-.662),.243,.022,rim,39,8,kind='pearl')
 for d in [-1,1]:
  a=.399 if d>0 else 3.842
  brush([(x+r*cos(a),r*sin(a),z)for r,z in profile[3:]],.009,'ffffff',7,'pearl')
 for u in range(1,7):
  z=-1.742+u*.086;r=.721-(z+1.676)*.635
  pipe([(x+r*sin(.56+j*.019),-r*cos(.56+j*.019),z)for j in range(14 if u%2==0 else 7)],.008,indigo,7,kind='print')
 # The dimensionless height interpolation conserves actual liquid volume.
 bottom=-1.838;top=-1.041
 line=[[.687,bottom],[.715,-1.769],[.692,-1.674],[.286,top]]
 rz=[(0,bottom)]+[(float(np.interp(z,[a[1] for a in line],[a[0]for a in line])),z)for z in np.linspace(bottom,top,43)]+[(0,top)]
 part('混合液','加碱的量还不足时酸有剩余，加碱过量后碱有剩余。在 25 ℃ 的理想模型中，恰好中和时 pH 为 7。',(x+.324,-.362,-1.452),n,'a44534','resin',minor=True)
 lathe((x,0,0),rz,'e6f8ff',57)
 ring((x,0,top),.286,.016,'ccdbdb',44,7,kind='porcelain')
 part('滴定曲线','横轴是加入碱的体积，纵轴是 pH。移动橙色读数点，在化学计量点附近，相同体积的增量会引起更明显的 pH 变化。',(1.237,-.146,.123),n,'17618b','enamel')
 panel(1.037,-.141,.011,3.163,2.682,foot=-2.016)
 part('增加 0.1 mL','点击右旋钮，每次增加 0.1 mL。先找计量点，再比较它前后的 pH。',(1.831,-.723,-1.632),n,'985620','enamel',minor=True)
 box((1.04,-.527,-1.848),(2.664,.683,.317),indigo,.061,rounds=6)
 for s in [1,-1]:
  if s<0:part('减少 0.1 mL','左旋钮每次减少 0.1 mL。虚拟滴定可以退回上一个状态，方便比较读数。',(.246,-.732,-1.632),n,'174a76','enamel',minor=True)
  x1=1.037+.791*s
  cyl((x1,-.576,-1.683),.237,.081,sil,n=37,kind='steel')
  cyl((x1,-.576,-1.561),.193,.213,'126891' if s<0 else 'dd681e',n=43,b=.029,kind='enamel')
  for i in range(22):
   a=tau*i/22
   bar((x1+.194*cos(a),-.576+.194*sin(a),-1.643),(x1+.194*cos(a),-.576+.194*sin(a),-1.501),.011,'3f7395' if s<0 else 'ec9e41',6,'rubber')
  mark((x1,-.576,-1.451),Z,.097,s>0,snow,.016)
  mark((x1,-.883,-1.843),-Y,.084,s>0,snow,.012)
 obj.study('中和反应 滴定突跃 化学计量点 强酸强碱 pH','25 ℃ 下，20 mL、0.05 mol/L 的一元强酸与多少 0.10 mol/L 的一元强碱恰好中和？','化学计量点　c酸 V酸 = c碱 V碱',['10 mL','20 mL','40 mL'],'20 × 0.05 ÷ 0.10 = 10 mL。曲线假设完全电离、混合体积相加，并计入水的电离。等体积滴加时，临近化学计量点的 pH 变化最剧烈。',first=4,layers=False,controls=[select('ca','酸浓度（mol/L）',['0.05','0.10','0.15'],1),slider('v','加入强碱体积',0,40,15,'mL',.1)],presets=[['计量点前',dict(v=19.9)],['恰好中和',dict(v=20)],['稍过量',dict(v=20.1)]],steps=['左侧锥形瓶中有 20 mL 酸溶液，滴定管中是一元强碱。','观察 19.9、20.0 和 20.1 mL 三个读数。','切换酸浓度，观察曲线陡升的位置如何移动。'],profile=line,hint='拖动曲线改变体积 · 点阀门找计量点 · 旋钮微调')
 obj.export()



def steelDrop():
 obj=glasswork('steelDrop','钢铁的吸氧腐蚀 · 水滴剖面','反应','高中',(.277,.516,1),1.039)
 n=(0,0,0)
 part('钢铁表面','金属内部能传导电子。水滴覆盖后，不同区域的氧含量可能不同，形成微小的腐蚀电池。',(2.297,-1.158,-.508),n,'294868','steel')
 plinth(5.759,3.377,-1.116,.217)
 box((0,0,-.708),(5.319,3.157,.694),'748799',.072,rounds=6)
 box((0,0,-.358),(5.253,3.127,.076),'aec0ce',.029,rounds=4)
 for i in range(176):
  y=rnd(-1.497,1.497);x=rnd(-2.489,2.169);k=rnd(.021,.415)
  bar((x,y,-.317),(x+k,y+.009,-.317),rnd(.001,.004),R.choice(['91a5b6','798e9e','cee7e9','889fae']),5,'steel')
 for j in range(111):
  z=rnd(-.935,-.449);x=rnd(-2.531,2.52)
  ball((x,-1.575,z),(rnd(.012,.049),.006,rnd(.011,.042)),R.choice(['546d81','9bafbd','aec0c8']),7,5)
 part('水膜','剖面中部的氧相对较少，边缘的氧较充足。薄水膜既容纳溶解氧，也为离子移动提供通道。',(-.493,.264,.945),(0,.613,.547),'15648d','ice')
 def up(u,v):
  a=pi*u
  h=1-v*v
  return (2.231*h*cos(a),1.421*h*sin(a),1.499*(1-h**1.837)-.313)
 grid(71,29,up,'67cbef',loop=False)
 p=[up(1,i/37) for i in range(38)]+[up(0,1-i/37)for i in range(1,38)]
 pipe(p,.023,'6cd5ef',11,kind='pearl')
 pipe([up(i/48,0)for i in range(49)],.017,'439cbc',8,kind='porcelain')
 geo(p,[tuple(range(len(p)))],'66c1dc',False,True,kind='ice')
 for u in [.198,.78]:brush([up(u,v/21)for v in range(4,20)],.014,'e9fcff',7,'pearl')
 part('铁失电子','在缺氧较多的中部，部分铁原子转化为 Fe²⁺ 进入水膜，同时留下电子。橙色球表示亚铁离子。',(-.192,-.046,.064),n,'b55a15','gold')
 for x,y,z in [(-.38,-.027,-.042),(.12,.117,.34),(.329,.32,-.063)]:
  atom((x,y,z),.139,'e28a34',21,13)
  mark((x-.041,y-.138,z),-Y,.031,True,snow,.009)
  mark((x+.041,y-.138,z),-Y,.031,True,snow,.009)
 for i in range(21):
  x=rnd(-.579,.591);y=rnd(-.061,.423)
  ball((x,y,-.31),(.087,.068,.016),R.choice(['2e4360','70401c','7e7160']),10,6)
 tinyArrow((0,0,-.301),(0,0,.083),.028,'ec8132')
 part('氧得电子','水滴边缘氧较充足。溶解氧在水的参与下得到电子，形成 OH⁻。红色双球是氧分子，蓝绿色小球代表氢氧根。',(1.531,0,.571),n,'07736d','porcelain')
 for s in [-1,1]:
  for x,y,z in [(1.576,.017,.644),(1.899,.166,1.067),(2.214,.013,.723)]:
   u=V((x*s,y,z));d=V((.066,.031,.056))
   atom(u+d,.104,red,16,12)
   atom(u-d,.104,'c1291e',16,12)
  tinyArrow((s*1.811,0,.579),(s*1.68,0,.113),.027,teal,'enamel')
  for x,y,z in [(1.508,.294,-.147),(1.351,.1,.171),(1.623,.01,-.047)]:
   atom((s*x,y,z),.097,'15b59b',18,10)
   mark((s*x,y-.099,z),-Y,.053,False,snow,.012)
 part('电子移动','电子沿金属内部从发生氧化的区域流向发生还原的区域。蓝球用来追踪电子，箭头标出示意方向。',(-1.216,-1.59,-.672),n,'14598e','enamel')
 for s in [-1,1]:
  tinyArrow((s*.117,-1.628,-.69),(s*1.973,-1.628,-.69),.032,'f3faf0','enamel')
  # Reservoir inside the steel with exposed front indicating electron movement.
  piece(4,'porcelain')
  atom((s*.229,-1.647,-.689),.116,blue,18,13)
  mark((s*.229,-1.76,-.689),-Y,.065,False,'d5fdff',.017)
  piece(4,'enamel')
 part('锈层','亚铁离子和氢氧根可形成沉淀，随后继续被氧化并转化为疏松的锈层。红褐色区域用于示意，铁锈的成分较复杂。',(-1.019,-.763,-.19),n,'9c4417','rock')
 for k in range(272):
  a=tau*k/218;r=1+rnd(-.21,.21)
  x=r*1.187*cos(a);y=r*.743*sin(a)
  rr=rnd(.042,.142)
  ball((x,y,-.31+rr*.409),(rr,rr*rnd(.776,1.22),rr*rnd(.678,1.329)),R.choice(['9d401a','ad541c','863516','de8745','cf5f27','944a22','663626']),9,5,rot(.15,.118,a),.796,kind='rock')
 obj.study('金属腐蚀 吸氧腐蚀 负极 正极 钢铁 铁锈','在中性水膜下的吸氧腐蚀中，铁在主要发生氧化的区域形成什么离子？','Fe → Fe²⁺ ＋ 2e⁻　　 O₂ ＋ 2H₂O ＋ 4e⁻ → 4OH⁻',['Fe²⁺','OH⁻','H⁺'],'缺氧区域的铁较易失去电子，富氧区域中氧得到电子。水膜中离子迁移、金属内电子移动，共同形成腐蚀电池。模型放大空间差异，反应示意没有按粒子数量配平。',layers=False,first=2,controls=[slider('rust','腐蚀过程',0,100,48,'%'),select('cover','水膜剖面',['隐藏','显示'],1)],presets=[['电子移动',dict(rust=25,part=4)],['锈层扩展',dict(rust=93,part=5)]],steps=['转动剖面，先找到水滴中心和边缘。','跟踪蓝色电子，分辨失电子与得电子的区域。','拖动腐蚀进度，观察铁锈富集的位置。'])
 obj.export()


# CHEMISTRY
if __name__=='__main__':
 for f in [daniellCell, paperBands, sandFilter, phaseTap, lightPath, buckminster, leftRight, alkenePair, iceHex, atomicOrbitals, cubicCell, crystalSeed, acidCurve, steelDrop]:
  if active(f.__name__):f()
 publish('chem','FineChemistry','models-')

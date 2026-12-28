"""地理实景专题，剖面纵向比例按教学需要放大。"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from surveys import *

def slide(name,label,start=25,unit='%',low=0,high=100,step=1):
 return dict(key=name,label=label,start=start,min=low,max=high,unit=unit,step=step)
def choice(name,label,opts,start=0):
 return dict(key=name,label=label,items=opts,start=start)
def row(a,b,n=36):return [lerp(a,b,i/n)for i in range(n+1)]
def U(a,b,t):return a+(b-a)*t
def tide(x,y):
 return (.38*sin(15*y+11*x)+.27*cos(22*y-17*x)+.33*cos(10*y+14*x+sin(5*x+7*y)))
def saltpan(z,oceanBlue='1383ae',aqua='47ceca',flow=None,dp=-.483):
 h=lambda x,y:z+.008*tide(x,y)
 def shade(x,y,w):return mix(oceanBlue,aqua,unit((flow(x,y)if flow else .441)+.069*cos(x*58+y*29)+.139*tide(x,y)))
 edge=patch(h,shade,-3.054,3.054,-2.192,2.192,m=95,n=67,kind='ice')
 strata(edge,dp,layers=[tint(oceanBlue,.668),tint(oceanBlue,.879),oceanBlue,aqua],rough=.343,kind='ice')
def sheen(x,y,z,span=.142,angle=0):
 brush([(x+cos(angle)*t,y+sin(angle)*t+.016*cos(8*t),z+.008*sin(24*t))for t in row(-span,span,7)],.009,'cffcfc',5,kind='ice')

def loessGully():
 o=globe('loessGully','黄土高原 · 沟壑与淤地坝','中国地理','初中',(-.323,1.26,-1),1.053)
 dy=-1.008
 def axis(y):return .163*sin(2.514*y+.317)+.142*cos(1.59*y-.275)+.025*cos(8*y)
 def bottom(y):return -.378+.077*(y+2.195)
 def tr(x,y):
  d=x-axis(y)
  r=abs(d)
  t=y-.744*r-.119*sin(4*d+y*2)+.085*fb(x,y,3)+.202*(d<0)
  side=abs(sin(3.92*t+.216*sin(7*t)+.208*sin(8*d+y)))
  g=max(0,.907-side**.584)*(.881+.697*max(0,.704-r*.32))
  v=abs(sin(8*y+2*x+4*sin(2.193*d+y*.17)+.211*sin(12*d)))
  h=bottom(y)+.017+1.653*smooth(.187,1.257,r)**.596
  h-=g*smooth(.446,.941,r)*(1-smooth(1.549,2.841,r))
  h-=.414*max(0,.73-v**.582)*smooth(.491,.844,r)
  h+=.23*hills(x*.751,y*.744)*smooth(.198,.85,r)
  h+=.169*sin(8*d+y+fb(x,y,3))**2*smooth(.68,1.221,r)
  if x<-1.744:h=lerp(h,1.292-.017*cos(y*5)+.02*fb(x,y,5),smooth(-1.746,-2.264,x))
  if x>2.1:h=lerp(h,1.528+.04*fb(x,y,6),smooth(2.087,2.676,x))
  return h
 def tone(x,y,z):
  a=unit(.534+.33*N(x,y)+.194*fb(x,y,9)+.171*cos(z*30+x*3)+.104*cos(86*z))
  loess=mix('b06431','ffd084',a)
  return warmth(mix(loess,'99a73d',smooth(1.121,1.552,z)*unit(.758+fb(x,y,2))),x,y)
 part('主沟与支沟','坡面径流汇集后冲刷疏松的黄土。找一条较窄的支沟，沿着它指出水流向哪里汇集。',(1.013,.379,tr(1.013,.379)),(.06,.026,-.181),'a05425','rock')
 edge=patch(tr,tone,m=178,n=121)
 strata(edge,-.729,['a35532','c07e46','e7ac72','9a6030','d29344','e2a35a','ebb869','be793a','e5b55d'],.538)
 billet(bottom=-.726,c='604836')
 part('塬面耕地','顶部较平坦的塬面便于耕作。对照两侧陡坡，想想为什么需要因地制宜安排耕地与林草。',(-2.584,-.965,1.338),(-.09,.154,.284),'729122','wax')
 for i in range(4):
  y=-1.671+.857*i
  fields(-2.626,y,.006,tr,4,6,.193)
 for i in range(3):
  x=-2.617+(i-1)*.269
  homestead(point(x,1.546,tr),.6,'a14224' if i else '684732')
 part('坡面林草','在适宜地段恢复植被，能减弱雨滴打击和坡面冲刷。坡面治理可以与沟道治理相结合。',(2.457,.58,1.643),(.119,.136,.262),'358232','wax')
 for j in range(189):
  x,y=rnd(-2.949,2.993),rnd(-2.109,2.097)
  if (x< -2.186 or -1.795<x<1.065) or tr(x,y)<1.19:continue
  if x>2.171 and -1.729<y<-.221:continue
  h=rnd(.138,.341)
  if j%3:fir(x,y,tr(x,y)-.066,h,('346942','59802f','85a127'))
  else:coppice(x,y,tr(x,y)-.039,h,R.choice(['83b345','769330','aca22e']))
 for i in range(4):
  x=2.658
  y=-1.474+.354*i
  for t in row(y-.103,y+.103,2):pipe([point(q,t,lambda a,b:tr(a,b)+.023)for q in row(x-.344,x+.341,9)],.029,'b3b237',5)
 part('淤地坝','坝体横跨沟道，减缓沟中水流，拦蓄上游来沙。坝顶高于上游逐步淤积的泥沙。',(axis(dy),dy-.105,.628),(.017,-.286,.117),'884129','rock')
 ox=axis(dy)
 def dam(u,v):
  q=2*v-1
  return (ox+(u-.5)*1.695,dy+q*.397,.736-1.17*max(0,abs(q)-.205)/.795)
 grid(38,20,dam,lambda u,v:mix('65402c','cd8646',.26+.531*abs(cos(43*u)*sin(42*v))),False)
 for i in range(6):
  v=i/13
  pipe([dam(u,v) for u in row(0,1,22)],.014,'8a592c',8)
 path=[dam(t,.5) for t in row(0,1,38)]
 pipe(path,.076,'c9986a',10)
 for s in [-1,1]:
  box((ox+s*.772,dy,.185),(.074,.189,1.124),'aa6841',.026)
  for u in row(.083,.917,11):
   x=ox+(u-.5)*1.695
   bar((x,dy+.061*s,.742),(x,dy+.061*s,.878),.012,'fce3bf',6)
  bar((ox-.72,dy+.061*s,.871),(ox+.72,dy+.061*s,.871),.012,'ffdaa5',7)
 part('坝后淤积','水流减慢后，部分泥沙沉到坝的上游一侧。拖动浅色的淤积面，比较淤积前后的沟底高度。',(axis(.04),.04,.264),(.037,.024,.391),'bd6c1a','rock')
 def flat(u,v):
  y=lerp(dy+.073,1.793,v)
  return (axis(y)+(u-.5)*(.943-.231*v),y,.215+.137*v+.013*sin(u*5+11*v)-.481*smooth(.561,1,v))
 grid(24,46,flat,lambda u,v:mix('ae6927','f4bb66',.58+.283*sin(62*v+5*cos(9*u))+rnd(-.125,.126)),False)
 for side in [0,1]:
  for mode in [0,1]:
   def rim(u,v):
    x,y,z=flat(u,side) if mode else flat(side,u)
    return (x,y,lerp(z,-.41,v))
   grid(52,1,rim,'d78e39',False)
 part('沟底流水','沿蓝色细流找到坝下沟底。这里表现拦沙过程，水量、时间与泥沙厚度均采用相对量。',(axis(-1.773),-1.773,-.29),(-.012,-.056,.065),'077c9a','ice',minor=True)
 def bottomFlow(t):return bottom(t)+.044
 grid(17,81,lambda u,v:(lambda y:(axis(y)+(u-.5)*(.265+.069*sin(y*11)),y,bottomFlow(y)+.006*sin(11*u+28*v)))(lerp(-2.193,2.193,v)),lambda u,v:mix('198695','88d8c4',.5+.317*sin(12*u+22*v)),False)
 for i in range(37):
  y=rnd(-2.146,2.117);s=R.choice([-1,1]);x=axis(y)+s*rnd(.111,.262)
  shingle(x,y,tr(x,y),rnd(.027,.077),'b99169')
 o.study('黄河中游 侵蚀 搬运 沉积 水土保持 沟壑 淤地坝','淤地坝直接拦下的泥沙主要沉积在哪里？','坡面减蚀 · 沟道拦沙 · 坝后淤积',
 ['坝的上游一侧','坝下游很远的平原','两侧的塬顶'],
 '水流受到拦阻后，携带泥沙的能力减弱，部分泥沙在坝的上游淤积。坡面保护和沟道治理作用不同。',
 steps=['转动模型，分辨塬面、支沟与主沟，找出上下游方向。','找到横跨主沟的淤地坝，将淤积量调到低位。','向上拖动坝后的浅色区域，观察泥沙逐步抬高沟底。'],first=3,
 layers=False,controls=[slide('deposits','坝后淤积',53)],presets=[['淤积初期',dict(deposits=0,part=3)],['淤积增多',dict(deposits=100,part=4)]],hint='拖动坝后淤积面 · 点击地貌看说明 · 旋转比较上下游')
 o.export()



def raisedBed():
 o=globe('raisedBed','黄河下游 · 地上河的形成','中国地理','初中',(.224,.508,1),1.027)
 banklevel=-.081
 def fieldZ(x,y):return banklevel+.013*fb(x,y,3)
 part('堤外平原','比较的基准是堤外地面。沿前方的绿色表层向河槽方向看，读出河床和两侧平原的相对高低。',(-2.286,-2.179,-.087),(-.03,.011,-.109),'55802a','rock')
 strata(patch(lambda x,y:-.595+.02*N(x,y),'cca363',m=68,n=25),-1.156,['654438','a25426','bd7a43','b6652a','ca824b','b97841'],rough=.33)
 billet(bottom=-1.159,c='645448')
 for s in [-1,1]:
  x0,x1=sorted([s*3.057,s*.707])
  geobody(x0,x1,-2.197,2.197,-.619,fieldZ,lambda x,y,z:warmth('99b940',x,y),[('d69a58',0),('e6bc77',.276),('a37537',.637),('927547',.781),('8fa33a',.931)],43,33,variance=.009)
 part('农田与村庄','下游平原地势较低，堤防把河槽与两岸村庄、耕地隔开。试着将防洪问题与地形关系联系起来。',(2.256,-.886,.099),(.071,-.066,.134),'b74d28','rock')
 for d,s in enumerate([-1,1]):
  for j in range(5):
   x=s*2.32;y=-1.717+.856*j
   if j==1 or (not d and j==4):
    for a in [-1,0,1]:
     for b in [-1,1]:
      xp=x+a*.341;yp=y+b*.175
      homestead((xp,yp,-.068),.758 if a else .842,R.choice(['945438','d95423','8a4232','515860']))
    box((x,y,-.052),(1.215,.09,.009),'eadaab',.003)
   else:fields(x,y,0,fieldZ,6,5,.208)
  box((s*1.714,0,-.065),(.139,4.367,.02),'d2b380',.004)
  for j in range(25):
   x=s*(1.567+.063*cos(j));y=-2.126+j*.175
   coppice(x,y,fieldZ(x,y)-.022,rnd(.183,.37),R.choice(['3a8131','58a257','669835','508b2d']))
  for j in range(16):
   x=s*rnd(2.82,2.975);y=rnd(-2.014,2.012)
   fir(x,y,-.103,rnd(.143,.26))
 part('两岸堤防','沿河修筑的堤防约束水流。泥沙不断沉积时，堤内河床可能逐渐高过堤外平原。',(1.034,-.294,1.143),(.007,.057,.267),'867038','rock')
 for s in [-1,1]:
  def deck(y,t):
   a=[(.69,-.612),(.687,.83),(.88,1.169),(1.123,1.169),(1.228,.709),(1.284,.699),(1.517,-.121),(1.529,-.597)]
   x,z=a[t];return (s*x,y,z)
  for u in range(7):
   col=['81552d','ac9558','978159','8aa936','866f3d','94a536','b3895f'][u]
   grid(77,5,lambda a,b:lerp(V(deck(lerp(-2.192,2.192,a),u)),V(deck(lerp(-2.192,2.192,a),u+1)),b),lambda a,b:tint(col,.948+.08*sin(a*22+b*5)+.124*N(a*16,b)),False,flip=s>0)
  for y in [-2.195,2.195]:
   for j,t in enumerate([0,.164,.307,.366,.514,.673,.856,.93]):
    last=[.164,.307,.366,.514,.673,.856,.93,1][j]
    def dx(v):
     z=-.08+1.249*v
     return ((.694 if z<=.831 else lerp(.694,.88,(z-.831)/.338)),(lerp(1.507,1.244,(z+.081)/.786)if z<.705 else lerp(1.244,1.123,(z-.705)/.464)),z)
    def pt(u,v):
     a,b,z=dx(lerp(t,last,v));return s*lerp(a,b,u),y,z
    grid(5,5,pt,['c9944e','dfb467','ca9152','daab64','c3843d','dba257','ca8d43','916c3f'][j],False)
  for j in range(83):
   y=-2.16+.052*j
   if j%3==1:
    for a in [-1,1]:
     x=s*(1.008+a*.115)
     bar((x,y,1.172),(x,y,1.234),.009,'fbefcf',6)
   if j%2==1:box((s*1.008,y,1.182),(.012,.068,.009),'fff3bd',.002)
  for x in [.887,1.122]:bar((x*s,-2.182,1.242),(x*s,2.148,1.242),.009,'fef3d6',7)
  for j in range(12):
   y=1.258-j*.059
   box((s*1.109+s*.031*j,y,1.133-.101*j),(.115,.182,.095),'ddc79e',.007)
 part('沉积层顶面','前方剖面中水体下方的浅褐色部分表示沉积物。提高淤积量，比较它的顶面和堤外平原的高低。',(-.226,-2.203,-.179),(0,-.204,.138),'af5324','rock')
 def bed(x,y):return -.103+.038*x*x+.015*fb(x,y,2)
 geobody(-.7,.7,-2.211,2.18,-.632,bed,'e6b971',[('bb7738',0),('e7af5d',.171),('d5923e',.297),('e7bb6d',.499),('ffc671',.581),('e09f49',.719),('f8bb5f',.814),('d5772b',.929)],47,22,variance=.004)
 part('河水','为看清水和河床的界面，水体用蓝绿色表示。单独改变水深时，沉积层位置保持不变。',(-.194,.29,.324),(0,.075,.263),'0887ac','ice')
 def top(x,y):return .329+.014*tide(x,y)
 edge=patch(top,lambda x,y,z:mix('146ca4','31c0c2',unit(.58+.22*tide(x,y)+.14*fb(x,y,5))),-.698,.698,-2.204,2.186,39,68,'ice')
 strata(edge,-.122,['14689a','168fa9','36babb','54d3cd'],rough=.39,kind='ice')
 for i in range(61):sheen(rnd(-.611,.611),rnd(-1.944,1.964),.34,rnd(.052,.219),pi*.5)
 part('地面参照线','从正面看，水平虚线对应堤外地面的高度。河床高于这条线时，就是本模型所说的地上河。',(.82,-2.268,-.076),(.01,-.072,-.011),'7e3e14','resin',minor=True)
 for j in range(17):
  x=-1.7+.211*j
  bar((x-.062,-2.244,-.081),(x+.062,-2.244,-.081),.018,'fffdc3',8)
 for x in [-1.863,1.87]:ball((x,-2.244,-.081),.056,'ffd249',13,7)
 o.study('黄河下游 地上河 悬河 堤防 泥沙淤积 河床剖面 防洪','观察地上河时，应当比较哪两处的高度？','河床抬高 · 与堤外平原比较',
 ['河床和堤外地面','水面和堤顶','房顶和树顶'],
 '下游坡度变缓，泥沙沉积使河床逐步抬高。地上河的判断依据是河床高出周围地面，单纯的涨水不能说明河床抬高。',
 steps=['先观察前方剖面，找到左右平原之间的水平虚线。','只调水深，检查沉积层顶面是否改变。','再增加淤积量，观察河床从低于地面到高出地面的变化。'],
 layers=False,first=3,controls=[slide('deposit','冲淤演变',78),slide('depth','相对水深',53)],presets=[['河床较低',dict(deposit=0,depth=72)],['平地状态',dict(deposit=34,depth=42,part=5)],['河床抬高',dict(deposit=91,depth=60)]],hint='上拖褐色剖面抬高河床 · 上拖水面改变水深 · 旋转观察')
 o.export()



def riceSteps():
 o=globe('riceSteps','山地梯田 · 森林、村寨与水田','中国地理','高中',(.341,.842,1),1.083)
 def bend(x,s):
  t=unit(s/11)
  return -2.2+4.4*t+sin(pi*t)*(.497*sin(x*1.636+t*1.527)+.318*cos(3.049*x+.754-2.471*t)+.133*cos(6.41*x+t*2.103)+.068*sin(10*x+2*t))
 def level(i):return -.484+i*.184
 def xyz(x,i,k,h=0):return (x,bend(x,i+k),level(i)+h)
 def hill(x,y):
  base=level(9)-.051
  f=smooth(bend(x,8.72),2.232,y)
  return base+f*(.693+.046*sin(x*6)+.291*cos(2.4*x)+.76*hills(x,y,3)+.271*x*x*.16)
 part('山顶林地','沿山坡自上而下看，林地的高度在村寨和梯田上方。植被和土壤能涵养水源。',(-1.671,2.003,hill(-1.671,2.003)+.163),(.05,.186,.353),'247835','rock')
 def hillside(x,t):
  y=bend(x,t)
  return x,y,hill(x,y)
 grid(112,29,lambda u,v:hillside(lerp(-3.06,3.06,u),9+2*v),lambda u,v:mix('286347','92b965',unit(.53+.334*N(u*13,v*5)+.156*fb(u,v,27))),False)
 outline=[hillside(x,9) for x in row(-3.06,3.06,91)[:-1]]+[hillside(3.06,j)for j in row(9,11,29)[:-1]]+[hillside(x,11)for x in row(3.06,-3.06,91)[:-1]]+[hillside(-3.06,j)for j in row(11,9,29)[:-1]]
 strata(outline,-1.109,layersRock,.414)
 for j in range(163):
  x=rnd(-3.008,3.01);u=rnd(9.03,10.88);x,y,z=hillside(x,u)
  if u<9.54 and -.565<x<1.882:continue
  if j%3:fir(x,y,z-.05,rnd(.179,.452),R.choice([('145345','216643','45884b'),('2a5132','538032','6e9e39')]))
  else:coppice(x,y,z-.029,rnd(.187,.387),R.choice(['418456','8d9b2f','6b9a39']))
 part('村寨','村寨位于林地下、连片梯田上方。追踪引水沟怎样从林边经过村寨附近，把水引向下方。',(.617,bend(.617,8.666),level(8)+.197),(.013,.017,.478),'9d4126','rock')
 for j in range(18):
  x=-2.751+j*.32
  if -1.722<x<1.922 and abs(x+1.025)>.131:
   k=.734+rnd(-.12,.117);y=bend(x,8.528+.143*sin(x*5))
   pos=pose(x,y,level(8),rz=.263*sin(x*3),sz=k)
   box(pos((0,0,.134)),(.36*k,.271*k,.282*k),'ebc28f',.012,rot(z=.263*sin(x*3)))
   for a in (-1,1):
    for h in [.101,.207]:
     box(pos((.084*a,-.138,h)),(.076*k,.014,.052*k),'634939',.002,rot(z=.263*sin(x*3)))
   for n in range(4):
    k1=k*(.968-.137*n)
    box(pos((0,0,.292+.052*n)),(k1*.44,k1*.356,k*.093),['62412f','b98547','b07a34','dfa855'][n],.022,rot(z=.263*sin(x*3)))
  else:coppice(*xyz(x,8,.617),.463,'778e2c')
 grid(72,6,lambda u,v:xyz(lerp(-3.06,3.06,u),8,v),lambda u,v:mix('88ad54','bb9356',.29+.243*cos(55*u)),False)
 for j in range(4):brush([xyz(x,8,.222+.063*j,.016)for x in row(-3.05,3.05,74)],.021,'c89d63',5)
 part('田埂与田坎','较陡的田坎把相邻两级田面分开。田面外缘略高的田埂便于蓄水。转到侧面比较每级高度。',(-1.641,bend(-1.641,4),level(4)),(-.141,-.091,-.076),'756521','rock')
 for i in range(9):
  f=lambda x,v,h=0:xyz(x,i,v,h)
  out=[f(x,0)for x in row(-3.06,3.06,107)[:-1]]+[f(3.06,t)for t in row(0,1,8)[:-1]]+[f(x,1)for x in row(3.06,-3.06,107)[:-1]]+[f(-3.06,t)for t in row(1,0,8)[:-1]]
  strata(out,-1.109,['655244','7e5632','ae7341','955636','9d7041','c89359','7b9b3b'],.278)
  wall=lambda u,v:xyz(lerp(-3.06,3.06,u),i,.004*v-.043*(1-v),-.187*(1-v))
  grid(126,6,wall,lambda u,v:mix('8c6437','9fb849',unit(v**2+.302*sin(u*83)+rnd(-.274,.264))),False)
  pipe([f(x,.036,.024)for x in row(-3.06,3.06,98)],.033,'809a33',7)
  for x in [-2.15+.184*cos(.521*i),.792+.176*sin(i*.793),2.21-.249*cos(i*.627)]:
   pipe([f(x+.018*sin(8*t),t,.011)for t in row(.021,.99,14)],.021,'abc447',6)
 billet(d=4.411,bottom=-1.111,c='3d564b')
 part('水平田面','把陡坡分成许多近似水平的小块，有利于拦蓄水分和减缓坡面径流。水田反射天光，呈现不同的明暗。',(1.739,bend(1.739,2.569),level(2)+.023),(.023,-.342,.27),'268ba9','ice')
 for i in range(8):
  for j,(a,b)in enumerate([(-3.061,-2.15+.184*cos(.521*i)),(-2.15+.184*cos(.521*i),.792+.176*sin(i*.793)),(.792+.176*sin(i*.793),2.21-.249*cos(i*.627)),(2.21-.249*cos(i*.627),3.061)]):
   c=R.choice(['248a94','198e9e','3bafa8','419faf','859f67','39b5b3','36aab7','4198ba'])
   grid(38,8,lambda u,v:xyz(lerp(a,b,u),i,v,.012),lambda u,v:mix(c,'c8ffed',unit(.237+.192*cos(6*u)*sin(5*v)+.084*sin(38*u+14*v)+.142*cos(74*u+11*v))),False)
   for n in range(4):
    x=rnd(a+.117,b-.116)
    brush([xyz(q,i,.624+.085*cos(q*17),.02)for q in row(x-.078,x+.078,7)],.009,'d5f6f0',6)
 part('水稻','拖动稻株或调整长势，从插秧的疏绿到稻穗成熟时的金黄，对比不同时期水面被植被覆盖的程度。',(-.603,bend(-.603,2.533),level(2)+.092),(-.203,-.367,.543),'6a962e','wax')
 for i in range(8):
  for j in range(54):
   x=-2.988+.112*j
   if abs(x+1.039)<.069 or abs(x-.848)<.068 or abs(x+2.241)<.065:continue
   for a in range(3):
    y=.256+.261*a
    b=V(xyz(x+rnd(-.027,.028),i,y+rnd(-.055,.055),.018));h=rnd(.081,.129)
    crest=b+V((.016,-.01,h*1.007))
    ball(crest,(.059,.034,.021),'ffe664'if a%2 else 'facc24',6,4,rot(y=.188,z=rnd(-1.25,1.25)),e=.797,kind='pearl')
    for u in range(3):
     f=2.08*u+rnd(-.119,.119);d=V((cos(f),sin(f),0))
     verts=[b+q*h*(d*(.677*q-.105)+Z*(1.275-.289*q))+s*V((-d.y,d.x,0))*w for q,w in [(0,.017),(.49,.031),(1,.005)]for s in [-1,1]]
     geo(verts,[(0,1,3,2),(2,3,5,4)],['557625','647b20','96a733','96a733','bdda32','d4e04b'])
 part('引水沟','水沿地势从上方流向下方。沟渠将水分配给不同高度的田块，多个位置都能引水。',(-1.018,bend(-1.018,6.347),level(6)+.052),(-.14,-.08,.439),'1061bd','ice')
 for i in range(9):
  x=-1.038
  for l in [-1,1]:
   pipe([xyz(x+l*.06,i,v,.019)for v in row(0,1,8)],.017,'d0b978',5,kind='rock')
  line=[xyz(x,i,t,.037)for t in row(.028,.966,8)]
  pipe(line,.044,'15b4cd',9)
  brush([V(p)+.046*Z for p in line],.011,'e2fcf8',6)
  if i:curve([line[1],line[0],xyz(x,i-1,.952,.134),xyz(x,i-1,.86,.043)],.047,'36dbdd',7,4)
 for x,y,z in [hillside(-1.036,u) for u in row(9,9.47,7)]:
  ball((x,y,z+.004),(.061,.077,.049),'25c1b6',9,6)
 o.study('农业区位 梯田 山区农业 红河哈尼梯田 灌溉 人地协调 森林 村寨','从山顶到坡下，哪组顺序最符合这个梯田景观？','山顶林地 → 村寨 → 层层梯田',
 ['林地、村寨、梯田','梯田、林地、村寨','村寨、梯田、林地'],
 '本例参考红河哈尼梯田的空间关系。上方林地涵养水源，村寨和梯田借助沟渠分配来水。地形与作物生长速度均作了简化。',
 first=3,layers=False,controls=[slide('crop','水稻生长',29)],presets=[['灌水插秧',dict(crop=4)],['稻田返青',dict(crop=54,part=4)],['稻穗金黄',dict(crop=100,part=4)]],steps=['按照海拔由高到低找到林地、村寨和稻田。','转到侧面，比较田面与原始山坡的坡度。','找出引水沟，再拖动水稻比较生长前后田面的变化。'],hint='拖动稻株观察生长 · 旋转看台阶形田面 · 点击定位')
 o.export()



def palmTree(x,y,z,h):
 q=rnd(0,tau);s=V((cos(q),sin(q),0));p=V((x,y,z))
 def trunk(t):return p+h*(.148*s*sin(t*pi*.42)+Z*t)
 pipe([trunk(t)for t in row(-.03,.799,11)],lambda t:h*(.056-.034*t),'755839',7,kind='wood')
 for t in [.14,.284,.451,.609]:bar(trunk(t),trunk(t+.022),h*(.064-.04*t),'b48545',7,'wood')
 center=trunk(.806)
 for j in range(10):
  b=j*2.4+q;a=V((cos(b),sin(b),0));r=a.cross(Z);size=rnd(.355,.511)
  def leaf(u,v):
   return center+h*(u*size*a+(v-.5)*.166*sin(pi*u)*r+(.176*sin(pi*u)+(.019*cos(j*121)+.107*j/9-.181)*u+.039*sin(4*u+4*v))*Z)
  c=R.choice(['237643','299246','4e9c33','6ba646','74bf53'])
  grid(8,4,leaf,lambda u,v:mix(c,'b6ce49',.56*u-.122*abs(v-.5)),False,kind='wax')
def atoll():
 o=globe('atoll','海岛演化 · 岸礁、堡礁和环礁','世界地理','高中',(.289,.886,1),1.068)
 z=.142
 def edge(t):return 2.137+.12*sin(3*t+.715)+.124*cos(5*t)+.058*cos(11*t)
 def P(a,d,h):return (d*cos(a),.87*d*sin(a),h)
 def cone(a,t):
  x,y,_=P(a,(edge(a)-.096)*t,0)
  h=1.478-1.151*t**1.126-.651*exp(-123*t*t)-.189*exp(-42*(1-t)**2)+(.198*hills(x*1.47,y*1.45,3)+.127*sin(13*a)+.093*cos(8*a))*sin(t*pi)**.826
  return x,y,h
 part('火山岛','岛体露出海面时，近岸浅水区适宜造礁珊瑚生长。拖动山体向下，观察海岸与外缘礁之间的距离。',cone(-1.33,.241),(.056,.044,.416),'855435','rock')
 def stone(a,t):
  x,y,h=cone(a,t)
  return warmth(mix(mix('7d5737','eed39a',smooth(1.218,1.511,h)),'438443',smooth(1.238,.729,h)*smooth(.149,.284,h)),x,y)
 grid(128,64,lambda u,v:cone(tau*u,v),lambda u,v:stone(tau*u,v),True,True)
 grid(124,9,lambda u,v:(lambda x,y,h:(x,y,lerp(h,-.735,v)))(*cone(u*tau,1)),lambda u,v:mix('ad9672','694f3e',v),True,True)
 cyl((0,0,-.736),1.963,.04,'6e5947',n=92)
 for j in range(148):
  t=rnd(0,tau);x,y,h=cone(t,rnd(.192,.872))
  if h>1.175:shingle(x,y,h,.068,'95654a')
  else:coppice(x,y,h-.039,rnd(.074,.207),R.choice(['258145','489639','389b5b']))
 part('外缘珊瑚礁','随着岛体相对下沉，若珊瑚向上生长能够跟上海面的相对变化，外缘的礁体可保持在浅水处。',P(-2.285,edge(-2.285),.293),(-.261,-.146,.378),'d77f39','rock')
 def reef(a,t):
  r=edge(a)+.444*t
  x,y,_=P(a,r,0)
  h=.192+.088*sin(4*a+.182)+.052*cos(9*a)+.063*N(x,y)+.046*fb(x,y,6)+.071*cos(20*a)
  h-=.729*abs(t)**1.622+.184*max(0,sin(8*a))**5
  if .377<a<.649:h-=.186
  return x,y,h
 grid(204,29,lambda u,v:reef(tau*u,2*v-1),lambda u,v:mix('884d38','ffe395',smooth(0,.529,1-abs(v-.5)*2)),True,True)
 for j in range(216):
  a=rnd(0,tau);x,y,h=reef(a,rnd(-.38,.38))
  shingle(x,y,h,rnd(.047,.134),R.choice(['e7b880','f9deb0','e18146','b85d47']))
 part('沙洲与小岛','部分高出海面的礁坪上，碎屑可堆积成沙洲。图中的树木和灯塔只用于指示相对位置。',P(1.712,edge(1.712),.438),(.02,.079,.387),'337631','wax')
 for j,(a,b)in enumerate([(.713,2.268),(2.62,3.497),(4.673,5.212),(5.507,6.219)]):
  def platform(u,v):
   t=lerp(a,b,u)
   r=edge(t)+v*.168+.026*cos(7*t)
   return P(t,r,.124+(.228*max(.001,sin(pi*u))**.543+.056*sin(17*t))*max(.001,1-v*v)**.558+.017*cos(8*v+t*23))
  grid(57,17,lambda u,v:platform(u,2*v-1),lambda u,v:mix('ffdc89','fff7cd',.376+.231*sin(u*18+v*7)),False,True,kind='rock')
  for i in range(round(15*(b-a))):
   t=rnd(.128,.898);x,y,h=platform(t,rnd(-.523,.532))
   if j==3:continue
   if i%4==0:palmTree(x,y,h,rnd(.334,.546))
   else:coppice(x,y,h-.011,rnd(.117,.245),R.choice(['9eba45','3da057','32823c']))
  if j==3:lighthouse(*platform(.608,.018),.568)
 part('潟湖','礁体内侧较浅且受遮蔽的水域。岛体下沉以后，岛和礁之间的水域逐步加宽，形成环礁时中央以水域为主。',P(.462,edge(.462)*.884,.161),(.011,-.098,.227),'087fb0','ice')
 def water(a,t):
  r=(edge(a)+.012)*t;x,y,_=P(a,r,0)
  return x,y,z+.009*tide(x,y)
 grid(134,47,lambda u,v:water(u*tau,v),lambda u,v:mix('087fb0','64f2da',unit(.183+.771*v+.116*fb(u*11,v,6)+.125*tide(v*5,u*22))),True,True)
 for j in range(63):
  a=rnd(0,tau);x,y,_=water(a,rnd(.1,.9));sheen(x,y,z+.011,rnd(.021,.139))
 part('外海','礁体外侧通向开阔海域。根据图形和水域位置判断岛岸与外缘礁是否分离，水色只用来区分空间。',(2.576,-1.264,z),(.25,.016,.144),'144d8b','ice')
 def outside(a,t):
  x,y,_=P(a,lerp(edge(a),3.098,t),0)
  return x,y,z+.011*tide(x,y)
 grid(164,28,lambda u,v:outside(u*tau,v),lambda u,v:mix('149ab2','084485',unit(v*.868+.078*tide(u*34,v*6)+.073*fb(u*9,v,17))),True,True)
 grid(146,7,lambda u,v:P(tau*u,3.098,lerp(-.729,.141,v)),lambda u,v:mix('153c69','1085b3',v**1.937))
 for i in range(211):
  t=rnd(0,tau);a=rnd(.064,.881);x,y,_=outside(t,a)
  if a<.463:foam(x,y,.163,rnd(.073,.244),'abf3ed',t+1.464)
  else:sheen(x,y,.149,rnd(.05,.153),t+.731)
 sloop(2.302,-1.381,.159,.798,.56)
 sloop(-2.62,.52,.159,.567,-.47)
 part('海底基座','以简化的海底基座作为参照。打开透视能看见水下的岛体。横向距离、下沉速度和时间均未按实际比例绘制。',(-1.559,-2.323,-.797),(.085,.017,-.109),'244976','rock',minor=True)
 for r,q,h,c in [(3.108,-.723,.11,'084974'),(3.12,-.813,.079,'234263'),(3.119,-.861,.031,'e6bd74'),(3.07,-.919,.09,'213850')]:
  grid(127,3,lambda u,v:P(tau*u,r,q+(v-.5)*h),c)
  grid(127,1,lambda u,v:P(tau*u,r*v,q+h*.494),c,True,True)
 grid(127,1,lambda u,v:P(tau*u,r*v,q-h*.494),c)
 o.study('外力作用 热带海岛 珊瑚礁 岸礁 堡礁 环礁 潟湖 地壳运动','在这个海岛下沉模型中，岛体全部没入水中后，中央为水域的环状礁体叫什么？','岸礁 → 堡礁 → 环礁',
 ['环礁','河流三角洲','沙丘'],
 '在这一理想演化路径中，火山岛相对下沉，礁体仍向上生长。岛与礁之间形成水域，最后岛没入水下，外围留下一圈礁体。',
 first=1,layers=False,controls=[slide('sink','岛体相对下沉',99),choice('under','海面显示',['正常','水下透视'])],presets=[['岛岸附近',dict(sink=0,part=0)],['岛礁分离',dict(sink=57,part=3)],['水下岛体',dict(sink=100,under=1,part=0)]],steps=['先看近岸，再播放下沉过程。','比较岛体与外缘礁之间的水域宽度。','打开水下透视，看看岛体没入水面后留下了什么。'],hint='点击演化重放 · 拖动山体调节下沉 · 可切换水下透视')
 o.export()



def globePaint():
 texture=bpy.data.images.load(str(HERE.parent/'life'/'ne-earth.jpg'))
 texture.colorspace_settings.name='Non-Color'
 w,h=texture.size
 data=np.array(texture.pixels[:],np.float32).reshape(h,w,4)
 bpy.data.images.remove(texture)
 def pigment(u,v):
  q=data[int(unit(v)*(h-1)),int((u-.014)%1*w)%w,:3]
  if q[2]>q[0]*1.16 and q[2]>q[1]*1.039:return mix('105197','30c4d1',unit((q[0]-.256)*2.497))
  if sum(q)>2.564:return mix('c0ece9','ffffff',unit(v*2))
  return tint(mix('479238','f7c564',unit((q[0]-.312)*1.768)),.953+.214*q[1])
 return pigment
def moonstone(x,y,z,r):
 craters=[]
 for j in range(62):
  u=rnd(-.92,.92);v=rnd(-.94,.94)
  if u*u+v*v<.96:craters.append((u,v,rnd(.018,.152)))
 def tone(u,v):
  a=(v-.5)*pi;nx=cos(a)*cos(tau*u);ny=cos(a)*sin(tau*u);nz=sin(a)
  s=.527+fb(nx+.3,nz+ny*.382,2.144)*.48+fb(nx,ny+nz*.212,8.6)*.171+fb(nx,ny+nz*.613,32.6)*.128
  for px,py,rad in craters:
   k=((nx-px)**2+(nz-py)**2)/(rad**2)
   if k<1.465:s+=.223*exp(-19*(k-.919)**2)-.306*exp(-1.856*k)
  return mix('465572','fff2c9',unit(s+.191))
 ball((x,y,z),r,tone,118 if r>.5 else 51,85 if r>.5 else 30,kind='print')
def lunarClock():
 o=globe('lunarClock','月相仪 · 地球上看到的月亮','地球运动','初中',(.014,.607,1),1.033)
 gold='e2b25b';blue='2076ba';black='152941';base='153953'
 ox=-.894;h=.179
 def polar(a,d,z):return(ox+d*cos(a),d*sin(a),z)
 part('平行太阳光','太阳在仪器左侧的远处。近似平行的光照亮月球朝向太阳的一半。',(-3.047,-.849,.193),(-.241,-.116,.169),'b85b0e','gold')
 for y in [-1.294,-.849,-.428,0,.428,.849,1.294]:
  x=-3.484+.129*abs(y)
  ball((x,y,.176),(.081,.081,.081),'ffd038',14,9)
  bar((x,y,.176),(x+.462,y,.176),.022,'ffbc23',10)
  cyl((x+.539,y,.176),.082,.184,'ffbd2b',X,n=16,b=.009,r2=.002,kind='enamel')
  bar((x,y,-.656),(x,y,.176),.023,gold,7)
  cyl((x,y,-.622),.061,.074,'cb9735',n=12)
 part('地球','站在地球上，只能看到月球朝向我们的半面。它和月球被照亮的那一半重合多少，决定月相。',(ox,-.416,.404),(.013,.043,.329),'197b91','wax')
 ball((ox,0,h),.554,globePaint(),152,80)
 cyl((ox,0,-.447),.109,.467,gold,kind='gold')
 for z,r,t,c in [(-.521,.267,.124,'316781'),(-.502,.236,.056,gold),(-.407,.166,.067,black)]:cyl((ox,0,z),r,t,c,n=37)
 part('月球','拖动月球绕地球公转。亮面始终朝向左侧的太阳。轨道半径、星体大小和周期都经过简化。',polar(pi,1.426,.36),(-.027,-.451,.356),'796d5f','enamel')
 moonstone(ox-1.426,0,h,.273)
 cyl((ox-1.426,0,-.354),.049,.553,'e0b560',kind='gold')
 cyl((ox-1.426,0,-.529),.176,.087,gold,kind='gold')
 cyl((ox-1.426,0,-.47),.131,.052,'153b60')
 part('月球轨道','沿轨道转一周，模拟从一次新月到下一次新月的变化。这里固定日光方向，从新月位置起算，转过 360° 表示一个朔望月。',polar(-2.277,1.414,-.554),(.023,.05,-.147),'1f6d89','gold',minor=True)
 ring((ox,0,-.563),1.426,.031,gold,152)
 for j in range(96):
  a=tau*j/96
  if j%12==0:
   cyl(polar(a,1.425,-.564),.069,.039,'ffe299',n=19)
   cyl(polar(a,1.425,-.537),.042,.011,blue,n=16)
  w=.16 if j%4==0 else .074
  box(polar(a,1.886-w/2,-.577),(w,.023,.036),gold if j%4==0 else '77a5ad',.006,rot(z=a))
 for j in range(8):
  a=tau*(j+.641)/8
  cyl(polar(a,1.422,-.557),.054,.133,'f5c773',(-sin(a),cos(a),0),13,.004,.001)
 part('北半球所见','面向南方时的月面方向示意。新月后，右侧先亮；满月后，右侧逐渐变暗。图中光影按几何位置计算，月面纹理是示意。',(2.972,-.628,.822),(.228,-.395,.313),'ae6a13','enamel')
 moonstone(2.346,0,.351,.891)
 normal=V((0,-.866,.5));m=align(normal)
 center=V((2.346,0,.351))
 for d,r,w,c in [(-.118,1.183,.217,'173953'),(-.012,1.157,.066,'2e6984'),(.022,1.063,.063,'142f46'),(.058,.913,.062,'12263a')]:
  cyl(center+d*normal,r,w,c,normal,n=93,b=.026)
 for d,r,w,c in [(-.019,1.183,.036,gold),(.012,1.137,.012,'fef6ca'),(.041,1.063,.009,'689cb4'),(.087,.957,.026,gold)]:
  ring(center+normal*d,r,w,c,88,10,normal,kind='gold')
 for j in range(60):
  a=tau*j/60
  q=lambda r:center+m@V((r*cos(a),r*sin(a),.071))
  bar(q(1.022),q(1.105 if j%5==0 else 1.044),.009 if j%5 else .015,'cda154',6)
 for s in [-1,1]:
  p=center+X*(1.175*s);bar(p,p-s*.142*X,.091,'c98f3c',12)
  bar(p,(p.x,.034,-.72),.064,'9e6c2f',13)
  cyl((p.x,.031,-.691),.137,.111,gold,n=24)
  cyl(p,.112,.13,'b28a41',X,24)
  cyl(p+X*s*.081,.084,.035,black,X,19)
 part('仪器底座','左边从轨道上方看月球位置，右边显示从地球看到的月面。为区别于月食，这里只演示月相，不计算地球的遮挡。',(ox+.153,-1.942,-.671),(.002,.016,-.247),'234565','enamel',minor=True)
 for x,d,r in [(ox,0,2.014),(2.345,.052,1.389)]:
  for a,b,c,u in [(-.863,.098,black,.982),(-.802,.051,gold,1),(-.711,.149,base,1),(-.624,.059,black,.984)]:
   cyl((x,0,a-d),r*u,b,c,n=99,b=.017)
  ring((x,0,-.608-d),.968*r,.021,gold,103)
 box((-3.181,0,-.749),(.918,3.104,.197),base,.091,rounds=4)
 box((-3.212,0,-.798),(.885,3.115,.056),gold,.024,rounds=3)
 for j in range(126):
  a=rnd(0,tau);r=rnd(.417,1.861)
  cyl(polar(a,r,-.581),rnd(.004,.022),.009,R.choice(['64a7cd','e7d5b9','719abe']),n=6,b=0)
 o.study('月球公转 月相 朔望月 新月 上弦月 满月 下弦月 明暗交界线','从新月走过约四分之一个朔望月，北半球面向南方观察到哪种月相？','日照半球与可见半球的重叠决定月相',
 ['上弦月，右半边亮','下弦月，左半边亮','满月，整面亮'],
 '月球绕地球运行时，亮面相对观察者的朝向发生变化。一个朔望月平均约为 29.53 天，本仪器按匀速演示。',
 steps=['确认金色日光箭头的方向，先选择新月。','在左侧拖动小月球，每过 90° 对照右边亮面的范围。','播放一周，观察月亮由缺到圆、再由圆变缺。'],first=2,layers=False,
 controls=[slide('phase','从新月起',129,'°',0,360,1)],presets=[[a,dict(phase=x,part=2)]for a,x in [('新月',0),('上弦月',90),('满月',180),('下弦月',270),('残月',319)]],hint='沿轨道拖动月球 · 右侧看月相 · 可旋转看相对位置')
 o.export()



def mangroveTide():
 o=globe('mangroveTide','红树林海岸 · 潮滩与支柱根','水文环境','初中',(.314,.511,1),1.058)
 def ground(x,y):
  h=-.243+.184*y+.098*sin(x*.986+y*.72)+.086*hills(x*.64,y*.953,2)-.294*exp(-5*(x-.23*sin(2*y))**2)
  return h
 def tone(x,y,z):
  c=mix('ae7158','efce8c',unit(.476+.273*N(x,y)+.138*fb(x,y,6)))
  return warmth(mix(c,'849d36',smooth(-.182,.165,z)),x,y)
 part('潮滩','低潮时浅色的滩面露出，涨潮时海水会淹到树林下方。注意低洼潮沟怎样连通外海。',(-2.734,.031,ground(-2.734,.031)),(.028,-.06,-.284),'a66422','rock')
 strata(patch(ground,tone,m=99,n=71),-1.269,layers=['7d5641','805843','9a6a49','b99375','8b6145','b7855b','c08e66'],rough=.371)
 billet(bottom=-1.271)
 for i in range(168):
  x=rnd(-3,3);y=rnd(-1.833,2.143);z=ground(x,y);s=rnd(.024,.084)
  if abs(x)<.443:continue
  shingle(x,y,z+.01,s,R.choice(['986d58','d7b284','a99973','ece6cb','96654a']))
 part('树冠和枝干','红树林生长在热带、亚热带海岸的潮间带。图中选取有明显支柱根的树种，不同树种的根形态并不一样。',(1.37,.848,1.622),(.042,.106,.492),'167845','wax')
 sites=[(-1.732,.217,1.823),(-1.184,1.433,2.036),(1.122,.377,1.769),(2.219,1.293,1.987),(-2.536,1.358,1.571),(.38,1.805,1.718)]
 roots=[]
 for j,(x,y,h) in enumerate(sites):
  def wood(t):return V((x+.063*sin(7*t+j),y+.071*cos(5*t),ground(x,y)+t*h))
  curve([wood(t)for t in row(.111,.877,9)],lambda t:h*(.061-.039*t),'794632',13,5,kind='wood')
  for i in range(7):
   a=tau*i/7+j;d=V((cos(a),sin(a),0))
   p=wood(.48+i*.032);q=wood(.78+i*.029)+d*(.382-.023*i)*h
   curve([p,p+.295*h*d,q-.104*Z,q],lambda t:h*(.029-.019*t),'693e31',7,4,kind='wood')
   c=R.choice(['087446','237844','467d27','329452','268449','30993e'])
   for k in range(6):
    b=2.4*k
    tip=q+V((.117*cos(b),.12*sin(b),.022*k))*h
    ball(tip,(h*.141,h*.156,h*.117),lambda u,v:tint(c,.783+.367*v+.091*sin(18*u+31*v)),10,7,e=.79,
     warp=lambda u,v,s:V(s)*(1+.171*cos(27*u+12*v)+.077*cos(43*u-21*v)))
    for l in range(3):
     e=rnd(0,tau);f=V((cos(e),sin(e),0))
     ball(tip+.13*h*f+.06*h*Z,(.059*h,.031*h,.018*h),R.choice(['6cad3d','88b332','8aba4e']),7,4,rot(y=-.484,z=e))
  for i in range(12):
   a=tau*i/12+rnd(-.144,.144)
   v=V((cos(a),sin(a),0))
   r=.278+rnd(.003,.131);p=wood(rnd(.204,.566))
   q=V((x,y,0))+v*h*r
   q.z=ground(q.x,q.y)-.102
   roots.append((p,p+h*.221*v-.044*Z,q+v*.06+.43*Z,q))
 part('支柱根','从树干或枝条斜向泥滩的一束束根能帮助树体站稳。根系也能减缓局部水流，促使泥沙沉积。',(-1.388,-.223,.26),(-.133,-.144,.183),'a93918','wood')
 for p,a,b,q in roots:
  curve([p,a,b,q],lambda t:.052-.037*t,lambda u,t:mix('874431','b56939',.11+.361*t+.18*sin(13*u+t*6)),9,6)
  for j in range(2):
   r=lerp(a,b,rnd(.247,.912));s=q+V((rnd(-.133,.236),rnd(-.226,.144),-.039))
   curve([r,(s+r)*.5+V((.034*cos(j*3.143),-.138,.262)),s],lambda t:.026-.017*t,'9c4f32',6,3)
 part('潮沟','涨潮时海水可以沿沟进入较高的滩地。退潮时，较深的沟中仍可能留有水。',(.115,.33,ground(.115,.33)+.048),(.183,-.067,.246),'156f97','ice',minor=True)
 grid(14,61,lambda u,v:(lambda x,y:(x,y,ground(x,y)+.038+.017*cos(14*u)))(.244*sin(v*8.692-4.343)+.558*(u-.5),4.39*v-2.195),lambda u,v:mix('0b706f','50b4a9',.338+.184*cos(23*u)),False)
 part('潮水','拖动海面或播放潮汐。关注水位相对于根系和滩面的变化。海面用半透明材质表示，时间与潮差为示意。',(-1.087,-1.732,-.023),(-.123,-.107,.326),'0c86b1','ice')
 saltpan(-.015,'0877a1','35cec0',lambda x,y:.42+.26*sin(2.168*x+y*.239)+.128*y,-1.133)
 for j in range(87):
  x=rnd(-2.932,2.903);y=rnd(-2.071,1.897)
  sheen(x,y,.004,rnd(.017,.109),.219*sin(4*x+y))
 part('滩地动物','潮沟和密集的支柱根之间有许多可隐蔽的位置。找找小鱼和招潮蟹，比较它们所在的水域和泥滩。',(1.872,-.512,ground(1.874,-.498)+.081),(.189,-.213,.284),'a34a26','resin',minor=True)
 for i in range(23):
  x,y=rnd(-2.702,2.624),rnd(-2.04,-1.485);z=-.502
  k=rnd(.446,.811)
  if ground(x,y)>-.563:continue
  ball((x,y,z),(.227*k,.063*k,.09*k),'ffb939'if i%2 else 'b8f3ec',11,7)
  ball((x-.154*k,y-.048*k,z+.03*k),.024*k,'102840',7,5)
  geo([(x+.18*k,y,z),(x+.336*k,y,z+.099*k),(x+.336*k,y,z-.099*k)],[(0,1,2)],'ef7b39')
 for j in range(5):
  x,y=[(1.874,-.498),(2.15,-.108),(-.858,-.238),(-2.623,.014),(.481,.844)][j];q=V((x,y,ground(x,y)+.077))
  ball(q,(.12,.077,.064),'e75517',11,7)
  for s in (-1,1):
   ball(q+V((s*.078,-.067,.04)),.021,'1c2837',7,5)
   for k in range(4):
    r=V((s*(.118+(.018 if k==2 else 0)),.084-.041*k,.016))
    curve([q,q+r,q+r*1.36-.086*Z],.012,'a74123',5,3)
   ball(q+V((s*.151,-.094,.013)),(.045,.067,.049)if s==1 else (.027,.03,.026),'ff9435',8,6)
 o.study('海岸湿地 红树林 潮间带 支柱根 生物栖息地 海岸防护','退潮时从林下露出的大量斜向根，对于海岸有什么作用？','根系稳固树体 · 减缓水流 · 为动物提供隐蔽处',
 ['减缓局部水流并有利于泥沙沉积','使潮水永远不再上涨','使附近海水都变成淡水'],
 '红树林的根系能帮助树体附着，也有利于沉积物留在滩面，并能为一些动物提供栖息空间。不同地区的地貌和植被有所不同。',
 first=2,layers=False,controls=[slide('surge','相对潮位',36)],presets=[['低潮',dict(surge=3,part=3)],['高潮',dict(surge=96,part=4)],['林下观察',dict(surge=9,part=5)]],
 steps=['先看高潮时林下哪里被淹没。','拖低潮水，找到支柱根与泥滩的连接位置。','旋转到侧面，对比滩面、潮沟和小动物的位置。'],hint='拖动潮水 · 双击查看支柱根 · 旋转到树下观察')
 o.export()



def mountainRail():
 o=globe('mountainRail','峡谷铁路 · 架桥与穿隧','产业区域','高中',(.39,.362,1),1.061)
 # A short, open cut of both boreholes and the entire bridge.
 def line(y):return .131*sin(y*2.513)+.173*sin(1.571*y-.62)
 def bottom(x,y):
  r=abs(x-line(y))
  a=-.893+.126*sin(4.585*x+y*.77)*smooth(.156,1.26,r)+.098*fb(x,y,2)+1.108*smooth(.262,2.181,r)+.206*smooth(.981,2.076,y)
  return min(.251,a+.207*smooth(1.417,1.825,abs(x)))*(1-smooth(1.808,1.967,abs(x)))+(-.193)*smooth(1.808,1.967,abs(x))
 def shade(x,y,h):return warmth(mix('bf9064','739d36',smooth(-.721,-.119,h)),x,y)
 part('河谷','河流两侧坡陡谷深。如果线路沿坡面剧烈起伏，坡度就会增大。对照桥面和沟底的高度。',(line(-1.623),-1.623,-.614),(.032,-.082,-.285),'1d7496','rock')
 strata(patch(bottom,shade,m=91,n=58),-1.369,layersRock,.549)
 billet(bottom=-1.371)
 grid(19,77,lambda u,v:(lambda y:(line(y)+(u-.5)*2.232,y,-.622+.012*sin(8*u+16*v)))(lerp(-2.185,2.185,v)),lambda u,v:mix('1085ad','68d3d0',.513+.143*cos(24*u+21*v)+.181*sin(13*u)),False,kind='ice')
 for j in range(43):
  y=rnd(-2.058,2.078);x=line(y)+rnd(-.241,.262)
  sheen(x,y,-.61,rnd(.037,.144),pi/2)
 for i in range(124):
  y=rnd(-2.116,2.132);x=line(y)+R.choice([-1,1])*rnd(.133,.912);z=bottom(x,y)
  if z<-.64:continue
  shingle(x,y,z,rnd(.052,.108),R.choice(['978573','c6b7a6','998165','dec3a1']))
 part('两侧山岭','线路左右两端的山体在桥面以上，列车通过隧道穿过山岭。两端只截取靠近河谷的一小段。',(2.511,.772,1.759),(-.116,.178,.461),'528323','rock')
 def h(x,y):
  r=(abs(x)-1.629)
  return max(.976,1.204+.561*r+.253*sin(x*9)+.263*hills(x,y,4)+.227*y+.21*cos(y*5)-.037*sin(9*x-.77*y))
 def cliff(x,y,z):return warmth(mix(mix('805942','d9c494',.515+.191*N(x,y)), '69a94b',smooth(1.083,1.752,z+.28*fb(x,y,1.97))),x,y)
 def roof(y):return .739+sqrt(max(0,.256**2-y*y))
 for s in [-1,1]:
  x0,x1=sorted([s*1.803,s*3.068])
  h1=lambda x,y:max(h(x,y),1.098)
  cut=patch(h1,cliff,x0,x1,-2.185,2.185,43,79,kind='rock')
  for j in range(2):
   y0,y1=sorted([(-1 if j else 1)*.256,(-1 if j else 1)*2.185])
   outline=[point(x,y0,h1)for x in row(x0,x1,21)[:-1]]+[point(x1,y,h1)for y in row(y0,y1,35)[:-1]]+[point(x,y1,h1)for x in row(x1,x0,21)[:-1]]+[point(x0,y,h1)for y in row(y1,y0,35)[:-1]]
   strata(outline,-.406,['745c42','9c7154','c5a17a','b89268','8b6a52','85685a','a58168','97705a','9a8b62','a2a453'],.494)
  box(((x0+x1)/2,0,.035),(x1-x0,.518,.883),'8f704e',.01)
  for x in [x0,x1]:
   grid(32,9,lambda u,v:(lambda y:(x,y,lerp(roof(y),h1(x,y),v)))(lerp(-.256,.256,u)),lambda u,v:mix('94795b','c3a477',.1+.73*v),False)
  for j in range(239):
   x=s*rnd(1.002,3.042);y=rnd(-2.129,2.159)
   if abs(x)<1.812 and (abs(y)<.404 or abs(x)<1.033):continue
   if abs(x)>1.799 and abs(x)<1.833:continue
   z=h1(x,y) if abs(x)>1.8 else bottom(x,y)
   if j%5:fir(x,y,z-.031,rnd(.167,.482))
   else:coppice(x,y,z-.017,rnd(.181,.357),'74a048')
  for i in range(29):
   x=s*rnd(1.56,1.825);y=rnd(-2.001,2.001)
   if abs(y)<.369:continue
   r=rnd(.085,.246)
   shingle(x,y,.186+.175*sin(i*45),r,'9d8367')
 part('隧道口','让线路穿过山岭能减少翻越和绕行。隧道设计还要考虑岩层、地下水等条件。',(-1.724,-.188,.881),(.167,.043,.258),'815636','rock')
 for s in [-1,1]:
  for x in [s*1.779,s*3.069]:
   for a in [-1,1]:
    box((x,a*.248,.61),(.163,.073,.314),'e0d1b6',.014)
    box((x,a*.253,.485),(.184,.136,.097),'a3a698',.016)
   profile=[(x,.248*cos(t),.736+.245*sin(t)) for t in row(0,pi,33)]
   pipe(profile,.044,'d2c2a7',9)
   for i in range(17):
    a=pi*(i+.5)/17;y=.273*cos(a);z=.733+.273*sin(a)
    box((x,y,z),(.156,.055,.052),'c2ad92'if i%2 else 'e7d9bd',.007,rot(x=a))
   box((x,0,1.034),(.144,.186,.052),'337d74',.006)
  grid(29,18,lambda u,v:(s*lerp(1.755,3.067,u),.231*cos(pi*v),.726+.23*sin(pi*v)),'464653',False)
  for a in [-1,1]:
   box((s*2.401,.235*a,.621),(1.288,.026,.279),'474653',.016)
 part('桥拱','桥拱跨过主河槽，两端接入两侧的基础，桥面上方保持较平直的线路。',(-.398,-.198,.304),(-.082,-.275,-.226),'b53a1f','enamel')
 def arch(t,y):return (1.421*t,y,.343-.666*t*t)
 for y in [-.184,.184]:
  for z,d in [(0,'d5371b'),(-.108,'b62a1e')]:
   pipe([V(arch(t,y))+Z*z for t in row(-1,1,44)],.041,d,8)
  for j in range(24):
   t=-1+j/12;d=t+1/12
   a=V(arch(t,y));b=V(arch(d,y))
   bar(a,b-Z*.107,.013,'e55523',6);bar(a,a-Z*.113,.014,'db391f',6)
   if j%2==0:
    bar(a,(a.x,y,.408),.027,'bd331d',7)
    if y>0:bar(a,(a.x,-y,a.z),.023,'c23b18',8)
  for s in [-1,1]:
   box((s*1.472,y,-.27),(.257,.21,.41),'c0b79c',.019)
   box((s*1.484,y,.174),(.083,.109,.544),'b92d16',.014)
 part('轨道与桥面','从桥侧观察轨道和河面的高度差，比较沿线坡度和两侧原始地形的起伏。',(.637,-.223,.442),(-.011,.106,.402),'385574','steel',minor=True)
 box((0,0,.416),(3.612,.473,.097),'a5b1b6',.016)
 for a in [-1,1]:
  box((0,a*.229,.453),(3.683,.034,.078),'4b7889',.007)
  box((0,a*.069,.49),(6.127,.014,.02),'777e89',.006)
  bar((-1.83,a*.227,.552),(1.809,a*.227,.552),.008,'f6f4c8',6)
  for j in range(31):
   x=-1.81+j*.12
   bar((x,a*.227,.48),(x,a*.227,.55),.008,'d2cac1',6)
  for x in [-1.47,-.882,-.294,.294,.882,1.47]:
   bar((x,a*.183,.471),(x,a*.183,.886),.014,'686f7e',6)
   bar((x,a*.183,.804),(x,0,.84),.009,'a8b1b5',7)
 bar((-1.808,0,.844),(1.809,0,.844),.008,'b79246',6)
 for j in range(71):box((-3.014+j*.086,0,.471),(.034,.263,.014),'72503a',.004,kind='wood',rounds=1)
 part('列车','拖动列车经过隧道和桥梁。模型用相对进度表示行程，未按实际列车长度和运行速度缩放。',(.313,-.105,.654),(.01,-.059,.709),'0963af','enamel')
 for k in [-1,0,1]:
  x=.679*k
  box((x,0,.638),(.667,.214,.188),'fcf8e6',.048,rounds=4)
  box((x,0,.558),(.671,.208,.072),'2a578d',.019)
  for a in [-1,1]:
   for j in range(8):
    box((x+.079*(j-3.5),a*.105,.656),(.064,.018,.064),'142942',.009)
   box((x,a*.105,.606),(.641,.009,.018),'0b87c7',.005)
   for t in [-.25,.262]:
    cyl((x+t,.061*a,.546),.044,.019,'233348',Y,11,.006)
  if k:
   p=x+k*.282
   ball((p,0,.612),(.269,.106,.111),'fffaeb',22,11,rot(y=k*.179))
   ball((p+.098*k,0,.675),(.134,.089,.033),'163957',21,9,rot(y=k*.342))
   ball((p+.019*k,0,.571),(.239,.112,.028),'1583c2',13,8)
   for u in [-1,1]:ball((p+.229*k,u*.054,.614),.016,'ffb515',8,5)
 bar((-.184,0,.728),(-.033,0,.787),.009,'364657')
 bar((-.033,0,.787),(-.153,0,.837),.009,'364657')
 bar((-.153,-.08,.837),(-.153,.08,.837),.01,'364657')
 o.study('交通区位 山区交通 铁路建设 地形 坡度 桥梁 隧道','这段铁路同时修建桥梁和隧道，直接改善了什么条件？','跨谷架桥 · 穿山修隧 · 控制坡度',
 ['使线路更平直，减小起伏','消除了所有地质风险','使沿线降水减少'],
 '桥梁跨越河谷、隧道穿过山岭可以减小坡度和绕行距离，同时也会增加工程量和建设成本。这里的剖面和结构只作地理教学示意。',
 first=5,layers=False,controls=[slide('journey','沿线进度',46)],presets=[['出隧道',dict(journey=7,part=2)],['过桥',dict(journey=50)],['进隧道',dict(journey=93)]],steps=['辨认河谷与山岭，从桥侧观察线路高度。','拖动列车穿过两侧隧道并跨过主河槽。','讨论顺着谷坡绕行和跨谷架桥分别需要考虑哪些条件。'],hint='水平拖动列车 · 旋转观察隧道口 · 点击桥拱查看说明')
 o.export()



def oceanFloor():
 o=globe('oceanFloor','海底地形 · 从大陆架到海沟','地形地图','初中',(.239,.591,1),1.04)
 def xmap(x,y):return x+y*.104+.056*sin(y*3.41)+.03*cos(y*7.22)
 def topo(x,y):
  m=xmap(x,y)
  shelves=1.614*smooth(-1.661,-2.265,m)
  coast=.746*smooth(-2.497,-2.976,m)
  ridge=.984*exp(-((m-.152)/.472)**2)-.277*exp(-((m-.164)/.066)**2)
  plain=-.698+.039*fb(x,y,4.655)
  base=plain+shelves+coast+ridge-.982*exp(-((m-1.926)/.198)**2)+.931*smooth(2.046,2.643,m)
  n=(.053+.16*ridge+.221*coast+.11*smooth(2.095,2.482,m))*hills(x*2.216,y*2.014,3)
  return base+n+.467*exp(-31*((x-1.105)**2+(y-.439)**2))
 def color(x,y,z):
  if z>1.16:return warmth(mix('dca065','71973b',smooth(1.134,1.332,z)),x,y)
  if z>.934:return warmth('c8bc7c',x,y)
  shallow=mix('1179a7','39d4c2',smooth(.072,.944,z))
  deep=mix('142649','197798',smooth(-1.524,-.242,z))
  c=mix(deep,shallow,smooth(-.681,.547,z))
  return tint(c,unit(.916+.077*sin(24*z+.533*N(x,y))+.144*hills(x*4,y*4,2))+.071)
 surf=1.067
 sectors=[(-3.387,-2.124,'大陆架','靠近大陆的浅海地带，坡度较缓。可以从岸线向海洋方向追踪浅色的水下平台。','c38636',-2.341),
 (-2.124,-1.643,'大陆坡','越过大陆架外缘，水深在很短的水平距离内明显增加。','177689',-1.941),
 (-1.643,-.473,'深海平原','远离大陆边缘的一片低平海底。平原大致平坦，并不表示海底完全没有起伏。','236997',-.986),
 (-.473,.870,'大洋中脊','绵延的海底山系。模型在脊顶表现了一条中央谷，表示部分洋中脊可见的形态。','166672',.351),
 (.870,2.214,'海沟','弧形或狭长的深海凹地，这里位于深海平原与右侧陡坡之间。','1d4a83',1.914),
 (2.214,3.397,'海底斜坡','这里表示海沟另一侧的陡峭地形。对比洋中脊和海沟，两者都是细长地形，但起伏方向不同。','167383',2.538)]
 for j,(a,b,title,note,c,xp)in enumerate(sectors):
  y=1.17 if j in [2,3,5] else -.994
  if j==4:y=-1.349
  xp-=xmap(0,y)
  part(title,note,(xp,y,topo(xp,y)),(.167*(j-2.5),.01,.149*(j%2)),c,'rock',minor=(j==5))
  def Xat(t,y):return lerp(-3.39 if j==0 else a-xmap(0,y),3.397 if j==5 else b-xmap(0,y),t)
  def fun(t,y):return point(Xat(t,y),y,topo)
  def shade(u,v):return color(*fun(u,lerp(-1.93,1.93,v)))
  grid(39,73,lambda u,v:fun(u,lerp(-1.93,1.93,v)),shade,False)
  outline=[fun(t,-1.93)for t in row(0,1,39)[:-1]]+[fun(1,t)for t in row(-1.93,1.93,73)[:-1]]+[fun(t,1.93)for t in row(1,0,39)[:-1]]+[fun(0,t)for t in row(1.93,-1.93,73)[:-1]]
  strata(outline,-2.013,['382f3b','664541','975338','ae623f','ae7655','807467','686063','627478','28677d'],rough=.211,uniform=True)
  if j==0:
   for i in range(81):
    x=rnd(-3.319,-2.601);y=rnd(-1.811,1.826);z=topo(x,y)
    if z>1.178:fir(x,y,z-.044,rnd(.122,.286))
   lighthouse(-3.121,-1.59,topo(-3.121,-1.59)-.011,.46)
  if j==3:
   for k in range(62):
    y=rnd(-1.826,1.877);x=rnd(.076,.305)-xmap(0,y)
    shingle(x,y,topo(x,y),rnd(.023,.088),'346070')
 part('海面','从海面向下到海床是这里所说的水深。模型纵向放大，只比较相对深浅。降低海面不透明度，看清水下形态。',(-1.824,.756,surf),(.092,.127,.416),'0e6eb8','ice',minor=True)
 edge=patch(lambda x,y:surf+.006*tide(x,y),lambda x,y,z:mix('1e6fb7','27bac9',unit(.317+.162*tide(x,y)+.033*cos(38*x+y*21))),-3.387,3.393,-1.924,1.924,89,42,'ice')
 for k,(x,y,z) in enumerate(edge):
  b=edge[(k+1)%len(edge)]
  a=max(-1.781,min(topo(x,y),z));q=max(-1.781,min(topo(*b[:2]),b[2]))
  geo([(x,y,a),(b[0],b[1],q),b,(x,y,z)],[(0,1,2,3)],['0e6296','186ca8','3be3ea','45ecdc'])
 for j in range(70):
  x=rnd(-2.333,3.258);y=rnd(-1.828,1.811)
  sheen(x,y,surf+.009,rnd(.034,.122))
 part('科考船','沿航线水平拖动科考船。垂线随位置改变，终点始终落在海床上。试着找到航线经过的最深处。',(.91,-.448,1.307),(.185,-.209,.524),'a43d1c','enamel')
 pos=pose(.91,-.486,surf)
 ball(pos((0,0,.004)),(.481,.162,.112),'c32c23',22,10,e=.684)
 ball(pos((0,0,.06)),(.494,.169,.077),'fbffff',24,10,e=.57)
 box(pos((-.063,0,.184)),(.44,.241,.154),'b0dcde',.027)
 box(pos((.082,0,.29)),(.231,.235,.096),'f9f6ee',.013)
 box(pos((.082,0,.34)),(.263,.269,.031),'ca4539',.008)
 for s in [-1,1]:
  for j in range(7):
   box(pos((-.222+.054*j,s*.121,.193)),(.038,.009,.037),'0c4068',.005)
  for j in range(4):box(pos((.014+j*.047,s*.119,.295)),(.032,.012,.041),'203854',.006)
 cyl(pos((-.133,0,.301)),.041,.112,'fb9329',n=14)
 cyl(pos((-.133,0,.362)),.046,.029,'203953',n=13)
 bar(pos((.067,0,.349)),pos((.067,0,.53)),.014,'29476c',9)
 bar(pos((.066,-.098,.465)),pos((.066,.098,.465)),.012,'557875',7)
 ball(pos((.066,0,.526)),.031,'f7b325',8,6)
 for s in [-1,1]:
  a=pos((-.348,s*.097,.122));b=pos((-.396,s*.081,.294))
  bar(a,b,.015,'f1a822',8)
  bar(b,pos((-.211,s*.08,.126)),.009,'f1a822',6)
 part('测深线','黄色线段透视显示到海床的深度。以航线最深点为 100%，各测点显示相对值，不能直接换算为米。',(.91,-.486,.143),(-.062,.034,.072),'9e622a','enamel',minor=True)
 a0=a=topo(.91,-.486);bar((.91,-.486,a),(.91,-.486,surf),.021,'ffcc27',9)
 for j in range(9):cyl((.91,-.486,lerp(a,surf,(j+.31)/9)),.021,.061,'ffbd3a',n=11)
 ball((.91,-.486,a+.018),.066,'ff5424',12,8)
 part('地质剖面','前方的褐色剖面标出海床以下部分。上下的比例经过夸张，不能用图中坡度直接推算真实地形坡度。',(-.323,-1.939,-2.066),(.042,-.106,-.126),'81532e','rock',minor=True)
 billet(w=6.798,d=3.86,bottom=-2.009,c='36526c')
 path=[]
 for i in range(101):
  x=lerp(-2.251,2.838,i/100);m=xmap(x,-.486)
  path.append([round(x,5),round(topo(x,-.486),5),2 if .87<m<1.628 else next(j for j,(a,b,*_)in enumerate(sectors)if a<=m<=b)])
 o.study('大洋地貌 大陆架 大陆坡 大洋中脊 海沟 洋底 海洋科考','从岸边出发，经过浅而平缓的平台后首先遇到什么明显的地形变化？','大陆架 → 大陆坡 → 深海平原',
 ['进入较陡的大陆坡','立即登上洋中脊','直接到达海沟最深处'],
 '海床高低起伏，大陆架与大陆坡的坡度差别明显。洋中脊是海底山系，海沟是深而狭长的凹地。本图为多种海底地形的综合示意。',
 first=7,layers=False,track=path,trackBase=round(a0,6),controls=[slide('survey','船只位置',69),slide('opacity','海水不透明度',26,'%',8,76)],presets=[['近岸浅海',dict(survey=2,part=0)],['大洋中脊',dict(survey=53,part=3)],['海沟探测',dict(survey=85,part=4)]],steps=['先从正面找到海面，依次追踪海底地形。','拖动科考船，比较测深线的长短。','降低海水不透明度，转到上方看海沟和洋中脊。'],hint='拖动科考船测深 · 旋转观察地形 · 点击海底看名称')
 o.export()


# LANDMARKS
if __name__=='__main__':
 for f in [loessGully, raisedBed, riceSteps, atoll, lunarClock, mangroveTide, mountainRail, oceanFloor]:
  if active(f.__name__):f()
 publish('geo','RegionalGallery','series-')

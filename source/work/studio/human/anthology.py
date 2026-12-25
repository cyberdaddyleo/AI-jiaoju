"""Sets for the anthology, assembled per passage in frontispiece.js.
Run with Blender from the studio folder or use -- --export-only to bake GLB.
Coordinates are Z up. All pieces have their local centre at the ground plane.
"""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent/'life')]
from diorama import *
from shanshui import *
import shanshui as sceneArt, diorama as engine
from nature import pose,sweep,bevel,arc3,cursor
engine.D=here
meta={};titles={}
def begin(name,title):
 global slug
 slug=name;start(slug);titles[name]=title
 meta[name]={'view':[.14,.56,1],'height':1,'parts':[]}
 sceneArt.desc={'shadows':[]}
def done():
 # The GLB contains parts in assembly coordinates. The .blend is a parts tray,
 # with each group separated for comfortable editing.
 bake()
 objects=A.collection.objects
 count=len(objects);columns=math.ceil(sqrt(count*1.35))
 for j,ob in enumerate(objects):
  b=[Vector(v) for v in ob.bound_box]
  meta[slug]['parts'].append(ob.name[len(slug)+1:])
  side=9.2/columns
  ob.scale*=min(side*.87/max(ob.dimensions),.84)
  ob.location=Vector((((j%columns)-(columns-1)*.5)*side,(math.ceil(count/columns)*.5-.5-int(j/columns))*side,.1))-sum(b,Vector())*ob.scale.x/8
def willows():
 sweep([(0,0,0,.169),(-.09,0,.56,.13),(.058,-.021,1.09,.1),(.414,0,1.53,.063),(.552,0,1.767,.033)],'73513c',10)
 for j in range(10):
  a=j*2.4;w=.574+.19*sin(j*.79);x=.203+w*cos(a);y=w*.836*sin(a);h=1.691+.43*cos(j*.851)
  sweep([(.089,0,1.089,.065),(.121+.55*x,.48*y,h-.19,.05),(x,y,h,.016)],'815738',7)
  for l in range(6):
   s=a+l*.176;u=x+l*.04*cos(s);v=y+l*.04*sin(s)
   length=R.uniform(.61,1.42);pts=[(x,y,h)]
   for i in range(1,7):
    k=i/6;pts.append((u+sin(k*3)*.12+.115*k,v+.17*sin(k*3)*cos(a),h+.04-length*k))
   path(pts,.012,['45793c','679736'][j%2],5)
   for i,(px,py,pz) in enumerate(pts[1:]):leafShape((px,py,pz),(px+.11*(-1)**(i+l),py+.04,pz-.204),.046,['9fc648','60973b','78b448','426c37'][(i+j+l)%4],1.47)
def wildgoose():
 for i in [-1,1]:
  tube((-.086*i,-.025,.015),(-.107*i,0,.203),.023,'c87532',n=7)
  tube((-.113*i,-.057,.032),(-.105*i,.043,.032),.028,'f4b941',n=8)
 ball(0,0,.349,.406,.244,.251,'f3e6c7',16,9)
 ball(.247,0,.616,.223,.197,.219,'f8edcf',16,10)
 for i in [-1,1]:
  ball(.319,i*.171,.631,.045,.031,.046,ink)
  ball(-.088,.171*i,.366,.322,.109,.16,'765139')
  for j in range(4):leafShape((.113-j*.062,.212*i,.458),(-.31-j*.067,.232*i,.317+j*.057),.093,'473b31' if j%2 else '967552',.18)
  tube((.129,i*.178,.676),(.31,i*.177,.682),.024,'49362c',n=7)
 tube((.386,0,.603),(.581,0,.559),.059,'d69034',.018,8)
 for j in range(3):leafShape((-.162,(j-1)*.085,.279),(-.667,(j-1)*.117,.461),.067,'443629',1.432)
def land():
 begin('rivermark','江岸 · 草木与山河')
 for j,(name,col,rim) in enumerate([('stream','50b8b9','225363'),('tide','378999','163b58'),('inkwater','375577','163b52'),('frost','9aceda','32536d'),('earth','84ad58','446254'),('sand','e1ae5d','845b36'),('dusk','bd8a4f','703c2c'),('snow','dfefee','61717a'),('floor','cb905b','6e392c')]):
  G(name)
  for za,zb,u,v,c in [(-.477,-.38,.89,.959,'193746'),(-.38,-.306,.958,.99,rim),(-.306,-.263,.992,.997,'e7b363'),(-.263,-.061,.997,1,rim),(-.061,0,1,.99,col)]:
   ringmesh([contourLoop(3.797*u,2.481*u,za,.693,54),contourLoop(3.797*v,2.481*v,zb,.693,54)],c,True)
  if j<4:
   for i in range(38):
    x=R.uniform(-3.26,3.26);y=R.uniform(-2.22,2.11)
    if (abs(x)/3.34)**2.61+(abs(y)/2.27)**2.61>.958:continue
    ball(x,y,.002,R.uniform(.08,.37),.01+.022*R.random(),.007,['9be2dc','73cccc','92adbb','cdf2ee'][j],8,4)
  if j==8:
   for k in range(-5,6):
    y=.399*k
    box(0,y,.007,7.31*(1-(abs(y)/2.42)**2.89)**.346,.017,.015,'aa693e')
 for j,n in enumerate(['bank','icebank','sandbank','nightbank','meadow','trail']):
  G(n);bed(0,0,1.264,1,.208,j)
  for i in range(6):
   a=2.359*i;stone(1.082*cos(a),.927*sin(a),.082,.46+.129*(i%3),1 if j==1 else 2 if j==3 else 0)
 for j,n in enumerate(['hill','mist','nightpeak','ochre','bluehill']):
  G(n);rockspire(0,0,0,1,1.5,j)
  rockspire(-.514,.059,0,.464,.962,j)
  if j!=2:rockspire(.677,-.009,0,.485,.779,j)
 for j,n in enumerate(['plum','maple','green','orange','darkleaf']):
  G(n);blossom(0,0,0,1.47,j)
 G('reeds')
 for j in range(7):rush(.257*(j-3),.15*sin(j*2.4),0,.95+.481*(j%3),True)
 G('waterfowl');wildgoose()
 G('willow');willows()
 G('lotus')
 for i in range(10):duckweed(cos(i*2.4)*sqrt(i/13),sin(i*2.4)*.73*sqrt(i/13),.929+.16*(i%3),i in[0,6])
 G('bamboo');bamboo(0,0,0,1.129,n=9)
 G('pine');pine(0,0,0,1.12,False)
 G('rock')
 for j in range(4):stone(.44*(j-2),.211*sin(j),0,.733+.26*(j%2))
 G('sun');sun(0,0,0,.595,'fc9b27')
 G('moon');sun(0,0,0,.591,moon=True);arc(0,.044,0,.584,.583,.038,'e6bb6c')
 G('cloud');haze(0,0,0,.928,'e3edf2')
 G('flock');birds(0,0,0,1.15)
 G('herbs')
 for j in range(7):
  x=.26*(j-3);y=sin(j*2.17)*.264;z=.412+.25*R.random()
  rush(x,y,0,.917)
  tube((x,y,0),(x,y,z),.017,moss,n=6)
  for k in range(9):
   a=tau*k/9
   leafShape((x,y,z),(x+.221*cos(a),y+.221*sin(a),z+.09),.08,'ffce50',a+pi/2)
  ball(x,y,z+.05,.085,.084,.052,'e77722',9,5)
 G('fallen')
 for j in range(13):
  a=j*2.45;x=R.uniform(-1,1);y=R.uniform(-.51,.51)
  leafShape((x,y,.008),(x+.153*cos(a),y+.137*sin(a),.022),.068,['ae3920','ffc03f','cf6228'][j%3],a+pi/2)
 done()
def junk():
 for i,(z1,h1,d1,z2,h2,d2,c) in enumerate([(.008,.793,.211,.21,1.179,.421,'73402b'),(.21,1.179,.421,.362,1.327,.472,'9d4627'),(.362,1.327,.472,.399,1.339,.484,'ecc16e')]):
  ringmesh([[(h*cos(t),d*sin(t),z+z*.489*cos(t)**6)for t in np.arange(28)*tau/28]for z,h,d in[(z1,h1,d1),(z2,h2,d2)]],c,True)
 cyl(-.12,0,1.42,.029,2.311,'66351f',.019,10)
 box(-.756,.037,.637,.537,.654,.438,'a3602e',.043)
 box(-.756,.037,.897,.717,.758,.133,'374750',.036)
 for i in range(6):
  x=-.89+.056*i;z=.783+i*.264;w=1.463-.073*i
  l=[]
  for j in range(11):
   u=j/10;xx=x+w*u;yy=-.242*sin(u*pi)-.057;h=z+.14*(u-.5)
   l.append((xx,yy,h));l.append((xx+.056,yy,h+.264))
  geo(l,[f for j in range(0,20,2) for f in[(j,j+2,j+3,j+1),(j,j+1,j+3,j+2)]],'ffebb2' if i%2 else 'fcdfa1')
  path(l[::2],.016,'b56b34',6)
 for j in range(2):
  y=.41*(-1)**j
  tube((-.12,0,2.55),(1.094,y*.52,.51),.008,oak,n=6)
  for i in range(7):
   x=-.739+.245*i;cyl(x,y*sqrt(1-x*x*.565),.563,.027,.362,walnut,n=6)
  path([(x,y*sqrt(1-x*x*.565),.733)for x in np.arange(-.844,.83,.19)],.024,'b34c26',6)
def hut():
 box(0,0,.711,2,1.42,1.422,'f4debd',.052)
 for i in range(9):box(-.884+i*.219,-.722,.74,.029,.044,1.43,'b38454')
 for x in [-.526,.492]:
  box(x,-.761,.63,.574,.063,1.21,walnut)
  box(x,-.801,.813,.494,.039,.593,'be8750')
  for i in range(4):box(x-.189+i*.122,-.843,.84,.032,.04,.56,'664331')
  box(x,-.851,.858,.54,.023,.04,walnut)
 for x in [-1,1]:cyl(x,-.742,.79,.071,1.59,'885331')
 for sign in [-1,1]:
  a=cursor();box(0,0,0,2.497,1.376,.193,'a7692b',.059)
  pose(a,(0,sign*.512,1.693),(-sign*.623,0,0))
  for j in range(35):
   x=-1.207+j*.071
   tube((x,0,2.144),(x,1.085*sign,1.29+.082*R.random()),.049,['e7b654','d79c43','dda859','ca8240'][j%4],n=7)
 tube((-1.227,0,2.152),(1.227,0,2.152),.093,'905a38')
def horse():
 for i in [-1,1]:
  for j in [-1,1]:
   u=.45*i
   sweep([(u+.102*j,.16*j,.049,.063),(u,.193*j,.507,.077),(u,.131*j,.88,.147)],'995032',9)
   cyl(u+.102*j,.16*j,.052,.087,.094,'2c3634',n=8)
 ball(0,0,.85,.746,.311,.356,'ac603b',16,9)
 sweep([(.398,0,.811,.242),(.645,0,1.323,.177),(.654,0,1.483,.129)],'aa5533')
 ball(.841,0,1.386,.325,.174,.194,'a15d3c',13,7)
 ball(1.069,0,1.298,.171,.181,.112,'533c32',10,7)
 for j in [1,-1]:
  ball(.845,j*.153,1.443,.043,.024,.041,black)
  tube((.597,.081*j,1.508),(.524,.155*j,1.769),.084,'713821',.007,8)
  box(0,j*.279,.898,.514,.055,.456,red,.043)
 sweep([(-.61,0,.986,.096),(-.8,0,.745,.105),(-.828,-.043,.473,.11),(-1.068,0,.262,.037)],'39291e')
 for i in range(7):ball(.305+i*.041,0,1.05+i*.078,.115,.158,.153,'473126',8,5)
 box(-.026,0,1.199,.621,.583,.086,red,.044)
def gateWall():
 box(0,0,.834,3.23,.38,1.584,'c18650',.042)
 for i in [-1,1]:
  for j in range(4):box(i*1.046,-.205,.17+.397*j,1.199,.026,.351,'a75a35',.02)
 box(0,-.224,.496,.916,.122,1,'6b3625')
 disc(0,-.224,1.008,.455,.122,'6b3625')
 for j in range(9):box(-1.404+.348*j,0,1.707,.237,.399,.29,'bd7546',.024)
 for i in [1,-1]:
  box(.241*i,-.31,.562,.431,.082,1.098,'96311e')
  for j in range(3):disc(.161*i,-.36,.267+.311*j,.046,.045,'edbc5c')
 box(0,0,2.089,1.306,.771,.693,'b54127',.022)
 for i in [-1,0,1]:box(.383*i,-.39,2.114,.24,.031,.376,'472818')
 roof(0,0,2.448,1.883,1.297,.537,'4e5050','9b8261')
def south():
 begin('veranda','楼阁 · 车马与行舟')
 G('junk');junk()
 G('raft');boat(0,0,1,False)
 G('boat');boat(0,0,1)
 G('bridge');archedBridge(0,0,0)
 G('shack');hut()
 G('redhall');pavilion(0,0,0,.825,2)
 G('hall');pavilion(0,0,0,.895,1,False,'234345','6e3a28')
 G('bower');pavilion(0,0,0,.89)
 G('pass');gateWall()
 G('cart');carriage(0,0,0,1)
 G('pony');horse()
 G('elder');scholar(0,0,0,1.32,'2e6163',0,2)
 G('poet');scholar(0,0,0,1.32,'c74b28',0,0)
 G('guest');scholar(0,0,0,1.32,'f6e5b0',0,1)
 G('table');writingDesk(0,0,0,1)
 G('seat');seat(0,0,0,1)
 G('screen')
 for i in range(2):
  a=cursor();box(0,0,1.01,1.5,.16,2.02,'7a3625',.026);box(0,-.087,1.108,1.371,.064,1.63,'ffe1aa',.011)
  for j in range(5):box((j-2)*.248,-.127,1.155,.032,.041,1.517,'8c432a')
  for j in range(4):box(0,-.136,.51+j*.395,1.39,.041,.043,'8c432a')
  pose(a,((i-.5)*1.433,0,0),(0,0,(1-2*i)*.231))
 G('fence')
 for i in range(8):
  x=(i-3.5)*.364;h=.579+.153*R.random()
  box(x,.096*cos(i),h*.5,.112,.131,h,'b1733e',.022)
 for j in range(2):box(0,0,.225+.221*j,2.912,.118,.085,'916031')
 G('fire')
 for k in range(6):
  a=k*2.39
  u=.251*cos(a);v=.251*sin(a)
  tube((u,v,.104),(.057*cos(a),.051*sin(a),.436),.079,'653420',.053,7)
  sweep([(u,v,.332,.125),(u*.88,v*.86,.56,.094),(u*.237+.13,v*.124,.677+.43*R.random(),.01)],['ef4924','ff861c','ffc641'][k%3],8)
 for i in range(5):ball(.125*sin(i),.176*cos(i),1.16+.178*i,.171+.051*i,.218,.216+.05*i,['7d6454','9a8268','b5a48f','ccbfaa','dac9af'][i],9,5)
 G('woods')
 for i in range(4):pine((i-1.5)*.529,.32*sin(i*2.4),0,.74+.125*(i%3))
 G('winter')
 for i in range(3):pine((i-1)*.581,.31*sin(i*2.4),0,.78+.124*(i%3),True)
 G('road')
 for i in range(14):box(.291*sin(i*.41),-1.636+.25*i,.029,.991,.243,.056,['ccb37e','be9863','d6be8f'][i%3],.027,-.388*cos(i*.41))
 G('river')
 for i in range(1):
  rows=[]
  for j in range(53):
   v=j/52
   rows.append([((2*v-1)*3.751,.338*sin(v*7.123+.723)+(k-.5)*(.611+.397*v),.015+.007*i)for k in[0,1]])
  for a,b in zip(rows[:-1],rows[1:]):geo([a[0],b[0],b[1],a[1]],[(0,1,2,3)],'50aec5')
 G('loom')
 for i in [-1,1]:
  for j in [-1,1]:
   box(i*.819,j*.32,.92,.126,.142,1.846,'864626',.024)
   box(i*.819,0,j*.86+1.066,.147,.894,.176,oak,.026)
  box(0,.214,i*.68+1.061,1.798,.13,.187,'a55b27',.024)
  tube((-.849,-.319,.571*i+1.03),(.851,-.318,.571*i+1.03),.114,'cb8750')
 for i in range(19):
  x=-.648+i*.072
  box(x,-.281,1.02,.045,.034,1.193,'ffce86' if i%2 else 'f6ead2')
 for i in range(9):box(0,-.325,.437+.078*i,1.32,.068,.065,[red,'df903e','b43922'][i%3])
 G('standard')
 cyl(0,0,1.39,.041,2.736,walnut)
 cyl(0,0,2.842,.087,.219,gold,.008,9)
 for i in range(7):box(.076+.132*i,-.111*sin(i*.924),2.168+.026*cos(i),.154,.059,.872,red,.017)
 disc(.407,-.164,2.168,.144,.048,gold)
 G('moonDoor')
 for s in [-1,1]:
  box(s*1.794,0,.937,.931,.227,1.873,linen,.058)
  box(s*1.794,0,1.931,1.025,.383,.113,deep)
 for k,c in [(.18,'985231'),(.1,'f3ca87'),(.070,'a74425')]:arc(0,0,1.202,1.295,1.291,k,c,0,-pi*.647,pi*1.61,44)
 G('railcar')
 for j in [-.69,.676]:
  for k in [-1,1]:
   disc(j,.437*k,.337,.343,.144,'243444')
   disc(j,.524*k,.337,.206,.073,red)
   disc(j,.568*k,.337,.078,.069,gold)
 box(0,0,.68,2.359,.989,.223,'303e41',.066)
 box(0,0,1.283,2.224,1.034,1.199,'2b6557',.089)
 box(0,0,1.938,2.379,1.164,.231,'274552',.109)
 for j in range(4):box(-.789+.527*j,-.521,1.438,.406,.052,.515,'ffd88e',.025)
 box(0,-.534,1.04,2.217,.04,.056,'e8b745')
 for i in [0,1]:box(0,(i-.5)*.86,.061,3.619,.084,.113,'4b4c49')
 done()
def manuscripts():
 for j,(col,angle) in enumerate([('315971',-.111),('ad3b24',.089),('288377',-.068),('e7a548',.057)]):
  z=.047+.222*j;a=cursor()
  for h in [.012,.2]:box(0,0,z+h,1.51,1.143,.044,col,.017)
  box(0,0,z+.112,1.462,1.083,.173,'ffedc5',.014)
  box(-.722,0,z+.117,.121,1.127,.211,col,.024)
  box(.457,0,z+.227,.231,.756,.013,'fef2cf')
  for i in range(5):box(.457,-.253+i*.123,z+.236,.072,.066,.014,'563321')
  for i in range(4):box(-.69,(i-1.5)*.251,z+.107,.193,.036,.264,'f0cc8f',.012)
  pose(a,(0,0,0),(0,0,angle))
def pipa():
 a=cursor()
 for j,c in enumerate(['9d4226','ffbf63','ed9435']):
  f=j*.039
  rows=[]
  for z,w in[(.176,.091),(.215,.263),(.361,.409),(.637,.466),(.771,.412),(1.05,.261),(1.221,.169),(1.487,.119)]:
   rows.append([((w-.016*j)*cos(t),-.042*j+.121*sin(t),z)for t in np.arange(26)*tau/26])
  ringmesh(rows,c,True)
 box(0,0,1.667,.183,.174,1.08,'a35426',.066)
 box(0,-.083,1.556,.157,.091,.825,'683523',.031)
 for j in range(10):box(0,-.169,.894+.101*j,.266-j*.011,.086,.033,'efcc88')
 box(0,-.207,.437,.289,.059,.066,walnut)
 for i in range(4):
  u=(i-1.5)*.041
  tube((u,-.236,.479),(u,-.171,1.996),.006,'fcf3d6',n=6)
  tube((0,0,1.866+i*.093),(.197*(-1)**i,0,1.866+i*.093),.04,walnut,.052,7)
 pose(a,(.2,0,-.096),(0,-.199,0))
 box(0,0,.065,1.01,.541,.118,'8d5325',.038)
def tea():
 for i in range(3):
  x=(i-1)*.543
  cyl(x,-.357,.078,.134,.126,'a76432',.183)
  cyl(x,-.357,.172,.183,.082,'e1b670',.195)
  cyl(x,-.357,.218,.171,.022,'8c3720')
 ball(-.037,.124,.398,.458,.378,.376,'306c6f',22,12)
 cyl(-.037,.124,.751,.274,.079,deep,.212)
 ball(-.037,.124,.837,.097,.098,.076,honey,11,7)
 arc(-.407,.124,.465,.286,.238,.055,jade)
 sweep([(.173,.124,.387,.181),(.502,.124,.432,.151),(.612,.124,.675,.079),(.838,.129,.739,.056)],'36787a')
 bevel(0,0,.028,1.942,1.267,.05,.183,walnut)
def schoolMic():
 cyl(0,0,.093,.401,.178,'273c51',.365)
 cyl(0,0,.528,.065,.782,'ba7936')
 for i in [-1,1]:
  box(i*.344,0,1.169,.078,.125,.686,'18283d',.034)
  cyl(i*.344,0,1.526,.061,.057,bronze)
  tube((0,0,.812),(.369*i,0,.812),.046,'213347')
 bevel(0,0,1.501,.54,.48,1.168,.206,'dea249',.11)
 for i in range(8):box(0,-.231,1.256+i*.083,.393,.073,.037,'3c4040',.015)
 disc(0,-.233,1.058,.073,.073,red)
def scholarSet():
 begin('inkstone','书案 · 舞台与文房')
 G('books');manuscripts()
 G('pipa');pipa()
 G('teacups');tea()
 G('mic');schoolMic()
 G('penstand')
 cyl(0,0,.469,.31,.935,walnut,.32)
 for i in range(16):
  a=i*pi/8
  cyl(.309*cos(a),.309*sin(a),.463,.059,.898,oak if i%3 else bronze,n=9)
 for j in [.098,.803]:cyl(0,0,j,.379,.069,'c28a3d')
 for i in range(5):
  a=i*2.4;x=.456*cos(a);y=.441*sin(a);z=1.588+.18*(i%3);r=(x,y,z);q=(1.028*x,1.028*y,z+.15);v=(1.23*x,1.23*y,z+.5)
  tube((0,0,.318),r,.05,['a53725',ink,walnut][i%3]);tube(r,q,.063,gold)
  sweep([(*q,.061),(1.139*x,1.139*y,z+.323,.112),(*v,.007)],'252b27' if i%3 else cream)
 G('quill')
 scrollArt(0,0,.039,1.92)
 tube((-.335,-.69,.13),(.631,.317,.13),.068,red)
 tube((-.335,-.69,.13),(-.582,-.883,.13),.081,ink,.004)
 G('letter')
 box(0,0,.102,1.692,1.132,.137,'faebca',.044)
 for i in [-1,1]:beam((.832*i,.529,.166),(0,-.163,.176),.02,.034,'b97c3e')
 cyl(0,-.166,.21,.198,.124,'bb3020')
 cyl(0,-.166,.28,.117,.029,'e2a141',n=6)
 G('lamp')
 for j,(z,r,h,t,c) in enumerate([(.076,.411,.125,.416,ink),(.181,.339,.097,.302,honey),(.598,.245,.768,.379,'ffb13e'),(1.022,.409,.116,.42,red),(1.12,.269,.091,.161,ink)]):cyl(0,0,z,r,h,c,t,12)
 for j in range(8):
  a=pi*j*.25;tube((.259*cos(a),.259*sin(a),.196),(.39*cos(a),.39*sin(a),.991),.029,'a44a23',n=8)
 arc(0,0,1.18,.245,.27,.029,'744423')
 G('candle')
 cyl(0,0,.054,.47,.109,'a5632f',.517)
 cyl(0,0,.579,.174,1.072,'dc542e')
 cyl(0,0,1.146,.024,.171,ink)
 sweep([(0,0,1.14,.044),(.066,0,1.264,.135),(.087,0,1.384,.097),(.013,0,1.612,.002)],'ffbd25')
 G('perfume')
 for i in range(2):
  x=(i-.5)*.454;h=.848+.337*i
  cyl(x,0,h*.355,.221,h*.692,'21867d' if i else 'e99626',.239,16)
  cyl(x,0,h*.794,.239,h*.252,'21756a' if i else 'dc821c',.071,16)
  cyl(x,0,h*.956,.108,.152,'e5af42')
  box(x,-.241,h*.389,.147,.049,.243,'fff4d2')
 G('penknife')
 bevel(0,0,.074,1.77,.672,.147,.126,walnut)
 box(.292,0,.245,.969,.085,.326,'98b2b8',.034)
 box(.307,0,.111,.961,.093,.048,'e5f3ec')
 box(-.471,0,.323,.681,.132,.168,red,.041)
 disc(-.431,-.069,.323,.04,.021,honey)
 G('fan')
 for i in range(25):
  a=.124+i*.12
  def p(w,phi=a):return w*cos(phi),.0022*i,.11+w*sin(phi)
  tube((0,0,.121),p(1.482),.024,'aa7642',n=7)
  if i:
   geo([p(.579),p(1.445),p(1.445,a-.12),p(.579,a-.12)],[(0,1,2,3),(0,3,2,1)],['ffd99d','fdf1d7','ffefc8'][i%3])
   tube(p(1.151),p(1.151,a-.12),.022,red,n=6)
 disc(0,-.03,.114,.12,.178,honey)
 G('stage')
 curtains(0,.437,3.814,2.68,'ad331f')
 box(0,0,.132,4,1.612,.225,wood,.063)
 G('speech');rostrum(0,0,0,1)
 G('camera')
 bevel(0,0,.586,1.816,.635,1.117,.122,'213345')
 box(0,0,.811,1.847,.646,.226,'d6e4dc',.053)
 box(.5,0,1.173,.593,.546,.152,'314459',.043)
 for i,(r,c) in enumerate([(.471,black),(.397,'98aba8'),(.337,'193649'),(.213,'2a5f71')]):disc(0,-.316-i*.084,.52,r,.198,c)
 disc(-.108,-.727,.637,.068,.031,ice)
 cyl(-.495,0,1.192,.143,.126,red)
 G('report')
 for j in range(3):
  a=cursor();box(0,0,0,1.753,1.397,.082,linen,.027)
  box(-.202,.531,.049,1.071,.089,.018,red)
  for i in range(5):
   box(.273,.283-i*.167,.039,.929-.037*(i%3),.066,.027,deep)
  box(-.474,-.031,.049,.487,.815,.042,'729fa4')
  pose(a,(0,0,.067+j*.131),(0,0,-.119+j*.167))
 G('chart')
 bevel(0,0,.089,1.957,1.013,.178,.23,ink)
 for i in range(4):
  x=(i-1.5)*.423;h=[.68,1.01,.806,1.531][i]
  bevel(x,0,h*.5+.181,.334,.627,h,.09,[jade,red,gold,deep][i])
 G('glass')
 arc(.051,0,1.088,.695,.695,.091,'a36b2d')
 arc(.051,0,1.088,.637,.637,.041,gold)
 disc(.04,0,1.09,.594,.068,'92d5dc',38)
 arc(.04,-.048,1.09,.455,.455,.033,'dcfbf4',0,.457,1.79)
 tube((-.329,0,.571),(-.966,0,.065),.107,walnut)
 G('bloom');pots(0,0,0,1.47)
 G('balance')
 cyl(0,0,.116,.57,.193,'75452d',.501)
 cyl(0,0,1.11,.069,2.049,'b17431')
 ball(0,0,2.126,.133,.131,.138,gold)
 for x in [-.869,.869]:
  for j in [0,1,2]:
   a=j*tau/3;tube((x,0,1.915),(x+.51*cos(a),.506*sin(a),.77),.018,bronze,n=6)
  cyl(x,0,.697,.247,.18,'d08630',.55)
  cyl(x,0,.798,.551,.039,gold)
 tube((-.902,0,1.928),(.902,0,1.928),.064,dark)
 G('satchel');satchel(0,0,0,1.34,'2b7b78')
 G('clock');clock(0,0,.67,1.66)
 G('bug')
 for i in [-1,1]:
  ball(i*.245,0,.387,.283,.672,.295,red,15,9,False,-.07*i)
  for j in range(3):
   y=.36*(j-1)
   tube((.187*i,y,.25),(.657*i,y+.117*(j-1),.068),.049,ink,n=7)
   ball(.26*i,y,.655-.048*abs(j-1),.082,.091,.029,black)
  ball(.116*i,-.74,.487,.047,.049,.049,snow)
 ball(0,-.572,.394,.28,.23,.214,black,13,6)
 G('sign')
 for x in [-.561,.561]:
  cyl(x,0,.718,.065,1.407,walnut)
 box(0,0,1.451,1.937,.155,1.081,oak,.037)
 for j in range(3):
  a=cursor();box(0,0,0,.519,.084,.791,cream,.026)
  for k in range(3):box(0,-.044,.144-k*.137,.367 if k!=2 else .259,.023,.05,jade if k else red)
  disc(0,-.067,.321,.051,.031,red)
  pose(a,((j-1)*.589,-.076,1.449),(0,(-1)**j*.074,0))
 done()
def travel():
 begin('journeys','器物 · 城镇与远行')
 G('villa')
 box(0,0,.886,2.415,1.613,1.742,'ad6545',.025)
 for i in [-1,1]:
  base=cursor();box(0,0,0,2.825,1.196,.185,deep,.062)
  pose(base,(0,i*.473,2.091),(-i*.531,0,0))
  for k in [-1,0,1]:
   v=(-.773+.705*(i+1)/2)
   x=.862*k;h=.53+.798*(i+1)/2
   box(x,-.811,h,.478,.097,.572 if k or i==1 else 1.105,'f1d9ac',.038)
   box(x,-.864,h,.327,.075,.463 if k or i==1 else .964,'355760' if k or i==1 else '5f382c',.012)
   for j in [-1,1]:
    box(x,-.916,h,.329 if j==1 else .034,.05,.036 if j==1 else .479,'eecba0')
  box(i*.927,.367,2.279,.25,.363,.911,'ba684c',.03)
  box(i*.927,.367,2.787,.325,.412,.17,cream,.022)
 for k in range(3):box(0,-.985+.126*k,.036+.087*k,1.016-.1*k,.529,.117,'a99370')
 G('rickshaw')
 for i in [-1,1]:
  y=.548*i
  arc(0,y,.598,.596,.597,.046,'293137')
  arc(0,y,.598,.531,.531,.016,honey)
  disc(0,y,.598,.128,.176,'4b5a5c')
  for j in range(16):
   a=j*tau/16;tube((0,y,.601),(.533*cos(a),y,.601+.535*sin(a)),.016,'725738',n=7)
  tube((-.47,y,.748),(1.855,y*.694,.935),.038,'99361c',n=9)
  tube((1.755,y*.706,.927),(2.129,y*.67,.957),.051,'593729',n=9)
  box(.646,y*.79,.357,.066,.072,.704,'6d4427')
  for t in [-1,1]:tube((-.457,y*.741,.754),(-.343+t*.394,y*.714,2.069),.026,'363335')
 box(0,0,.784,1.197,.917,.269,'9e381f',.044)
 box(-.128,0,.982,.853,.872,.198,walnut,.085)
 box(-.484,0,1.276,.185,.895,.678,'b84c2b',.064)
 box(-.278,0,2.064,1.171,1.177,.153,'2a4144',.061)
 box(.631,0,.574,.328,.838,.063,ink)
 G('sub')
 ball(0,0,.498,1.501,.514,.519,'264955',24,13)
 for x in [-.44,.462]:
  tube((x,0,.5),(x+.127,0,.499),.491,'c58b42',.491,28)
 for j in range(5):
  x=-.842+.413*j;y=-.511*sqrt(1-(x/1.519)**2)
  disc(x,y,.561,.139,.082,'dc914a');disc(x,y-.041,.561,.103,.068,'72dce6')
 cyl(-.326,0,1.102,.336,.394,deep);cyl(-.326,0,1.323,.341,.069,gold)
 path([(-.336,0,1.346),(-.336,0,1.574),(-.197,0,1.574)],.051,'463622')
 for i in [-1,1]:
  beam((-1.221,0,.515),(-1.432,0,.488+.449*i),.057,.229,'1d3c49')
  ball(-1.589,0,.482+.211*i,.064,.087,.235,'e2a349')
 G('vessel')
 for i in range(2):
  x=-.537+.971*i;z=.674+.232*i
  cyl(x,0,.174*z,.279,z*.328,'905026',.416,18)
  cyl(x,0,.616*z,.416,z*.562,'d6a363' if i else jade,.361,18)
  cyl(x,0,z,.387,z*.277,walnut,.187,18)
  cyl(x,0,z*1.199,.189,.169,'ad762f')
  cyl(x,0,z*1.321,.18,.058,gold)
  cyl(x,0,z*1.359,.144,.018,ink)
 G('cash')
 for j in range(3):
  for i in range([6,3,8][j]):
   x=(j-1)*.677;y=-.303*(j%2)
   cyl(x,y,.054+i*.105,.349,.091,honey if i%2 else gold)
   box(x,y,.104+i*.105,.178,.173,.051,walnut,.025)
 G('leafcase')
 for j in range(7):
  x=(j-3)*.17;box(x,.05,.484,.164,.413,.949-.028*j,['315f5f','d5582a','d5962f','30455e'][j%4],.011)
  for k in [0,1]:box(x,-.163,.175+.486*k,.144,.034,.052,cream)
 box(0,0,.079,1.386,.617,.109,wood)
 G('drum')
 cyl(0,0,.571,.516,.889,red,.594,24)
 cyl(0,0,1.046,.611,.075,cream)
 cyl(0,0,.123,.563,.088,'875828')
 for j in range(14):
  a=j*tau/14
  ball(.59*cos(a),.59*sin(a),.94,.042,.042,.044,gold,6,5)
 tube((-.769,.25,1.156),(.331,-.128,1.133),.041,walnut,n=9)
 tube((-.548,-.437,1.174),(.352,.158,1.184),.042,walnut,n=9)
 G('carp')
 ball(0,0,.412,.763,.279,.372,'eb6127',16,8)
 for i in [-1,1]:
  ball(.461,i*.217,.526,.089,.062,.095,snow)
  ball(.49,i*.255,.529,.048,.047,.054,ink)
  leafShape((.173,i*.188,.376),(-.239,i*.533,.277),.151,'e7b436',.681)
  beam((-.592,0,.393),(-1.001,0,.407+i*.343),.085,.21,'ef8b39')
 for j in range(3):
  x=-.321+j*.273
  ball(x,0,.445,.113,.268,.352,'f7e4ad',12,6)
 G('sheep')
 for i in [-1,1]:
  for j in [-1,1]:cyl(.312*i,.174*j,.19,.048,.331,'473c34')
 for j in range(10):ball(.367*sin(j*2.43),.141*cos(j*2.429),.51+.136*sin(j),.278,.213,.241,'fcf3db')
 ball(.558,-.06,.589,.236,.251,.222,'7e593c')
 for j in [-1,1]:
  ball(.671,-.058+.19*j,.659,.051,.049,.055,ink)
  ball(.427,.236*j,.692,.141,.131,.072,'392921')
 G('blade')
 box(0,0,.113,2.331,.73,.211,'713e29',.067)
 for i in [-1,1]:box(.761*i,0,.309,.177,.181,.437,red)
 box(.241,0,.506,1.837,.097,.153,'bcd4da',.048)
 box(-.671,0,.482,.072,.236,.479,honey)
 box(-.94,0,.501,.559,.18,.195,'882924',.067)
 G('chime')
 for i in [-1,1]:box(.842*i,0,.699,.126,.147,1.344,'7a3023')
 box(0,0,1.428,2.107,.221,.149,'973820',.045)
 for j in range(4):
  x=(j-1.5)*.41;h=.497+.125*j
  cyl(x,0,1.181,.029,.449,walnut)
  cyl(x,0,1-.396*h,.197,h,'526e56',.139,14)
  cyl(x,0,1-.849*h,.209,.103,gold)
 G('wheat')
 for j in range(15):
  x=R.uniform(-.743,.743);y=R.uniform(-.433,.434);z=R.uniform(.589,.986)
  tube((x,y,0),(x+.066,y,z),.019,'9a9343',n=6)
  for i in range(7):
   ball(x+.066+.047*(-1)**i,y,z-.154+i*.058,.066,.042,.064,['ebac31','d18929','ffcc6b'][j%3],7,5)
 G('fruit')
 cyl(0,0,.174,.401,.281,walnut,.564,18)
 for k in range(8):
  a=k*2.4;w=.335 if k<6 else .133
  ball(w*cos(a),w*sin(a),.338+.205*(k>5),.179,.173,.174,['f1890c','ffac21','e9650b'][k%3])
 G('rainshade');parasol(0,0,0,1.114,'b43c2e','fed492')
 G('smoke')
 cyl(0,0,.161,.41,.31,'b57549',.28,12)
 sweep([(.016,0,.27,.098),(.035,0,.476,.084),(.023,0,.975,.079),(.026,0,1.369,.091),(.027,0,1.944,.107),(.066,0,2.349,.124),(.079,0,2.641,.094),(.039,0,2.986,.048),(.053,0,3.136,.011)],'736052')
 G('bare')
 sweep([(0,0,.026,.236),(.179,0,.869,.156),(-.171,0,1.738,.117),(-.169,0,2.419,.03)],'533424',9)
 for k in range(7):
  x=.916*(-1)**k;y=sin(k*2.4)*.572;z=1.54+.156*k
  sweep([(.166-k*.053,0,.879+k*.169,.079),(.344*x,.191*y,z-.412,.066),(.718*x,.738*y,z-.449,.05),(x,y,z,.007)],'583b26',8)
  tube((.718*x,.738*y,z-.449),(x*1.309,y,z-.169),.043,'694431',.006,n=7)
 path([(.169*cos(j),.17*sin(j),.118*j)for j in np.arange(1,16,.41)],.019,'b06c38',6)
 G('crows');birds(0,0,0,.962,'2e2b35')
 G('wreck')
 for j in range(5):
  x=-.732+j*.254
  box(x,0,.063+j*.034,.239,.562,.256,'75442b')
 for i in [-1,1]:
  beam((-.77,.281*i,.033),(.646,.281*i,.427),.089,.205,'8b4d29')
  for j in range(4):
   u=-.466+j*.257
   beam((u,.273*i,.008),(u+.015,.373*i,.16+j*.144),.06,.064,'533527')
 tube((-.266,0,.038),(.507,-.077,.693),.037,'b16933')

 G('ringlets')
 for j in range(5):arc3(0,0,.004,.43+j*.394,.029 if j<3 else .023,'dcfffa' if j%2 else 'b3efea',72)
 G('zither')
 for t,w,d,h,c in [(.124,2.762,1.165,.22,'773623'),(.253,2.75,1.172,.062,gold),(.312,2.732,1.145,.119,'b6602d')]:box(0,0,t,w,d,h,c,.055)
 for side in [-1,1]:box(1.187*side,0,.386,.067,1.151,.09,walnut,.019)
 for i in range(25):
  y=(12-i)*.042
  x=-.473+i*.039
  box(x,y,.414,.038,.029,.107,walnut)
  for s in [-1,1]:tube((x,y,.476),(s*1.277,y,.431),.007,'ffeaad',n=6)
 G('square')
 for x in [-1,1]:
  box(.727*x,0,.794,.114,.191,1.589,deep,.039)
  box(0,0,.794+.728*x,1.483,.188,.116,deep,.039)
  for y in [1,-1]:
   box(.483*x,-.095,.793+.544*y,.112,.054,.316,honey)
   box(.541*x,-.095,.793+.488*y,.264,.051,.068,honey)

 G('boulder');stone(0,0,0,2.427)
 done()

if __name__=='__main__':
 for name,fn in [('rivermark',land),('veranda',south),('inkstone',scholarSet),('journeys',travel)]:
  if not subset or name in subset:fn()
 publish('山川与文心',titles,meta,'Anthology.blend','collection.json','文选场景组件。使用场景菜单浏览三组教具。每个物件的原点标记课堂组装的支点，场景中的位置和大小仅供陈列，导出前由本脚本恢复。',__file__)

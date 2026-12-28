"""Model collections for the geography studio. World units in illustrated space.
Run from the studio root with Blender --background --factory-startup -P life/regions.py
"""
import sys
from pathlib import Path
directory=Path(__file__).resolve().parent
sys.path.insert(0,str(directory))
from nature import *
here=directory
studio.D=directory

def patch(x,y,z,w,d,c,edge=.122):
 bevel(x,y,z-.022,w,d,.092,min(w*.32,d*.32,edge),c,.014)
def road(x,y,z,w,d):
 # short axis determines orientation
 k=w>=d
 bevel(x,y,z,w,d,.052,.061,'abaeaa',.011)
 C=lambda u,v,h,a,b,col:box(x+(u if k else v),y+(v if k else u),z+h,a if k else b,b if k else a,.018,col,.003)
 l=max(w,d);t=min(w,d)
 C(0,0,.026,l,t-.081,'536376')
 for j in [-1,1]:C(0,j*(t*.5-.091),.037,l,.019,'ebe7d6')
 n=round(l/.327)
 for j in range(n):C((.5+j-n/2)*l/n,0,.037,l/n*.431,.023,'ffe8a9')
def shadow(x,y,z,w,d):
 bevel(x,y,z+.012,w,d,.024,min(w,d)*.16,'9caa77')
def cottage(x,y,z,s=1,style=0,amount=0):
 i=cursor()
 r=['b44924','226083','28546a','993630'][style%4]
 tile=['d86732','4e8498','467e79','c7442b'][style%4]
 plaster=['fff0c6','e6eedf','f8d7ad','ffe4a7'][style%4]
 shadow(0,0,0,1,.863)
 box(0,0,.283,.861,.683,.518,plaster,.014)
 box(0,0,.061,.871,.692,.091,'b08867',.011)
 for j in [-1,1]:
  box(j*.229,-.352,.304,.169,.037,.194,'30728a',.01)
  for m in [-1,1]:box(.229*j+.097*m,-.367,.301,.041,.019,.219,r,.003)
  box(j*.229,-.377,.307,.168,.013,.016,'e2f5fc')
  box(j*.229,-.381,.182,.255,.052,.031,'a87742')
  for m in [-1,1]:
   box(.435*j,.137*m,.316,.031,.169,.195,'37617a')
   box(.452*j,.137*m,.316,.017,.019,.198,'a0d4e4')
  # Pitched terracotta roof with a triangular gable and raised tiles.
  geo([(x0*.434,j0*.344,w0)for x0,j0,w0 in [(j,-1,.53),(j,1,.53),(j,0,.823)]],[(0,1,2)],plaster)
  n=cursor()
  box(0,0,0,1.039,.524,.062,r,.009)
  for m in range(12):box((m-5.5)*.089,0,.037,.022,.514,.024,tile,.007)
  pose(n,(0,j*.217,.661),(-j*.618,0,0))
  box(j*.459,0,.525,.032,.732,.071,r)
 for i1 in [-1,1]:
  box(.229*i1,-.384,.307,.018,.014,.183,'fff5cf')
  box(.204*i1,-.403,.134,.189,.072,.074,'996135',.008)
  for w in range(3):
   q=.201*i1+.063*(w-1)
   cyl(q,-.404,.18,.031,.061,'568244',.026,6)
   ball(q,-.414,.216,.036,.036,.043,'e5ae25' if w==1 else '9aad38',7,4)
  for j in [0,1]:
   box(.391*i1,-.345,.135+j*.274,.069,.027,.103,'efcb9f')
 box(.0,-.369,.47,.36,.09,.034,'904033',.006)
 box(0,-.361,.241,.161,.052,.374,'79482c',.012)
 box(.04,-.398,.239,.026,.022,.034,'f9cc71')
 box(0,-.427,.039,.278,.152,.069,'c6bbb1')
 box(-.263,.118,.771,.136,.154,.317,'a94f31',.012)
 box(-.263,.118,.931,.172,.182,.063,'f4c68e')
 tube((-.544,0,.819),(.545,0,.819),.034,tile,n=12)
 pose(i,(x,y,z),(0,0,amount),s)
def tower(x,y,z,s,h,mode=0,rot=0):
 anchor=cursor()
 c=['317ea0','416888','196187','518988'][mode%4]
 c1=['b4dce3','79b9d8','bddce7','99d6c4'][mode%4]
 ct=['d3e6da','e5e1d9','c7d8e1','d3eadc'][mode%4]
 roof=.167+.178*h
 bevel(0,0,.079,.962,.843,.143,.079,'a1b3b4')
 box(0,0,roof*.5,.762,.659,roof,c,.021)
 for j in range(h):
  Z=.211+j*.178
  box(0,0,Z,.821,.695,.048,ct,.009)
  for f in [-1,1]:
   for k in range(3):
    box(.226*(k-1),.332*f,Z+.089,.198,.009,.086,c1 if (j*3+k)%5 else 'edc67d')
    box(.383*f,.188*(k-1),Z+.089,.009,.151,.087,c1 if(j+k)%7 else 'fff2b0')
 for k in [-1,1]:
  for j in [-1,1]:box(.379*k,.325*j,roof/2,.051,.051,roof,ct,.008)
 box(0,0,roof+.023,.826,.712,.111,ct,.02)
 box(0,.021,roof+.082,.686,.559,.044,'899ba6')
 box(-.092,.017,roof+.154,.316,.31,.173,ct,.012)
 for f in [-1,1]:
  cyl(.184,.086*f,roof+.168,.073,.128,'5c788b',n=14)
  cyl(.184,.086*f,roof+.238,.048,.033,ct,n=14)
 for j in [-1,1]:
  for f in [-1,1]:
   box(.33*j,.303*f,.34,.065,.057,.44,'7c9ca7')
   box(.109*j,.34*f,.173,.018,.031,.171,'b4ced2')
  box(0,.379*j,.279,.426,.173,.035,c,.006)
  box(0,.382*j,.286,.296,.046,.041,'eef2f5')
 for v in [-1,1]:
  for j in range(4):box(-.19+j*.063,v*.161,roof+.153,.026,.023,.111,'7c939c')
 if h>=8:
  cyl(-.128,0,roof+.331,.026,.341,'365671',n=9)
  cyl(-.128,0,roof+.526,.027,.063,'ef5e48',n=9)
 pose(anchor,(x,y,z),(0,0,rot),s)
def car(x,y,z,s=1,c='f4bb3d',orientation=0,truck=False):
 i=cursor()
 # Nose towards +X.
 box(0,0,.173,.881,.434,.161,c,.037)
 box(0,0,.097,.846,.408,.067,'303f50',.011)
 if truck:
  box(-.182,0,.361,.644,.468,.362,'f5f7ed',.019)
  for j in [-1,1]:
   box(-.182,j*.238,.353,.597,.012,.101,'128276')
   for k in range(6):box(-.402+.086*k,j*.237,.47,.027,.017,.073,'cfdbe5')
  box(.326,0,.309,.327,.461,.314,c,.033)
  box(.356,0,.365,.272,.473,.131,'316388',.031)
  for j in [-1,1]:box(.416,j*.237,.344,.042,.031,.18,c)
 else:
  box(-.046,0,.284,.54,.381,.184,'336078',.061)
  box(-.046,0,.384,.482,.362,.055,c,.023)
  box(-.034,0,.424,.116,.244,.061,'fff2a6',.015)
  for side in [-1,1]:
   box(-.012,side*.212,.188,.713,.026,.027,'fafeed',.004)
   box(.153,side*.205,.287,.078,.052,.031,'44464b',.007)
   box(-.202,.199*side,.253,.061,.025,.019,'eeecc8',.003)
   tube((.354,.15*side,.233),(.161,.159*side,.379),.027,'264d67',n=6)
   box(-.077,side*.131,.407,.361,.015,.027,'f3c34c',.006)
  box(.008,0,.231,.043,.411,.034,c,.013)
  for j in [-1,1]:box(0,.188*j,.306,.038,.031,.131,c)
 for j in [-1,1]:
  box(.447,j*.133,.184,.035,.113,.063,'fffcc9',.008)
  box(-.447,j*.137,.181,.035,.096,.061,'c5422b',.009)
  for m in [-1,1]:
   x0=.293*m
   tube((x0,j*.186,.098),(x0,j*.251,.098),.099,'21354e',n=14)
   tube((x0,j*.251,.098),(x0,j*.254,.098),.051,'b5c3ca',n=14)
   tube((x0,j*.255,.098),(x0,j*.264,.098),.023,'486577',n=10)
  box(.035,.224*j,.307,.077,.053,.039,c,.009)
 box(.451,0,.151,.018,.151,.072,'24364e',.004)
 for j in [-1,1]:box(.467,0,.151+j*.019,.016,.131,.009,'bcccc8')
 pose(i,(x,y,z),(0,0,orientation),s)
def fence(x,y,z,w):
 n=max(3,int(w/.172))
 for j in range(n):
  u=x+w*(j/(n-1)-.5)
  box(u,y,z+.131,.057,.057,.247,'f2e5c5',.011)
  cyl(u,y,z+.258,.043,.03,'d0b781',.003,n=4)
 for k in [1,2]:box(x,y+.024,z+.084*k,w,.053,.031,'dec599',.004)
def unit_train():
 # Two-car electric unit, bogies and a tapered front. Cross-sections are on
 # planes perpendicular to the rail. The corridor remains at the origin.
 for s in [-1,1]:
  i0=cursor()
  white='f5fcff';navy='103758';steel='93b2cb';ocean='1179ba';tire='182a3f'
  for j in [-1,1]:
   y=.293*j
   for a,b in [(.19,.17),(1.649,.15)]:
    box(a,y,.388,b,.021,.318,'206185',.009)
    for sign in [-1,1]:
     x=a+sign*b*.241
     box(x,y*1.047,.38,b*.372,.016,.286,'b8d5e2',.008)
     box(x,y*1.106,.447,b*.324,.014,.113,'133556',.007)
    box(a,y*1.071,.252,b,.012,.027,'ffc534',.005)
   for ix in range(7):
    u=.396+ix*.181
    box(u,y,.467,.173,.023,.142,navy,.022)
    box(u,1.045*y,.466,.143,.011,.104,'234664',.007)
    box(u-.016,1.074*y,.5,.084,.008,.011,'4e94ad',.002)
    box(u,1.052*y,.532,.115,.017,.012,'326888',.005)
   box(.932,y,.598,1.632,.032,.031,'7cc4e6',.008)
   box(.956,y,.318,1.848,.029,.038,ocean,.009)
   box(.957,y,.286,1.862,.022,.012,navy,.004)
   # Headlights, tail lamps and a wrap-around cab windscreen.
   for x,z,u,w in [(1.794,.481,.291,.036),(1.843,.47,.279,.039),(1.885,.46,.268,.039),(1.929,.444,.255,.036)]:
    box(x,u*j,z,w+.023,.027,.123,navy,.009)
   for x,z,u in [(2.027,.377,.151),(2.039,.376,.123)]:
    ball(x,j*u,z,.021,.031,.023,'ffe095' if s>0 else 'f7412c',10,7)
  # Rounded shoulders of the aluminium shell.
  rows=[]
  for x,w,h,t in [(.045,.255,.181,.616),(.078,.282,.171,.643),(.118,.291,.178,.652),(1.71,.291,.178,.652),(1.799,.29,.181,.647),(1.899,.268,.181,.602),(2.01,.209,.178,.482),(2.079,.127,.189,.376),(2.096,.051,.217,.357)]:
   rows.append([(x,w*(a*.678+.322*cos((k+i/4)*pi/2)),(t+h)/2+(t-h)*.5*(b*.696+.304*sin((k+i/4)*pi/2)))for k,(a,b)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])for i in range(5)])
  ringmesh(rows,white,True)
  for a in [-1,1]:
   for j in range(4):
    turn=cursor()
    box(0,0,0,.033,.058,.151,navy,.01)
    pose(turn,(1.981-.029*(j/3)**2,(j+.5)*.051*a,.485),(0,-.758,.219*j*a/3))
   box(1.974,a*.075,.541,.024,.076,.019,'6190ac',.003)
  for k in range(4):box(0+.025*k,0,.396,.019,.519,.413,tire if k%2 else '405568',.006)
  for x in [.378,1.478]:
   box(x,0,.121,.423,.391,.116,tire,.039)
   for side in [-1,1]:
    for a in [-1,1]:
     p=x+a*.119
     for w,r,y,col in [(.064,.093,.205,tire),(.034,.065,.243,steel),(.038,.044,.257,navy)]:
      tube((p,(y-w/2)*side,.116),(p,(y+w/2)*side,.116),r,col,n=20)
     box(p,.221*side,.163,.138,.089,.034,'657e90',.007)
    box(x+side*.157,0,.662,.113,.322,.021,'cee3ea',.006)
   box(x,0,.676,.327,.312,.053,'97b1c9',.012)
   for j in range(7):box(x+(j-3)*.038,0,.709,.014,.244,.024,'66879a',.003)
  box(.956,0,.142,.627,.426,.13,'405568',.019)
  for k in range(7):box(.7+k*.081,-.222,.144,.036,.014,.087,steel)
  # Current collector seated on insulators. Each strip has a real pivot.
  for v in [-1,1]:
   p=.079*v
   cyl(.931,p,.677,.026,.064,'405568',n=10)
   tube((.931,p,.702),(.751,p,.826),.014,'b83c26',n=9)
   tube((.751,p,.826),(.946,p,.932),.012,'405568',n=9)
  tube((.946,-.211,.932),(.946,.211,.932),.014,'51606c',n=10)
  if s<0:pose(i0,(0,0,0),(0,0,pi))
def concourse():
 # Canopy trusses, platform clock, edge tactile strips, sleepers & signals.
 for j in [-1,1]:
  for u in [0,.492,1.084,1.63]:
   a=j*u
   for s in [-1,1]:
    tube((a,.018,.679),(a+s*.196,.018,.969),.014,'d6ebda',n=7)
   box(a,.038,.944,.082,.113,.035,'dcedde',.006)
  for k in range(2):
   x=(.578+.635*k)*j
   box(x,.055,.496,.084,.134,.381,'18485b',.014)
   box(x,.053,.606,.122,.153,.051,'eab13e',.005)
  box(j*1.082,-.107,.953,1.126,.067,.103,'307d98',.008)
  box(j*1.082,-.146,.96,1.122,.024,.027,'b9f3ea',.006)
  for k in range(6):
   p=(.061+k*.103)*j
   tube((p,-.043,1.602-abs(p)*.564),(p,1.16,1.602-abs(p)*.564),.034,'d86539',n=7)
  x=.537*j
  box(x,.083,.937,.118,.155,.976,'dbbd88',.007)
  for k in range(5):box(x,-.006,.537+k*.179,.133,.035,.023,'f8edd2',.005)
  for k in range(5,12):
   u=(k+.472)*.227
   box(u*j,-.675,.431,.194,.049,.019,'f9d15c',.003)
  pole=j*2.894
  cyl(pole,-.853,.543,.028,.953,'405165',n=10)
  cyl(pole,-.853,.199,.064,.329,'273948',n=12)
  box(pole,-.853,.989,.162,.149,.337,'1e3c4c',.035)
  for k in [0,1]:
   y=-.934
   tube((pole,y,.899+.161*k),(pole,y-.035,.899+.161*k),.051,'ff5344' if k else '31de84',n=14)
 box(0,.543,1.651,.11,1.247,.074,'972d20',.024)
 box(0,.069,1.211,1.081,.092,.261,'ffebca',.019)
 clock(0,-.046,1.205,.478)
 for k in range(24):
  for j in [-1,1]:
   z=.103;y=-1.115+j*.207
   box((k-11.5)*.244,y,z,.099,.052,.028,'536468',.005)
 for j in [-1,1]:
  box(j*1.845,-.412,.453,1.714,.077,.047,'c9ccc2',.015)
  for k in [0,1]:
   p=j*(2.31+.264*k)
   box(p,-.067,.596,.18,.217,.266,'cc8b3a' if k else '277f7b',.029)
   for q in [-1,1]:
    box(p+q*.048,-.181,.608,.017,.012,.243,'ffe494',.004)
   box(p,-.067,.746,.113,.058,.019,'345167',.007)
def streetDetail():
 for j in range(5):
  x=(j-2)*.409
  for i in range(6):
   y=.065+i*.305
   if j%2:
    for k in range(6):
     a=tau*k/6
     droplet(x+.088*cos(a),y+.095*sin(a),.158,.066,.047,.107,'85b841' if k%2 else '659d2f',.62,a,6)
   else:
    for k in [-1,0,1]:
     u=x+k*.101
     v=y+.048*sin(12*u)
     h=.234+.019*cos(k*j+i)
     cyl(u,v,.113,.011,.224,'659632',n=6)
     for d in [-1,1]:tube((u,v,.146),(u+.041*d,v+.033,h),.016,'b4be31',.007,6)
     ball(u,v,h+.042,.03,.043,.085,'fac83f' if i%2 else 'e2a42a',6,4)
 for j in [-1,1]:
  for i in [-1,0,1]:
   x=j*(2.39+i*.857)
   cyl(x,-1.474,.312,.016,.574,'5a7e83',n=8)
   cyl(x,-1.474,.077,.041,.156,'37535f',n=10)
   tube((x,-1.474,.593),(x,-1.333,.687),.019,'46676d',n=8)
   box(x,-1.301,.683,.077,.161,.047,'cee3dd',.019)
   box(x,-1.301,.653,.063,.136,.011,'ffe299',.004)


def worker(age=1,coat='1974b2',k=1):
 i=cursor()
 body=['f6ae39',coat,'9c4f7c'][age];skin='f8bc8c';hair='363343' if age!=2 else 'ebe4d7'
 for j in [-1,1]:
  cyl(.078*j,0,.15,.057,.236,'2d4b6b',.069,n=8)
  ball(.079*j,-.022,.042,.066,.109,.048,'27384c',8,4)
  tube((.11*j,0,.459),(.172*j,-.023,.247),.062,body,.042,n=8)
  ball(.167*j,-.023,.224,.043,.044,.047,skin,8,4)
 cyl(0,0,.387,.154,.266,body,.141,n=12)
 ball(0,0,.534,.113,.124,.084,body,12,6)
 ball(0,0,.657,.149,.141,.16,skin,12,8)
 for j in [-1,1]:
  ball(j*.147,0,.646,.031,.023,.043,skin,8,5)
  ball(j*.054,-.129,.651,.015,.013,.019,'262537',8,5)
 ball(0,.017,.742,.171,.153,.099,hair,12,7)
 path([(-.036,-.138,.613),(0,-.143,.606),(.036,-.138,.613)],.006,'ac4938',5)
 for j in [-1,1]:
  ball(.055*j,-.138,.656,.006,.005,.007,'ffd994',6,4)
  tube((.058*j,-.097,.526),(0,-.135,.469),.014,'f8f5ed',n=5)
 # Clothing details belong to the figure, so switching population groups
 # keeps count and wardrobe connected even with instanced rendering.
 for j in [-1,1]:
  ball(.078*j,-.067,.039,.068,.079,.022,'eee8d9',8,4)
  box(j*.129,-.049,.343,.023,.065,.044,'eee6d3',.009)
 if age==1:
  for j in [0,1,2]:ball(0,-.153,.3+j*.064,.012,.011,.012,'d8ede3',6,4)
  box(.077,-.136,.409,.063,.014,.072,'116278',.008)
  box(-.027,-.123,.777,.172,.058,.057,hair,.016,.337)
 if coat=='377ac0':
  box(.291,-.031,.115,.139,.112,.212,'ffae42',.024)
  tube((.28,-.027,.203),(.274,-.036,.279),.011,'2e3b46',n=8)
  for j in [-1,1]:
   ball(.282+j*.055,-.034,.014,.016,.034,.017,'163048',7,4)
   box(.287+j*.046,-.088,.105,.012,.016,.176,'763926',.002)
 if age==0:
  box(0,.131,.376,.314,.172,.312,'b14c25',.031)
  for j in [-1,1]:tube((j*.117,-.064,.335),(j*.077,-.079,.538),.018,'ec7c21',n=6)
  ball(0,-.09,.762,.204,.126,.035,'e07e1d',12,4)
  ball(0,.117,.648,.164,.139,.138,hair,9,6)
 if age==2:
  for j in [-1,1]:
   first=cursor()
   arc3(0,0,0,.045,.008,'4f5066',12,5)
   turn(first,(.062*j,-.15,.65))
  tube((.181,-.079,0),(.177,-.106,.301),.016,'785038',n=7)
  tube((.162,-.124,.304),(.205,-.074,.304),.018,'aa7554',n=7)
  ball(0,.133,.766,.088,.097,.087,'ebf0f5',9,6)
  tube((-.019,-.155,.65),(.019,-.155,.65),.007,'354e5f',n=6)
  for j in [-1,1]:
   tube((j*.106,-.156,.65),(j*.156,-.03,.65),.006,'3c4f67',n=5)
   ball(j*.067,-.119,.686,.037,.014,.009,'e9e0d8',7,4)
 pose(i,(0,0,0),(0,0,0),k)

def district():
 for key,j,col,k in [('junior',0,'faa522',.792),('adult',1,'187f93',1),('elder',2,'b05e81',.952),('passenger',1,'377ac0',1)]:
  G(key);worker(j,col,k)
 G('tier')
 bevel(0,0,-.071,5.996,.523,.136,.093,'2e5767')
 bevel(0,0,-.022,5.955,.499,.079,.069,'c4dfe3')
 for j in range(10):
  x=(j-4.5)*.567
  cyl(x,0,.026,.206,.032,'fbf6eb',n=18)
 G('plinth')
 cyl(0,0,-.139,.951,.189,'2a5061',1.018,52)
 cyl(0,0,-.044,1.036,.096,'7faab8',n=52)
 cyl(0,0,0,1.007,.067,'f3f9f7',.961,52)
 G('farmstead')
 cottage(-.641,.188,.021,1.114,0)
 cottage(.366,.29,.014,.856,1,-.269)
 leafTree(.947,.38,.014,.807)
 leafTree(-1.042,-.395,.021,.574,1)
 for k in range(4):
  patch(.254,-.213-.109*k,.057,1.124,.111,'7d993d')
  for j in range(6):ball((j-2.5)*.188+.251,-.211-.109*k,.122,.091,.089,.08,['dea842','8ea931','aace58'][k%3],8,4)
 fence(.049,-.699,.019,2.061)
 G('metropolis')
 for x,y,k,h,mode in [(-.817,.325,.776,8,1),(-.041,.334,1.051,11,0),(.841,.394,.851,7,2),(-.671,-.348,.818,5,3),(.119,-.38,.713,4,2),(.815,-.367,.643,6,0)]:
  tower(x,y,.021,k,h,mode)
 for x in [-1.084,-.171,.564,1.11]:leafTree(x,-.638,.023,.403)
 G('foundry')
 for x in [-.678,.032,.737]:
  box(x,.091,.41,.657,1.403,.769,'eec788',.045)
  box(x,.098,.808,.703,1.461,.112,'637e89',.017)
  for k in [0,1]:
   u=x+(.154 if k else -.154)
   box(u,-.616,.367,.241,.033,.41,'456f7c')
   box(u,-.64,.37,.203,.027,.036,'91c2c8')
   for j in range(3):box(u,.409-j*.361,.898,.209,.25,.088,'82959c',.012)
 for j in [-1,1]:
  x=.569*j
  for k in range(5):
   cyl(x,.447,.917+.204*k,.153-.01*k,.213,'b84d3c' if k%2==0 else 'f0e8de',.14-.01*k,20)
  cyl(x,.447,1.891,.096,.041,'3b5059',n=18)
 G('riverside')
 stratum(0,0,0,8.124,4.118,.387)
 road(0,-.939,.041,7.861,.87)
 for i in range(11):
  x=(i-5)*.692
  leafTree(x,-1.694,.026,.193 if abs(i-5)<4 else .268,1 if i%3==0 else 0)
  if abs(x)<1.652:continue
  patch(x,-1.713,.026,.533,.432,'8fac40')
  flower(x+.15,-1.718,.072,.76,'fff7e1')
 for n in range(5):
  x=(n-2)*.409
  patch(x,.761,.031,.371,2.247,'8bb239' if n%2 else 'e7ab33')
  if n%2:
   for j in range(7):ball(x,-.037+j*.299,.063,.175,.149,.123,'509637',8,4)
 streetDetail()
 G('boulevard')
 stratum(0,0,0,8.344,3.451,.31)
 road(0,-.924,.041,8.157,.854)
 for i in [-1,1]:
  road(i*1.33,.628,.042,.323,2.035)
 for i in range(11):leafTree((i-5)*.716,-1.484,.018,.236,i%3)
 G('station')
 # A suburban terminus with an arched clock front, waiting platforms and track.
 stratum(0,0,0,6.684,3.064,.383)
 bevel(0,-.347,.218,5.746,.941,.421,.12,'9eaaad')
 box(0,-.768,.428,5.525,.046,.021,'eab12e')
 tower(-1.881,.826,.031,.811,6,2)
 for j in [-1,1]:
  for i in range(2):
   leafTree(j*(2.527+.414*i),.596-.564*i,.019,.72,1 if i else 0)
  patch(1.062*j,.549,.059,1.389,1.026,'e8ceb3')
  for k in [0,1]:cyl(j*(.585+.632*k),.046,.524,.051,.951,'708696',n=12)
  box(j*.985,.382,.992,1.304,.977,.074,'256b79',.018)
  for k in range(7):box(j*(.437+k*.172),.413,1.053,.029,.906,.045,'498c93')
 tower(1.976,.839,.023,.914,7,0)
 box(0,.599,.681,1.153,.913,1.241,'f4dcad',.041)
 box(0,.064,.41,.685,.161,.684,'35617c',.031)
 box(0,-.026,.407,.039,.027,.661,'9ad4ec')
 for j in [-1,1]:
  i=cursor();box(0,0,0,.851,1.161,.124,'b54d34',.023);pose(i,(j*.298,.563,1.409),(0,j*.522,0))

 for j in range(26):box((j-12.5)*.243,-1.118,.05,.098,.566,.049,'775146')
 for j in [-1,1]:box(0,-1.115+j*.153,.094,6.37,.038,.071,'6f8196')
 concourse()
 G('train')
 unit_train()
 G('taxi')
 car(0,0,0,1,'eda828')
 G('pickup')
 car(0,0,0,1,'20729b',0,True)
 G('flag')
 cyl(0,0,.501,.042,.944,'c37d33',n=13)
 cyl(0,0,.065,.176,.121,'e88a32',.154,24)
 ball(0,0,.996,.078,.079,.078,'ffd780',16,7)
 box(.228,0,.792,.431,.069,.273,'f36a33',.029)
 G('neighbourhood')
 for j in [-1,1]:
  cottage(.564*j,.297,.022,1.065,0 if j<0 else 1)
  cottage(.602*j,-.478,.029,.913,2 if j<0 else 3)
 leafTree(1.107,-.51,.051,.491)
 leafTree(.047,-.794,.054,.614,1)
 for i in range(4):patch((i-1.5)*.502,-.902,.042,.446,.224,'7ca636')


def agriculture():
 G('nursery')
 stratum(0,0,0,8.246,4.365,.409)
 road(0,-1.367,.037,8.118,.898)
 for i in range(4):
  x=(i-1.5)*2.468
  box(x,.437,.047,.116,2.656,.067,'c6c4ab')
  box(x,.436,.082,.053,2.611,.047,'3bb8c6')
  for k in [-1,1]:
   box(x+.048*k,.437,.126,.021,2.69,.069,'dee8dc')
 for i in range(3):fence((i-1)*2.461,1.826,.026,2.196)
 for j in [-1,1]:
  leafTree(3.789*j,1.629,.042,.721)
  leafTree(3.769*j,.849,.068,.525,2)
 for j in range(10):
  x=(j-4.5)*.714
  box(x,-1.973,.042,.069,.068,.179,'eff2e1')
  box(x,-1.973,.14,.072,.073,.079,'897451')
 def raised():
  bevel(0,0,.012,2.244,2.118,.094,.181,'864a2f')
  for j in range(5):
   bevel((j-2)*.427,0,.087,.392,2.051,.105,.181,'ae683c' if j%2 else 'b87841')
 G('wheat')
 raised()
 for j in range(5):
  for k in range(9):
   for f in [-1,1]:
    x=.427*(j-2)+.076*f;y=(k-4)*.211+.025*f
    h=R.uniform(.463,.596)
    d=R.uniform(-.112,.155)
    tube((x,y,.109),(x+d*.82,y,h),.017,'b58419',.012,6)
    for m in [-1,1]:
     blade((x+d*.316,y,.216),(x+m*.144,y+.061,h-.038),.029,'c4ac27',.218,.067)
     for l in range(3):
      u=x+d*(.698+l*.128)+m*.028
      droplet(u,y,h+l*.069,.041,.032,.073,'f2bb30' if m==1 else 'e79913',m*.398,.121,7)
    tube((x+d,y,h+.144),(x+d*1.256,y,h+.27),.009,'f9db65',.002,5)
 G('cabbages')
 raised()
 for k in range(25):
  x=(k%5-2)*.427;y=(k//5-2)*.389
  ball(x,y,.26,.133,.128,.129,'a4cc55',9,6)
  for j in range(8):
   a=j*2.394+.317*k
   droplet(x+.131*cos(a),y+.13*sin(a),.241,.108,.084,.056,['5da032','89c63a','2d8b3f'][j%3],-.527,a,n=8)
 G('bouquets')
 raised()
 for k in range(40):
  x=(k%5-2)*.427;y=(k//5-3.5)*.244
  s=.501+.326*R.random()
  tube((x,y,.116),(x+.016,y,s),.019,'388037',n=7)
  for d in [-1,1]:
   blade((x,y,s*.442),(x+d*.143,y+.035,s*.751),.082,'488c37',d)
  flower(x,y,s-.131,.998,['ef4a57','f69c34','cb4c82','fc92a6'][k%4])
 G('silo')
 cyl(0,0,.476,.473,.945,'f2e7cd',n=28)
 for j in range(8):arc3(0,0,j*.119+.098,.472,.016,'7693a3',36,5)
 cyl(0,0,1.101,.537,.363,'547b88',.045,24)
 cyl(0,0,1.332,.092,.114,'4c6277',n=18)
 for j in [-1,1]:cyl(j*.117,-.478,.533,.012,1.028,'456376',n=8)
 for i in range(8):box(0,-.486,.139+i*.113,.247,.035,.027,'617788',.005)
 G('market')
 patch(0,0,.014,2.262,1.663,'cab597')
 box(0,.232,.507,1.943,.871,.911,'f6d08d',.037)
 box(0,.247,1.004,2.088,1.035,.152,'275c68',.027)
 box(0,.247,1.127,1.948,.853,.111,'b3c5c2',.034)
 for i in range(3):
  box((i-1)*.611,-.211,.421,.523,.042,.643,'315470')
  box((i-1)*.611,-.258,.423,.472,.05,.516,'4e89a5')
 for j in range(12):
  x=(j-5.5)*.164;cc='f4efdc' if j%2 else 'e0453b'
  n=cursor();box(0,0,0,.167,.73,.078,cc,.021)
  pose(n,(x,-.404,.88),(.297,0,0))
  ball(x,-.762,.739,.087,.057,.099,cc,10,7)
 for j in range(3):
  u=(j-1)*.66
  box(u,-.547,.217,.556,.383,.314,'ae6d36',.014)
  for k in range(9):
   ball(u+(k%3-1)*.153,-.538+(k//3-1)*.094,.418,.081,.067,.08,['e06b32','79a836','e4bd33'][j],8,5)
 G('marketBase')
 stratum(0,0,0,5.262,3.101,.325)
 road(0,-.881,.034,5.091,.942)
 leafTree(2.231,.898,.013,.728)
 fence(-1.346,1.264,.026,2.106)
 for i in range(6):
  patch(-1.661+i*.269,-.022,.041,.243,.468,'739f35')
 G('fieldGauge')
 # Irrigation switch at the field edge.
 bevel(0,0,.068,.842,.764,.119,.127,'41647b')
 cyl(0,0,.423,.316,.636,'98dce1',n=28)
 for z in [.166,.435,.679]:arc3(0,0,z,.311,.031,'416278',38,6)
 cyl(0,0,.751,.364,.118,'517b91',.169,32)
 cyl(0,0,.837,.147,.072,'cfdfdb',n=18)
 for j in range(6):box(.081,-.325,.207+j*.068,.083,.027,.02,'25689c')

def cartography():
 # Relief models over a common east-west survey baseline.
 def hills(x,y,z,w,d,h,c=0):
  colors=[['9dbb48','83a940','65894a','837352','c4ab82','ead6b6'],['71ae5a','55955b','38745d','516e5b','807961','fff5d8']][c]
  def pt(a,f):
   r=(1-f)**.914*(1+.068*cos(a*5+f)+.076*sin(a*8))
   return x+w*(r*cos(a)+f*.219),y+d*(r*sin(a)+.028*f),z+f*h*(1+.084*sin(4*a)*(1-f))
  for j in range(6):
   ringmesh([[pt(i*tau/45,min(.997,(j+k/4)/6))for i in range(45)]for k in range(5)],colors[j],True,False)
 def coastline(x,y,z,w,d,signature):
  def row(a,k):
   r=1+.086*sin(3*a+signature)+.027*sin(10*a+signature)
   return x+w*r*k*cos(a),y+d*r*k*sin(a)
  for i,c in enumerate(['57cbd1','9fe4dc','ffe394','8bc357','659c43']):
   ringmesh([[(*row(a,k),z+i*.047+t)for a in (tau*j/106 for j in range(106))]for k,t in [(1-i*.066,0),(.992-i*.066,.045),(.98-i*.066,.062)]],c,True)
 def lighthouse(x,y,z):
  cyl(x,y,z+.047,.246,.109,'be9c76',n=24)
  for j in range(5):cyl(x,y,z+.152+j*.134,.159-.014*j,.146,'f2e8d1' if j%2==0 else 'bf3a32',.145-.014*j,20)
  cyl(x,y,z+.824,.161,.052,'1d495a',n=24)
  cyl(x,y,z+.911,.094,.141,'ffdc6b',n=15)
  cyl(x,y,z+1.056,.169,.146,'ac4437',.01,20)
 def deck():
  bevel(0,0,-.181,8.331,5.155,.371,.273,'26455c')
  bevel(0,0,-.129,8.378,5.178,.069,.249,'bd925a')
  bevel(0,0,-.357,8.073,4.929,.102,.196,'396379')
 G('townMap')
 deck()
 bevel(0,.35,.014,8.261,4.347,.091,.221,'b3cc79')
 for i in range(8):
  x=-4+i*.317
  for j in range(3):
   patch(x,-1.294+.282*j,.068,.294,.262,['d3ab3f','8eae4c','769d39'][(i+j)%3],.057)
 def riv(k):return -.186+.669*sin(k*1.264+.46)
 for j in range(47):
  a=j/46*4.231-1.764
  for k,c in enumerate(['d5dc98','64c5c8','328bb5']):
   box(riv(a),a,.069+.018*k,.873-.158*k,.224,.047,c,.044)
  if not j%6:
   box(riv(a),a,.136,.356,.014,.014,'81d3d5')
 for x,y,w,d,z in [(-2.817,1.758,1.137,.663,.827),(-1.616,1.78,1.221,.601,1.278),(1.634,1.459,1.29,.623,1.172),(2.301,1.501,1.17,.679,.851)]:
  hills(x,y,.039,w,d,z)
 for j in range(29):
  x=R.uniform(-3.871,3.822);y=R.uniform(.991,1.783)
  if abs(x-riv(y))<.52 or x>2.638:continue
  pine(x,y,.113,R.uniform(.261,.631))
 for j in range(6):
  cottage(-3.357+(j%3)*.582,.418+(j//3)*.497,.055,.517,j%4,.023)
  cottage(1.922+(j%3)*.553,-1.162+(j//3)*.486,.061,.496,(j+1)%4,-.161)
 for j in range(13):
  a=.168+j*.376
  x=-2.536+cos(a)*1.281;y=.687+.376*sin(a)
  leafTree(x,y,.067,.287,j%3)
  if j<7:leafTree(1.085+j*.443,-1.478,.066,.269,0)
 road(0,-.131,.124,7.978,.362)
 for k in [1,-1]:
  for i in range(7):
   box(-.687+.223*i,-.129+k*.17,.233,.032,.047,.132,'aa7759')
  box(.016,-.129+.164*k,.289,1.51,.041,.036,'e0d1b0')
 G('archipelago')
 deck()
 bevel(0,.35,.014,8.261,4.347,.091,.221,'399cc0')
 for j in range(94):
  x=R.uniform(-3.942,3.938);y=R.uniform(-1.597,2.375)
  box(x,y,.067,R.uniform(.041,.193),.017,.013,'8ee1e2' if j%3 else 'daf1e3')
 for s in [-1,1]:
  coastline(2.796*s,.327,.068,1.161,1.825,.399*s)
  hills(2.699*s,.934,.302,.619,.718,1.163,1)
  for j in range(6):
   pine((2.119+.195*j)*s,.217+.174*sin(j*3.454),.283,.582+.163*sin(j))
  if s<0:lighthouse(-3.096,-.462,.309)
  else:
   cottage(2.637,-.437,.307,.744,1)
   cottage(3.265,-.631,.303,.615,0)
 coastline(-.43,1.641,.067,1.111,.731,1.239)
 hills(-.72,1.641,.289,.61,.433,.651,1)
 for j in range(3):pine(-.174+j*.161,1.493,.292,.423)
 coastline(.311,-1.167,.067,.863,.484,.112)
 for j in range(4):rock(.423*j-.241,-1.106,.319,.157,'727b82')
 for j in range(2):
  first=cursor();vessel(0,0,1,0)
  pose(first,(-1.531+j*2.717,.597-j*1.324,.086),(0,0,.618),.695)
 G('brassRuler')
 bevel(0,0,.129,7.986,.589,.142,.102,'876837')
 bevel(0,0,.203,7.955,.574,.06,.104,'ffe29a')
 for j in range(101):
  x=(j-50)*.073
  h=.173 if j%10==0 else .136 if j%5==0 else .084
  box(x,.233-h/2,.243,.024 if j%10==0 else .014,h,.013,'3b3431')
 for k in [-1,1]:
  cyl(3.835*k,0,.246,.063,.041,'ad7534',n=18)
  box(3.835*k,0,.269,.072,.023,.018,'684225')
 G('magnet')
 cyl(0,0,.025,.137,.054,'1c4359',n=28)
 cyl(0,0,.069,.113,.035,'ffdb85',n=24)
 cyl(0,0,.21,.035,.301,'2d5066',n=12)
 ball(0,0,.422,.143,.143,.154,'e5602d',22,13)
 arc3(0,0,.379,.146,.013,'ffbc6c',32)
 G('northStar')
 cyl(0,0,.044,.437,.104,'203849',n=48)
 cyl(0,0,.118,.388,.076,'f6f1da',n=48)
 arc3(0,0,.126,.412,.02,'ffc876',48)
 for j in range(24):
  a=j*tau/24
  box(.343*cos(a),.343*sin(a),.161,.054 if j%6 else .096,.014,.015,'365c6b',0,a)
 for k in [-1,1]:
  for j in [-1,1]:
   pts=[(-.087*j,0,.189),(0,0,.251),(0,k*.334,.197)]
   geo(pts,[(0,1,2)],('b73232'if j>0 else 'ee693e')if k>0 else('406573' if j<0 else '214257'))
 cyl(0,0,.266,.051,.041,'c18940',n=18)

def orrery():
 # Warm brass and midnight enamel on geography instruments
 steel='1c425d';teal='245d69';edge='f0c170';shade='b2742a';ivory='fff7d3'
 def pillar(z,h):
  cyl(0,0,z+h*.5,.074,h,'96743b',n=28)
  for e in [0,1]:
   a=z+h*e
   cyl(0,0,a,.106,.046,'223d50',n=24)
   arc3(0,0,a+.009,.097,.016,edge,32)
  for j in range(7):
   arc3(0,0,z+h*(.2+j*.1),.073,.008,'dbad5c',26,5)
 def dial(r=1):
  for z,radius,h,color in [(-.217,r*.896,.083,'253e57'),(-.161,r*.967,.049,shade),(-.102,r,.116,steel),(-.055,r*.977,.063,teal),(-.016,r*.919,.045,'275275')]:
   cyl(0,0,z,radius,h,color,n=80)
  for radius,col,h in [(r*.981,edge,-.042),(r*.871,shade,.006),(r*.958,'84724c',-.156)]:
   arc3(0,0,h,radius,.017,col,96)
  for j in range(72):
   a=j*tau/72
   box(.789*r*cos(a),.789*r*sin(a),.011,(.143 if j%6==0 else .085 if not j%3 else .068)*r,.026 if j%6==0 else .011,.014,edge if j%6==0 else ivory,0,a)
  for j in range(144):
   a=(j+.5)*tau/144
   box(.898*r*cos(a),.898*r*sin(a),.009,.053*r,.012,.013,edge if j%3 else shade,0,a)
  for j in range(8):
   a=(j+.5)*pi/4
   x=.949*r*cos(a);y=.949*r*sin(a)
   cyl(x,y,-.026,.047,.038,'704b27',.043,14)
   cyl(x,y,-.004,.032,.019,edge,.028,9)
  arc3(0,0,.009,.861*r,.009,'77c1c9',96,6)
  arc3(0,0,.01,.677*r,.013,'efd174',86,6)
 G('celestial')
 dial(1.236)
 cyl(0,0,.027,.655,.071,'1d364b',n=60)
 cyl(0,0,.073,.556,.035,'a87835',n=48)
 cyl(0,0,.114,.488,.056,steel,.226,48)
 pillar(.144,.238)
 G('telescopeStand')
 for u in [-1,1]:
  cyl(.621*u,-.071,-.065,.186,.091,steel,n=24)
  cyl(.621*u,-.071,-.021,.196,.032,edge,n=28)
 bevel(0,0,-.004,1.955,.649,.154,.178,steel)
 bevel(0,0,.064,1.901,.586,.037,.152,edge)
 bevel(0,0,.091,1.836,.543,.051,.141,teal)
 pillar(.112,.756)
 G('chronometer')
 a=cursor()
 for z,r,h,c in [(-.087,.858,.176,steel),(-.046,.869,.027,shade),(.007,.805,.047,ivory)]:
  cyl(0,0,z,r,h,c,n=80)
 for r,z,t,col in [(.831,.034,.052,edge),(.779,.039,.014,steel),(.723,.036,.008,'bc935c'),(.627,.038,.005,'d4bc8b')]:
  arc3(0,0,z,r,t,col,80)
 for j in range(60):
  t=j*pi/30
  r=.688 if j%5 else .666
  box(r*cos(t),r*sin(t),.045,.057 if j%5 else .112,.014 if j%5 else .034,.017,steel if j%5 else shade,0,t)
 for k in [-1,1]:
  cyl(.856*k,0,-.065,.069,.128,edge,n=24)
 for j in range(60):
  k=j*tau/60
  box(.856*cos(k),.856*sin(k),-.018,.042,.026,.119,edge if j%5 else 'fff5d6',.008,k)
 for r in [.243,.283]:arc3(0,0,.045,r,.006,'ad793f',52)
 for j in range(12):
  k=j*pi/6
  x=.757*cos(k);y=.757*sin(k)
  cyl(x,y,.047,.017,.019,'9d511a',n=8)
 turn(a,(0,0,0))
 for fine in (False,True):
  G('minuteNeedle' if fine else 'hourNeedle')
  # Enamelled spear centered on its arbor, +Y axis is upright in WebGL.
  t=cursor();w=.024 if fine else .046;z=.591 if fine else .407
  rows=[]
  for q,d in [(-.021,.843),(-.012,1),(.012,1),(.021,.843)]:
   rows.append([(x*w*d,y,q)for x,y in [(-.61,-.139),(.61,-.139),(.67,.068),(1,.181),(.59,z-.073),(0,z),(-.59,z-.073),(-1,.181),(-.67,.068)]])
  ringmesh(rows,'ffffff')
  tube((0,.101,.022),(0,.346 if fine else .275,.022),.007,'b5dcf1',n=6)
  turn(t,(0,0,0))
 G('timeAxis')
 t=cursor()
 for h,r,c in [(.02,.09,'825227'),(.04,.077,edge),(.064,.057,'f9d779'),(.08,.041,'a46127')]:
  cyl(0,0,h,r,.026,c,n=22)
 box(0,0,.1,.05,.014,.011,'7c4924',.002,.659)
 turn(t,(0,0,0))
 G('timeRibbon')
 t=cursor()
 for z,w,d,h,b,col in [(-.114,5.201,1.057,.169,.164,steel),(-.044,5.163,1.017,.073,.17,edge),(-.014,5.088,.94,.048,.144,shade),(.002,5.025,.897,.018,.102,'5896a6')]:
  bevel(0,0,z,w,d,h,b,col)
 for i in range(35):
  x=(i-17)*.117
  box(x,-.456,.022,.029,.081 if i%5==2 else .037,.019,'fff0c8' if i%5==2 else steel,.003)
 for sg in [-1,1]:
  for k in [-1,1]:
   cyl(2.497*sg,.337*k,.015,.04,.045,'f1ca7e',n=10)
   box(2.497*sg,.337*k,.043,.04,.009,.013,shade,.001,.723)
  box(1.887*sg,-.559,-.071,.569,.108,.358,steel,.031)
  box(1.887*sg,-.619,-.071,.605,.049,.397,'19374d',.013)
 turn(t,(0,0,0))
 G('orbit')
 dial(1.574)
 arc3(0,0,.011,1.047,.021,'f3d575',120)
 for r,c in [(.996,'347784'),(.504,'4e7e88')]:arc3(0,0,.018,r,.013,c,80)
 for j in range(4):
  a=j*pi/2
  box(0,0,.018,2.225,.023,.013,'54889a',0,a)
  cyl(1.048*cos(a),1.048*sin(a),.049,.081,.078,edge,n=24)
 pillar(.082,.346)
 G('jetliner')
 # Local X points to the nose. Make a tapered fuselage, not a flat glyph.
 ball(.024,0,0,.586,.083,.091,'eef5fa',38,21)
 ball(.471,0,.029,.106,.069,.054,'183c56',22,12)
 def wing(section,z,h,col):
  pts=[(x,y,z+t)for t in (-h,h)for x,y in section];n=len(section)
  geo(pts,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)],col)
 for j in [-1,1]:
  p=lambda seq:[(x,y*j) for x,y in (seq if j>0 else seq[::-1])]
  wing(p([(-.213,.044),(.141,.044),(-.18,.587),(-.258,.576)]),.001,.019,'f7fafb')
  wing(p([(-.254,.534),(-.153,.534),(-.18,.588),(-.258,.584)]),.006,.022,'d84a2d')
  wing(p([(-.55,.004),(-.363,.013),(-.498,.204),(-.59,.203)]),.059,.014,'2d6998')
  tube((-.158,.223*j,-.052),(.117,.223*j,-.052),.057,steel,.068,24)
  tube((.117,.223*j,-.052),(.139,.223*j,-.052),.069,'ecaa43',.063,24)
  tube((.136,.223*j,-.052),(.143,.223*j,-.052),.052,'102e42',.049,24)
  for i in range(10):
   x=-.334+.071*i
   ball(x,.082*j*sqrt(1-((x-.024)/.586)**2),.025,.018,.009,.023,'274657',10,6)
  tube((-.442,.053*j,-.014),(.369,.071*j,-.014),.012,'367db1',n=10)
  tube((-.251,.566*j,.013),(-.294,.596*j,.092),.012,'cc5628',.007,n=9)
  for k in range(3):
   a=.097*k
   tube((-.208+a*.31,(.123+a)*j,.021),(-.232+a*.29,(.199+a)*j,.021),.0038,steel,n=6)
  tube((.053,.135*j,.022),(-.18,.526*j,.024),.0043,'84b1ca',n=6)
  ball(-.17,.581*j,.027,.013,.012,.008,'fb5441' if j>0 else '45e5c8',9,6)
 m=cursor();wing([(-.421,.002),(-.275,.009),(-.506,.222),(-.582,.22)],0,.016,'176599')
 wing([(-.555,.164),(-.451,.168),(-.509,.225),(-.58,.225)],.003,.018,'f4ae27')
 turn(m,(0,0,0))
 G('sunDial')
 dial(3.414)
 cyl(0,0,.033,2.419,.064,'ebd49f',n=104)
 for j in range(6):arc3(0,0,.068,.395*(j+1),.008,'ba8343',96)
 for j in range(12):
  t=j*pi/6
  box(0,0,.064,4.838,.012,.017,'b89655',0,t)
 for j in [-1,1]:
  poly=[(.149*j,.0,.075),(2.236*j,.0,.085),(.621*j,.173,.075)]
  for u in [-1,1]:geo([(x,y*u,z)for x,y,z in poly],[(0,1,2)],('ce5431'if u>0 else 'eb8845')if j>0 else('2b668a'if u>0 else '4f84a1'))
 for j in range(4):
  a=j*pi/2
  cyl(3.046*cos(a),3.046*sin(a),.017,.259,.077,'fff2c4',n=50)
  arc3(3.046*cos(a),3.046*sin(a),.061,.252,.017,shade,48)
 G('dialPointer')
 cyl(0,0,.039,.116,.078,steel,n=30)
 cyl(0,0,.107,.086,.063,edge,n=30)
 cyl(0,0,.54,.043,.899,shade,.031,28)
 for j in range(8):
  cyl(0,0,.952-.098*j,.046,.027,steel if j%2 else edge,n=21)
 cyl(0,0,.973,.063,.092,'d15722',.001,28)

def expedition():
 G('trailBase')
 stratum(0,0,0,8.596,5.014,.376)
 for j in range(3):
  x,y=[(-3.825,1.868),(-3.469,1.668),(-3.112,2.043)][j]
  cottage(x,y,.021,.379 if j else .489,j,.043)
 for j in range(22):
  a=tau*j/22
  x=3.941*cos(a)
  y=2.229*sin(a)
  if abs(y)<.7 or (x<-2.5 and y>0):continue
  if not j%4:
   for m in range(3):rock(x+m*.134-.111,y+.137*sin(m*2.6),.033,.136,'969079')
  else:
   for m in range(3):pine(x+.12*m,y+.122*cos(m*3.14),.021,.384+.094*cos(m*2))
 for j in range(12):
  x=3.266+(j%4)*.211;y=-2.14+.229*(j//4)
  patch(x,y,.027,.193,.203,['cfab42','b4c638','95a738'][j%3],.018)
 for j in range(29):
  x=-3.869+j*.273
  box(x,-2.371,.043,.014,.099 if j%7 else .178,.038,'2d5240')
 G('larch')
 cyl(0,0,.274,.038,.62,'6c4e34',.023,10)
 for j in range(4):
  a=j*.168+.157
  col=['185645','166b4e','268354','72a34d'][j]
  for i in range(7):
   u=i*tau/7+j*.384
   r=.224-.036*j
   blade((.021*cos(u),.021*sin(u),a+.221),(.99*r*cos(u),.99*r*sin(u),a-.037),r*.46,col,.031,.038)
  cyl(0,0,a+.148,r*.861,.334,col,.012,10)
 G('boulder')
 for j in range(5):rock(.153*cos(2.47*j),.103*sin(2.47*j),.013,.22 if j else .33,'817876'if j%2 else 'b6aa8f')
 G('bushes')
 leafTree(0,0,.011,.894,1)
 for j in range(4):clump(.124*cos(2*j),.164*sin(2*j),.033,.284,j)
 G('moss')
 for i in range(11):
  x=.25*cos(2*i);y=.146*sin(i*2)
  blade((x,y,0),(x+.067*cos(i*3),y+.046*sin(i*3),.118+.051*(i%3)),.048,'84a337' if i%3 else 'abb634',.014,.017)
  if i%3==0:ball(x,y,.113,.037,.037,.037,'fff4a1',7,5)
 G('cabin')
 cottage(0,0,0,1,0,.02)
 G('milestone')
 for i in range(2):
  cyl(0,0,.048+.077*i,.214-.05*i,.093,'736455' if i==0 else 'fcf1cf',n=10)
 cyl(0,0,.62,.024,.988,'4a3b34',n=12)
 cyl(0,0,.907,.029,.438,'ffe679',n=12)
 ball(0,0,1.142,.061,.061,.062,'f6b728')
 for j in range(2):
  strips=[]
  for i in range(12):
   u=i/11
   strips.append([(.489*u,.055*sin(7*u),1.068-.117*(j+k*.166)+.037*sin(u*6)-.083*u)for k in range(7)])
  for k in range(6):
   vs=[pt[k]for pt in strips]+[pt[k+1]for pt in strips]
   fs=[(i,12+i,13+i,i+1)for i in range(11)]
   geo(vs,fs+[(d,c,b,a)for a,b,c,d in fs],'ea441b'if j==0 else 'ff922c',True)
 G('ranger')
 # field surveyor with staff and daypack facing +X
 for u in [-1,1]:
  x=.079*u;y=u*.068
  ball(x+.023,y,.051,.118,.058,.061,'25384d',12,8)
  tube((x,y,.091),(x*.447+.044,y,.274),.063,'345470')
  tube((x*.447+.044,y,.274),(0,y,.44),.072,'274761')
 ball(-.017,0,.544,.146,.187,.203,'db5127')
 ball(.016,0,.78,.129,.14,.146,'f4b078')
 ball(-.01,0,.864,.154,.155,.088,'ec6b22')
 ball(.046,0,.846,.196,.175,.028,'ffc938')
 for s in [1,-1]:
  ball(.129,s*.077,.777,.022,.039,.031,'234151')
  tube((-.023,s*.15,.655),(.102,s*.198,.511),.051,'ff992b',n=14)
  tube((.102,s*.198,.511),(.213,s*.216,.617),.051,'e67729',n=14)
  ball(.213,s*.216,.617,.053,.052,.06,'573739')
  tube((.195,s*.196,.684),(.289,s*.242,.027),.013,'584332',n=9)
 bevel(-.161,0,.586,.167,.303,.377,.067,'166478')
 for z in [.501,.627]:box(-.166,0,z,.175,.305,.031,'fdd585',.01)
 G('camp')
 cottage(.321,.153,.016,.583,1)
 cottage(-.132,-.084,.011,.52,0)
 cottage(-.553,.169,.013,.389,2)
 road(0,-.379,.027,1.518,.156)
 G('raincloud')
 for j in range(9):
  a=j*tau/9
  ball(.589*cos(a),.383*sin(a),.058+.12*sin(3*a),.361,.341,.254+.095*cos(2*a),'91b7cd' if j%3==0 else 'c2dbe4',15,9)
 ball(-.217,0,.211,.47,.481,.45,'dfecf1',20,12)
 ball(.255,.032,.134,.413,.473,.397,'bbd4e2',20,12)
 ball(0,0,-.076,.759,.497,.206,'7297b2',16,9)
 G('rainMeter')
 cyl(0,0,.036,.226,.085,'42556a',n=24)
 cyl(0,0,.474,.077,.809,'f8fffc',n=16)
 for j in range(6):cyl(0,0,.138+.13*j,.079,.069,'e4552d',n=18)
 cyl(0,0,.946,.099,.169,'264a5f',.24,24)
 arc3(0,0,1.027,.229,.015,'f6cb75')
 G('gauging')
 for x in [-.123,.123]:
  cyl(x,0,.403,.032,.82,'644539',n=9)
 box(0,0,.616,.662,.074,.324,'fffafa',.017)
 for j in range(4):
  box(0,-.04,.512+.064*j,.354-.049*j,.014,.029,'d54a2e')
 G('barge')
 vessel(0,0,1)
 G('buoy')
 cyl(0,0,.064,.153,.125,'f47725',.164,24)
 cyl(0,0,.147,.168,.064,'fff8d7',.141,24)
 cyl(0,0,.227,.134,.121,'df451d',.073,20)
 ball(0,0,.349,.083,.083,.073,'ffae16',14,8)
def volcanic():
 G('crater')
 # Andesitic cone with a caldera, fluted faces and streaks of scree.
 def shape(a,f):
  r=1.113*(.124+.886*max(0,1-f)**1.337)
  r*=1+.074*sin(9*a)+.034*sin(17*a)+.025*cos(32*a+f*4)
  return r*cos(a)+.097*f,.89*r*sin(a)-.046*f,1.393*f*(1+.016*sin(6*a)+.014*sin(19*a))
 for j,col in enumerate(['487143','787741','897056','8b6750','865844','674a42','58484a','8a5e43']):
  ringmesh([[shape(i*tau/84,(j+t/4)/8)for i in range(84)]for t in range(5)],col,False,False)
 ringmesh([[shape(i*tau/84,1)for i in range(84)],[(.102*cos(i*tau/84)+.097,.092*sin(i*tau/84)-.046,1.292)for i in range(84)]],'793627',True)
 cyl(.097,-.046,1.362,.124,.022,'fe6822',n=32)
 for a in [4.8,5.249,5.821,3.785,1.17,2.177,.051]:
  arr=[]
  for k in range(27):
   f=1-k/34
   x,y,z=shape(a+.076*sin(14*f),f)
   arr.append((x,y,z+.014,.007+.017*f))
  sweep(arr,'e2541d',8)
 for j in range(18):
  a=tau*j/18
  rock(1.061*cos(a),.91*sin(a),.026,.212*R.uniform(.47,1),'85725c')
 G('vent')
 for i in range(11):
  t=i*tau/11
  x=.235*cos(t);y=.25*sin(t)
  cyl(x,y,.095,.092,.36+.149*cos(t*4),'474e58',.065,7)
  if i%3==0:
   cyl(x,y,.41,.056,.482,'756953',.048,7)
   arc3(x,y,.639,.046,.017,'d8ac69',9)
 for j in range(17):rock(R.uniform(-.356,.356),R.uniform(-.284,.284),.006,.121,'595c61')
 G('pilot')
 # Single-deck ship with a survey mast
 for j,c in enumerate(['ab462a','fff8d9','235172']):
  h=.083+.063*j
  ringmesh([[(r*cos(a)*(.99+.076*cos(a)),r*.29*sin(a),h+t+.047*cos(a)**6)for a in (tau*k/23 for k in range(23))]for t,r in [(-.044,.531+.047*j),(.041,.589+.047*j)]],c,True)
 ball(0,0,.208,.604,.172,.044,'223e55',23,7)
 for j in range(2):
  box(-.101-.045*j,0,.244+j*.096,.591-.205*j,.243-.028*j,.101,'fff7df',.011)
  for k in [-1,1]:
   for m in range(6-2*j):box(-.326+m*.088+.027*j,k*(.123-.014*j),.257+.093*j,.062,.006,.046,'164369')
 cyl(-.302,0,.454,.059,.158,'dd491d',n=12)
 cyl(.006,0,.533,.021,.393,'e4d7ad',n=10)
 box(.075,0,.689,.128,.026,.071,'e64034')
 G('cairn')
 for j in range(6):
  cyl(0,0,.029+.062*j,.104-.011*j,.064,['8e4528','ac5328','dd7830','db933d','f7b737','ffe3b3'][j],n=16)
 G('mafic')
 for j in range(7):
  a=tau*j/7
  x=.163*cos(a);y=.16*sin(a)
  cyl(x,y,.028,.116,.266+.136*cos(a*3),'414858',.104,6)
def weatherkit():
 def palms(x,y,z,s):
  first=cursor()
  sweep([(0,0,0,.094),(.043,.027,.48,.057),(.139,.025,.95,.063),(.153,.024,1.21,.057)],'996335',10)
  for j in range(13):
   a=tau*j/7+.327
   r=.708-.237*(j//7)
   co=['11745b','2c9556','5dae37','2e8342','498c35'][j%5]
   blade((.151,.021,1.153),(.16+r*cos(a),.021+r*sin(a),.943+.369*(j//7)+.091*cos(j*2.65)),.158,co,.063,.239,True)
  for j in range(4):ball(.157+.082*cos(j*1.86),.026+.079*sin(j*1.861),1.132,.056,.059,.072,'9c6a2d')
  pose(first,(x,y,z),size=s)
 def terrace(x,y,w,d,h,c):
  bevel(x,y,.015+h/2,w,d,h,.138,c)
  bevel(x,y,h*.816,w+.017,d+.021,.052,.137,'bf9769')
  bevel(x,y,h*.623,w+.022,d+.028,.046,.148,'a86a42')
 for frost in [False,True]:
  G('winterVale' if frost else 'orchards')
  stratum(0,0,0,4.31,3.363,.213)
  if frost:bevel(0,0,.031,4.303,3.347,.077,.217,'eef8ff')
  terrace(-.172,1.024,3.914,1.038,.277,'f5faff' if frost else '81b04d')
  for a in range(4):cottage(-1.53+.897*a,.929,.304,.739 if a!=2 else .841,a*2,.016)
  for j in range(13):
   x=-1.926+j*.326
   pine(x,1.355,.285,.572+.458*sin(j*.8)**2,frost)
  road(0,.041,.066,4.222,.627)
  for i in range(3):
   x=-1.38+1.388*i
   patch(x,-.839,.079,1.286,1.018,'d0eafa'if frost else ['d5b03d','6c9c41','bcca59'][i])
   for j in range(5):
    if frost:box(x,-1.202+j*.177,.12,1.192,.104,.019,'f4fcff',.008)
    else:
     for k in range(7):
      v=x+(k-3)*.164;u=-1.205+j*.177
      ball(v,u,.162,.061,.084,.094,['f3c44c','77aa3a','88b14b'][(i+k%2)%3],6,5,True)
   if frost:pine(x,-1.223,.107,.497,True)
   else:leafTree(x,-1.316,.061,.56,i%3)
  for k in [-1,1]:
   for i in range(4):pine(1.93*k,-1.157+.374*i,.067,.457+.276*sin(i)**2,frost)
 G('riviera')
 stratum(0,0,0,4.31,3.363,.213)
 bevel(0,0,.061,4.307,3.34,.113,.221,'38adc8')
 for i in range(3):
  terrace(0,.333+i*.284,4.286-i*.051,2.54-i*.586,.231+.338*i,'efcd78' if i==0 else 'c9b472' if i==1 else '98a345')
 for j in range(5):
  x=-1.617+.807*j
  cottage(x,1,.943,.681 if j!=3 else .859,0,-.031)
  if j%2==0:cottage(x+.31,.229,.625,.633,2,.071)
 for j in range(4):
  x=-1.461+j*.884
  cyl(x,.608,1.221,.076,.734,'6a472a',n=8)
  ball(x,.618,1.518,.137,.147,.629,'285e3f',13,9)
  palms(x+.162,-.426,.284,.595+.158*sin(j))
 for j in range(21):box(R.uniform(-1.931,1.745),R.uniform(-1.596,-.964),.124,.121,.016,.014,'e9fff8')
 first=cursor();vessel(0,0,.452);pose(first,(.478,-1.283,.159),(0,0,.081))
 G('canopy')
 stratum(0,0,0,4.31,3.363,.213)
 bevel(0,0,.043,4.263,3.323,.072,.21,'267d50')
 for k,c in enumerate(['8ea951','eed397','60d4d2','119bbc']):
  rows=[]
  for j in range(46):
   y=-1.658+3.31*j/45
   x=.38*sin(2.7*y)+.167
   v=.686-.093*k
   rows.append([(x+v*(2*i-1),y,.086+.014*k)for i in [1,0]])
  for j in range(45):
   geo(rows[j]+rows[j+1],[(0,2,3,1)],c)
 for j in range(32):
  x=R.uniform(.718,1.817)*(-1 if j%2 else 1);y=R.uniform(-1.423,1.41)
  if abs(x-.38*sin(2.7*y)-.167)<.673:continue
  h=R.uniform(.416,.769)+.24*(1+y)
  if j%3==1:palms(x,y,.069,h*.754)
  else:
   cyl(x,y,h*.323,.049,h*.649,'634239',n=9)
   for i in range(7):
    a=i*tau/7
    ball(x+.163*cos(a),y+.159*sin(a),h*(.678+.069*cos(3*a)),.185,.197,.222,['258345','318552','448535','167556','71a737'][(j+i)%5],9,6,True)
 for j in range(46):
  x=R.uniform(-1.953,1.905);y=R.uniform(-1.49,1.431)
  if abs(x-.38*sin(2.7*y)-.167)<.529:continue
  clump(x,y,.072,.37+R.uniform(.115,.417),j)
 palms(-1.283,.079,.119,1.33);palms(1.655,.371,.13,1.362)
 G('isobar')
 for z,r,h,c in [(-.396,3.614,.239,'264561'),(-.277,3.682,.096,'bc8844'),(-.164,3.734,.172,'245273'),(-.073,3.659,.133,'80c8d6'),(-.028,3.617,.081,'458fbb')]:
  cyl(0,0,z,r,h,c,n=120)
 arc3(0,0,-.012,3.663,.033,'f5cc7c',132)
 for j in range(72):
  a=j*tau/72
  box(3.496*cos(a),3.496*sin(a),.024,.177 if not j%3 else .093,.021,.021,'f4f3d7',0,a)
 for j in range(141):
  a=R.uniform(0,tau);r=R.uniform(.043,3.28)
  box(r*cos(a),r*sin(a),.024,.043+R.random()*.136,.017,.016,'79c8db')
 for i in range(4):
  a=pi/4+i*tau/4
  x,y=2.961*cos(a),2.961*sin(a)
  for j,c in enumerate(['71d3cd','b5e1d5','f2d796','8ab448']):
   ringmesh([[(x+r*.519*cos(t),y+r*.334*sin(t),.031+j*.033+h) for t in (u*tau/31 for u in range(31))for r in [(1+.071*sin(3*t))*(1-.108*j)]]for h in [0,.046]],c,True)
  cottage(x,y,.172,.293,i%3)
  for j in [-1,1]:pine(x+.191*j,y+.028,.171,.368)
 for k in range(2):
  y=3.338*(-1 if k else 1)
  cyl(0,y,.058,.231,.069,'fff5e1',n=24)
  arc3(0,y,.091,.214,.023,'f6c867',32)

def instrument():
 # Fieldwork instruments. Suspended cabin is authored at cable height z=0.
 steel='20475f'; night='183047'; glass='317aa0'; rim='f3ce83'; snow='f8f4de'
 G('cabinLift')
 for j in [-1,1]:
  tube((j*.116,-.03,-.034),(j*.116,.025,-.034),.056,steel,n=14)
  tube((j*.116,-.049,-.034),(j*.116,-.034,-.034),.022,rim,n=12)
 box(0,-.061,-.056,.359,.024,.045,steel,.01)
 tube((0,-.067,-.052),(0,-.011,-.231),.037,steel)
 bevel(0,0,-.246,.649,.563,.072,.095,'ffae28')
 bevel(0,0,-.42,.618,.54,.307,.083,night)
 bevel(0,0,-.591,.654,.571,.205,.084,'d54621')
 bevel(0,0,-.696,.553,.493,.057,.053,steel)
 for j in [-1,1]:
  for k in [-1,1]:
   box(j*.132,k*.271,-.379,.234,.015,.182,glass,.004)
   box(k*.31,j*.11,-.379,.017,.181,.182,glass,.006)
   box(k*.151,j*.28,-.354,.162,.008,.014,'81d7f4')
   ball(k*.21,j*.276,-.602,.031,.013,.033,snow)
  box(0,j*.283,-.527,.518,.012,.036,rim)
  box(j*.329,0,-.539,.015,.451,.032,rim)
  box(0,j*.29,-.491,.019,.018,.417,'ac3e20')
 G('mountainStation')
 for j in [-1,1]:
  for k in [-1,1]:box(j*.329,k*.24,-.092,.068,.066,.453,steel,.008)
 bevel(0,0,.056,1.004,.782,.16,.078,'477581')
 box(0,0,.396,.728,.549,.563,snow,.033)
 box(0,-.281,.353,.378,.031,.436,steel,.005)
 for j in [-1,1]:
  box(.37*j,0,.439,.017,.346,.217,glass)
  for k in [-1,1]:
   box(.367*j,.177*k,.439,.032,.039,.241,'b94513')
  box(.276*j,-.287,.441,.092,.014,.132,'d7ac4b')
 bevel(0,0,.701,.974,.706,.083,.087,'b74125')
 bevel(0,0,.745,.891,.699,.067,.061,'e06c2f')
 cyl(0,0,.967,.041,.465,steel,n=14)
 box(0,0,1.177,.162,.392,.093,steel,.017)
 G('windSock')
 cyl(0,0,.053,.157,.088,steel,n=18)
 cyl(0,0,.551,.026,1.021,'4f636f',n=16)
 for j in range(4):
  cyl(0,0,.216+.208*j,.031,.104,'e7bf61',n=13)
 ball(0,0,1.107,.061,.062,.057,'f69417')
 for j in range(2):tube((0,0,1.057),(.204,.148*(-1 if j else 1),1.072),.012,steel,n=8)
 for j in range(6):
  r=.144-.012*j
  tube((.201+.144*j,0,1.082-.007*j*j),(.345+.144*j,0,1.082-.007*(j+1)**2),r,'ec532b' if j%2==0 else snow,r-.012,18)
 G('collector')
 cyl(0,0,.061,.493,.124,steel,n=56)
 cyl(0,0,.127,.465,.034,rim,n=48)
 cyl(0,0,.167,.418,.054,glass,n=48)
 for j in [-1,1]:
  cyl(.368*j,0,.944,.034,1.61,steel,n=12)
  cyl(.366*j,0,1.756,.044,.139,rim,n=12)
 arc3(0,0,1.728,.381,.036,'b47835',56)
 arc3(0,0,1.693,.391,.017,rim,56)
 for j in range(19):
  box(.279-(.027 if j%3==0 else 0),-.289,.196+j*.0817,.123 if j%3==0 else .074,.028,.015,steel if j%3==0 else 'f9f5c8')
 G('weatherStation')
 bevel(0,0,.036,1.36,.772,.101,.11,'848f91')
 for a in [-1,1]:
  for d in [-1,1]:
   box(a*.296,d*.23,.352,.049,.05,.571,'4f737a')
  tube((a*.298,-.205,.578),(-a*.297,-.206,.085),.022,steel)
  tube((a*.298,.205,.578),(-a*.297,.206,.085),.023,steel)
 bevel(0,0,.881,.756,.59,.683,.064,'537687')
 for i in range(10):
  box(0,0,.607+i*.057,.78,.614,.036,'e7f2f3',.009)
 for a in [-1,1]:box(a*.385,-.293,.855,.056,.059,.676,'edf4f2')
 bevel(0,0,1.229,.974,.758,.093,.047,'e2f3ff')
 bevel(0,0,1.287,.932,.714,.052,.037,'ffffff')
 cyl(-.563,.039,.918,.027,1.722,steel,n=14)
 cyl(-.563,.039,1.817,.064,.095,'ef8820',n=12)
 box(-.552,.039,1.721,.601,.043,.031,steel)
 for j in [-1,1]:
  ball(-.563+.295*j,.039,1.754,.101,.085,.072,'df5827')
  box(-.563+.271*j,.039,1.747,.046,.144,.045,'1d475e')
 cyl(.581,-.101,.315,.081,.413,'477f91',n=16)
 cyl(.581,-.101,.576,.084,.142,'2d5768',.145,24)
 arc3(.581,-.101,.638,.134,.018,rim,24)
 G('staff')
 for j in range(10):
  box(0,0,.05+j*.1,.111,.048,.101,'fff9d7'if j%2 else 'dd3917')
  for i in range(4):box(.036,-.026,.021+j*.1+i*.021,.031,.006,.006,steel)
 box(.046,0,.49,.022,.061,1.02,steel)
 cyl(0,0,1.038,.077,.073,'e69920',n=18)
 G('instrumentDeck')
 bevel(0,0,-.148,7.622,4.406,.283,.187,'26485c')
 bevel(0,0,-.086,7.68,4.436,.069,.191,'e3b864')
 bevel(0,0,-.201,7.679,4.422,.026,.193,'8ab0aa')
 for k in [-1,1]:
  for j in [-1,1]:cyl(3.46*k,1.917*j,-.371,.214,.207,night,n=23)
 G('aerial')
 for j in [-1,1]:
  cyl(.228*j,0,.447,.027,.891,steel,n=12)
  for k in [-1,1]:tube((.228*j,0,.636),(.221*j+.176*k,0,.918),.018,steel,n=10)
 bevel(0,0,.947,.893,.135,.093,.037,rim)
 tube((0,0,.975),(0,0,1.385),.021,steel)
 ball(0,0,1.372,.095,.095,.087,'ffa525')

def write():
 plan={}
 for k,title,fn in [('instrument','气象站、索道与水文仪器',instrument),('weatherkit','三地物候与气压场',weatherkit),('volcanic','板块边界与火山地形',volcanic),('expedition','地形调查与河道观察',expedition),('orrery','地球仪、日晷与飞行器',orrery),('cartography','山城与海岛测绘',cartography),('agriculture','作物、灌溉与运输',agriculture),('district','聚落、人口与城市',district),]:
  if subset and k not in subset:continue
  start(k);fn();bake(isolated=True)
  items=list(A.collection.objects);n=len(items);cols=4;rows=(n+cols-1)//cols
  for i,ob in enumerate(items):
   center=sum((Vector(p)for p in ob.bound_box),Vector())/8
   scale=2.226/max(ob.dimensions)
   ob.location=Vector(((i%cols-1.5)*2.617,0,((rows-1)/2-i//cols)*2.261))-center*scale
   ob.scale=(scale,)*3
  plan[k]=(title,{'view':[.123,.267,1],'height':0,'parts':[o.name[len(k)+1:] for o in items]})
 publish('互动地理 · 从城市到地球',{k:v[0]for k,v in plan.items()},{k:v[1]for k,v in plan.items()},'RegionalAtlas.blend','regions.json','原始部件以局部坐标构建，展柜按收藏分组。课件使用未缩放的模型与交互图表组合。',__file__)
if __name__=='__main__':write()

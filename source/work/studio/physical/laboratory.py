"""Blender source for the movable adapters, electrodes and test specimens.
Use Blender 5.2 --background --factory-startup -P physical/laboratory.py
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from workshop import *
def analyst():
 G('island')
 for i in [-1,1]:
  for j in [-1,1]:footing(i*2.961,j*.941,-.227,.155)
 skirt(6.827,2.586,.205,-.292,-.131,ink,.033)
 skirt(6.877,2.646,.21,-.219,-.087,teal,.034)
 skirt(6.892,2.663,.212,-.164,-.012,alloy,.045)
 skirt(6.82,2.602,.196,-.096,.006,ivory,.032)
 for i in [-1,1]:
  for j in [-1,1]:bolt(3.248*i,1.111*j,.011,.056)
  for j in range(4):box(i*(3.284-.094*j),-1.322,-.115,.035,.032,.091,silver,.006)
 G('retortPost')
 skirt(1.23,1.227,.163,.006,.091,ink)
 skirt(1.234,1.207,.162,.054,.135,steel)
 drum(0,0,.205,.259,.219,lead)
 drum(0,0,.299,.264,.068,silver)
 drum(0,0,2.092,.069,3.783,steel)
 drum(0,0,3.989,.084,.072,ink)
 for j in range(4):
  a=pi*j*.5+.786
  bolt(.627*cos(a),.627*sin(a),.138,.044)
 G('ringClamp')
 for z,r,c in [(0,.15,lead),(.096,.138,silver),(-.096,.138,silver)]:drum(0,0,z,r,.135 if not z else .062,c)
 knob(.002,-.145,0,.118,orange)
 tube((.095,0,0),(.937,0,0),.062,silver,n=16)
 hoop(1.579,0,0,.691,.046,lead)
 G('clipArm')
 drum(0,0,0,.136,.249,lead)
 knob(.001,-.132,0,.107,orange)
 tube((.073,0,0),(1.184,0,0),.049,steel,n=16)
 box(1.281,0,0,.273,.227,.127,lead,.02)
 for j in [-1,1]:
  box(1.612,j*.155,.004,.408,.086,.121,ink,.019)
  box(1.684,j*.153,0,.353,.113,.133,teal,.018)
 G('pedestal')
 for z,r,h,c in [(.03,.816,.063,ink),(.083,.831,.081,steel),(.137,.817,.057,teal),(.165,.773,.05,pearl),(.189,.667,.053,alloy)]:
  drum(0,0,z,r,h,c,.014,8)
 hoop(0,0,.226,.494,.024,steel)
 G('warmBath')
 drum(0,0,.318,1.05,.505,ivory,.046)
 drum(0,0,.115,1.068,.115,ink)
 drum(0,0,.555,1.041,.076,alloy)
 drum(0,0,.59,.954,.071,lead)
 hoop(0,0,.641,.91,.032,silver)
 for k in range(4):hoop(0,0,.632,.157+k*.186,.027,copper)
 knob(.004,-1.057,.357,.161,orange)
 for k in [-1,1]:
  for j in [-1,1]:footing(k*.601,j*.573,.091,.093)
  for j in range(5):
   t=.346+j*.099
   box(k*1.05*sin(t),-1.048*cos(t),.339,.049,.052,.183,lead,.014,k*t)
 G('cellCaddy')
 skirt(2.216,1.825,.184,.006,.186,lead,.043)
 skirt(2.153,1.756,.165,.102,.22,ivory,.026)
 for j in [-1,1]:
  box(j*1.027,0,.221,.178,1.714,.202,teal,.04)
  for i in [-1,1]:
   bolt(j*1.024,i*.717,.326,.052)
   drum(j*1.017,i*.619,.642,.046,.743,steel,.007,12)
  box(j*1.018,0,1.022,.171,1.539,.128,lead,.021)
  knob(j*.73,-.867,.161,.103,teal if j<0 else orange)
 G('leadClip')
 for i in [-1,1]:
  box(0,i*.094,.119,.303,.081,.342,alloy,.018)
  box(0,i*.126,.124,.211,.044,.256,lead,.014)
  box(0,i*.076,.313,.3,.136,.137,ink,.03)
 drum(0,0,.427,.12,.148,steel)
 drum(0,0,.527,.096,.09,brass)
 cross(0,-.165,.117,.062)
 G('crucible')
 lathe([(.004,.387),(.042,.478),(.146,.632),(.314,.754),(.493,.848),(.538,.848),(.54,.761),(.408,.71),(.165,.492),(.137,.3),(.125,.006)],ivory)
 hoop(0,0,.521,.813,.038,silver)
 hoop(0,0,.08,.492,.035,pearl)
 for i in [-1,1]:box(i*.851,0,.437,.363,.327,.126,silver,.051)
 G('wax')
 drum(0,0,.058,.68,.111,steel)
 drum(0,0,.098,.641,.102,alloy)
 hoop(0,0,.153,.594,.021,ink)
 drum(0,0,.232,.451,.198,brass,.024)
 drum(0,0,.296,.39,.177,bronze)
 drum(0,0,.355,.476,.123,brass)
 G('meter')
 skirt(2.364,1.185,.192,.002,.159,ink)
 skirt(2.382,1.191,.188,.117,.293,steel)
 box(0,0,.817,2.282,.989,1.339,teal,.105)
 box(0,-.489,.916,2.176,.094,1.049,ivory,.041)
 box(0,-.552,1.038,1.93,.054,.625,lead,.021)
 box(0,-.595,1.034,1.852,.066,.564,night,.021)
 for j in [-1,1]:
  knob(j*.751,-.585,.553,.135,orange if j>0 else teal)
  drum(j*.717,0,1.511,.139,.142,black if j<0 else red)
  drum(j*.717,0,1.627,.089,.141,brass)
  for i in range(6):box(1.142*j,.318-i*.111,1.031,.04,.041,.442,lead,.008)
 G('sampleStopper')
 lathe([(0,.119),(.313,.183),(.362,.194),(.396,.181)],rubber)
 drum(0,0,.393,.211,.087,steel)
 box(0,0,.552,.393,.162,.271,teal,.057)
 G('rack')
 skirt(4.953,1.131,.156,.024,.169,'855034')
 skirt(4.947,1.121,.154,.098,.204,'c88649')
 for i in [-1,1]:
  box(2.328*i,0,.848,.161,1.082,1.496,'b47341',.041)
  for j in [-1,1]:bolt(2.321*i,.392*j,1.606,.049)
 for h in [.273,1.268]:
  for i in [-1,1]:
   box(0,.413*i,h,4.656,.143,.164,'da934e',.028)
  for j in range(5):
   box((j-2)*.994,0,h,.171,.828,.168,'ce8744',.02)
 G('spectrometer')
 skirt(5.829,1.433,.264,-.102,.083,ink)
 box(0,0,1.572,5.783,1.154,3.159,teal,.173)
 box(-.12,-.555,1.635,5.29,.131,2.947,alloy,.041)
 box(-.23,-.65,1.701,4.918,.133,2.581,ink,.037)
 for j in [-1,1]:
  knob(2.538,-.642,1.713+.96*j,.172,orange if j>0 else teal)
  for i in range(7):box(j*2.875,.355-i*.116,1.791,.054,.052,1.186,ink,.016)
 for j,c in enumerate([gold,red,emerald]):front(2.509,-.653,1.931-.227*j,.061,.083,c)

def industry():
 G('wafer')
 drum(0,0,.092,1.248,.163,steel,.037,64)
 drum(0,0,.169,1.213,.079,ink,.018,64)
 for i in range(-4,5):
  for j in range(-4,5):
   if i*i+j*j>16.71:continue
   x,y=i*.254,j*.254
   box(x,y,.201,.241,.243,.039,[blue,blue2,teal][(i+j)%3],.004)
   box(x,y,.225,.126,.106,.022,ink,.003)
   box(x-.091,y,.228,.032,.199,.024,brass)
 G('chipCase')
 for i in [-1,1]:
  for j in range(13):
   u=.155*(j-6)
   box(i*1.287,u,.102,.379,.081,.123,brass,.018)
   box(u,i*1.287,.102,.082,.379,.123,brass,.018)
 box(0,0,.215,2.341,2.342,.253,ink,.054)
 box(0,0,.348,2.238,2.238,.046,lead,.019)
 for i in range(9):
  t=.217*(i-4)
  for j in [-1,1]:
   box(t,.874*j,.373,.019,.401,.015,gold)
   box(.874*j,t,.373,.404,.019,.017,brass)
   bolt(t,j*1.078,.384,.023,.015)
   bolt(1.078*j,t,.384,.023,.015)
 box(0,0,.445,1.536,1.531,.157,alloy,.041)
 box(0,0,.53,1.308,1.317,.102,blue,.024)
 for i in range(4):
  for j in range(4):
   box(.299*(i-1.5),.299*(j-1.5),.589,.291,.286,.027,teal if(i+j)%2 else blue2,.007)
 G('can')
 lathe([(.027,.467),(.069,.482),(.101,.49),(.21,.584),(.25,.592),(2.013,.592),(2.047,.58),(2.213,.49),(2.248,.492)],silver)
 for z in [2.211,.055]:hoop(0,0,z,.471,.041,alloy)
 drum(0,0,2.231,.444,.027,steel,.008)
 hoop(.033,-.014,2.267,.112,.042,alloy)
 box(0,.141,2.254,.173,.167,.032,alloy,.013)
 for i in range(3):hoop(0,0,.344+i*.073,.589,.018,teal)
 for i in range(2):hoop(0,0,1.853+i*.062,.589,.016,blue)
 G('teacup')
 lathe([(.011,.458),(.083,.48),(.11,.506),(.21,.681),(.469,.761),(1.192,.861),(1.239,.866),(1.242,.808),(.988,.774),(.474,.707),(.266,.612),(.178,.416),(.177,.005)],ivory)
 hoop(0,0,1.198,.842,.029,teal)
 for z in [.277,.302,.931,.988]:hoop(0,0,z,.647 if z<.35 else .832,.019,blue)
 path([(.763,0,1.005),(1.284,0,1.192),(1.392,0,.742),(1.132,0,.453),(.719,0,.278)],.095,ivory)
 for j in range(12):
  a=j*pi/6
  ball(.76*cos(a),.76*sin(a),.628,.058,.056,.153,teal if j%2 else blue,12,6)
 G('tote')
 box(0,0,.86,1.777,.647,1.687,teal,.051)
 for i in [-1,1]:
  box(.873*i,0,.834,.05,.568,1.494,aqua,.023)
  path([(-.501,i*.263,1.589),(-.608,i*.263,2.129),(-.301,i*.263,2.483),(.34,i*.263,2.464),(.61,i*.263,2.118),(.49,i*.263,1.575)],.072,teal)
  for j in range(5):box(.273*(j-2),.323*i,.921, .105,.024,1.261,aqua,.006)
 G('beamI')
 for j in [-1,1]:box(0,0,j*.544,3.166,.912,.122,steel,.025)
 box(0,0,0,3.166,.144,1.069,silver,.024)
 for j in range(8):
  x=(j-3.5)*.411
  for s in [-1,1]:cross(x,.099*s,.338,.064)
 G('alloyWire')
 i=index()
 drum(0,0,-.371,.407,2.377,'ec8033',.034)
 for j in range(7):hoop(0,0,.736-j*.042,.401,.023,bronze)
 for j in range(7):
  a=j*tau/6
  if j==6:x=y=0
  else:x=.247*cos(a);y=.247*sin(a)
  drum(x,y,.756,.113,1.587,copper,.024)
  drum(x,y,1.548,.092,.015,brass,.004)
 twist(i,(0,0,0),(0,pi/2,0))
 G('valveWheel')
 for j in range(6):
  a=j*pi/3
  box(.669*cos(a),.669*sin(a),0,.654,.213,.225,brass,.041,a)
  drum(1.027*cos(a),1.027*sin(a),0,.188,.271,bronze,.028)
 hoop(0,0,0,.793,.104,bronze)
 drum(0,0,.018,.442,.296,brass,.038)
 drum(0,0,.12,.282,.126,ink,.013)
 hoop(0,0,.182,.296,.031,bronze)
 G('pumpTower')
 skirt(1.245,1.163,.178,0,.196,lead,.036)
 for s in [-1,1]:
  for r in [-1,1]:bolt(.515*s,.478*r,.207,.06)
 lathe([(.095,.544),(.357,.512),(.554,.427),(2.935,.357),(3.094,.343),(3.167,.246),(3.211,.089)],silver)
 for j in range(3):
  z=.951+j*.814;r=.469-j*.028
  hoop(0,0,z,r,.053,teal)
  hoop(0,0,z+.136,r,.021,steel)
 drum(0,0,3.219,.085,.169,ink)
 box(0,0,3.316,.493,.353,.218,teal,.033)
 for i in [-1,1]:
  path([(.234*i,0,3.307),(.661*i,.016,3.329),(.814*i,.019,3.209),(.816*i,0,1.871)],.046,steel)
  front(.816*i,0,1.857,.097,.21,orange)


def export_kit():
 names={};meta={}
 for k,fn,title in [('analyst',analyst,'检测与分离'),('industry',industry,'材料与制品')]:
  if subset and k not in subset:continue
  start(k);fn();bake()
  items=list(A.collection.objects);cols=3;rows=math.ceil(len(items)/cols)
  for j,ob in enumerate(items):
   center=sum((Vector(coord)for coord in ob.bound_box),Vector())/8;s=2.224/max(ob.dimensions)
   ob.location=Vector(((j%cols-1)*2.964,0,((rows-1)/2-j//cols)*2.462))-center*s
   ob.scale=(s,s,s)
  names[k]=title;meta[k]={'view':[.139,.267,1],'height':0,'parts':[o.name.split('_',1)[1]for o in items]}
 publish('化学实验室',names,meta,'ChemistryStations.blend','laboratory.json','部件以工作轴心建模。玻璃、液体和标尺在网页端按参数装配。',__file__)
if __name__=='__main__':export_kit()

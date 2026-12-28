"""Moving classroom instruments, secondary edition.
Parts exported separately at their joint centres. Pose driven directly by each experiment.
"""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from workshop import *
from math import radians,asin,hypot
mint='31ceac'; amber='ffa31c'; petrol='103552'; plum='5e3a71'; lake='1c75c7'; ocean='14507c'; chartreuse='9dc626'; copperline='bb693e'
def axial(cx,cy,cz,r,h,tone,b=.017,n=36):
 i=index();drum(0,0,0,r,h,tone,b,n);twist(i,(cx,cy,cz),(0,pi/2,0))
def raised(x,y,z,w,h,d,tone,b=.012,r=.048):
 i=index();skirt(w,h,min(w/2,h/2,r),0,d,tone,b);twist(i,(x,y,z))
def faceArc(x,y,z,w,start,end,r,c,steps=48):
 i=index()
 path([(w*cos(t),w*sin(t),0)for t in np.linspace(start,end,steps+1)],r,c,6)
 twist(i,(x,y,z))
def clock(x,y,z,r,surface=ivory,accent=orange):
 for dy,d,wd,c in [(0,.31,1.114,ink),(.144,.149,1.089,alloy),(.234,.079,1.044,steel),(.285,.048,1.015,alloy),(.309,.022,.973,surface)]:front(x,y-dy*r,z,wd*r,d*r,c,.02*r,72)
 i=index()
 hoop(0,0,.284*r,1.022*r,.033*r,alloy,72)
 ticks(0,0,.326*r,.931*r,60,0,tau,ink,5,.779)
 for j in range(12):
  a=j*pi/6
  box(.909*r*cos(a),.909*r*sin(a),.335*r,r*.084,.047*r,.009*r,accent if j==3 else blue,0,a)
 drum(0,0,.352*r,.097*r,.086*r,ink,.018*r)
 drum(0,0,.402*r,.062*r,.067*r,brass,.012*r)
 twist(i,(x,y,z))
def brushedBar(p,q,w,tones,n=24):
 u=Vector(p);v=Vector(q)
 for a,b,c,t in tones:tube(u.lerp(v,a),u.lerp(v,b),w*t,c,n=n)
def meterBox(x,y,z,w,h,d=.222,c=ink):
 raised(x,y,z,w,h,d,c,min(.021,d*.2),.069)
 raised(x,y-d+.01,z,w-.049,h-.046,.02,steel,.009)
 raised(x,y-d-.001,z,w-.083,h-.074,.024,black,.009)
 for s in [-1,1]:
  for t in [-1,1]:cross(x+s*(w*.5-.072),y-d-.021,z+t*(h*.5-.079),.0168)
def ribs(x,y,z,ww,n):
 for k in range(n):
  box(x+(k-(n-1)/2)*ww/n,y,z,ww*.61/n,.018,.081,night,.004)

def contactPress():
 G('forceDeck')
 for i in [-1,1]:
  for j in [-1,1]:footing(2.058*i,1.273*j,-1.064,.186)
 skirt(4.674,3.082,.193,-1.115,-.879,night)
 skirt(4.698,3.096,.196,-1.057,-.855,steel)
 skirt(4.71,3.106,.197,-.92,-.853,silver)
 skirt(4.692,3.078,.195,-.857,-.663,ink)
 skirt(4.662,3.062,.191,-.744,-.594,alloy)
 skirt(4.589,2.931,.174,-.635,-.566,petrol)
 for i in [-1,1]:
  for j in [-1,1]:
   bolt(2.203*i,1.379*j,-.561,.059,.027,alloy)
   skirt(.161,.257,.042,-.534,.071,steel,.014,2.24*i,1.137*j)
   bolt(2.24*i,1.137*j,.08,.048,.014,ink)
  ribs(i*1.897,-1.55,-.812,.461,7)
 meterBox(0,-1.521,-.864,1.908,.477,.111)
 knob(-1.301,-1.568,-.859,.183,'1470c2')
 knob(1.301,-1.568,-.859,.183,orange)
 # Flush scale on a retaining bar at the edge of the foam.
 raised(0,-1.342,-.438,4.487,.217,.087,ivory,.016)
 for k in range(89):
  length=.116 if k%10==4 else .083 if k%5==4 else .047
  box((k-44)*.049,-1.43,-.333-length*.5,.014,.006,length,ink)
 for i in [-1,1]:cross(2.166*i,-1.439,-.451,.044)
 G('foamPad')
 # Dense lattice on the upper skin, progressively compressed around the contact patch.
 w=4.296;d=2.661
 for side in range(4):
  base=side%2
  a=1 if side<2 else -1
  row=[]
  for zz,col in [(-.571,'33809a'),(-.531,'4da8b4'),(-.122,'72c6ce'),(-.063,'92dce0'),(-.026,'bdeeed'),(0,'abe9e2')]:
   p=[(w*x*a*.5,-d*a*.5,zz)if not base else(w*.5*a,d*x*.5*a,zz)for x in np.linspace(-1,1,85 if not base else 53)]
   if row:
    N=len(row)
    geo(row+p,[(i,i+1,i+1+N,i+N)for i in range(N-1)],col,True)
   row=p
 grid=[(w*(i/84-.5),d*(j/52-.5),0)for j in range(53)for i in range(85)]
 geo(grid,[(85*j+i,85*j+i+1,85*j+i+86,85*j+i+85)for j in range(52)for i in range(84)],'95dcd8',True)
 for flag in [0,1]:
  for j in range(1,13 if flag else 21):
   points=[]
   for i in range(61):
    for delta in [-.006,.006]:
     x=(j/(13 if flag else 21)-.5)+delta*.286
     points.append((w*(i/60-.5),d*x,.005)if flag else(w*x,d*(i/60-.5),.005))
   geo(points,[(k,k+2,k+3,k+1)if flag else(k,k+1,k+3,k+2)for k in range(0,120,2)],'5aafb4',True)
 G('forcePlate')
 skirt(1,1,.039,0,.111,'df5b15',.014)
 skirt(.998,.998,.039,.052,.134,'ffa233',.009)
 skirt(.918,.918,.036,.124,.158,'f6bd64',.014)
 for i in [-1,1]:
  for j in [-1,1]:bolt(.398*i,.398*j,.166,.031,.019,alloy)
  for k in range(3):box((k-1)*.062,i*.493,.09,.027,.026,.042,ivory,.004)
 G('forceMass')
 # Each slotted brass weight represents another 50 N.
 lathe([(.003,.297),(.007,.322),(.017,.348),(.039,.352),(.095,.352),(.123,.348),(.131,.307)],bronze)
 drum(0,0,.079,.354,.079,'f7b84d',.007)
 for i in range(38):
  a=i*tau/38
  box(.351*cos(a),.351*sin(a),.079,.009,.012,.043,'ffe5a1',0,a)
 hoop(0,0,.129,.302,.009,'eac07e')
 G('forceCap')
 lathe([(0,.301),(.011,.336),(.033,.352),(.091,.352),(.136,.331),(.151,.227),(.171,.205),(.18,.162)],lake)
 hoop(0,0,.041,.351,.014,alloy)
 drum(0,0,.192,.168,.053,ink)
 drum(0,0,.233,.146,.044,alloy)
 for j in [-1,1]:bolt(.287*j,0,.145,.03,.013,steel)


def timePendulum():
 G('swingFrame')
 # Table at -0.5, knife edge centred at (0, 0, 3.7).
 for i in [-1,1]:
  for j in [-1,1]:footing((2.101 if i>0 else -1.661),j*.741,-.698,.186)
 for w,h,d,c,r in [(4.32,-.747,-.591,ink,.146),(4.332,-.709,-.657,alloy,.155),(4.34,-.613,-.512,blue,.156),(4.333,-.527,-.473,ivory,.169)]:
  skirt(w,2.024,r,h,d,c,.017,.226)
 for j in [-1,1]:
  for s in [-1,1]:
   bolt(.226+1.947*j,.819*s,-.468,.041,.011,steel)
  for n in range(6):box(.219+(1.479+n*.074)*j,-1.015,-.569,.04,.01,.054,alloy)
 # Telescopic column with an engraved scale and a triangular base block.
 for x in [-1.342]:
  skirt(.757,.934,.101,-.473,-.374,ink,.023,x,.069)
  skirt(.672,.821,.092,-.382,-.328,silver,.019,x,.069)
  for dz,r,h,c in [(-.31,.295,.172,steel),(-.235,.291,.038,ink),(-.106,.204,.314,ink),(.016,.23,.092,silver),(.043,.246,.035,brass),(2.061,.101,4.013,alloy),(3.639,.162,.604,lead),(3.429,.184,.054,alloy),(3.82,.201,.041,silver),(3.924,.141,.121,night)]:
   drum(x,.069,dz,r,h,c,.012,28)
  knob(x,-.119,-.099,.111,orange)
  knob(x,-.12,3.71,.107,orange)
  for j in range(27):hoop(x,.069,.631+j*.094,.103,.0048,steel,21,5)
  for y in [-.255,.381]:
   for s in [-1,1]:bolt(x+s*.244,y,-.316,.041,.023,ink)
 box(-.562,.089,3.708,1.739,.41,.229,ink,.051)
 box(-.565,.087,3.806,1.68,.42,.079,silver,.024)
 box(-.552,.089,3.863,1.607,.388,.035,pearl,.014)
 for y in [-.118,.294]:
  for k in range(8):box(-1.035+.095*k,y,3.709,.051,.022,.103,steel,.003)
 for s in [-1,1]:
  box(-.096,.217,3.059,.719,.095,1.119,ink,.04)
  cross(.201*s,-.122,3.642,.041)
 # One tick per degree on the angular scale. Centre of curvature is the true pivot.
 plate=1.32
 def xy(a,r):return r*sin(radians(a)),3.7-r*cos(radians(a))
 def band(r,R,y,color):
  pts=[(x,y,z)for a in np.linspace(-20,20,81)for x,z in [xy(a,r),xy(a,R)]]
  geo(pts,[(j,j+1,j+3,j+2)for j in range(0,len(pts)-2,2)],color,True)
 band(plate-.456,plate+.047,.147,steel)
 band(plate-.421,plate+.017,.14,ivory)
 band(plate-.169,plate-.161,.133,silver)
 for k in range(-19,20):
  a=xy(k,plate-.025)
  b=xy(k,plate-.151 if k%5==0 else plate-.09)
  tube((a[0],.128,a[1]),(b[0],.128,b[1]),.009 if k%5==0 else .005,red if k==0 else ink,n=6)
 for m in range(5):
  front(0,[.083,-.097,-.146,-.203,-.242][m],3.7,[.262,.251,.223,.177,.149][m],[.21,.17,.061,.069,.067][m],[steel,ink,alloy,blue,brass][m])
 # Metric reference post and sighting ruler to the left of the bob.
 raised(-.94,.219,1.753,.424,3.912,.075,steel,.013,.019)
 raised(-.94,.144,1.753,.389,3.866,.012,'ffe5a6',.003,.008)
 for k in range(81):
  z=3.7-k*.0458
  size=.161 if k%5==0 else .071
  box(-.75-size/2,.124,z,size,.013,.013 if k%5==0 else .006,ink)
 G('swingBob')
 lathe([(-.249,.012),(-.232,.104),(-.198,.166),(-.14,.224),(-.076,.247),(-.019,.25),(.092,.238),(.158,.211),(.216,.144),(.245,.086)],blue,n=64)
 drum(0,0,-.005,.256,.052,alloy,.012)
 hoop(0,0,.036,.251,.009,brass)
 hoop(0,0,-.048,.251,.009,brass)
 drum(0,0,.216,.112,.091,bronze,.011)
 drum(0,0,.294,.068,.122,alloy,.011)
 for j in range(5):hoop(0,0,.258+j*.014,.069,.007,ink,25)
 front(0,-.007,.396,.067,.032,ink,.004,24)
 front(0,-.037,.395,.047,.038,silver,.003,21)
 G('watchClock')
 # Pocket chronograph with high contrast sub dial and a separate moving hand.
 clock(0,0,0,.653,ivory,red)
 for i in [-1,1]:
  skirt(.114,.281,.021,-1.967,-.436,steel,.017,.419*i,.25)
  tube((.413*i,0,-.176),(.413*i,.248,-.176),.081,silver,n=19)
  skirt(.368,.446,.075,-1.994,-1.875,ink,.018,.422*i,.197)
  for j in [-1,1]:bolt(.422*i,.196+.168*j,-1.872,.033,.01,alloy)
  a=index()
  drum(0,0,.712,.059,.17,alloy)
  drum(0,0,.805,.096,.095,red if i==1 else blue,.013)
  twist(a,(0,0,0),(0,.648*i,0))
 for r,h,c,z in [(.091,.185,steel,.756),(.145,.096,ink,.853),(.133,.064,brass,.898)]:
  drum(0,0,z,r,h,c)
 meterBox(0,.136,-1.303,1.51,.764,.202)
 G('watchNeedle')
 i=index()
 box(0,.197,0,.037,.731,.019,red,.006)
 drum(0,0,0,.061,.025,orange,.008,19)
 drum(0,0,.018,.035,.019,alloy,.004,13)
 twist(i,(0,0,0))


def bodySweep(stations,color,segments=44):
 rows=[]
 def power(t,p):return math.copysign(abs(t)**p,t)
 for x,width,l,h,shape in stations:
  rows.append([(x,width*power(cos(t),shape)*(1-.061*max(0,sin(t))),.5*(l+h+(h-l)*power(sin(t),shape)))for t in np.linspace(0,tau,segments,endpoint=False)])
 ringmesh(rows,color,True,True)
def paceCourse():
 # A two-lane demonstration track, centred over the 0–30 m scale.
 G('raceTrack')
 for i in [-1,1]:
  for j in [-1,1]:footing(i*3.651,j*1.116,-.298,.174)
 for w,d,h,k,c in [(8.03,2.993,-.315,-.253,night),(8.072,3.057,-.26,-.117,silver),(8.089,3.067,-.228,-.169,petrol),(8.042,3.031,-.15,-.062,alloy),(8.053,3.046,-.079,-.027,ink),(8.039,2.801,-.061,.001,'475669')]:
  skirt(w,d,.115,h,k,c,.013)
 for s in [-1,1]:
  for j in range(42):box((j-20.5)*.188,s*1.351,.006,.187,.093,.017,ivory if j%2==0 else red,.005)
  for v in [-1,1]:
   box(3.936*v,1.428*s,.011,.088,.134,.086,alloy,.017)
   bolt(v*3.936,1.428*s,.065,.036,.016,lead)
  box(0,s*1.434,.017,7.638,.038,.053,alloy,.012)
 for i in range(24):
  box(-3.657+i*.317,0,.008,.176,.035,.009,ivory)
 for y in [-.717,.717]:
  box(-3.105,y,.009,.027,1.197,.009,amber)
  for j in range(4):
   for i in range(14):
    box(3.105+(j-1.5)*.087,y+(i-6.5)*.087,.011,.087,.087,.011,ivory if (i+j)%2 else black)
 for j in range(31):
  h=.163 if j%5==0 else .064
  box(-3.105+j*.207,-1.542,-.045-h*.5,.015,.014,h,petrol)
 for i in [-1,1]:
  x=3.815*i
  for j in [-1,1]:
   tube((x,1.429*j,.037),(x,1.429*j,.314),.031,alloy,n=10)
   drum(x,1.429*j,.111,.065,.167,night,n=16)
   drum(x,1.429*j,.287,.058,.103,orange if i<0 else mint,n=16)
 G('paceConsole')
 # Stationary chassis for the distance–time display.
 for s in [-1,1]:
  x=1.79*s
  box(x,0,.231,.16,.16,1.258,lead,.026)
  box(x,-.095,.296,.081,.041,.725,alloy,.01)
  box(x,-.171,-.129,.187,.428,.261,ink,.029)
  cross(x,-.383,-.146,.051)
 meterBox(0,0,1.391,4.118,2.14,.219,petrol)
 for i in [-1,1]:
  box(i*2.062,-.099,1.403,.097,.163,1.883,silver,.041)
  box(i*2.06,-.147,1.139,.08,.083,.381,blue,.019)
 for n in range(7):
  box(-1.655+.464*n,-.247,1.325,.009,.005,1.362,'2b4760')
  box(-.263,-.247,.644+.227*n,2.806,.005,.009,'2b4760')
 box(-.265,-.251,.644,2.834,.008,.024,silver)
 box(-1.655,-.251,1.324,.024,.008,1.394,silver)
 for j in range(2):front(1.46,-.258,1.69-j*.424,.069,.016,'49c2ff'if not j else 'fe9839')
 G('clockTower')
 box(0,.042,.311,.125,.139,1.037,silver,.029)
 meterBox(0,.087,1.019,1.361,.553,.182)
 box(0,-.049,-.135,.224,.293,.204,steel,.031)
 drum(0,.016,1.328,.109,.112,ink)
 drum(0,.016,1.416,.084,.121,red)
 for color,c1,c2 in [('blueCoupe','1573dd','4bbdff'),('orangeCoupe','f0620d','ffb32d')]:
  G(color)
  # Body lofted from individual full-width cross sections, no billboard.
  bodySweep([(-.662,.196,.175,.327,.55),(-.626,.25,.142,.348,.42),(-.511,.293,.105,.363,.31),(-.384,.294,.098,.373,.28),(-.064,.29,.107,.387,.253),(.216,.294,.106,.372,.25),(.443,.291,.119,.328,.32),(.586,.273,.138,.296,.51),(.661,.231,.151,.269,.481),(.676,.119,.172,.251,.649)],c1)
  bodySweep([(-.467,.209,.31,.366,.41),(-.372,.273,.315,.437,.54),(-.279,.269,.315,.524,.624),(-.195,.245,.32,.563,.562),(-.109,.241,.31,.585,.552),(.043,.228,.313,.575,.52),(.131,.231,.309,.546,.536),(.283,.252,.311,.412,.5),(.377,.214,.304,.339,.461)],'15354a')
  skirt(.339,.387,.103,.561,.587,c1,.008,-.055)
  for j in [-1,1]:
   box(-.025,j*.045,.587,.251,.043,.008,ivory,.002)
   tube((-.424,.219*j,.348),(-.164,.169*j,.579),.019,c1,n=9)
   tube((.321,.216*j,.337),(.087,.181*j,.561),.017,c1,n=9)
   tube((-.119,.266*j,.318),(-.117,.205*j,.568),.019,black,n=9)
   tube((-.53,.269*j,.333),(.413,.268*j,.328),.016,c2,n=7)
   for s in [-1,1]:
    x=.409*s
    for k in [0,1]:
     path([(x+.169*cos(t),j*.296,.143+.171*sin(t)+.019*k)for t in np.linspace(.06,pi-.06,12)],.017,black if not k else c2,7)
   box(-.01,.288*j,.161,.545,.036,.064,c2,.015)
   box(-.01,.302*j,.16,.517,.011,.022,ivory,.005)
   box(.171,.301*j,.371,.143,.097,.051,c1,.018)
   box(-.086,.29*j,.29,.081,.019,.021,silver,.009)
   tube((-.579,.166*j,.306),(-.607,.176*j,.455),.018,black,n=9)
   box(-.607,.268*j,.451,.171,.029,.127,ink,.012)
   box(.585,.19*j,.279,.126,.099,.049,'fff6b7',.017,-.22*j)
   box(-.644,.148*j,.28,.039,.157,.046,'ff4421',.011)
   tube((.167,.049*j,.367),(.594,.049*j,.306),.024,ivory,n=8)
   for i in range(3):box(.444+i*.041,.122*j,.332-.009*i,.017,.062,.016,ink,.006)
  box(-.641,0,.18,.046,.502,.042,ink,.009)
  box(.614,0,.151,.113,.502,.045,black,.009)
  box(.659,0,.204,.05,.271,.078,ink,.011)
  box(-.614,0,.454,.113,.565,.031,c2,.019)
 G('alloyWheel')
 i=index()
 lathe([(-.064,.105),(-.061,.127),(-.038,.144),(.031,.144),(.054,.14),(.067,.117)],black,n=40)
 for j in range(33):
  a=j*tau/33
  box(.143*cos(a),.143*sin(a),.006,.006,.008,.093,lead,.001,a)
 drum(0,0,.071,.104,.021,silver,.007,32)
 drum(0,0,.083,.09,.023,ink,.002,32)
 for j in range(8):
  a=tau*j/8
  box(.053*cos(a),.053*sin(a),.095,.084,.021,.015,alloy,.005,a+.21)
 drum(0,0,.107,.033,.007,brass,.002,10)
 twist(i,(0,0,0))
 G('signalVan')
 # Radio beacon van. Origin at the source, road plane z=-1.014.
 skirt(1.686,.857,.071,-.812,-.526,night,.021,-.195)
 box(-.457,0,-.489,1.184,.857,.882,'f2fcff',.061)
 box(-.459,0,-.087,1.159,.881,.057,silver,.024)
 box(-.459,0,-.07,1.053,.811,.042,ivory,.014)
 bodySweep([(.059,.391,-.777,-.161,.386),(.213,.423,-.761,-.151,.251),(.459,.414,-.76,-.171,.273),(.561,.398,-.777,-.222,.277),(.781,.398,-.752,-.493,.217),(.86,.376,-.791,-.512,.245),(.936,.246,-.731,-.596,.328)],'edf7fe')
 box(.344,0,-.345,.53,.829,.247,ink,.07)
 i=index();box(0,0,0,.092,.771,.339,'1c4459',.026);twist(i,(.646,0,-.306),(0,-.612,0))
 box(.922,0,-.76,.099,.814,.128,lead,.026)
 box(.933,0,-.639,.062,.445,.159,ink,.014)
 for j in range(4):box(.966,0,-.584-j*.036,.019,.411,.013,silver)
 for j in [-1,1]:
  box(.904,.314*j,-.574,.071,.139,.082,'ffda83',.021)
  box(.476,.481*j,-.393,.064,.166,.092,night,.018)
  box(-1.038,.334*j,-.591,.043,.069,.219,red,.015)
  box(-.458,.424*j,-.522,1.161,.046,.125,blue,.009)
  box(.461,.416*j,-.553,.643,.044,.112,lake,.008)
  box(-.667,.427*j,-.249,.513,.029,.233,petrol,.036)
  for k in range(6):box(-.224+k*.044,.427*j,-.263,.02,.027,.107,steel,.003)
  box(.213,.425*j,-.487,.111,.017,.039,alloy,.007)
  for k in [-.722,.577]:
   path([(k+.254*cos(a),j*.423,-.8+.254*sin(a))for a in np.linspace(.015,pi-.015,16)],.029,lead,10)
 box(.094,0,-.137,.592,.74,.115,ivory,.047)
 box(.03,0,-.051,.257,.766,.071,night,.021)
 for j in [-1,1]:box(0,.245*j,.039,.203,.24,.108,lake if j==-1 else red,.037)
 box(0,0,.038,.197,.233,.098,pearl,.021)


def azimuthCircle():
 G('motionWheel')
 # Fixed graduated scale. The fixed radius prevents automatic camera compensation
 # from hiding the physical change of the radius.
 for s in [-1,1]:
  for j in [-1,1]:footing(s*1.893,j*.516,-3.951,.227)
  box(s*1.191,.602,-2.754,.415,.512,1.984,steel,.102)
  i=index()
  box(0,0,0,.139,.169,1.247,lead,.044)
  twist(i,(s*1.49,.383,-3.226),(0,-.382*s,0))
  raised(s*1.256,.251,-3.554,.494,.294,.462,ink)
 skirt(4.891,1.948,.264,-4.021,-3.827,night,.024,0,.29)
 skirt(4.904,1.938,.265,-3.968,-3.761,silver,.026,0,.29)
 skirt(4.906,1.936,.263,-3.874,-3.788,ink,.017,0,.29)
 skirt(4.871,1.898,.251,-3.786,-3.691,ivory,.021,0,.29)
 for j in [-1,1]:
  for k in range(5):box(j*(1.388+k*.134),-.682,-3.845,.088,.01,.067,lead)
  bolt(j*2.2,-.393,-3.676,.071,.023,steel)
 meterBox(0,-.447,-3.802,2.213,.522,.251)
 i=index()
 for z,r,h,c in [(-.56,3.267,.392,night),(-.461,3.367,.383,steel),(-.388,3.388,.128,silver),(-.301,3.378,.093,ink),(-.179,3.318,.228,steel),(-.133,3.254,.156,ivory)]:
  drum(0,0,z,r,h,c,.039,112)
 # Subdivided porcelain face, receiving only local occlusion from each engraved circle.
 rows=[[(r*cos(t),r*sin(t),-.052)for t in np.linspace(0,tau,124,endpoint=False)]for r in np.linspace(.056,3.203,25)[::-1]]
 ringmesh(rows,ivory,True,False)
 hoop(0,0,-.093,3.252,.074,ink,144,11)
 hoop(0,0,-.054,3.265,.028,brass,137,8)
 ticks(0,0,-.042,3.158,180,c=ink,step=5,r2=.931)
 for j in range(12):
  a=j*pi/6
  box(3.06*cos(a),3.06*sin(a),-.032,.177,.069,.017,orange if j in [0,3,6,9]else blue,.005,a)
  tube((.361*cos(a),.361*sin(a),-.038),(2.694*cos(a),2.694*sin(a),-.038),.007,silver,n=6)
  cyl(3.246*cos(a+.2618),3.246*sin(a+.2618),.022,.043,.041,alloy,n=13)
 for j in range(3,12):
  hoop(0,0,-.032,j*.25,.008 if j%4 else .016,silver if j%4 else blue2,88,6)
 for r,h,c,z in [(.659,.165,ink,-.038),(.548,.122,silver,.026),(.354,.397,steel,.113),(.413,.084,alloy,.293),(.34,.149,petrol,.381),(.226,.112,brass,.46),(.143,.034,lead,.523)]:drum(0,0,z,r,h,c,.013,38)
 for j in range(6):
  a=j*pi/3
  bolt(.517*cos(a),.517*sin(a),.109,.054,.046,night)
 twist(i,(0,0,0))
 G('travelArm')
 box(.5,-.217,0,1,.145,.145,steel,.029)
 box(.5,-.288,0,.987,.023,.064,alloy,.011)
 for j in range(18):
  box(.063+.051*j,-.305,.046,.01,.017,.041,ink)
 G('rotatingMass')
 i=index()
 drum(0,0,.024,.237,.205,ink)
 drum(0,0,.146,.256,.077,brass)
 lathe([(.164,.024),(.18,.163),(.214,.22),(.303,.267),(.382,.277),(.472,.252),(.579,.188),(.644,.066),(.653,.016)],orange)
 hoop(0,0,.334,.271,.019,'ffecba')
 hoop(0,0,.391,.274,.014,ivory)
 twist(i,(0,0,0))

def recorder():
 # Reusable self-contained measurement station with time-domain and channel inputs.
 G('observationPanel')
 # Bottom contacts at height 0.036. Screen is 3.76 x 2.023.
 for j in [-1,1]:
  for k in [-1,1]:
   footing(1.776*j,.418*k,.162,.139)
  skirt(.518,1.102,.111,.149,.244,ink,.011,1.756*j)
  skirt(.482,1.068,.089,.218,.285,alloy,.009,1.756*j)
  box(1.754*j,.047,.529,.159,.229,.515,steel,.028)
  for k in [-1,1]:bolt(j*1.759,.388*k,.298,.047,.014,steel)
  knob(1.754*j,-.102,.459,.092,lake)
 raised(0,.28,1.676,4.402,2.367,.492,petrol,.034,.138)
 raised(0,-.212,1.676,4.361,2.339,.068,silver,.017,.127)
 raised(0,-.264,1.676,4.322,2.309,.028,ink,.011,.112)
 raised(-.142,-.286,1.676,3.936,2.164,.031,lead,.011,.109)
 raised(-.142,-.309,1.676,3.898,2.132,.023,night,.009,.088)
 for j in [-1,1]:
  for k in [-1,1]:cross(2.087*j,-.302,1.676+k*1.071,.031)
 for j,c in enumerate([teal,blue2,orange]):
  knob(1.974,-.304,2.467-.407*j,.121,c)
 for j in range(7):box(1.977,-.294,.799+j*.081,.168,.016,.038,night,.013)
 for j in range(25):box(-1.574+.131*j,0,2.866,.078,.241,.027,steel,.009)
 G('monitorLeg')
 box(0,0,.499,.161,.156,.972,steel,.021)
 box(0,-.081,.499,.067,.019,.962,silver,.008)
 for z in [.029,.938]:
  box(0,0,z,.204,.203,.125,ink,.019)
  cross(0,-.103,z,.048)

def brake():
 G('forceShoe')
 # Hardwood block with a replaceable sole, a loop, a recessed weight plate and probes.
 skirt(1.63,1.108,.09,0,.058,ink)
 skirt(1.619,1.091,.079,.049,.108,lead)
 skirt(1.604,1.079,.063,.081,.711,'cd8241')
 for j in range(18):
  h=.156+.029*j
  for k in range(2):
   x=-.697+k*.723
   w=.417+.152*sin(3*j+k)
   y=-.54
   p=[(x+u*w,y-.002,h+.009*sin(4*u+j))for u in np.linspace(.01,.997,10)]
   path(p,.0039,'a96027'if(j+k)%3 else'fbc881',4)
 skirt(1.578,1.047,.056,.648,.719,bronze)
 skirt(1.624,1.106,.056,.713,.788,silver)
 skirt(1.46,.952,.061,.758,.812,brass)
 for i in [-1,1]:
  for j in [-1,1]:
   bolt(i*.645,.356*j,.821,.038,.013,steel)
  i0=index()
  hoop(0,0,0,.145,.034,alloy,29)
  twist(i0,(i*.966,0,.38))
  axial(.828*i,0,.38,.091,.127,steel)
 meterBox(0,-.544,.386,1.187,.367,.073)
 G('bufferGuide')
 box(0,0,.911,.306,1.341,1.827,steel,.076)
 skirt(.794,1.402,.091,.018,.135,ink,.015)
 for j in [-1,1]:
  box(.111,j*.582,.819,.196,.134,1.531,night,.021)
  box(.093,j*.568,.746,.212,.174,.928,blue,.019)
  bolt(.277,.509*j,.156,.053,.023,brass)
 for y in [-.709,.709]:
  for j in range(7):box(.028,y,1.562-.112*j,.201,.029,.055,alloy,.009)
 for rad,x,w,f in [(.485,.175,.064,ink),(.476,.226,.079,silver),(.364,.27,.066,brass),(.403,.31,.121,lead)]:
  axial(x,0,.714,rad,w,f)
 G('bufferPiston')
 for x,r,w,c in [(-.122,.241,.241,steel),(-.057,.429,.138,brass),(.004,.454,.104,alloy),(.061,.435,.056,red),(.132,.394,.173,ink)]:
  axial(x,0,0,r,w,c)
 for j in range(7):axial(.091+j*.019,0,0,.403,.007,rubber,.002)
 G('loadBall')
 ball(0,0,0,.543,.543,.543,orange,49,33)
 hoop(0,0,0,.538,.023,'ffcf75',64)
 for i in [-1,1]:hoop(0,0,i*.065,.536,.014,'fff1af',61)
 front(0,-.529,0,.102,.032,bronze,.009,19)
 cross(0,-.557,0,.058)


def hookeFrame():
 G('springFrame')
 x=-.714
 for j in [-1,1]:
  for i in [-1,1]:
   footing(-.247+j*.733,.584*i,-.147,.119)
   bolt(-.247+j*.709,.503*i,.013,.037,.019,alloy)
 skirt(1.943,1.447,.151,-.168,-.063,ink,.022,-.247)
 skirt(1.948,1.451,.152,-.13,-.088,blue2,.011,-.247)
 skirt(1.913,1.423,.146,-.084,0,alloy,.017,-.247)
 for z,r,h,c in [(.096,.237,.133,steel),(.183,.188,.086,brass),(.29,.148,.176,ink),(2.682,.096,4.835,silver),(4.721,.131,.127,lead)]:
  drum(x,.261,z,r,h,c)
 box(-.014,.148,4.972,1.951,.683,.271,ink,.044)
 box(-.047,.148,5.062,1.812,.711,.076,steel,.023)
 for u in [-.876,.792]:cross(u,-.194,4.938,.057)
 for j in range(9):box(.109+.067*j,-.191,4.923,.022,.018,.08,blue2,.003)
 drum(0,0,4.793,.178,.162,bronze)
 drum(0,0,4.76,.191,.065,brass)
 drum(0,0,4.694,.118,.097,steel)
 for z in [.357,4.653]:
  box(-.739,.144,z,.301,.345,.13,ink,.029)
  cross(-.758,-.039,z,.042)
 G('springBuckle')
 drum(0,0,.008,.275,.067,steel)
 drum(0,0,-.034,.244,.09,ink)
 drum(0,0,-.102,.1,.096,brass)
 i0=index()
 hoop(0,0,0,.086,.027,silver,27);twist(i0,(0,0,-.193))
 box(-.288,-.102,.001,.399,.045,.043,red,.012)
 i0=index();path([(-.429,0,-.055),(-.519,0,.001),(-.429,0,.055)],.018,red,7)
 twist(i0,(0,-.102,0),(0,0,0))
 G('springPull')
 i=index();hoop(0,0,0,.08,.019,brass,27);twist(i,(0,0,-.26),(0,pi/2,0))
 tube((0,0,-.209),(0,0,-.356),.033,bronze,n=10)
 for z,r,h,c in [(-.354,.154,.073,steel),(-.419,.28,.071,brass),(-.581,.296,.308,orange),(-.782,.285,.117,bronze),(-.803,.301,.049,ink)]:
  drum(0,0,z,r,h,c)
 for j in range(31):
  a=j*tau/31;box(.292*cos(a),.292*sin(a),-.391,.015,.023,.063,alloy,.004,a)
 raised(0,-.291,-.592,.478,.216,.037,ink)
 G('flightLauncher')
 for x in [-.978,-.361]:
  skirt(.293,.601,.053,-.389,-.207,steel,.019,x)
  box(x,0,-.261,.19,.536,.262,ink,.025)
  cross(x,-.307,-.298,.058)
 # Level channel with graduated guides, a steel spring slide, plunger and knurl.
 skirt(1.35,.651,.056,-.24,-.161,blue,.021,-.644)
 for i in [-1,1]:
  box(-.654,.236*i,-.173,1.305,.092,.083,brass,.012)
  for j in range(17):box(-.112-j*.072,.284*i,-.198,.018,.019,.065 if j%4==0 else .035,ink,.004)
 for u,r,d,tone in [(-1.232,.297,.196,ink),(-1.011,.244,.286,blue2),(-.891,.208,.394,blue),(-.692,.251,.097,alloy),(-.541,.09,.29,steel),(-.382,.141,.065,alloy),(-.307,.106,.088,brass),(-.209,.145,.068,rubber)]:
  axial(u,0,0,r,d,tone)
 for j in range(7):axial(-1.134+.056*j,0,0,.246,.018,brass if j==1 else alloy,.004)
 i0=index();path([(u*.443-.683,.153*cos(17*pi*u),.153*sin(17*pi*u))for u in np.linspace(0,1,184)],.015,bronze,5)
 twist(i0,(0,0,0),(0,0,0))
 box(-.664,0,-.44,.853,.58,.186,lead,.039)
 knob(-.661,-.317,-.421,.132,red)
 G('gimbalTarget')
 for h,r,w,c in [(-.212,.44,.151,ink),(-.141,.475,.049,steel),(-.106,.438,.05,alloy),(-.081,.423,.015,ivory)]:
  drum(0,0,h,r,w,c)
 for j in range(3):hoop(0,0,-.071,.092+.143*j,.012,red if j!=1 else blue2,48)
 for i in [-1,1]:
  box(i*.317,0,-.062,.171,.018,.013,lead)
  box(0,i*.317,-.062,.018,.171,.013,lead)
 G('slideCollet')
 for z,r,h,c in [(.071,.298,.141,steel),(.128,.28,.058,brass),(.176,.204,.143,ink),(.251,.188,.092,alloy)]:
  drum(0,0,z,r,h,c)
 knob(0,-.211,.157,.079,orange)

def slopeChair():
 G('rampPivot')
 for j in [-1,1]:
  skirt(.838,.288,.043,-.403,-.273,ink,.015,0,j*.713)
  box(0,.733*j,-.156,.442,.167,.362,steel,.023)
  front(0,.746*j,0,.234,.155,steel)
  for i in [-1,1]:bolt(.318*i,j*.74,-.254,.043,.024)
 front(0,-.801,0,.082,.198,ink)
 front(0,-.913,0,.188,.107,brass)
 front(0,-.989,0,.132,.093,silver)
 cross(0,-1.046,0,.058)
 G('rampScale')
 # Machined quarter-circle on the front edge. Zero is horizontal to the left.
 for r0,r1,c,d in [(.522,1.014,ink,.015),(.565,.989,ivory,.028),(.531,.548,brass,.043),(.981,.996,alloy,.038)]:
  row=[]
  for r in [r0,r1]:
   row.append([(-r*cos(a),-.891-d,r*sin(a))for a in np.linspace(-.071,1.012,57)])
  for y in range(56):geo([row[0][y],row[0][y+1],row[1][y+1],row[1][y]],[(0,1,2,3),(0,3,2,1)],c)
 for j in range(56):
  a=radians(j);l=.16 if j%10==0 else .133 if j%5==0 else .057
  path([(-r*cos(a),-.95,r*sin(a))for r in [.974-l,.974]],.012 if j%5==0 else .006,ink,6)
 for j in [0,55]:
  a=radians(j);path([(-r*cos(a),-.919,r*sin(a))for r in [.052,.584]],.042,steel,8)
 box(-.886,-.797,-.111,.154,.132,.517,lead,.027)
 skirt(.416,.212,.052,-.389,-.266,silver,.016,-.886,-.798)
 G('rampPointer')
 tube((-.12,0,0),(-.788,0,0),.024,red,n=10)
 path([(-.657,0,.051),(-.826,0,0),(-.657,0,-.051)],.02,red,8)
 front(-.743,0,0,.055,.036,red)
 G('frictionSled')
 skirt(1.056,1.121,.117,.003,.057,rubber)
 skirt(1.072,1.121,.117,.046,.124,ink)
 skirt(1.06,1.113,.114,.084,.35,'d48335',.023)
 for j in range(7):
  v=.121+.032*j
  path([(u,-.557,v+.007*sin(j+u*14)+.005*sin(u*26))for u in np.linspace(-.413,.41,37)],.003,'f8b856'if j%2 else'9d511e',4)
 skirt(1.064,1.117,.117,.291,.415,orange)
 for i in [-1,1]:
  for j in [-1,1]:
   bolt(.412*i,.398*j,.423,.052,.026)
  raised(.431*i,-.558,.241,.086,.244,.027,alloy)
 meterBox(0,-.561,.227,.714,.271,.038)
 drum(0,0,.433,.346,.074,steel)
 G('sledLoad')
 drum(0,0,.056,.397,.111,bronze)
 drum(0,0,.058,.401,.07,brass)
 for j in range(27):
  a=j*tau/27
  box(.398*cos(a),.398*sin(a),.063,.014,.02,.049,'ffda7e',0,a)
 hoop(0,0,.116,.239,.009,alloy)
 drum(0,0,.111,.07,.043,ink)
 G('energyTubes')
 # Three vessels share one scale and height. Their movable contents are handled by
 # the player. Conductors make it clear that these are display channels.
 skirt(3.611,1.314,.198,0,.117,ink)
 skirt(3.619,1.32,.198,.098,.137,blue)
 skirt(3.606,1.311,.198,.135,.201,alloy)
 for j,c in enumerate([blue2,teal,orange]):
  x=1.14*(j-1)
  for z in [.296,3.16]:
   drum(x,0,z,.474,.172,ink)
   drum(x,0,z-.007,.478,.049,c)
   drum(x,0,z+.072,.464,.054,steel)
   hoop(x,0,z+.104,.397,.014,alloy)
  for t in [-1,1]:
   drum(x+.374*t,.216,1.676,.033,2.764,silver,0,12)
   for y in [-1,1]:bolt(x+.261*t,.29*y,3.262,.029,.018)
  for k in range(11):
   z=.391+.266*k
   box(x-.209,-.395,z,.188 if k%5==0 else .094,.014,.019 if k%5==0 else .012,lead)
  meterBox(x,-.48,.201,1.056,.313,.176)
 G('energyCap')
 drum(0,0,0,.38,.032,alloy)
 hoop(0,0,.012,.357,.014,ivory)
 G('trajectoryTrack')
 box(0,0,0,.263,.111,4.048,blue,.034)
 for j in range(81):
  size=.181 if j%10==0 else .116 if j%5==0 else .061
  box(.124-size/2,-.055,-1.92+.048*j,size,.013,.011,ivory,.003)
 for i in [-1,1]:
  box(0,0,1.962*i,.277,.129,.149,ink,.023)
  cross(0,-.069,1.966*i,.031)
 G('launchFlag')
 box(0,0,0,.341,.196,.178,orange,.029)
 knob(0,-.098,0,.062,steel)
 box(.251,0,0,.282,.084,.053,brass,.012)
 G('forceKnuckle')
 i=index()
 hoop(0,0,0,.132,.029,alloy,32)
 twist(i,(0,0,0))
 front(0,0,0,.106,.091,ivory)
 front(0,-.038,0,.093,.052,blue2)
 cross(0,-.081,0,.048)
 G('forceSign')
 for i in [-1,1]:
  skirt(.416,.326,.059,0,.102,ink,.01,i*.736,.097)
  box(i*.736,.084,.359,.132,.125,.573,steel,.019)
  cross(i*.736,.008,.133,.035)
 meterBox(0,.161,.854,2.369,.814,.292)
 for j in range(13):box(.114*j-.684,0,1.261,.076,.178,.032,lead,.009)

def weighingSet():
 G('balanceBed')
 for i in [-1,1]:
  for j in [-1,1]:
   footing(.858*i,.829*j,-.364,.119)
   bolt(.875*i,.782*j,-.075,.036,.025)
 skirt(2.098,2.24,.268,-.419,-.31,ink,.024)
 skirt(2.105,2.232,.263,-.394,-.103,steel,.034)
 skirt(2.116,2.246,.269,-.196,-.115,blue,.025)
 skirt(2.114,2.226,.264,-.162,-.074,alloy,.018)
 for z,r,h,c in [(-.063,1.037,.066,ink),(-.037,.992,.059,lead),(-.021,.952,.038,pearl)]:
  drum(0,0,z,r,h,c)
 for j in range(3):hoop(0,0,-.005,.824-.142*j,.008,silver)
 meterBox(0,-1.055,-.247,1.336,.361,.135)
 for i in [-1,1]:knob(i*.805,-1.113,-.249,.088,teal if i<0 else orange)
 G('volumeRod')
 # Right circular sample. Flats on top and bottom mark the two volume limits.
 drum(0,0,.5,.669,1,'c96b2e',.021,48)
 for i in [0,1]:
  z=.039+.922*i;drum(0,0,z,.6695,.062,'f8aa41',.012)
 for i in range(38):
  a=2*pi*i/38
  box(.666*cos(a),.666*sin(a),.511,.012,.022,.696,'ed8434',.005,a)
 for i in [-1,1]:hoop(0,0,.5+.383*i,.666,.01,brass)
 meterBox(0,-.649,.5,.899,.439,.06)
 G('volumeCollar')
 for z,r,h,c in [(.019,.196,.049,bronze),(.057,.156,.051,brass),(.099,.106,.064,lead)]:
  drum(0,0,z,r,h,c)
 for i in [-1,1]:bolt(i*.31,0,.008,.056,.026,brass)
 G('sampleHandle')
 drum(0,0,-.033,.063,.159,steel)
 knob(0,-.019,.02,.046,red)
 i=index();hoop(0,0,0,.187,.039,brass,43);twist(i,(0,0,.208))
 G('meterArrow')
 path([(-.104,0,.069),(-.237,0,0),(-.104,0,-.069)],.037,orange)
 box(-.082,0,0,.164,.042,.139,orange,.018)
 box(.046,0,0,.136,.068,.211,ink,.018)
 cross(.051,-.047,0,.045)
 G('pressureHead')
 meterBox(0,.169,.057,1.649,.673,.379)
 knob(.679,-.238,.053,.067,teal)
 for j in [-1,1]:
  for i0 in range(3):box(.69*j,.183,-.051+.108*i0,.113,.058,.017,steel)
 box(0,0,-.311,.669,.237,.177,steel,.029)
 drum(0,0,-.364,.236,.103,alloy)
 drum(0,0,-.443,.208,.096,ink)
 for j in range(7):drum(0,0,-.462-.032*j,.167,.018,steel)
 G('depthProbe')
 ball(0,0,0,.277,.277,.277,orange,38,20)
 for i0 in [-1,1]:
  hoop(0,0,.112*i0,.252,.017,alloy)
  front(0,.234*i0,0,.136,.064,ink)
 for j in range(6):
  a=j*pi/3
  front(.069*cos(a),-.276,.07*sin(a),.024,.035,ivory,.004,12)
 drum(0,0,.231,.147,.101,brass)
 drum(0,0,.291,.12,.048,lead)
 front(0,-.273,0,.031,.03,teal,.006,16)
 G('waterGauge')
 raised(0,.014,0,.498,3.106,.087,steel,.012)
 raised(0,-.065,0,.457,3.056,.028,ivory,.012)
 for i in range(51):
  w=.158 if i%10==0 else .093 if i%5==0 else .056
  box(.217-w/2,-.095,1.4-.056*i,w,.008,.022 if i%10==0 else .011,ink,.002)
 for i in [-1,1]:cross(0,-.106,i*1.479,.037)
 G('floatPlank')
 # Variegated end grain, closed edges and corner fasteners.
 skirt(1,1,.052,-.5,.5,'df8a39',.03)
 for x in [-1,1]:
  box(x*.389,0,0,.064,1.008,1.006,bronze,.012)
  for y in [-1,1]:
   bolt(x*.391,y*.424,.503,.023,.014,alloy)
   cross(x*.389,-.505,.385*y,.025)
 for f in range(19):
  z=-.469+f*.052
  path([(u,-.501,z+.006*sin(f+6*u)+.007*cos(12*u+f*.455))for u in np.linspace(-.338,.338,18)],.0033,brass if f%2 else'bf6329',4)
 box(0,0,.501,.569,.449,.014,ink,.007)
 for i0 in range(6):box(0,-.116+.046*i0,.511,.372,.013,.009,alloy,.004)
 meterBox(0,-.498,-.002,.653,.263,.042)
 G('floatTray')
 for i in [-1,1]:
  box(0,i*.784,.089,2.202,.105,.178,lead,.02)
  for j in [-1,1]:bolt(.981*j,.785*i,.177,.036,.019)
 for j in range(-5,6):
  box(.193*j,0,.196,.114,1.74,.091,steel,.017)
  box(.193*j,0,.239,.055,1.716,.011,silver,.007)
 G('floatRim')
 for j in [-1,1]:
  box(0,j*1.049,3.418,4.103,.083,.087,steel,.019)
  box(j*1.994,0,3.418,.096,2.13,.096,steel,.021)
  box(0,j*1.047,.068,4.07,.121,.126,ink,.023)
  box(j*1.985,0,.068,.132,2.121,.126,ink,.023)
  for i in [-1,1]:
   x=i*1.991;y=j*1.033
   drum(x,y,1.691,.057,3.426,alloy)
   for h in [.11,3.346]:
    drum(x,y,h,.102,.241,ink)
    drum(x,y,h,.105,.082,steel)
    drum(x,y,h+.053,.101,.022,blue)
   bolt(x,y,3.479,.071,.037)
 for j in range(31):
  l=.169 if j%5==0 else .091
  box(-1.656+l*.5,-1.089,.198+j*.1,l,.017,.023 if j%5==0 else .013,lead)
 meterBox(0,-1.049,-.065,2.399,.419,.185)
 for i in [-1,1]:knob(i*1.477,-1.127,-.095,.131,teal if i<0 else blue2)

def riggers():
 G('derrick')
 # Open lattice tower, left counterbalanced drum, cross jib and bearing pins.
 for i0 in [-1,1]:
  for j in [-1,1]:
   x=-1.537+.262*i0;y=.273*j
   skirt(.213,.211,.051,0,.138,ink,.016,x,y)
   bolt(x,y,.153,.047,.043,alloy)
   box(x,y,2.342,.077,.076,4.424,'da7126',.014)
 for t in range(9):
  z=.226+.471*t
  for j in [-1,1]:
   for r in [-1,1]:
    tube((-1.537-.262*r,.273*j,z),(-1.537+.262*r,.273*j,z+.465),.023,brass,n=6)
    tube((-1.537+.262*j,-.273*r,z),(-1.537+.262*j,.273*r,z+.465),.023,'f7b642',n=6)
  skirt(.64,.651,.021,z-.018,z+.039,'eaa12c',.012,-1.537)
 skirt(.887,.778,.067,4.395,4.571,steel,.013,-1.537)
 for j in [-1,1]:
  y=.236*j
  for z in [4.548,4.924]:box(-.58,y,z,3.167,.07,.071,brass,.016)
  for i in range(10):
   x=-2.097+.305*i
   tube((x,y,4.556+.363*(i%2)),(x+.305,y,4.556+.363*((i+1)%2)),.035,'f29014',n=8)
  for i in [-1,1]:box(-.581+i*1.534,y,4.735,.061,.079,.39,steel,.012)
  box(.028,y,4.398,.124,.081,.658,lead,.017)
  cross(.028,y-.056,4.293,.039)
  tube((-1.662,y,4.248),(-.771,y,4.621),.034,steel)
 box(-1.964,0,4.507,.579,.837,.477,lead,.052)
 for i in range(4):box(-1.964,-.421,4.347+.09*i,.415,.02,.037,ink)
 for i in [-1,1]:front(-1.557,i*.356,.958,.368,.04,ink)
 for j in range(9):front(-1.557,.043*j-.19,.958,.328,.03,orange)
 knob(-1.557,-.399,.958,.211,blue2)
 front(-1.557,-.536,.958,.094,.109,alloy)
 box(-1.557,0,.426,.828,.879,.491,steel,.059)
 meterBox(-1.554,-.398,.427,.839,.463,.156)
 # Left tangent runs to the drum via a fairlead.
 for v in [-.327,-.409]:front(-.973,v+.31,4.275,.19,.087,ink)
 front(-.973,-.156,4.275,.111,.068,brass)
 cross(-.973,-.206,4.275,.043)
 G('goodsBasket')
 skirt(1.897,1.488,.094,-.109,-.016,ink)
 skirt(1.91,1.497,.096,-.052,.028,'e5a443',.018)
 for i in [-1,1]:
  for j in [-1,1]:
   x=.867*i;y=.688*j
   box(x,y,.165,.09,.094,.338,brass)
   front(x,y,.33,.08,.087,steel)
   front(x,y-.047,.33,.039,.045,silver)
  for z in [.231,.087]:
   box(0,i*.691,z,1.773,.054,.041,silver)
   box(i*.875,0,z,.045,1.368,.047,silver)
 meterBox(0,-.677,.116,.916,.353,.158)
 for j in [-1,1]:
  for k in range(3):
   i=index()
   box(0,0,0,.053,.041,.194,ivory,.004)
   twist(i,(j*(.532+.096*k),-.734,.097),(0,-.379,0))
 G('goodUnit')
 skirt(.512,.293,.037,0,.263,'196198')
 skirt(.482,.272,.036,.257,.29,'5da6cf')
 for j in [-1,1]:
  box(.144*j,0,.143,.049,.301,.291,brass,.012)
 raised(0,-.143,.143,.17,.111,.019,ivory)
 G('pullGrip')
 for r,h,z,c in [(.121,.443,0,red),(.097,.224,.217,lead),(.08,.16,.316,brass),(.092,.097,-.239,ink)]:
  drum(0,0,z,r,h,c)
 for j in range(5):drum(0,0,.107-.064*j,.127,.023,bronze,.004)
 for i0 in [-1,1]:drum(0,0,.193*i0,.159,.063,ink)
 G('liftingEye')
 front(0,0,0,.112,.162,ink)
 cross(0,-.087,0,.059)
 i=index();hoop(0,0,0,.1,.027,silver,34);twist(i,(0,0,-.118))
 G('vectorSleeve')
 drum(0,0,0,.053,.236,alloy)
 front(0,-.023,0,.183,.071,ink)
 front(0,-.061,0,.166,.043,blue)
 i=index();hoop(0,0,0,.161,.014,silver,34);twist(i,(0,-.091,0))
 G('jibBadge')
 raised(0,-.016,0,1.584,.393,.123,brass,.021)
 meterBox(0,-.121,0,1.537,.379,.115)
 for i in [-1,1]:cross(i*.677,-.268,0,.039)

def networks():
 G('gridBase')
 for t in [-1,1]:
  for q in [-1,1]:footing(3.866*t,1.35*q,-2.134,.146)
 skirt(8.681,3.557,.287,-2.196,-2.046,ink,.026)
 skirt(8.696,3.582,.287,-2.13,-2.03,steel,.018)
 skirt(8.681,3.568,.287,-2.07,-2.014,alloy,.016)
 skirt(8.634,3.525,.255,-2.043,-1.867,'ab7657',.022)
 skirt(8.619,3.509,.253,-1.914,-1.822,'6a9e42',.024)
 skirt(8.609,3.49,.251,-1.875,-1.775,'a1c963',.023)
 meterBox(0,-1.743,-2.002,3.107,.443,.178)
 for i in [-1,1]:
  for j in range(7):
   x=(1.981+.108*j)*i
   box(x,-1.78,-2.098,.047,.026,.12,alloy,.011)
  cross(3.62*i,-1.793,-2.114,.057)
  skirt(1.579,1.476,.139,-1.809,-1.774,lead,.009,2.561*i)
  skirt(1.531,1.425,.13,-1.781,-1.762,silver,.008,2.561*i)
 # Road and short service path.
 box(.016,-1.012,-1.766,8.299,.433,.045,steel,.016)
 for i in [-1,1]:
  box(.016,-1.012+.219*i,-1.745,8.306,.046,.055,alloy,.016)
  box(.016,-1.012+.167*i,-1.738,8.296,.016,.011,ivory)
 for i in range(-15,16):box(.267*i,-1.012,-1.74,.128,.019,.011,ivory)
 for x,y,c in [(-.872,-1.126,blue2),(1.753,-.903,orange),(-3.284,-.915,red)]:
  skirt(.281,.128,.024,-1.726,-1.659,c,.011,x,y)
  skirt(.176,.106,.031,-1.661,-1.606,petrol,.016,x,y)
  skirt(.148,.101,.029,-1.631,-1.6,c,.014,x,y)
  for a in [-1,1]:
   for b in [-1,1]:front(x+.092*a,y+.064*b,-1.711,.034,.016,night,.004,12)
 # Low shrubs and trees provide a distance reference.
 rng=np.random.default_rng(4180)
 for x,y,h in [(-3.82,.728,.56),(-3.69,.326,.409),(3.621,-.152,.436),(3.928,.207,.714),(-1.384,.79,.609),(-1.017,.824,.544),(.047,.92,.673),(.437,.85,.759),(.85,1.114,.66),(1.218,1.23,.886),(-2.087,-1.51,.351),(2.93,-1.461,.337),(-.861,-1.433,.334)]:
  tube((x,y,-1.744),(x,y,-1.765+h*.738),h*.054,'805235',h*.03,8)
  for j in range(5):
   a=2.4*j
   ball(x+h*.133*cos(a),y+h*.127*sin(a),-1.77+h*(.62+j*.051),.211*h,.221*h,.286*h,['115f47','248444','2f9052','65a93d','82c539'][j],8,5)
 for j in range(86):
  x,y=rng.uniform(-3.961,3.961),rng.uniform(-1.548,-1.336)
  path([(x,y,-1.783),(x+.026,y+.014,-1.713)],.013,'4e9447',4)
  if j%6==0:ball(x+.026,y+.014,-1.704,.027,.027,.034,brass,6,4)
 G('gridPlant')
 # Transformer installation on concrete foundations
 skirt(1.333,1.169,.091,.003,.089,silver,.012)
 skirt(1.26,1.109,.071,.072,.139,alloy)
 skirt(1.127,.791,.066,.126,.703,'417198',.016)
 skirt(1.169,.82,.062,.676,.732,lead)
 for j in range(16):
  x=-.519+.069*j
  box(x,-.447,.463,.03,.133,.348,'9bb9d0',.007)
 for j in [-1,1]:
  box(.528*j,.004,.412,.038,.858,.56,steel)
  box(.528*j,-.489,.422,.088,.048,.444,lead,.013)
 for i0 in range(3):
  for j in [-1,1]:
   x=.368*(i0-1);y=j*.208
   drum(x,y,.883,.043,.368,bronze,n=12)
   for v in range(4):drum(x,y,.783+v*.068,.075,.039,'289aad'if j<0 else'ccd9e6',n=16)
   drum(x,y,1.071,.048,.079,steel,n=12)
 meterBox(0,-.503,.463,.498,.267,.063)
 raised(0,-.589,.46,.157,.127,.009,'f9d03d')
 path([(.034,-.61,.524),(-.038,-.61,.454),(.019,-.61,.448),(-.031,-.61,.391)],.014,night,5)
 # Grommets and conductor loop
 for i0 in [-1,1]:
  path([(-.479,.119*i0,.312),(-.634,.119*i0,.423),(-.634,.119*i0,.812),(-.365,.19*i0,1.078)],.018,brass,7)
 G('gridHome')
 skirt(1.31,1.202,.101,0,.082,silver)
 skirt(1.24,1.147,.07,.043,.119,pearl)
 box(0,0,.526,1.052,.921,.824,'e8c997',.046)
 for j in [-1,1]:
  i=index()
  box(.299*j,0,.098,.692,1.148,.062,'bc4327',.019)
  for k in range(17):tube((-.005*j,-.534+k*.067,.143),(.608*j,-.534+k*.067,.143),.026,'f88946',n=6)
  twist(i,(0,0,1.133),(0,j*.543,0))
  y=.464*j
  geo([(-.538,y,.876),(.538,y,.876),(0,y,1.218)],[(0,1,2)if j<0 else(0,2,1)],'e2bc89')
  for a in [-1,1]:
   x=.346*a
   box(x,y,.519,.223,.051,.367,ivory,.012)
   for b in [-1,1]:
    for d in [-1,1]:box(x+.048*b,y*1.052,.512+d*.074,.081,.038,.132,'267698',.007)
   box(x,y,.322,.271,.144,.074,alloy,.012)
  box(0,y,.381,.252,.083,.518,'80432c',.017)
  box(0,y*1.11,.494,.161,.015,.138,'edc663')
  box(0,y,.104,.334,.262,.111,'ce8637')
  box(.519*j,.014,.52,.054,.546,.287,ivory,.012)
  for i0 in range(3):box(.546*j,-.144+.145*i0,.528,.031,.121,.221,'397bad',.007)
 tube((0,-.597,1.309),(0,.589,1.309),.055,'b83616')
 box(-.312,.142,1.196,.159,.207,.361,ink,.017)
 box(-.312,.142,1.378,.208,.245,.065,alloy,.011)
 G('gridSolar')
 for i0 in [-1,1]:
  for j in [-1,1]:
   skirt(.18,.166,.019,.001,.061,silver,.009,i0*.633,j*.201)
   drum(i0*.633,j*.201,.123,.032,.211,ink,n=12)
 i=index()
 box(0,0,0,1.726,.87,.064,alloy,.012)
 for u in range(10):
  for v in range(5):
   box(-.761+.169*u,-.332+.167*v,.04,.154,.149,.026,'1457a0'if(u+v)%2 else'236dba',.005)
 twist(i,(0,0,.314),(.432,0,0))

def magneticBench():
 G('gridCabin')
 skirt(.861,.911,.049,0,.069,lead,.012)
 skirt(.771,.816,.032,.071,.526,'7193a6',.017)
 skirt(.793,.866,.036,.5,.569,alloy,.009)
 for j in range(8):box(.064*j-.229,-.431,.291,.028,.064,.293,ink,.008)
 for i0 in [-1,1]:
  y=.225*i0
  drum(.049,y,.761,.038,.368,bronze,n=12)
  for j in range(4):drum(.049,y,.618+.066*j,.063,.029,'deebee',n=12)
  drum(.049,y,.952,.046,.052,steel,n=12)
  path([(-.356,y,.337),(-.429,y,.271),(-.621,y,.218)],.016,ink,6)
 G('magneticBench')
 # A recessed enamel teaching board; small marks on the ellipse are drag detents.
 i=index()
 skirt(7.818,5.54,.312,-.663,-.419,ink,.034)
 skirt(7.836,5.531,.318,-.507,-.417,steel,.017)
 skirt(7.749,5.468,.292,-.438,-.331,alloy)
 skirt(7.684,5.4,.275,-.344,-.321,ivory,.011)
 for x in [-1,1]:
  for y in [-1,1]:
   bolt(3.687*x,2.539*y,-.314,.078,.028,silver)
 for j in range(72):
  a=j*tau/72;x=3.0807*cos(a);y=1.47189*sin(a)
  drum(x,y,-.309,.049 if j%6==0 else .021,.009,blue2 if j%6==0 else silver,.002,12)
  if j%6==0:
   path([(x*(1+.036*u),y*(1+.072*u),-.307)for u in [0,1]],.012,steel,5)
 for r in [.991,1.019]:
  path([(3.0807*r*cos(t),1.47189*r*sin(t),-.31)for t in np.linspace(0,tau,217)],.007,'7f9eb3',5)
 for d in [-1,1]:
  for s in [-1,1]:
   for t in range(9):
    box(d*(3.504-.122*t),s*2.414,-.311,.066,.217,.012,silver if t>1 else steel,.003)
  skirt(.351,.918,.053,-.32,-.126,steel,.018,d*1.115)
  skirt(.347,.778,.057,-.18,-.084,lead,.017,d*1.115)
  for j in [-1,1]:bolt(d*1.119,.402*j,-.129,.042,.021,silver)
 twist(i,(0,0,0))
 G('needle')
 i=index()
 for j,c1,c2 in [(1,'ff532a','b32324'),(-1,'1476dc','073f8c')]:
  pts=[[.486*j,0,0],[0,.111,0],[0,-.111,0],[0,0,.079],[0,0,-.012]]
  geo(pts,[tuple(f if j==1 else f[::-1])for f in [(0,1,3),(0,4,1)]],c1)
  geo(pts,[tuple(f if j==1 else f[::-1])for f in [(0,3,2),(0,2,4)]],c2)
 drum(0,0,.053,.079,.144,brass)
 hoop(0,0,.116,.064,.012,bronze,24)
 bolt(0,0,.131,.043,.012,alloy)
 twist(i,(0,0,0))
 G('particleSpool')
 # Helmholtz apparatus front view with round rule and copper winding
 i=index()
 for r,t,c,z in [(2.829,.074,ink,-.285),(2.794,.067,steel,-.242),(2.652,.044,silver,-.189),(2.361,.018,steel,-.055)]:
  hoop(0,0,z,r,t,c,104)
 for j in range(5):
  hoop(0,0,-.229+j*.064,2.687,.031,'dc7941',104)
 for j in range(36):
  a=j*tau/36
  if j%6==0:
   box(2.684*cos(a),2.684*sin(a),-.072,.363,.304,.482,ink,.032,a)
   box(2.684*cos(a),2.684*sin(a),.165,.266,.287,.047,alloy,.019,a)
   bolt(2.684*cos(a),2.684*sin(a),.193,.068,.027,steel)
  for k in range(5):
   b=a+k*tau/180
   box(2.429*cos(b),2.429*sin(b),-.058,.126 if k==0 else .062,.016,.021,steel,.003,b)
 for j in range(2):
  for i0 in [-1,1]:
   for k in range(6):
    box((1.647+k*.127)*i0,(-1 if j else 1)*2.337,-.051,.082,.191,.031,steel if k%2 else alloy,.009)
 twist(i,(0,0,0))
 meterBox(0,-.131,-2.56,2.803,.462,.193)
 G('generatorAxle')
 # The axle turns on two ball bearings. Stator pillars are separate from the coil.
 skirt(.738,.548,.082,-1.664,-1.51,steel)
 for d in [-1,1]:
  bolt(.266*d,0,-1.495,.062,.038)
 box(0,0,-.886,.258,.226,1.452,ink,.039)
 box(0,-.119,-.934,.081,.035,1.143,alloy,.016)
 for y,r,l,c in [(0,.32,.167,steel),(0,.261,.214,silver),(-.079,.21,.112,ink),(-.118,.148,.108,brass)]:
  front(0,y,0,r,l,c)
 for j in range(10):cross(.254*cos(j*tau/10),-.118,.254*sin(j*tau/10),.028)
 G('coilArmature')
 # Rounded laminations and short insulated core; sliding bars carry the winding.
 for i in [-1,1]:
  box(.563*i,0,0,.852,.116,.296,lead,.034)
  box(.815*i,0,0,.223,.251,.284,steel,.017)
  for k in range(6):
   box(i*(.773+.035*k),0,0,.021,.271,.327,alloy,.007)
 front(0,0,0,.211,.524,ink)
 for k in [-1,1]:
  front(0,.272*k,0,.196,.039,alloy)
  front(0,.306*k,0,.177,.054,bronze)
 G('brushArm')
 skirt(.381,.373,.079,-1.647,-1.527,ink,.013)
 for i in [-1,1]:bolt(i*.12,0,-1.51,.046,.019)
 raised(0,.073,-.809,.141,1.525,.122,steel,.019)
 box(0,0,-.099,.186,.192,.372,ink,.019)
 front(0,-.069,-.085,.127,.082,brass)
 cross(0,-.123,-.085,.064)
 box(0,0,.091,.207,.194,.112,lead,.013)
 G('noiseRail')
 skirt(8.196,2.031,.163,-1.31,-1.126,ink,.023,-.396)
 skirt(8.21,2.059,.168,-1.25,-1.153,blue,.026,-.396)
 skirt(8.165,2.019,.161,-1.169,-1.054,alloy,.021,-.396)
 for x in [-3.963,3.138]:
  for y in [-.807,.807]:
   bolt(x,y,-1.049,.047,.019)
   footing(x,y,-1.273,.163)
 for j in [-1,1]:
  box(.278,-.179+.367*j,-1.021,5.883,.097,.091,lead,.027)
  box(.278,-.179+.367*j,-.988,5.888,.039,.035,silver,.012)
 raised(.257,-.989,-1.156,5.929,.259,.063,ivory,.008)
 for i0 in range(161):
  w=.128 if i0%10==0 else .079 if i0%5==0 else .049
  box(-2.32+.0326*i0,-1.063,-1.022-w*.5,.013,.009,w,ink,0)
 G('noiseSlide')
 skirt(.962,1.29,.064,-1.026,-.904,ink,.012)
 skirt(.959,1.289,.062,-.98,-.936,teal,.009)
 for x in [-.411,.411]:
  for y in [-.528,.529]:bolt(x,y,-.906,.044,.039)
 box(0,-.671,-.959,.057,.164,.054,orange)
 path([(0,-.701,-.929),(0,-.87,-1.036),(0,-.913,-1.038)],.027,orange,6)

# PIECES

sets=[
  ('plotWindow','共用 · 实验记录仪',[recorder]),
  ('motionCabinet','物理 · 运动与受力',[brake,azimuthCircle,paceCourse,timePendulum,contactPress,]),
  ('benchDynamics','物理 · 测量与分解',[slopeChair,hookeFrame,]),
  ('fluidLab','物理 · 物性与测量',[riggers,weighingSet,]),
  ('waveBench','物理 · 电磁与波',[magneticBench,networks,]),
 # SETS
]
def renderKits(sections=sets,titleName='仪器与机构',filename='ClassroomInstruments.blend',manifest='refinery.json',src=__file__):
 names={};meta={}
 for k,title,tasks in sections:
  if subset and k not in subset:continue
  start(k)
  for job in reversed(tasks):job()
  bake(isolated=True)
  items=list(A.collection.objects)
  cols=4 if len(items)>9 else 3;rows=math.ceil(len(items)/cols)
  for j,ob in enumerate(items):
   center=sum((Vector(coord)for coord in ob.bound_box),Vector())/8
   scale=2.1/max(ob.dimensions)
   ob.location=Vector(((j%cols-(cols-1)/2)*2.48,0,((rows-1)/2-j//cols)*2.187))-center*scale
   ob.scale=(scale,scale,scale)
  names[k]=title;meta[k]={'view':[.121,.236,1],'height':0,'parts':[o.name.split('_',1)[1] for o in items]}
 publish(titleName,names,meta,filename,manifest,'按教具装配。独立部件以受力点、转轴或安装点为原点。课堂中由参数驱动，Python 脚本保留每一零件的原始尺寸。',src)
if __name__=='__main__':renderKits()

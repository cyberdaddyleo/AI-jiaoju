"""Editable school lab apparatus. Blender positive Z is up, -Y faces viewer.
All moving pivots are local. Components are laid out for editing only after GLB export.
blender -b -t 2 --factory-startup --python-exit-code 1 -P physical/workshop.py
"""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'human'))
import diorama as studio
from diorama import *
studio.D=here
ink='153351';blue='1556ac';blue2='2487eb';teal='008181';aqua='12bdbe';bronze='b47637';orange='fc8324';red='dc3f32';gold='fbb442'
silver='a2bbcf';steel='54718a';alloy='cde3ee';ivory='f4f9ff';pearl='e1eef8';snow='f9fdff';night='132334';black='121e2b';rubber='293b51'
copper='cd6c32';brass='f1b350';plastic='e6eff8';emerald='05a582';aero='acd9f8';lead='3f596e'
def lathe(profile,c,x=0,y=0,n=48,caps=True):
 # profile is ordered bottom to top
 rows=[[(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z)for i in range(n)]for z,r in profile]
 ringmesh(rows,c,True,False)
 if caps:
  geo(rows[0],[tuple(range(n-1,-1,-1))],c)
  geo(rows[-1],[tuple(range(n))],c)
def drum(x,y,z,r,h,c,b=.016,n=36):
 b=min(r*.372,h*.46,b)
 lathe([(z+a,r+d) for a,d in [(-h/2,-b),(-h/2+b*.21,-b*.374),(-h/2+b,0),(h/2-b,0),(h/2-b*.21,-b*.374),(h/2,-b)]],c,x,y,n)
def hoop(x,y,z,R,r,c,n=48,k=7):
 prof=[(z+r*sin(i*tau/k),R+r*cos(i*tau/k))for i in range(k+1)]
 lathe(prof,c,x,y,n,False)
def twist(i,xyz,axis=(pi*.5,0,0)):
 from mathutils import Euler
 M=Euler(axis).to_matrix()
 pts=A.buffers[A.group][0];V=Vector(xyz)
 pts[i:]=[V+M@Vector(p)for p in pts[i:]]
def index():
 return len(A.buffers.get(A.group,[[]])[0])
def front(x,y,z,r,h,c,b=.016,n=32):
 i=index();drum(0,0,0,r,h,c,b,n);twist(i,(x,y,z))
def bolt(x,y,z,r=.045,d=.02,c=alloy,a=-.52):
 cyl(x,y,z,r,d,c,n=12)
 box(x,y,z+.506*d,r*1.37,r*.264,d*.09,steel,0,a)
def cross(x,y,z,r=.045):
 front(x,y,z,r,r*.43,alloy,.003,12)
 for t in [0,pi/2]:
  i=index();box(0,0,0,r*1.3,r*.275,r*.046,steel,0,t+.42);twist(i,(x,y-r*.236,z))
def skirt(w,d,b,z,t,c,r=.014,x=0,y=0,n=7):
 r=min(r,(t-z)*.49,b*.75)
 def row(Z,off):
  return [(x+u*(w/2-b)+(b-off)*cos(ang),y+v*(d/2-b)+(b-off)*sin(ang),Z)
    for i,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for ang in ((i+j/n)*pi/2 for j in range(n+1))]
 rows=[row(Z,off)for Z,off in [(z,r),(z+r*.34,r*.212),(z+r,0),(t-r,0),(t-r*.34,r*.212),(t,r)]]
 ringmesh(rows,c,True,False)
 for j in [0,-1]:
  N=len(rows[j]);geo(rows[j],[tuple(range(N)) if j else tuple(reversed(range(N)))],c)
def footing(x,y,z=-.15,r=.124):
 cyl(x,y,z-r*.53,r*.947,r*.754,black,n=18)
 cyl(x,y,z-r*.237,r,r*.391,steel,n=18)
 cyl(x,y,z-.098*r,r*.962,r*.232,alloy,n=18)
def knob(x,y,z,r=.1,color=orange):
 front(x,y,z,r*1.206,r*.366,ink,r*.095)
 front(x,y-.322*r,z,r,r*.431,silver,r*.088)
 for j in range(20):
  a=tau*j/20
  tube((x+r*cos(a),y-.21*r,z+r*sin(a)),(x+r*cos(a),y-r*.478,z+r*sin(a)),r*.043,steel,n=5)
 front(x,y-.612*r,z,r*.824,r*.273,color,r*.083)
 box(x,y-r*.759,z+r*.425,r*.125,.06*r,.5*r,snow)
def ticks(x,y,z,r,n,start=0,end=tau,c=steel,step=5,r2=.83):
 for j in range(n if end==tau else n+1):
  a=start+(end-start)*j/n;t=1-r2 if j%step==0 else (1-r2)*.5
  box(x+r*cos(a)*(1-.5*t),y+r*sin(a)*(1-.5*t),z,t*r,.015*r if j%step==0 else .008*r,.005*r,c,0,a)
def bed():
 G('footplate')
 # dimensions 4 x 2 x .27, top at z=0
 for i in [-1,1]:
  for j in [-1,1]:footing(i*1.656,j*.745,-.216,.154)
 skirt(3.964,1.964,.179,-.226,-.132,ink)
 skirt(4,2,.182,-.182,-.085,steel,.018)
 skirt(4.011,2.011,.18,-.116,-.067,alloy,.012)
 skirt(4.01,2.01,.182,-.077,-.019,blue,.01)
 skirt(3.987,1.985,.17,-.035,0,pearl,.013)
 for i in [-1,1]:
  for j in [-1,1]:bolt(i*1.787,j*.84,.003,.049,.01,steel)
  for k in range(5):box(i*(1.385+.079*k),-1.003,-.146,.044,.006,.031,ink)
 G('bearing')
 for z,r,h,c in [(.034,.26,.081,ink),(.095,.245,.061,silver),(.172,.18,.163,steel),(.235,.194,.066,ink),(.267,.166,.039,alloy),(.299,.125,.036,blue)]:
  drum(0,0,z,r,h,c,.011,28)
 for j in [-1,1]:bolt(.196*j,0,.135,.028)
 knob(0,-.19,.167,.061,orange)
 G('cleat')
 for z,r,h,c in [(0,.193,.229,ink),(.107,.188,.04,alloy),(-.107,.188,.04,silver)]:drum(0,0,z,r,h,c,.014,28)
 knob(0,-.19,0,.092,blue2)
 G('terminal')
 for z,r,h,c in [(.018,.213,.046,ink),(.05,.181,.046,steel),(.105,.165,.101,alloy),(.153,.131,.052,bronze),(.197,.116,.064,brass),(.234,.136,.022,ivory),(.257,.106,.05,ink),(.284,.082,.016,alloy)]:
  drum(0,0,z,r,h,c,.009,24)
 box(0,0,.295,.111,.023,.007,steel,0,.44)
 G('deck')
 # Sliding track 7 x 1.5
 for i in [-1,1]:
  for j in [-1,1]:footing(i*3,j*.553,-.262,.151)
 skirt(6.974,1.509,.117,-.302,-.204,ink)
 skirt(7,1.5,.111,-.236,-.067,silver)
 skirt(7.008,1.52,.12,-.183,-.121,blue)
 skirt(7.01,1.528,.13,-.136,-.059,alloy)
 skirt(6.985,1.491,.107,-.078,-.024,steel)
 for j in [-1,1]:
  box(0,j*.366,-.007,6.91,.172,.041,ivory,.011)
  box(0,j*.365,.012,6.91,.043,.009,alloy)
  box(0,j*.682,-.003,6.9,.052,.058,ink,.011)
  for i in [-1,1]:bolt(i*3.306,j*.559,-.024,.058)
 box(0,-.769,-.116,6.836,.024,.167,ivory,.009)
 for q in range(121):
  b=q%10==0;h=.094 if b else .067 if q%5==0 else .041
  box((q-60)*.054,-.785,-.05-h*.5,.019 if b else .012,.008,h,blue if q==60 else ink)
 for j in [-1,1]:
  box(j*3.437,0,-.107,.154,1.604,.33,ink,.042)
  box(j*3.438,-.811,-.105,.077,.029,.229,blue,.011)
 G('quantity')
 # Standardised brass slugs, unit top at .35
 for z,r,h,c in [(.05,.396,.099,bronze),(.116,.392,.053,brass),(.206,.348,.154,gold),(.298,.39,.053,brass),(.331,.378,.04,bronze)]:drum(0,0,z,r,h,c,.012,24)
 G('sampleTray')
 drum(0,0,-.106,1.128,.186,ink,.042)
 drum(0,0,-.073,1.134,.073,silver)
 drum(0,0,-.017,1.105,.04,alloy)
 drum(0,0,.005,1,.023,ivory)
 hoop(0,0,.012,1.058,.025,steel)
 G('barRail')
 skirt(1,1,.064,-.49,.489,pearl,.018)
 for i in [-1,1]:box(.38*i,-.51,0,.015,.016,.907,snow,.004)
 for i in range(1,10):box(-.288,-.512,-.5+i*.1,.123 if i%5==0 else .061,.013,.013,snow)

def wet():
 G('stir')
 # Magnetic stirrer/hot plate. Zero is the face carrying the sample.
 for i in [-1,1]:
  for j in [-1,1]:footing(i*1.08,j*1.079,-.598,.158)
 skirt(2.733,2.887,.302,-.647,-.47,ink,.056)
 skirt(2.77,2.922,.308,-.569,-.303,teal,.044)
 skirt(2.78,2.926,.311,-.345,-.189,plastic,.042)
 skirt(2.72,2.852,.271,-.226,-.162,ivory,.019)
 for i in [-1,1]:
  for j in [-1,1]:bolt(1.119*i,1.167*j,-.165,.055)
  for j in range(13):box(1.386*i,(j-6)*.139,-.448,.018,.063,.143,ink,.006)
  knob(i*.865,-1.47,-.412,.171,orange if i==1 else teal)
 box(0,-1.464,-.409,1.171,.063,.337,steel,.029)
 box(0,-1.512,-.409,1.055,.049,.26,ink,.019)
 for j in range(11):
  box((j-5)*.082,-1.541,-.404,.05,.009,.131 if j<6 else .076,'5efbea' if j<6 else '2b5776')
 drum(0,.044,-.136,1.302,.105,steel)
 drum(0,.044,-.081,1.276,.058,ink)
 drum(0,.044,-.038,1.227,.079,silver)
 drum(0,.044,-.014,1.091,.037,pearl)
 hoop(0,.044,.003,1.124,.019,alloy)
 G('scale')
 for i in [-1,1]:
  for j in [-1,1]:footing(1.272*i,1.13*j,-.445,.166)
 skirt(3.003,3.148,.203,-.508,-.367,ink,.035)
 skirt(3.011,3.146,.203,-.409,-.176,plastic,.044)
 skirt(3.023,3.149,.203,-.368,-.321,teal,.01)
 skirt(2.944,3.105,.213,-.202,-.164,ivory)
 drum(0,0,-.158,1.274,.093,steel)
 drum(0,0,-.097,1.356,.087,alloy)
 drum(0,0,-.056,1.372,.052,silver)
 drum(0,0,-.014,1.34,.03,ivory)
 hoop(0,0,.002,1.233,.009,silver)
 box(0,-1.573,-.314,1.69,.082,.372,steel,.034)
 box(0,-1.621,-.314,1.632,.04,.326,night,.017)
 for j in [-1,1]:
  for i in range(2):front(j*(1.004+i*.219),-1.576,-.31,.084,.048,teal if i==1 else orange,.008,16)
 G('cell')
 # A sealed reaction chamber top. Radius 1, bottom z=0.
 drum(0,0,.014,1.041,.061,teal)
 drum(0,0,.088,1.062,.119,alloy)
 drum(0,0,.164,1.021,.067,steel)
 drum(0,0,.205,.954,.031,ivory)
 for j in range(10):
  a=tau*j/10;bolt(.824*cos(a),.824*sin(a),.229,.054,.044,steel)
 for j in [-1,1]:
  for z,r,h,c in [(.25,.17,.056,ink),(.317,.121,.134,silver),(.396,.147,.062,orange if j<0 else blue2),(.454,.078,.102,steel)]:
   drum(j*.488,0,z,r,h,c,.01,18)
 drum(0,0,.283,.235,.143,teal)
 drum(0,0,.373,.163,.086,ink)
 for i in range(12):
  a=tau*i/12;box(.159*cos(a),.159*sin(a),.377,.026,.041,.072,steel,.006,a)
 G('drip')
 drum(0,0,.041,.103,.098,steel)
 drum(0,0,.131,.179,.142,ink)
 drum(0,0,.204,.203,.064,ivory)
 drum(0,0,.273,.182,.111,steel)
 lathe([(.293,.164),(.32,.16),(.356,.13),(.463,.13),(.586,.152),(.686,.152),(.746,.12),(.796,.069),(.821,.014)],teal)
 for i in range(18):
  a=tau*i/18;box(.181*cos(a),.181*sin(a),.261,.019,.026,.077,alloy,.006,a)
 G('valve')
 for z,r,h,c in [(-.013,.131,.169,teal),(.082,.153,.115,pearl),(.203,.186,.135,teal),(.271,.203,.054,silver),(.313,.215,.04,ivory)]:
  drum(0,0,z,r,h,c,.012,24)
 front(0,-.119,.076,.129,.224,alloy,.01)
 front(0,-.242,.076,.119,.072,ink,.012)
 box(0,-.309,.077,.676,.106,.116,orange,.037)
 cross(0,-.371,.077,.052)
 lathe([(-.313,.017),(-.257,.027),(-.139,.045),(-.086,.101)],silver)
 G('tubeClip')
 for i in [-1,1]:
  box(i*.189,0,0,.128,.419,.154,teal,.035)
  box(i*.127,-.184,0,.075,.078,.145,alloy,.02)
  box(i*.276,.027,0,.064,.338,.078,steel,.012)
 box(0,.196,0,.474,.069,.156,ink,.018)
 G('probe')
 cyl(0,0,.69,.051,1.379,silver,n=16)
 drum(0,0,.078,.063,.111,steel,.015,16)
 ball(0,0,.014,.059,.059,.06,lead)
 drum(0,0,1.422,.126,.253,teal)
 for i in range(4):drum(0,0,1.346+.052*i,.129,.021,ink)
 skirt(.617,.291,.057,1.5,1.883,teal,.026)
 box(0,-.147,1.686,.532,.023,.288,pearl,.011)
 box(0,-.171,1.686,.479,.028,.23,ink,.012)
 G('reagent')
 lathe([(.01,.289),(.035,.334),(.121,.349),(.711,.349),(.795,.33),(.851,.269),(.895,.171),(.964,.141),(1.047,.141)],'ab551c')
 drum(0,0,.433,.356,.416,ivory,.009,32)
 for z,c in [(.277,teal),(.603,blue2)]:drum(0,0,z,.357,.047,c,.005,32)
 drum(0,0,1.063,.21,.197,ink)
 for i in range(24):
  a=i*tau/24;box(.21*cos(a),.21*sin(a),1.077,.013,.025,.159,steel,.002,a)
 drum(0,0,1.166,.17,.016,silver)
 G('spoon')
 tube((0,-.005,.008),(1.18,-.005,.008),.044,silver,.072,n=12)
 ball(1.162,-.005,.023,.21,.119,.041,teal,18,9)
 ball(-.173,0,-.008,.269,.169,.068,alloy,20,9)
 for j in range(18):
  ang=j*2.3999;r=.127*sqrt(.1+j/18)
  box(-.173+1.255*r*cos(ang),r*sin(ang),.051+.056*(1-j/18),.061,.071,.061,snow,0,j*.21)
 G('readWheel')
 drum(0,0,-.021,.554,.116,steel)
 for i in range(19):
  a=i*tau/19;box(.551*cos(a),.551*sin(a),-.021,.025,.045,.08,ink,.005,a)
 drum(0,0,.019,.514,.076,pearl)
 drum(0,0,.063,.443,.067,teal)
 box(.328,0,.101,.139,.057,.012,ivory)

def particles():
 # Marked ceramic spheres. The symbols are part of the mesh, including the reverse side.
 for name,c,sign,accent in [('proton','ec4740',1,red),('neutron','b6cde3',0,silver),('electron','1266e8',-1,blue)]:
  G(name);ball(0,0,0,1,1,1,c,36,23)
  # The seam runs around the equator of each bead.
  hoop(0,0,0,.998,.013,accent,40,6)
  for side in [-1,1]:
   if sign:
    for k in range(2 if sign>0 else 1):
     j=index()
     rows=[]
     for i in range(10):
      x=(i/9-.5)*.837
      rows.append([(x,side*sqrt(1.012-x*x),-.085),(x,side*sqrt(1.012-x*x),.085),(x,side*sqrt(.974-x*x),.085),(x,side*sqrt(.974-x*x),-.085)])
     ringmesh([q if side>0 else list(reversed(q)) for q in rows],snow,False,False)
     twist(j,(0,0,0),(0,k*pi/2,0))
   else:
    j=index();hoop(0,0,.975,.219,.052,ivory,26,7);twist(j,(0,0,0),(side*pi/2,0,0))
 G('wall')
 # Frame for the 10 x 10 counting trays.
 i=index()
 skirt(4.629,4.629,.19,-.377,-.189,ink,.041)
 skirt(4.686,4.686,.205,-.242,-.173,blue)
 skirt(4.693,4.693,.214,-.188,-.084,alloy)
 skirt(4.563,4.563,.148,-.123,-.061,ivory)
 skirt(4.183,4.183,.058,-.098,-.036,steel)
 for e in range(11):
  for sign in [-1,1]:
   xy=(e-5)*.41;w=.095 if e%5==0 else .053
   box(xy,sign*2.142,-.046,.019,w,.035,ink)
   box(sign*2.142,xy,-.046,w,.019,.035,ink)
  if 0<e<10:
   for a in [0,pi/2]:box(xy if a else 0,0 if a else xy,-.018,4.102,.014,.039,alloy,0,a)
 for j in [-1,1]:
  for k in [-1,1]:bolt(j*2.176,k*2.176,-.049,.058)
 twist(i,(0,0,-.172))
 G('junction')
 # Snap collar on large physical ball-and-stick models.
 for z,r,h,c in [(.061,.171,.109,ink),(.116,.151,.05,silver),(.174,.119,.097,alloy),(.218,.132,.041,steel)]:
  drum(0,0,z,r,h,c,.011,20)
 G('slot')
 for z,w,h,c in [(-.177,1,.126,ink),(-.102,.988,.054,silver),(-.035,.948,.111,ivory)]:
  skirt(w,.682,.062,z,z+h,c,.013)
 for side in [-1,1]:
  bolt(side*.39,.191,.085,.036)
  box(side*.405,-.344,-.113,.036,.024,.061,teal)
 G('chip')
 drum(0,0,.024,.235,.041,silver)
 drum(0,0,.055,.224,.027,pearl)
 drum(0,0,.084,.212,.059,ink)
 drum(0,0,.131,.207,.061,teal)
 box(0,-.165,.135,.133,.036,.017,snow)
def optics():
 # Illuminator lens points along local +X. The tail grip, heat sink,
 # collimating cell and light-emitting aperture share a rigid body.
 G('rayBox')
 i=index()
 for z,r,h,c in [(-.409,.221,.057,ink),(-.209,.203,.401,lead),(-.085,.234,.371,ink),(.114,.186,.112,silver),(.214,.21,.179,lead),(.297,.19,.082,ink),(.363,.166,.098,brass),(.395,.154,.036,silver),(.416,.112,.021,'effdff')]:
  drum(0,0,z,r,h,c,.014,24)
 for j in range(6):hoop(0,0,-.298+.055*j,.228,.021,steel,30,6)
 for j in range(3):hoop(0,0,.169+.059*j,.213,.013,silver,28,6)
 front(0,-.224,.079,.059,.05,orange,.009,16)
 twist(i,(0,0,0),(0,pi/2,0))
 G('opticRail')
 for sign in [-1,1]:
  box(0,.334*sign,-.14,6.835,.065,.211,ink,.014)
  box(0,.326*sign,-.025,6.844,.101,.068,alloy,.019)
  box(0,.326*sign,.007,6.826,.067,.021,steel,.007)
  box(3.283*sign,0,-.133,.254,1.122,.209,ink,.04)
  for d in [-1,1]:
   footing(3.278*sign,.491*d,-.224,.118)
   bolt(3.278*sign,.491*d,-.022,.047)
 skirt(6.846,.738,.067,-.214,-.112,lead,.016)
 box(0,-.383,-.126,6.324,.035,.175,ivory,.012)
 for j in range(101):
  h=.096 if j%10==0 else .069 if j%5==0 else .036
  box(6.145*(j/100-.5),-.405,-.057-h/2,.013,.018,h,ink)
 G('opticMount')
 skirt(.524,.823,.063,-.102,.082,ink)
 skirt(.507,.785,.062,.074,.13,silver)
 for j in [-1,1]:bolt(j*.193,0,.138,.031,.023,steel)
 knob(0,-.411,.014,.101,teal)
 drum(0,0,.148,.146,.084,lead)
 drum(0,0,.19,.116,.059,alloy)
 G('lensRing')
 i=index()
 for z in [-.091,.091]:
  hoop(0,0,z,1.082,.047,ink,88)
  hoop(0,0,z,1.036,.017,brass,88)
  hoop(0,0,z,1.104,.01,alloy,88)
 lathe([(-.096,1.101),(-.071,1.145),(.071,1.145),(.096,1.101),(.082,1.071),(-.096,1.071)],lead,n=78,caps=False)
 for j in range(72):
  a=tau*j/72
  box(1.147*cos(a),1.147*sin(a),0,.022,.027 if j%6==0 else .017,.144,alloy if j%6==0 else ink,.004,a)
 twist(i,(0,0,0),(0,pi/2,0))
 G('slide')
 # Open frame. No hidden backing face to intercept rays.
 for i in [-1,1]:
  box(0,i*.948,0,.121,.105,3.154,steel,.018)
  box(0,0,i*1.553,.123,1.943,.107,ink,.018)
  for j in [-1,1]:
   box(0,i*.951,j*1.523,.171,.173,.183,ink,.021)
   cross(0,-.994,j*1.521,.034)
 G('rose')
 i=index()
 for z,r,h,c in [(-.222,1.067,.123,ink),(-.149,1.088,.072,steel),(-.101,1.091,.047,alloy),(-.069,1.057,.086,ivory)]:
  drum(0,0,z,r,h,c,.018,96)
 hoop(0,0,-.021,.999,.006,steel,96)
 hoop(0,0,-.022,.831,.003,alloy,96)
 ticks(0,0,-.023,.993,180,c=lead,step=5,r2=.933)
 for j in range(4):
  a=tau*(j+.5)/4
  bolt(1.03*cos(a),1.03*sin(a),-.022,.015,.014,lead)
  box(.48*cos(a+pi/4),.48*sin(a+pi/4),-.019,.928,.003,.006,silver,0,a+pi/4)
 twist(i,(0,0,0))
 G('arcGuide')
 i=index()
 def half(r,d,s,c,a=0,b=pi,n=73):
  rows=[[(d*cos(t),d*sin(t),-.056),(r*cos(t),r*sin(t),-.056),(r*cos(t),r*sin(t),s),(d*cos(t),d*sin(t),s)]for t in np.linspace(a,b,n)]
  ringmesh([row[::-1] for row in rows],c)
 half(1.097,.765,.014,ink)
 half(1.076,.792,.036,silver)
 half(1.044,.808,.051,ivory)
 ticks(0,0,.055,1,90,0,pi,ink,5,.932)
 twist(i,(0,0,0))
 G('collar')
 i=index()
 for j in [-1,1]:hoop(0,0,j*.167,.951,.051,silver,48)
 lathe([(-.17,.979),(-.114,1.012),(.148,1.012),(.169,.986),(.152,.897),(-.17,.909)],ink,n=48,caps=False)
 for j in range(16):
  a=tau*j/16;box(cos(a),sin(a),0,.031,.081,.237,steel,.012,a)
 twist(i,(0,0,0),(0,pi/2,0))
 G('eyeCup')
 # Cut through the globe, opening toward the class. A fitted sagittal
 # section preserves the optic-axis coordinates of the classroom diagram.
 shellRange=np.linspace(.485,2.825,73)
 def coat(r0,r1,color,span=1):
  rows=[]
  for a in shellRange:
   row=[]
   for j,r in [(0,r0),(0,r1),(.45,r1),(.96,r1),(1,r1),(1,r0),(.74,r0),(.39,r0)]:
    b=span*j*pi
    row.append((r*cos(a),r*sin(a)*sin(b),r*sin(a)*cos(b)))
   rows.append(row[::-1])
  ringmesh(rows,color,True)
 coat(1.234,1.301,pearl)
 coat(1.188,1.232,'ad4d39')
 coat(1.131,1.187,'e99852')
 for j in range(36):
  a=pi*(j+.5)/36
  P=(1.101,.24*sin(a),.24*cos(a))
  d=.931+.424*cos(j*1.92)
  coords=[(1.127*cos(k),1.127*sin(k)*sin(a+.032*sin(k*12)),1.127*sin(k)*cos(a+.032*sin(k*12))) for k in np.linspace(.497,.497+d,11)]
  path(coords,.008,'c6533c' if j%3 else '963d37',6)
 for j in [-1,1]:
  x=-1.18
  box(x,.196,j*.743,.125,.452,.471,'39979b',.047)
  box(x+.059,.193,j*.565,.097,.437,.162,'174451',.042)
  for k in range(10):
   tube((x+.019,-.017,j*(.55+.031*k)),(x-.067,-.044,j*(.66+.03*k)),.012,teal,n=6)
 # optic nerve emerges off-axis
 tube((1.124,.114,-.368),(1.824,.146,-.863),.206,'be6b40',.178,22)
 for j in range(8):
  a=tau*j/8
  tube((1.152,.136*cos(a),-.364+.12*sin(a)),(1.841,.136*cos(a),-.861+.116*sin(a)),.048,'ffc176',.042,10)

def transit():
 G('sheave')
 # Rope pitch radius .41, side plates chamfered at .438.
 i=index()
 drum(0,0,0,.384,.121,steel)
 drum(0,0,0,.391,.053,ink)
 for s in [-1,1]:
  drum(0,0,s*.073,.434,.053,silver,.015,48)
  drum(0,0,s*.097,.397,.04,pearl,.011,48)
  drum(0,0,s*.114,.333,.021,ivory,.008,40)
  hoop(0,0,s*.131,.278,.011,steel)
  drum(0,0,s*.137,.151,.061,ink)
  drum(0,0,s*.172,.117,.062,alloy)
  drum(0,0,s*.211,.068,.055,steel,.009,6)
  for k in range(6):
   a=(k+.5)*tau/6
   drum(.219*cos(a),.219*sin(a),s*.129,.047,.016,lead,.004,14)
 twist(i,(0,0,0))
 G('sheaveRim')
 i=index()
 for side in [-1,1]:
  hoop(0,0,side*.113,.391,.035,ivory)
  drum(0,0,side*.14,.128,.047,pearl)
  for k in range(6):
   a=k*tau/6;box(.228*cos(a),.228*sin(a),side*.141,.211,.055,.039,ivory,.009,a)
 twist(i,(0,0,0))
 G('blockHook')
 for z,h,r,c in [(.04,.106,.131,ink),(.078,.068,.137,silver),(.166,.138,.152,steel),(.246,.061,.114,ink)]:drum(0,0,z,r,h,c,.015,24)
 i=index();hoop(0,0,0,.126,.029,silver,28,8);twist(i,(0,0,.349))
 G('load')
 # nominal mass 1 x .56 x .7 centred at its lifting point
 skirt(.946,.682,.093,-.289,-.184,steel)
 skirt(.98,.674,.107,-.231,.203,ivory)
 skirt(1,.706,.084,.187,.269,alloy)
 for i in [-1,1]:
  for y in [-.348,.348]:
   box(i*.395,y,0,.068,.029,.5,steel,.011)
   cross(i*.396,y-.018,.081,.023)
 box(0,-.346,0,.605,.022,.247,ink,.009)
 G('powerBlock')
 skirt(.953,.935,.091,-.466,.474,ivory)
 for y in [-.361,.371]:
  for i in [-1,1]:bolt(i*.351,y,.479,.049,.013,steel)
 skirt(.983,.955,.084,-.485,-.391,alloy)
 skirt(.964,.956,.087,.284,.339,alloy)
 G('weight')
 drum(0,0,.021,.443,.046,bronze)
 drum(0,0,.088,.423,.117,gold)
 drum(0,0,.144,.412,.026,brass)
 drum(0,0,.158,.34,.018,alloy)
 drum(0,0,.179,.116,.039,ink)
 box(0,0,.201,.141,.026,.011,brass)
 G('zero')
 # suspension beam
 skirt(3.665,.617,.067,-.127,.132,ink)
 skirt(3.694,.644,.079,.027,.109,steel)
 for j in [-1,1]:
  box(j*1.763,0,0,.221,.717,.318,alloy,.044)
  cross(j*1.765,-.386,.005,.071)
 for i in range(37):box((i-18)*.08,-.323,.062,.028,.012,.028,alloy)
 G('meterStick')
 box(0,0,0,.428,.129,4.31,bronze,.04)
 box(0,-.069,0,.407,.039,4.175,'ffe398',.012)
 for i in [-1,1]:
  box(0,0,2.111*i,.465,.184,.14,ink,.022);cross(0,-.099,2.111*i,.039)
 for j in range(101):
  w=.168 if j%10==0 else .117 if j%5==0 else .063
  box(.192-w*.5,-.091,2-j*.04,w,.011,.018 if j%5==0 else .011,night)
 G('cart')
 # Measuring cart. The wheels are exported separately so roll is tied
 # to the travelled distance. x length 1, wheel diameter .296.
 skirt(.961,.653,.069,.174,.269,ink,.016)
 skirt(.937,.638,.084,.236,.313,alloy)
 for i in [-1,1]:
  box(.495*i,0,.279,.044,.519,.092,'df571f' if i<0 else 'ffbc34',.01)
  box(.496*i,0,.208,.023,.469,.043,steel,.009)
  for z in [.264,.317]:box(.417*i,0,z,.064,.672,.031,steel,.009)
  tube((i*.325,-.374,.148),(i*.325,.374,.148),.051,silver,n=14)
 G('cartCover')
 skirt(.934,.618,.053,0,1,ivory,.019)
 for i in [-1,1]:
  box(i*.389,-.303,.78,.035,.021,.223,silver)
  box(0,i*.316,.249,.746,.012,.055,pearl)
 G('cartTop')
 skirt(.852,.559,.066,-.011,.049,silver)
 skirt(.666,.434,.047,.035,.071,alloy)
 for i in [-1,1]:
  bolt(.388*i,0,.055,.03,.018,ink)
  for j in range(3):box((j-1)*.146,i*.258,.057,.081,.023,.009,steel)
 G('wheel')
 i=index()
 lathe([(-.081,.109),(-.074,.131),(-.056,.148),(.049,.148),(.071,.139),(.081,.119)],rubber,n=28)
 for j in range(24):
  a=j*tau/24;box(.147*cos(a),.147*sin(a),0,.006,.013,.101,night,.002,a)
 drum(0,0,.084,.117,.024,silver,.007,28)
 drum(0,0,.098,.094,.016,steel,.004,28)
 drum(0,0,.114,.064,.022,pearl,.005,24)
 for j in range(5):
  a=j*tau/5;box(.08*cos(a),.08*sin(a),.108,.065,.027,.021,alloy,.005,a)
 drum(0,0,.134,.031,.021,ink,.004,6)
 twist(i,(0,0,0))
 G('slope')
 # Adjustable inclined plane, length 5.95.
 skirt(5.95,1.47,.081,-.105,.026,ink)
 skirt(5.93,1.473,.074,-.018,.069,silver)
 box(0,0,.073,5.929,1.452,.06,'e3bd84',.019)
 for side in [-1,1]:
  box(0,side*.608,.106,5.918,.071,.019,brass,.007)
  box(side*2.891,0,.107,.086,1.461,.019,steel)
  for j in range(81):
   h=.092 if j%10==0 else .063 if j%5==0 else .033
   box((j-40)*.071,side*.744,.062-h/2,.018,.014,h,ivory)
 G('timerArch')
 for j in [-1,1]:
  box(0,.54*j,.562,.124,.099,1.129,blue,.024)
  box(0,.54*j,.052,.229,.209,.132,alloy,.021)
  front(0,-.113+.54*j,.277,.059,.019,orange,.007)
  box(0,j*.494,.295,.114,.085,.226,ink,.018)
 box(0,0,1.1,.177,1.229,.144,ink,.019)
 box(0,0,1.189,.103,1.041,.038,gold,.008)
 G('rotor')
 i=index()
 drum(0,0,-.049,1.034,.055,alloy)
 drum(0,0,-.017,1.014,.035,ivory)
 hoop(0,0,.011,1,.012,steel,96)
 ticks(0,0,.006,.94,120,c=steel,step=5,r2=.923)
 drum(0,0,.009,.128,.04,ink);drum(0,0,.044,.089,.064,silver)
 for j in range(4):
  a=j*pi/2
  box(.528*cos(a),.528*sin(a),.001,.747,.006,.01,silver,0,a)
  bolt(.786*cos(a),.786*sin(a),.012,.014,.018,steel)
 twist(i,(0,0,0))
 G('moonlet')
 # Optical satellite with inset sensor, gold foil bus and gridded wing cells.
 for i in [-1,1]:
  box(0,.361*i,0,.319,.456,.042,alloy,.015)
  box(0,.361*i,.023,.292,.42,.021,blue,.01)
  for u in range(4):
   for v in range(4):
    box(.07*(u-1.5),i*.361+.102*(v-1.5),.039,.064,.096,.012,['0d4086','185fb0','0d4389'][(u+v)%3])
  box(0,i*.361,-.033,.296,.399,.017,blue)
 box(0,0,0,.316,.29,.278,bronze,.032)
 for j in range(6):
  box((j-2.5)*.047,0,0,.046,.301,.283,brass if j%2==0 else 'e49724',.008)
 for x in [-1,1]:box(x*.157,0,0,.036,.315,.29,silver,.01)
 for z,h,r,c in [(.142,.037,.127,ink),(.172,.061,.102,steel),(.197,.022,.099,alloy),(.204,.027,.072,blue),(.218,.013,.061,aqua)]:drum(0,0,z,r,h,c,.005,20)
 for i in [-1,1]:
  tube((i*.141,0,.133),(i*.207,0,.216),.006,silver,n=6)
  ball(i*.207,0,.216,.018,.018,.018,gold)

def fields():
 # All circuit parts are made around the wire axis, on a common -0.465
 # backboard. Connections and instrument readings remain live in class.
 G('circuitBoard')
 i=index()
 for dx in [-1,1]:
  for dy in [-1,1]:footing(dx*3.164,dy*1.905,-.792,.151)
 skirt(7.017,4.476,.307,-.821,-.66,ink,.041)
 skirt(7.027,4.468,.294,-.695,-.569,steel,.028)
 skirt(6.979,4.424,.28,-.619,-.526,alloy,.029)
 skirt(6.853,4.296,.24,-.587,-.452,plastic,.026)
 skirt(6.668,4.136,.221,-.473,-.44,ivory,.014)
 for dx in [-1,1]:
  for dy in [-1,1]:
   x=3.223*dx;y=1.922*dy
   drum(x,y,-.449,.118,.047,steel,.009,20)
   bolt(x,y,-.419,.079,.045,alloy,.529)
 for j in range(13):
  for k in [-3,-2,-1,0,1,2,3]:
   cyl(.47*(j-6),.474*k,-.441,.013,.011,'b3cadc',n=7)
 twist(i,(0,0,0))
 G('socket')
 i=index()
 for z,r,h,c in [(-.414,.163,.056,ink),(-.339,.139,.122,steel),(-.224,.114,.202,alloy),(-.135,.148,.09,lead),(-.071,.128,.06,brass),(-.008,.087,.108,copper),(.06,.134,.084,ink),(.119,.105,.042,silver)]:
  drum(0,0,z,r,h,c,.01,18)
 bolt(0,0,.143,.069,.02,steel)
 twist(i,(0,0,0))
 G('ohmic')
 # Ceramic body. Resistance is printed directly above this part in the app.
 i=index()
 drum(0,0,0,.207,.951,ivory,.041,36)
 for j in [-1,1]:
  for z,r,h,c in [(.428,.239,.186,alloy),(.438,.216,.072,steel),(.527,.191,.057,lead),(.557,.113,.059,brass),(.652,.052,.185,steel)]:
   drum(0,0,j*z,r,h,c,.012,24)
  for k in range(12):
   a=k*tau/12;box(.228*cos(a),.228*sin(a),j*.438,.03,.027,.143,steel,0,a)
 twist(i,(0,0,0),(0,pi/2,0))
 G('supply')
 i=index()
 drum(0,0,0,.322,1.657,ink,.026,38)
 drum(0,0,-.237,.328,1.154,blue,.02,38)
 drum(0,0,.314,.33,.046,aero,.01,36)
 for j in [-1,1]:
  drum(0,0,.836*j,.307,.073,silver,.016,38)
  drum(0,0,.881*j,.256,.041,steel,.007,30)
 for j in range(5):hoop(0,0,.424+.079*j,.321,.016,copper if j==0 else bronze,34,6)
 drum(0,0,.901,.163,.082,brass,.018,24)
 drum(0,0,.954,.126,.079,alloy,.009,18)
 twist(i,(0,0,0),(0,pi/2,0))
 for j in [-1,1]:
  box(j*.911,0,0,.157,.591,.556,lead,.046)
  box(j*.911,0,.231,.15,.594,.061,ink,.018)
  cross(j*.914,-.305,0,.057)
  box(j*.608,-.33,0,.148,.029,.03,ivory)
  if j>0:box(j*.608,-.33,0,.032,.029,.142,ivory)
 box(0,.378,0,2.056,.123,.782,ink,.029)
 G('throwBase')
 i=index()
 skirt(1.46,.601,.137,-.447,-.331,lead)
 skirt(1.429,.55,.097,-.348,-.226,plastic)
 for j in [-1,1]:
  x=j*.461
  drum(x,0,-.152,.139,.165,bronze,.018,18)
  drum(x,0,-.078,.116,.073,brass,.012,14)
  drum(x,0,-.02,.085,.115,copper,.011,18)
  for k in [-1,1]:bolt(x,k*.202,-.222,.029,.024,steel)
 twist(i,(0,0,0))
 G('throwLever')
 # Pivot at 0, contact at +.922
 box(.446,-.092,0,1.022,.093,.127,bronze,.023)
 box(.42,-.145,.014,.832,.031,.076,brass,.012)
 front(0,-.105,0,.136,.157,lead,.019,22)
 cross(0,-.193,0,.095)
 front(.927,-.12,0,.094,.164,gold,.008,18)
 front(.898,-.226,0,.124,.221,ink,.018,18)
 box(.875,-.366,0,.389,.256,.316,orange,.053)
 for j in range(4):box(.738+j*.093,-.495,0,.018,.024,.224,bronze,.008)
 G('galvanometer')
 i=index()
 for z,r,h,c in [(-.285,.654,.276,ink),(-.159,.666,.143,lead),(-.066,.639,.078,steel),(-.014,.684,.067,silver),(.034,.647,.091,lead),(.075,.609,.061,snow)]:
  drum(0,0,z,r,h,c,.011,56)
 hoop(0,0,.099,.611,.019,silver,56,7)
 for j in range(31):
  a=(.14+.72*j/30)*pi;u=.082 if j%5==0 else .046
  box((.569-u/2)*cos(a),(.569-u/2)*sin(a),.107,u,.013 if j%5 else .022,.008,ink if j>=4 else red,0,a)
 drum(0,0,.122,.079,.087,lead,.011,24)
 drum(0,0,.159,.043,.031,alloy,.008,18)
 skirt(.812,.221,.041,.107,.146,ink,.008,0,-.298)
 twist(i,(0,0,0))
 G('wireGrip')
 box(0,0,.21,.173,.66,.847,ink,.026)
 box(0,0,.22,.17,.697,.644,silver,.03)
 box(0,0,.514,.291,.493,.201,lead,.027)
 for j in [-1,1]:cross(j*.071,-.268,.518,.035)
 box(0,0,.704,.169,.155,.31,alloy,.026)
 box(0,0,.876,.406,.345,.171,orange,.041)
 for j in range(4):box(j*.089-.134,-.174,.883,.014,.013,.087,bronze)
 G('lampCap')
 for z,r,d,c in [(-.262,.499,.127,lead),(-.18,.521,.083,plastic),(-.113,.405,.142,alloy),(-.02,.379,.138,snow),(.103,.303,.291,steel),(.227,.347,.109,brass),(.385,.293,.314,lead),(.548,.307,.068,copper)]:
  drum(0,0,z,r,d,c,.014,32)
 for j in range(5):hoop(0,0,.269+j*.054,.298,.033,alloy,32,6)
 for j in [-1,1]:
  tube((0,0,-.122),(j*.619,0,-.122),.067,bronze,n=14)
  front(.37*j,-.226,-.12,.068,.101,bronze)
 G('direction')
 i=index()
 for z,r,d,c in [(-.113,.586,.169,ink),(-.067,.613,.061,alloy),(-.006,.592,.071,brass),(.042,.54,.059,snow)]:
  drum(0,0,z,r,d,c,.013,64)
 hoop(0,0,.073,.531,.012,steel,64)
 ticks(0,0,.08,.506,72,0,tau,ink,3,.882)
 for i0 in range(8):
  a=tau*i0/8;box(.266*cos(a),.266*sin(a),.074,.194,.009,.004,silver,0,a)
 twist(i,(0,0,0))
 G('sliderEnd')
 box(0,.147,.114,.254,.594,.799,lead,.044)
 box(0,.362,.114,.332,.125,1.055,ink,.024)
 box(0,.077,.513,.164,.318,.358,steel,.014)
 front(0,-.098,.493,.115,.141,ink,.013,22)
 cross(0,-.176,.491,.068)
 cross(0,-.171,0,.084)
 G('magnetShoe')
 # Recessed pole shoe for a demonstration motor. Left face points to +X.
 skirt(1.574,2.61,.163,-1.606,-1.289,ink,.047)
 skirt(1.594,2.46,.147,-1.347,-1.212,alloy,.042)
 box(-.129,0,-.847,1.126,2.088,.898,lead,.061)
 for j in [-1,1]:
  bolt(.407,j*1.124,-1.182,.063,.048)
  box(-.603,j*.936,.036,.158,.067,2.121,steel,.018)
 for j in range(7):box(-.616,0,-.863+.294*j,.173,1.946,.109,alloy,.014)
 box(.491,0,0,.227,2.125,2.095,lead,.021)
 for j in [-1,1]:
  for s in [-1,1]:bolt(j*.36,s*.717,1.057,.052)
 G('collector')
 i=index()
 for z,r,h,c in [(-.257,.221,.181,lead),(-.104,.298,.261,copper),(.017,.31,.045,bronze),(.056,.297,.058,gold),(.1,.233,.061,ink),(.176,.172,.144,alloy),(.257,.133,.083,steel)]:
  drum(0,0,z,r,h,c,.014,27)
 for j in [-1,1]:box(.282*j,0,-.04,.068,.043,.333,night,.009)
 bolt(0,0,.298,.081,.033)
 twist(i,(0,0,0))
 G('solenoidEnd')
 i=index()
 for z,r,h,c in [(-.069,.914,.118,ink),(-.013,.943,.051,alloy),(.03,.932,.059,steel),(.061,.882,.029,lead)]:
  lathe([(z-.5*h,.667),(z-.5*h,r-.01),(z-.28*h,r),(z+.45*h,r),(z+.5*h,r-.01),(z+.5*h,.667),(z-.5*h,.667)],c,n=56,caps=False)
 hoop(0,0,.092,.732,.045,black)
 for j in range(8):
  a=tau*j/8;bolt(.81*cos(a),.81*sin(a),.078,.047,.021)
 twist(i,(0,0,0),(0,pi/2,0))
 G('chargePost')
 skirt(.631,1.061,.134,-.212,-.088,ink,.016)
 skirt(.647,1.042,.113,-.133,-.054,silver,.014)
 skirt(.569,.988,.095,-.062,.016,alloy,.01)
 for j in [-1,1]:
  bolt(0,j*.374,.024,.042)
  footing(0,j*.357,-.199,.091)
 drum(0,0,.071,.152,.123,steel)
 drum(0,0,.435,.067,.694,alloy)
 for j in range(5):drum(0,0,.184+j*.087,.111,.037,plastic,.011,24)
 drum(0,0,.776,.126,.079,lead)
 drum(0,0,.844,.149,.083,silver)
 knob(0,-.542,-.109,.088,teal)
 G('stack')
 # Laminated iron transformer core, 3/4 cross-section surrounding a
 # central window, terminal blocks and housing.
 skirt(5.178,2.004,.193,-2.234,-2.046,ink,.033)
 skirt(5.161,1.994,.187,-2.091,-1.928,pearl,.024)
 for j in [-1,1]:
  for k in [-1,1]:footing(j*2.159,k*.701,-2.211,.14)
 for j in [-1,1]:
  box(1.763*j,0,0,.637,.747,3.383,lead,.027)
  box(0,0,j*1.641,4.137,.829,.534,lead,.024)
  for k in range(10):box(0,-.386+.085*k,j*1.657,4.156,.055,.538,silver if k%3==0 else steel,.007)
  for k in [-1,1]:
   cross(j*1.778,-.442,1.656*k,.094)
   box(j*1.792,0,1.331*k,1.423,1.477,.125,ink,.03)
   box(j*1.76,0,1.258*k,1.367,1.39,.064,alloy,.011)
   x=j*2.001+k*.289
   for h,r,c in [(-2.152,.146,lead),(-2.098,.114,silver),(-2.067,.091,red if k==j else black)]:
    front(x,-.985,h+.087,r,.151,c,.008,18)
  for k in range(4):
   bolt(j*(.617+.182*k),.111,1.946,.039,.042)
 G('crossBar')
 # Sliding conductor for electromagnetic induction with sprung copper contacts.
 box(0,0,0,.171,.187,2.144,teal,.022)
 box(0,-.094,0,.122,.024,1.94,aqua,.01)
 for j in [-1,1]:
  for z,w,d,c in [(1.03,.235,.124,silver),(1.097,.246,.103,copper),(1.203,.226,.147,lead)]:
   box(0,0,z*j,w,.288,d,c,.014)
  cross(0,-.159,1.178*j,.047)
 box(0,-.125,.024,.258,.207,.416,ink,.041)
 for j in range(3):box(0,-.237,j*.073,.171,.017,.021,aqua,.003)
 G('pylon')
 # Two circuits with actual suspension insulators and a tapered lattice body.
 for sx in [-1,1]:
  for sy in [-1,1]:
   x=.478*sx;y=.518*sy
   box(x,y,-1.699,.336,.34,.163,silver,.025)
   box(x,y,-1.605,.242,.231,.071,lead,.013)
   tube((x,y,-1.601),(.119*sx,.124*sy,1.536),.04,lead,.024,8)
 def point(i,a,b):return ((.481-i*.052)*a,(.526-i*.058)*b,-1.601+i*.443)
 for j in range(7):
  for a in [-1,1]:
   tube(point(j,a,-1),point(j,a,1),.021,steel,n=6)
   tube(point(j,-1,a),point(j,1,a),.021,steel,n=6)
   for b in [-1,1]:
    tube(point(j,a,b),point(j+1,a,-b),.016,silver,n=6)
    tube(point(j,a,b),point(j+1,-a,b),.016,steel,n=6)
 for a in [-1,1]:
  tube((0,.154*a,1.524),(0,1.251*a,1.506),.048,lead,n=7)
  for side in [-1,1]:
   tube((.217*side,.179*a,.776),(0,1.251*a,1.506),.026,steel,n=6)
  y=1.121*a
  cyl(0,y,1.28,.033,.482,lead,n=7)
  for i in range(5):drum(0,y,1.409-i*.06,.099,.05,'168b88',.012,14)
  box(0,y,1.054,.147,.144,.099,bronze,.018)
 for j in [-1,1]:
  tube((-.135,.142*j,1.505),(.135,.142*j,1.505),.041,lead,n=6)
  tube((0,.143*j,1.503),(0,0,1.787),.024,steel,n=6)
 drum(0,0,1.81,.059,.122,red,.015,12)
 G('fieldPlate')
 i=index()
 skirt(5.561,5.381,.258,-.384,-.211,ink,.039)
 skirt(5.557,5.36,.247,-.247,-.163,alloy,.021)
 skirt(5.504,5.324,.218,-.186,-.067,'d7edfc',.024)
 for i0 in [-1,1]:
  for j in [-1,1]:bolt(2.579*i0,2.451*j,-.048,.073,.051)
 for j in range(-4,5):
  for i0 in range(-4,5):
   for k in [-1,1]:box(j*.528,i0*.528,-.062,.126,.018,.015,'7994b9',0,k*pi/4)
 twist(i,(0,0,0))
 G('radio')
 # Slim half-wave transmitting mast with a clamp and weighted base.
 skirt(.862,1.154,.106,-1.71,-1.53,ink,.018)
 skirt(.871,1.157,.117,-1.552,-1.422,silver,.022)
 for k in [-1,1]:
  for j in [-1,1]:
   footing(.302*k,.389*j,-1.664,.085)
   bolt(.307*k,.429*j,-1.417,.037,.024)
 drum(0,0,-1.352,.277,.16,lead)
 drum(0,0,-1.222,.233,.142,steel)
 drum(0,0,-.611,.067,1.345,lead)
 for j in range(5):drum(0,0,-1.108+.063*j,.094,.042,silver)
 drum(0,0,0,.231,.321,ink)
 for j in [-1,1]:
  drum(0,0,.173*j,.219,.057,silver)
  drum(0,0,.247*j,.128,.116,copper)
  drum(0,0,.769*j,.062,.897,silver)
  drum(0,0,1.178*j,.082,.082,red)
  ball(0,0,1.221*j,.078,.078,.074,orange,14,6)
 front(0,-.225,0,.119,.061,steel,.011,16)
 front(0,-.242,0,.087,.081,aqua,.011,16)
 G('photoPad')
 # Flat photoemitting surface is changed by the live work function control.
 for j in [-1,1]:
  for k in [-1,1]:
   footing(2.14*j,.848*k,-.626,.11)
   bolt(2.461*j,.916*k,-.128,.054)
 skirt(5.262,2.299,.174,-.638,-.497,lead,.029)
 skirt(5.264,2.282,.178,-.529,-.199,alloy,.036)
 skirt(5.237,2.232,.164,-.258,-.109,steel,.036)
 skirt(4.721,1.841,.116,-.157,-.066,ink,.018)
 box(0,-1.151,-.358,1.866,.068,.317,ink,.026)
 for j in [-1,1]:
  knob(1.392*j,-1.145,-.362,.153,teal if j<0 else orange)
  for k in range(6):
   box(j*2.635,.167*(k-2.5),-.365,.018,.088,.135,lead,.006)
 G('spectralBox')
 i=index()
 skirt(4.324,2.542,.159,-.534,-.27,lead,.047)
 skirt(4.365,2.527,.117,-.312,-.14,silver,.039)
 skirt(4.311,2.47,.125,-.179,-.036,ink,.028)
 skirt(4.195,2.358,.099,-.058,.01,black,.021)
 for j in [-1,1]:
  for k in [-1,1]:bolt(2.034*j,1.111*k,.013,.04,.02,lead)
 for j in range(25):
  h=.163 if j%4==0 else .078
  box(3.733*(j/24-.5),-.426-h/2,.015,.017 if j%4==0 else .011,h,.011,alloy)
 twist(i,(0,0,0))
 for k in [-1,1]:
  box(1.536*k,.228,-1.293,.481,.66,.113,lead,.021)
  box(1.536*k,.226,-1.347,.517,.666,.09,ink,.021)
 G('dotPlate')
 i=index()
 skirt(4.18,4.18,.167,-.264,-.128,ink,.029)
 skirt(4.19,4.19,.176,-.191,-.049,silver,.031)
 skirt(4.1,4.1,.149,-.094,-.034,plastic)
 for i0 in range(-4,5):
  box(0,i0*.38,-.026,3.784,.011,.012,silver)
  box(i0*.38,0,-.026,.011,3.784,.012,silver)
 for k in [-1,1]:
  for j in [-1,1]:bolt(k*1.967,j*1.967,-.027,.049,.026,steel)
 twist(i,(0,0,0))

def acoustic():
 # Cabinet radiates along +X to face the medium or detector. The grille
 # and speaker driver have distinct material boundaries, including a rubber roll.
 G('monitor')
 skirt(.981,1.346,.089,-.973,.977,ink,.045)
 skirt(1.013,1.352,.088,-.898,.911,rubber,.028)
 for i in [-1,1]:
  box(.025,.645*i,.008,.952,.071,1.737,steel,.029)
  box(.037,.683*i,.009,.829,.026,1.693,lead,.012)
  for j in range(6):box(.11,.699*i,.227+j*.083,.357,.009,.021,night)
  for k in [-1,1]:
   footing(.32*k,.47*i,-.966,.099)
   cross(.329*k,.696*i,-.747,.031)
 i=index()
 box(0,-.004,0,1.203,.103,1.783,black,.041)
 for a,r in [(-.333,.469),(.527,.251)]:
  i0=index()
  drum(0,0,.078,r*1.08,.113,lead,.017,36)
  hoop(0,0,.128,r,.047,copper)
  hoop(0,0,.125,r*.849,.059,ink)
  lathe([(.062,.115*r),(.069,.28*r),(.13,.783*r)],steel,n=32,caps=False)
  drum(0,0,.078,r*.728,.047,lead,.024)
  ball(0,0,.134,r*.382,r*.382,r*.246,alloy,22,10)
  for j in range(6):
   k=(j+.5)*tau/6;bolt(1.094*r*cos(k),1.094*r*sin(k),.117,.019,.022,alloy)
  twist(i0,(0,0,a))
 front(.40,-.087,.701,.057,.051,teal,.009,12)
 twist(i,(.397,0,0),(0,0,pi/2))
 G('mic')
 drum(0,0,-.742,.372,.099,ink)
 drum(0,0,-.686,.335,.082,lead)
 drum(0,0,-.633,.313,.048,silver)
 drum(0,0,-.561,.115,.124,ink)
 drum(0,0,-.302,.063,.481,silver)
 for j in range(4):drum(0,0,-.139-.045*j,.074,.024,ink)
 drum(0,0,.151,.136,.513,ink)
 for side in [-1,1]:
  box(side*.187,0,.108,.061,.147,.327,steel,.023)
  tube((side*.169,0,.193),(side*.244,0,.193),.046,silver,n=12)
  box(side*.096,0,-.056,.225,.147,.056,steel,.023)
 drum(0,0,.371,.159,.108,brass)
 drum(0,0,.354,.166,.035,black)
 ball(0,0,.536,.194,.194,.229,steel,24,12)
 for q in range(12):
  a=q*tau/12
  n=index();hoop(0,0,0,.203,.007,silver,18,5);twist(n,(0,0,.534),(pi*.5,0,a))
 for j in range(7):
  z=(j-3)*.052;hoop(0,0,.535+z,.206*sqrt(1-(z/.213)**2),.009,alloy,25,5)
 drum(0,0,.527,.216,.043,rubber,.008)
 front(0,-.139,.257,.028,.022,emerald,.005,12)
 G('scope')
 # Display area x -3..3 and y -1.42..1.42 in Three coordinates.
 i=index()
 skirt(7.541,3.824,.201,-.716,-.523,lead,.041)
 skirt(7.687,3.937,.234,-.608,-.162,alloy,.067)
 skirt(7.699,3.943,.234,-.264,-.067,ink,.031)
 skirt(7.661,3.906,.213,-.154,-.059,pearl,.026)
 skirt(6.381,3.542,.146,-.131,-.009,rubber,.029,x=-.466)
 skirt(6.261,3.414,.109,-.047,.016,black,.013,x=-.466)
 for j in range(25):
  x=-3.466+j*.25;box(x,0,.019,.017 if j%4==0 else .009,3.162,.007,'2c5469' if j%4==0 else '1e394b')
 for j in range(13):
  y=(j-6)*.251;box(-.466,y,.019,6.035,.015 if j%2==0 else .008,.007,'2a5267' if j%2==0 else '1e394b')
 for s in [-1,1]:
  for k in [-1,1]:
   bolt(3.663*s,1.818*k,-.042,.048)
  for j in range(7):box(3.287,1.618*s-j*.049*s,-.034,.709,.018,.011,lead)
  for j in range(3):drum(3.011+.256*j,1.198*s,-.034,.081,.086,[blue,teal,orange][j],.011,16)
 for q in [-1,1]:
  y=q*.524
  ticks(3.284,y,-.049,.46,32,-.23*pi,1.23*pi,lead,4,.818)
  drum(3.284,y,-.031,.336,.148,lead)
  drum(3.284,y,.045,.298,.144,silver)
  for j in range(19):
   a=j*tau/19
   box(3.284+.299*cos(a),y+.299*sin(a),.057,.022,.035,.113,steel,.006,a)
  drum(3.284,y,.118,.248,.038,blue if q>0 else orange,.014,28)
 for s in [-1,1]:
  box(s*2.771,-2.004,-.326,.804,.211,.794,lead,.07)
  box(s*2.771,-2.106,-.316,.836,.091,.833,rubber,.035)
 twist(i,(.466,.115,0))
 G('railStart')
 # A string mount with a miniature geared tuning peg.
 drum(0,0,-1.162,.381,.123,ink)
 drum(0,0,-1.097,.336,.054,alloy)
 drum(0,0,-.149,.072,1.933,steel)
 drum(0,0,-.856,.116,.403,silver)
 for i in range(4):drum(0,0,-.919+i*.057,.121,.023,ink)
 drum(0,0,.782,.108,.084,brass)
 box(0,0,0,.285,.243,.892,lead,.04)
 knob(0,-.102,0,.13,orange)
 front(0,-.255,0,.064,.086,alloy,.009)
 front(0,-.314,0,.038,.069,ink,.008)
 G('barrier')
 # Freestanding echo reflector. Plane normal -X.
 box(.075,0,0,.136,2.611,2.81,ink,.054)
 box(-.018,0,0,.073,2.524,2.721,silver,.032)
 for i in [-1,1]:
  box(.041,i*1.282,0,.227,.099,2.839,alloy,.03)
  box(.052,.906*i,-1.427,.721,.221,.187,lead,.027)
  for j in [-1,1]:footing(.052+.306*j,i*.906,-1.512,.079)
 for j in range(9):
  box(-.066,0,.278*(j-4),.024,2.477,.036,steel)

def heat():
 # Celsius demonstration: tick spacing generated in the lesson so the same
 # glass can be used with three interchangeable scale cards.
 G('celsius')
 i=index()
 skirt(1.651,5.579,.35,-.197,-.077,ink,.039)
 skirt(1.625,5.563,.339,-.114,.036,steel,.043)
 skirt(1.55,5.48,.305,-.021,.078,alloy,.029)
 skirt(1.467,5.394,.274,.024,.112,snow,.036)
 skirt(.361,4.324,.172,.109,.128,silver,.009,-.363,-.003)
 skirt(.289,4.302,.138,.124,.139,pearl,.004,-.363,-.003)
 for j in [-1,1]:
  bolt(j*.504,2.419,.131,.054,.033,steel)
  bolt(j*.514,-2.379,.131,.054,.033,steel)
 drum(0,2.472,.121,.153,.046,steel)
 drum(0,2.472,.158,.111,.044,black)
 hoop(0,2.472,.188,.131,.014,silver)
 skirt(.468,.318,.073,.111,.151,blue,.012,.297,2.339)
 twist(i,(0,0,0))
 G('thermoLoupe')
 i=index()
 drum(0,0,-.176,1.075,.229,lead,.048,72)
 drum(0,0,-.056,1.153,.148,ink,.037,72)
 drum(0,0,.016,1.118,.081,silver,.03,72)
 drum(0,0,.067,1.079,.078,ivory,.018,72)
 hoop(0,0,.108,1.058,.022,steel,84)
 hoop(0,0,.047,1.123,.015,alloy,84)
 for j in range(6):
  a=j*tau/6+pi/6;bolt(.999*cos(a),.999*sin(a),.115,.037,.022)
 twist(i,(0,0,0))
 G('retort')
 # Lab stand for an immersed temperature sensor. Separate horizontal clamp.
 skirt(.557,1.161,.114,-.164,-.028,ink,.026)
 skirt(.564,1.159,.116,-.052,.04,silver,.018)
 for j in [-1,1]:
  footing(0,j*.419,-.139,.089)
  bolt(0,j*.441,.047)
 drum(0,0,.092,.126,.172,ink)
 drum(0,0,.166,.125,.045,steel)
 drum(0,0,1.778,.052,3.382,alloy)
 drum(0,0,3.478,.063,.095,ink)
 G('boss')
 drum(0,0,0,.143,.381,lead,.027,18)
 for j in [-1,1]:drum(0,0,j*.149,.146,.034,alloy)
 knob(0,-.144,.02,.083,teal)
 G('heatSink')
 # A ribbed constant-temperature reservoir; connection centred at x=.504.
 skirt(.895,1.478,.094,-.939,-.726,ink)
 skirt(.947,1.527,.125,-.773,-.656,silver)
 skirt(.771,1.327,.124,-.707,.648,lead)
 for j in range(8):skirt(.907,1.596,.144,-.57+j*.157,-.524+j*.157,alloy,.011)
 skirt(.925,1.539,.129,.553,.718,steel,.034)
 skirt(.863,1.493,.129,.686,.743,pearl)
 for x in [-.296,.296]:
  for y in [-.641,.641]:
   footing(x,y,-.902,.092)
   bolt(x,y,.756,.04,.028)
 for j in [-1,1]:
  box(0,j*.796,0,.854,.108,.503,ink,.045)
  box(0,j*.849,0,.816,.032,.458,steel,.018)
  box(0,j*.867,0,.757,.031,.385,black,.011)
 drum(0,0,.772,.256,.077,ink)
 drum(0,0,.812,.174,.073,steel)
 i=index();drum(0,0,0,.503,.145,ink);drum(0,0,.083,.484,.041,'a3acb9')
 twist(i,(.414,0,0),(0,pi/2,0))
 G('gasBed')
 # Inner bore radius 1.159; piston located at the actual gas boundary.
 for sign in [-1,1]:
  for j in [-1,1]:footing(sign*1.117,j*.911,-.46,.14)
 skirt(2.869,2.757,.372,-.478,-.311,ink,.051)
 skirt(2.917,2.802,.387,-.357,-.123,pearl,.031)
 skirt(2.82,2.717,.351,-.174,-.086,steel,.022)
 drum(0,0,-.034,1.322,.157,ink)
 drum(0,0,.036,1.217,.081,alloy)
 for sign in [-1,1]:
  x=1.316*sign
  drum(x,0,1.627,.058,3.278,steel)
  for h in [-.041,3.322]:drum(x,0,h,.108,.243,lead)
  drum(x,0,3.449,.088,.046,silver)
  bolt(x,0,3.482,.052,.048)
  knob(sign*.894,-1.404,-.248,.112,blue if sign<0 else orange)
 box(0,-1.405,-.239,1.219,.068,.287,ink,.027)
 G('gasSeal')
 for h,r,b,c in [(.018,1.143,.039,alloy),(.064,1.153,.049,black),(.125,1.147,.101,lead),(.183,1.151,.047,rubber),(.228,1.145,.072,silver),(.268,1.058,.031,alloy),(.284,.414,.114,ink),(.354,.312,.078,steel),(.386,.227,.047,copper)]:
  drum(0,0,h,r,b,c,.013,64)
 for j in range(8):
  a=j*tau/8;bolt(.86*cos(a),.86*sin(a),.284,.062,.046)
 G('gasCover')
 for h,r,c in [(0,1.149,ink),(.037,1.216,steel),(.165,1.187,silver),(.202,1.075,ivory),(.204,.416,lead),(.242,.315,brass),(.283,.227,ink)]:
  drum(0,0,h,r,.092 if h!=.037 else .194,c,.018,64)
 box(0,0,.117,2.904,.3,.168,lead,.03)
 for j in range(10):
  a=(j+.5)*tau/10;bolt(.895*cos(a),.895*sin(a),.249,.051,.041)
 G('press')
 drum(0,0,-.124,.194,.181,steel)
 drum(0,0,-.029,.647,.136,ink,.03)
 drum(0,0,.055,.666,.091,orange,.021)
 drum(0,0,.126,.644,.088,gold,.036)
 hoop(0,0,.168,.473,.009,orange,44)
 for j in range(32):
  a=j*tau/32;box(.662*cos(a),.662*sin(a),.044,.018,.034,.065,bronze,.004,a)
 G('cageCorner')
 box(0,0,0,.272,.272,.272,lead,.031)
 for i in [-1,1]:
  bolt(0,0,i*.14,.061,.045)
  cross(0,.139*i,0,.056)
 G('diesel')
 # Section of a compact 3-cylinder generator with a cast base, valve covers,
 # individual manifold pipes, oil filter, pulley and slotted flywheel.
 skirt(2.464,1.672,.188,-1.167,-1.016,ink,.032)
 for i in [-1,1]:
  box(.929*i,0,-.961,.264,1.603,.282,steel,.024)
  for j in [-1,1]:
   footing(i*.927,j*.639,-1.133,.116)
   bolt(i*.927,j*.66,-.814,.061)
 skirt(1.978,1.275,.129,-.883,-.379,lead,.045)
 skirt(2.077,1.19,.155,-.593,.368,blue,.048)
 skirt(2.202,1.325,.173,.207,.414,ink,.026)
 for j in range(4):skirt(2.111,1.315,.091,.304+.084*j,.354+.084*j,silver,.01)
 for i in [-1,0,1]:
  x=.664*i
  skirt(.615,1.078,.141,.63,.822,plastic,.036,x=x)
  for j in [-1,1]:bolt(x,j*.411,.831)
  drum(x,0,.836,.084,.172,lead)
  drum(x,0,.916,.057,.133,copper)
  path([(x,0,.926),(x,0,1.061),(x-.053,.074,1.117),(x-.126,.554,1.12),(x-.226,.615,.579)],.029,black,8)
  path([(x,-.565,.532),(x,-.689,.532),(x,-.766,.451),(x,-.809,.03),(x+.101,-.82,-.14)],.066,bronze,9)
 tube((-.879,-.823,-.158),(.949,-.823,-.158),.087,copper,n=14)
 for j in range(13):box(-.912+j*.152,-.635,-.318,.069,.091,.37,blue2,.014)
 front(-.637,-.753,-.561,.192,.217,ink)
 front(-.637,-.874,-.561,.152,.145,steel)
 for x,c in [(-1.081,lead),(1.083,ink)]:
  i=index()
  for h,r,d,C in [(0,.711,.226,c),(.174,.664,.121,steel),(.246,.622,.056,alloy),(.274,.539,.045,ink),(.335,.22,.213,steel),(.47,.159,.177,silver)]:
   drum(0,0,h,r,d,C,.013,36)
  for j in range(12):
   a=j*tau/12;box(.421*cos(a),.421*sin(a),.313,.197,.091,.106,steel,.011,a+.25)
  twist(i,(x,0,-.119),(0,pi/2 if x>0 else -pi/2,0))

def refinements(k):
 if k=='hardware':
  # A calibrated, signed slide gauge: the plunger can extend either side of zero.
  G('liftSleeve')
  for t,w,d,h,c in [(-.053,1,.856,.103,ink),(-.013,.939,.812,.054,alloy),(.019,.847,.776,.064,silver),(.057,.833,.747,.031,ivory)]:
   skirt(w,d,.061,t,t+h,c,.011)
  for s in [-1,1]:
   bolt(.386*s,-.292,.084,.041)
   bolt(.386*s,.292,.084,.041)
  for j in range(7):
   box((j-3)*.057,-.435,.001,.029,.016,.021,orange if j==0 else aqua)
  G('liftCrown')
  skirt(1,.804,.085,-.073,.023,ink,.019)
  skirt(.981,.81,.072,-.018,.044,alloy,.015)
  skirt(.908,.761,.061,.032,.078,silver,.019)
  skirt(.841,.666,.041,.074,.105,ivory,.012)
  for s in [-1,1]:
   bolt(s*.339,-.241,.107,.041,.027,steel)
   bolt(s*.339,.241,.107,.041,.027,steel)
  box(0,-.408,-.028,.712,.017,.049,lead,.009)
  for j in range(7):
   box((j-3)*.061,-.42,-.027,.024,.011,.016,aqua)
  G('chargePin')
  # Neutral ceramic core accepts the live colour of the reagent.
  skirt(1,.911,.109,-.47,.474,'dbe5ed',.094)
  skirt(.961,.874,.092,.424,.486,'f7fafa',.03)
  for s in [-1,1]:
   for t in [-1,1]:
    cyl(.334*s,.321*t,.489,.046,.016,'a3bacc',n=12)
  for i in [-1,1]:
   box(i*.379,-.458,.0,.019,.015,.726,ivory,.005)
  box(0,-.453,-.306,.449,.026,.023,'9fb4cc',.009)
  G('linearScale')
  box(0,0,0,.137,.097,1,ink,.023)
  box(0,-.055,0,.119,.014,.984,ivory,.006)
  for i in range(41):
   w=.097 if i%10==0 else .066 if i%5==0 else .036
   box(.053-.5*w,-.066,(i-20)*.024,w,.009,.0052 if i%5==0 else .0031,ink if i%10 else orange)
  for i in [-1,1]:
   box(0,0,.484*i,.197,.139,.033,silver,.012)
  G('barRail')
  for side in [-1,1]:
   box(.441*side,-.459,0,.044,.091,.954,alloy,.016)
  for j in range(19):
   box(-.077,-.514,.05*(j-9),.041 if j%2==0 else .074,.019,.005,silver)
  G('footplate')
  for i in [-1,1]:
   for j in [-1,1]:
    box(i*1.931,.503*j,-.101,.144,.051,.153,ink,.021)
    bolt(i*1.93,.503*j,-.01,.037,.025,alloy)
  for i in [-1,1]:
   box(0,i*1.001,-.052,1.172,.014,.018,alloy)
   box(0,i*.965,.001,2.469,.009,.004,silver)
 if k=='atomworks':
  G('slot')
  for j in [-1,1]:
   cross(j*.423,-.339,-.054,.02)
   box(.434*j,0,.054,.057,.55,.088,alloy,.017)
   box(.434*j,.012,.094,.028,.524,.019,steel,.007)
  box(0,-.347,-.067,.622,.021,.123,ink,.021)
  box(0,-.356,-.064,.479,.013,.077,teal,.014)
  for j in range(10):box(.039*(j-4.5),-.367,-.064,.021,.016,.031,aqua if j%3 else '97f9c7',.003)
  G('countBridge')
  skirt(1,.423,.067,-.198,.19,ink,.029)
  box(0,-.22,0,.954,.016,.273,alloy,.006)
  box(0,-.237,-.008,.854,.025,.249,night,.012)
  for j in [-1,1]:
   cross(.462*j,-.235,.0,.023)
   cross(.338*j,-.212,.149,.026)
   bolt(.364*j,0,.196,.039,.024)
  box(0,0,.191,.566,.238,.018,steel,.008)
  for j in range(11):box(.042*(j-5),0,.204,.017,.141,.023,ink,.006)
  G('countGrip')
  for i in [-1,1]:
   drum(0,0,.47*i,.071,.066,ink,.008,18)
   hoop(0,0,.44*i,.064,.005,brass,14,5)
   drum(0,0,.416*i,.048,.073,alloy,.009,18)
  drum(0,0,0,.031,.843,silver,.004,16)
  G('nucleusRail')
  # Concentric registration rings on the detachable cutaway base.
  for r,c in [(.271,steel),(.349,bronze),(.421,silver),(.464,alloy)]:
   hoop(0,0,0,r,.0047,c,57,6)
  for k in range(36):
   a=k*tau/36
   box(.389*cos(a),.389*sin(a),0,.11 if k%3==0 else .057,.009,.009,ink,0,a)
  G('chip')
  for i in range(12):
   a=i*pi/6;box(.224*cos(a),.224*sin(a),.046,.032,.029,.024,bronze,.003,a)
 if k=='wetlab':
  G('cell')
  for i in range(17):
   a=i*tau/17
   box(.638*cos(a),.638*sin(a),.233,.146,.023,.018,alloy if i%2==0 else silver,.002,a)
  for j in [-1,1]:
   for i in range(11):
    a=i*tau/11;box(.488*j+.124*cos(a),.124*sin(a),.404,.025,.022,.061,steel,.003,a)
   bolt(j*.488,0,.514,.051,.019,bronze)
  G('sampleClamp')
  # Tempered-steel band and rubber foot for a glass vessel.
  drum(0,0,-.098,1.124,.178,ink,.034,66)
  drum(0,0,-.067,1.136,.072,steel,.023,64)
  drum(0,0,-.024,1.125,.053,alloy,.018,68)
  drum(0,0,.004,1.026,.027,silver,.01,59)
  hoop(0,0,.014,1.035,.023,ink,67,8)
  for i in range(3):
   a=tau*i/3
   footing(.81*cos(a),.81*sin(a),-.177,.078)
   bolt(1.081*cos(a),1.081*sin(a),.012,.033,.014)
  G('testRack')
  for i in [-1,1]:
   skirt(.994,.686,.108,-.016,.083,ink,.016,2.03*i,.469)
   cyl(2.03*i,.499,.214,.167,.289,silver,n=24)
   drum(2.03*i,.5,.337,.19,.087,blue,.014,23)
   cyl(2.03*i,.499,2.154,.063,3.731,alloy,n=22)
   drum(2.03*i,.5,4.091,.089,.23,ink,.018,21)
   tube((2.03*i,.488,4.091),(2.03*i,-.016,4.091),.049,alloy,n=15)
   cross(2.03*i,-.044,4.091,.074)
   for j in [-1,1]:
    bolt(2.03*i+.351*j,.34,.094,.051)
  G('dropDetail')
  for j in range(6):
   z=.313+j*.098
   hoop(0,0,z,.109,.006,'405d70',21,6)
   box(-.044,-.1,z,.068 if j%2 else .11,.009,.011,alloy)
  for s in [-1,1]:
   box(.101*s,0,.585,.008,.011,.703,ivory)
  hoop(0,0,.177,.103,.012,silver,24,6)
  G('reagent')
  for j in range(12):
   a=tau*j/12;box(.217*cos(a),.217*sin(a),1.089,.014,.018,.112,alloy,0,a)
  G('stir')
  for j in [-1,1]:
   for a in [-1,1]:
    cross(j*1.241,-1.416,-.331+.058*a,.026)
   for u in range(17):
    a=-.667+u*4.48/16
    r=.229
    box(.865*j+r*cos(a),-1.478,-.412+r*sin(a),.026,.013,.026 if u%4==0 else .01,ivory)
 if k=='kinetics':
  G('sheave')
  for j in range(6):
   a=(j+.5)*tau/6
   front(.219*cos(a),-.144,.219*sin(a),.039,.014,ink,.002,14)
  i=index()
  for j in range(12):
   a=j*tau/12
   box(.369*cos(a),.369*sin(a),.122,.041,.015,.01,bronze if j%3==0 else steel,.002,a)
  twist(i,(0,0,0))
  G('weight')
  # A spun brass weight with concentric tool traces and milled collar.
  for r in [.191,.219,.312]:hoop(0,0,.165,r,.004,steel,38,5)
  for j in range(28):
   a=tau*j/28
   box(.424*cos(a),.424*sin(a),.087,.009,.022,.074,'cb8433',.002,a)
  G('rotor')
  i=index()
  for h,r,c in [(.008,.825,silver),(.009,.633,alloy),(.012,.392,alloy),(.021,.155,bronze)]:
   hoop(0,0,h,r,.004,c,88,5)
  for j in range(12):
   a=j*pi/6
   box(.851*cos(a),.851*sin(a),.012,.031,.014,.013,orange if j==0 else ink,.003,a)
  twist(i,(0,0,0))
  G('cartTop')
  for y in [-.127,.127]:
   box(0,y,.078,.586,.036,.012,steel,.004)
  for i in range(3):
   box((i-1)*.126,0,.078,.052,.131,.015,lead,.006)
  G('timerArch')
  box(0,-.599,.735,.154,.037,.308,lead,.011)
  for j in range(3):front(0,-.626,.643+.093*j,.028,.023,[orange,alloy,aqua][j],.004,15)
  box(0,-.647,1.083,.167,.093,.175,silver,.018)
  cross(0,-.701,1.083,.044)
 if k=='electric':
  G('stack')
  for j in [-1,1]:
   for i in range(10):
    x=1.55*j+.056*(i-4.5)
    box(x,-.378,.018,.023,.014,2.334,steel)
   for h in [-1,1]:
    for i in range(3):
     box(0,-.418,h*(1.512+.113*i),3.963,.009,.013,ink)
    for i in [-1,1]:bolt(j*1.8,i*.246,1.931,.073,.039)
  G('magnetShoe')
  for i in range(5):
   box(-.129,-1.055,-1.118+i*.061,.883,.024,.028,ink,.003)
  for j in [-1,1]:cross(-.129+.411*j,-1.061,-.731,.051)
  G('galvanometer')
  for j in [-1,1]:cross(.449*j,-.114,-.273,.033)
 if k=='photon':
  G('lensRing')
  for j in range(6):
   a=pi/6+pi*j/3
   for s in [-1,1]:
    i=index()
    bolt(1.086*cos(a),1.086*sin(a),.144,.024,.019,brass)
    twist(i,(0,0,0),(0,pi*.5*s,0))
  G('rayBox')
  cross(-.117,-.234,.015,.032)
  cross(-.117,.234,.015,.032)
  i=index()
  for j in range(19):
   a=j*tau/19
   box(.21*cos(a),.21*sin(a),.116,.018,.018,.068,alloy,.003,a)
  hoop(0,0,.416,.123,.007,teal,34,6)
  twist(i,(0,0,0),(0,pi/2,0))
 if k=='acoustic':
  G('barrier')
  # Reinforced rear of the reflecting panel: the reflecting face remains flat.
  for a in [-1,1]:
   for j in [-1,1]:
    box(.091,a*1.284,j*1.212,.186,.131,.271,lead,.013)
    cross(.068,a*1.354,j*1.212,.05)
   box(.163,0,a*1.329,.074,2.57,.066,steel,.014)
   box(.164,a*1.191,0,.063,.052,2.647,alloy,.009)
  for m in range(7):
   for i in range(4):
    box(.153,(i-1.5)*.571,(m-3)*.356,.026,.546,.329,'496178' if m%2==0 else '435b72',.018)
  G('railStart')
  bolt(-.26,0,-1.053,.041,.026)
  bolt(.26,0,-1.053,.041,.026)
  box(0,-.124,.273,.178,.023,.095,alloy,.009)
  for j in [-1,1]:cross(.063*j,-.137,.27,.017)
  G('monitor')
  for j in range(8):box(-.019,-.701,-.657+.064*j,.427,.012,.026,ink,.004)
  for a in [-1,1]:
   box(a*.421,-.69,0,.021,.014,1.632,silver,.005)
   cross(a*.332,-.7,.747,.031)
 if k=='thermal':
  G('gasSeal')
  for r in [.498,.741,.959]:hoop(0,0,.283,r,.009,steel,47,5)
  G('heatSink')
  for j in range(4):
   box((j-1.5)*.164,-.788,-.731,.102,.027,.039,ink,.008)
  for j in [-1,1]:cross(.321*j,-.779,.617,.038)

def assemble():
 names={};meta={}
 for k,fn,title in [('hardware',bed,'实验台 · 精密支架'),('wetlab',wet,'分析化学 · 玻璃仪器配件'),('atomworks',particles,'物质结构 · 计数器具'),('kinetics',transit,'机械 · 运动'),('electric',fields,'电学 · 磁学'),('photon',optics,'光学实验'),('acoustic',acoustic,'声学 · 波动'),('thermal',heat,'热学实验')]:
  if subset and k not in subset:continue
  start(k);fn();refinements(k)
  if not A.buffers:
   bpy.data.collections.remove(A.collection);continue
  bake(isolated=True)
  items=list(A.collection.objects);N=len(items);cols=4 if N>9 else 3;rows=math.ceil(N/cols)
  for j,ob in enumerate(items):
   center=sum((Vector(coord)for coord in ob.bound_box),Vector())/8
   scale=2.05/max(ob.dimensions)
   ob.location=Vector(((j%cols-(cols-1)/2)*2.5,0,((rows-1)/2-j//cols)*2.324))-center*scale
   ob.scale=(scale,scale,scale)
  names[k]=title;meta[k]={'view':[.097,.262,1],'height':0,'parts':[o.name.split('_',1)[1]for o in items]}
 publish('金工与实验装置',names,meta,'ScienceApparatus.blend','components.json','按实验分组。课堂根据参数在局部坐标系实时装配零件，查看文件内附模型脚本可获取原始尺寸。',__file__)
if __name__=='__main__':assemble()

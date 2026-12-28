"""Biology 4.0. Large-scale Blender kits of forest, grassland and laboratory specimens.
All models are authored in metres (local diagram space), +Z up, viewer on -Y.
Run with: blender -b --factory-startup --python-exit-code 1 -P life/nature.py
"""
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'human'))
import diorama as studio
from diorama import *
studio.D=here
from mathutils import Euler
from math import fabs
def cursor():return len(A.buffers.get(A.group,[[]])[0])
def pose(i,xyz,axis=(0,0,0),size=1):
 m=Euler(axis).to_matrix()
 points=A.buffers[A.group][0];v=Vector(xyz)
 points[i:]=[v+size*(m@Vector(p)) for p in points[i:]]
def turn(i,xyz):
 pose(i,xyz,(pi*.5,0,0))
def bevel(x,y,z,w,d,h,b,c,r=.017):
 def row(Z,q=0):
  return [(x+u*(w*.5-b)+(b-q)*cos(a),y+v*(d*.5-b)+(b-q)*sin(a),Z)for k,(u,v)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])for a in [(k+j/8)*pi/2 for j in range(9)]]
 r=min(r,b*.61,h*.375)
 ringmesh([row(z-h*.5,r),row(z-h*.5+.26*r,.24*r),row(z-h*.5+r),row(z+h*.5-r),row(z+h*.5-.21*r,.33*r),row(z+h*.5,r)],c)
def arc3(x,y,z,r,t,c,N=48,M=6):
 ringmesh([[(x+(r+t*cos(a))*cos(b),y+(r+t*cos(a))*sin(b),z+t*sin(a))for b in (j*tau/N for j in range(N))]for a in (k*tau/M for k in range(M+1))],c,True,False)
def sweep(P,C,n=14):
 # xyz, section radius. Parallel transport keeps tails, roots and veins smooth.
 rows=[];last=Vector((0,1,0))
 for i,p in enumerate(P):
  f=(Vector(P[min(len(P)-1,i+1)][:3])-Vector(P[max(i-1,0)][:3])).normalized()
  if abs(f.dot(last))>.988:last=Vector((0,0,1))
  v=f.cross(last).normalized();last=v.cross(f).normalized()
  rows.append([Vector(p[:3])+p[3]*(cos(a)*last+sin(a)*v)for a in (j*tau/n for j in range(n))])
 ringmesh(rows,C,True)
def droplet(x,y,z,w,d,h,c,slope=0,yaw=0,n=12):
 i=cursor()
 ball(0,0,0,w,d,h,c,n,8)
 pose(i,(x,y,z),(0,slope,yaw))
def blade(p,q,width,col,lean=0,bow=.036,vein=False):
 a=Vector(p);b=Vector(q);d=(b-a).normalized()
 r=d.cross(Vector((sin(lean),cos(lean),.45))).normalized()
 if r.length<.01:return
 u=d.cross(r).normalized();rows=[]
 for k in range(7):
  f=k/6;w=width*(.021+sin(pi*f)**.762)
  mid=a.lerp(b,f)+Vector((0,0,bow*sin(pi*f)))
  rows.append([mid+r*w,mid+u*w*.243,mid-r*w,mid-u*w*.126])
 ringmesh(rows,col,True)
 if vein:
  for j in range(6):tube(rows[j][3],rows[j+1][3],width*.026,'bed868',n=5)
def clump(x,y,z,k,seed=1):
 # A few dozen curved blades, weighted toward a dark base.
 rnd=R.Random(int(31*x+48*y+seed*153))
 for j in range(9):
  a=j*2.39+seed
  h=rnd.uniform(.126,.319)*k;dx=cos(a)*k*.137;dy=sin(a)*k*.137
  c=rnd.choice(['73a630','438334','b1c944','72a833'])
  beam((x+dx*.337,y+dy*.337,z-.011),(x+dx,y+dy,z+h),k*.022,k*.009,c)
 for j in range(3):
  a=seed+j*tau/3
  blade((x,y,z),(x+.118*k*cos(a),y+.118*k*sin(a),z+.091*k),.031*k,'64902e',a,.051*k)
def flower(x,y,z,k,c):
 t=R.random()*3
 u=x+.052*k*cos(t);v=y+.052*k*sin(t);w=z+.199*k
 tube((x,y,z),(u,v,w),.009*k,'597837',n=5)
 for j in range(5):
  a=j*tau/5+t;ball(u+.044*k*cos(a),v+.044*k*sin(a),w,.046*k,.024*k,.021*k,c,7,4,a=a)
 ball(u,v-.007*k,w+.014*k,.031*k,.031*k,.023*k,'fbc73d',7,4)
def rock(x,y,z,k,c):
 i=cursor()
 ball(0,0,0,k,k*.838,k*.75,c,7,4,True,R.random()*tau)
 pose(i,(x,y,z),(.26,-.212,.176))
def leafTree(x,y,z,k,shade=0):
 i0=cursor()
 wood='715139'
 sweep([(0,0,0,.118),(-.023,0,.303,.088),(.036,0,.67,.064),(.055,.011,.836,.029)],wood,9)
 c0=[['337139','669630','8eb836','b0c942'],['9f4e24','c56827','eb8b39','f3a641'],['227955','1c9055','59a738','80b24c']][shade]
 for j in range(6):
  a=j*2.401;u=.29*cos(a);v=.279*sin(a);h=.715+j*.074
  tube((0,0,.378+j*.051),(u,v,h),.044,wood,.019,8)
  for w in range(5):
   b=w*2.39;r=.148*sin(pi*(w+.86)/5.82)
   ball(u+r*cos(b),v+r*sin(b),h+.039*w,.204,.174,.197,c0[min(3,(w+j//2)//2)],10,7)
 for j in range(5):
  a=j*tau/5
  ball(.151*cos(a),.151*sin(a),1.286,.237,.201,.211,c0[2+j%2],15,9)
 for j in range(29):
  a=2.41*j;v=.516+.711*(.5+.5*cos(j*.672))
  b=.401+.077*cos(a*3.742)
  p=(b*cos(a),b*sin(a),v+.079)
  q=((b+.128)*cos(a+.091),(b+.123)*sin(a+.091),v+.164)
  if v>.678:blade(p,q,.059,c0[1+(j%3)],a,.028)
  if j<7:
   tube((.044*cos(a),.044*sin(a),.176),(.192*cos(a),.199*sin(a),.014),.045,'64492e',.009,6)
   tube((0,0,.302),(.278*cos(a),.282*sin(a),.786),.031,wood,.012,7)
 pose(i0,(x,y,z),(0,0,.461*x),k)
def stratum(x,y,z,w,d,corner=.583):
 for low,h,q,c in [(-.461,.084,.113,'2c4b57'),(-.397,.031,.073,'d1a460'),(-.265,.239,.054,'8e5b39'),(-.202,.161,.041,'a5693b'),(-.132,.051,.03,'62492f'),(-.079,.099,.003,'72883a'),(-.023,.077,0,'9db946')]:
  bevel(x,y,z+low,w-q,d-q,h,corner-q*.5,c,.018)
 for i in range(int(w*21)):
  u=x+R.uniform(-w*.5+corner,w*.5-corner)
  v=y-.5*d+.021;s=R.uniform(.008,.037)
  ball(u,v,z-R.uniform(.173,.361),1.415*s,.612*s,.643*s,R.choice(['d0a07a','5b422b','905532','dda574']),6,4,True)
def waterPatch(x,y,z,w,d):
 for j in range(3):
  ringmesh([[(x+w*s*cos(a)*(1-.13*sin(a*3)),y+d*s*sin(a)*(1-.113*cos(4*a)),h)for a in (i*tau/58 for i in range(58))]for h,s in [(z+.013*j,1-.087*j),(z+.013*j+.012,1-.087*j)]],['d5bd72','9acb83','4cbcc5'][j])
 for j in range(9):
  f=j*2.44;q=.657*sin(j*3.314)
  a=x+w*cos(f)*q;b=y+d*sin(f)*q
  box(a,b,z+.047,w*.121,.011,.004,'c1f6e2')
def gardenBase():
 G('forestFloor')
 stratum(0,0,0,4.921,3.552)
 for j in range(5):
  x=-1.752+j*.792
  ball(x,1.163,.108,.641,.553,.269,'8caa40',12,6)
  pine(x,1.147,.197,[1.729,1.834,1.265,1.971,1.617][j])
 for x,y,z,h in [(1.823,.569,.034,1.28),(-2.036,.4,.045,1.112),(-1.48,.771,.198,.796)]:
  leafTree(x,y,z,h)
 for j in range(37):
  x=R.uniform(-2.271,2.146);y=R.uniform(-1.447,1.351)
  if abs(x)<1.681 and y<.525:continue
  clump(x,y,.049,R.uniform(.624,1.183),j)
  if j%3==0:flower(x,y,.04,1.227,'fff1c2')
 for x,y,z in [(-2.08,-.247,.246),(1.933,.267,.316),(1.272,1.013,.214)]:
  for i in range(4):rock(x+.245*sin(i*2.38),y+.184*cos(i*2.38),.066,z/(1+.466*i),'889182'if i%2 else 'a5ad94')
 waterPatch(-.209,-1.268,.017,1.146,.434)
 for j in range(8):
  x=.852+j*.173;y=-1.117-.281*sin(j*1.946)
  if j%3==1:clump(x,y,.043,1)
  rock(x,y,.043,.067+.102*sin(j*1.263)**2,'a4a38d')
 G('meadowBank')
 stratum(0,0,0,5.178,3.634)
 for x,y,k in [(-1.886,.997,1.361),(-1.231,1.229,1.703),(1.857,1.162,1.229)]:
  leafTree(x,y,0,k,1 if x<0 else 2)
 for j in range(4):
  x=.293+j*.391;y=1.207;pine(x,y,.014,.962+.247*cos(j*1.46))
 for j in range(48):
  x=R.uniform(-2.271,2.266);y=R.uniform(-1.556,1.487)
  if abs(x)<1.9 and -.921<y<.563:continue
  clump(x,y,.041,.61,j)
  if j%3!=0:flower(x,y,.046,.816,'f9f2b1' if j%2 else 'fa9553')
 for j in range(10):
  x=-2.121+j*.477
  if j%3!=1:rock(x,.812,.011,R.uniform(.14,.276),'7e847f')
 G('survey')
 stratum(0,0,0,4.432,4.407)
 for j in range(63):
  a=j*2.41;r=.279+1.653*sqrt((j+.683)/64)
  x=r*cos(a);y=r*sin(a);k=R.uniform(.42,1.178)
  if j%5<2:
   clump(x,y,.059,k,j)
   for k0 in range(3):flower(x+.126*cos(k0*2.39),y+.121*sin(k0*2.39),.042,k*1.12,['f7f5db','ffac24','b654ba','df4140'][j%4])
  elif j%5==2:
   for n in range(8):
    a=n*2.48
    blade((x,y,.022),(x+cos(a)*.233*k,y+sin(a)*.234*k,.297*k),.091*k,'388346' if n%2 else '67982c',a,.086)
  else:
   if j%5==3:rock(x,y,.044,.118*k,'a69f7b')
   clump(x,y,.04,k,j)
 for j in range(5):
  x=-1.841+j*.526
  bush(x,1.833,.064,.48,'3e8d4c')
 G('transectPeg')
 cyl(0,0,.315,.044,.648,'f2f0d8',n=10)
 cyl(0,0,.627,.056,.106,'e9542b',n=12)
 for j in range(3):cyl(0,0,.15+.154*j,.045,.037,ink,n=10)
 G('ferns')
 for j in range(11):
  a=tau*j/11
  blade((0,0,0),(.411*cos(a),.397*sin(a),.145+.484*sin(j*4.621)**2),.109,'67882a' if j%2 else '9fbc39',a,.135,True)
 G('oak')
 leafTree(0,0,0,1.371,2)
 G('fir')
 pine(0,0,0,1.831)

def animals():
 # Each silhouette has a keyed pose. The shoulder, knee and hock are modelled
 # on separate axes. Muzzles, dorsal markings and paws keep the species legible
 # when the whole pasture fits into a single thumbnail.
 coat='be7339';chest='eaa96d';cream='fff2d8';ear='e38e68';shoe='442f24'
 for male in [True,False]:
  G('stag'if male else 'doe')
  sweep([(-.716,0,.906,.083),(-.611,0,.918,.253),(-.395,0,.937,.306),(-.081,0,.891,.313),(.229,0,.917,.268),(.364,0,.947,.277),(.518,0,.979,.137)],coat,18)
  ball(-.1,0,.787,.522,.244,.192,chest,16,8)
  sweep([(.266,0,.831,.223),(.434,0,1.142,.198),(.517,0,1.406,.146),(.563,0,1.553,.131)],coat)
  droplet(.572,0,1.264,.088,.133,.317,chest,.276)
  droplet(.556,0,1.546,.211,.168,.201,coat,-.085,n=16)
  droplet(.754,0,1.516,.224,.132,.122,chest,.269)
  droplet(.778,0,1.448,.152,.122,.083,cream,.277)
  droplet(.912,0,1.465,.084,.107,.069,shoe,.389)
  for side in [-1,1]:
   y=side*.154
   ball(.655,y,1.585,.043,.032,.05,shoe,11,7)
   ball(.669,side*.181,1.597,.013,.011,.013,'fbfced',8,5)
   a=side*.623
   droplet(.397,.187*side,1.741,.081,.068,.225,coat,-.749,-a)
   droplet(.435,.203*side,1.777,.053,.061,.155,ear,-.749,-a)
   if male:
    sweep([(.529,.091*side,1.673,.041),(.574,.128*side,1.79,.038),(.512,.175*side,1.989,.035),(.333,.285*side,2.094,.027),(.232,.291*side,2.224,.008)],'795033',10)
    for p,q in [((.532,.16,1.918),(.729,.151,2.152)),((.386,.25,2.043),(.423,.278,2.259))]:
     tube((p[0],p[1]*side,p[2]),(q[0],q[1]*side,q[2]),.027,'986739',.005,8)
   for fore in [-1,1]:
    x=.314 if fore>0 else -.457
    y=.167*side
    step=.112*side*fore
    ball(x,y,.844,.153 if fore>0 else .201,.124,.245,coat,12,8)
    knee=x+(.021 if fore>0 else .107)+step*.178
    hock=x-.108*(1-fore*.54)+step*.298
    foot=x+step-.071
    sweep([(x,y,.902,.093),(x,y,.696,.09),(knee,y,.527,.064),(hock,y,.361,.049),(foot-.038,y,.109,.031),(foot,y,.071,.042)],coat,10)
    tube((foot-.034,y,.238),(foot,y,.069),.031,chest,.037,8)
    ball(foot+.022,y,.048,.071,.049,.044,shoe,10,6)
   for j in range(11):
    x=-.574+(j%6)*.144;z=1.034+(j//6)*.091+.015*sin(j*3.78)
    dy=sqrt(max(.011,.303**2-(z-.925)**2))-.043*(abs(x+.218)/.581)**3
    ball(x,side*(dy+.012),z,.033,.017,.023,'fff2cc',8,4)
  droplet(-.738,0,1.007,.074,.077,.163,cream,-.482)
 G('rabbit')
 fur='cab59c';nose='ef9792'
 ball(-.108,0,.46,.483,.306,.399,fur,16,11)
 ball(-.56,0,.497,.157,.131,.148,snow,12,7)
 droplet(.307,0,.637,.279,.24,.278,fur,-.244,n=16)
 ball(.502,0,.551,.138,.189,.117,cream,14,8)
 ball(.639,0,.599,.043,.059,.04,nose,10,6)
 for j in [-1,1]:
  ball(.426,j*.216,.671,.052,.036,.062,'2a2420',11,7)
  ball(.441,j*.248,.69,.014,.013,.016,W,8,5)
  droplet(.193,j*.159,1.13,.094,.104,.414,fur,-.232,-j*.489,n=13)
  droplet(.239,j*.168,1.141,.061,.073,.339,'f1afa6',-.232,-j*.489)
  ball(-.255,j*.192,.313,.26,.184,.253,fur,12,7)
  for x in [-.139,.362]:ball(x,j*.146,.073,.186,.1,.064,cream,10,7)
  droplet(.288,j*.146,.238,.107,.097,.197,fur,-.317,n=11)
  for n in range(3):
   tube((.521,.128*j,.554),(.699+.019*n,.336*j,.495+n*.057),.0062,'876157',.003,5)
 G('fox')
 fox='dd642b';russet='bc4420';tip='3a291e'
 sweep([(-.678,0,.659,.117),(-.52,0,.681,.222),(-.331,0,.688,.258),(.244,0,.66,.248),(.471,0,.694,.237),(.644,0,.707,.123)],fox,17)
 sweep([(-.561,0,.711,.137),(-.742,.107,.571,.164),(-.926,.108,.364,.207),(-1.241,.034,.292,.21),(-1.418,-.067,.328,.173)],fox,14)
 sweep([(-1.393,-.056,.328,.175),(-1.521,-.107,.377,.137),(-1.742,-.156,.518,.021)],cream,13)
 droplet(.493,0,.83,.234,.243,.352,fox,.434,n=15)
 droplet(.718,0,.967,.296,.269,.257,fox,-.061,n=16)
 droplet(.883,0,.895,.25,.158,.155,cream,.186)
 droplet(.685,0,.649,.103,.185,.254,cream,.413)
 ball(1.097,0,.897,.063,.092,.064,tip,12,8)
 for j in [-1,1]:
  droplet(.727,.198*j,.847,.174,.099,.094,cream,.152)
  ball(.864,.221*j,1.005,.037,.024,.042,black,10,6)
  ball(.881,.238*j,1.021,.01,.009,.012,W,8,5)
  tube((.637,.16*j,1.076),(.557,.239*j,1.398),.138,tip,.014,12)
  tube((.695,.177*j,1.119),(.597,.241*j,1.352),.089,'fa9066',.008,9)
  for fore in [-1,1]:
   x=.419 if fore>0 else -.467
   y=.146*j
   step=.125*j*fore
   droplet(x,y,.54,.123,.089,.251,fox,-.132)
   knee=x+step*.35
   sweep([(x-.046,y,.514,.084),(knee,y,.341,.054),(x+step-.044,y,.092,.041),(x+step,y,.067,.043)],tip,10)
   ball(x+step+.025,y,.055,.098,.061,.05,tip,10,5)
 G('woodLot')
 stratum(0,0,0,6.758,3.878,.43)
 for j in range(7):
  x=j*.88-2.724
  pine(x,.963,.063,1.524+.338*sin(j*2.56))
  clump(x,-1.537,.042,.735)
 for j in range(11):
  clump(-2.935+R.uniform(-.197,1.651),R.uniform(-1.115,.84),.017,.651)
 G('mill')
 for i in range(3):
  x=(i-1)*.618
  box(x,0,.408,.604,1.271,.81,'ddd3ad',.022)
  box(x,0,.838,.639,1.326,.134,'4a7683',.021)
  for j in range(2):box(x+(j-.5)*.215,-.643,.538,.157,.038,.196,'389dac',.008)
  for j in range(3):box(x+(j-1)*.142,-.659,.176,.101,.031,.219,'8b684b',.008)
  if i!=0:
   cyl(x,.039,1.411,.173,1.145,'ac5337',.106,18)
   for j in range(3):cyl(x,.039,1.479+j*.215,.139-j*.012,.081,W,n=20)
   cyl(x,.039,2.017,.126,.079,'773e2d',n=24)
   cyl(x,.039,2.063,.089,.013,'463639',n=20)
 G('litter')
 for j in range(4):
  x=(j-1.5)*.196;y=sin(j*2.383)*.181;z=.193+.086*sin(j*2.739)
  tube((x,y,0),(x-.042,y,z),.06,cream,.031,8)
  ball(x-.043,y,z,.157,.126,.093,'c24d31',12,7)
  for k in range(5):ball(x-.043+.069*cos(k*2.48),y+.064*sin(k*2.48),z+.071,.025,.021,.017,'fdf1ce',7,4)
 G('cloudy')
 for j in range(12):
  x=(j%6-2.5)*.27
  radius=.21+.121*sin(j*2.1)**2
  ball(x,.164*sin(j*3.987),.236*sin((j%6+.521)*pi/6)+.08*(j//6),radius,radius,radius,'edf6ff'if j%2 else 'd3e5f1',10,7)

def habitat():
 gardenBase()
 animals()

def botany():
 # The cut face and roots are separated, allowing the class to orbit the tray.
 G('rootWindow')
 layers=[(-1.21,.173,3.79,1.521,'284c53'),(-1.079,.093,3.86,1.564,'d19d54'),(-.91,.282,3.838,1.562,'69482e'),(-.649,.27,3.832,1.551,'94613c'),(-.451,.157,3.837,1.573,'573821'),(-.188,.388,3.842,1.587,'764b2e'),(-.027,.073,3.856,1.589,'382d20')]
 for z,h,w,d,c in layers:bevel(0,1.062,z,w,d,h,.189,c,.017)
 for j in range(118):
  x=R.uniform(-1.71,1.71);z=R.uniform(-1.012,-.056);r=R.uniform(.006,.054)
  ball(x,.281,z,r,.024,r*.699,R.choice(['c8975c','352419','d4aa72','684429']),7,4)
 for i in range(117):
  x=R.uniform(-1.787,1.81);y=R.uniform(.386,1.726)
  rock(x,y,.013,R.uniform(.021,.155),R.choice(['865833','57412c','925730','775634']))
 for j in range(9):
  for side in [-1,1]:
   x0=side*1.427;y=.168;z=-.959+.116*j;w=.339 if j%4==0 else .175
   if j==0:
    box(x0,.226,-.511,.413,.084,1.19,'d1b379',.016)
    for k in [-1,1]:box(x0+.207*k,.176,-.526,.038,.056,1.229,'6e4a28',.014)
   box(x0+(.17-w/2),y,z,w,.038,.025 if j%4==0 else .016,'533625')
 G('beanCoat')
 droplet(0,0,0,.393,.313,.476,'a55933',-.354,n=24)
 droplet(.202,-.229,.156,.117,.062,.169,'ffdc8a',-.417,n=14)
 droplet(.198,-.269,.157,.056,.038,.121,'c6893c',-.416)
 G('sun')
 ball(0,0,0,.379,.379,.379,'ffb52c',28,16)
 for j in range(14):
  a=tau*j/14
  tube((.471*cos(a),0,.471*sin(a)),(.596*cos(a),0,.596*sin(a)),.043,'ffc33c',.027,8)
  ball(.596*cos(a),0,.596*sin(a),.026,.026,.026,'ffbd3a',8,5)
 G('planter')
 cyl(0,0,-.027,1.104,.119,'bb5b3b',1.123,44)
 cyl(0,0,.051,1.138,.09,'f49e5e',n=48)
 cyl(0,0,.524,.804,.907,'ce6b41',1.036,48)
 cyl(0,0,.976,1.104,.175,'d9814b',n=48)
 arc3(0,0,1.056,1.063,.054,'f5a368',60,9)
 cyl(0,0,1.064,1.037,.046,'543722',n=48)
 for j in range(56):
  a=2.39*j;r=.97*sqrt(j/56)
  rock(r*cos(a),r*sin(a),1.081,.046+.064*R.random(),R.choice(['816049','332319','704532']))
 for j in range(4):arc3(0,0,.153+.045*j,.824+.011*j,.013,'873f2d',56)
 G('trial')
 # Ten columns with blind wells. The number of rows is a live sample size.
 bevel(0,0,-.186,4.51,.468,.258,.107,'20455d')
 bevel(0,0,-.074,4.521,.471,.149,.121,'167e7d')
 bevel(0,0,-.011,4.401,.459,.088,.091,'d5efef')
 for j in range(10):
  x=(j-4.5)*.416
  cyl(x,0,.045,.19,.061,'7c9eae',.172,16)
  cyl(x,0,.077,.174,.037,'506e78',.154,16)
  cyl(x,0,.091,.141,.029,'e7f5d9',.156,16)
 for j in [-1,1]:cyl(j*2.147,0,.041,.051,.044,'87a6b3',n=12)
 G('sprouted')
 ball(0,0,.062,.097,.076,.057,'b26833',18,10)
 for j in [-1,1]:
  ball(j*.024,-.038,.078,.043,.033,.039,'da9453',14,8)
  beam((.036,0,.144),(.036+.116*j,.007,.203),.007,.002,'527e24')
 tube((.039,0,.061),(.043,.01,.163),.024,'75a83e',.013,7)
 for j in [-1,1]:
  droplet(.037+j*.066,0,.198,.079,.042,.031,'91c32f' if j>0 else '247b36',-.544*j,n=18)
 G('dormant')
 droplet(0,0,.069,.126,.086,.069,'b05729',-.156,n=11)
 droplet(.032,-.033,.119,.074,.026,.021,'f3d094',-.077,n=10)
 G('alleleRack')
 bevel(0,0,-.167,1.876,3.242,.258,.135,'1b4058')
 bevel(0,0,-.061,1.866,3.236,.162,.119,'b3c8d8')
 bevel(0,0,-.002,1.812,3.147,.097,.084,'f7f7e8')
 for j in range(5):
  for i0 in range(4):
   x=(i0-1.5)*.419;y=(2-j)*.494+.016
   bevel(x,y,.062,.379,.345,.042,.091,'b2cacb',.01)
   bevel(x,y,.073,.335,.314,.029,.086,'486075',.009)
 for j in [-1,1]:
  box(0,j*1.424,.054,1.493,.037,.021,'63889b')
  for k in [-1,1]:cyl(.786*k,j*1.469,.048,.034,.04,'94a1a6',n=12)
 for j in [-1,1]:
  for k in ['A','a']:
   G('pair'+k+('L' if j<0 else 'R'))
   col='0eac93' if k=='A'else 'f18a24'
   ball(.079*j,0,.086,.078,.127,.093,col,13,8)
   tube((0,0,.058),(.053*j,0,.058),.055,'e3ece5',n=10)
   box(.082*j,-.026,.179,.086,.022,.018,W,.004)
   if k=='A':box(.082*j,-.026,.179,.02,.094,.022,W,.004)
 G('folded')
 # Stylised protein surface. The recess is left clear for a yellow substrate.
 for j in range(195):
  a=j*2.39996
  v=(j+.5)/195*2-1
  b=sqrt(1-v*v);x=b*cos(a);y=b*sin(a);z=v
  if z>.439 and abs(x)<.527 and abs(y)<.699:continue
  r=.177+.05*sin(a*3)**2
  c=['008b8f','159fa7','34b5aa','3f95b6','3eafb9'][j%5]
  ball(x*1.199,y*.973,z*.944,r,r,r,c,9,6)
 for j in range(14):
  a=tau*j/14
  ball(.514*cos(a),.534*sin(a),.544,.248,.227,.187,'546bc3',10,6)
 ball(0,0,.194,.628,.642,.338,'35358a',14,9)
 ball(0,0,-.254,1.059,.903,.733,'156e94',15,10)
 G('substrate')
 for j in range(6):
  a=j*2.39
  ball(.162*cos(a),.161*sin(a),-.196+j*.067,.184,.159,.176,'ffb629'if j%2 else 'ec8527',10,6)
 G('meterFace')
 i=cursor()
 for j,(h,r,w,c) in enumerate([(-.214,1.404,.353,'234154'),(-.116,1.447,.125,'5e8d9e'),(-.042,1.401,.114,'bbd1d5'),(.002,1.318,.112,'f0f9f7')]):
  cyl(0,0,h,r,w,c,n=96)
 arc3(0,0,.066,1.265,.019,'98b7bf',72)
 for j in range(61):
  a=(1.265-1.53*j/60)*pi
  d=.096 if not j%5 else .05
  box(1.138*cos(a),1.138*sin(a),.066,d,.021,.011,'226968' if j<30 else 'ce5740',0,a)
 cyl(0,0,.116,.13,.133,'24455c',n=36)
 cyl(0,0,.183,.091,.051,'b9d8e3',n=32)
 turn(i,(0,0,0))
 bevel(0,.133,-1.36,2.529,1.041,.142,.109,'5f8195')
 bevel(0,.133,-1.426,2.69,1.227,.094,.145,'24465a')
 G('foodShelf')
 bevel(0,0,-.172,4.331,1.938,.218,.153,'204f56')
 bevel(0,0,-.044,4.341,1.942,.094,.152,'79a47a')
 bevel(0,0,.038,4.231,1.835,.081,.115,'deefad')
 for i in [-1,1]:
  for j in [-1,1]:cyl(1.913*i,.731*j,-.28,.147,.088,'213548',n=16)

def vision():
 # Open eye along the optical axis. The posterior cup and the nerve stretch
 # with the eye length. The cornea and equivalent lens remain fixed at the front.
 def panel(rows,col,reverse=False,soft=True):
  n=len(rows[0])
  quads=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(rows)-1) for i in range(n-1)]
  geo([p for row in rows for p in row],[q[::-1]for q in quads] if reverse else quads,col,soft)
 def pos(a,b,d=0):
  return ((1.294+d)*(cos(a)+.63),(1.222+d)*sin(a)*sin(b),(1.222+d)*sin(a)*cos(b))
 stop=math.acos(-.63)
 G('retina')
 for d0,d1,c in [(0,.048,'f9b07f'),(.048,.117,'9a3643'),(.117,.21,'f6ecdf')]:
  for b in [0,pi]:
   panel([[pos(stop*j/58,b,d)for j in range(59)]for d in (d0,d1)],c,b==pi,False)
  panel([[pos(stop,pi*j/56,d)for j in range(57)]for d in (d0,d1)],c,True)
 panel([[pos(.0001+stop*j/58,pi*k/46) for k in range(47)]for j in range(59)],'f2ac82',True)
 panel([[pos(.0001+stop*j/58,pi*k/46,.21)for k in range(47)]for j in range(59)],'faf5ee')
 # Retinal arterioles branching from the optic disc. Use a smooth parametric
 # curve on the bowl instead of straight cylinders in front of the pupil.
 for k in range(8):
  c='bb3942' if k%2 else '793748'
  a0=.411;b0=2.649
  b1=.17+k*.393;a1=1.652+.593*sin(k*1.916)**2
  def branch(t):return (a0+(a1-a0)*t-.474*sin(pi*t),b0+(b1-b0)*(.5-.5*cos(pi*t**.646))+.028*sin(t*27+k))
  pts=[]
  for n in range(41):
   a,b=branch(n*.025);pts.append((*pos(a,b,-.002),.021-.016*n*.025))
  sweep(pts,c,7)
  for j in range(2):
   a,b=branch(.579+.204*j)
   sweep([(*pos(a+.346*t,b+(.179*t if j else -.167*t)+.014*sin(5*t),-.003),.009-.0076*t)for t in (m/11 for m in range(12))],c,6)
 G('opticNerve')
 for i in range(8):
  t=tau*i/8;z=cos(t)*.133;y=sin(t)*.113
  sweep([(2.125,.153+y,z-.475,.072),(2.383,.15+y,z-.59,.071),(2.657,.149+y,z-.737,.074),(2.923,.08+y,z-.812,.066),(3.198,.011+y,z-.854,.063)],'e4a050'if i%2 else 'ffe08f',10)
 ball(1.973,.214,-.427,.127,.127,.143,'f7ce69',22,16)
 G('ciliary')
 # Circular iris with a clear central aperture, ciliary muscle and zonular fibres.
 for j in range(37):
  a=pi*j/36
  def radial(x,r,y=0):return (x,r*sin(a)+y,r*cos(a))
  tube(radial(-.04,1.019),radial(-.227,.466),.046,'228e96' if j%3 else '27687e',.019,10)
  tube(radial(.156,.933),radial(.007,.481),.009,'ede7b9',n=6)
  tube(radial(.091,.885),radial(-.089,.522),.009,'f8f2da',n=6)
  tube(radial(.251,.957),radial(.106,.559),.012,'f7f1c8',n=6)
  tube(radial(.092,1.087),radial(.153,.786),.055,'a04548' if j%2 else '7e303b',.035,n=13)
 for r,x,w,col in [(.49,-.218,.034,'174664'),(.91,-.054,.045,'26737e'),(1.041,.118,.084,'962b3e')]:
  sweep([(x,r*sin(a),r*cos(a),w) for a in (pi*i/64 for i in range(65))],col,12)
 G('cornea')
 for side in [-1,1]:
  pts=[(-.568*sqrt(max(0,1-(i/36)**2)),0,side*i/36*1.072,.036+.015*i/36) for i in range(37)]
  sweep(pts,'93d4e8',14)
 panel([[(-.568*cos(a),1.072*sin(a)*sin(b),1.072*sin(a)*cos(b))for b in (pi*k/36 for k in range(37))]for a in (.001+pi*.5*i/24 for i in range(25))],'b9e5f3',True)
 G('crystal')
 ball(0,0,0,.214,.594,.594,'56c1de',48,32)
 sweep([(.213*sin(t),0,.592*cos(t),.025)for t in (tau*j/88 for j in range(89))],'1785a0',10)
 G('spectacle')
 i=cursor()
 arc3(0,0,0,.814,.045,'1c4d6b',84,12)
 arc3(0,0,.038,.794,.019,'a4c4d6',84,10)
 for f in [-1,1]:box(0,f*.856,0,.376,.113,.192,'345474',.043)
 i0=Euler((0,pi/2,0)).to_matrix()
 pts=A.buffers[A.group][0]
 pts[i:]=[i0@Vector(p)for p in pts[i:]]
 for sign in [-1,1]:
  G('concave' if sign<0 else 'convex')
  def at(r,j,a):
   c=.055+.21*(r**2 if sign<0 else 1-r**2)
   return ((-1 if j<48 else 1)*c,.811*r*cos(a),.811*r*sin(a))
  rows=[]
  for j in range(96):
   r=.001+min(j,95-j)/47
   rows.append([at(r,j,a)for a in (tau*k/64 for k in range(64))])
  ringmesh(rows,'52bddb',True)
 G('edgeDrop')
 ball(0,0,0,.052,.045,.045,'ffd13d',16,10)
def pathway():
 def block(P,c0,c1,back,front=0,steps=.035):
  # extruded from a closed 2D contour in the coronal teaching plane
  row=lambda depth,mag:[(x*mag,depth,z*mag)for x,z in P]
  ringmesh([row(back,.961),row(back-.03,1),row(front+steps,1),row(front,.977)],c0,True,False)
  for d,mag,fwd in [(back,.961,True),(front,.977,False)]:
   pts=row(d,mag)
   # ngon triangulation by Blender handles the concave grey-matter surface
   geo(pts,[tuple(range(len(pts)))[::1 if fwd else -1]],c1)
 G('cord')
 contour=[(1.283*cos(a),1.132*sin(a)*(.986-.156*exp(-(cos(a)/.081)**2) if sin(a)<0 else .971-.074*exp(-(cos(a)/.056)**2)))for a in (j*tau/144 for j in range(144))]
 block(contour,'e4a376','ffeacc',1.533)
 for i in range(40):
  a=tau*i/40
  x=1.283*cos(a);z=1.112*sin(a)
  sweep([(x,.041,z,.011),(x,.246,z,.013),(x,1.423,z,.009)],'f5bc8a',5)
 # Smoother, long dorsal horns and more rounded ventral horns
 pts=[(0,.213),(.219,.292),(.607,.761),(.7,.826),(.701,.705),(.526,.332),(.458,.038),(.557,-.239),(.86,-.433),(.812,-.601),(.625,-.667),(.377,-.537),(.237,-.312),(0,-.154)]
 A0=pts+[(-x,z)for x,z in pts[-2:0:-1]]
 contour=[]
 for i in range(len(A0)):
  p,q,r,t=[Vector(A0[j%len(A0)])for j in (i-1,i,i+1,i+2)]
  contour.extend([tuple(.5*(2*q+(-p+r)*u+(2*p-5*q+4*r-t)*u*u+(-p+3*q-3*r+t)*u**3))for u in [0,.2,.4,.6,.8]])
 block(contour,'b76b69','d87e7c',.017,-.061,.029)
 for r,c in [(.096,'f8bc91'),(.057,'86474b')]:
  tube((0,-.082,0),(0,-.092+.03*r,0),r,c,n=24)
 for j in [-1,1]:
  for k in [-1,1]:
   for t in range(5):
    v=(t-2)*.089
    sweep([(1.008*j,.19+v,.559*k+v,.028),(1.235*j,.14,.787*k+v*.503,.031),(1.626*j,.049,.970*k,.046)],'e5ae69',9)
 G('sense')
 # Schématic skin section, free nerve endings and fine capillaries
 for n,(z,w,c)in enumerate([(-.385,.296,'f0b851'),(-.021,.503,'f3a689'),(.246,.107,'b45c4e'),(.352,.173,'ffcb99'),(.466,.089,'e89a77')]):
  bevel(0,0,z,1.668,1.134,w,.087,c)
 for k in range(9):
  for i in range(2):
   x=(k-4)*.173+i*.022
   ball(x,-.561,-.308-.143*i,.126,.088,.101,'f9d173' if(k+i)%3 else 'eda445',12,8)
  for i in range(2):
   ball((k-4)*.178,-.571,.304+.076*i,.084,.045,.036,'e89679' if(k+i)%3 else 'fecc99',10,6)
 for h in [-1,1]:
  pts=[]
  for j in range(80):
   x=-.729+1.458*j/79
   pts.append((x,-.589,-.179+.343*(.5+.5*cos(18*x+.15*h))**3+.045*h,.012))
  sweep(pts,'b64952'if h<0 else '733c5f',8)
 for i in range(6):
  a=(i-2.5)*.231
  end=(a,-.647,.271+.104*sin(4*i))
  sweep([(.842,-.401,-.072,.058),(.616,-.677,-.094,.043),(.215,-.681,-.134,.029),(.732*a,-.669,.013,.026),(a-.048,-.672,.164,.013),(*end,.009)],'146394',9)
  ball(*end,.028,.023,.024,'2b98d3')
 G('muscle')
 # Bundle of tapered striated fibres from tendon to tendon
 for i in range(29):
  a=tau*i/29+.57;dx=.369*cos(a);u=.414*sin(a)
  pts=[]
  for j in range(26):
   f=j/25;k=.293+.812*sin(pi*f)
   pts.append(((f-.5)*2.356,dx*k,u*k,.062+.036*sin(pi*f)))
  sweep(pts,['be4440','da5849','c63f38','e36455','b63634'][i%5],9)
  if dx<0:
   for t in [-.79,-.343,.34,.776]:
    k=.293+.812*cos(pi*t/2.356)
    sweep([(t-.159,(dx-.092)*k,u*k,.007),(t,(dx-.092)*k,u*k,.009),(t+.159,(dx-.092)*k,u*k,.006)],'ff9b75',6)
 for j in [-1,1]:
  sweep([(.888*j,0,0,.217),(1.13*j,0,0,.194),(1.232*j,0,0,.166),(1.407*j,0,0,.129)],'f6eada',24)
 for j in [-1,0,1]:
  x=.139+.356*j;z=.154*sin(7*j)
  sweep([(.839,-.047,.386,.049),(.696,-.208,.442,.041),(.419,-.375,.395,.031),(x,-.467,z,.024)],'e69022',9)
  for i in range(3):
   q=x+.094*(i-1)
   tube((x,-.467,z),(q,-.476,z-.121),.016,'f2bb57',s=.009,n=6)
   ball(q,-.476,z-.121,.031,.026,.029,'faab32',10,6)
 G('relay')
 for k in range(8):
  a=.28+k*tau/8
  p=lambda u,v:(u*cos(a)+v*sin(a),-.005,u*sin(a)-v*cos(a))
  sweep([(*p(.036,0),.053),(*p(.143,.018),.028),(*p(.211,-.011),.018),(*p(.301,.033),.007)],'27a79b',9)
  tube(p(.14,.015),p(.213,.071),.015,'238c74',s=.007,n=7)
 ball(0,0,0,.118,.093,.117,'188989',16,10)
 ball(0,-.075,0,.069,.052,.061,'40388b',14,8)
 G('ganglion')
 ball(0,0,0,.293,.153,.153,'2981b6',20,14)
 ball(.041,-.087,.017,.112,.096,.096,'684888',18,10)
 for k in range(11):
  a=k*tau/11
  sweep([(-.424,.03*cos(a),.03*sin(a),.023),(-.217,.129*cos(a),.129*sin(a),.012),(.07,.16*cos(a),.16*sin(a),.009),(.238,.08*cos(a),.08*sin(a),.011),(.369,.018*cos(a),.018*sin(a),.021)],'4aa1ba',7)
 G('axonWrap')
 for q in [-1,1]:
  tube((.126*q,0,0),(.146*q,0,0),.071,'edc37e',s=.056,n=16)
 ball(0,0,0,.165,.075,.074,'ffe7b5',19,12)
 ball(.031,-.054,.028,.052,.032,.027,'ae7347',12,7)
 for j in range(7):
  a=j*tau/7
  tube((-.113,.047*cos(a),.047*sin(a)),(.113,.047*cos(a),.047*sin(a)),.018,'f6c36d',n=8)
def thorax():
 G('tissue')
 # Surface of an interstitial capillary bed. Origin is the exchange site.
 rng=R.Random(319)
 for i in range(3):
  for k in range(4):
   x=.359*(k-1.5)+.081*sin(2.43*i);z=.347*(i-1)
   y=.043*cos(k*3+i)
   r=.196+rng.random()*.017
   ball(x,y,z,r,.171,.193,['eacaa3','f5c097','efae89','ffc49c'][(k+i)%4],19,10)
   ball(x+.047,y-.158,z-.017,.075,.033,.064,'b6698d',11,7)
 for sign in [-1,1]:
  col='dc3346' if sign>0 else '2c73bd'
  sweep([(.88,.034,.614*sign,.072),(.54,-.042,.63*sign,.067),(.007,-.046,.641*sign,.056),(-.407,-.039,.562*sign,.047),(-.661,-.091,.446*sign,.024)],col,14)
  for j in range(5):
   u=.302*(j-1.91)
   sweep([(u+.064,-.02,.595*sign,.034),(u,-.124,.512*sign,.028),(u-.035,-.192,.369*sign,.024),(u-.044,-.229,.241*sign,.022),(u+.027,-.237,.08*sign,.022),(u,-.237,-.006*sign,.023)],col,11)
   if j: sweep([(u-.043,-.225,.271*sign,.016),(u-.184,-.25,.316*sign,.018),(u-.333,-.212,.295*sign,.017)],col,9)
 G('alveoli')
 sweep([(-.121,.05,.953,.126),(-.064,.047,.786,.137),(.023,.021,.5,.132),(.013,.014,.188,.116)],'eda884',21)
 for i in range(6):
  z=.946-.087*i
  arc3(-.121+i*.023,.042,z,.129,.014,'fee4ba',18,7)
 for i in range(9):
  a=2.398*i;x=.371*cos(a);y=.342*sin(a);v=.349-.081*i
  sweep([(.012,.026,.456,.122),(x*.67,y*.72,v+.11,.096),(1.175*x,1.126*y,v,.079)],'ef9d83',11)
  for j in range(5):
   xx=x+.151*cos(a+j*2.383);yy=y+.162*sin(a+j*2.383);z=v-j*.054
   r=.189+.057*sin(a*j*.354)**2
   ball(xx,yy,z,r,r,r,['e88073','ffa790','e8847b','f38d76'][(i+j)%4],21,13)
 # Vessels wrap over the alveoli. The blue inlet splits into smaller
 # branches on the superior surface, with venous return on the other side.
 for j in range(5):
  a=(j-2)*.221
  for s in [1,-1]:
   col='3379c4' if s>0 else 'd63750'
   sweep([(-.962,.017,.452*s,.059),(-.711,-.227,.441*s,.054),(-.562,-.424,.423*s+.117*a,.033),(-.422+.166*a,-.561,.306*s+.131*a,.026),(-.199+.733*a,-.711,.16*s+.279*a,.021),(.091+1.122*a,-.697,.214*a,.019)],col,9)
  if j<3:sweep([(-.328,-.654,a*.669,.013),(-.026,-.737,a*.512,.017),(.271,-.638,a*.439,.013),(.466,-.487,a*.381,.016)],'af477d',7)
 G('ribcage')
 # Posterior ribs behind the lungs. Front is left open for the diaphragm.
 for i in range(12):
  z=1.193-i*.216
  cyl(0,.792,z,.192,.168,'d0a57b',.182,n=21)
  cyl(0,.792,z+.094,.173,.045,'b4b1a6',.164,n=18)
  arc3(0,.792,z-.061,.18,.016,'f4d4ae',24,6)
  arc3(0,.792,z+.078,.173,.014,'f4d4ae',24,6)
  ball(0,.944,z,.117,.141,.091,'dbb48e')
  for k in [-1,1]:
   tube((.067*k,.869,z),(.27*k,.837,z-.046),.099,'e4bc99',.069,14)
 for j in range(12):
  r=.836+.874*sin((j+.44)*.187)
  z=1.186-j*.19
  for k in [-1,1]:
   h=2.139-.142*max(0,j-6) if j<10 else (1.173 if j==10 else .832)
   def point(u):
    a=.069+h*u
    return (k*r*sin(a),.814*cos(a),z+.201*sin(pi*u)-(.253+.197*j/10)*u,.043+.027*sin(u*1.83))
   sweep([point(n/32)for n in range(33)],'ebd8bd',16)
   if j>=10:
    a=point(1)
    ball(*a[:3],.071,.079,.071,'ebd8bd',11,7)
    continue
   p=point(1)
   sweep([p,(p[0]*.936,p[1]-.11,p[2]-.041,.055),(p[0]*.846,p[1]-.156,p[2]-.061,.041)],'b0bfc2',12)
 G('kidney')
 # Section through a kidney with pelvis, pyramids, ureter and hilum.
 def renal(a,r,z=0):
  x=r*1.023*cos(a)-.347*r*exp(-(.033+sin(a))**2/.196)*max(0,cos(a))
  return x,z,r*1.347*sin(a)
 for r,c,y in [(1.00,'8c3942',.238),(.943,'d06a5b',-.055),(.793,'ffb073',-.096),(.523,'f0c99c',-.115)]:
  ringmesh([[renal(a,r*f,z+y)for a in (j*tau/80 for j in range(80))]for f,z in [(.78,.437),(.971,.157),(1,.006),(.973,-.065),(.817,-.103),(.014,-.101)]],c,True)
 for i in range(8):
  a=.759+.674*i
  u=renal(a,.397,-.246);v=renal(a,.789,-.239)
  tube(u,v,.037,'b4423c',.223,n=24)
  tube((u[0],-.34,u[2]),(v[0],-.379,v[2]),.007,'ee8f7e',.02,n=7)
  sweep([(*u,.064),(u[0]*.603,-.259,u[2]*.717,.086),(.159,-.199,.093,.071)],'f6e1a0',11)
 sweep([(-.058,-.263,.116,.183),(.208,-.22,.112,.235),(.567,-.176,.033,.128),(.732,-.111,-.264,.092),(.816,-.128,-1.085,.083),(.846,-.089,-1.543,.081)],'eec475',16)
 for s in [-1,1]:
  sweep([(.214,-.228,.301*s+.149,.057),(.479,-.272,.152*s+.161,.082),(.933,-.237,.153*s+.218,.105),(1.27,-.212,.144*s+.204,.118)],'b92e38' if s>0 else '226fae',16)
 G('liver')
 # Rounded lobes with concave inferior border above the duodenum.
 pts=[]
 for j in range(27):
  u=j/26;x=-1.191+1.356*u
  z=.603+.123*u-.107*sin(pi*u*1.868)
  r=max(.01,sin((u**.789)*pi))**.533
  pts.append([(x,.014+r*.312*sin(a),z+(.396-.229*u)*r*cos(a)) for a in (i*tau/32 for i in range(32))])
 ringmesh(pts,'9c413a',True)
 droplet(-.283,-.177,.765,.431,.154,.18,'ab5044',-.122,n=24)
 droplet(-.59,-.22,.268,.156,.083,.094,'79a343',.422,n=21)
 sweep([(-.574,-.199,.284,.034),(-.381,-.201,.347,.021),(-.221,-.165,.221,.024),(-.288,-.146,.157,.021)],'bb9e37',11)
 G('villi')
 # Three-dimensional villi, each with one central lymph capillary and
 # paired vessels. This magnified group sits beside the entire tract.
 bevel(0,0,-.443,1.873,.926,.221,.126,'a73740')
 bevel(0,0,-.281,1.861,.932,.143,.117,'ef8875')
 for k in range(10):
  h=.851+.393*sin(k*2.32)**2
  x=((k%5)-2)*.352;y=.191 if k<5 else -.193
  sweep([(x,y,-.306,.153),(x,y,-.136,.182),(x+.023,y,h*.356,.134),(x+.043,y,h*.57,.132),(x+.059,y,h*.662,.083),(x+.059,y,h*.708,.018)],'fbab82',17)
  if k>=5:
   for sign in [1,-1]:
    cc='ba3a47' if sign==1 else '466caa'
    sweep([(x+.076*sign,y-.175,-.338,.026),(x+.074*sign,y-.166,-.143,.026),(x+.076*sign+.018,y-.139,.246,.021),(x+.065*sign+.036,y-.136,h*.488,.018),(x+.052,y-.119,h*.615,.017)],cc,10)
   sweep([(x,y-.182,-.269,.037),(x+.019,y-.159,.061,.035),(x+.036,y-.142,h*.461,.032)],'7ea33e',10)

def histology():
 G('lipid')
 # A single phospholipid with a polar head and two dissimilar tails.
 ball(0,0,.396,.123,.126,.123,'298fab',14,8)
 ball(-.026,-.037,.445,.085,.083,.089,'71cbdc',12,7)
 ball(.044,.024,.382,.057,.062,.065,'497ab8',9,6)
 for k in [-1,1]:
  sweep([(k*.018,0,.321,.027),(k*.053,0,.274,.028),(k*.052,.019,.224,.026),(k*.057,.023,.178,.026),(k*.049,.024*k,.118,.026),(k*.051,-.003,.039,.023)],'e8a24c' if k>0 else 'e4ba6a',7)
 G('port')
 # One half of a bilobal transmembrane carrier.
 for j in range(5):
  a=tau*j/5
  pts=[]
  for k in range(22):
   h=k/21;z=h*1.286-.643
   u=.123*sin(a+z*.914)*(1+.132*sin(3*a-2*h))
   v=.183*cos(a+z*1.104)
   x=.129*cos(z*3.8)+u
   pts.append((x,v,z,.106-.032*abs(z)))
  sweep(pts,['7450ad','744bb5','7865d0','8d56cb','7568c5'][j],11)
  for m in range(8):
   p=pts[1+m*2]
   ball(*p[:3],.092,.111,.085,'885acb',9,7)
 for k in [-1,1]:
  for j in range(6):
   a=j*tau/6
   ball(.149*cos(a)-.059*k,.179*sin(a),.622*k,.088,.113,.084,'ae85e2',11,7)
 G('glycan')
 sweep([(0,0,.486,.079),(.065,.003,.679,.064),(.047,.035,.811,.039),(.091,.054,.959,.027)],'057674',9)
 for k in range(4):
  x=.12*cos(k*2.36);z=.674+.104*k
  tube((.052,0,z-.033),(x,.06,z),.023,'0a7974',n=7)
  ball(x,.06,z,.07,.06,.06,['75c555','4ba979'][k%2],9,6)
 G('helixUnit')
 for a in [0,1]:
  i=cursor()
  for j in range(6):
   t=tau*j/6
   p,q=[(v*.257+.138*cos(t+k*tau/6),0,.084*sin(t+k*tau/6))for k,v in enumerate([a-.5]*2)]
   ball(*p,.037,.038,.034,'f9eac1'if j%2 else 'c09162',8,5)
   tube(p,q,.021,'e4b577',n=6)
 G('pod')
 # Pea stem with a tendril, two pairs of stipules and a split pod.
 sweep([(-.476,.098,-1.469,.072),(-.432,.081,-.96,.065),(-.362,.04,-.384,.056),(-.183,.022,.476,.039),(-.224,.01,.989,.028),(-.103,-.028,1.329,.014)],'417f32',10)
 for k in range(4):
  z=-.83+k*.537;x=-.413+k*.061
  for j in [-1,1]:
   blade((x,.035,z),(x+j*(.57-.072*k),-.231,z+.236+.118*cos(k)),.143-.016*k,'579f29' if j<0 else '8cb929',.276,.082,True)
 for j in range(2):
  sweep([(-.157+.083*j+.142*sin(t),.02+.033*j,1.204+.211*cos(t),.015) for t in (i/14*pi for i in range(29))],'87bb36',7)
 sweep([(-.197,-.036,.952,.039),(.107,-.022,1.267,.036),(.39,-.071,1.191,.043),(.423,-.115,1.016,.081)],'357934',12)
 for k in [-1,1]:
  rows=[]
  for j in range(29):
   u=j/28;z=1.046-u*2.422;r=.019+.31*sin(pi*u)**.49
   x=.443-.124*sin(u*pi)+k*r*.234
   rows.append([(x+k*r*cos(a),-.114+r*sin(a),z)for a in (i/15*pi-.819 for i in range(16))])
  for i in range(15):
   verts=[];faces=[]
   for m in range(len(rows)-1):
    verts.extend([rows[m][i],rows[m][i+1],rows[m+1][i+1],rows[m+1][i]])
    faces.append(tuple(range(4*m,4*m+4)))
   geo(verts,faces,'a5c730' if i in (0,14) else '569928',True)
  sweep([(*q[0],.022)for q in rows],'d4de5a',7)
 G('spindle')
 # Short paired centrioles, composed of nine grouped rods.
 for i in range(2):
  first=cursor()
  for j in range(9):
   a=tau*j/9
   for edge in [0,.16]:
    x=.083*cos(a+edge);y=.083*sin(a+edge)
    tube((x,y,-.127),(x,y,.127),.023,'c47023'if edge else 'eda034',n=7)
  pose(first,((i-.5)*.231,0,0),(0,.164 if i else pi/2,.472 if i else .191))
 G('fold')
 for i in range(22):
  u=tau*i/22
  ball(.232*cos(u),.102*sin(u),.02*sin(2*u),.039,.038,.033,'d37653' if i%2 else 'd19662',9,6)
 for i in range(6):
  x=(i-2.5)*.079;r=.079*(1-(x/.269)**2)**.5
  sweep([(x+.012*sin(t*4),r*cos(t),.006+.052*sin(t),.016)for t in (k*tau/12 for k in range(13))],'f0b772',7)
def orchard():
 # A cutaway mature fruit. The wall layers remain concentric and the
 # seed count is controlled by the individual ovules in the lesson.
 G('pericarp')
 def pear(a,r,y=0):
  s=sin(a);k=1-.103*s+.062*cos(a*4)
  return cos(a)*1.122*k*r,y,(s-.144*s**11)*1.267*r
 for c,rows in [('bf4530',[(.023,1.021),(.428,.952),(.76,.765),(.934,.531),(1.001,.175),(1,.006),(.987,-.028)]),('fb8a37',[(.987,-.028),(.964,-.055),(.902,-.068)]),('ffcb70',[(.902,-.068),(.781,-.094),(.611,-.076),(.491,-.043)]),('e9973f',[(.491,-.043),(.408,.051),(.211,.102),(.022,.087)])]:
  ringmesh([[pear(tau*j/84,r,y)for j in range(84)]for r,y in rows],c,True,False)
 for j in range(59):
  a=tau*j/59
  p=pear(a,.546,.001)
  q=pear(a+.073,.879,-.078)
  sweep([(*p,.011),(*pear(a+.038,.728,-.094),.008),(*q,.005)],'ffe38d',6)
 for j in range(6):
  a=tau*j/6
  q=pear(a,.439,-.016)
  sweep([(0,-.074,0,.093),(*pear(a-.077,.232,-.031),.067),(*q,.021)],'ffe498',10)
 sweep([(0,.093,.934,.093),(-.096,.11,1.266,.083),(-.214,.11,1.611,.061)],'745330',13)
 blade((-.136,.077,1.369),(.842,.094,1.601),.213,'498b29',.28,.121,True)
 for k in range(8):
  a=k*tau/8
  blade((0,.113,-1.025),(.241*cos(a),.187*sin(a),-1.185),.063,'8f6d35',a)
 G('kernel')
 droplet(0,0,0,.109,.108,.186,'8c452a',-.117,.17,18)
 droplet(-.021,-.084,.062,.051,.025,.099,'da8c53',.113,.12,14)
 G('islet')
 for i,(r,z,h,c) in enumerate([(.584,-.085,.138,'86543b'),(.633,-.036,.073,'c1884d'),(.663,.021,.074,'7d9c3c'),(.638,.069,.031,'acbd48')]):
  cyl(0,0,z,r,h,c,n=48)
 for i in range(34):
  a=tau*i/34
  ball(.602*cos(a),.602*sin(a),.068,.063,.053,.039,'81ae39' if i%2 else 'c1d046',8,4)
 for i in range(7):
  a=-.304+3.803*i/6
  clump(.536*cos(a),.536*sin(a),.079,.663,i)
  if i in [1,2,6]:flower(.558*cos(a),.558*sin(a),.075,.794,'f8f0e3')
 for j in range(4):rock(.437+j*.037,-.251+j*.124,.091,.074,'b9a383')
 G('pond')
 cyl(0,0,0,.611,.127,'958367',n=52)
 cyl(0,0,.067,.656,.065,'579c9e',n=52)
 cyl(0,0,.107,.619,.026,'61c3c7',n=52)
 for j in range(4):
  a=j*1.338
  cyl(.433*cos(a),.526*sin(a),.131,.141,.011,'5ea547',n=16)
 for j in range(7):
  rock(.544*cos(j*.411),.534*sin(j*.411),.132,.117,'9b8c78')
  if j>1:clump(.541*cos(j*.482),.543*sin(j*.482),.137,1,j)
 G('slideSet')
 bevel(0,0,-.038,1.655,.876,.078,.073,'155069')
 bevel(0,0,.012,1.547,.803,.054,.072,'83c4d1')
 for j in range(3):
  x=(j-1)*.481
  bevel(x,0,.061,.403,.684,.044,.047,'c4ebfa')
  bevel(x,.227,.096,.381,.173,.016,.031,['aa7042','34778e','299670'][j])
  cyl(x,-.061,.119,.119,.042,['9fcf84','7cc6b8','6297c3'][j],n=19)
  for i in range(9):
   a=i*2.4;r=sqrt(i)*.029
   ball(x+r*cos(a),-.061+r*sin(a),.14,.028,.026,.007,'387e78',9,4)
def write():
 plan={}
 for k,title,fn in [('habitat','林地 · 种群与生态系统',habitat),('botany','种子、遗传与调节',botany),('vision','眼球剖面与屈光',vision),('pathway','脊髓反射与传导',pathway),('thorax','循环、气体交换与内脏',thorax),('histology','细胞膜、遗传与微观结构',histology),('orchard','种子切面、生活环境与观察',orchard)]:
  if subset and k not in subset:continue
  start(k);fn();bake(isolated=True)
  items=list(A.collection.objects);n=len(items);cols=4;rows=(n+cols-1)//cols
  for i,ob in enumerate(items):
   center=sum((Vector(p)for p in ob.bound_box),Vector())/8
   scale=2.226/max(ob.dimensions)
   ob.location=Vector(((i%cols-1.5)*2.617,0,((rows-1)/2-i//cols)*2.261))-center*scale
   ob.scale=(scale,)*3
  plan[k]=(title,{'view':[.123,.267,1],'height':0,'parts':[o.name[len(k)+1:] for o in items]})
 publish('生命科学 · 自然笔记',{k:v[0]for k,v in plan.items()},{k:v[1]for k,v in plan.items()},'NaturalHistory.blend','specimens.json','原始部件以局部坐标构建，展柜按收藏分组。课件使用未缩放的模型与交互图表组合。',__file__)
if __name__=='__main__':write()

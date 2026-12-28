"""Museum 4 • Individual studies in anatomy and natural history.
Local Z-up coordinates. Pigmented curved shells, not flat front elevations.
"""
from nature import *
from functools import lru_cache
opal='fdfcf0';darkblue='172d42';sap='56793a'
@lru_cache(maxsize=600)
def glaze(a,b,t):
 return ''.join('%02x'%max(0,min(255,round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t))) for i in [0,2,4])
def blend(a,b,t):return glaze(a,b,round(min(1,max(0,t))*36)/36)
def cubic(a,b,c,d,u):
 v=u*u
 return tuple(.5*(2*y+(-x+z)*u+(2*x-5*y+4*z-w)*v+(-x+3*y-3*z+w)*v*u)for x,y,z,w in zip(a,b,c,d))
def line3(points,n=6):
 a=[points[0]]+points+[points[-1]]
 return [cubic(*a[k:k+4],j/n) for k in range(len(points)-1)for j in range(n)]+[tuple(points[-1])]
def curl(p,r,c,v=None,n=4,b=7):
 """Raised lines taper to keep the silhouettes readable at small scale."""
 if v==None:v=r
 m=line3(p,n)
 sweep([tuple(q)+(max(.00008,r+(v-r)*i/(len(m)-1)),)for i,q in enumerate(m)],c,b)
def quadgrid(rows,c,both=False):
 a=len(rows[0])
 v=[p for row in rows for p in row]
 f=[(j*a+i,j*a+i+1,(j+1)*a+i+1,(j+1)*a+i) for j in range(len(rows)-1)for i in range(a-1)]
 geo(v,f,c,True)
 if both:geo(v,[t[::-1]for t in f],c,True)
def eyeDrop(x,y,z,r,iris='b27a39',front=0):
 # Bone orbit, limbal ring, iris, pupil and a pair of small corneal reflections.
 s=1 if y>=0 else -1
 def disc(u,v,w,d,h,k,c):
  if front:ball(x+s*u*r,y-v*r,z+w*r,d*r,h*r,k*r,c,20 if k>.3 else 9,10 if k>.3 else 5)
  else:ball(x+u*r,y+s*v*r,z+w*r,d*r,h*r,k*r,c,22 if k>.32 else 9,12 if k>.32 else 6)
 disc(0,0,0,1,.45,.983,'302532')
 disc(0,.181,-.026,.886,.39,.845,iris)
 disc(-.105,.324,.009,.617,.366,.688,'091625')
 disc(-.315 if not front else -.32*s,.622,.287,.156,.106,.168,'fffffd')
 disc(.128,.663,-.231,.074,.048,.073,'8fcbe3')
def carp():
 # Smooth body of a common carp. Profile entries carry X, half breadth,
 # half depth and centreline. Scale rows follow this surface, including
 # the taper and curvature on the far side of the fish.
 G('carp')
 profile=[(-1.967,.012,.017,.791),(-1.918,.109,.11,.804),(-1.756,.206,.264,.866),(-1.472,.302,.434,.922),(-1.092,.357,.571,.977),(-.548,.429,.715,1.051),(.124,.396,.629,1.023),(.721,.306,.474,.969),(1.121,.198,.302,.862),(1.412,.139,.223,.846),(1.654,.088,.229,.871),(1.734,.018,.129,.891)]
 def shape(t,a,s=1,lift=0):
  j=min(len(profile)-2,max(0,int(t)))
  x,b,h,z=cubic(profile[max(0,j-1)],profile[j],profile[j+1],profile[min(j+2,len(profile)-1)],t-j)
  return (x,s*((b+lift)*cos(a)),z+(h+lift)*sin(a))
 spec=['fff0c6','ffdea0','f3b56a','d48e47','b37537','897336','456141','284e48']
 for s in [-1,1]:
  for j in range(25):
   c=spec[min(7,int(8*(.5+.49*sin(pi*((j+.5)/25-.5)))))]
   row=[[shape(i/6,pi*((j+u)/25-.5),s) for i in range(67)]for u in (0,.5,1)]
   quadgrid(row if s<0 else row[::-1],c)
 # Scale plates, bevel accent along each free edge, narrow lateral line.
 def inx(x):
  j=next(j for j in range(len(profile)-1)if profile[j+1][0]>=x)
  return j+(x-profile[j][0])/(profile[j+1][0]-profile[j][0])
 for s in [-1,1]:
  for j in range(-4,5):
   c=['ffdb91','ffcf78','faba59','eda343','d88f37','ba8336','89863d','587246','335d47'][j+4]
   for i in range(15):
    x=-1.061+.1755*i+.081*(j%2)
    if (j and x< -1.108+.015*abs(j)) or x>1.432-.031*abs(j)**2:continue
    a=j*.217+.037*cos(i*.31)-.035
    def pp(u,v):
     return shape(inx(x+.105*u),a+.167*v,s,.009+.014*(.5+.5*u)+.022*(1-u*u-v*v))
    grid=[[pp(q*cos(t),q*sin(t)) for t in (k*tau/12 for k in range(13))] for q in (.05,.64,1)]
    col=blend(c,'fff0b4',.052*((j*13+i*17)%4))
    quadgrid(grid if s>0 else grid[::-1],col)
    pts=[pp(.994*cos(u),.994*sin(u))for u in (-1.41,-.84,-.3,.26,.81,1.401)]
    sweep([v+(.008,) for v in pts],blend(c,'fff0aa',.588),5)
  for i in range(27):
   x=-1.15+.091*i
   ball(*shape(inx(x),.025+.014*cos(i*.37),s,.047),.0104,.004,.009,'845124',7,4)
  # Raised gill cover, cheek and snout.
  edge=[(-1.293,s*.218,1.293),(-1.144,s*.342,1.132),(-1.041,s*.379,.856),(-1.12,s*.294,.635),(-1.361,s*.109,.483)]
  curl(edge,.031,'743c2d',.019)
  curl([(x-.036,y+.011*s,z)for x,y,z in edge],.025,'f3c679',.018)
  eyeDrop(-1.572,s*.289,1.063,.125,'eca445')
  curl([(-1.778,s*.154,1.056),(-1.799,s*.147,1.019),(-1.769,s*.199,.976)],.016,'8c6b38',.013)
  curl([(-1.971,.008*s,.808),(-1.913,.141*s,.79),(-1.817,.179*s,.745),(-1.694,.241*s,.757)],.018,'6b3326',.007)
  curl([(-1.877,.148*s,.742),(-1.843,.193*s,.612),(-1.747,.207*s,.559)],.019,'d99241',.003)
 ball(-1.93,0,.761,.069,.127,.046,'d88943',17,9)
 def fin(p1,p2,shade,n=15):
  A=line3(p1,4);B=line3(p2,4)
  def v(u,t):
   k=u*(len(A)-1);j=min(int(k),len(A)-2)
   a=Vector(A[j]).lerp(Vector(A[j+1]),k-j)
   b=Vector(B[j]).lerp(Vector(B[j+1]),k-j)
   vec=a.lerp(b,t);vec.y+=sin(u*3*pi)*.026*t
   return tuple(vec)
  quadgrid([[v(i/(n*2),t/6) for i in range(n*2+1)]for t in range(7)],shade,True)
  for j in range(n+1):
   q=j/n
   curl([v(q,h) for h in (0,.33,.726,1)],.019 if j==0 else .012,blend(shade,'ffba59',.655),.004,3,6)
  curl([v(j/n,1)for j in range(n+1)],.018,blend(shade,'94360b',.38),.008,2,6)
 fin([(-.982,0,1.484),(-.641,0,1.66),(.155,0,1.597),(.941,0,1.158)],[(-.622,0,2.204),(-.343,0,2.12),(.396,0,1.742),(.997,0,1.307)],'b65125',19)
 fin([(1.559,0,.699),(1.476,0,.809),(1.511,0,.876),(1.508,0,.94),(1.523,0,1.047)],[(2.353,-.061,.276),(2.195,-.111,.578),(2.086,-.098,.876),(2.21,-.003,1.203),(2.427,.037,1.657)],'d96124',19)
 fin([(.292,0,.49),(.494,0,.437),(.747,0,.495)],[(.438,0,.126),(.733,0,.204),(.89,0,.373)],'bb531e',9)
 for s in (-1,1):
  fin([(-1.089,s*.334,.847),(-1.065,s*.318,.717),(-1.107,s*.299,.669)],[(-.337,s*.64,.467),(-.438,s*.597,.338),(-.673,s*.492,.372)],'e27830',11)
  fin([(-.476,.146*s,.466),(-.384,.179*s,.363),(-.291,.197*s,.415)],[(-.205,s*.282,.094),(.007,.343*s,.132),(.119,.284*s,.277)],'e18337',7)


def plume(a,b,w,h,c,curve=(0,0,.025),crease=False):
 """An individual asymmetrically cambered barb sheet, with a central rachis."""
 a,b=Vector(a),Vector(b)
 length=b-a;u=length.normalized()
 axis=u.cross(Vector((0,0,1))).normalized()
 if axis.length<.001:axis=u.cross(Vector((0,1,0))).normalized()
 normal=axis.cross(u).normalized()
 def p(f,t):
  v=sin(pi*f)**.664
  return a.lerp(b,f)+Vector(curve)*v+w*t*axis*(.017+v*(.809+.28*f))+normal*((1-abs(t)**1.31)*h*v)
 rows=[[p(i/11,t)for t in (-1,-.6,-.087,.087,.615,1)]for i in range(12)]
 quadgrid(rows,c,True)
 if crease:
  curl([tuple(p(i/7,0)+normal*.004)for i in range(8)],w*.042,blend(c,'8bacc5',.416),.001,2,5)
def swallow():
 G('swallow')
 # Breast, bib, crown and folded feet. Facing to the left. The curved outer
 # tail feathers and progressively shorter primary feathers define the span.
 droplet(.008,0,.816,.839,.319,.371,'164263',.234,0,30)
 droplet(-.133,0,.689,.604,.306,.274,'eeecdb',.28,0,32)
 droplet(-.557,0,1.048,.337,.313,.314,'1c4369',.129,0,32)
 droplet(-.693,0,.94,.272,.277,.195,'c7572d',.283,0,32)
 droplet(-.794,0,1.194,.131,.217,.095,'d36133',.32,0,22)
 for s in [-1,1]:
  eyeDrop(-.724,.269*s,1.096,.069,'6c5547')
  for i in range(6):
   q=.04*i
   curl([(-.619+q,.289*s,1.14),(-.569+q,.31*s,1.053),(-.473+q,.273*s,1.033)],.008,'4f8393',.001)
  for i in range(13):
   u=i/12
   p=(-.256+.519*u,s*.136,.877-u*.179)
   q=(.675+.25*u+.1*sin(5*u),s*(2.044-1.456*u),1.804-.938*u+.192*cos(3.31*u))
   plume(p,q,.122+.035*u,.04,['183655','204567','26517b'][i%3],(-.117,.031*s,.186),True)
  for i in range(12):
   u=i/11
   p=(-.339+.316*u,.086*s,.945)
   q=(-.011+.648*u,s*(1.213-.687*u),1.713-.719*u)
   plume(p,q,.12,.047,['26608b','215079','2c6593'][i%3],(-.095,.011*s,.228),True)
  for i in range(8):
   u=i/7
   plume((-.203+.19*u,.123*s,1.02),(-.126+.505*u,.745*s,1.519-.397*u),.115,.057,blend('203c59','2e6687',u),(-.089,0,.069),False)
  # Long outer rectrices define a swallow's forked tail.
  for i in range(7):
   u=i/6
   a=(.48,.116*s*u,.716)
   b=(1.239+.755*u**2,.661*s*u,.663-.172*u**1.6)
   plume(a,b,.102-.017*u,.022,['143c60','194866','2d5675'][i%3],(0,-.072*s,-.044),True)
   if i in (2,3,4,5):
    d=Vector(a).lerp(Vector(b),.618)+Vector((0,-.067*s,-.014))
    ball(*d,.075,.031,.006,'dce9e5',11,6,a=s*.4)
  curl([(.116,.102*s,.471),(.248,.161*s,.417),(.334,s*.192,.424)],.024,'684531',.016)
  for i in range(3):
   curl([(.324,.189*s,.418),(.394,.161*s+i*.024,.411),(.397,.182*s+i*.018,.444)],.012,'332726',.004)
 for z,c,r in [(1.047,'202730',.087),(.996,'4a3830',.051)]:
  i=cursor()
  tube((-.84,0,0),(-1.232,0,-.014),r,c,.008,19)
  pose(i,(0,0,z))
 curl([(-1.197,.005,1.034),(-1.008,-.064,1.022),(-.872,-.128,1.014)],.011,'e38e33',.006)
def chiroptera():
 G('bat')
 droplet(0,0,.914,.293,.233,.558,'633b33',0,0,24)
 ball(0,-.019,1.365,.332,.251,.273,'8f6042',25,14)
 droplet(0,-.169,.942,.219,.164,.429,'ba8352',0,0,22)
 for s in [-1,1]:
  # Limb bones converge on the wrist. The membrane is strung between
  # fingers. Its transverse curvature is computed inside each fan cell.
  lines=[
   [(.191,1.282),(.504,1.527),(.905,1.987),(1.591,1.77),(2.391,1.158)],
   [(.114,1.186),(.483,1.411),(.894,1.952),(1.369,1.433),(1.712,.814)],
   [(.142,1.092),(.403,1.362),(.852,1.923),(1.109,1.392),(1.047,.617)],
   [(.128,1.013),(.421,1.339),(.809,1.879),(.711,1.264),(.555,.573)],
   [(.116,.978),(.331,1.231),(.672,1.674),(.357,1.006),(.181,.49)]
  ]
  def p(x,z,d=0):return (.977*x*s,.12*sin(x*3.03)-.116*x+d,z)
  edge=lines[0][-1]
  wrist=p(.88,1.948)
  def ray(a,t):
   x,z=a[-1]
   v=Vector(wrist).lerp(Vector(p(x,z)),t)
   return v+Vector((s*.033,.087,.079))*sin(t*pi)
  for i in range(4):
   def wing(t,q):
    return ray(lines[i],t).lerp(ray(lines[i+1],t),q)+Vector((s*.018,.139*t,.201*t*t))*sin(pi*q)
   rows=[[wing(.003+u*.997/14,j/11)for j in range(12)] for u in range(15)]
   quadgrid(rows,['734039','885141','7e4438','975840'][i],True)
   curl([tuple(v) for v in rows[-1]],.015,'472827',.012,2)
   for j in range(1,7):
    q=j/7
    curl([tuple(wing(.08+t*.82/7,q+.045*sin(t*.77)) +Vector((0,-.007,0))) for t in range(8)],.005,'60362c',.002,2,5)
  # Propatagium and forearm.
  quadgrid([[p(.14+.723*u/12,1.195+.719*u/12+v*.054*sin(pi*u/12)) for u in range(13)]for v in [0,1]],'b36c46',True)
  quadgrid([[Vector(p(.169,.513+t*1.363/13)).lerp(Vector(p(.846,1.93)),t/13).lerp(ray(lines[-1],1-t/13),u/6)+Vector((0,.079*sin(pi*u/6),0)) for u in range(7)] for t in range(14)],'82422e',True)
  for j,L in enumerate(lines):
   curl([tuple(ray(L,q/6))for q in range(7)],.039 if j==0 else .028,'bb8a65',.011)
  curl([p(.181,1.196),p(.487,1.476),wrist],.058,'a27751',.033)
  curl([wrist,p(.826,2.072),p(.799,2.151),p(.746,2.119)],.023,'543728',.0027)
  ball(*wrist,.047,.048,.047,'ce9866',17,8)
  # Ears with raised rims and inset pink conchae.
  ring=[(.157,1.468),(.165,1.634),(.236,1.796),(.354,1.902),(.431,1.874),(.448,1.698),(.397,1.561),(.269,1.459),(.157,1.468)]
  q=line3(ring,4)
  def ear(a,t):return(s*(.279+(a[0]-.279)*t),-.039-.104*t*t,.09+.944*(1.662+(a[1]-1.662)*t))
  quadgrid([[ear(a,t)for a in q] for t in (.02,.18,.49,.83,1)],'d5816c',True)
  curl([ear(a,1)for a in q],.034,'81513a',.036,2,8)
  ball(.119*s,-.194,1.355,.075,.083,.086,'251d22',15,11)
  eyeDrop(.136*s,-.254,1.369,.071,'7e5e32',1)
  ball(.064*s,-.233,1.283,.109,.055,.066,'ba8658',19,9)
  ball(.044*s,-.303,1.293,.043,.034,.03,'392226',16,7)
  curl([(.123*s,.057,.714),(.216*s,.034,.415),(.265*s,-.029,.277)],.062,'674332',.034)
  for j in range(4):curl([(.262*s,-.037,.301),((.23+.03*j)*s,-.061,.217),((.246+.028*j)*s,-.085,.231)],.013,'3c2626',.004)
def penguin():
 G('penguin')
 # The dark dorsum, pale belly, ear patches, webbing and flattened wings
 # are authored as distinct surfaces on a continuous tapered torso.
 rows=[(.04,.04,.039),(.113,.422,.312),(.39,.612,.501),(.872,.683,.535),(1.37,.611,.476),(1.799,.532,.431),(2.014,.464,.382),(2.211,.367,.289),(2.344,.161,.139),(2.357,.01,.009)]
 P=line3(rows,5)
 def pt(i,t,u=0):
  z,w,d=P[i]
  return (max(.003,w+u)*sin(t),-.12*(z/2.38)**2-(d+u)*cos(t),z)
 ringmesh([[pt(i,j*tau/48)for j in range(48)]for i in range(len(P))],'1c2f43',True)
 for s in [-1,1]:
  for j in range(3):
   grid=[]
   for i in range(6,32):
    f=(i-6)/25
    ang=.034+1.353*sin(f*pi)**.432
    p=[pt(i,s*ang*(.332*j+.332*v/11),.006)for v in range(12)]
    grid.append(p if s>0 else p[::-1])
   quadgrid(grid,[opal,'f3f5ef','e2e7e3'][j])
  # Golden ear and shoulder markings follow the head.
  q=[]
  for i in range(17,35):
   u=(i-17)/17
   a=.569+.368*math.tanh(7*(u-.336))
   q.append([pt(i,(a-(v/11)*.386*(sin(pi*u)**.65+.027))*s,.013)for v in range(12)])
  quadgrid(q if s<0 else q[::-1],'ffb139',True)
  eyeDrop(.228*s,-.435,1.991,.079,'475869',1)
  sweep([(.313*s,-.008,1.667,.063),(.548*s,-.007,1.45,.127),(.681*s,-.022,1.129,.128),(.794*s,-.121,.698,.083),(.839*s,-.123,.492,.013)],'183046',22)
  for i in range(3):
   x=.296*s
   y=-.54+.098*abs(i-1)
   foot=[(x,-.024,.149),(x+s*.137*(i-1),y,.061),(x+s*.161*(i-1),y-.057,.05)]
   curl(foot,.067,'dd8926',.038)
   if i<2:
    quadgrid([[(x,-.046,.109),(x+.03*s,-.046,.109)],[(x+s*.144*(i-1),y,.061),(x+s*.144*i,-.551+.089*abs(i),.071)]],'ef9b26',True)
   curl([foot[-1],(foot[-1][0],y-.09,.05),(foot[-1][0],y-.118,.025)],.028,'402827',.004)
 tube((0,-.441,1.863),(0,-.931,1.771),.139,'242834',.017,28)
 for s in [-1,1]:
  curl([(.101*s,-.497,1.795),(.056*s,-.726,1.771),(.009*s,-.904,1.763)],.036,'f2a01c',.008,6,8)


def brainstudy():
 """Continuous cerebral hemispheres. The main lobular furrows are grooves
 in the surface itself, so a lateral view never breaks into separate tubes."""
 G('cerebrum')
 def sp(z,p):return math.copysign(abs(z)**p,z)
 def sq(v,k=1):return exp(-min(60,(v/k)**2))
 def cortex(a,v,s,raiseBy=0):
  u=sp(cos(a)*cos(v),.885);w=sp(sin(a)*cos(v),.794);k=sp(sin(v),.867)
  x=1.706*u
  y=.478+.474*w
  z=.432+1.038*k-.128*u-.242*u*u+.179*sq(u-.45,.412)*max(-k,0)*1.3+.132*sq(u+.8,.441)
  # The lateral sulcus and an undulating central sulcus sit inside
  # a coarser pattern of long directional folds.
  s0=.162*s
  X=x+.115*cos(z*6+y*7)+.062*sin(x*4.3-z*7.41)+.056*sin(z*10.3+2.3*y)
  Z=z+.084*cos(x*8.8-2.914*y)+.041*sin(11*x-7*z)+.017*sin(12*y+7*z)
  Y=y+.083*sin(z*7+3*x)+.041*cos(x*5.319+z*9.6)
  c1=sin(4.8*X+2.45*Y+s0+1.55*sin(1.84*Z+.56*X)+.48*cos(Y*5+5*Z))+.497*cos(6.67*Z+1.19*Y)+.28*sin(4.55*Y-4.41*Z+2*X)
  c2=cos(8.33*Z-2.54*Y+.752*sin(4.235*X+9.6*Y)+s0)+.728*cos(5.38*X+5.04*Y)+.42*sin(10.73*Y-1.54*Z)
  c3=sin(7.53*Y+4.05*X+2.341*Z)+.64*cos(9.096*X+2.257*Z+Y)+.16*sin(X*15.4)
  primary=sq(c1,.329)
  secondary=sq(c2,.353)*(.65+.23*sin(3.58*x+1.53*z))
  part=max(0,min(1,2.5*(1.076-abs(x-.12))))*max(0,min(1,5*(y-.426)))
  sylvian=sq(z-(.326+.245*x+.063*cos(5*x)+.028*cos(10*x)),.056)*part
  central=sq(x-.26+.358*z+.053*sin(z*9)+.025*cos(z*17),.078)*max(0,min(1,6*(z-.521)))
  groove=max(primary,secondary,.462*sq(c3,.213),sylvian,central)
  small=.007*sin(29*z+3*y)*sin(19*x-5*y)+.003*sin(36*x+20*z)*cos(32*y+4*z)
  r=.068-.129*groove-.031*max(sylvian,central)+small+.029*sin(z*4+c1)*cos(3.511*Y)+raiseBy
  dy=r*w*(1 if w>=0 else max(0,1+w))
  return (x+u*r,s*(y+dy+.014),z+r*k)
 for s in [-1,1]:
  rows=[[cortex(tau*i/173,(j/88-.5)*pi*.998,s) for i in range(173)] for j in range(89)]
  ringmesh(rows if s>0 else rows[::-1],'eb8c7f',True)
  # Tapered vessels follow, rather than cut across, the folded cortex.
  for i in range(3):
   for j in [-1,1]:
    def branch(t):
     return (1.27+.337*i+.321*sin(2.21*t+i*2.03)+j*.215*t,.026+.734*t-.414*i+.22*cos(2.16*t+i))
    pts=[cortex(*branch(n/30),s,.014)for n in range(31)]
    curl(pts,.011,'c64c49'if j==1 else'b56c7c',.003,2,5)
    for a,q in enumerate([.23,.552,.716]):
     path0=[]
     for b in range(13):
      h=b/12
      u,v=branch(q+h*.072)
      path0.append(cortex(u+j*h*.161,v+h*.167+.023*sin(h*5),s,.01))
     curl(path0,.007,'bd5344' if j==1 else 'aa6378',.001,2,5)
 G('cerebellum')
 for s in [-1,1]:
  def bed(a,u):
   rib=1-.14*abs(sin(19*u+1.6*cos(3*a)+.4*sin(9*a)))**7-.021*cos(11*a)
   return(.983+.697*cos(a)*cos(u)*rib,s*(.287+.388*sin(a)*cos(u)*rib),-.569+.482*sin(u)*rib-.058*cos(a))
  rows=[[bed(i*tau/68,(j/92-.5)*pi*.999)for i in range(68)]for j in range(93)]
  ringmesh(rows if s>0 else rows[::-1],'d67f56',True)
 G('stem')
 sweep(line3([(-.19,0,-.056,.341),(.074,0,-.372,.369),(.376,0,-.604,.37),(.478,0,-.981,.252),(.503,0,-1.572,.167)],5),'e6ab6f',26)
 for s in [-1,1]:
  for j in range(3):sweep(line3([(.357,.122*s,-.709-.219*j,.076),(.14,.221*s,-.748-.244*j,.06),(-.061,.319*s,-.951-.219*j,.022)],5),'edc376',12)
  for j in range(5):
   curl([(.166,.264*s,-.596-.023*j),(.304,.361*s,-.57-.032*j),(.524,.297*s,-.473-.055*j)],.011,'eec680',.009)
def auricle():
 G('pinna')
 outer=[(-1.747,-.047,-.576),(-1.841,-.043,-.89),(-2.04,-.059,-1.014),(-2.254,.019,-.92),(-2.359,.046,-.557),(-2.641,.016,-.093),(-2.723,.034,.588),(-2.55,.128,1.033),(-2.176,.093,1.218),(-1.82,.065,1.133),(-1.594,.002,.844),(-1.619,-.037,.524),(-1.724,-.086,.167),(-1.762,-.064,-.299),(-1.747,-.047,-.576)]
 pts=line3(outer,6)[:-1];o=Vector((-2.046,.211,.108))
 rows=[]
 for d,z in [(.016,.113),(.42,.225),(.866,.184),(1,.015),(1.014,-.037),(.986,-.12),(.85,-.107),(.606,-.127),(.403,-.074),(.249,-.091),(.012,.116)]:
  rows.append([o.lerp(Vector(p),d)+Vector((0,z,0))for p in pts])
 ringmesh(rows,'e98969',True)
 curl(outer[0:13],.089,'fba381',.081,7,14)
 p=[(-1.832,-.137,.751),(-2.107,-.183,.953),(-2.405,-.127,.893),(-2.535,-.205,.512),(-2.311,-.164,.306),(-2.24,-.212,-.154),(-2.087,-.189,-.396),(-1.942,-.172,-.431)]
 curl(p,.081,'ffb189',.092,7,16)
 curl([(-2.42,-.11,.828),(-2.33,-.178,.639),(-2.306,-.162,.312)],.053,'fda580',.081,9,12)
 ball(-1.799,-.184,.029,.161,.143,.213,'feae7e',22,10)
 ball(-2.061,-.034,-.812,.217,.149,.236,'ffa581',21,12)
 G('canal')
 center=[(-1.998,-.089,.048),(-1.626,-.044,.019),(-1.269,.071,.099),(-.961,.066,.024),(-.516,.055,.072)]
 for h,col in [(.265,'f98b74'),(.19,'ffe3b0')]:
  rows=[]
  for x,y,z in line3(center,6):
   rows.append([(x,y+h*cos(a)*.581,z+h*sin(a))for a in np.linspace(-2.016,2.112,26)])
  quadgrid(rows,col,True)
  for s in (0,-1):curl([q[s]for q in rows],.027,col,.026,2)
 G('eardrum')
 droplet(-.506,0,.091,.043,.364,.319,'da6d7b',-.207,n=26)
 for v in np.arange(15)*tau/15:
  q=(-.516-.059*sin(v),.325*cos(v),.095+.282*sin(v))
  curl([(-.553,-.01,.067),q],.006,'ffbe96',.002,6,5)
 G('ossicles')
 ball(-.155,-.046,.453,.162,.137,.162,'fff0cf',21,14)
 sweep(line3([(-.441,-.138,-.044,.046),(-.415,-.166,.227,.072),(-.246,-.117,.282,.055),(-.163,-.089,.388,.091)],3),'ffeecc',13)
 sweep(line3([(-.077,-.026,.499,.067),(.167,-.023,.538,.126),(.288,-.017,.431,.104),(.294,-.044,.22,.051),(.446,-.031,.12,.04)],5),'ffe4b6',15)
 ball(.461,-.031,.124,.06,.075,.064,'ffeda7',15,8)
 for s in [-1,1]:curl([(.452,-.032,.119),(.569,-.036,.108+s*.092),(.694,-.035,.117+s*.111)],.027,'fff7d2',.019,7)
 tube((.694,-.032,.011),(.694,-.031,.238),.042,'ffd28c',n=16)

def envelope(meridian,c,n=32,steps=6,axis=0):
 """Profile in x, y0, z0, radius-y and radius-z, or in z, x0,y0,rx,ry."""
 def pt(k,s,p,d,h,a):
  return (k,s+d*cos(a),p+h*sin(a)) if not axis else (s+d*cos(a),p+h*sin(a),k)
 ringmesh([[pt(*p,j*tau/n)for j in range(n)] for p in line3(meridian,steps)],c,True)
def grasshopper(adult):
 G('hopper' if adult else 'nymph')
 # The dihedral of the tegmina leaves the hind legs and the abdominal
 # spiracles visible below the leading edge of the forewing.
 c='839632';fresh='95b441'
 for j in range(10):
  a=j/10
  x=-.169+1.599*a
  r=.256-.219*a*a
  envelope([(x-.124,0,.728+.16*a,.615*r,.707*r),(x-.113,0,.748+.144*a,.71*r,.864*r),(x+.064,0,.75+.175*a,.86*r,.93*r),(x+.124,0,.764+.146*a,.77*r,.871*r)],blend('65812c','c39936',.58*a),17,2)
  for s in [-1,1]:
   ball(x+.014,.794*r*s,.731+.133*a,.033-.009*a,.015,.024,'e4ce76',8,5)
   ball(x+.01,.829*r*s,.732+.133*a,.017,.018,.013,'5b5128',8,5)
 # Thick pronotum with a raised, shield-like dorsal carina.
 envelope([(-.797,0,.837,.115,.126),(-.666,0,.797,.222,.256),(-.448,0,.78,.249,.261),(-.229,0,.803,.279,.279),(-.135,0,.833,.22,.228)],'648723')
 curl([(-.735,0,1.018),(-.461,0,1.06),(-.211,0,1.098)],.026,'d3c75c',.017,4)
 envelope([(-1.106,0,.699,.038,.09),(-1.039,0,.828,.182,.233),(-.909,0,.859,.244,.267),(-.767,0,.808,.228,.227),(-.677,0,.782,.153,.162)],'8ead39',27,4)
 for s in [-1,1]:
  # Compound eye, labrum, antenna, maxillary palp
  ball(-.923,s*.188,.946,.126,.093,.144,'473223',19,12)
  ball(-.93,s*.211,.948,.115,.088,.135,'93531e',21,13)
  for j in range(4):
   a=(j-1.5)*.037
   curl([(-1.029,s*.207,.965+a),(-.953,s*(.298-1.95*a*a),.969+a),(-.849,s*.254,.948+a)],.008,'c5792a',.005,4,5)
  ball(-.987,s*.286,1.001,.021,.011,.028,'fff5c7',10,7)
  ball(-1.063,s*.116,.639,.078,.068,.11,'91743b',14,9)
  curl([(-1.016,s*.132,.624),(-1.002,s*.177,.545),(-1.14,s*.183,.507)],.026,'cf9b44',.017)
  ant=[(-1.011,s*.094,.976),(-1.151,s*.131,1.148),(-1.478,s*.256,1.363),(-1.805,s*.367,1.453)]
  curl(ant,.021,'886122',.009,6)
  for j in range(2,17,2):
   p=line3(ant,6)[j]
   ball(*p,.021-j*.0006,.021-j*.0006,.021-j*.0006,'574024',7,4)
  for i,k in enumerate([-.65,-.486,-.166]):
   curl([(k,s*.148,1.019),(k-.018,s*.252,.841),(k+.044,s*.212,.674)],.011,'8fa633' if i==1 else 'd8d168',.009)
  for j,x in enumerate([-.677,-.368,-.069]):
   end=(x+[-.269,.043,.847][j],s*(.368+.039*j),[.518,.564,1.289][j])
   foot=(x+[-.247,.196,.584][j],s*(.56+.049*j),.127)
   joint=(x,.195*s,[.679,.689,.776][j])
   if j!=2:
    tube(joint,end,.066,'6d8a26',.049)
   else:
    beam=Vector(end)-Vector(joint);a=beam.normalized()
    b=Vector((-a.z,0,a.x)).normalized();d=a.cross(b)
    def pt(u,v,w):return Vector(joint)+u*beam+w*d+v*b
    ringmesh([[pt(u,-r*cos(t),-r*.527*sin(t))for t in (j*tau/20 for j in range(20))]for u,r in line3([(0,.051),(.14,.139),(.39,.152),(.75,.119),(.954,.066),(1,.042)],4)],'a8ba41',True)
    for side in [-1,1]:
     for q in range(9):
      u=.107+.079*q;r=.162-.198*(u-.39)**2
      curl([pt(u,.77*r,side*.29*r),pt(u+.062,.02,side*.499*r),pt(u+.052,-.062,side*.444*r)],.01,'69832f',.004,2,5)
     curl([pt(u,.009,side*.522*(.162-.197*(u-.39)**2))for u in [.07,.3,.51,.829]],.012,'e7d975',.006,3,6)
   ball(*end,.056,.048,.062,'714029',11,7)
   tube(end,foot,.039 if j<2 else .052,('96a62f'if j<2 else'b97529'),.024,12)
   if j==2:
    for h in range(11):
     q=Vector(end).lerp(Vector(foot),.135+.068*h)
     tube(q,q+Vector((.066,.027*s,.019)),.015,'6f4a29',.002,6)
   curl([foot,(foot[0]-.019,s*abs(foot[1]),.063),(foot[0]-.17,foot[1]+.024*s,.069),(foot[0]-.243,foot[1]+.014*s,.047)],.031,'79622a',.009)
  def wing(u,v,h=0):
   w=(.095*(1-u)**.35+.1*sin(pi*u)**.74)
   return (-.163+(1.757 if adult else .592)*u,s*(.058+.177*(1-u)**.64+.039*sin(u*pi)-v*.108+h),.951+.094*u+w*v*.751+.061*sin(u*pi))
  quadgrid([[wing(u/19,v/3)for v in range(-3,4)]for u in range(20)],'8eac38' if adult else'8ca643',True)
  for v in [-.977,-.542,.02,.488,.964]:
   curl([wing(u/7,v,.006)for u in range(8)],.012 if abs(v)>.8 else .009,'cfcd59',.003,3,6)
  if adult:
   for i in range(18):
    u=i*.049
    curl([wing(u+.052*b,v,.003)for b,v in enumerate([-.87,-.2,1])],.0049,'63772b',.002,2,4)
def arachnid():
 G('spider')
 c='48291d'
 ball(.506,0,.548,.613,.481,.479,'8c502a',36,21)
 ball(-.349,0,.451,.444,.421,.322,'5e3423',24,13)
 for s in [-1,1]:
  # pattern follows the surface of the abdomen, chelicerae and pedipalps
  def tex(a,b,l=.007):
   return (.506+.613*sin(a),s*(.481+l)*cos(a)*sin(b),.548+(.479+l)*cos(a)*cos(b))
  for j in range(8):
   u=-.795+j*.194
   curl([tex(u+.059,.071),tex(u-.094,.411),tex(u+.058,.671),tex(u-.052,1.099)],.047 if j%2 else .023,'67412d',.009,4,8)
   p=tex(u,.168)
   ball(*p,.063,.049,.028,'eac58c',10,5)
  curl([(-.741,.139*s,.37),(-.84,.123*s,.325),(-.867,.072*s,.214)],.071,'312323',.021)
  curl([(-.601,.174*s,.401),(-.811,.318*s,.413),(-.975,.231*s,.326)],.052,'7d4d2f',.029)
  for j in range(4):
   x=-.631+j*.217;b=j-1.5
   p=[(x,.166*s,.45),(x+.084*b,.479*s,.593),(x+.345*b,(.819-.118*abs(b))*s,.796+.114*sin(j)),(x+.51*b,(1.17-.155*abs(b))*s,.483),(x+.57*b,(1.305-.205*abs(b))*s,.22),(x+.61*b,(1.36-.192*abs(b))*s,.065)]
   for k,(a,t) in enumerate(zip(p,p[1:])):
    r=[.076,.069,.062,.049,.033][k]
    tube(a,t,r,c,.84*r if k!=4 else .01)
    short=Vector(a).lerp(Vector(t),.245)
    tube(a,short,1.055*r,'c18b48',r,n=9)
    ball(*a,r*1.113,r*1.18,r*1.08,'4a2e24',10,6)
    if k in [1,2,3]:
     for h in range(7):
      v=Vector(a).lerp(Vector(t),.143+.121*h)
      tube(v+Vector((.87*r*(-1)**h,0,.258*r)),v+Vector((.09*(-1)**h,.083*s,.048)),.006,'8a6740',.0008,4)
  for i,(x,y,z,r) in enumerate([(-.697,.099,.602,.086),(-.609,.231,.608,.059),(-.702,.145,.466,.039),(-.51,.321,.6,.043)]):
   ball(x,y*s,z,r*1.1,r,r,'bf8532',11,8)
   ball(x-.036,y*s,z,r,r*.87,r,'171e24',11,8)
   ball(x-r*.781-.036,y*s,z+r*.39,r*.213,r*.19,r*.216,'fffbdf',8,5)
def jellyfish():
 # Coronal margin and four folded oral arms. The channels fork under the
 # bell and terminate at the ring canal. Separate segments of the rim give
 # the base of each tentacle a small scalloped silhouette.
 G('medusa')
 def surf(a,u,q=.0):
  r=(.872+.026*u**4*cos(24*a))*sin(u*1.565)
  return (r*cos(a),r*sin(a),1.107+.751*cos(u*1.565)+q+.026*cos(24*a)*u**5)
 ringmesh([[surf(tau*j/144,u/18)for j in range(144)]for u in range(18,0,-1)]+[[(.004*cos(tau*j/144),.004*sin(tau*j/144),1.858) for j in range(144)]],'9fddef',True,True)
 for i in range(4):
  a=tau*i/4+.785
  path1=[surf(a+.345*sin(h),.264+.098*cos(h),.007) for h in [-2.4+j*.178 for j in range(28)]]
  curl(path1,.043,'a576be',.032,2)
  curl([surf(a,.091+.104*j,.008) for j in range(10)],.022,'8693d6',.011,3)
  for sign in [-1,1]:
   curl([surf(a+sign*(.21+j*.061),.407+.098*j,.008) for j in range(7)],.011,'e3f4ff',.005,3,5)
  points=[]
  for j in range(40):
   u=j/39;b=a+.427*sin(tau*u*1.48+i*.19)+.171*u;rad=.229-.091*u+.028*sin(u*9-i)
   p=Vector((rad*cos(b),rad*sin(b),1.138-1.216*u))
   w=.094*(1-.756*u)
   points.append([p+Vector((cos(b+pi/2),sin(b+pi/2),0))*t*w+Vector((cos(b),sin(b),.16))*w*(.57*t*t*sin(u*37+i)+.17*cos(u*28))for t in [-1.24,-.711,0,.711,1.24]])
  quadgrid(points,'ae76ba',True)
  for j in [0,2,4]:
   curl([line[j] for line in points],.016 if j!=2 else .056,'dfb5f2' if j!=2 else '8551a2',.006,1)
 for i in range(24):
  a=tau*i/24;P=surf(a,1)
  ball(*P,.043,.04,.045,'73b3d7',10,6)
  def tent(u,r=.875):
   k=a+.071*sin(u*10+.92*i)+.029*sin(u*17-.71*i)
   return (cos(k)*r*(1-.238*u),sin(k)*r*(1-.239*u),P[2]-(.93+.146*sin(1.961*i))*u)
  curl([P]+[tent(j/16) for j in range(1,17)],.026,'9a83d1' if i%3 else '508fb4',.003,2)
  curl([surf(a,.098+.099*j,.004)for j in range(10)],.012,'efe3ff' if i%2 else '81bfdd',.007,3,5)
  for j in range(2):
   k=a+tau/24*(.35+.28*j)
   curl([surf(k,.647+.088*j,.005)for j in range(5)],.008,'5fa6cb',.005,3,5)
  for j in range(7):
   x,y,z=surf(a+.08*cos(i*1.65+j*2.4),.141+.86*((j*.75+.021*i)%1))
   r=.008+.009*(1+sin(i*3+j*1.37))*.5
   ball(x,y,z,r,r,r,'f9fbff',7,4)
 for u,c in [(1,'a181cd'),(.963,'dcdefc')]:
  curl([surf(tau*j/144,u,.006)for j in range(145)],.026 if u==1 else .009,c,n=1)

def newt():
 # Scaled and clawed lizard, legs angled away from the trunk.
 G('lizard')
 path1=[(-1.424,0,.463,.083,.053),(-1.206,0,.497,.219,.149),(-.911,.002,.539,.278,.201),(-.696,.008,.485,.243,.172),(-.557,.012,.458,.249,.18),(-.288,.011,.436,.348,.266),(.151,.003,.401,.369,.252),(.663,.004,.326,.245,.174),(.849,.011,.289,.186,.164),(1.154,.069,.194,.147,.12),(1.744,.24,.133,.077,.083),(2.182,.127,.108,.041,.044),(2.589,-.17,.061,.004,.009)]
 envelope(path1,'496939',36,5)
 coords=line3(path1,5)
 for s in [-1,1]:
  def pt(ii,a,h=.008):
   x,y,z,w,d=coords[ii]
   return (x,y+s*(w+h)*sin(a),z+(d+h)*cos(a))
  for j in range(9):
   curl([pt(k,.242+.188*j+.057*sin(k*.273+j*.667)) for k in range(9 if j>3 else 4,57,2)],.008 if j%2 else .006,['b9ae5a','638840','dbbd58','6d902e','47733b','89b548','566b29','e1b552','d6bc82'][j],.003,n=2,b=5)
  for k in range(16,47):
   for m in range(5):
    a=.264+m*.477+.144*sin(2.875*k)
    x,y,z=pt(k,a,.01)
    r=1.13-(k-14)*.019
    ball(x,y,z,.039*r,.019*r,.022*r,['789440','daa545','57752d','486637','849b43','92af39'][(k+m*23)%6],8,5)
  eyeDrop(-1.031,.237*s,.589,.077,'e8b832')
  ball(-1.351,.123*s,.506,.027,.019,.022,'273322',10,6)
  curl([(-1.416,.077*s,.444),(-1.241,.209*s,.47),(-1.061,.259*s,.477),(-.863,.274*s,.48)],.013,'29372b',.006)
  for x,a in [(-.513,1),(.568,-1)]:
   end=x+a*.196
   sweep(line3([(x,.124*s,.464,.122),(x+.153*a,.356*s,.364,.133 if a<0 else .093),(x+.349*a,.539*s,.337,.084),(end+.062*a,.641*s,.182,.083),(end,.688*s,.09,.055)],5),'799439',14)
   ball(end,.677*s,.099,.094,.112,.043,'b38d3e',13,7)
   for j in range(5):
    p=(end-.068+.118*(j-2),(.979-.067*abs(j-2))*s,.058)
    curl([(end,.683*s,.109),((end+p[0])*.5,.792*s,.082),p],.033,'c99646',.012,n=3,b=6)
    tube(p,(p[0]-.057,p[1]+.034*s,.021),.017,'483928',.002,n=6)

def toadstools():
 # Edible identity is deliberately not implied. The pileus has a separate
 # underside, with true radiating lamellae rather than a solid cap.
 G('fungi')
 for x,y,z,k in [(-.519,.054,0,.59),(.139,.107,0,1),(.696,-.156,0,.437)]:
  i=cursor()
  sweep(line3([(0,0,-.031,.173),(.069,0,.149,.149),(.031,0,.64,.094),(.011,0,.924,.117)],4),'f6e5c3',26)
  for j in range(14):
   a=tau*j/14
   curl([(xx+sin(a+zz*.31)*w,-w*cos(a+zz*.31),zz) for xx,w,zz in [(0,.171,0),(.066,.15,.158),(.059,.117,.449),(.021,.099,.76)]],.006,'ca9a72',.003,5,4)
  def cap(r,h,t):
   q=r*(1+.013*cos(7*t)+.024*sin(3*t-.321*r))
   return (q*cos(t),q*sin(t),h+.022*r*sin(9*t)+.036*r*cos(4*t))
  def ring(L,c):ringmesh([[cap(r,h,tau*j/68)for j in range(68)]for r,h in line3(L,3)],c,True,False)
  ring([(.071,.852),(.314,.812),(.525,.758),(.599,.782),(.593,.829)],'e5c29c')
  ring([(.59,.805),(.567,.94),(.458,1.079),(.313,1.164),(.117,1.217),(.001,1.215)],'b5612f')
  for j in range(48):
   h=tau*j/48
   row=[cap(r,z,h) for r,z in [(.073,.827),(.237,.727),(.394,.711),(.577,.769)]]
   quadgrid([[cap(r,z,h) for r,z in [(.073,.872),(.237,.851),(.394,.804),(.577,.796)]],row],'ffdfa8',True)
   curl(row,.009,'ffeacd',.004,2,5)
  for j in range(28):
   a=j*2.396
   r=.443*sqrt((j+1)/28);u=.018+.012*sin(1.517*j)
   ball(*cap(r,1.215-.459*r*r-.968*r**4,a),u,u,u*.67+.007,'edb77e',7,4)
  pose(i,(x,y,z),(0,.51*x,0),k)
 G('log')
 for j in range(2):
  b=.534-.072*j
  uv=lambda x,t,h:(x,(b+h)*cos(t),(b+h)*sin(t)+.513)
  ringmesh([[uv(x,tau*j/52,0) for j in range(52)]for x in [-1.447-j*.014,1.446+j*.03]],'70442e' if not j else 'dfa670',True)
 for s in [-1,1]:
  for j in range(12):
   r=.414-.029*j
   curl([(s*(1.482+.002*j),r*cos(t)+.01*sin(5*t),.544+r*sin(t)+.009*cos(t*3))for t in [i*tau/43 for i in range(44)]],.008 if j%4 else .014,'966644',n=1,b=5)
  for a in [1.564,.291,-2.353]:
   curl([(1.487*s,.223*cos(a),.54+.245*sin(a)),(1.477*s,.316*cos(a+.076),.536+.343*sin(a+.082)),(1.466*s,.457*cos(a),.542+.46*sin(a))],.01,'543e32',.003)
 for j in range(38):
  a=j*tau/38
  def bark(i,v):
   t=a+.035*sin(2.379*j+.85*i)
   r=.516+.011*sin(i*2+j)
   return (i*.238-1.426+(0 if i<12 else -.024*cos(j)),(r+v)*cos(t),.516+(r+v)*sin(t))
  curl([bark(i,.0) for i in range(13)],.053,['995631','704324','a36236','563328','7c4a2d'][(j+j//4)%5],.049,1)
  curl([bark(i,.053) for i in range(13)],.009,'573227',.002,1,5)
def felid(j):
 # Three silhouettes. The hind hock is higher than the front carpus.
 # The coat patterns and pinnae change with the species.
 G(['cat','wildcat','leopard'][j])
 cub=j==0; big=j==2
 fur=['da8330','a08154','d59432'][j];ink=['783c1e','523822','3a261d'][j];cream=['fff0cd','ffe8bf','fff3d7'][j]
 baseZ=[1.039,1.123,.934][j]
 body=[(-.852,0,baseZ+.078,.034,.115),(-.726,0,baseZ+.017,.222,.281),(-.533,0,baseZ-.009,.298,.361),(-.19,0,baseZ-.053,.316,.366),(.179,0,baseZ-.072,.28,.293),(.469,0,baseZ-.019,.244,.247),(.72,0,baseZ-.013,.273,.334),(.971,0,baseZ+.012,.167,.219),(1.022,0,baseZ+.035,.037,.079)]
 envelope(body,fur,34,6)
 sweep(line3([(-.49,0,baseZ-.048,.285),(-.69,0,baseZ+.144,.269),(-.894,0,baseZ+.34,.221)],6),fur,22)
 envelope([(-.904,0,baseZ+.11,.062,.136),(-.833,0,baseZ+.034,.122,.181),(-.624,0,baseZ-.096,.176,.249),(-.236,0,baseZ-.186,.163,.169),(.249,0,baseZ-.169,.145,.064),(.359,0,baseZ-.169,.071,.033)],cream,19,4)
 coords=line3(body,12)
 for s in [-1,1]:
  def bodypt(k,a,h=.007):
   x,y,z,w,r=coords[min(len(coords)-1,max(1,k))]
   return (x,y+s*(w+h)*sin(a),z+(r+h)*cos(a))
  if not big:
   for n in range(8):
    b=19+9*n
    curl([bodypt(b+round(2*sin(a*2.916+n)),a)for a in [.006,.483,.892,1.264,1.684,1.955 if n%2==1 else 2.41]],.023 if cub else .014,ink if cub else '735639',.002,4)
  else:
   for n in range(9):
    for t in range(4):
     a=.389+.531*t+.143*sin(4.02*n)
     k=16+8*n+round(2.117*sin(n*2+t*3))
     for k1 in [0,1]:
      curl([bodypt(k+round(1.84*sin(u)),a+.129*cos(u)) for u in [k1*pi+q*pi*.25 for q in range(4)]],.018,ink,.014,2)
  # Weight-bearing foreleg and hindleg with tapering paw and digital pads.
  for hind in [False,True]:
   x=.689 if hind else -.511
   y=s*(.19 if hind else .209)
   step=s*(.117 if hind else -.064)
   q=.068 if hind else -.063
   a=x+step+q
   v=baseZ/1.057
   bones=[(.063,a,y,.073,.069),(.141,a+.01,y,.084,.079),(.278*v,a+.066 if hind else a+.022,y,.069,.077),(.424*v,a+.083 if hind else a+.031,y,.091,.083),(.618*v,x-.039 if hind else x+.045,y,.116,.091),(.801*v,x-.077 if hind else x+.022,y,.172 if hind else .125,.111),(1.*v,x,y*.774,.21 if hind else .157,.151),(1.196*v,x+.026,y*.764,.129,.092),(1.261*v,x+.029,y*.703,.055,.066)]
   envelope(bones,fur,19,4,1)
   ball(a-.054,y,.101,.139,.107,.089,cream,18,9)
   for l in [-1,0,1]:
    ball(a-.145+.017*abs(l),y+.056*l,.089,.066,.047,.051,cream,11,6)
   for h in range(4):
    g=line3(bones,3)[8+h*2]
    z,cx,cy,w,r=g
    for t in ([0,1,2] if big else [0]):
     if big:
      az=t*.73+.859
      ball(cx-w*cos(az),cy+s*r*sin(az),z+.023*sin(h*4+t),.026,.023,.028,ink,8,5)
     else:
      curl([(cx-w*cos(t),cy+s*(r+.003)*sin(t),z+.029*sin(t*1.5+h))for t in [.13,.89,1.799,2.722]],.015 if cub or h<2 else .007,ink,.01)
 # Jaw and mask are positioned in an independent local frame.
 ix=cursor()
 h=.359 if cub else .31
 ball(0,0,0,.339,h,.316,fur,36,22)
 ball(-.156,0,-.12,.235,.271,.173,cream,25,13)
 for s in [-1,1]:
  if big:
   ball(.078,s*.235,.194,.097,.133,.171,ink,19,11)
   ball(.026,s*.248,.213,.068,.121,.134,fur,15,9)
   ball(-.009,s*.251,.226,.047,.089,.091,'996d54',13,7)
  else:
   top=.531 if cub else .578
   envelope([(.117,.027,.199*s,.151,.133),(.241,.057,.227*s,.112,.129),(top-.108,.079,.264*s,.064,.047),(top,.068,.279*s,.008,.009)],fur,18,5,1)
   quadgrid([[(x,s*(y+k*w),z-.009*k*k)for k in [-1,-.5,0,.5,1]]for z,x,y,w in [(.218,-.067,.241,.093),(.361,-.037,.251,.059),(top-.054,.032,.273,.004)]],'c5816a',True)
   if not cub:curl([(.068,.279*s,top-.054),(.074,.29*s,top-.006),(.084,.29*s,top+.049)],.025,ink,.001)
  xx=-.282;yy=.174*s
  ball(xx,yy,.019,.052,.092,.09,'5a351f',20,11)
  ball(xx-.026,yy,.018,.044,.081,.081,'94a441' if not big else'c9962f',23,10)
  ball(xx-.056,yy,.019,.022,.033 if not big else .047,.067,'141722',18,10)
  ball(xx-.073,yy-.016,.05,.009,.013,.016,'fbfcff',9,6)
  curl([(-.325,.103*s,-.016),(-.29,.208*s,-.075),(-.146,.287*s,-.084)],.014,ink,.008)
  curl([(-.312,.125*s,.089),(-.239,.17*s,.149),(-.091,.216*s,.192)],.021,ink,.004)
  ball(-.336,s*.066,-.112,.105,.112,.084,cream,20,10)
  for n in range(3):
   ball(-.438,.079*s+.015*s*n,-.114+.013*n,.008,.008,.007,ink,7,4)
   curl([(-.41,s*.086,-.131+.022*n),(-.459,s*.29,-.102+.039*n),(-.454,s*.471,-.139+.066*n)],.005,cream,.001,6,5)
  for n in range(3):
   curl([(-.196,.265*s,.021-.055*n),(-.084,h*.975*s,.049-.059*n),(.047,h*.974*s,.058-.065*n)],.014,ink,.002)
  curl([(-.417,0,-.135),(-.427,s*.054,-.171),(-.406,s*.093,-.166)],.009,ink,.004)
 ball(-.429,0,-.079,.046,.062,.035,'6d3527' if not big else '382122',16,8)
 for s in [-1,0,1]:
  curl([(-.311,.062*s,.104),(-.232,.086*s,.225),(-.096,.093*s,.291)],.018,ink,.006)
 pose(ix,(-.927,0,baseZ+.364-.157*big),(0,.028,.349 if not big else .219),1.024 if cub else 1)
 # Tail bends smoothly without cylindrical joints.
 if cub:spine=[(.829,0,baseZ+.064),(.977,.034,1.253),(1.279,.097,1.638),(1.351,.124,1.966),(1.21,.144,2.136),(1.082,.155,2.091),(1.032,.163,2.022)]
 else:spine=[(.861,0,baseZ+.07),(1.164,.021,.979),(1.431,.031,.729),(1.496,-.03,.428),(1.563,-.152,.221),(1.733,-.207,.259),(1.786,-.221,.359)]
 pts=line3(spine,6)
 for i in range(len(pts)-1):
  r=.103-.038*i/len(pts)
  tube(pts[i],pts[i+1],r,ink if i>len(pts)-5 or i%5<2 else fur,r-.001,12)
  ball(*pts[i],r,r,r,ink if i>len(pts)-5 or i%5<2 else fur,10,6)
 ball(*pts[-1],.067,.067,.067,ink,11,6)

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from museum import *
grape='7e3cb3';rose='e4586b';apricot='ff9b56';sapphire='3061b4';cyan='2ca8c1';cobalt='376fa9'

# Isolated organelles and optical sections, arranged in their native scale.
def pondlife():
 G('slipper')
 def surface(a,q=1,h=0):
  x=2.202*cos(a)*q;v=sin(a)
  y=v*(.968+.203*cos(a)-.584*exp(-((cos(a)-.13)/.279)**2)*(v<0))*q
  return (x,y,h)
 ringmesh([[surface(j*tau/84,q,h)for j in range(84)]for q,h in [(.114,-.642),(.42,-.561),(.737,-.433),(.93,-.184),(.978,-.086),(.957,.003)]],'56aa9f',True)
 sweep([surface(j*tau/96,.958,.006)+(.049,)for j in range(97)],'258885',9)
 for j in range(84):
  a=j*tau/84
  p=surface(a,.966);q=surface(a-.052,1.162)
  sweep([p+(.014,),((p[0]+q[0])*.5-.022,(p[1]+q[1])*.5,.023,.011),q+(.003,)],'387d94',6)
 for j in range(87):
  a=2.4183*j;r=sqrt((j+.516)/87)*.811;s=.022+.012*cos(j)
  ball(*surface(a,r,.016),s,s,s,['c9ea8e','287768','7bd0b1'][j%3],8,4)
 # Macronucleus, small nucleus and oral groove.
 droplet(-.17,.179,.041,.542,.258,.146,'6d54c0',0,.3,22)
 ball(-.224,-.156,.093,.116,.101,.074,'ba85cd',14,7)
 stalk([(.231,-.392,.046),(.413,-.222,.044),(.611,-.186,.045),(.877,-.168,.025)],[.084,.096,.069,.041],'ffb541')
 G('foodPocket')
 ball(0,0,.055,.211,.192,.088,'f2ca67',19,9)
 for j in range(5):
  a=j*2.473
  ball(.099*cos(a),.091*sin(a),.117,.052,.044,.036,['d85d27','689533'][j%2],8,6)
 G('expeller')
 for j in range(8):
  a=j*tau/8
  droplet(.217*cos(a),.217*sin(a),.094,.239,.046,.031,'87e8ff',0,a)
 ball(0,0,.091,.191,.191,.149,'298ec0',20,11)
 ball(-.047,.065,.216,.041,.048,.017,pearl,8,4)
 G('yeast')
 for r,c in [(1,'d88f4a'),(.922,'eca951'),(.854,'ffcf68')]:
  if r==1:ringmesh([[(r*cos(t)*cos(f),r*1.33*sin(t)*cos(f),.799*sin(f))for t in (i*tau/37 for i in range(37))]for f in [-1.51,-1.24,-1.01,-.75,-.503,-.17,0]],c,True)
  else:ball(0,0,.017,r,r*1.33,.038,c,32,10)
 ball(-.184,.394,.033,.489,.487,.301,'b4e0e5',19,9)
 ball(.321,-.462,.124,.278,.353,.24,grape,24,10)
 ball(.331,-.418,.349,.095,.12,.048,'c589ec',12,6)
 for j in range(12):
  a=2.41*j
  droplet(.683*cos(a),.936*sin(a),.091,.146,.064,.066,'d96531',0,a+pi*.5,11)
 G('bacillus')
 pts=[(-1.68,.08),(-1.62,.32),(-1.479,.513),(-1.23,.651),(-.974,.683),(.891,.683),(1.231,.65),(1.442,.561),(1.622,.277),(1.693,.049)]
 for h,c in [(1,'4085b8'),(.894,'70c1cc'),(.813,'afdfe7')]:
  ringmesh([[(x*h,w*h*cos(a),w*sin(a)*.614+.009*(1-h)) for a in (pi+pi*j/22 for j in range(23))] for x,w in pts],c,True)
  geo([(x*h,w*h,.1*(1-h))for x,w in pts]+[(x*h,-w*h,.1*(1-h))for x,w in reversed(pts)],[tuple(range(len(pts)*2))],c)
 for j in range(43):
  a=2.412*j;r=.95*sqrt((j+.25)/44)
  ball(1.31*r*cos(a),.502*r*sin(a),.035,.046,.039,.04,cobalt,7,5)
 sweep([(.773*cos(a)+.149*cos(7*a),.233*sin(a)+.181*sin(12*a),.164+.103*cos(9*a),.032)for a in (j*tau/113 for j in range(114))],grape,7)
 G('capsid')
 # Surface of the particle assembled from protein subunits in a capsid.
 for j in range(86):
  a=j*2.39996;h=(j+.5)/43-1;r=sqrt(1-h*h)
  if h>.217 and cos(a)>-.371:continue
  x,y,z=r*cos(a),r*sin(a),h
  tube((x*.879,y*.879,z*.879),(x,y,z),.223,'306d9f'if j%2 else'3287b9',.187,6)
  tube((x,y,z),(x*1.073,y*1.073,z*1.073),.151,'77d6dd',.113,6)
 G('filament')
 sweep([(.514*cos(a)+.149*cos(7*a),.296*sin(a)+.207*sin(12*a),.159+.294*cos(9*a),.043)for a in (j*tau/171 for j in range(172))],'ec792e',7)
 G('vesicle')
 ball(0,0,0,.716,.716,.716,'d46982',22,12)
 ball(0,0,.041,.676,.676,.714,'ffa4a4',19,12)
 for j in range(37):
  a=j*2.398;h=(j+.5)/37;r=sqrt(1-h*h)
  ball(.691*r*cos(a),.691*r*sin(a),.736*h,.076,.073,.062,['ef5535','ffcc3c','59a93c'][j%3],7,5)


def membrane():
 G('microNucleus')
 def ring(r,h,c,n=58):
  ringmesh([[(r*cos(a)*cos(f),r*sin(a)*cos(f),h+r*sin(f))for a in (j*tau/n for j in range(n))]for f in (-1.553+j*.112 for j in range(19))],c,True)
 ring(1.269,0,'6b459e')
 ring(1.184,.041,'a272ce')
 ring(1.09,.066,'ceb1ef')
 for j in range(17):
  a=tau*j/17
  i=cursor()
  cyl(0,0,0,.119,.056,'422a6a',n=14)
  arc3(0,0,.021,.128,.042,'c29ada',17)
  pose(i,(1.247*cos(a),1.247*sin(a),.204),(0,1.411,a))
 for j in range(3):
  sweep([(.776*cos(t)+.138*sin(j*6+t*9),.639*sin(t)+.16*cos(t*7),.567+.032*sin(8*t+j)+.041*j,.022) for t in (j*1.64+i*.048 for i in range(63))],'7d51b5',7)
 ball(-.369,.057,.592,.384,.391,.348,'7841aa',23,11)
 G('ribosome')
 for i in range(16):
  a=2.398*i;r=.439*sqrt(i/17)
  ball(r*cos(a),r*sin(a),.229+.09*sin(i),.232,.235,.243,['76c2d5','679bc9','5f97b0'][i%3],11,7)
  if i<11:ball(r*cos(a),r*sin(a),-.231,.194,.186,.179,['90bf8f','91b845'][i%2],11,7)
 G('golgi')
 for j in range(6):
  z=j*.165
  for i in range(2):
   sweep([((a-.533)*2.277+.068*sin(j*2),.165*i-.141,.419*sin(a*pi)-.066*sin(a*4+j)+z,.114+.077*(2*a-1)**8)for a in (l/21 for l in range(22))],['ed8141','cd553e','ef9845'][j%3],10)
  for s in [-1,1]:
   ball(s*(1.428+.163*sin(2.13*j+s)),.241*sin(2.413*j),.041+z,.102,.107,.097,amber,9,6)
 G('roughER')
 for j in range(6):
  u=1+j*.263
  sweep([(u*cos(t),u*sin(t),.143*sin(3*t+j*.507),.145)for t in (i*.056-1.161 for i in range(42))],['3d90c2','519cc4','4285b5'][j%3])
  for k in range(9):
   t=-1.089+.255*k+j*.016
   ball(u*cos(t),u*sin(t),.149*sin(t*3+j*.504)+.146,.067,.066,.062,'8bd5f7',10,5)
 G('mitoFold')
 def pt(a,q,h):
  x=1.691*cos(a)*q;y=.782*q*sin(a)+.219*q*cos(a)*cos(a)
  return (x,y,h)
 for j,c in enumerate(['b44723','eb7142','ffbb51']):
  ringmesh([[pt(k*tau/64,q,h)for k in range(64)]for q,h in [(.091,-.584+.023*j),(.561-j*.074,-.438+.076*j),(.989-j*.119,-.157+.066*j),(1-j*.107,.018+.041*j)]],c,True)
 for j in range(8):
  t=(j-3.5)/4.55
  y=.337*sqrt(1-t*t)
  sweep([(1.359*t+.097*sin(r*4),(-1)**j*y*(1.729-2.575*r)+.149*t*t,.149,.068)for r in (i/10 for i in range(11))],'cb5730',9)
 G('poreRing')
 for y in [-.222,.222]:
  arc3(0,0,y,.481,.075,'705aad',42,7)
  for i in range(8):
   a=i*tau/8
   s=1 if y>0 else -1
   ball(.513*cos(a),.513*sin(a),y,.194,.194,.116,'a576cf',12,8)
   tube((.529*cos(a),.529*sin(a),0),(.493*cos(a),.493*sin(a),y),.103,grape)
   stalk([(.461*cos(a),.461*sin(a),y),(.482*cos(a),.482*sin(a),.433*s),(.321*cos(a),.321*sin(a),.766*s)],[.031,.026,.016],violet)
 G('cellTile')
 bevel(0,0,-.067,.944,.771,.415,.17,'56a84a')
 bevel(0,0,.107,.844,.668,.105,.137,'a4d151')
 bevel(0,0,.157,.756,.616,.077,.128,'d3e78d')
 bevel(.063,.029,.19,.447,.397,.06,.141,'92d5de')
 ball(-.222,-.109,.221,.098,.123,.077,'925bb6',14,9)
 G('skinTile')
 ball(0,0,-.09,.52,.473,.226,'e79975',13,9)
 ball(0,0,-.003,.438,.397,.214,'fbc398',12,8)
 ball(-.061,.043,.141,.193,.164,.117,'9f5266',13,9)
 G('biconcave')
 ringmesh([[(r*cos(t),r*sin(t),z)for t in (tau*i/24 for i in range(24))]for r,z in [(.12,-.09),(.37,-.128),(.74,-.227),(.917,-.149),(1,0),(.917,.149),(.74,.227),(.37,.128),(.12,.09)]],'be3334',True)
 G('phagocyte')
 ball(0,0,0,.864,.863,.831,'7bb8e9',16,11)
 for j in range(82):
  a=j*2.39;h=2*(j+.5)/82-1;r=sqrt(1-h*h)
  ball(.707*r*cos(a),.707*r*sin(a),.717*h,.219,.226,.197,['75bfeb','9dccec','6cb5df'][j%3],8,6)
 for i in range(3):ball(.317*cos(i*2.15),.314*sin(2.15*i),.759,.293,.271,.186,grape,14,8)
def write():
 display_kits([('pondlife','微观生命 · 体表、单细胞与病毒',pondlife),('organelle','细胞器与组织切面',membrane)],'自然博物 · 显微镜下','Microworld.blend','pondlife.json',__file__)
if __name__=='__main__':write()

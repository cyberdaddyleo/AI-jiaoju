"""Illustrated Chinese reading studio. Z up, interactive parts collected by line."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diorama import *
from streets import actor
import streets
meta={};key=None;names={}
def openSet(name,title,by,pins,view=(.215,.452,1),fit=1.019,season='sun',source=''):
 global key,desc
 key=name;names[key]=title;start(name);R.seed(sum(map(ord,name))*41)
 streets.key=name;streets.catalog[name]=[title,0]
 desc=meta[name]=dict(title=title,by=by,view=view,fit=fit,season=season,source=source,
     pins=[[n,round(x,3),round(z,3),round(-y,3)] for n,x,y,z in pins],shadows=[])
def cue(i,t=''):
 G('cue'+str(i)+t)
def shade(x,y,z,w,d,o=.367):desc['shadows'].append([w,d,z,x,-y,o])
def contourLoop(w,d,h,b=.56,N=84,x=0,y=0):
 norm=lambda a:math.copysign(abs(a)**b,a)
 return [(x+norm(cos(t))*w,y+norm(sin(t))*d,h)for t in np.arange(N)*tau/N]
def jadeTile(c='53b39e',rim='245c65',a=4.264,b=2.71,curve=.526):
 G('plinth')
 for za,zb,u,v,color in [(-.483,-.409,.927,.956,'18394b'),(-.409,-.331,.956,.988,rim),(-.331,-.289,.988,.992,'e9b766'),(-.289,-.086,.993,1,rim),(-.086,-.058,1,1,'dcc18d'),(-.058,0,1,.995,c)]:
  ringmesh([contourLoop(a*u,b*u,za,curve),contourLoop(a*v,b*v,zb,curve)],color,True)
 shade(.087,-.139,-.493,10.365,7.887,.418)
def bed(x,y,w,d,z=.287,pal=0,base=-.059):
 """Contiguous hand-coloured loam, rock and moss strata around a cove."""
 cols=[['4c5546','897751','d9af66','82a84b','8eb962'],['4d676e','6e8e8f','a1c1bd','dfedeb','f7fcff'],['773f29','aa6339','c29751','b4933c','d7b854'],['273d57','3a535f','536c6c','557d68','669478'],['254c49','397364','56855a','66a55b','89b960'],['856241','b3946b','c9ab74','dab976','ead28f']][pal]
 n=38;seed=R.random()*3
 def row(q,r):return [(x+w*r*(1+.033*sin(7*u+seed)+.035*cos(4*u))*cos(u),y+d*r*(1+.052*cos(8*u-seed))*sin(u),base+(z-base)*q)for u in np.arange(n)*tau/n]
 levels=[(0,.867),(.31,.99),(.586,1),(.693,.991),(.914,.923),(.999,.84)]
 for j in range(5):ringmesh([row(*levels[j]),row(*levels[j+1])],cols[j],True,j==4)
def stone(x,y,z,k=1,pal=0):
 a=R.uniform(.81,1.23);t=R.uniform(-.3,.31)
 c=R.choice([['65736b','87958c','4b6062','9a997e'],['9cb3c1','5f7a8a','758e98'],['4e5862','646c78','6d7775']][pal])
 ball(x,y,z+.108*k,.319*k,.228*k,.214*k*a,c,8,5,True,t)
 if pal==1:ball(x,y,z+.227*k,.295*k,.201*k,.117*k*a,snow,9,6,False,t)
 elif R.random()<.61:ball(x+.06*k,y,z+.257*k,.157*k,.165*k,.063*k,'6d9053',7,4,True)
def rush(x,y,z=.174,k=1,reed=False):
 for j in range(6):
  a=j*2.44;w=R.uniform(.083,.277);h=R.uniform(.207,.522)
  leafShape((x,y,z),(x+w*cos(a)*k,y+w*sin(a)*k,z+h*k),.049*k,['abc971','518855','408753'][j%3],a+1.57)
 if reed:
  tube((x,y,z),(x+.095*k,y-.027*k,z+.612*k),.012*k,'88703d',n=6);ball(x+.092*k,y-.029*k,z+.626*k,.046*k,.044*k,.104*k,'b97837',7,5)
def duckweed(x,y,k=1,bloom=False):
 for i in range(3):
  xx=x+.204*k*cos(2.38*i);yy=y+.152*k*sin(i*2.38)
  cyl(xx,yy,.021,.132*k,.035, ['518f59','729d47','42875c'][i],n=11)
 if bloom:
  for j in range(6):ball(x+.073*k*cos(j*pi/3),y+.071*k*sin(j*pi/3),.136*k,.062*k,.041*k,.114*k,'ff9ca0',8,6,False,j*pi/3)
def waves(n=85,mode='teal',a=3.916,b=2.428):
 G('lake')
 for j in range(n):
  x=R.uniform(-.99,.99);y=R.uniform(-.99,.99)
  if x**4+y**4>.79:continue
  size=R.uniform(.048,.391)
  box(x*a,y*b,.008,size,R.uniform(.01,.022),.007,R.choice({'teal':['86d6c1','a2daca','70cabb','48a5a7'],'night':['5b93ab','47708a','729dab'],'ice':['b7e9f3','f2fafa','8dd5e1'],'gold':['ebb563','f2c66d','fced98']}[mode]))
def rockspire(x,y,z,r,h,pal=0):
 """Eroded stone stacks with several hand-tinted overhangs, using locally varying radial fluting."""
 sets=[['235651','326b61','477e60','68a76d','86b378','a1c697'],['26445b','426275','60819c','90afbb','aac7cc','d6e7e1'],['35445a','525a71','656a78','717e8b','8896a3','a2aeb8'],['5c5e51','8b784e','8e974a','9daf51','c3b46b','dcc588'],['476868','59817a','679687','7ba994','8fb6a5','b2d1bf']]
 cols=sets[pal];n=24;f=R.uniform(.54,2.61);dx=R.uniform(-.2,.2);dy=R.uniform(-.112,.097)
 pts=[]
 for j,(t,k) in enumerate([(0,1),(.17,.966),(.39,.75),(.47,.71),(.65,.624),(.743,.472),(.911,.393),(.962,.237),(1,.071)]):
  ring=[]
  for i in range(n):
   v=i*tau/n;w=r*k*(1+.076*sin(9*v+f+t)+.131*sin(5*v+f)+.051*cos(13*v+2*f*t)+R.uniform(-.031,.028))
   ring.append((x+cos(v)*w+dx*h*t*.588,y+sin(v)*w*.683+dy*r*t,z+h*(t+sin(v*4+f)*.054*sin(pi*t)+.028*sin(8*v+t)*t)))
  pts.append(ring)
 for j in range(len(pts)-1):
  for i in range(n):
   k=(i+1)%n
   c=cols[min(5,max(0,round(j*.616+sin(i*2.172+.5*j)*.536)))]
   geo([pts[j][i],pts[j][k],pts[j+1][k],pts[j+1][i]],[(0,1,2),(0,2,3)],c,False)
 ringmesh([pts[-1],[(x+dx*h*.588,y+dy*r,z+1.025*h)for _ in range(n)]],cols[-1],True)
def haze(x,y,z,k=1,c='eeefde'):
 for i in range(7):
  ball(x+(.28*i-.805)*k,y+.047*sin(i*1.76),z+(.064*sin(i*2.41))*k,.435*k,.135*k,(.091+.024*(i%3))*k,c,10,6)
def sun(x,y,z,k,c='f3b04a',moon=False):
 ball(x,y,z,k,k*.37,k,'ffefd0' if moon else c,30,18)
 if not moon:
  for i in range(3):box(x+.068*i,y-k*.401,z-k*(.286+.249*i),k*(1.898-.256*i),.027,.027,'ffdfa0')
def birds(x,y,z,k=1,c='293e4a'):
 for i in range(4):
  a=x+(i-1.5)*k*.365;h=z+sin(i)*k*.19
  path([(a+u*k,y,h+v*k) for u,v in [(-.163,.104),(-.061,.08),(0,0),(.073,.09),(.163,.122)]],.018*k,c,5)
def blossom(x,y,z,k,c=0,n=11):
 """Asymmetrical, wind-shaped flowering tree."""
 colors=[['eb7d97','ed919a','f2a399','ffc0bc','eb7893','f5adbf'],['cb4123','de5825','ff882c','eeab2a','d55e19','bb3220'],['236446','3f8656','669a44','97b54f','82ab4d','3d8a68'],['be562d','ea7139','e99533','c97c35','c15229','db834d'],['43704e','457960','6d915b','5b8758','82a962','437348']][c]
 def p(a,b,h):return x+k*a,y+k*b,z+k*h
 tube(p(0,0,0),p(-.053,.027,.406),.082*k,'684a35',.067*k,8)
 tube(p(-.053,.027,.392),p(.037,.005,.799),.067*k,'674336',.032*k,7)
 for i in range(n):
  a=i*2.401;d=.392-.022*i+R.uniform(-.065,.065);u=d*cos(a);v=d*sin(a);h=.682+i*.047+R.uniform(-.04,.041)
  m=p(.637*u,.635*v,h-.147)
  tube(p(-.029,.02,.36+i*.028),m,.035*k,'624431',.018*k,7);tube(m,p(u,v,h),.018*k,'755139',.009*k,6)
  for j in range(4):
   t=j*2.135+.441*i;r=.139*(j>0);r2=k*(.151 if j else .215)
   ball(*p(u+r*cos(t),v+r*sin(t),h+R.uniform(-.067,.094)),r2,r2*.938,r2*.757,colors[(i+j)%6],8,5,False,a)
  if c in [0,1]:
   for j in range(5):
    t=j*2.4
    ball(*p(u+.209*cos(t),v+.203*sin(t),h+.124*R.random()),k*.041,k*.032,k*.04,R.choice(['ffdfda','ffbbcf'] if not c else ['ffce66','f28a39']),5,3)
def bamboo(x,y,z,k,c='40805b',n=6):
 for i in range(n):
  a=i*2.4;u=x+cos(a)*k*.169;v=y+sin(a)*k*.169;h=R.uniform(1.116,1.79)*k
  vx=.102*k*cos(a)
  for j in range(6):
   r=(u+j*vx/6,v,z+j*h/6);end=(u+(j+1)*vx/6,v,z+(j+1)*h/6)
   tube(r,end,.024*k,c,.023*k,7);cyl(*r,.03*k,.027*k,'95b966',n=7)
   if j<2:continue
   for t in [-1,1]:
    angle=a+.62*t
    leafShape(end,(end[0]+k*.299*cos(angle),v+.221*k*sin(angle),end[2]+.187*k),.043*k,'4d9552' if j%2 else '82b353',angle+pi/2)
    leafShape(end,(end[0]+k*.317*cos(angle),v+.25*k*sin(angle),end[2]-.071*k),.044*k,'2d7856',angle+pi/2)
def roof(x,y,z,w,d,h,shade='254f55',accent='61918b',tile=True):
 # a tiled hipped roof with kicked corners and a curved ridge
 def crown(u,v):
  return (x+u*w*(1-.302*v)*.5,y,z+h*(.883*v+.153*v*v+.124*abs(u)**4))
 def tilepoint(u,v,s):
  U=x+u*w/2*(1-.342*v);V=y+s*d*.5*(1-v)
  return (U,V,z+h*(.372*v+.626*v*v+.211*abs(u)**4*(1-.39*v)))
 for side in [-1,1]:
  for j in range(5):
   for i in range(18):
    v=j*.2;u=-1+i/9;pts=[tilepoint(u,v,side),tilepoint(u+.111111,v,side),tilepoint(u+.111111,v+.2,side),tilepoint(u,v+.2,side)]
    geo(pts,[(0,1,2,3),(3,2,1,0)],shade,True)
  path([tilepoint(u,0,side) for u in np.linspace(-1,1,23)],h*.047,accent)
  if tile:
   for u in np.linspace(-.997,.997,round(w*8)+1):
    path([tilepoint(u,v,side) for v in [0,.36,.675,1]],h*.026,accent,5)
  for s in [-1,1]:
   path([tilepoint(s,v,side) for v in [0,.28,.52,.799,1]],h*.064,shade)
 for s in [-1,1]:
  geo([tilepoint(s,0,-1),tilepoint(s,0,1),tilepoint(s,1,1)],[(0,1,2),(2,1,0)],shade)
  path([tilepoint(s,1,1),(x+s*w*.362,y,z+h*1.175),(x+s*w*.382,y,z+h*1.331)],h*.063,shade)
  ball(x+s*w*.38,y,z+h*1.36,.084*h,.08*h,.106*h,gold)
 box(x,y,z+h*1.038,w*.706,.143*h,.102*h,shade,.021)
 for s in [-1,1]:box(x,y+d*.432*s,z-.036,w*.894,.096,.129,'743d2a',.022)
def scholar(x,y,z,k=.9,c='a75430',side=0,hat=0):
 def pos(X,Y,H):return x+k*(X*cos(side)-Y*sin(side)),y+k*(X*sin(side)+Y*cos(side)),z+k*H
 for i in [-1,1]:
  ball(*pos(i*.083,-.06,.071),k*.083,k*.153,k*.068,dark,8,5,False,side)
 cyl(*pos(0,0,.335),.248*k,.526*k,c,.137*k,15)
 cyl(*pos(0,0,.578),.169*k,.11*k,'552f25',.177*k,12)
 ball(*pos(0,0,.702),.201*k,.16*k,.261*k,c,12,8)
 for i in [-1,1]:
  tube(pos(i*.188,0,.81),pos(i*.115,-.213,.643),.091*k,c,.135*k,11)
  tube(pos(i*.129,-.089,.891),pos(0,-.167,.71),.019*k,cream,n=6)
 ball(*pos(0,0,1.036),.166*k,.154*k,.209*k,'dfaa74',13,9,False,side)
 ball(*pos(0,.048,1.136),.187*k,.17*k,.158*k,'303639',14,9)
 for j in [-1,1]:ball(*pos(.064*j,-.147,1.068),k*.014,k*.012,k*.022,'332a22',7,4)
 if hat==1:cyl(*pos(0,0,1.286),.314*k,.185*k,'c89249',.033*k)
 elif hat==2:
  box(*pos(0,0,1.262),.386*k,.342*k,.223*k,ink,.036*k,side)
  box(*pos(0,.017,1.272),.832*k,.123*k,.057*k,ink,.009*k,side)
 else:ball(*pos(0,.034,1.329),.076*k,.079*k,.09*k,'303437',10,6)
 shade(x,y,z+.016,k*1.145,k*.654,.43)
def boat(x,y,k=.893,cover=True):
 def pos(u,v,w):return x+k*u,y+k*v,k*w+.021
 layers=[]
 for z,l,d in [(.006,.785,.126),(.164,1.102,.341),(.271,1.188,.38)]:
  layers.append([pos(l*cos(t),d*sin(t),z+.117*cos(t)**6)for t in np.arange(26)*tau/26])
 ringmesh(layers[:2],'6e3523',True);ringmesh(layers[1:],'b86b37',True)
 path(layers[-1]+[layers[-1][0]],.026*k,'ffc983')
 for j in range(10):box(*pos(-.878+j*.195,0,.28+.058*abs((j-4.5)/5)**4),.179*k,.474*k,.023*k,oak)
 if cover:
  for i in range(9):
   a=(.062+i*.109)*pi
   x0=pos(-.486,.389*cos(a),.315+.398*sin(a))
   box(*x0,.903*k,.147*k,.093*k,'b5773a' if i%2 else 'c98c46')
  for i in [-.907,-.727,-.266,-.053]:
   path([pos(i,.394*cos(t),.332+.436*sin(t)) for t in np.linspace(0,pi,14)],k*.024,walnut)
 scholar(*pos(.434,.003,.287),.584*k,'ba5334',.648,1)
 tube(pos(.519,-.092,.774),pos(1.284,-.488,.021),.018*k,walnut,n=8)
 for j in range(2):
  path([pos((1.17+j*.171)*cos(a),(.383+j*.118)*sin(a),.009)for a in np.linspace(-pi*.935,-.274,22)],.01,'cdebd9',6)
def wallScreen(x,y,z,w,h,c='93472c',screens=7):
 box(x,y,z+h*.5,w,.063,h,'efd19b')
 for i in range(screens+1):box(x-w*.5+i*w/screens,y-.034,z+h*.5,.024,.024,h,c)
 for j in [.12,.33,.81,.92]:box(x,y-.039,z+h*j,w,.036,.026,c)
def pavilion(x,y,z,k=1,stories=1,openSides=True,roofcolor='244c53',paper='c04b29'):
 w=2.733*k;d=1.746*k;h=z
 for j in range(stories):
  hh=k*(1.576 if j==0 else 1.095)
  box(x,y,h+.079*k,w+.372*k,d+.286*k,.151*k,'624335',.043*k)
  box(x,y,h+.153*k,w+.377*k,d+.295*k,.056*k,oak,.022*k)
  box(x,y+d*.347,h+.693*k,w*.909,.111*k,.995*k,cream)
  for sign in [-1,1]:
   for s in [-1,1]:
    u=x+sign*(w*.46);v=y+s*(d*.432)
    cyl(u,v,h+hh/2,.079*k,hh,paper,n=10)
    for offset in [h+.19*k,h+hh-.191*k]:cyl(u,v,offset,.117*k,.153*k,gold,n=10)
    box(u,v,h+hh-.092*k,.291*k,.229*k,.132*k,wood)
  box(x,y-d*.431,h+hh-.136*k,w,.097*k,.148*k,paper)
  if j or not openSides:
   wallScreen(x,y-d*.22,h+.229*k,w*.821,hh*.72,paper,16)
   for i in range(12):box(x-w*.538+i*w*.098,y-d*.562,h+.354*k,.056*k,.058*k,.412*k,paper)
   box(x,y-d*.562,h+.556*k,w*1.107,.08*k,.049*k,oak)
  else:
   for i in [-1,1]:
    u=x+i*w*.389;b=y-d*.443
    ball(u,b,h+hh-.372*k,.107*k,.106*k,.19*k,'d63826',11,7)
    cyl(u,b,h+hh-.558*k,.061*k,.049*k,saff,n=9)
    cyl(u,b,h+hh-.638*k,.019*k,.114*k,red,n=6)
  roof(x,y,h+hh,w+.72*k,d+.736*k,k*(.894 if j==stories-1 else .552),roofcolor,'497577' if roofcolor!='4e4434' else oak,j==stories-1)
  h+=hh+.343*k;w*=.803;d*=.887
def archedBridge(x,y,z,k=1,c='bf4f28'):
 for i in range(25):
  u=(i-12)/12;h=.621*(1-u*u)
  box(x+u*1.741*k,y,z+h*k,.176*k,.89*k,.119*k,'c98b52')
  if i%3:continue
  for s in [-1,1]:
   a=x+u*1.741*k;b=y+s*.445*k
   cyl(a,b,z+k*(h+.215),k*.049,k*.568,c,n=8)
   ball(a,b,z+k*(h+.524),k*.068,k*.068,k*.074,'ebba48',8,4)
 for s in [-1,1]:
  for r in [-.074,.233,.469]:
   path([(x+t*1.741*k,y+s*.446*k,z+k*(r+.621*(1-t*t)))for t in np.linspace(-1,1,21)],.035*k,c,7)
def peach():
 openSet('peach','桃花源记','东晋 · 陶渊明',[('缘溪',-.738,-1.556,1.124),('桃林',-2.545,-.032,2.539),('落英',2.608,-1.219,1.372),('前行',.319,1.083,1.632)],(-.232,.529,1),1.041,'peach')
 jadeTile('48acb1','235454');waves(167)
 G('cliffs')
 for x,y,r,h in [(-2.691,1.216,1.146,2.112),(-1.516,1.521,.981,3.432),(-.358,1.984,.843,2.712),(1.961,1.545,.942,3.011),(3.03,1.421,.752,2.414)]:
  rockspire(x,y,.063,r,h,4)
 haze(-1.782,1.403,2.346,.853,'c8e3d9');haze(1.947,1.483,2.32,.725,'d9efe1')
 cue(3,'cave')
 # Split gorge with a dark, clearly legible opening ahead of the skiff.
 bed(.367,1.678,1.631,.768,.896,4)
 for side in [-1,1]:
  box(.602+.492*side,.685,.46,.232,.356,.951,'426453',.049)
  for j in range(5):stone(.602+.566*side,.564,.157*j,.601,2)
 for sign in [-1,1]:
  rockspire(.598+sign*.711,1.013,0,.462,1.636,0)
  bamboo(.631+sign*.828,1.262,.382,.706,n=4)
 box(.601,.746,.49,.837,.096,.963,'163c3c')
 disc(.601,.747,.913,.411,.089,'153839',18)
 for j in range(12):
  a=j*pi/11;ball(.604+.52*cos(a),.648,.871+.503*sin(a),.169,.222,.144,'567f64',8,5,True)
 cue(1)
 bed(-2.594,.032,1.598,1.946,.516,4)
 bed(2.681,-.073,1.401,1.871,.435,0)
 bed(-2.507,-1.192,1.087,.899,.339)
 bed(2.855,-1.325,.889,.741,.247)
 for x,y,s in [(-3.299,.794,1.386),(-2.296,.558,1.541),(-1.478,.108,1.117),(-2.987,-.563,1.125),(-2.231,-1.295,.883),(1.697,.353,1.051),(2.692,.678,1.406),(3.538,.327,1.243),(3.023,-.688,1.056),(2.071,-.498,.813)]:
  blossom(x,y,.381,s)
 for sx in [-1,1]:
  for j in range(11):
   t=j*.23;u=sx*(1.611+.518*t);v=-.783-.609*sin(t);z=.494 if sx<0 else .426
   rush(u,v,z,.58);bush(u+.12*sx,v-.057,z-.054,.455,'7aa24f',j%2==0)
 for i in range(34):
  y=R.uniform(-1.761,1.021);x=R.choice([-1,1])*(1.25+.758*max(-y-.364,0)+R.random()*.341)
  stone(x,y,.062,.51+R.random()*.546);rush(x,y,.167,.57)
 cue(2)
 for j in range(132):
  x=R.uniform(-1.526,2.396);y=R.uniform(-2.119,.76)
  ball(x,y,.031,.054,.027,.013,R.choice(['ffdbda','ffacb0','fff4de','f09096']),6,3,False,R.random()*3.14)
 for i in range(6):duckweed(1.088+.99*R.random(),-1.368+.409*R.random(),.893,i%3==0)
 cue(0,'boat');boat(-.282,-1.58,.89)
 desc['sail']=[[0,0],[.136,-.319],[.263,-.583],[.427,-.99]]
 desc['fall']=['petal',59]
def humble():
 openSet('humble','陋室铭','唐 · 刘禹锡',[('山',-2.827,1.152,3.529),('水',2.996,-1.224,.813),('陋室',.198,.612,2.871),('苔痕',-1.689,-1.734,.934)],(.25,.457,1),1.042)
 jadeTile('458e91',deep);waves(64)
 bed(-.421,.098,3.705,2.232,.427,0)
 cue(0);rockspire(-2.693,1.092,.096,1.172,3.06,4);rockspire(-1.792,1.737,.056,.919,3.363,4)
 rockspire(2.276,1.401,.173,1.256,2.469)
 haze(-2.187,1.167,2.424,.759)
 cue(1)
 for i in range(16):
  t=i/15;stone(2.346+.631*cos(t*2.3),-1.745+2.61*t,.112,.673+R.random()*.769)
 duckweed(2.231,-1.432,1.33,True);duckweed(2.917,-.704,1.007)
 cue(2)
 x=-.319;y=.721;z=.633
 box(x,y,.589,3.758,2.129,.394,'817556',.087);pavilion(x,y,.747,1.166,1,True,'4e4434','8e5334')
 for i in [-1,1]:
  wallScreen(x+.954*i,y-.693,1.061,.798,1.203,'7d4229')
  for j in range(14):box(x+.953*i,y-.739,1.921+.033*j,.826,.024,.027,'9fba78')
 box(x,.173,1.208,1.374,.527,.099,walnut,.02)
 for sx in [-1,1]:box(x+sx*.584,.141,1.049,.122,.409,.292,walnut)
 scholar(-.316,.513,.933,.764,'416b69',.176)
 cue(3)
 for i in range(5):
  box(-.33,-.604-i*.264,.822-.137*i,1.657+.076*i,.365,.18,'8e9887',.036)
  for j in range(6):
   ball(-.33+R.choice([-1,1])*R.uniform(.513,.773),-.71-i*.253,.92-.137*i,.151,.059,.041,R.choice(['7ca347','506e39','8bb358']),7,4)
 bamboo(-2.524,-.248,.394,1.258);bamboo(1.712,.139,.433,.984)
 for j in range(9):rush(1.097+.181*j,-.62+.078*sin(j),.386,.834);bush(1.134+.144*j,-.91+.096*sin(j),.361,.571,flowers=j%2==0)
 for j in range(8):rush(-2.537+.217*j,-.863+.087*sin(j),.358,.843)
 blossom(-2.824,-.779,.339,.833,2)
 for i in range(8):stone(-2.951+.213*i,-1.544+.137*sin(i*.818),.219,.793)
def riverSnow():
 openSet('riverSnow','江雪','唐 · 柳宗元',[('千山',-.906,1.578,3.776),('万径',-2.727,-.386,1.664),('孤舟',.05,-1.336,1.536),('独钓',1.826,-1.416,.481)],(.197,.419,1),1.011,'snow')
 jadeTile('82bdce','34566a');waves(145,'ice')
 cue(0)
 for j,(x,y,r,h)in enumerate([(-2.691,1.55,.887,2.786),(-1.402,1.494,.999,3.451),(-.21,1.772,.911,2.721),(1.169,1.331,1.238,3.817),(2.399,1.156,.862,2.563),(3.395,.694,.713,1.919)]):mount(x,y,r,h,True)
 haze(-1.431,.891,2.001,1.181,'dfeaf1');haze(1.504,1.274,2.524,.819,'edf3f6')
 cue(1)
 for j in [-1,1]:
  bed(2.933*j,.264,1.188,1.643,.412,1)
  bed(2.886*j,-1.071,.944,.839,.281,1)
  for i in range(4):pine((2.247+i*.356)*j,.326+.298*sin(i),.293,.934+i*.178,True)
  pine(2.936*j,-.872,.324,.777,True)
  for i in range(9):
   a=i*.19*pi;stone(j*(2.777-.711*cos(a)),-.831+.833*sin(a),.126,.996,1)
 cue(2,'boat');vessel(-.283,-1.121,1.279,True)
 cue(3);shade(-.391,-1.128,.012,3.689,.967,.295)
 for x,y,k in [(-1.931,-1.597,1.12),(2.917,-1.671,1.13),(-1.187,.044,.887)]:
  ball(x,y,.073,.379*k,.17*k,.058*k,W,14,6)
 desc['fall']=['snow',72]
def towerYue():
 openSet('towerYue','岳阳楼记','北宋 · 范仲淹',[('阴晴',-2.549,1.428,2.981),('庙堂',1.496,.786,3.913),('江湖',-1.603,-1.344,1.361),('进退',2.161,-1.225,1.241)],(-.253,.419,1),1.014,'gold')
 jadeTile('5da2a7','365c5e');waves(145)
 cue(0)
 for i in range(8):rockspire(-3.229+i*.598,1.571,.016,.681,1.39+.864*cos(i*.94),4)
 sun(-1.242,1.636,2.687,.571,'f5bd4a');birds(-2.383,.949,2.329,.843)
 haze(-1.788,1.168,1.777,.817)
 cue(1)
 bed(1.788,.415,2.212,1.832,.407,4)
 box(1.763,.677,.541,3.366,2.038,.457,'a2926a',.055)
 pavilion(1.765,.674,.778,.85,3,False)
 blossom(3.449,-.714,.298,.976,1);blossom(.361,.66,.354,.785,3)
 cue(2,'boat');boat(-1.831,-1.296,.697)
 cue(3)
 for i in range(6):box(1.663,-.434-i*.173,.723-i*.089,1.767,.234,.126,'aa9673',.019)
 scholar(.566,-.921,.397,.668,teal,-.996,2)
 for i in range(10):
  stone(2.593+i*.121,-1.041+.212*sin(i),.286,.76);rush(2.593+i*.093,-.772+.132*sin(i),.379,.602)
 for j in range(5):bush(.144+.122*j,-.014+.142*j,.339,.64,flowers=True)
def littlePool():
 openSet('littlePool','小石潭记','唐 · 柳宗元',[('西行',-2.863,-.454,2.231),('水声',.022,1.241,2.518),('小潭',1.576,-1.279,.702)],(.231,.517,1),1.035,'sun')
 jadeTile('35b4a5','215b58');waves(137)
 cue(0)
 bed(-2.561,.082,1.486,1.857,.713,4)
 for j in range(4):rockspire(-2.764+j*1.664,1.422,.146,1.167,1.776+.602*(j%2),4)
 for i in range(4):
  bamboo(-3.153+i*.43,.437,.639,1.347+.141*sin(i),n=3)
  box(-3.191+i*.27,-1.887+i*.206,.223+i*.144,.582,.434,.191,'9e9677',.051)
 scholar(-2.421,-.66,.755,.663,'99563b',1.091)
 cue(1)
 for j in range(13):
  x=-.614+j*.101
  a=(x,1.517,1.888+.141*sin(j*.312));b=(x,.511,.176)
  tube(a,b,.096,'78cccb' if j%3 else 'c9efdc',.056,n=7)
  ball(x,.469,.124,.162,.137,.114,'d0f2e6',8,5)
 for j in [-1,1]:
  bed(1.089*j,1.389,.834,.819,.957,4);bamboo(1.127*j,1.264,.927,.963)
 bed(2.936,.256,1.079,1.745,.434,0);blossom(3.115,.688,.357,1.417,2)
 cue(2)
 for j in range(20):
  a=j*tau/25;stone(2.179*cos(a),-.413+1.373*sin(a),.058,R.uniform(.71,1.203))
 for j in range(6):
  x=-1.452+j*.542;y=-1.16+.556*sin(1.34*j)
  ball(x,y,.036,.197,.081,.042,'356c61',11,6,False,.129)
  geo([(x+.117,y,.035),(x+.277,y-.082,.033),(x+.257,y+.095,.041)],[(0,1,2),(2,1,0)],'447952')
 duckweed(2.741,-1.741,1.119,True)
 bush(-2.833,-.797,.676,.487,'368355',True);bush(-1.952,-.622,.719,.558,'528644')
 for j in range(11):stone(-2.311+j*.123,.542+.095*sin(j),.488,.773)
 for j in range(9):
  stone(-3.114+.25*j,-1.169-.111*sin(j),.419,.846);stone(2.377+.167*j,-.691-.126*sin(j),.412,.98)
  rush(2.242+.152*j,-.528-.183*sin(j),.442,.78,not j%3)
 desc['fall']=['leaf',17]


def cliffs(x,y,w,count=6,maximum=3.79,mode=0,z=.028):
 for j in range(count):
  t=j/(count-1)
  rockspire(x+t*w,y+.151*sin(t*4.813),z,.77*w/count+.197,maximum*(.424+.551*(.5+.5*cos(t*9.276+1.45))),mode)
def shoal(x,y,w,z=.23,n=12,mode=0):
 for j in range(n):
  t=j/(n-1);a=x+w*t;b=y+.128*sin(t*6.24)
  stone(a,b,z,.527+.576*R.random(),mode)
  if mode!=1 and j%3!=2:rush(a,b+.13,z+.092,.681,j%6==0)
def tower():
 openSet('tower','登鹳雀楼','唐 · 王之涣',[('落日',2.693,1.496,4.104),('黄河',1.042,-1.656,.656),('远眺',.332,.77,2.614),('登楼',-1.672,.159,3.661)],(.31,.445,1),1.058,'sunset')
 jadeTile('d79b47','78412b');waves(210,'gold')
 cue(0)
 cliffs(-.044,1.782,3.435,6,2.086,3)
 sun(2.151,1.731,3.176,.633,'fa8b31')
 haze(1.914,1.454,2.65,.859,'f3ca7b')
 for i in range(11):
  box(2.231+.073*sin(i*4.741),-.147+i*.133,.024,.382+i*.091,.057,.029,'fff19a',.006)
 cue(1)
 vessel(.864,-.899,.69)
 for j in range(4):stone(2.748+.286*j,-1.49+.151*j,.061,.709,2)
 cue(2)
 birds(1.207,1.212,2.671,.694)
 bed(-1.94,.016,2.269,1.993,.519,2)
 for i in range(8):box(-1.768,-.911-.144*i,.798-.066*i,1.837,.209,.141,'b38753',.016)
 scholar(-.567,-.781,.526,.763,teal,1.279)
 shoal(-3.462,-1.25,1.067,.286,5);shoal(-1.138,-1.59,.752,.147,4)
 for x,y,k in [(-3.427,-.016,1.37),(-.24,.417,1.283),(-2.991,-1.062,.829)]:blossom(x,y,.383,k,3,10)
 cue(3)
 box(-1.862,.383,.62,2.942,2.242,.443,'82543f',.064)
 box(-1.862,.383,.834,3.095,2.335,.142,'dac389',.037)
 pavilion(-1.874,.383,.893,.805,3,False,'314d54','bf381f')
def carriage(x,y,z,k):
 for i in [-1,1]:
  yy=y+.396*k*i
  arc(x,yy,z+.301*k,.322*k,.322*k,.038*k,'513822')
  disc(x,yy,z+.301*k,.102*k,.133*k,'976236')
  for j in range(8):
   a=j*pi/4
   tube((x,yy,z+.301*k),(x+.305*k*cos(a),yy,z+(.301+.304*sin(a))*k),.018*k,walnut,n=6)
  box(x+.812*k,yy,z+.411*k,2.179*k,.056*k,.076*k,oak,.021)
  for j in [1,-1]:box(x+.486*k*j,yy,z+.831*k,.058*k,.068*k,.837*k,wood,.021)
 box(x,y,z+.457*k,1.175*k,.763*k,.128*k,wood,.046)
 for i in range(4):box(x,y,z+(.553+.069*i)*k,1.083*k,.715*k,.062*k,'a65530')
 box(x,y,z+1.154*k,1.263*k,1.003*k,.121*k,'c15524',.047)
 for i in range(9):
  box(x+(i-4)*.132*k,y,z+1.216*k,.123*k,1.032*k,.069*k,'bf5933' if i%2 else 'efb353',.018)
def mountain():
 openSet('mountain','山行','唐 · 杜牧',[('石径',-.351,-.573,1.207),('人家',1.721,1.332,3.224),('停车',-1.227,-1.751,1.946),('霜叶',2.623,-.844,2.367)],(-.262,.495,1),1.041,'autumn')
 jadeTile('8d9342','6f4328')
 cue(0)
 cliffs(-3.252,1.617,5.728,6,3.477,3)
 bed(-1.526,.316,2.459,1.896,.462,2)
 bed(1.759,.141,2.127,2.019,.693,2)
 for j in range(20):
  t=j/19
  x=-.559+1.863*t-.365*sin(6.2*t)
  y=-1.719+2.965*t
  box(x,y,.059+.065*j,.889-.34*t,.302,.138,'d4c5a3' if j%2 else 'b4a181',.028,-.291+.372*cos(5*t))
 cue(1)
 bed(1.597,1.104,1.346,1.018,1.267,3)
 pavilion(1.87,1.21,1.279,.638,1,False,'304b55','9c4533')
 haze(.223,1.082,2.429,1.087);haze(2.496,1.522,2.516,.802)
 birds(-.652,1.161,3.216,.679)
 cue(2)
 carriage(-1.678,-1.56,.141,1.063)
 scholar(-.37,-1.887,.082,.694,'33605d',.792)
 cue(3)
 for x,y,z,k in [(-3.146,.647,.335,1.674),(-2.362,.18,.414,1.451),(-1.187,.223,.426,1.279),(-3.123,-.883,.359,1.222),(1.302,-.724,.64,.985),(2.491,-.678,.622,1.422),(3.467,.696,.384,1.819),(2.881,-1.773,.126,.728)]:blossom(x,y,z,k,1 if x<3 else 3)
 for i in range(61):
  x=R.uniform(-3.175,3.014);y=R.uniform(-2.261,-1.059)
  ball(x,y,.025,.072,.033,.017,R.choice(['ff9f24','eb3f11','ffa33b','fbd789']),5,3,True,x*y)
 shoal(.782,-1.887,1.781,.071)
 desc['fall']=['maple',38]
def night():
 openSet('night','枫桥夜泊','唐 · 张继',[('月落',-2.716,1.246,3.537),('渔火',-1.549,-1.842,1.629),('寒山寺',2.078,.729,3.879),('客船',.613,-1.49,.78)],(-.284,.415,1),1.031,'night')
 jadeTile('336485','243043');waves(145,'night')
 cue(0)
 cliffs(-3.166,1.556,5.329,6,2.31,2)
 sun(-2.197,1.746,2.871,.473,moon=True)
 haze(-2.218,1.144,2.546,.891,'b6c8d6')
 birds(-1.101,.842,2.842,.724)
 cue(1)
 for j in [-1,1]:
  bed(j*2.936,.436,1.132,1.649,.368,3)
  for i in range(3):
   blossom(j*(2.441+.449*i),-.498+i*.389,.314,1.048+i*.22,1 if not i else 3,9)
 archedBridge(-.672,.059,.293,.848,'ac442a')
 for j in [-1,1]:
  box(-.672+j*1.423,.073,.167,.25,.855,.34,'735038',.019)
 for x,y in [(-1.742,-1.423),(.445,-1.216)]:
  for j in range(8):
   box(x+.025*sin(j*2),y-.104*j,.026,.226+.101*sin(1.56*j),.051,.018,'ed963e' if j%2 else 'f9d277')
 cue(2)
 bed(1.957,1.137,1.298,1.341,.592,3)
 pavilion(1.801,.913,.566,.663,3,False,'263345','87442d')
 for j in range(6):
  box(1.754,-.165-.114*j,.541-.063*j,1.311,.146,.111,'677481',.013)
 cue(3)
 boat(-.762,-1.437,1.051)
 cyl(-1.738,-1.363,.781,.021,.827,'644533')
 path([(-1.742,-1.356,1.182),(-1.863,-1.531,1.168),(-1.866,-1.53,1.104)],.022,'71432b')
 ball(-1.866,-1.543,.988,.108,.112,.17,'ffaf32')
 for j in [1,-1]:cyl(-1.867,-1.537,.991+.128*j,.093,.039,'c03d1e')
def warbler(x,y,z,k,c='e9ba3a'):
 ball(x,y,z,.212*k,.132*k,.132*k,c,12,7,False,.415)
 ball(x+.149*k,y,z+.119*k,.128*k,.122*k,.122*k,'fff2c6')
 ball(x+.18*k,y-.095*k,z+.138*k,.021*k,.017*k,.024*k,ink)
 tube((x+.252*k,y,z+.107*k),(x+.364*k,y,z+.095*k),.037*k,'ee8a14',.003*k,7)
 for j in [-1,1]:leafShape((x-.019*k,y+j*.072*k,z+.043*k),(x-.39*k,y+j*.146*k,z+.281*k),.083*k,'644f3a',pi/2)
 leafShape((x-.166*k,y,z),(x-.347*k,y,z-.064*k),.062*k,'24484b',pi/2)
def bird():
 openSet('bird','鸟鸣涧','唐 · 王维',[('桂花',-2.613,-.372,2.59),('静夜',-1.186,1.352,3.123),('月出',.788,1.685,3.692),('山涧',2.244,-.963,1.361)],(.174,.496,1),1.061,'moon')
 jadeTile('3d909e','21465c');waves(186,'night')
 cue(1)
 cliffs(-3.069,1.783,6.126,7,3.348,1)
 haze(-1.837,1.629,2.236,.756,'bccbd1')
 bed(2.572,.039,1.42,1.993,.491,3);bed(-2.552,.122,1.517,1.969,.362,3)
 for j in range(5):pine(2.13+j*.359,.513+.172*sin(j),.401,1.301+.586*cos(j))
 cue(0)
 blossom(-2.65,.168,.332,1.947,4)
 for j in range(73):
  t=2.436*j;a=.442+.49*R.random()
  x=-2.614+cos(t)*a;y=.097+sin(t)*a
  ball(x,y,1.734+.224*sin(t*2)+R.uniform(.041,.675),.047,.057,.047,'f6dc88',6,4)
 for i in range(6):rush(-3.311+.309*i,-.873,.356,.717,True)
 scholar(-1.706,-.735,.387,.664,'eee8cf',1.051)
 cue(2)
 sun(.475,1.626,3.358,.526,moon=True)
 haze(.812,1.664,2.999,.957,'b6cede')
 for j in range(2):warbler(-.781+.727*j,-.048-.116*j,1.816+.647*j,1.075-.132*j)
 cue(3)
 for j in range(8):bush(2.082+.22*j,-.931+.251*cos(j*1.172),.408,.548,'286754',j%3==1)
 for j in range(9):
  path([(.414+.052*j,1.476,1.287),(.307+.064*j,.96,.427),(.246+.061*j,.742,.053)],.071,'dbf5e6' if j%2 else '72cfc8')
  stone(1.034+.233*j,-1.197+.188*cos(j),.142,.891)
  stone(-1.042-.264*j,-1.411+.177*sin(j),.156,.812)
 archedBridge(.118,-.778,.402,.786,'744831')
 duckweed(1.181,-1.952,1.27);duckweed(-.817,-1.913,1.252,True)
 desc['fall']=['osmanthus',21]


def scrollArt(x,y,z,k=1,accent='2c615b'):
 box(x,y,z+.008*k,.793*k,.555*k,.024*k,'fdf3d1')
 for i in [-1,1]:
  tube((x+.374*i*k,y-.311*k,z+.042*k),(x+.374*i*k,y+.311*k,z+.042*k),.055*k,accent,n=12)
  tube((x+.374*i*k,y-.381*k,z+.042*k),(x+.374*i*k,y+.381*k,z+.042*k),.026*k,gold,n=9)
 for i in range(6):box(x+(.236-.091*i)*k,y+.029*k,z+.022*k,.015*k,(.236+.087*sin(i*2.2))*k,.008*k,'9e805a')
 box(x-.227*k,y-.177*k,z+.024*k,.067*k,.059*k,.009*k,red)
def writingDesk(x,y,z,k=1):
 for i in [-1,1]:
  for j in [-1,1]:
   xx=x+i*.893*k;yy=y+j*.362*k
   box(xx,yy,z+.265*k,.135*k,.132*k,.533*k,'723c26',.019)
   box(xx,yy,z+.056*k,.211*k,.157*k,.076*k,'542d20',.014)
   box(xx,yy,z+.406*k,.182*k,.171*k,.034*k,oak)
  box(x,y+.369*k*i,z+.408*k,1.805*k,.073*k,.143*k,'673723')
 box(x,y,z+.563*k,2.235*k,1.001*k,.173*k,'70412b',.056)
 box(x,y,z+.639*k,2.165*k,1.013*k,.053*k,'ac622f',.023)
 scrollArt(x-.163*k,y,z+.672*k,k)
 cyl(x+.656*k,y+.157*k,z+.823*k,.113*k,.316*k,'714632')
 for i in range(5):
  X=x+k*(.624+i*.021);u=X+.054*(i-2)*k
  tube((X,y+.142*k,z+.887*k),(u,y+.139*k,z+1.228*k),.013*k,'dfac5e',n=6)
  tube((u,y+.139*k,z+1.207*k),(u+.014*(i-2)*k,y+.141*k,z+1.349*k),.031*k,ink,.002*k,8)
 ball(x+.606*k,y-.239*k,z+.688*k,.176*k,.126*k,.058*k,'38494b',14,7)
 for j in range(3):box(x-.789*k,y,z+k*(.722+j*.119),.421*k,.523*k,.098*k,deep if j%2 else 'c89d57',.016,(-1)**j*.026)
def study():
 openSet('study','劝学','战国 · 荀子',[('为学',-.788,.853,3.143),('蓝草',-2.994,-1.002,2.191),('水与冰',2.487,-1.341,1.761)],(.233,.458,1),1.041,'jade')
 floorPlate('wood','306264')
 shade(0,0,-.392,10.291,7.164,.42)
 cue(0)
 for j in range(5):
  X=(j-2)*1.078;Y=1.286+j%2*.21
  box(X,Y,1.706,1.041,.116,3.261,'703f33',.06);box(X,Y-.078,1.707,.926,.086,2.899,'f7dfb4',.02)
  for v in range(3):
   x=X-.294+.296*v;h=1.377+.466*cos(x*1.747)
   ring=[(x-.182,Y-.131,.287),(x-.173,Y-.131,h-.626),(x-.046,Y-.131,h+.161*sin(x*2.5)),(x+.081,Y-.131,h-.073),(x+.192,Y-.131,h-.587),(x+.213,Y-.131,.288)]
   geo(ring,[(0,1,2,3,4,5),(5,4,3,2,1,0)],['709882','6f8f77','8cae8a'][v])
  for s in [-1,1]:box(X,Y-.113,1.7+s*1.53,1.023,.068,.044,gold)
 disc(1.13,1.256,2.507,.343,.037,'dc6633')
 birds(-1.211,1.071,2.338,.775)
 scholar(-.242,.512,.05,1.781,'287d74',.171,2);writingDesk(-.271,-.693,.034,1.448)
 cue(1)
 for j in range(3):
  x=-3.076+.252*j;y=-.051-.477*j
  cyl(x,y,.358,.321,.696,'225868',.42)
  cyl(x,y,.691,.464,.119,'e1d49a')
  cyl(x,y,.758,.376,.021,'2147a1')
  for i in range(4 if j<2 else 1):
   angle=i*2.448
   a=(x,y,.803);b=(x+.28*cos(angle),y+.232*sin(angle),1.881+.263*sin(j+i))
   tube(a,b,.018,'466843',.012,7)
   for u in range(5):
    pos=Vector(a).lerp(Vector(b),.193+.172*u)
    for s in [-1,1]:
     leafShape(pos,pos+Vector((.256*s,.145*sin(u),.139)),.084,'245845' if u%3 else '4c885d',pi*.5+.427)
 cue(2)
 cyl(2.494,-.692,.361,.964,.663,'628f94',1.023)
 for z,c in [(.224,'d98937'),(.635,'d59f5b'),(.732,'f9dfb7')]:cyl(2.494,-.692,z,1.051,.063,c)
 cyl(2.494,-.692,.771,.975,.059,'4ca9b7')
 for i in range(7):
  x=2.464+cos(i*2.411)*.594;y=-.694+sin(i*2.411)*.484;z=.824+.136*sin(i*4)
  box(x,y,z,.464,.472,.456,'b8ebf3',.081,i*.87)
  box(x,y,z+.221,.401,.412,.035,'dcf8fa',.013,i*.87)
  box(x-.111,y-.104,z+.246,.167,.037,.012,'f1ffff',.003,.742)
 bamboo(3.154,1.095,.045,1.654,n=7)
def teacher():
 openSet('teacher','师说','唐 · 韩愈',[('求学',-2.273,-1.028,2.09),('授业',.048,.826,3.299),('疑问',2.147,-.916,2.127),('从师',.063,-1.419,1.046)],(-.237,.473,1),1.051,'study')
 floorPlate('wood','703b29');shade(0,0,-.394,10.45,7.507,.491)
 G('wall')
 box(0,2.272,1.706,7.88,.12,3.401,'c4d8c4')
 box(0,2.218,3.331,7.992,.24,.216,'6c452a')
 for j in [1,-1]:
  wallScreen(j*2.676,2.079,.253,2.057,2.858,'9d6438',13)
  for s in [1,-1]:
   x=j*(2.621+1.12*s)
   cyl(x,1.987,1.704,.119,3.391,'733723')
   for z in [.17,3.112]:cyl(x,1.987,z,.155,.142,honey)
  box(j*.915,2.071,1.809,.45,.056,2.123,'fff4d4')
  for i in range(6):box(j*.915,2.02,2.55-.315*i,.176,.033,.15,'775736',.025,i*.43)
  bamboo(j*3.256,.649,.028,1.62,n=5)
 cue(1)
 box(0,.713,.208,3.707,2.021,.344,'a15b31',.041)
 box(0,.742,.401,3.794,2.096,.128,'c67e46',.029)
 scholar(-.056,1.07,.467,1.821,'1e5156',-.066,2)
 writingDesk(0,.026,.392,1.13)
 for i,sign in [(0,-1),(2,1)]:
  cue(i)
  y=-.561;X=sign*2.383
  box(X,y-.102,.058,1.687,1.639,.065,'d9c083',.027)
  scholar(X,y+.191,.101,1.192,'27676b' if i else '984e29',-sign*2.306)
  writingDesk(sign*2.296,y-1.016,.051,.933)
 cue(3)
 writingDesk(-.046,-1.551,.036,1.031)
def orchid():
 openSet('orchid','兰亭集序','东晋 · 王羲之',[('惠风',-2.771,.441,2.753),('俯仰',.421,1.166,3.546),('曲水',1.553,-1.447,1.457)],(.286,.557,1),1.056,'spring')
 jadeTile('48a79c','2a664f');waves(154)
 G('cliffs')
 cliffs(-2.671,1.726,5.578,6,3.679,4)
 bed(-2.297,.161,1.786,2.04,.35);bed(2.286,.819,1.713,1.52,.494)
 bed(2.894,-.713,1.031,1.416,.418);bed(-.589,-1.43,.897,.385,.321)
 cue(0)
 for j in range(4):
  bamboo(-3.576+j*.458,.748+.263*sin(j),.348,1.351+.284*cos(j),n=4)
 blossom(-2.955,-.467,.299,1.291,0)
 for i in range(9):rush(-3.377+i*.282,-1.047+.216*cos(i*.773),.345,.759,True)
 cue(1)
 pavilion(2.215,.98,.494,.765,1,True,'274f56','924d25')
 birds(.932,1.423,3.117,.844)
 haze(.387,1.712,2.638,.815)
 scholar(1.1,.329,.535,.847,'257b73',-.524)
 cue(2)
 scholar(-1.219,-.415,.386,.896,'674a39',.766)
 scholar(2.637,-.862,.429,.864,'b7592d',-.826)
 writingDesk(-1.717,-.954,.356,.471)
 for i in range(6):
  y=-2.248+.638*i;x=.329+.583*cos(i*.971)
  cyl(x,y,.085,.097,.141,'973e29',.157);cyl(x,y,.157,.131,.023,'d1ac62')
  for j in [-1,1]:ball(x+j*.151,y,.137,.058,.089,.03,red)
  for j in range(2):
   path([(x+.238*cos(t)*(1.205+j*.38),y+.173*sin(t)*(1.218+j*.34),.031) for t in np.linspace(-pi,.205,14)],.009,'d2ecd7',5)
 shoal(-2.542,-1.623,1.093,.151,6)
 shoal(2.574,-1.707,1.043,.172,6)
 duckweed(-.9,-1.848,1.204,True)
 desc['fall']=['leaf',18]

def citizen(i,x,y,angle,c,k=1,male=False,prop='',z=.033):
 # Use the same articulated figures as the English stories, grouped here by passage.
 old=streets.G
 try:
  streets.G=lambda tag:cue(i,'figure'+str(len(desc['shadows'])))
  streets.desc=desc
  actor(int(male),x,y,angle,c,k,prop,z)
  shade(x,y,z+.016,1.775*k,1.137*k,.402)
 finally:streets.G=old
 cue(i)
def community(mode='wood',trim='8a493f',wall=None):
 floorPlate(mode,trim);shade(.043,-.036,-.394,10.322,7.736,.458)
 if wall:streets.wall(wall,3.611)
def softLamp(x,y,z,k,c='f9bc54'):
 cyl(x,y,z,.116*k,.278*k,ink)
 cyl(x,y,z+.173*k,.091*k,.136*k,bronze)
 ball(x,y,z+.329*k,.207*k,.204*k,.205*k,'fff1ad',17,11)
 cyl(x,y,z+.493*k,.352*k,.221*k,c,.095*k)
 cyl(x,y,z+.591*k,.119*k,.119*k,deep)
 ball(x,y,z+.694*k,.079*k,.08*k,.092*k,gold)
 for j in range(5):
  a=j*pi/4
  tube((x+.309*cos(a)*k,y-.087,z+.327*k-.268*k*sin(a)),(x+.43*cos(a)*k,y-.089,z+.324*k-.386*k*sin(a)),.011*k,'ffdf75',n=6)
def lampPost(x,y,z,k=1):
 cyl(x,y,z+.121*k,.213*k,.241*k,ink,.131*k)
 cyl(x,y,z+1.027*k,.075*k,1.731*k,'254969',.049*k)
 for j in [.311,.423,1.776]:cyl(x,y,z+j*k,.087*k,.071*k,'d99538')
 softLamp(x,y,z+1.973*k,k)
def paperBoat():
 openSet('paperBoat','一盏灯','叙事散文',[('门廊',-1.577,.558,3.692),('台阶',-1.289,-1.299,.938),('开关',1.816,.533,2.017),('包裹',2.113,-1.326,1.431)],(.317,.466,1),1.016,'dusk')
 community('stone',deep,'638296')
 cue(0)
 box(-1.293,.989,.391,4.508,2.139,.693,'a37858',.044)
 for j in range(6):box(-1.296,.146+j*.344,.749,4.64,.343,.105,'d39251',.017)
 for j in [-1,1]:
  x=-1.324+2.046*j
  box(x,.047,2.125,.216,.232,2.777,walnut,.025)
  for z in [1.081,3.187]:box(x,.047,z,.294,.31,.117,oak,.013)
  streets.window(-1.306+1.41*j,2.057,2.039,.873,1.577,'eda451')
 box(-1.292,.987,3.546,4.658,2.4,.176,'254969',.044)
 for i in range(16):box(-3.442+i*.291,.991,3.691,.274,2.396,.122,'3f7c89',.056)
 box(-1.342,1.941,1.874,1.45,.171,2.147,'703427',.019)
 box(-1.342,1.834,1.896,1.197,.068,2.112,'bf643d',.023)
 for j in [1,-1]:box(-1.348,1.783,1.891+.491*j,.896,.06,.786,'9c4e33',.021)
 ball(-.853,1.712,1.751,.063,.044,.062,'ecc169')
 tube((-1.359,-.18,3.517),(-1.359,-.18,3.19),.031,ink,n=8)
 softLamp(-1.36,-.174,2.731,1.21,'c45427')
 cue(1)
 for j in range(4):
  box(-1.447,-.257-j*.377,.695-.188*j,2.111,.419,.226,'855538',.021)
  box(-1.447,-.265-j*.377,.804-.188*j,2.231,.444,.067,'e0a859',.014)
 citizen(1,-2.578,.662,.548,'205576',.982,True,'',.818)
 planter(-3.258,-1.075,.033,.896)
 cue(2)
 box(1.248,1.189,1.822,.205,1.778,3.667,cream,.042)
 streets.window(2.68,2.001,2.351,1.678,1.716,'417aa0')
 box(1.772,1.948,1.437,.269,.115,.373,cream,.032)
 box(1.768,1.878,1.437,.121,.044,.212,'90b5b8',.022)
 citizen(2,2.598,.554,-.822,'e89332',.929,False,'scarf')
 cue(3)
 streets.parcel(2.08,-1.298,.042,1.468,.936,.883)
 cyl(2.102,-1.234,.991,.221,.108,deep)
 ball(2.105,-1.234,1.122,.187,.184,.22,cream)
 streets.parcel(3.146,-.639,.032,.639,.731,.594)
 planter(.378,-.132,.048,.731)
def fluff(x,y,z,k=1,heading=.231,c='fff7d8',n=22):
 dx=sin(heading);dz=cos(heading)
 def P(u,v,h):return x+k*(u*dz+h*dx),y+k*v,z+k*(h*dz-u*dx)
 end=P(0,0,.384)
 tube(P(0,0,-.042),end,.013*k,'ad8238',.008*k,7)
 tube(P(0,0,-.348),P(0,0,-.164),.008*k,'ad5e18',.073*k,8)
 tube(P(0,0,-.164),P(0,0,0),.073*k,'b58025',.02*k,8)
 for j in range(n):
  a=j*2.39;r=.261+.172*((j*.618)%1)
  u=P(r*cos(a),r*sin(a),.479+.18*sin(j*4.32))
  tube(end,u,.009*k,c,.017*k,5)
  ball(*u,.029*k,.026*k,.038*k,cream,6,3)
def dandelion(x,y,z,k=1,bloom=True):
 a=x-.203*k;h=z+1.633*k
 path([(x-.203*t*t*k,y+.066*sin(pi*t),z+t*1.633*k)for t in np.linspace(0,1,12)],.037*k,'629246')
 for j in range(12):
  t=2.4*j;w=.473+.279*sin(j*1.727)
  v=(x+cos(t)*w*k,y+sin(t)*w*k,z+k*(.231+.29*(1+sin(j*2.45))))
  leafShape((x,y,z),v,.122*k,['218052','4a993d','8eb735'][j%3],t+pi/2)
  tube((x,y,z),v,.008*k,'c5d656',.003*k,n=5)
 if bloom:
  ball(a,y,h,.114*k,.118*k,.123*k,'e1ad46')
  for j in range(146):
   t=2.4*j;v=(j/145)*2-1;b=sqrt(max(0,1-v*v));r=.438+.042*sin(j)
   if v>.56 and cos(t)>.611:continue
   p=Vector((a,y,h))+Vector((cos(t)*b,sin(t)*b,v))*r*k
   tube((a,y,h),p,.007*k,'f1e4bb',.011*k,5)
   ball(*p,.044*k,.056*k,.046*k,W,7,4)
 else:
  for i in range(73):
   t=i*2.401;w=.12+.142*sin(i*.867);l=(a+w*k*cos(t),y+w*k*sin(t),h+k*(.216-.4*w+.025*sin(i)))
   tube((a,y,h),l,.013*k,'fabf21' if i%2 else 'ffdb43',.025*k,5)
def seeds():
 openSet('seeds','一粒种子的旅行','说明文',[('冠毛',-1.878,-.006,4.284),('小伞',.678,-.034,3.228),('慢落',2.106,-1.133,1.472),('远行',2.973,.298,3.532)],(-.096,.354,1),1.069,'spring')
 jadeTile('80b458','754724',b=2.269)
 cue(0)
 bed(-1.789,.224,2.09,1.624,.386,4)
 dandelion(-1.656,.118,.375,1.744);dandelion(-2.955,.014,.258,1.098,False)
 for i in range(9):rush(-2.847+.276*i,-.858+.197*cos(i*1.268),.291,.857)
 cue(1)
 fluff(.632,-.567,1.987,1.631,-.326,n=42)
 cue(2)
 fluff(1.984,-.886,.883,.792,.497)
 dandelion(2.975,-.359,.011,.728,False)
 for j in range(8):bush(1.497+.231*j,.483+.24*sin(j*1.29),.017,.79,'6a9f47',True)
 cue(3)
 for j in range(7):
  x=.522+.48*j;f=j*.895
  fluff(x,.437+.273*sin(f),3.728-.313*j+.26*cos(1.735*j),.438+.262*(.5+.5*sin(f)),.62*sin(f)+.371)
 for j in range(3):
  path([(.346+2.217*t,1.319,1.834+j*.779+.229*sin(t*5.356+j*.452)) for t in np.linspace(0,1,23)],.018,'99c8b7',6)
 for j in range(19):stone(-3.314+.358*j,-1.495+.28*sin(1.15*j),.017,.378+.578*R.random())
 desc['fall']=['seed',15]
def classroom():
 openSet('classroom','论据的力量','议论文',[('讨论',-1.751,-.284,2.828),('答案',1.243,-.851,2.486),('花圃',.462,1.299,1.832),('照明图',2.846,-1.197,2.216)],(.316,.491,1),1.032,'study')
 community('grass','265858')
 for i in range(11):
  for j in range(3):
   box(-3.526+.704*i,-1.896+.687*j,.034,.679,.662,.069,'e1c497' if j%2 else 'cdb493',.008)
 cue(2)
 crate(-.557,1.256,.056,4.773,1.013,.633,walnut)
 for i in range(12):
  x=-2.666+i*.37
  bush(x,1.302,.441,.905,'2c8b56',True)
  pots(x,1.18,.439,.744+.203*sin(i))
 blossom(2.819,1.35,.023,2.146,2)
 lampPost(-3.243,.62,0,1.371);lampPost(2.033,.684,0,.924)
 citizen(0,-1.851,-.773,.756,'278474',1.051,False,'pass',.071)
 citizen(1,.587,-.943,-.978,'d78332',.933,True,'bag',.071)
 cue(3)
 for j in [-1,1]:
  box(2.696+j*.577,-.899,.926,.072,.099,1.826,wood,.011)
  box(2.694+j*.576,-.876,.092,.159,.696,.089,walnut,.019)
 box(2.691,-.999,1.375,1.783,.143,1.123,walnut,.041)
 box(2.686,-1.081,1.361,1.637,.035,.973,'f0efe0')
 for j in range(4):
  x=2.173+.32*j
  box(x,-1.111,1.487,.27,.027,.282,'75ae78',.016)
  box(x,-1.112,1.19,.313,.03,.157,'eda856',.013)
  if j!=1:disc(x,-1.155,1.024,.068,.031,deep)
def schooldesk(x,y,z,k=1,prop=0):
 for i in [-1,1]:
  for j in [-1,1]:
   X=x+.61*k*i;Y=y+.347*k*j
   box(X,Y,z+.432*k,.071*k,.072*k,.864*k,'405662',.012)
   box(X,Y,z+.052*k,.088*k,.093*k,.117*k,ink,.015)
  box(X,y,z+.375*k,.065*k,.736*k,.06*k,'63737a')
 box(x,y,z+.812*k,1.322*k,.71*k,.227*k,'94623e',.036)
 box(x,y,z+.972*k,1.51*k,.938*k,.128*k,'e6ac64',.061)
 if prop:
  for j in range(prop):
   box(x-.123*k,y,z+(1.094+.122*j)*k,.852*k,.491*k,.124*k,[jade,red,blue][j%3],.016)
   box(x-.12*k,y-.028*k,z+(1.094+.122*j)*k,.82*k,.449*k,.084*k,cream)
def satchel(x,y,z,k,c):
 box(x,y,z+.393*k,.611*k,.394*k,.768*k,c,.107)
 box(x,y-.184*k,z+.293*k,.501*k,.146*k,.327*k,c,.052)
 box(x,y-.265*k,z+.361*k,.356*k,.021*k,.025*k,cream)
 box(x,y-.066*k,z+.461*k,.614*k,.355*k,.027*k,cream)
 arc(x,y,z+.774*k,.125*k,.091*k,.027*k,ink,0,0,pi,11)
 for j in [-1,1]:
  arc(x+.207*k*j,y,z+.361*k,.153*k,.283*k,.023*k,deep,pi/2,-pi/2,pi/2,8)
def viewpoint():
 openSet('viewpoint','窗边的座位','小说',[('空座',-2.681,-.188,1.829),('猜测',-1.033,-.954,2.687),('进门',2.264,.732,3.073),('书包',.905,-1.575,1.117)],(-.302,.492,1),1.012,'study')
 community('wood','28756f','b7d6ca')
 cue(0)
 streets.window(-2.124,1.982,2.062,2.909,2.281)
 pots(-2.92,1.744,.997,.853);pots(-2.39,1.754,1.011,.616)
 clock(.233,1.872,2.864,1.242)
 for i in range(2):
  y=.772-i*1.808
  schooldesk(-2.674,y-.456,.042,.987,i)
  seat(-2.686,y+.226,.041,.713,'a66f3e')
 citizen(1,-1.11,-.703,.654,'219679',1.06,False,'scarf')
 cue(2)
 box(2.141,1.917,1.626,2.862,.083,3.293,walnut,.046)
 box(2.138,1.846,1.568,2.582,.1,3.122,'84bfce')
 for j in [-1,1]:box(2.138+1.386*j,1.812,1.676,.089,.162,3.225,oak)
 citizen(2,2.977,.971,-.663,'395f76',1.216,True,'pass')
 citizen(2,1.468,.304,-.625,'d1893d',.876,False)
 for dx in [-.398,.402]:
  x=1.427+dx
  tube((x,.267,1.151),(x-.114,-.227,.063),.034,'7c643c',n=9)
  box(x,.178,1.14,.086,.346,.073,walnut,.018)
  cyl(x-.114,-.224,.12,.052,.129,dark)
 cue(3)
 for j in range(3):
  x=-1.711+j*1.252
  satchel(x,-1.77+.301*sin(j*1.575),.046,.804,[blue,'bd7523','b04435'][j])
  shade(x,-1.723,.05,.951,.659,.334)
 planter(3.361,-1.492,.042,.96)
def parasol(x,y,z,k=1,c='ed653a',alternate='fbd27e'):
 cyl(x,y,z-.736*k,.022*k,1.932*k,deep)
 arc(x+.095*k,y,z-1.631*k,.093*k,.142*k,.024*k,walnut,0,-pi,.127,13)
 n=12
 for i in range(n):
  a=2*pi*i/n;pts=[]
  for v in [.004,.38,.685,.883,1]:
   pts.extend([(x+1.304*k*v*cos(t),y+1.304*k*v*sin(t),z+k*(.067-.41*v*v+.033*sin((t-a)*n/2)))for t in np.linspace(a,a+tau/n,5)])
  f=[]
  for j in range(4):
   for m in range(4):
    u=j*5+m;f.extend([(u,u+5,u+6,u+1),(u+1,u+6,u+5,u)])
  geo(pts,f,c if i%2 else alternate,True)
  path(pts[::5],.011*k,cream,6)
 cyl(x,y,z+.091*k,.039*k,.206*k,deep)
def umbrella():
 openSet('umbrella','藏起来的伞','微型小说',[('书包',-2.729,-.948,1.071),('等候',1.628,-.774,3.744),('相遇',-.007,-1.364,2.361),('旧伞',3.309,-1.228,1.758)],(.217,.433,1),1.036,'rain')
 community('street','1b4d72')
 G('wall')
 streets.facade(-1.974,1.562,.041,3.444,3.286,'ba543c','77a8c6',False)
 streets.facade(1.133,1.597,.042,2.778,3.785,'dda456')
 clock(1.136,.842,3.013,1.281)
 for j in range(3):streets.window(-3.089+j*1.104,.848,2.367,.883,.936)
 lampPost(-3.372,.393,.032,1.151)
 blossom(3.049,1.344,.011,2.288,4)
 for i in range(9):
  x=-3.076+.716*i;y=-1.913+.337*sin(2.322*i)
  ball(x,y,.037,.452,.215,.014,'a9d4da')
 cue(0);satchel(-2.374,-1.165,.041,1.048,'28699a')
 citizen(1,1.061,-.353,-.786,'2c7e72',1.202,False)
 parasol(.611,-.556,3.233,1.287)
 citizen(2,-.503,-.763,.906,'d68d2e',.889,True,'bag')
 cue(3)
 tube((2.917,-.997,.152),(3.226,-.967,1.291),.047,'283c51',n=8)
 tube((2.921,-.997,.189),(3.168,-.97,1.08),.031,'336997',.163,n=10)
 arc(3.335,-.97,1.277,.109,.171,.024,wood,0,-.067,pi+.01,12)
 desc['fall']=['rain',77]

def rhetoric():
 openSet('rhetoric','修辞手法辨析','语言运用',[('花苞',-2.296,-.889,2.354),('银带',.677,.983,3.635),('教室',2.537,-.123,2.493)],(-.297,.477,1),1.061,'spring')
 jadeTile();waves(123)
 cue(1)
 rockspire(.267,1.182,.017,1.931,3.501,4);rockspire(-1.361,1.513,.015,.87,2.627)
 rockspire(1.281,1.593,.007,1.091,2.273)
 path([(1.897*(1-.646*t)*cos(t*8.87+2.479)+.246,1.143+(1-.591*t)*1.623*sin(t*8.87+2.479),.416+2.427*t)for t in np.linspace(0,1,73)],.063,'f8fbf3',7)
 haze(.361,.69,2.232,.618);birds(-1.312,1.481,2.822,.883)
 cue(0)
 bed(-2.477,-.108,1.618,1.949,.374)
 for i in range(5):
  t=i*2.39;x=-2.497+.879*cos(t);y=-.418+.552*sin(t);h=1.038+.505*sin(t*2.21)
  path([(x-.086,y,.357),(x-.134,y,h*.76),(x,y,h+.356)],.027,'347451',7)
  for sign in [1,-1]:
   leafShape((x-.07,y,h*.733),(x+.415*sign,y,h+.111),.126,'609739',.711)
  for j in range(7):
   a=2.398*j
   ball(x+.131*cos(a),y+.122*sin(a),h+.439,.131,.098,.212,['ef8393','fbbaa0','dc5e72'][j%3],10,7,False,a)
  if i<3:blossom(-3.327+.478*i,.817,.367,.96+.441*sin(i),0,n=8)
 shoal(-3.031,-1.324,1.565,.226,9)
 cue(2)
 bed(2.573,.054,1.464,1.786,.37)
 box(2.673,.477,1.281,2.483,1.535,1.836,'e3984a',.083)
 for i in range(3):streets.window(1.943+i*.722,-.296,1.351,.553,1.151)
 box(2.693,.506,2.225,2.696,1.736,.152,deep,.062)
 clock(2.684,-.436,2.165,.672)
 for i in range(4):bush(1.658+.487*i,-.689,.373,.843,flowers=True)
 duckweed(.613,-1.646,1.211,True);duckweed(-.367,-1.567,1.182)
 desc['fall']=['petal',25]
def idiom():
 openSet('idiom','成语与使用对象','语言运用',[('船长',-.47,-.823,3.181),('交流',1.575,-1.175,2.518),('手稿',-2.751,-1.004,1.897)],(.226,.461,1),1.059,'sun')
 jadeTile('4599a8','245672');waves(154,'ice')
 G('floor')
 for i in range(12):
  box(-3.222+i*.584,-.676,.268,.568,2.807,.224,'be7c41' if i%2 else 'ce9452',.019)
 for j in [-1,1]:
  for i in range(6):
   x=-3.279+i*1.298;y=-.686+j*1.318
   cyl(x,y,.329,.114,.871,walnut)
   for k in range(3):cyl(x,y,.511+.079*k,.13,.061,'e8c279')
   if i>0 and j==1:path([(x-1.298*q,y,.641-.216*sin(q*pi)) for q in np.linspace(0,1,12)],.03,'f6c87e',6)
 cue(0);cliffs(-3.044,1.714,6.338,7,2.632,1)
 birds(.027,1.79,2.694,1.054)
 for j in [1,-1]:
  x=2.536*j
  cyl(x,1.19,1.401,.038,2.773,walnut)
  geo([(x,1.154,2.741),(x,1.154,.889),(x-.913,1.154,.889)],[(0,1,2),(2,1,0)],'fff5ce')
  geo([(x+.053,1.154,2.466),(x+.053,1.154,.919),(x+.711,1.154,.919)],[(0,1,2),(2,1,0)],'cb4d2f')
 citizen(0,-.394,-.384,.628,'204769',1.118,True,'pass',.401)
 cyl(-.394,-.384,2.773,.475,.249,cream,.504);cyl(-.394,-.384,2.678,.489,.107,deep)
 ball(-.247,-.647,2.666,.451,.279,.062,dark,14,6)
 disc(-.346,-.864,2.775,.068,.042,gold)
 citizen(1,1.553,-.926,-.839,'b95437',.921,False,'scarf',.401)
 cue(2)
 writingDesk(-2.241,-.711,.395,.854)
 streets.parcel(-2.989,.092,.386,.81,.617,.67)
 crate(2.883,-.814,.391,.848,.752,.72,'ad672e')
def correct():
 openSet('correct','病句诊断与修改','语言运用',[('阅读',-2.277,-.464,2.348),('节水',.413,.418,2.829),('动作',2.579,-.689,2.358)],(-.252,.426,1),1.048,'jade')
 community('wood',teal,'a3cebf')
 cue(0)
 streets.bookcase(-2.81,1.571,.04,1.934,3.394,5)
 schooldesk(-2.189,-1.196,.034,1.214,3)
 citizen(0,-1.88,.159,.574,'9d4235',1,False,'pass')
 cue(1)
 streets.window(.109,1.961,2.321,2.616,1.901)
 box(.533,.825,.525,1.784,1.017,1.046,teal,.058)
 for i in range(3):
  box(.543,.342,.23+.324*i,1.64,.071,.248,'398879',.017)
  box(.51,.286,.23+.324*i,.317,.05,.066,honey,.017)
 box(.533,.887,1.099,1.906,1.213,.183,cream,.053)
 cyl(.553,.689,1.263,.516,.331,'c8e4e1',.637)
 cyl(.553,.689,1.434,.588,.031,'63bfd4')
 path([(.714,1.243,1.221),(.714,1.243,1.97),(.714,.739,1.97),(.714,.739,1.851)],.056,'657c87',9)
 for i in range(2):ball(.71,.742,1.539+i*.147,.033,.032,.05,'37b5dc',11,6)
 pots(-.197,1.106,1.214,.823)
 cue(2)
 streets.window(2.697,1.974,2.247,1.942,1.641)
 citizen(2,2.491,-.564,-.686,'dd8233',1.034,True,'cap')
 planter(3.36,.849,.03,.962)
 satchel(.419,-1.469,.041,1.122,'38799e')
def punct():
 openSet('punct','标点与句意','语言运用',[('句末',-2.364,-.283,2.328),('选择',0,-.479,3.59),('提示',2.477,-.367,2.326)],(.218,.429,1),1.041,'sunset')
 jadeTile('36858f',deep);waves(148,'ice')
 G('cliffs')
 cliffs(-3.148,1.776,6.186,8,2.283,3)
 sun(.914,1.799,2.776,.636,'f38429');haze(.737,1.273,2.43,.948,'ffc979')
 birds(-1.111,1.487,2.471,.91)
 for j,col in enumerate([teal,'ca492e','d18b27']):
  cue(j)
  x=(j-1)*2.401;y=-.542+.244*(j!=1)
  r=1.131 if j==1 else .909
  cyl(x,y,.189,r,.367,'214757',n=32)
  cyl(x,y,.389,r*1.012,.067,gold,n=32)
  cyl(x,y,.486,r,.161,'f4eacf',n=32)
  if j==0:arc(x,y,1.193,.422,.423,.139,col,n=40)
  if j==1:
   arc(x,y,2.243,.536,.512,.149,col,0,-.98,pi-.146,30)
   path([(.536*cos(-.98),y,2.243+.512*sin(-.98)),(.039,y,1.677),(0,y,1.424)],.153,col)
   ball(0,y,.979,.173,.172,.171,col,14,9)
  if j==2:
   for h in [.921,1.594]:disc(x,y,h,.191,.269,col,22)
  duckweed(x-.386,-1.715,1.117,j%2==0)
 for j in range(2):bush(-3.104+j*6.216,.927,.211,1.303,flowers=True)
def chain():
 openSet('chain','叙事顺序拼接','写作训练',[('萌芽',-2.932,-.442,1.944),('寄信',.023,-.369,3.178),('闹钟',2.497,-.611,2.322)],(.279,.491,1),1.045,'spring')
 community('grass','36624a')
 for i in range(14):
  x=-3.611+i*.561
  box(x,-1.853,.039,.542,.86,.064,'d4bb91',.024)
  box(x,1.974,.724,.35,.099,1.413,'f5e9c4',.053)
  cyl(x,1.971,1.496,.175,.217,'dca254',.019,4)
  if i%2==0:bush(x,1.37,.013,.873,'538e47',True)
 for z in [.561,1.108]:box(0,2.092,z,7.935,.151,.144,'bf8057',.019)
 cue(0)
 blossom(-2.976,1.133,.016,2.201,0)
 for j in range(3):
  x=-3.026+.763*j;y=-.722+.294*j
  cyl(x,y,.278,.274,.511,'b55834',.318)
  cyl(x,y,.523,.346,.091,'e58e43')
  cyl(x,y,.576,.324,.025,'69402e')
  if j==2:dandelion(x,y,.594,.842,False)
  else:rush(x,y,.557,.58+.635*j)
 cue(1)
 for z,r,h,c in [(.113,.748,.169,deep),(.277,.679,.152,'0f625f'),(1.363,.568,2.078,'087669'),(2.438,.713,.164,'1a5f5b'),(2.31,.591,.072,gold),(.561,.607,.079,gold),(2.618,.576,.166,'128679')]:cyl(0,.193,z,r,h,c,n=24)
 ball(0,.207,2.675,.525,.519,.133,'168479',22,9)
 box(.009,-.386,1.99,.842,.069,.211,dark,.043)
 box(0,-.413,2.091,.937,.132,.066,oak,.014)
 box(.006,-.407,1.371,.726,.052,.512,cream,.024)
 path([(-.334,-.441,1.593),(0,-.446,1.294),(.33,-.441,1.593)],.018,'d29969')
 disc(0,-.469,1.323,.068,.026,red)
 cue(2)
 box(2.454,-.116,.37,2.096,1.467,.696,wood,.052)
 box(2.454,-.118,.751,2.16,1.513,.118,oak,.022)
 clock(2.453,-.136,1.565,2.177)
 for j in [1,-1]:
  ball(2.445+j*.506,-.083,2.086,.315,.276,.196,'c35936')
  box(2.455+.393*j,-.083,.908,.089,.173,.241,dark)
 desc['fall']=['petal',21]
def rostrum(x,y,z,k=1,c='8b4325'):
 box(x,y,z+.106*k,1.252*k,.798*k,.182*k,dark,.047)
 box(x,y,z+.643*k,.983*k,.583*k,1.116*k,c,.046)
 box(x,y,z+1.262*k,1.335*k,.787*k,.148*k,oak,.033)
 for j in [-1,1]:box(x+.443*j*k,y-.292*k,z+.676*k,.051*k,.063*k,1.004*k,gold,.012)
 disc(x,y-.316*k,z+.778*k,.221*k,.056*k,linen)
 paintStar(x,y-.351*k,z+.773*k,.169*k,c)
 path([(x+.343*k,y,z+1.298*k),(x+.372*k,y,z+1.662*k),(x+.216*k,y+.168*k,z+1.798*k)],.023*k,ink,7)
 ball(x+.212*k,y+.179*k,z+1.799*k,.078*k,.115*k,.072*k,dark)
def curtains(x,y,w,h,c):
 n=round(w/.304)
 for j in range(n):
  X=x+(j-(n-1)*.5)*w/n
  cyl(X,y+.065*cos(j*pi),h*.506,.194,h,c if j%2 else '933b29',.192,10)
  cyl(X,y+.065*cos(j*pi),.253,.199,.062,gold,n=10)
def detail():
 openSet('detail','用细节说话','人物描写',[('候场',-1.592,-.645,2.923),('旧门',-3.026,.643,2.684),('便笺',2.447,-.981,1.213)],(.249,.445,1),1.068,'dusk')
 community('wood','914633','eed29a')
 cue(1)
 box(-2.602,1.936,1.626,1.857,.214,3.182,'5a3c32',.055)
 for j in range(5):box(-3.213+.302*j,1.718,1.611,.283,.166,2.921,'905238',.025)
 for h in [.461,2.805]:box(-2.61,1.621,h,1.696,.084,.114,oak)
 ball(-2.137,1.543,1.37,.099,.077,.094,honey)
 cue(0)
 curtains(-.898,1.777,1.59,3.5,'b83324')
 curtains(3.333,1.714,1.11,3.464,'c33424')
 bunting(-.119,3.162,1.681,3.43,.571)
 box(1.836,.969,.316,3.895,2.036,.538,'7b3f2a',.058)
 box(1.837,.969,.615,3.939,2.067,.146,'b33328',.048)
 for j in range(3):box(.703,-.198-j*.306,.487-.171*j,1.272,.383,.247,'d29253',.039)
 rostrum(1.787,.887,.695,.928)
 citizen(0,-1.434,-.657,.624,'267764',1.161,False,'pass')
 planter(-3.271,-.673,.024,1.263)
 cue(2)
 schooldesk(2.716,-1.331,.037,1.166)
 for j in range(6):box(2.588,-1.422,1.259+.03*j,.707,.526,.028,cream,.008,.015*j)
 for j in range(5):arc(2.346+.122*j,-1.214,1.32,.121,.061,.016,deep,pi/2,0,pi,12)
 cyl(3.199,-1.211,1.429,.135,.351,teal)
 for j in range(3):tube((3.183,-1.216,1.445),(3.107+.08*j,-1.214,1.863+.069*j),.026,red if j==1 else honey)
def argument():
 openSet('argument','搭建议论段落','写作训练',[('阅读',-2.386,-.467,2.585),('合作',0,.128,2.583),('试错',2.514,-.406,2.477)],(-.157,.415,1),1.057,'study')
 community('wood',deep,'f7deb0')
 G('wall')
 for j in [-1,1]:
  streets.bookcase(j*3.25,1.39,.05,1.021,3.432,6)
 box(0,1.967,2.103,4.928,.149,2.291,wood,.051)
 box(0,1.872,2.103,4.733,.101,2.094,'25585b',.043)
 for i in range(5):
  X=(i-2)*.833;h=2.278+.067*cos(i*1.217)
  box(X,1.797,h,.643,.021,.597,['fff4ce','89c686','eb9964','f1cc5e','abe2d7'][i])
  for j in range(3):box(X-.036*j,1.768,h+.108-j*.133,.441-.06*j,.017,.023,'916b4f')
  if i<4:box(X+.422,1.739,h,.179,.024,.045,'ebd39b')
 cue(0);citizen(0,-2.293,.152,.353,'b15b2d',1.096,True,'')
 rostrum(-2.096,-.639,.034,1.096)
 cue(1)
 box(0,.332,.137,2.36,1.171,.223,'8d4b28',.034)
 citizen(1,0,.375,.078,'25776f',1.121,False,'pass',.261)
 desk(-.016,-.506,.063,2.246,.86,.982,'335573')
 for i in range(3):box(-.37+.398*i,-.613,1.11,.333,.412,.079,'fff1ce',.024,.061)
 cue(2);citizen(2,2.288,.168,-.388,'2e6b8a',1.06,False,'')
 rostrum(2.143,-.651,.038,1.088,'25566c')
def limits():
 openSet('limits','审题与立意','写作训练',[('尝试',-2.586,-1.006,2.643),('同行',1.257,-1.283,2.572),('再走',1.241,.514,3.107)],(.272,.512,1),1.046,'autumn')
 jadeTile('53a7a7','394e56');waves(172)
 cue(2)
 bed(2.795,-.246,1.192,1.704,.346,2)
 bed(-2.449,.127,1.654,2.118,.347,0)
 archedBridge(.43,.077,.322,.983)
 blossom(2.668,.933,.319,1.977,1)
 tree(-3.078,.907,.24,1.671,0)
 cliffs(-1.916,1.981,3.392,5,2.129,3)
 sun(.755,1.977,2.574,.449,'f38228');birds(-.373,1.704,2.361,.729)
 cue(0)
 citizen(0,-2.457,-.736,.842,'1a7687',.894,False,'trail',.358)
 shoal(-2.921,-1.629,1.751,.133,7)
 cue(1)
 citizen(1,2.659,-.777,-.837,'c04a30',.862,True,'bag',.35)
 for j in range(5):rush(2.124+.228*j,-1.209+.056*sin(j),.31,.74)
 for i in range(5):duckweed(-1.669+i*.721,-1.476+.331*cos(i*1.259),.878,i==3)
 desc['fall']=['maple',31]
def produce():
 for name in ('riverSnow tower mountain night bird humble peach towerYue study teacher littlePool orchid paperBoat seeds classroom viewpoint umbrella rhetoric idiom correct punct chain detail argument limits').split():
  if subset and name not in subset:continue
  globals()[name]();bake()
 publish('诗境与文章',names,meta,'ReadingWorlds.blend','readings.json','语文 · 25 个篇章与表达场景。请用场景选择器浏览。cue0 到 cue3 为点读部件。人物、建筑、山体和道具均是可编辑网格，课堂版叠加原文、批注与动态景物。',__file__)
if __name__=='__main__':produce()

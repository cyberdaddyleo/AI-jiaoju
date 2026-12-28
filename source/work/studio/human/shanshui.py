"""Illustrated Chinese reading studio. Z up, interactive parts collected by line."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diorama import *
from streets import actor
import streets
meta={};key=None;names={}
from course import closeups
shortPoints=closeups()
# Reading cues land on visible surfaces, in author-space XYZ. For moving
# props these are local offsets, never final screen coordinates.
anchors=json.loads(Path(__file__).with_name('anchors.json').read_text())
def openSet(name,title,by,pins,view=(.215,.452,1),fit=1.019,season='sun',source=''):
 global key,desc
 if name in shortPoints:
  info=shortPoints[name];title=info['src'];by='情境短文'
  pins=[(k,x,y,z) for k,(_,x,y,z) in zip(info['pins'],pins)]
 if name in anchors:
  pts=anchors[name];assert len(pins)==len(pts),name
  pins=[(pin[0],*pos)for pin,pos in zip(pins,pts)]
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
 # Two narrow metal fillets taper towards the ends of the inlaid ceramic rim.
 for step in (1,-1):
  pts=[(x,step*(y-.008),z) for x,y,z in contourLoop(a*1.001,b*1.003,-.153,curve,N=84)]
  if step==1:path(pts+[pts[0]],.012,'e3b872',6)
 shade(.087,-.139,-.493,10.365,7.887,.383)
def bed(x,y,w,d,z=.287,pal=0,base=-.059):
 """Contiguous hand-coloured loam, rock and moss strata around a cove."""
 cols=[['4c5546','897751','d9af66','82a84b','8eb962'],['4d676e','6e8e8f','a1c1bd','dfedeb','f7fcff'],['773f29','aa6339','c29751','b4933c','d7b854'],['273d57','3a535f','536c6c','557d68','669478'],['254c49','397364','56855a','66a55b','89b960'],['856241','b3946b','c9ab74','dab976','ead28f']][pal]
 n=38;seed=R.random()*3
 def row(q,r):return [(x+w*r*(1+.033*sin(7*u+seed)+.035*cos(4*u))*cos(u),y+d*r*(1+.052*cos(8*u-seed))*sin(u),base+(z-base)*q)for u in np.arange(n)*tau/n]
 levels=[(0,.867),(.31,.99),(.586,1),(.693,.991),(.914,.923),(.999,.84)]
 for j in range(5):ringmesh([row(*levels[j]),row(*levels[j+1])],cols[j],True,j==4)
 # A belt of river-worn rocks, turf and low plants follows the silhouette of each bank.
 if min(w,d)>.64 and z>.196:
  fr=R.Random(round(989*(x+.745*y)))
  bank=row(.72,.923);coast=row(.221,1.068)
  for i,p in enumerate(bank):
   if i%2==1:continue
   px,py,pz=p;rr=min(.154,.154*min(w,d))*fr.uniform(.537,1.25)
   if i%6:
    xx,yy,zz=coast[i]
    ball(xx,yy,max(0,zz),rr*1.429,rr,rr*1.251,fr.choice(['6b7374','959e93','78807c'] if pal!=1 else ['d6e9ec','a2bdce']),8,5,True,i*.6)
    if pal==1:ball(xx,yy,max(0,zz)+rr*.849,rr*1.314,rr*1.019,rr*.697,snow,9,6)
   if pal==1:continue
   if pal in [0,2,3,4]:
    for j in range(2):
     u=px-.163*sin(i)*j;v=py+.122*cos(i)*j
     ball(u,v,pz+.387*rr,rr*1.232,rr,rr*1.176,fr.choice(['447658','718d43','799745','abb960'] if pal!=2 else ['b29446','bc8e39']),8,5)
     for l in (-1,1):leafShape((u,v,pz+.513*rr),(u+l*rr*1.36,v+.74*rr,pz+1.953*rr),rr*.54,fr.choice(['808f3b','8ebb61','72a049'] if pal!=2 else ['cf7b37','e0b965']),1.168*l)

def stone(x,y,z,k=1,pal=0):
 a=R.uniform(.81,1.23);t=R.uniform(-.3,.31)
 c=R.choice([['65736b','87958c','4b6062','9a997e'],['9cb3c1','5f7a8a','758e98'],['4e5862','646c78','6d7775']][pal])
 # Offset weathered strata of the exposed shore stones.
 rr=R.Random(int((x-y+z*.841)*839))
 rings=[]
 for m,(height,scale) in enumerate([(-.102,.385),(.037,.972),(.184,1),(.302,.592),(.336,.213)]):
  row=[]
  for j in range(11):
   r=scale*k*(1+.14*sin(j*3.84+t*11)+.078*sin(5.433*j+a*5+m*.09)+rr.uniform(-.04,.041))
   q=t+j*tau/11
   row.append((x+r*.331*cos(q)+k*.031*m,y+r*.237*sin(q)+t*.039*m,z+a*k*(height+.025*sin(j*4.524+m*.27))))
  rings.append(row)
 ringmesh(rings,c,True)
 if pal==1:ball(x+.071*k,y,z+.255*k,.301*k,.213*k,.127*k*a,snow,13,7,False,t)
 elif R.random()<.61:ball(x+.082*k,y,z+.308*k*a,.195*k,.169*k,.063*k,'6d9053',9,5)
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
  slit=R.uniform(.01,.022); waveInk=R.choice({'teal':['86d6c1','a2daca','70cabb','48a5a7'],'night':['5b93ab','47708a','729dab'],'ice':['b7e9f3','f2fafa','8dd5e1'],'gold':['ebb563','f2c66d','fced98']}[mode])
  u,v=x*a,y*b
  vs=[(u+size*(t-.5),v+.015*sin(5*t+j)+slit*e*sin(t*pi),.009+.004*sin(t*4.17)) for t in [.002,.25,.5,.75,.998] for e in (-1,1)]
  geo(vs,[(j,j+2,j+3,j+1) for j in (0,2,4,6)],waveInk,True)
def rockspire(x,y,z,r,h,pal=0):
 """Eroded stone stacks with several hand-tinted overhangs, using locally varying radial fluting."""
 sets=[['235651','326b61','477e60','68a76d','86b378','a1c697'],['26445b','426275','60819c','90afbb','aac7cc','d6e7e1'],['35445a','525a71','656a78','717e8b','8896a3','a2aeb8'],['5c5e51','8b784e','8e974a','9daf51','c3b46b','dcc588'],['476868','59817a','679687','7ba994','8fb6a5','b2d1bf']]
 cols=sets[pal];n=30;f=R.uniform(.54,2.61);dx=R.uniform(-.2,.2);dy=R.uniform(-.112,.097)
 # Uneven foothills, spurs, two shelves of pale stone and mossy summit.
 for _ in range(216):R.uniform(-.031,.028)
 phases=[(0,1),(.122,.984),(.187,.959),(.279,.841),(.389,.769),(.452,.684),(.492,.702),(.567,.687),(.644,.587),(.712,.493),(.766,.456),(.826,.392),(.901,.369),(.944,.297),(.983,.183),(1,.065)]
 pts=[];faces=[];hue=[];nn=R.Random(round(982*abs(x+y*2+r)))
 for j,(t,k) in enumerate(phases):
  for i in range(n):
   v=i*tau/n
   a=.112*cos(5*v+f)+.049*cos(13*v+2*f*t)+.113*sin(9*v+f+t*3)
   w=r*k*(1+a+nn.uniform(-.043,.04))
   pt=(x+cos(v)*w+dx*h*t*.588,y+sin(v)*w*.689+dy*r*t,z+h*(t+.066*sin(v*4+f)*sin(pi*t)+.017*sin(8*v+t*3)*t+.011*sin(v*11+t*6)))
   pts.append(pt)
   if j>0:
    q=(i+1)%n;faces.append((n*(j-1)+i,n*(j-1)+q,n*j+q,n*j+i))
    hue.append(min(5,max(0,round(4.7*t-.18+.623*sin(3.276*i+j*.319)+a*.47))))
 # Paint using shared normals so the rock faces catch soft, connected light.
 v0,fc,pig,sm=A.buffers.setdefault(A.group,[[],[],[],[]]);base=len(v0)
 v0.extend(pts);fc.extend([tuple(base+q for q in f) for f in faces]);pig.extend([cols[j] for j in hue]);sm.extend([True]*len(faces))
 geo(pts[-n:],[tuple(range(n))],cols[-1],True)
 # Fine seams run in the slip direction. Small scattered rock tufts break the silhouette.
 if h>1.55:
  for j in range(7):
   d=nn.randint(11,26);u=nn.randint(5,11)
   row=[pts[d+n*l] for l in range(u,u+3)]
   path(row,.007*min(1,r),cols[nn.randint(1,4)],5)
   if pal in (0,3,4) and j%2:
    xx,yy,zz=row[-1]
    for t in range(3):
     w=r*nn.uniform(.039,.09)
     ball(xx+.046*t,yy,zz,w,.87*w,1.277*w,['457855','456c48','699a54'][t],7,4)
def haze(x,y,z,k=1,c='eeefde'):
 # Wax-white cloud scrolls retain an airy silhouette in a side projection.
 for i in range(8):
  u=(i-3.5)*.255;w=.413 if i not in (0,7) else .27
  ball(x+u*k,y+.047*sin(i*1.76),z+(.067*sin(i*2.41))*k,w*k,.103*k,(.074+.032*(i%3))*k,c,14,7)
 for d in (-1,1):
  path([(x+k*d*(.845+.5*t),y-.047*k,z+k*(.029*cos(5*t)+.026*sin(6*t))) for t in np.linspace(0,1,7)],.025*k,c,6)

def sun(x,y,z,k,c='f3b04a',moon=False):
 ball(x,y,z,k,k*.37,k,'ffefd0' if moon else c,42,24)
 arc(x,y,z,k*1.082,k*1.082,k*.016,'e5ede5' if moon else 'f7c564',start=.247,end=pi*1.86,n=40)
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
   cc=p(u+r*cos(t),v+r*sin(t),h+R.uniform(-.067,.094))
   ball(*cc,r2,r2*.938,r2*.757,colors[(i+j)%6],10,6,False,a)
   for g in range(3):
    alpha=g*2.4+.79*i-.438*j;L=r2*(.821+.089*cos(g))
    p0=(cc[0]+L*cos(alpha),cc[1]+L*sin(alpha),cc[2]+r2*.319)
    rr=r2*(.239+.067*sin(i+j+g))
    ball(*p0,rr,rr*.887,rr*.765,colors[(i+g+j+3)%6],7,4)
    leafShape(p0,(p0[0]+rr*2.03*cos(alpha+.42),p0[1]+rr*2.07*sin(alpha+.42),p0[2]+rr*1.33),rr*.51,colors[(g+2*j+1)%6],alpha+pi/2)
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
    path([tilepoint(u,v,side) for v in [0,.235,.492,.688,.872,1]],h*.028,accent,6)
    U,V,H=tilepoint(u,.001,side)
    disc(U,V,H,h*.048,h*.071,shade,n=9)
    disc(U,V+.042*side*h,H,h*.021,h*.014,'a6b5ab',n=8)
  for s in [-1,1]:
   path([tilepoint(s,v,side) for v in [0,.28,.52,.799,1]],h*.064,shade)
 for s in [-1,1]:
  geo([tilepoint(s,0,-1),tilepoint(s,0,1),tilepoint(s,1,1)],[(0,1,2),(2,1,0)],shade)
  path([tilepoint(s,1,1),(x+s*w*.362,y,z+h*1.175),(x+s*w*.382,y,z+h*1.331)],h*.063,shade)
  ball(x+s*w*.38,y,z+h*1.36,.084*h,.08*h,.106*h,gold)
 box(x,y,z+h*1.038,w*.706,.143*h,.102*h,shade,.021)
 for u in (-.373,-.326,.326,.373):
  for sign in (-1,1):
   box(x+u*w,y+.349*d*sign,z-.122*h,w*.062,d*.186,.138*h,wood,.01)
   box(x+u*w,y+.337*d*sign,z-.242*h,w*.044,d*.115,.114*h,'d09b48',.008)
   box(x+u*w,y+.378*d*sign,z-.192*h,.087*w,d*.116,.037*h,'e4ba69',.006)
 for sign in (-1,1):
  for u in np.linspace(-.346,.346,9):
   tube((x+u*w,y+.423*sign*d,z-.112*h),(x+u*w,y+.46*sign*d,z-.048*h),h*.027,oak,n=6)
 for s in [-1,1]:box(x,y+d*.432*s,z-.036,w*.894,.096,.129,'743d2a',.022)
def scholar(x,y,z,k=.9,c='a75430',side=0,hat=0):
 def pos(X,Y,H):return x+k*(X*cos(side)-Y*sin(side)),y+k*(X*sin(side)+Y*cos(side)),z+k*H
 for i in [-1,1]:
  ball(*pos(i*.083,-.06,.071),k*.083,k*.153,k*.068,dark,8,5,False,side)
 # Fluted robe and contrast piping.
 rows=[]
 for H,r in ((.083,.217),(.104,.25),(.211,.235),(.424,.193),(.59,.146)):
  ring=[]
  for i in range(32):
   a=i*pi/16;w=r*(1+.074*cos(8*a))
   ring.append(pos(w*cos(a),w*sin(a),H+.008*sin(6*a)))
  rows.append(ring)
 ringmesh(rows,c,True)
 path(rows[1]+[rows[1][0]],.009*k,linen,5)
 tube(pos(.028,-.159,.54),pos(.052,-.249,.121),.008*k,'eac890',n=6)
 cyl(*pos(0,0,.578),.169*k,.11*k,'552f25',.177*k,12)
 ball(*pos(0,0,.702),.201*k,.16*k,.261*k,c,12,8)
 for i in [-1,1]:
  tube(pos(i*.188,0,.81),pos(i*.115,-.213,.643),.091*k,c,.135*k,11)
  tube(pos(i*.129,-.089,.891),pos(0,-.167,.71),.019*k,cream,n=6)
  tube(pos(i*.127,-.194,.663),pos(i*.118,-.213,.643),.135*k,linen,.133*k,12)
  ball(*pos(i*.094,-.276,.656),k*.061,k*.062,k*.06,'d69e6d',10,7)
 ball(*pos(0,0,1.036),.166*k,.154*k,.209*k,'f1b883',18,13,False,side)
 for i in [-1,1]:ball(*pos(i*.102,-.113,1.02),.029*k,.026*k,.018*k,'df8965',9,5,False,side)
 path([pos(u,-.151,1.008+.011*abs(u/.04)) for u in np.linspace(-.04,.04,5)],k*.006,'653826',6)
 ball(*pos(0,.048,1.136),.187*k,.17*k,.158*k,'303639',14,9)
 for j in [-1,1]:ball(*pos(.064*j,-.147,1.068),k*.014,k*.012,k*.022,'332a22',7,4)
 if hat==1:
  cyl(*pos(0,0,1.286),.314*k,.185*k,'c89249',.033*k,n=31)
  for u in (0,.24,.48):
   cyl(*pos(0,0,1.194+u*.185),(.318-.286*u)*k,.015*k,'eccb79',n=26)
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
 cue(2,'boat');vessel(-.283,-1.121,1.279,True,True)
 perform(3,'rod',(-.225,-1.261,.607),[stay,stay,stay,lift(a=-4)],axis=1,pin=3,drift=[1.47,0,0,0,1.051,3])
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
 perform(0,'orbit',(2.151,1.731,3.176),[stay,lift(.13,0,-.158),lift(.199,0,-.436),lift(.27,0,-.799)],pin=0)
 sun(2.151,1.731,3.176,.633,'fa8b31')
 cue(0,'rays')
 haze(1.914,1.454,2.65,.859,'f3ca7b')
 for i in range(11):
  box(2.231+.073*sin(i*4.741),-.147+i*.133,.024,.382+i*.091,.057,.029,'fff19a',.006)
 cue(1)
 perform(1,'crossing',(.864,-.899,.3),[stay,lift(.568,-.219),lift(.746,-.303),lift(1.226,-.435)],pin=1,drift=[1.38,.048,0,.016,.644])
 vessel(.864,-.899,.69)
 cue(1,'shore')
 for j in range(4):stone(2.748+.286*j,-1.49+.151*j,.061,.709,2)
 cue(2)
 birds(1.207,1.212,2.671,.694)
 bed(-1.94,.016,2.269,1.993,.519,2)
 for i in range(8):box(-1.768,-.911-.144*i,.798-.066*i,1.837,.209,.141,'b38753',.016)
 perform(2,'climber',(-.567,-.781,.526),[stay,stay,lift(.113,-.039,0,9),lift(-1.107,.524,2.052,23,.589)],pin=2)
 scholar(-.567,-.781,.526,.763,teal,1.279)
 cue(2,'path')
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
 perform(2,'cart',(-1.678,-1.56,.141),[lift(-.456,0,0),lift(-.334,0,0),stay,stay],pin=2)
 carriage(-1.678,-1.56,.141,1.063)
 cue(2,'poet')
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
 perform(0,'moon',(-2.197,1.746,2.871),[stay,lift(.047,0,-.339),lift(.077,.043,-.613),lift(.185,.064,-.819)],pin=0)
 sun(-2.197,1.746,2.871,.473,moon=True)
 cue(0,'mist')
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
 accent(1,'lantern',(-1.738,-1.363,.781),0,.0,0,.015,1.07,[2.161,.004,0,.004,1.739],1)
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
 perform(1,'flight',(.932,1.423,3.117),[lift(-.746,0,-.133),stay,lift(.739,.037,.062),stay],pin=1,drift=[1.071,.155,0,.066,2.628])
 birds(.932,1.423,3.117,.844)
 cue(1,'bank')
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
 box(1.367,.424,1.298,.537,.289,.633,'684633',.044)
 box(1.578,.225,1.302,.392,.165,.546,'fbefd5',.041)
 box(1.577,.123,1.302,.291,.066,.422,'735839',.027)
 perform(2,'switch',(1.575,.061,1.292),[stay,stay,lift(a=21),lift(a=21)],axis=0,pin=2)
 box(1.575,.061,1.292,.224,.079,.339,'98cdd5',.036)
 box(1.575,.009,1.406,.119,.028,.033,'f08b24',.013)
 cue(2,'tenant')
 citizen(2,2.598,.554,-.822,'e89332',.929,False,'scarf')
 cue(3)
 streets.parcel(2.08,-1.298,.042,1.468,.936,.883)
 perform(3,'present',(2.104,-1.234,.939),[lift(b=.706),lift(b=.706),lift(b=.706),lift(b=1.156)])
 cyl(2.102,-1.234,.991,.221,.108,deep)
 ball(2.105,-1.234,1.122,.187,.184,.22,cream)
 cue(3,'porch')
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
 perform(1,'parachute',(.632,-.567,1.987),[stay,lift(-.05,-.061,.209,-13,1.129),stay,stay],axis=1,drift=[1.551,.086,.026,.042,3.771],pin=1)
 fluff(.632,-.567,1.987,1.631,-.326,n=42)
 perform(2,'falling',(1.984,-.886,.883),[lift(-.151,0,.348),lift(-.471,0,1.15),stay,lift(.433,0,-.21)],axis=1,pin=2,drift=[1.621,.063,.014,.055,3.176])
 fluff(1.984,-.886,.883,.792,.497)
 cue(2,'tips')
 dandelion(2.975,-.359,.011,.728,False)
 for j in range(8):bush(1.497+.231*j,.483+.24*sin(j*1.29),.017,.79,'6a9f47',True)
 perform(3,'carried',(2.01,.514,2.627),[lift(-.26,0,-.211,1,.868),lift(-.112,0,0,0,.862),lift(.093,0,.084),lift(.236,0,.129)],pin=3,drift=[.852,.168,.014,.064,1.551])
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
  perform(3,'bag'+str(j),(x,-1.77+.301*sin(j*1.575),.046),[stay,stay,stay,lift(-j*.211,0,.117,12,1.071)],pin=3 if j==2 else -1)
  satchel(x,-1.77+.301*sin(j*1.575),.046,.804,[blue,'bd7523','b04435'][j])
  shade(x,-1.723,.05,.951,.659,.334)
 cue(3,'plant')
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
 perform(2,'roof',(.611,-.556,2.519),[lift(.267,.079,-.132,6,.789),lift(.264,0,0,4,.826),lift(-.319,-.046,.019,-7,1.095),stay],axis=1)
 parasol(.611,-.556,3.233,1.287)
 citizen(2,-.503,-.763,.906,'d68d2e',.889,True,'bag')
 accent(3,'old',(2.917,-.997,.152),1,-14,0,.029,1.132,None,3)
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
  accent(j,'key'+str(j),(x,y,1.015),2,16,0,.223,1.121,None,j)
  if j==0:arc(x,y,1.193,.422,.423,.139,col,n=40)
  if j==1:
   arc(x,y,2.243,.536,.512,.149,col,0,-.98,pi-.146,30)
   path([(.536*cos(-.98),y,2.243+.512*sin(-.98)),(.039,y,1.677),(0,y,1.424)],.153,col)
   ball(0,y,.979,.173,.172,.171,col,14,9)
  if j==2:
   for h in [.921,1.594]:disc(x,y,h,.191,.269,col,22)
  cue(j,'pad'+str(j))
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
  f=lift(0,0,0,0,1.431 if j==1 else 1.176)
  perform(0,'leaves'+str(j),(x,y,.56),[stay,f,f,stay],pin=0 if j==1 else -1)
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
 perform(1,'post',(0,-.415,2.008),[lift(0,-.836,-.198),lift(0,.003,0),invisible(),invisible()])
 box(0,-.437,1.983,.684,.532,.049,linen,.017)
 for d in [-1,1]:tube((d*.334,-.683,2.016),(0,-.435,2.016),.008,bronze)
 cyl(0,-.415,2.019,.058,.019,red)
 cue(2)
 box(2.454,-.116,.37,2.096,1.467,.696,wood,.052)
 box(2.454,-.118,.751,2.16,1.513,.118,oak,.022)
 perform(2,'alarm',(2.453,-.136,1.565),[stay,stay,lift(0,0,.067,0,1.089),stay],1,2,[21.78,.012,0,.023,6.5,2])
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
 perform(1,'leftdrape',(-.898,1.777,3.416),[stay,lift(-.534,0,.011,-4,.967),lift(-.672,0,.012,0,.904),stay],pin=1)
 curtains(-.898,1.777,1.59,3.5,'b83324')
 perform(1,'rightdrape',(3.333,1.714,3.351),[stay,lift(.161,0,0,6,.958),lift(.24,0,0,0,.924),stay])
 curtains(3.333,1.714,1.11,3.464,'c33424')
 cue(0,'stage')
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
 cue(1,'bridge')
 archedBridge(.43,.077,.322,.983)
 cue(2,'season')
 blossom(2.668,.933,.319,1.977,1)
 tree(-3.078,.907,.24,1.671,0)
 cliffs(-1.916,1.981,3.392,5,2.129,3)
 sun(.755,1.977,2.574,.449,'f38228');birds(-.373,1.704,2.361,.729)
 cue(0)
 citizen(0,-2.457,-.736,.842,'1a7687',.894,False,'trail',.358)
 shoal(-2.921,-1.629,1.751,.133,7)
 cue(1)
 citizen(2,2.659,-.777,-.837,'c04a30',.862,True,'bag',.35)
 # Both travelers meet over the centre, the companion withdraws on the last line.
 for i,frames in enumerate([[stay,lift(2.342,.756,.586,14),lift(.224,.386,0,26),stay],[stay,lift(-1.834,.87,.609,36),lift(-1.242,.749,.426,83,1.084),stay]]):
  tag=next(k for k in A.buffers if k.startswith('cue'+str(i*2)+'figure'))
  p=(-2.457,-.736,.358)if not i else (2.659,-.777,.35)
  desc.setdefault('moves',[]).append([tag,p,2,frames,i*2,None])
 for j in range(5):rush(2.124+.228*j,-1.209+.056*sin(j),.31,.74)
 for i in range(5):duckweed(-1.669+i*.721,-1.476+.331*cos(i*1.259),.878,i==3)
 desc['fall']=['maple',31]

# Riverbank. Four independent visual cues and four synchronized close readings per scene.
def timber(a,b,r,c,top):
 tube(a,b,r,c,top,10)
 ball(*b,top,top,top,c,9,5)
def waterline(x,y,w,d,c='a8edeb',a=-pi*.92,b=-pi*.07):
 path([(x+w*cos(t),y+d*sin(t),.023)for t in np.linspace(a,b,23)],.008,c,5)
def heron(x,y,z,k=1,c='3c5566'):
 tube((x,y,z),(x+.31*k,y,z-.019*k),.044*k,c,.011*k,7)
 ball(x-.116*k,y,z+.043*k,.139*k,.072*k,.081*k,c,9,6)
 for e in [-1,1]:
  pp=[(x+k*(t*.28-.167),y+e*.054*k,z+k*(.015+.589*t)) for t in (.064,.527,1)]
  q=[(x-e*k*t*.614,y+t*.182*k,z+(.017+.312*t-.262*t*t)*k) for t in (0,.469,1)]
  m=[(a+.163*k*(1-j*.421),b+.177*k*(1-j*.44),v+.046*k) for j,(a,b,v) in enumerate(q)]
  faces=[(0,1,4,3),(1,2,5,4)]
  geo(q+m,faces+[p[::-1] for p in faces],c)
def sandHorse(x,y,z,k=.76,facing=1,saddle=True,col='9d532f',head=True):
 # Slim shanks, locked and flexed legs, raised hocks, bit, mane and harness.
 def p(a,b,h):return x+a*k*facing,y+k*b,z+k*h
 def rod(a,b,r,c,r2):timber(p(*a),p(*b),k*r,c,k*r2)
 def oval(a,b,h,w,d,r,c,n=14):ball(*p(a,b,h),w*k,d*k,r*k,c,n,8)
 for a,b in ((-.509,.189),(.493,.169)):
  for t in [-1,1]:
   u=t*b;w=a+.15*t;v=w+(.178 if a<0 else -.059)
   rod((a,u,.942),(w,u,.518),.126,col,.081)
   rod((w,u,.518),(v,u,.16),.073,col,.045)
   rod((v,u,.16),(v+.026,u,.061),.049,'edd1a2',.064)
   oval(v+.057,u,.045,.109,.067,.051,'312934',10)
 oval(0,0,1.008,.727,.29,.312,col,20)
 oval(-.461,0,1.018,.341,.297,.341,col)
 oval(.445,0,1.052,.325,.289,.338,col)
 H=1.827 if head else 1.312
 rod((.447,0,1.097),(.839,0,H),.265,col,.147)
 oval(.901,0,H,.235,.162,.181,col)
 rod((.994,0,H-.019),(1.238,0,H-.245),.157,col,.119)
 oval(1.277,0,H-.261,.137,.123,.111,'56382b')
 for e in (-1,1):
  rod((.878,.099*e,H+.098),(.821,.146*e,H+.302),.066,col,.011)
  oval(.971,.137*e,H+.054,.034,.022,.032,'15181e',9)
  path([p(.317,-.22*e,1.391),p(.702,-.235*e,1.219),p(1.146,-.144*e,H-.191),p(.841,-.143*e,H+.127)],.014*k,'693021',6)
 for j in range(8):
  t=j/8
  oval(.303+t*.431,0,1.252+t*(H-1.252)+.167,.112,.108,.134,'332724',10)
 for j in range(4):
  path([p(-.682,.06*j-.1,1.193),p(-.854,.017*j,1.029),p(-.932-.038*j,.043,.682),p(-1.211+.042*j,-.092*j,.472)],.044*k,'443026',7)
 if saddle:
  oval(-.034,0,1.313,.37,.309,.079,'70311d')
  for e in (-1,1):
   box(*p(-.034,.295*e,1.188),.476*k,.052*k,.341*k,'c44321',.018*k)
   box(*p(-.034,.325*e,1.059),.457*k,.037*k,.034*k,gold,.011*k)
   arc(*p(.118,.34*e,.922),.109*k,.174*k,.017*k,'d7ad5b',n=13)
def streambed(track,span,tone='6a9d77',stone='918163',lo=-2.27,hi=2.117):
 # Waterside banks follow the river's own centreline. Continuous top and cut shore lip.
 for side in [-1,1]:
  for v0,v1,z0,z1,c in [(0,.024,.013,.117,stone),(.024,.062,.117,.147,'e7bc7a'),(.062,1,.147,.164,tone)]:
   verts=[]
   for yy in np.linspace(lo,hi,52):
    t=(yy-lo)/(hi-lo);x0=track(t)+side*span(t)
    for p,z in ((v0,z0),(v1,z1)):
     verts.append((x0*(1-p)+side*(4.125-.275*abs(2*t-1)**6)*p,yy,z+.011*sin(18*yy)*min(1,p*9)))
   f=[(i,i+1,i+3,i+2)for i in range(0,102,2)]
   geo(verts,f if side>0 else [q[::-1] for q in f],c,True)
def roofs(x,y,z,k=1,ink='4e473e'):
 box(x,y,z+.457*k,1.492*k,.94*k,.893*k,'fbe5b6',.036*k)
 box(x,y,z+.099*k,1.618*k,1.016*k,.221*k,wood,.026*k)
 wallScreen(x-.157*k,y-.492*k,z+.142*k,.713*k,.671*k,'8a4a2c',6)
 box(x+.414*k,y-.498*k,z+.502*k,.276*k,.089*k,.356*k,walnut,.017*k)
 for i in [-1,1]:cyl(x+i*.685*k,y-.527*k,z+.518*k,.058*k,1.034*k,'965338',n=9)
 roof(x,y,z+.973*k,2.039*k,1.443*k,.504*k,ink,'657479')
def scrollCloud(x,y,z,k,c='ffdbad'):
 for i in [3,2,1,0]:
  a=1-i*.164
  ball(x+.049*k*i,y,z+.095*k*i,1.047*a*k,.222*k,k*.093,c,18,7)
 for i in [-1,1]:
  path([(x+i*k*(1.116-.066*a)*cos(a*.188),y-.051,z+.03*k*a*sin(a*.544)) for a in np.linspace(.001,4,9)],.027*k,c)
def grainDune(x,y,z,k,c):
 n=14;M=24;verts=[];faces=[]
 for i in range(n+1):
  u=(i/n-.5)*2;vmax=math.sqrt(max(.003,1-u*u))
  for j in range(M+1):
   a=(j/M-.47)*2
   f=.116*u;g=max(0,1-abs(a-f)*1.249)
   h=(g**(.382 if a>f else .896))*.459*vmax**1.736
   verts.append((x+u*k*1.09,y+k*(a*.733*vmax+.22*u*u),z+k*(h-.032)))
   if i and j:
    b=i*(M+1)+j
    faces.append((b-M-2,b-1,b,b-M-1))
 geo(verts,faces,c,True)
 for i in range(3):
  pts=[]
  for u in np.linspace(-.82,.82,19):
   a=.117*u-.162*i;vmax=math.sqrt(max(.003,1-u*u))
   h=max(0,1-abs(a-.116*u)*1.25)**.896*.46*vmax**1.736
   pts.append((x+u*k*1.09,y+k*(a*.733*vmax+.22*u*u),z+k*(h-.031)))
  path(pts,.009*k,'eec578',6)
def whiteEmperor():
 openSet('whiteEmperor','早发白帝城','唐 · 李白',[('彩云',-2.163,1.286,3.923),('千里',2.353,1.852,3.05),('猿声',2.558,-.526,1.852),('轻舟',.027,-1.623,1.219)],(.153,.419,1),1.024,'peach')
 jadeTile('279caa','194f5b');waves(203)
 cue(1)
 for i in range(12):
  x=-3.49+i*.629
  rockspire(x,1.825+.13*cos(i),-.041,.66+.171*sin(i),1.654+.76*cos(i*2.123)+.239*i/9,4)
 sun(.238,2.169,3.275,.643,'ff9c36');birds(.341,1.286,2.511,.978)
 for j in range(4):waterline(.21,-1.734+.213*j,2.319,.262,'86d9db')
 cue(0)
 bed(-2.664,.785,1.374,1.501,1.616,4)
 for i in range(4):
  rockspire(-3.483+i*.529,-.143,-.012,.61,1.355+.461*sin(i*2.821),0)
 for j in range(15):
  x=-2.597+1.263*cos(3.28+.184*j);y=.683+1.511*sin(3.28+.184*j)
  rockspire(x,y,-.039,.334+.063*cos(j*2.4),.969+.482*sin(j*1.121),0)
  pine(x,y,1.415,.439+.243*sin(j*1.739))
 for x,y in [(-3.574,1.25),(-1.82,1.118),(-3.091,-.111),(-1.829,-.262)]:
  pine(x,y,1.511,.822)
 pavilion(-2.518,.803,1.57,.539,2,False)
 roofs(-1.459,.813,1.568,.536)
 roofs(-3.371,.646,1.62,.449)
 for j in range(13):box(-1.566-.036*j,-.285-.031*j,1.453-.088*j,.232,.182,.102,'a88357')
 scrollCloud(-2.671,1.263,3.713,1.025,'ffd2a7');haze(-1.112,.031,2.625,.88,'ffe0ba')
 for x,y,k in [(-3.546,-1.069,.796),(-3.108,-1.232,.736),(-2.618,-1.317,.868)]:
  stone(x,y,.073,k);rush(x,y,.131,.661)
 cue(2)
 bed(2.806,.076,1.149,1.696,.448,4)
 for i in range(7):
  a=i*2.33;rockspire(2.752+.713*cos(a),.674+.808*sin(a),-.017,.711,1.724+.624*sin(i*.959)+.329*i/7)
 blossom(2.839,-.464,.338,1.39,2)
 for q in [-1,1]:
  x=2.486+.23*q;h=.908+.378*(q+1)
  ball(x,-.863,h,.131,.102,.202,'805635')
  ball(x,-.87,h+.201,.153,.128,.149,'6e452c')
  ball(x,-.963,h+.176,.108,.064,.096,'ecb57d')
  for j in [-1,1]:
   ball(x+j*.051,-1.019,h+.21,.013,.013,.017,ink,7,4)
   path([(x,-.841,h+.077),(x+.134*j,-.956,h+.18),(x+.19*j,-.841,h+.414)],.033,'845533')
   path([(x+.058*j,-.861,h-.131),(x+.097*j,-.919,h-.223),(x+.177*j,-.903,h-.196)],.039,'563927')
  tube((x-.369,-.789,h+.421),(x+.427,-.784,h+.414),.047,wood,.014)
 shoal(2.545,-1.46,1.308,z=.151,n=7)
 cue(3,'boat');boat(-.684,-1.564,.934,True)
 desc['sail']=[[-.521,-.413],[-.136,-.21],[.414,-.126],[1.258,0]]
def frontier():
 openSet('frontier','使至塞上','唐 · 王维',[('出使',-3.319,-1.493,1.721),('归雁',-.917,1.33,3.099),('直与圆',1.417,1.494,3.394),('候骑',2.929,-.819,1.641)],(-.16,.409,1),1.048,'sunset')
 jadeTile('527e89','91613b')
 cue(0)
 def track(t):return .067-.663*sin(t*8+.418)
 def span(t):return .72-t*.637+.056*sin(t*10)
 streambed(track,span,'daa260','b6753a')
 for i in range(50):
  t=i/52;y=-2.151+4.134*t
  x=track(t)+.571*span(t)*sin(i*2.394)
  box(x,y,.01,span(t)*.56,.039,.016,'f4d194' if i%4 else '93baad')
 for x,y,k,c in [(-2.597,1.309,1.357,'d19443'),(-1.394,1.532,.872,'eead59'),(1.527,1.469,.981,'e6903c'),(2.848,1.261,1.233,'da993e'),(3.035,.234,.935,'efb657'),(-2.946,-.28,.896,'d9853e'),(2.083,-.272,.781,'e2a257')]:
  grainDune(x,y,.158,k,c)
 for j in range(82):
  x=(-1 if j%3 else 1)*R.uniform(1.409,3.541);y=R.uniform(-2.036,.621)
  box(x,y,.183,R.uniform(.044,.184),.021,.025,R.choice(['efc36c','d69553','edc48f']),a=R.uniform(-.4,.41))
 for j in range(19):
  x=-2.017+.425*cos(j*1.271);y=-2.104+.127*j
  ball(x,y,.181,.043,.094,.024,'9e6639',8,4)
 for j in range(6):
  x=-3.552+.239*j;y=-1.909+.13*cos(j);stone(x,y,.184,.433)
 scholar(-2.74,-1.396,.177,.877,'37687a',.471,2)
 sandHorse(-1.773,-1.118,.167,.598)
 cue(1)
 for i in range(7):
  xx=-1.541+.293*i
  heron(xx,1.05+abs(i-3)*.086,2.249+.296*abs(i-3),.382+.061*(i%2))
 for x,y in [(-3.741,-.117),(3.312,-1.86),(-1.728,-1.942)]:
  for j in range(10):
   a=j*2.4
   path([(x,y,.17),(x+.119*cos(a),y+.078*sin(a),.327),(x+.23*cos(a),y+.23*sin(a),.526)],.017,'a27645',5)
   ball(x+.228*cos(a),y+.23*sin(a),.531,.069,.059,.062,'f0d99a',7,5)
 cue(2)
 # Beacon tower with a single, unbroken taper of smoke.
 x=-2.557;y=.95
 box(x,y,.814,1.043,.814,1.153,'995431',.056)
 box(x,y,1.388,1.131,.961,.176,'d79a52',.039)
 for i in range(4):
  for j in [-1,1]:box(x-.431+i*.276,y+j*.39,1.539,.151,.211,.249,'a45c38',.019)
 for i in [-1,0,1]:box(x+.249*i,y-.421,1.121,.091,.09,.15,'492e29')
 cue(2,'plume')
 for i in range(3):
  ringmesh([[(x+.016*i+.024*sin(v*12+i)*v+(.031+.051*v)*cos(a),y+.021*i+(.026+.051*v)*sin(a),1.436+2.079*v) for a in np.linspace(0,tau,12,endpoint=False)] for v in np.linspace(.001,1,26)],['574433','8f7464','998779'][i],True)
 cue(2)
 for i in range(7):
  box(x,y-.425,.453+i*.094,1.019,.008,.013,'ba754e')
 for i in (-1,1):
  for j in range(4):box(x+.451*i,y-.436,.426+.208*j,.135,.047,.118,'dd9451')
 sun(1.72,1.728,2.039,.978,'f06522')
 cue(3)
 sandHorse(2.276,-1.315,.163,.716,-1,True,'944c32')
 scholar(3.27,-1.205,.158,.939,'954237',-.477,1)
 tube((3.604,-1.23,.181),(3.604,-1.23,2.292),.023,'77503e')
 for j in range(8):box(3.562-j*.074,-1.237+.036*sin(.884*j),2.001+.046*cos(j),.081,.074,.441,red)


def crookedTree(x,y,z,k=1):
 # Dividing crown, bare twigs with a trailing wisteria vine.
 R2=R.Random(821)
 def shoot(a,b,r,depth,angle):
  a,b=Vector(a),Vector(b);mid=a.lerp(b,.57)+Vector((r*.25,r*1.284,-r*.367))
  timber(a,mid,r,'67432d',r*.836);timber(mid,b,r*.871,'623b26',r*.719)
  if not depth:return
  for j in [-1,1]:
   q=angle+j*R2.uniform(.172,.827)
   length=R2.uniform(.517,.89)*(a-b).length
   u=b+length*Vector((sin(q),R2.uniform(-.5,.45),cos(q)))
   shoot(b,u,r*(.671 if j==1 else .721),depth-1,q)
 def pos(a,b,h):return x+k*a,y+k*b,z+k*h
 shoot(pos(0,0,0),pos(-.191,.017,1.421),.188*k,4,.09)
 shoot(pos(-.062,0,.642),pos(.531,.11,1.445),.103*k,3,.71)
 shoot(pos(-.131,.071,.851),pos(-.651,.094,1.459),.106*k,3,-.884)
 for j in range(3):
  curve=[pos(-.16*t+.168*cos(t*14+j),.197*sin(t*14+j),1.496*t) for t in np.linspace(0,1,31)]
  path(curve,.025*k,['9a7643','6c7244','87482d'][j],7)
 for j in range(9):
  u=R2.uniform(-.526,.631)
  path([pos(u+.047*cos(t*6),-.11,1.821-.584*t*(.963+.588*sin(j))) for t in np.linspace(0,1,13)],.011*k,'73462f',6)
  if j%2:leafShape(pos(u,-.108,1.719),pos(u+.141,-.189,1.766),.048*k,'c68424')
 for j in range(6):
  a=j*2.399;timber(pos(0,0,.331),pos(.53*cos(a),.42*sin(a),.042),.079*k,'6e4a31',.016*k)
def autumnRoad():
 openSet('autumnRoad','天净沙·秋思','元 · 马致远',[('昏鸦',-2.27,.433,3.364),('人家',1.35,1.101,2.423),('瘦马',2.694,-1.184,1.553),('天涯',-.16,-1.634,1.38)],(.221,.406,1),1.037,'sunset')
 jadeTile('409aa4','745037')
 cue(1)
 bed(1.878,1.236,2.011,1.052,.338,2);bed(-2.583,.519,1.423,1.756,.368,2)
 roofs(1.423,1.411,.311,1.038);roofs(2.834,1.243,.326,.587)
 for i in range(3):pine(2.413+.386*i,1.823,.297,.986+i*.286)
 for i in [-1,1]:stone(.386+i*.122,.481,.066,.882)
 archedBridge(-.516,.118,.244,.782,'795234')
 for i in range(8):
  x=R.uniform(-1.289,1.239);y=R.uniform(-1.066,1.139)
  waterline(x,y,.417,.11)
 shoal(-3.191,-1.056,1.591,.091,8)
 cue(0);crookedTree(-2.865,.361,.26,1.031)
 for i in range(3):
  x=-2.976+.383*i;z=2.181+.26*cos(i*2.48)
  ball(x,-.039,z,.111,.092,.172,'28303c',11,6)
  ball(x+.041,-.039,z+.133,.107,.098,.081,'27323c',11,7)
  tube((x+.062,-.057,z+.119),(x+.261,-.057,z+.093),.064,gold,.005,6)
  tube((x,-.012,z-.061),(x-.176,-.012,z-.268),.061,'27323c',.016,7)
  tube((x-.262,-.044,z-.137),(x+.259,-.042,z-.163),.023,wood,.011,n=6)
 cue(2)
 bed(1.35,-1.459,2.514,.831,.245,5)
 bed(3.211,-.571,.723,1.141,.197,2)
 for i in range(31):
  x=-1.127+.153*i;y=-1.476+.331*sin(x*1.004)
  if i%2:stone(x,y+.414,.227,.391)
  box(x,y,.254,.161,.576,.053,['c5945d','b7783c','e0b885'][i%3],a=.116*cos(x))
 sandHorse(2.216,-1.509,.266,.831,-1,True,'8e5031',False)
 cue(3)
 scholar(.215,-1.629,.298,.89,'674332',-.639,1)
 sun(-.298,1.946,2.741,.61,'e97520')
 for j in range(4):
  u=-1.429+.776*j
  rockspire(u,1.797,-.06,.777,.897+.684*cos(j*2.435),3)
 for j in range(5):heron(-.445+j*.319,1.357,2.084+.17*cos(j*1.25),.273)
 blossom(3.227,.316,.169,1.643,3)
 desc['fall']=['maple',26]
def springRain():
 openSet('springRain','春夜喜雨','唐 · 杜甫',[('时节',-2.737,-.852,1.166),('潜入夜',-1.124,1.283,3.24),('江船火',.448,-1.257,1.652),('花重',2.738,.409,2.413)],(-.169,.453,1),1.038,'night')
 jadeTile('295775','1c3e58');waves(135,'night')
 cue(1)
 cliffs(-3.41,1.872,6.613,8,2.707,2);cue(1,'clouds')
 for x,y,z,k in [(-2.36,1.275,2.689,1.172),(-.981,1.547,2.934,1.222),(.487,1.328,2.651,1.104),(1.903,1.039,2.913,.973)]:
  haze(x,y,z,k,'465874');haze(x+.126,y-.046,z+.243,k*.742,'708598')
 cue(0)
 bed(-2.957,-.033,1.057,1.892,.249,3)
 bed(-1.951,1.149,1.338,.762,.288,3)
 for i in range(27):
  u=-3.519+.223*(i%6);v=-1.497+(i//6)*.584
  if abs(u+3.21-.12*v)<.218:continue
  rush(u,v,.155,.982,i%3==1)
 for j in range(14):
  u=-3.27+.047*j;v=-1.363+.183*j
  box(u,v,.261,.319,.159,.054,'66888f',.024,-.37)
 for i in range(3):bamboo(-3.253+i*.445,.945,.197,.967,'26615e',3)
 shoal(-3.132,-1.691,1.061,.029,7)
 cue(2,'boat');boat(-.243,-1.071,1.19)
 x=.581;y=-1.027
 cyl(x,y,.978,.027,1.152,walnut,n=9);tube((x-.237,y,1.539),(x+.324,y,1.54),.031,wood)
 tube((x+.216,y,1.525),(x+.218,y,1.332),.018,wood)
 ball(x+.213,y,1.249,.124,.132,.164,'ffc246',17,10)
 for h in [1.073,1.394]:cyl(x+.214,y,h,.085,.044,red,n=13)
 for i in range(15):box(.849+.082*cos(3.712*i),-1.119-i*.082,.021,.172+.142*sin(i*1.092),.052,.015,['fed365','de6b2c','ffeda9'][i%3])
 cue(3)
 bed(2.794,.187,1.249,1.977,.361,4)
 bed(1.874,1.529,1.284,.822,.419,4)
 roofs(1.837,1.449,.414,.776,'475773')
 for i in range(4):blossom(2.356+.869*(i%2),-.786+i*.49,.199,1.214+.173*i,0,8)
 shoal(1.985,-1.241,1.325,.135,7)
 for i in range(5):duckweed(-1.609+.596*cos(i),-.964+.45*sin(i),.64)
 desc['fall']=['rain',124]
def fallMist():
 openSet('fallMist','望庐山瀑布','唐 · 李白',[('香炉峰',-2.189,1.228,3.977),('遥看',2.632,-1.191,2.411),('飞流',-.095,-.77,1.632),('九天',1.473,1.924,3.777)],(.265,.405,1),1.012,'sunset')
 jadeTile('36a3b8','1d5967');waves(169)
 cue(0)
 for x,y,r,h,pal in [(-2.912,1.381,1.055,2.92,0),(-2.033,1.211,.929,3.877,4),(-1.418,1.432,.823,3.427,0),(.11,1.492,1.142,3.132,2),(1.146,.911,.763,3.159,4),(2.173,1.428,.846,2.611,0),(2.977,1.284,.718,2.373,4)]:
  rockspire(x,y,.014,r,h,pal)
 for i in range(9):
  x=-1.865+.701*cos(2.527*i);z=2.413+.132*i
  haze(x,.616,z,.457,'bdaccc' if i%2 else 'ddd4e6')
 sun(-2.863,2.029,3.883,.527,'ffb226')
 cue(1)
 bed(2.754,-.93,1.187,1.366,.796,4)
 rockspire(3.267,.169,.036,.882,1.896)
 bamboo(3.29,-.648,.698,1.019,n=5)
 scholar(2.382,-1.239,.792,.834,'b84425',-.811,0)
 for i in range(6):stone(2.661+.688*cos(i*.9),-1.124+.811*sin(i*.9),.538,.729)
 bed(-2.959,-.794,1.191,1.528,.773)
 for x,y,k in [(-2.873,-1.273,.677),(-3.376,-1.487,.494),(-2.259,-1.184,.646)]:bamboo(x,y,.702,k,n=4)
 for i in range(4):pine(-3.507+i*.578,-.348-.249*i,.644,1.618-i*.141)
 shoal(-3.457,-1.826,1.667,.138,9)
 cue(3)
 birds(1.827,1.368,3.504,.878);scrollCloud(.978,1.835,3.831,.87,'f5dfb2')
 for i in range(7):
  u=-1.031+.347*i
  x=.002+u
  yy=.772-.427*(1-u*u)
  rockspire(x,yy,.01,.499,3.263-.154*cos(i*.592),2)
 cue(2)
 # A bundle of slightly different ballistic sheets, fine tendrils and spray.
 cue(2,'falls')
 for j in range(19):
  f=(j-9)/9;x=.035+.658*f;z=3.374+.075*cos(j*2.376)
  w=.123+.045*(j%2)
  control=[]
  for i in range(24):
   t=i/23
   xx=x+f*(.401*t*t)+.029*sin(14*t+j)
   yy=.545-.991*math.sqrt(t)-.512*t+.052*sin(2.113*j)
   h=.093+(z-.093)*(1-t)
   r=(.088+.045*sin(j*2.125)**2)*(1-.255*t+.436*t**9)
   if not i:r=.011
   control.append([(xx+cos(a)*r,yy+.611*r*sin(a),h) for a in np.linspace(0,tau,9,endpoint=False)])
  ringmesh(control,['adf3f9','74cbe1','ecfaff','4babc9','99e9ee'][j%5],True)
 cue(2,'foam')
 for j in range(98):
  a=R.uniform(0,tau);w=R.uniform(.046,.213)
  ball(1.066*cos(a)*R.uniform(.393,1.16),-.789+sin(a)*R.uniform(.269,.626),R.uniform(.052,.247),w*1.094,w,w*.871,R.choice(['ffffff','d4feff','afebf9','eafefa']),10,6)
 for j in range(8):waterline(.103,-.657,.647+j*.171,.439+j*.143,'adf6fa')
 desc['cascade']=True


def willow(x,y,z,k=1):
 def p(u,v,w):return (x+u*k,y+v*k,z+w*k)
 timber(p(0,0,0),p(-.105,.03,.837),.131*k,'68432d',.071*k)
 timber(p(-.105,.03,.837),p(.139,-.013,1.418),.074*k,'654332',.043*k)
 for j in range(13):
  q=j*2.398;d=.526+.123*cos(j*3.34);r0=.707+.317*sin(3*q);h=1.516+j*.032
  base=p(.22*cos(q),.31*sin(q),h-.255)
  bend=p(d*cos(q),d*sin(q),h)
  timber(p(.117,-.019,1.208),base,.031*k,'744628',.018*k);timber(base,bend,.023*k,'855d3e',.011*k)
  def pt(t):return p((d+.26*(t**.55))*cos(q)+.157*t*t,(d+.237*math.sin(t*1.806))*sin(q),h+.049*sin(t*2*pi)-r0*t)
  path([pt(u) for u in np.linspace(0,.966,9)],.011*k,'648146',6)
  for i in range(10):
   t=.017+i*.101;u,v,w=pt(t);a=q+(-1)**i*.694
   leafShape((u,v,w),(u+.117*k*cos(a),v+.09*k*sin(a),w-k*.164),.038*k,['bfd24d','6a9b3d','88c349','578443'][i%4],a+pi/2)
def westLake():
 openSet('westLake','钱塘湖春行','唐 · 白居易',[('春水',-1.949,-1.267,.552),('新燕',-.153,.264,2.943),('浅草',2.068,-1.327,1.526),('白堤',2.952,1.257,3.657)],(-.312,.451,1),1.033,'jade')
 jadeTile('42b3ad','285f56');waves(187)
 cue(0);cliffs(-3.31,1.946,5.147,7,2.579,4);haze(-1.437,1.433,2.073,1.233,'cce6de')
 bed(-2.706,.754,.959,.781,.439,0)
 pavilion(-2.59,.851,.392,.534,3,False)
 for i in range(4):duckweed(-2.852+.782*i,-.823+sin(i*1.767)*.414,.739+i*.14,i==1)
 waterline(-1.468,-.886,1.49,.72)
 cue(1)
 for i in range(3):
  x=-1.069+.699*i;z=2.363+.25*sin(i*1.391)
  heron(x,.731,z,.512 if i!=1 else .871)
 bed(-3.169,-.971,.761,.962,.243,4)
 blossom(-3.094,-.864,.218,1.517,0,9)
 for j in range(3):rush(-3.341+.196*j,-1.182,.208,.488)
 cue(3)
 for i in range(25):
  t=i/24;xx=1.556+.798*t;yy=-2.127+t*4.073
  box(xx,yy,.134,2.291,.223,.29,'97b859',.043,-.217)
  box(xx-.109,yy,.317,1.124,.215,.125,'f4e4ac',.032,-.217)
  for k in (-1,1):box(xx-.109+k*.574,yy,.331,.063,.207,.119,'cab87a',.017,-.217)
  if not i%3:
   stone(xx-1.069,yy,.033,.732)
   rush(xx-.962,yy,.261,.516)
   bush(xx+.918,yy,.243,.512,pineGreen,i%6==0)
 for i in range(3):
  for j in [-1,1]:
   t=1.809-i*1.03
   if j<0 and i>1:continue
   willow(2.081+j*.934+.21*t,t,.227,1.308+.174*sin(i*1.16))
 cue(2)
 sandHorse(1.472,-1.324,.386,.716,-1,True,'985231')
 for i in range(11):
  x=.364+.212*i;y=-2.061+.094*sin(i*.936)
  rush(x,y,.286,.562)
  u=x+.106*cos(i)
  tube((x,y,.306),(u,y-.051,.596),.014,pineGreen,n=6)
  for j in range(5):
   a=j*tau/5
   ball(u+.067*cos(a),y-.051,.598+.062*sin(a),.049,.037,.043,['ffe0d0','f6858b','fff79e'][i%3],7,5)
  ball(u,y-.107,.589,.043,.019,.038,saff,8,5)
 desc['fall']=['petal',22]
def bambooStone():
 openSet('bambooStone','竹石','清 · 郑燮',[('咬定',-2.174,-1.389,.928),('破岩',.209,-.586,1.881),('坚劲',-.996,.041,3.002),('风中',2.177,1.295,4.298)],(-.227,.397,1),1.018,'jade')
 jadeTile('506f5f','274238',3.929,2.459,.804)
 def stoneblock(x,y,z,w,d,h,j,palette):
  n=22
  vs=[];pals=['426059','587267','637775','87988a','aab499','98998b'] if palette==0 else ['575853','7a7267','817e70','8d8575','978f78','bdac92']
  for i,(t,r) in enumerate([(0,.81),(.027,.982),(.244,1),(.31,.944),(.5,.825),(.76,.794),(.782,.742),(.936,.709),(1,.513)]):
   row=[]
   for u in range(n):
    a=u*tau/n
    f=r*(1+.055*sin(11*a+j)+.036*sin(6*a+i+j*.95))
    row.append((x+w*f*math.copysign(abs(cos(a))**.713,cos(a))+.113*h*t*cos(j),y+d*f*sin(a),z+h*(t+.051*sin(a*6+j)*t-.114*t*cos(a+j))))
   vs.append(row)
  for i in range(len(vs)-1):
   ringmesh(vs[i:i+2],pals[int(.716*i)],i in (1,3,4),i==len(vs)-2)
  for j in range(6):
   rr=R.uniform(.056,.15)
   k=(2*j+9)%n;u,v,t=vs[7][k]
   ball(u,v,t,rr,.731*rr,.31*rr,['588133','73994a','8da044'][j%3],8,5)
 cue(1)
 for x,y,w,d,h,j,pal in [(-1.667,.044,1.599,1.303,1.054,2,1),(.086,.677,1.079,1.087,1.254,1,0),(1.742,.283,1.424,1.091,1.899,3,0),(2.524,-.69,.749,.672,.844,4,1),(.691,-1.009,.709,.781,.592,0,1),(-2.793,-1.084,.667,.613,.776,5,0),(-1.434,-1.761,.688,.418,.332,7,0)]:
  stoneblock(x,y,.017,w,d,h,j,pal)
 for i in range(28):
  a=i*tau/28;u=3.336*cos(a);v=1.879*sin(a)
  stone(u,v,.075,.564)
  if i%2==0:rush(u,v,.208,.764)
 cue(0)
 origin=(-.767,-.532,1.217)
 for j in range(9):
  q=j*2.35
  def pt(t):
   return (-.75+1.107*t*cos(q)+.134*sin(5*t+j),-.531-1.131*t-.114*sin(4*t+j),1.176-.983*t**1.23+.038*sin(4*t))
  for i in range(11):
   t=i/11;timber(pt(t),pt((i+1)/11),.079*(1-.89*t),'ad773d',.071*(1-.871*t))
   if i%3==1:
    u,v,h=pt(t);tube((u,v,h),(u+.212*cos(i+j),v-.138,h-.215),.022,'c99c58',.004,6)
 cue(2)
 def cane(u,v,h,w,lean,col):
  def loc(t):return (u+lean*t*t,v+.177*t+.042*sin(t*8),1.066+h*t)
  for j in range(9):
   a=j/9;b=(j+1)/9;m=(a+b)*.5
   r=w*(1-.587*a)
   tube(loc(a),loc(m),r,col,r*.918,17)
   tube(loc(m),loc(b),.918*r,col,.97*r,17)
   tube(loc(a),loc(a+.009),r*1.106,'bfd277',1.103*r,17)
   tube(loc(a+.009),loc(a+.015),r*1.054,'577937',1.103*r,17)
   if j<3:continue
   side=(-1)**j
   p=loc(b);L=.388+.4*sin(j*.496)**2
   br=[(p[0]+side*L*t,p[1]+.085*cos(j)*t,p[2]+.43*t-.291*t*t)for t in np.linspace(0,1,9)]
   path(br,.014,'526b37',7)
   for k in range(7):
    x,y,z=br[2+k]
    a=.611*k+j;length=.549+.086*sin(a)
    elev=.285*(.426*sin(a*4)+(-1)**k)
    verts=[]
    for t in np.linspace(.001,.999,8):
     for s in (-1,0,1):
      width=.067*sin(t*pi)**.783*s
      verts.append((x+side*(length*t-width*elev),y+.236*t*sin(a)+.03*(s==0)*sin(t*pi),z+elev*t+.148*t-.258*t*t+.766*width))
    f=[(j*3+l,j*3+3+l,j*3+4+l,j*3+1+l)for j in range(7)for l in (0,1)]
    geo(verts,f+[p[::-1] for p in f],['298065','3c7950','5fa445','7bab4a','34694d'][k%5],True)
 cane(-.839,-.488,3.92,.122,.258,'589445')
 cane(-.761,-.414,3.361,.114,-1.446,'338159')
 cane(-.816,-.516,2.654,.091,.892,'87ab46')
 cue(3)
 cane(.791,.748,3.465,.111,1.17,'397949')
 cane(.992,.278,2.915,.104,1.832,'749740')
 bamboo(2.291,1.037,.472,1.491,n=3)
 bamboo(-2.531,.523,.507,1.673,n=3)
 desc['fall']=['bamboo',23]
def lakePavilion():
 openSet('lakePavilion','湖心亭看雪（节选）','明末清初 · 张岱',[('一白',-.383,1.638,2.435),('一痕',-2.971,-.011,1.015),('一点',1.627,.797,2.193),('一芥',-.361,-1.626,1.173)],(.186,.451,1),1.018,'snow')
 jadeTile('98c8cf','3d748a');waves(88,'ice')
 cue(0)
 for j in range(10):
  x=-3.461+.744*j;y=1.948+.149*sin(j);h=1.144+.713*cos(3.326*j)
  rockspire(x,y,-.048,.684,h,1)
  ball(x,y,h*.883,.251,.264,.188,snow)
 for i in range(3):haze(-2.731+i*2.594,1.367,.916+.346*cos(i),1.147,'d3e8ec')
 for i in range(36):
  a=i*2.391;w=R.uniform(.059,.42)
  x=R.uniform(-3.363,3.571);y=R.uniform(-1.996,1.574)
  ball(x,y,-.025,w,.534*w,.083,'d6e8ea',10,6)
 cue(1)
 def line(t):
  return (-3.885+3.624*t,-1.381+2.842*t+.317*sin(t*5.817),.01+.184*math.exp(-((t-.341)*12)**2))
 for i in range(48):
  pt=line(i/48);q=line((i+1)/48)
  beam(pt,q,.182,.41,'678e9c')
  x,y,z=pt
  ball(x,y,z+.088,.213,.266,.059,snow,10,6)
  if i%10==0:pine(x,y,z+.085,.411+.303*sin(i*2.851),True)
 bed(-3.294,-1.359,.604,.469,.278,1)
 for i in range(4):pine(-3.597+.151*i,-1.56+.147*i,.216,1.06+.483*cos(2.316*i),True)
 cue(2)
 bed(1.911,.239,1.403,.713,.242,1)
 pavilion(1.642,.187,.224,.492,1,True,'466273','844c31')
 for i in range(12):
  h=.421*(1-i/12);w=1.675-.543*i/12
  box(1.648,.202,.964+.413*(i/12)**1.268,w,.994-i/12*.98,.065,snow,.014)
 for i in range(3):pine(2.659+i*.21,.46,.177,.613+.556*sin(i*1.564),True)
 cue(3,'boat')
 boat(-.427,-1.457,.513,True)
 scholar(-.807,-1.473,.216,.293,'25394b',.214,2)
 waterline(-.279,-1.582,1.121,.303,'e5f9f9')
 desc['sail']=[[-.379,0],[-.173,-.146],[.251,-.179],[.538,-.264]]
 desc['fall']=['snow',96]


def moonCourt():
 openSet('moonCourt','记承天寺夜游（节选）','宋 · 苏轼',[('寻友',-2.618,.991,3.662),('同行',-.817,-.144,1.761),('竹柏影',1.87,-1.563,.608),('闲人',1.712,1.968,3.743)],(.174,.481,1),1.031,'night')
 jadeTile('58859c','273855',4.17,2.662,.41)
 cue(2)
 for i in range(12):
  for j in range(8):
   a=i*.651-3.581;b=j*.599-2.098
   if abs(a)>3.32 and abs(b)>2.02:continue
   box(a,b,.034,.643,.589,.076,['769ba9','7295a5','719aa9','87abba'][(i+j*3)%4],.016)
 # The crossing silhouettes lie on the dry paving. No pond is placed in this court.
 for i in range(4):
  def shadowStem(t):return (3.327-(1.773+.213*i)*t,-.567-1.61*t+.223*i+.135*sin(4.81*t+i),.078)
  for j in range(8):
   a=shadowStem(j/8);b=shadowStem((j+1)/8)
   beam(a,b,.008,.061,'364f6c')
   for g in (-1,1):
    x,y,z=b
    v=x-.231-.11*cos(i*3.74);w=y+g*.103
    pts=[(x,y,.079),(x-.192,y+g*.111,.079),(v-.183,w+.052*g,.079),(v,w-.071*g,.079)]
    geo(pts,[(0,1,2,3),(3,2,1,0)],'334e68')
 cue(0)
 box(0,1.891,.996,7.738,.198,1.944,'b4babc',.063)
 box(0,1.871,.187,7.761,.276,.291,'425571',.043)
 roof(.007,1.879,1.96,7.941,.933,.353,'24405d','547895',True)
 pavilion(-2.286,.794,.082,.968,1,True,'20394b','923125')
 wallScreen(-2.317,1.225,.266,2.013,1.288,'863b29',14)
 for i in [-1,1]:
  box(-2.327+i*.787,.294,.808,.361,.182,1.317,'955431',.038,.398*i)
 for j in range(4):box(-2.389,-.509-.179*j,.245-.052*j,1.893-.037*j,.228,.083,'92999d',.018)
 for j in range(5):
  box(.817+.494*j,1.767,1.04,.342,.153,.521,'244763',.026)
  for i in [-1,0,1]:box(.817+.494*j+.096*i,1.671,1.04,.041,.082,.514,'965336')
 cue(1)
 scholar(-1.237,-.894,.089,.922,'be6034',.77,2)
 scholar(-.139,-.517,.088,.948,'206d87',-.911,0)
 cue(3)
 sun(1.151,2.015,3.071,.556,moon=True)
 haze(1.914,1.631,2.68,.578,'cee4ee')
 for i,j in [(3.214,.565),(2.882,.17),(2.934,-.624),(3.464,-.341)]:
  k=R.uniform(.474,.818)
  stone(i,j,.121,k,2)
 bamboo(2.911,-.133,.153,1.871,'397561',6)
 bamboo(3.336,-.894,.181,1.278,'37765b',3)
 pine(2.989,1.287,.098,3.282)
 pine(-3.51,-.692,.153,2.456)
 for j in range(8):rush(2.451+.146*j,-.567+.362*sin(2.29*j),.077,.658)
def petal(x,y,z,k,a,span,height,width,base,middle,edge,variation):
 # Petal bowl: a rolled rim, central vein, an arch and a slightly swung tip.
 rings=[];n=12;m=7
 def p(t,v):
  w=(sin(pi*t)**.752+.005)*width
  r=.033+span*(.663*t+.329*t*t)+.154*span*sin(pi*t)
  q=a+variation*.116*t
  h=height*(1.107*t-.114*t*t+.251*v*v*sin(t*pi)+.021*cos(v*pi)*sin(t*pi))
  return x+k*(r*cos(q)-v*w*sin(q)),y+k*(r*sin(q)+v*w*cos(q)),z+k*h
 for t in np.linspace(.002,.999,n+1):rings.append([p(t,v) for v in np.linspace(-1,1,m)])
 # A true closed, thin ribbon. Vertex colour is shaded continuously along
 # the length. Its two skins have opposite winding, avoiding coplanar facets.
 front=sum(rings,[]);back=[(X,Y,Z-.0126*k) for X,Y,Z in front]
 ids=len(front)
 faces=[];hues=[]
 def tone(a,b,u):
  return ''.join('%02x'%round(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u)for i in (0,2,4))
 for i in range(n):
  u=(i+.5)/n;c=tone(base,middle,min(1,u*1.427))
  c=tone(c,edge,max(0,(u-.462)/.538)**1.76)
  for j in range(m-1):
   a=m*i+j;f=(a,a+m,a+m+1,a+1)
   faces.extend([f,tuple(d+ids for d in f[::-1])])
   hues.extend([c,tone(c,'cb6787',.157)])
 rim=list(range(0,n*m,m))+[n*m+i for i in range(m)]+[i*m+m-1 for i in range(n-1,-1,-1)]+list(range(m-2,0,-1))
 for a,b in zip(rim,rim[1:]+[rim[0]]):
  faces.append((b,a,a+ids,b+ids));hues.append(tone(middle,edge,.638))
 v0,fc,pig,sm=A.buffers.setdefault(A.group,[[],[],[],[]]);base=len(v0)
 v0.extend(front+back);fc.extend([tuple(base+q for q in f) for f in faces]);pig.extend(hues);sm.extend([True]*len(faces))
 if k>.7:path([p(t,0)for t in np.linspace(.02,.947,10)],.005*k,'ffd7df',5)
def lotusBloom(x,y,z,k,bud=False):
 for m,(count,r,h,width) in enumerate([(10,1.154,.531,.316),(9,.847,.857,.308),(7,.476,.991,.219)]):
  for j in range(count):
   a=j*tau/count+m*.492
   petal(x,y,z+.036*m*k,k,a,r*(.247 if bud else 1),h*(1.2 if bud else 1)+.166*sin(j*7.152),width*(.757 if bud else 1),
    'ffe7bf' if m<2 else 'fbd6c1',['ffdbe3','ffbdd1','ff91b1'][m],['ee7094','e14a79','c92e58'][m],sin(a*.724))
 if not bud:
  for i in range(37):
   a=i*2.399;rr=.317+.023*sin(i*2.4)
   p=(x+.156*k*cos(a),y+.156*k*sin(a),z+.181*k)
   q=(x+k*rr*cos(a),y+k*rr*sin(a),z+k*(.73+.044*cos(i*1.18)))
   tube(p,q,.012*k,'ffd954',n=7)
   ball(*q,.034*k,.034*k,.046*k,'f9af1f',9,5)
  cyl(x,y,z+.592*k,.154*k,.368*k,'9bbd42',.22*k,n=28)
  for j in range(11):
   a=j*2.401;rr=k*.153*math.sqrt(j/10)
   ball(x+rr*cos(a),y+rr*sin(a),z+.788*k,.037*k,.037*k,.039*k,'e3cd4e',8,5)
def wetPad(x,y,z,r,palette=0,tilt=.18):
 c=['329962','559f3f','217b61','69b447'][palette]
 def pt(a,u):
  w=u*r*(1+.047*cos(7*a+1.233)+.031*sin(13*a))
  return (x+w*cos(a),y+w*sin(a),z+w*(tilt*sin(a)+.031*cos(a)+.093*u+.082*u*u*sin(5*a+.826)))
 n=46;m=6
 V=[pt(i*tau/n,.001+j*.1638)for j in range(m+1)for i in range(n)]
 faces=[(b,b+n,n*j+(i+1)%n+n,n*j+(i+1)%n)for j in range(m) for i in range(n)for b in [i+j*n]]
 geo(V,faces+[f[::-1] for f in faces],c,True)
 for i in range(14):
  t=i*tau/14
  p=[Vector(pt(t,u))+Vector((0,0,.008)) for u in np.linspace(.012,.931,9)]
  path(p,.008*r,'b6d461',5)
  for g in [1,-1]:
   u,v,w=pt(t+.109*g,.821)
   tube(p[4],(u,v,w+.009),.007*r,'9ec453',.002*r,n=5)
 for j in range(7):
  t=1.052+j*2.409;h=.617 if j%2 else .172
  u,v,w=pt(t,h);l=.101 if j==0 else .036
  ball(u,v,w+.041*r,l*r,l*.814*r,l*.636*r,'b2e8d4',10,6)
def lotus():
 openSet('lotus','爱莲说（节选）','宋 · 周敦颐',[('淤泥',-2.584,-1.374,.549),('清涟',1.991,-1.674,.941),('外直',-.417,-1.322,1.812),('亭亭',.536,.252,4.112)],(.191,.446,1),1.035,'jade')
 jadeTile('319da0','145053',3.997,2.588,.916);waves(227)
 cue(0)
 bed(-2.354,-.971,1.233,.833,.331,5)
 for j in range(4):
  x=-2.647+.472*j;y=-1.099+.156*j
  ball(x,y,.357,.337,.136,.118,'e2b26a',15,9,False,.288)
  for i in range(7):
   a=i*.487
   path([(x+.227,y,.329),(x+.197,y-.141,.303),(x+.141+.062*i,y-.279,.271-.113*sin(a)),(x+.094+.079*i,y-.319-.118*i/7,.188)],.014,'9e6433',6)
 for i in range(11):
  stone(-2.985+i*.141,-1.471+.112*sin(i),.147,.332)
 cue(1)
 for i,(x,y,z,r,pal,u) in enumerate([(-2.416,.433,.316,1.027,2,.216),(1.766,-.887,.379,1.192,0,.151),(2.997,-.452,.277,.689,3,.128),(-.937,-.716,.266,.874,1,.076),(1.724,1.119,.559,.868,3,.351),(-2.764,1.261,.606,.601,0,.376)]):
  tube((x-.122,y,.011),(x,y,z),.037,'44824c',n=8)
  wetPad(x,y,z,r,pal,u)
  if i in (0,1,3):
   for j in range(2):waterline(x,y,1.283*r+j*.171,.989*r+.114*j,'9be3df')
 cue(2)
 # Cylindrical petioles, one enlarged cut with longitudinal air channels.
 for x,y,h in [(.252,.131,2.336),(-1.695,.704,1.879),(2.111,.491,1.664)]:
  tube((x-.134,y,.028),(x,y,h+.088),.071,'6ea13b',.069,n=22)
  for j in range(9):
   u=.049+.177*j
   if u>h:break
   ball(x-.121+u*.046,y-.069,u,.016,.016,.019,'6c8038',8,5)
  for j in range(3):waterline(x,y,.33+j*.17,.174+j*.068,'c2f7eb')
 tube((-.429,-1.322,.014),(-.42,-1.341,1.201),.249,'63983b',.213,28)
 cyl(-.422,-1.342,1.21,.212,.051,'dfe7a2',n=27)
 for i in range(8):
  a=tau*i/8
  cyl(-.422+.132*cos(a),-1.342+.13*sin(a),1.238,.044,.012,'537329',n=13)
 cyl(-.422,-1.342,1.241,.062,.012,'517434',n=18)
 cue(3)
 lotusBloom(.252,.131,2.332,1.526)
 lotusBloom(-1.695,.704,1.879,.872,True)
 lotusBloom(2.111,.491,1.664,.731)
 for i in range(5):rush(-3.125+.236*i,.571+.41*sin(i),.072,1.119,True)
 for i in range(8):duckweed(-1.918+.242*i,.785+.181*sin(i*2.56),.826)
 for i in range(4):duckweed(2.483+.171*i,-1.325+.154*cos(i),.549)
 desc['fall']=['petal',12]



def lift(dx=0,dy=0,dz=0,a=0,b=1):return[dx,dy,dz,a,b]
stay=lift()
def perform(i,tag,pivot,frames,axis=2,pin=-1,drift=None):
 cue(i,tag)
 assert len(frames)==4 and all(len(f)==5 for f in frames)
 desc.setdefault('moves',[]).append(['cue'+str(i)+tag,pivot,axis,frames,pin,drift])
def invisible(*p):return lift(b=0)
def accent(i,tag,point,axis=2,angle=5,dy=0,dz=.083,k=1.05,drift=None,pin=-1):
 a=[stay]*4;a[i]=lift(0,dy,dz,angle,k)
 perform(i,tag,point,a,axis,pin,drift)
def flowShape(fn,nu,nv,c,under=None,smooth=True):
 verts=[fn(i/nu,j/nv)for j in range(nv+1)for i in range(nu+1)]
 faces=[(a,a+1,a+nu+2,a+nu+1)for j in range(nv)for i in range(nu)for a in [i+(nu+1)*j]]
 geo(verts,faces,c,smooth)
 if under:geo(verts,[f[::-1]for f in faces],under,smooth)
def poemSet(name,pins,view=(.245,.458,1),fit=1.038,season='sun'):
 m=__import__('course').riverbank()[name]
 openSet(name,m['src'],m['author'],pins,view,fit,season)
 desc['seconds']=.893
def ribbon(x,y,z,r,th,c):
 streets.hring(x,y,z,r,th,c)
def pourCurve(pts,rad,c,n=10,steps=4):
 streets.naturalLine(pts,rad,c,n,steps)
def spiralBun(x,y,z,k,side=0,c=red):
 u=k*.094
 ball(x,y,z,u,u,u*1.12,'25242a',14,9)
 for a in range(4):
  ribbon(x,y,z+k*(a-1.66)*.027,k*(.088+.01*sin(a)),k*.011,'453134')
 tube((x-u*1.9*cos(side),y-u*1.9*sin(side),z+.052*k),(x+u*1.71*cos(side),y+u*1.71*sin(side),z+.066*k),.012*k,gold)
 ball(x+u*1.76*cos(side),y+u*1.76*sin(side),z+.066*k,.036*k,.036*k,.041*k,c,9,6)


def ornament(x,y,z,k=1,lilac=False):
 # Small radially layered flowers with visible carpels.
 for i in range(8):
  a=pi*i/4
  ball(x+.074*k*cos(a),y+.074*k*sin(a),z+.028*k,.094*k,.043*k,.026*k,(['fff3d6','fff2c2','f2b334'] if not lilac else ['fba3a4','ffb4b9','fbd1ce'])[i%3],8,4,False,a)
 ball(x,y,z+.057*k,.051*k,.049*k,.041*k,'fcad30',10,6)
def penjing(x,y,z,k):
 # Bent camphor trunk. Leaf clusters are animated independently at
 # genuine branch tips, with a separate autumn palette in the viewer.
 def p(a,b,c):return x+k*a,y+k*b,z+k*c
 cue(1,'branches')
 pourCurve([p(0,0,-.071),p(.084,.033,.419),p(-.251,.076,1.016),p(-.063,0,1.566),p(-.128,0,2.094),p(.143,0,2.55)],[k*r for r in [.216,.166,.152,.108,.071,.037]],'6d4732',15)
 for j in range(7):
  a=j*2*pi/7
  tube(p(0,0,.273),p(.414*cos(a),.353*sin(a),.005),k*.118,'69412b',.022*k)
 for j,(a,b,h) in enumerate([(1.036,-.152,1.545),(-1.081,.046,1.596),(-.764,.131,1.846),(.691,.071,2.011),(-.227,-.612,1.796),(.236,.103,2.483),(-.453,.065,2.33),(.738,.419,1.861)]):
  cue(1,'branches')
  q=p(a,b,h)
  stem=[p(-.148,.035,h*.62),p(a*.515-.065,b*.553,h-.477),p(a*.813,b*.721,h-.287),q]
  pourCurve(stem,[k*r for r in [.086,.048,.036,.016]],'674233',8,3)
  for n in [-1,1]:tube(stem[-2],p(a+.397*n,b+.211*n,h-.094),.023*k,walnut,.008*k)
  perform(1,'canopy'+str(j),q,[lift(b=.932),lift(b=1.104),lift(b=.786),lift(b=.005)],pin=1 if j==5 else -1)
  for i in range(10):
   t=2.4*i;d=k*.479*(1-i/10)**.361
   u=q[0]+d*cos(t);v=q[1]+d*.732*sin(t);w=q[2]+k*(.204*sin(pi*i/10)+.085*sin(t))
   ball(u,v,w,k*.32,k*.285,k*.271,['498447','6a9e46','9abc55','326747','749645'][i%5],11,7)
   for side in [1,-1]:
    leafShape((u,v,w+.167*k),(u+side*.251*k,v+.128*k,w+.293*k),.089*k,'a0b950' if i%2 else '548844',.929*i)
  perform(0,'sprig'+str(j),q,[stay,invisible(),invisible(),invisible()])
  for i in range(12):
   t=i*2.401
   u=q[0]+.603*k*cos(t);v=q[1]+k*.416*sin(t);w=q[2]+k*(.17+.239*sin(i*4.42))
   for m in range(5):
    t=m*tau/5
    ball(u+.063*k*cos(t),v-.017*k,w+.066*k*sin(t),.056*k,.058*k,.068*k,['ff927f','ffbbb4','fba2b2','f28b9c'][i%4],7,4)
   ball(u,v-.084*k,w,.041*k,.036*k,.041*k,'fbb237',7,4)
def seasonLodge():
 poemSet('seasonLodge',[('春芳',-2.187,-1.488,1.196),('夏荫',2.348,-.497,3.357),('秋霜',-.71,1.486,3.703),('冬石',.953,-1.988,.616)],(.276,.433,1),1.062,'peach')
 jadeTile('bea982','4c5442')
 desc['palettes']=['peach','jade','autumn','snow']
 desc['hint']='点春夏秋冬，比较山亭与溪水'
 desc['seconds']=1.143
 cue(2,'hills')
 for x,y,r,h in [(-2.974,1.369,.953,2.844),(-1.862,1.716,1.087,3.233),(-.627,1.898,.903,3.544),(.315,1.788,.748,2.936),(1.064,1.847,.749,2.241),(1.978,1.476,.782,1.824),(2.688,1.061,1.157,1.871)]:
  rockspire(x,y,.017,r,h,4)
 bed(-2.172,-.214,1.826,1.998,.772,4);bed(2.361,.066,1.641,1.697,.749,4)
 bed(-.021,1.397,1.197,.867,.586,4)
 cue(1,'lodge')
 pavilion(-2.321,.073,.739,.815,1,True,'24454d','a13e1e')
 for i in range(4):box(-2.182,-.879-.124*i,.794-i*.086,.808,.288,.135,['afafb0','888582'][i%2],.024)
 scholar(-2.25,-.32,.905,.676,'bd5a32',.047,2)
 for k in [-1,1]:
  x=k*1.132
  for j in range(4):
   stone(x-.245*k+.161*sin(j),1.113-.336*j,.371,.847)
 perform(3,'brook',(0,0,0),[lift(dz=.412),lift(dz=.454),lift(dz=.273),lift(dz=.064)])
 ringmesh([contourLoop(4.196,2.66,-.473,.529),contourLoop(4.196,2.66,0,.529)],'45aaa1',True)
 for j in range(33):
  u=R.uniform(-3.495,3.113);v=-1.94+.432*sin(5.114*j)
  box(u,v,.007,.331+.116*sin(j*2),.017,.009,'c3e6ca')
 for j in range(4):
  path([(.356+(.961+j*.209)*cos(u),-1.313+(.423+j*.175)*sin(u),.013)for u in np.linspace(-2.473,-.212,16)],.009,'c3ede2',5)
 cue(3,'boulders')
 for j in range(29):
  a=j*2.4;x=.466+(.7+j*.073)*cos(a);y=-1.631+.618*sin(a)
  stone(x,y,.053,R.uniform(.636,1.251) if j>3 else 1.393,2)
 for i in range(7):stone(-.196+.428*sin(i*4.378),.18*i-.72,.11,.779)
 penjing(2.386,-.358,.729,1.074)
 perform(0,'florals',(-2.699,-1.281,.732),[stay,lift(b=.413),invisible(),invisible()])
 for i in range(38):
  x=-2.317+.982*cos(i*2.399);y=-1.211+.356*sin(i*2.399);z=.738+R.uniform(.162,.394)
  tube((x-.026,y,.56),(x,y,z),.013,'48744c',n=5)
  ornament(x,y,z,.746+R.random()*.294,i%4!=0)
 cue(2,'meadow')
 for x,y,k in [(2.341,-.399,1.22),(-2.132,-.191,1.36)]:
  for j in range(109):
   a=j*2.3999;r=k*R.uniform(.539,.967)
   u=x+r*cos(a);v=y+r*.809*sin(a)
   for t in [-1,0,1]:
    leafShape((u,v,.771),(u+.07*t,v+.013*sin(a),.807+R.uniform(.024,.119)),.024,R.choice(['6b973d','5b914d','92a952','798b42']),t*2.064)
 perform(1,'shade',(2.35,-.482,.756),[lift(b=.405),stay,lift(b=.343),invisible()])
 for i in range(8):
  a=i*.785
  ball(2.469+(.72-.08*i)*cos(a),-.257+.487*sin(a),.757+i*.0007,.557,.392,.006,'467040',16,4)
 cue(2,'haze')
 haze(-.432,1.11,2.432,.877,'e4e4cf')


def peachStone():
 poemSet('peachStone',[('首尾',-3.165,-.586,1.752),('箬篷',.227,-.141,3.496),('小窗',-.817,-.838,2.602),('雕栏',1.07,-.826,1.997)],(-.458,.423,1),1.042,'study')
 desc['hint']='拖动核舟看另一面 · 点小窗开合'
 # The four shutters on each side are hinged separately to the lintel.
 desc['toggle']={'sash':[2,3],'inside':[2,3]}
 wood1,wood2,wood3,wood4='693724','a55428','d0894a','eca76a'
 G('plinth')
 box(0,0,-.012,6.019,2.448,.264,'352731',.119)
 box(0,0,.104,5.845,2.306,.079,'ca883c',.037)
 box(0,0,.192,5.742,2.205,.143,'562e25',.057)
 for x in [-1.926,1.926]:
  for y in [-.682,.682]:
   box(x,y,.314,.637,.465,.173,wood1,.086)
   tube((x,y,.331),(x,y*.787,.884),.106,wood1,.137,n=14)
   ball(x,y*.776,.916,.153,.167,.179,bronze)
  beam((x,-.721,.318),(x,.736,.313),.127,.147,wood1)
 shade(0,0,-.165,8.494,4.117,.581)
 cue(0,'sides')
 def shape(t,h=0):
  # Longitudinal keel; surface striations run from bow to stern.
  w=.357+.611*(1-abs(t)**2.757)
  return t*3.878,w*(.352+.648*h**.546),.453+.849*h+.562*t**4
 for i in range(7):
  m=i/7
  rows=[]
  for t in np.linspace(-1,1,58):
   _,r,b=shape(t,m);x,d,h=shape(t,m+1.01/7)
   rows.append([(x,-r,b),(x,r,b),(x,d,h),(x,-d,h)])
  ringmesh(rows,[wood1,'894125','8b4623','a5552a','ac6130','bd7033','70381c'][i],True)
 for sign in [-1,1]:
  for h in [.193,.629,.902,.979]:
   pts=[(x,sign*r,z)for x,r,z in [shape(t,h)for t in np.linspace(-1,1,43)]]
   path(pts,.054 if h>.94 else .022,wood3 if h<.89 else 'e6a353',7)
  for u in np.linspace(-.911,.911,17):
   x,r,z=shape(u,.75)
   arc(x,sign*(r+.005),z,.126,.063,.012,'7b4424',0,.026,pi-.033,10)
   streets.disc(x,sign*(r+.009),z-.019,.036,.047,'e8a450',11)
 for i in range(39):
  x,r,z=shape((i-19)/19.5,1)
  box(x,0,z+.015,.188,r*1.955,.067,[wood3,'c27b46','d89956'][i%3],.012)
 # A hand-carved canopy and woven rain shelter.
 cue(1,'roof')
 for f in [-1,1]:
  for s in [-1,1]:
   box(.145+f*1.486,.776*s,1.998,.162,.137,1.352,wood1,.036)
   for h in [1.439,2.586]:box(.145+f*1.486,s*.776,h,.233,.201,.138,wood3,.023)
  for z in [1.437,2.686]:box(.145,.779*f,z,3.276,.216,.152,wood2,.034)
  box(.145,.81*f,2.742,3.417,.222,.061,wood4,.016)
 for j in range(25):
  u0=j*pi/25;u1=(j+1.046)*pi/25
  def top(i,l):
   t=u0+i*(u1-u0)
   return .145+3.458*(l-.5),-.957*cos(t),2.663+.669*sin(t)+.053*(l*2-1)**6
  flowShape(top,3,10,['c5834a','dca263','e7af6d','cf9253'][j%4],wood3)
  path([top(0,t)for t in np.linspace(0,1,9)],.013,'996232',6)
 for j in range(7):
  x=.142+(j-3)*.573
  arc(x,0,2.668+.046*((j-3)/3)**6,.937,.654,.051,wood1,pi/2,0,pi,26)
  arc(x,0,2.72+.046*((j-3)/3)**6,.949,.644,.021,wood4,pi/2,.011,pi-.011,26)
 for d in [-1,1]:
  cue(2,'rims')
  for j in range(3):box(.145+(j-1)*.705,.796*d,2.131,.049,.127,1.008,wood1)
  for j in range(4):
   x=.145+.706*(j-1.5);y=d*.866
   perform(2,'sash'+str(j+2*d+2),(x,y,2.577),[stay,stay,lift(a=d*9),lift(a=d*88)],0)
   for dz in [-.417,.417]:
    box(x,y,2.128+dz,.661,.087,.086,wood3,.016)
    box(x,y+d*.044,2.128+dz,.565,.032,.026,wood4,.011)
   for dx in [-.284,.284]:box(x+dx,y,2.139,.076,.096,.863,wood2,.019)
   for dx in [-.121,0,.121]:box(x+dx,y,2.123,.026,.04,.772,wood3)
   box(x,y,2.107,.546,.048,.463,'daa068',.032)
   for dy in [-.279,-.147,.143,.278]:
    box(x,y+d*.03,2.109+dy,.531,.057,.041,wood1,.011)
   for a in range(4):
    t=a*pi/2
    beam((x+.121*cos(t),y+d*.036,2.104+.121*sin(t)),(x-.121*sin(t),y+d*.036,2.104+.121*cos(t)),.032,.029,wood1)
   for l in [-1,1]:tube((x+l*.232-.041,y,2.587),(x+l*.232+.041,y,2.587),.059,bronze,n=14)
   streets.disc(x,y+d*.041,1.786,.047,.071,wood4,n=12)
  cue(3,'inside')
  for j in range(17):
   x=.139+(j-8)*.175
   cyl(x,.581*d,1.713,.034,.628,wood2,n=10)
   ball(x,.581*d,2.021,.049,.049,.059,wood4,9,5)
   if j<16:
    for u in [-1,1]:beam((x,.581*d,1.841+.091*u),(x+.175,.581*d,1.841-.091*u),.029,.037,wood4)
  for z in [1.625,1.978]:box(.145,d*.581,z,2.843,.092,.061,wood3,.013)
 # Small passengers, the raised hat and central handscroll carved in warm pear wood.
 def carved(x,y,z,k,n,ang):
  def p(u,v,w):
   return x+k*(u*cos(ang)-v*sin(ang)),y+k*(v*cos(ang)+u*sin(ang)),z+k*w
  def bead(u,v,h,a,b,c,col):ball(*p(u,v,h),k*a,k*b,k*c,col,16,9,False,ang)
  bead(0,-.096,.26,.256,.395,.233,wood2)
  bead(0,0,.46,.251,.231,.337,wood3)
  bead(0,0,.884,.198,.181,.239,wood4)
  if n!=1:
   bead(.003,0,1.064,.22,.184,.108,wood1)
   if n==0:
    cyl(*p(0,.016,1.198),.179*k,.241*k,wood1,.204*k,17)
    box(*p(0,.051,1.233),.448*k,.383*k,.07*k,'663220',.023*k,ang)
   else:bead(0,0,1.196,.091,.089,.109,wood2)
   for i in range(9):
    a=(i-4)*.024
    tube(p(a,-.157,.796),p(a*.641,-.246,.459+.039*abs(i-4)),.023*k,wood1,.004*k,n=7)
  for i in [-1,1]:
   bead(i*.079,-.162,.916,.021,.023,.031,'542b1e')
   tube(p(i*.215,-.009,.634),p(i*.139,-.281,.486),.084*k,wood2,.126*k)
   bead(.13*i,-.355,.512,.063,.066,.06,wood4)
   bead(.106*i,-.307,.154,.076,.138,.067,wood1)
  bead(0,-.198,.858,.037,.044,.043,wood3)
 cue(0,'guests')
 carved(-2.373,-.054,1.411,1.174,0,-.662)
 carved(-1.788,-.38,1.353,.919,2,-1.028)
 carved(-2.852,.328,1.532,.863,1,.55)
 box(-2.357,-.442,2.009,.843,.259,.043,linen,.014,.417)
 for s in [-1,1]:
  tube((-2.351+.38*s,-.628+.169*s,2.041),(-2.423+.38*s,-.341+.169*s,2.033),.041,wood4)
 carved(2.241,-.36,1.387,.917,1,.381)
 carved(2.787,.2,1.477,.914,2,2.103)
 tube((1.636,-.515,2.025),(3.779,-.681,1.983),.045,wood1)
 box(3.511,-.655,1.983,.532,.173,.068,wood3,.031,-.096)
 streets.revolve(2.419,.286,1.429,[(.167,0),(.214,.111),(.183,.235),(.094,.284),(.032,.344)],wood1,18)


def oldCash(x,y,z,r):
 # The aperture is square throughout the thickness of the coin.
 gild='d09b47';brass='a06a2a'
 pts=lambda t,w=1:(x+r*w*cos(t),y+r*w*sin(t),z)
 for i in range(48):
  def edge(t,w):return pts(t,.224/max(abs(cos(t)),abs(sin(t))) if w==0 else w)
  rows=[]
  for j in [i,i+1]:
   t=j*tau/48
   rows.append([(a,b,z+r*h) for w,h in [(0,-.071),(0,.067),(.986,.067),(1,.038),(1,-.039),(.986,-.071)]for a,b,_ in [edge(t,w)]])
  ringmesh(rows,brass,False,False)
 for s in [-1,1]:
  ribbon(x,y,z+r*.063*s,r*.942,r*.051,gild)
  for j in [-1,1]:
   box(x+j*.261*r,y,z+s*.082*r,.064*r,.584*r,.045*r,gild,.012*r)
   box(x,y+j*.261*r,z+s*.082*r,.584*r,.064*r,.045*r,gild,.015*r)
 # Raised seal-like rosettes and knots on the flan.
 for i in range(4):
  a=i*pi*.5
  for m in range(7):
   b=m*2*pi/7
   X=x+.587*r*cos(a)+.135*r*cos(b);Y=y+.587*r*sin(a)+.135*r*sin(b)
   ball(X,Y,z+.093*r,.043*r,.097*r,.037*r,gild,10,6,False,b+1.57)
  cyl(x+.587*r*cos(a),y+.587*r*sin(a),z+.087*r,.092*r,.058*r,gild,n=14)
 for j in range(40):ball(*pts(tau*j/40,.844)[:2],z+.077*r,.024*r,.024*r,.024*r,'e5b465',8,5)
def oilSkill():
 poemSet('oilSkill',[('葫芦',.661,-.593,1.394),('覆钱',1.213,-.104,2.581),('沥油',.494,-.227,4.164),('钱孔',-2.335,-1.226,.626)],(.312,.516,1),1.048,'study')
 desc['extent']=[[-3.883,-.487,-2.077],[3.882,5.206,2.078]]
 desc['seconds']=1.258
 jadeTile('d79e64','704333',3.912,2.081,.358)
 G('plinth')
 for j in range(22):
  u=1.825-.171*j
  w=3.808*(1-(abs(u)/2.14)**5)**.199
  box(0,u,.006,2*w,.023,.009,wood)
  for i in range(4):
   x=R.uniform(-w*.7,w*.7)
   box(x,u+.045,.005,.24+R.random()*.719,.012,.008,'c1864f')
 cue(0,'cask')
 x=-2.323;y=.853
 streets.revolve(x,y,.023,[(.594,.012),(.683,.104),(.758,.781),(.726,1.447),(.691,1.57)],'884328',36)
 for j in range(23):
  t=j*tau/23
  beam((x+.688*cos(t),y+.688*sin(t),.129),(x+.721*cos(t),y+.721*sin(t),1.495),.039,.026,'613822')
 for h in [.194,.319,1.197,1.414,1.57]:
  ribbon(x,y,h,.719,.048,deep if h<1.5 else bronze)
 cyl(x,y,1.633,.689,.081,wood,n=36)
 box(x,y,1.723,.916,.157,.154,walnut,.041)
 for a in [-1,1]:tube((x+a*.421,y,1.405),(x+a*.916,y,1.905),.029,walnut)
 beam((x-.976,y,1.954),(x+.983,y,1.954),.097,.131,honey)
 G('cue0_bowl')
 x=.594;y=0
 # Lathed double gourd; tightly-bound hemp bands, a hollow mouth.
 profile=[(.472,.042),(.586,.069),(.683,.152),(.746,.292),(.783,.466),(.774,.619),(.743,.754),(.692,.878),(.599,1.019),(.453,1.142),(.371,1.209),(.354,1.281),(.406,1.354),(.523,1.483),(.567,1.593),(.561,1.738),(.506,1.873),(.445,1.949),(.352,2.057),(.306,2.172),(.319,2.334),(.383,2.397),(.38,2.469),(.273,2.471),(.261,2.412),(.243,2.184)]
 streets.revolve(x,y,0,profile,'d98521',54)
 for r,h in [(.568,1.656),(.571,1.598),(.779,.564),(.782,.483),(.688,.871)]:
  ribbon(x,y,h,r,.014,'ecae36')
 for j in range(6):
  r=.364+.047*abs(j-2.3)/3
  ribbon(x,y,1.21+j*.027,r,.023,red if j%2 else 'ab3c19')
 for s in [-1,1]:
  arc(x+.122*s,-.399,1.304,.146,.123,.028,red,n=19)
  pts=[(x,-.403,1.303),(x+.339*s,-.558,1.011),(x+.311*s,-.755,.82),(x+.492*s,-.718,.567)]
  pourCurve(pts,[.036,.036,.026,.034],red)
 cyl(x,y,2.31,.269,.068,'422724',n=37)
 shade(x,y,.031,2.74,2.126,.631)
 perform(1,'coin',(x,y,2.512),[lift(1.855,-.519,-2.413),stay,stay,stay],pin=1)
 oldCash(x,y,2.514,.647)
 perform(2,'dipper',(x-.047,y,4.071),[lift(-2.721,.963,-1.769,15),lift(-2.157,.764,-.924,17),stay,stay],1,2)
 # Shallow ladle, flared lip and the grain of its turned wooden handle.
 def lip(u,v):
  a=u*2*pi
  j=.566*v*cos(a);b=.437*v*sin(a)
  return x+.477+j-.061*v,y+b,4.082+.209*v*v+.363*j
 flowShape(lip,28,5,'cd8143','9a582e')
 path([lip(t,1)for t in np.linspace(0,1,34)],.032,'edb870',7)
 for i in range(4):
  a=1.318+2.8*i
  ball(x+.327+.139*cos(a),y+.217*sin(a),4.183,.241,.164,.029,'efb738',16,7)
 tube((x+.929,y,4.392),(x+3.076,y,5.061),.096,wood,.132,n=18)
 tube((x+2.529,y,4.89),(x+3.16,y,5.093),.149,walnut,n=18)
 ball(x+3.158,y,5.093,.151,.15,.146,walnut,17,9)
 # Source fixed to the lip, with the end of the oil landing inside the aperture.
 pourCurve([(x+.25,y,4.174),(x+.172,y,4.151),(x+.023,y,4.117),(x-.007,y,4.036)],[.087,.062,.056,.044],'efa920')
 perform(2,'stream',(x,y,4.043),[invisible(),invisible(),stay,stay],drift=[3.284,.004,0,-.005,.21])
 pourCurve([(x-.007,y,4.053),(x-.004,y,3.693),(x+.012,y,3.174),(x+.004,y,2.721),(x,y,2.34)],[.042,.035,.032,.031,.03],'eaa225',15,7)
 pourCurve([(x-.029,y-.029,4.031),(x-.018,y-.026,3.591),(x-.003,y-.024,3.014),(x-.007,y-.025,2.599)],[.007,.006,.005,.003],'ffef8f',5)
 cue(3,'tray')
 x=-2.374;y=-1.069
 streets.revolve(x,y,.032,[(.66,0),(.887,.053),(.924,.113),(.902,.186),(.777,.22)],'215a53',48)
 ribbon(x,y,.231,.823,.028,bronze)
 cyl(x,y,.245,.793,.035,ink,n=38)
 # A separate, enlarged sample on a velvet tray keeps the hole visible.
 perform(3,'large',(x,y,.353),[stay,stay,stay,lift(.086,0,.393,39,1.316)],0,3)
 oldCash(x,y,.354,.738)


def printGlyph(x,y,z,k,ch,c,reverse=True,vertical=False):
 # Relief written as single strokes in a 10x10 grid. The assembled
 # forms are mirrored because a block produces a reversed impression.
 paths={
 '日':'11 19/11 81 89/15 85/19 89',
 '月':'21 25 18 09/21 81 89 69/24 84/26 86',
 '山':'50 58/12 18 88/82 89',
 '川':'21 26 18 09/51 58/81 89',
 '水':'50 59 38/14 34 25 17 08/53 66 98/92 64',
 '火':'51 55 37 19/54 77 99/13 25/92 74',
 '木':'03 93/50 59/43 26 08/53 76 98',
 '土':'23 83/51 58/08 98',
 '大':'13 93/51 54 36 18 09/54 76 98',
 '小':'51 59 48/24 07/74 96',
 '人':'51 34 26 08/44 65 98',
 '手':'81 42 12/14 84/06 96/52 59 48'
 }
 for frag in paths[ch].split('/'):
  pts=[]
  for a in frag.split():
   xx=(int(a[0])-4.5)*k*.077*(1 if not reverse else -1)
   yy=(4.5-int(a[1]))*k*.077
   pts.append((x+xx,y if vertical else y+yy,z+yy if vertical else z))
  path(pts,.037*k,c,8)
  for p in [pts[0],pts[-1]]:ball(*p,.036*k,.036*k,.036*k,c,8,5)
def typeCase():
 poemSet('typeCase',[('钱唇',-2.817,-1.452,.772),('字印',-1.576,.306,1.304),('铁板',1.566,-1.269,.426),('密布',2.347,1.043,.847)],(.331,.947,1),1.057,'study')
 jadeTile('bb7644','533324',4.051,2.477,.274)
 desc['seconds']=1.213
 cue(0,'tray')
 for j in range(26):
  y=(j-12.5)*.18
  w=3.817*(1-abs(y/2.485)**8)**.123
  box(0,y,.009,2*w,.171,.023,['c6824e','c5834d','be7640','c68a56'][j%4])
  for n in range(3):box((n-1)*2.142+.441*cos(j+n),y+.049,.026,1.729,.009,.006,'ae6d43')
 x=1.554;y=-.068
 cue(2,'rack')
 box(x,y,.153,3.406,3.209,.263,'393940',.064)
 box(x,y,.314,3.278,3.079,.093,'696267',.043)
 box(x,y,.368,3.134,2.736,.058,'322f2b',.024)
 for s in [-1,1]:
  for n in range(6):cyl(x+s*1.564,y+.553*(n-2.5),.365,.03,.018,'a79b7c',n=8)
  arc(x+1.641*s,y,.227,.524,.336,.057,'423338',pi/2,0,pi,18)
 perform(2,'glue',(x,y,.389),[lift(b=.003),lift(b=.003),stay,stay])
 box(x,y,.413,3.02,2.444,.056,'89653a',.015)
 for j in range(68):
  u=R.uniform(-1.437,1.437);v=R.uniform(-1.092,1.092)
  ball(x+u,y+v,.439,.05,.033,.018,R.choice(['997c49','735639','ab7f4b']),8,5)
 perform(3,'frame',(x,y,.489),[stay,stay,lift(dz=.332),stay])
 for j in [-1,1]:
  box(x+1.447*j,y,.596,.107,2.276,.357,ink,.041)
  box(x,y+1.106*j,.596,2.97,.117,.357,'324551',.041)
  box(x,y+1.105*j,.773,2.85,.079,.031,'718387')
  for i in [-1,1]:cyl(x+1.445*j,y+1.108*i,.783,.048,.062,gold,n=12)
 # A full tray, one lifted type, and twelve independently set pieces.
 x0=-2.051;y0=.433
 cue(1,'rack')
 box(x0,y0,.132,3.281,2.842,.179,walnut,.054)
 box(x0,y0,.238,3.16,2.677,.087,'57372a',.023)
 for j in range(5):
  box(x0+.773*(j-2),y0,.348,.051,2.741,.222,wood,.008)
 for j in range(4):
  box(x0,y0+.883*(j-1.5),.348,3.132,.046,.222,wood,.008)
 for j,ch in enumerate('日月山川水火木土大小人手'):
  a=j%4-1.5;b=1-j//4
  u=x0+a*.773;v=y0+b*.873
  dx=x+a*.681-u;dy=y+b*.709-v
  up=lift(-.031,-.05,1.213,-.008,1.552)
  perform(1,'type'+str(j),(u,v,.675),[stay,up,stay,lift(dx,dy,.153)])
  box(u,v,.53,.655,.671,.483,['b2613f','bc6848','ba643a'][j%3],.032)
  box(u,v,.772,.636,.648,.054,'e4ad74',.026)
  box(u,v-.318,.538,.231,.048,.048,'8f412b',.016)
  printGlyph(u,v,.829,.666,ch,'3a2926',True)
 perform(3,'imprint',(x0,y0,1.971),[invisible(),invisible(),invisible(),stay])
 box(x0,y0,.534,3.218,2.817,.117,'fff0cf',.039)
 for j,ch in enumerate('日月山川水火木土大小人手'):
  a=1.5-j%4;b=1-j//4
  printGlyph(x0+a*.681,y0+b*.709,.602,.669,ch,'282b24',False)
 for i in [-1,1]:
  box(x0+1.489*i,y0,.601,.022,2.457,.018,red)
  box(x0,y0+i*1.227,.601,2.976,.022,.018,red)
 cue(0,'coinSample')
 oldCash(-2.829,-1.543,.142,.498)
 cue(0,'tools')
 for j in range(2):
  y=-1.401-.437*j
  x=-1.258
  tube((x-.592,y,.169),(x+.534,y,.169),.093,['843424',walnut][j],n=13)
  tube((x+.532,y,.169),(x+.681,y,.169),.102,bronze,n=14)
  tube((x+.671,y,.169),(x+.819,y,.169),.053,deep,.012,n=9)
  tube((x-.464,y,.169),(x-.377,y,.169),.096,gold,n=14)
 x=3.323;y=-1.756
 streets.revolve(x,y,.032,[(.393,0),(.443,.102),(.436,.184),(.348,.272),(.302,.194)],ink,35)
 cyl(x,y,.252,.345,.073,'25222b',n=34)
 ribbon(x,y,.287,.352,.024,'5b6476')
 desc['hint']='点任一字印放大 · 点铁范对比纸上印迹'

def silkRoll(x,y,z,r,h,c):
 streets.revolve(x,y,z,[(r*1.184,0),(r*1.19,h*.075),(r*.662,h*.086),(r*.662,h*.914),(r*1.18,h*.931),(r*1.16,h),(r*.371,h),(r*.371,h*1.077)],'925136',24)
 cyl(x,y,z+h*.5,r,h*.828,c,n=27)
 for j in range(6):
  ribbon(x,y,z+h*(.148+j*.144),r,.015,c if j%2 else 'ffce81')
 cyl(x,y,z+h*1.083,r*.254,.024,'542f25')
def loomSong():
 poemSet('loomSong',[('当户织',-1.953,.357,2.842),('停梭',-.655,-.104,1.754),('问女',1.933,1.678,3.022),('答语',2.134,-.172,1.479)],(-.329,.464,1),1.014,'sun')
 desc['hint']='点梭子听第二句，再点织机复看穿梭'
 jadeTile('be7c4b','753622',4.05,2.276,.402)
 cue(0,'floor')
 for i in range(18):
  y=(i-8.5)*.23;t=abs(y/2.273);d=3.979*(1-t**5)**.2
  box(0,y,.024,2*d,.22,.063,['ca9058','d29a64','ca8855','cb8950'][i%4],.011)
  for j in range(3):
   a=R.uniform(-d,d-.84)
   path([(a+t*.8,y+.077*cos(8*i+j)+.008*sin(5*t+j),.06)for t in np.linspace(0,1,6)],.006,'b47041',5)
 box(-.23,-.083,.075,6.56,3,.054,'873426',.021)
 for s in [-1,1]:
  for j,c in enumerate(['e79a57','d46944','ffd697','216669']):
   box(-.23,-.083+s*(1.442-j*.061),.11,6.556,.057,.033,c,.009)
   box(-.23+s*(3.20-j*.059),-.083,.11,.052,2.806,.033,c,.01)
  for i in range(25):
   x=-3.07+i*.237
   box(x,-.083+s*1.132,.108,.137,.137,.014,'e4a767',0,.785)
   box(x,-.083+s*1.132,.121,.087,.087,.016,'a83c22',0,.785)
 # Lacquered wood frame, tenons, treadles and solid through-rollers
 f='81402c';edge='c48146';metal='cf8736'
 cue(0,'loom')
 for s in [-1,1]:
  y=s*1.034
  box(-1.122,y,.232,4.352,.187,.222,f,.045)
  box(-1.121,y-.099,.26,4.168,.021,.027,gold,.01)
  for x,h in [(-2.948,1.61),(-1.531,2.784),(.695,1.57)]:
   box(x,y,h/2+.229,.193,.234,h,edge,.024)
   box(x,y,h+.19,.247,.268,.091,f,.018)
   for z in (.301,h+.118):
    tube((x,y-.126,z),(x,y-.161,z),.053,'784032',n=10)
    tube((x,y-.158,z),(x,y-.185,z),.032,gold,n=10)
  beam((-2.883,y,.32),(-1.58,y,1.18),.116,.162,f)
  beam((-1.495,y,.998),(.626,y,.314),.116,.162,f)
  box(-1.531,y,2.833,1.304,.152,.171,f,.015)
  for x in [-1.888,-1.164]:box(x,y,2.905,.141,.169,.223,'be7332',.018)
 for x in [-1.888,-1.164]:
  tube((x,-1.287,2.83),(x,1.285,2.83),.073,'d7944f',n=14)
  for s in [-1,1]:
   tube((x,s*.793,2.79),(x,s*.793,1.931),.018,'a77337')
   for h in [1.181,2.137]:
    box(x,0,h,.094,1.806,.097,f,.021)
   for i in range(15):
    v=(i-7)*.108+s*.027
    tube((x,v,1.194),(x,v,2.135),.008,'f6d190',n=5)
 for x in [-2.917,.708]:
  tube((x,-1.286,1.443),(x,1.276,1.443),.131,f,n=26)
  tube((x,-.797,1.443),(x,.792,1.443),.247,'e5ab63' if x<0 else 'af3623',n=29)
  for s in [-1,1]:
   for r,lo,hi,c in [(.246,.776,.875,edge),(.164,1.122,1.251,metal),(.076,1.25,1.321,'673525')]:
    tube((x,s*lo,1.443),(x,s*hi,1.443),r,c,n=19)
   for u in range(12):
    a=u*pi/6
    tube((x+.217*cos(a),s*.818,1.443+.217*sin(a)),(x+.293*cos(a),s*.818,1.443+.293*sin(a)),.025,f,n=7)
 for s in [-1,1]:
  beam((-1.98,.388*s,.269),(.623,.388*s,.357),.077,.191,'db9657')
  tube((-1.888,.395*s,1.173),(-1.92,.395*s,.271),.017,'eeb65b')
 cue(0,'brocade')
 # Two warp sheets part around the path of the shuttle. The advancing cloth has an inlaid lozenge border.
 for j in range(54):
  v=(j-26.5)*.0273;h=(1 if j%2 else -1)
  path([(-2.915,v,1.683),(-1.515,v,1.677+h*.266),(-.433,v,1.675+h*.157),(.102,v,1.683)],.009,['fddb89','f4ad62','f5e999','ffdfad','ffbe79'][j%5],5)
 box(.413,0,1.665,.662,1.504,.039,'aa3026',.016)
 for j in range(9):
  box(.328,(j-4)*.156,1.693,.134,.134,.019,'ffcb73',.003,.785)
 for x in [.117,.515,.569,.717]:box(x,0,1.691,.022,1.462,.021,'f9b960')
 perform(1,'shuttle',(-.654,0,1.664),[stay,lift(0,-.76),lift(0,-.76),lift(0,-.76)],drift=[4.72,0,.731,0,0,0],pin=1)
 for s in [-1,1]:
  pts=[(-.645+s*.108*(1-t**4),t*.484,1.663+.057*t**6)for t in np.linspace(-1,1,12)]
  pourCurve(pts,[.034 if i not in (0,11) else .019 for i in range(12)],'642924',8,2)
 tube((-.646,-.438,1.666),(-.646,.442,1.666),.026,gold,n=8)
 tube((-.646,-.267,1.666),(-.646,.267,1.666),.083,'ec4026',n=13)
 cue(2,'silk')
 for x,y,k,c in [(3.263,-.431,.963,'d93d29'),(2.963,-1.011,.715,'0a8281'),(3.4,-1.183,.662,'ef9d3a')]:silkRoll(x,y,.073,.236*k,.742*k,c)
 pourCurve([(2.942,-1.021,.658),(2.67,-1.121,.21),(2.072,-1.619,.112),(.63,-1.561,.107),(.707,-1.188,1.441)],[.013]*5,'128886')
 # Textile screen and dusk lantern. The question is addressed from the doorway.
 for x in [1.541,3.124]:
  box(x,1.668,1.602,.139,.162,3.11,f,.022)
  box(x,1.668,.169,.253,.293,.225,'5a3430',.017)
 for z in [.496,.964,2.917,3.026]:
  box(2.331,1.668,z,1.698,.172,.092,f,.011)
 for j in range(7):
  box(1.706+j*.21,1.66,1.948,.032,.102,1.918,f,.007)
  for k in range(3):box(1.706+j*.21,1.655,1.329+k*.612,.172,.049,.172,edge,0,.0)
 for z in [1.327,1.932,2.542]:box(2.331,1.625,z,1.568,.059,.024,f)
 accent(2,'lamp',(3.018,1.535,2.987),1,14,0,.0,1,[2,0,0,0,3.3])
 tube((3.018,1.487,3.009),(3.018,1.429,2.658),.021,metal)
 softLamp(3.018,1.423,2.339,1.269)
 cue(3,'dress')
 # Seated figure. Wide crossing sleeves stop at the beam, knotted belt and pleated skirt.
 x0=1.831;y0=.097;turn=-.879
 def p(x,y,z):return (x0+x*cos(turn)-y*sin(turn),y0+x*sin(turn)+y*cos(turn),z)
 for j in range(3):box(1.784,.095,.205+j*.195,1.349-j*.077,1.16-.081*j,.207,['84412f','d18b53','325f6c'][j],.081)
 rows=[]
 for z,a,b,m in [(.137,.474,.394,-.709),(.242,.556,.431,-.682),(.504,.584,.419,-.581),(.861,.564,.503,-.37),(1.079,.527,.693,-.26),(1.338,.362,.291,0),(1.477,.316,.242,.0)]:
  row=[]
  for j in range(52):
   t=tau*j/52;k=1+.047*cos(11*t)
   row.append(p(k*a*cos(t),m+k*b*sin(t),z))
  rows.append(row)
 ringmesh(rows,'ab3828',True)
 for i in range(4):path(rows[i]+rows[i][:1],.014,'edbc7a' if i%2 else 'f28d54',5)
 ball(*p(0,.013,1.701),.412,.35,.564,'518989',22,12,False,turn)
 for i in [-1,1]:
  pourCurve([p(i*.312,.033,1.909),p(i*.468,-.222,1.619),p(i*.387,-.717,1.681)],[.206,.248,.313],'5b9790',14)
  tube(p(i*.391,-.679,1.668),p(i*.377,-.743,1.686),.312,linen,.305,19)
  tube(p(i*.387,-.703,1.68),p(i*.376,-.731,1.685),.316,'c65236',.314,18)
  ball(*p(i*.352,-.901,1.706),.127,.179,.106,'f3bc87',14,8,False,turn)
  pourCurve([p(i*.193,-.092,2.155),p(i*.135,-.291,1.961),p(-i*.202,-.285,1.65)],[.061,.064,.057],linen)
  pourCurve([p(i*.18,-.118,2.155),p(i*.122,-.32,1.956),p(-i*.21,-.314,1.648)],[.023,.029,.023],'8c352a')
 cyl(*p(0,0,1.429),.404,.184,'733627',.392,28)
 ribbon(*p(0,0,1.439),.414,.024,gold)
 cyl(*p(0,0,2.118),.159,.336,'e9a872')
 perform(3,'head',p(0,0,2.221),[stay,lift(0,.01,-.016,-11),lift(0,.02,.043,11),lift(0,0,.0,3)],axis=1,drift=[2,0,0,.018,2.02,1])
 ball(*p(0,-.04,2.539),.419,.396,.496,'f5c18e',34,20,False,turn)
 ball(*p(0,.107,2.695),.473,.449,.463,'2b2222',28,17,False,turn)
 for s in [-1,1]:
  ball(*p(s*.379,-.125,2.545),.067,.102,.123,'edad77',14,9,False,turn)
  ball(*p(s*.389,-.174,2.451),.039,.041,.043,'ffd486',10,7)
  arcPts=[p(s*(.078+.186*t),-.432+.082*t*t,2.573-.044*sin(2.78*t))for t in np.linspace(.0,1,8)]
  path(arcPts,.018,'42221d')
  path([(x,y,z+.057)for x,y,z in arcPts],.012,'613528')
  pourCurve([p(s*.034,-.326,3.012),p(s*.294,-.264,2.885),p(s*.399,-.19,2.559)],[.12,.124,.043],'33282c',12)
  ball(*p(s*.213,-.376,2.42),.068,.035,.034,'ec9674',10,6,False,turn)
 path([p(t,-.412,2.36+.011*(t/.061)**2)for t in np.linspace(-.061,.061,6)],.014,red)
 spiralBun(*p(0,.122,3.146),2.452,turn)
 for i in range(4):ornament(*p(.314,-.104,2.913+.059*i),.48,True)
def thatch(x,y,z,k=1,kind=0):
 # A wattle cottage. Ridge, thatch bundles, eave boards and shutters are separate details.
 def p(u,v,w):return (x+k*u,y+k*v,z+k*w)
 coat=['ffe7b3','f9dfab','ebc785'][kind]
 box(*p(0,0,.493),k*1.818,k*1.166,k*.983,coat,.028*k)
 box(*p(0,0,.086),1.907*k,1.25*k,.176*k,'987057',.041*k)
 box(*p(-.253,-.609,.469),.574*k,.074*k,.939*k,'422927',.017*k)
 box(*p(.447,-.597,.565),.529*k,.041*k,.479*k,'ef9743' if kind==1 else '50372a')
 for i in range(5):box(*p(.221+.116*i,-.637,.566),.027*k,.052*k,.456*k,'885131')
 for a in [-1,1]:
  for h in [.321,.794]:box(*p(.446,-.637,h),.568*k,.054*k,.054*k,'a36439')
  for j in [-1,1]:
   box(*p(j*.828,.514*a,.518),k*.089,k*.087,k*1.081,'854025',k*.012)
   if a<0:cyl(*p(j*.853,-.792,.496),k*.041,k*1.072,'824623',n=10)
  box(*p(-.252+a*.329,-.654,.478),k*.074,k*.076,k*.943,'7c4429')
  for j in range(2):
   box(*p(-.252,-.751-.128*j,.127-.066*j),k*(1+.278*j),k*(.512+j*.107),k*.117,'c2814c',.018*k)
  for x0 in [-1,1]:
   geo([p(x0*.89,0,1.533),p(x0*.89,.584*a,.971),p(x0*.89,0,.969)],[(0,1,2),(2,1,0)],coat)
  def q(t,s):return p((1.151-.143*s)*t,a*(1-s)*.921,.994+.674*s+.065*t*t-.124*sin(s*pi))
  flowShape(q,24,6,'c0853e','724222',False)
  colors=['ddb15c','b67436','dd9e42','bb823f','ebbb6b']
  for j in range(40):
   t=j/20-.984;d=.023+.033*R.random()
   for m in [.0,.413]:
    pts=[q(t,u) for u in np.linspace(m-d,m+.578,5)]
    path([(a,b,h+k*.03)for a,b,h in pts],k*(.024+.011*R.random()),R.choice(colors),5)
  for j in range(5):
   path([(u,v,h+.049*k)for u,v,h in [q((j-2)*.447,t)for t in np.linspace(0,.99,6)]],.031*k,'8e5a2a',6)
 tube(p(-1.11,0,1.657),p(1.11,0,1.657),.073*k,'89562e')
def frameFence(a,b,count,k=1):
 d=Vector(b)-Vector(a);u=Vector(a)
 for i in range(count+1):
  p=u+d*(i/count)
  h=.636*k*(1+.096*cos(i*7.1));v=p+Vector((.029*k*cos(i*.93),.044*k*sin(i*1.87),h))
  tube(p,v,.042*k,'ac7036',.039*k,8)
  ball(*v,.051*k,.051*k,.034*k,'f8d890',7,4)
  for z in [.394,.716]:
   cyl(*(p+(v-p)*z),.051*k,.048*k,'774224',n=8)
 for h in [.414,.212]:
  up=Vector((0,-.052*k,k*h))
  tube(Vector(a)+up,Vector(b)+up,.033*k,'e5b468',n=8)
 for i in range(0,count-1,3):
  p=u+d*(i/count)
  w=u+d*(min(i+3,count)/count)
  for j in [-1,1]:tube(p+Vector((0,-.042*k,(.311+.211*j)*k)),w+Vector((0,-.042*k,(.311-.211*j)*k)),.025*k,'bf864e',n=6)
def chrysanthemum(x,y,z,k,w=1):
 a=R.random()*6.28
 def p(u,v,h):return x+k*u,y+k*v,z+k*h
 pts=[p(0,0,0),p(-.113,.03,.263),p(-.069,.008,.442),p(.063,-.008,.696)]
 pourCurve(pts,[k*.029,k*.028,k*.022,k*.014],'477742',6,2)
 for j in range(5):
  q=a+j*2.41;m=-.07+.066*cos(q);h=.075+j*.103
  leafShape(p(m,.028,h),p(m+.267*cos(q),.267*sin(q),h+.152),.097*k,['4d863b','70ab41','73963b'][j%3],q+1.57)
 colors=(['d6701e','f89b22','ffcc38','ffdf6b'] if w else ['e7b98c','ffe4ae','fff1d8','ffedc9'])
 # Concave, individually curved rays. The flower leans towards the reader.
 for j,(ct,r) in enumerate(((13,.227),(10,.166),(7,.096))):
  for l in range(ct):
   t=a+tau*l/ct+.662*j
   def pet(u,v):
    th=t+(.165+j*.042)*(v*2-1)*(.38+.63*sin(pi*u))
    q=r*(.107+.893*u);b=sin(th)*q
    return p(.063+cos(th)*q,-.009+.727*b-.021*j,.696+.624*b+.039*j+.044*sin(4.91*u+.247*j)+.046*(v-.5)**2)
   flowShape(pet,4,2,colors[j+1],colors[j])
 ball(*p(.063,-.049,.765),.064*k,.054*k,.069*k,'ec8420',10,6)
def eastFence():
 poemSet('eastFence',[('结庐',-2.291,.425,1.827),('心远',-.332,-.767,.882),('东篱',2.259,-1.256,1.055),('归鸟',.387,1.166,3.628)],(.167,.42,1),1.016,'sun')
 jadeTile('8ea565','3e5746',4.198,2.615,.589)
 cue(0,'hut')
 bed(-2.017,.084,1.947,1.616,.356,2);thatch(-2.112,.397,.349,1.076)
 for x,y,k in [(-3.143,.859,1.167),(-3.397,.233,.947),(-1.261,.935,1.383)]:bamboo(x,y,.288,k,'588143',4)
 for j in range(6):
  stone(-2.427-.238*sin(j),-.712-.26*j,.054,.686)
 cue(1,'garden')
 bed(1.254,-.102,2.521,1.928,.316,0)
 bed(-.469,-.513,1.23,1.225,.335,0)
 for j in range(51):
  a=R.uniform(0,6.283);x=.304+3.113*cos(a);y=.153+1.968*sin(a)
  if j%4==0:stone(x,y,.032,R.uniform(.55,1.37))
  elif j%2:rush(x,y,0,.697)
  else:ball(x,y,.054,.186,.128,.075,R.choice(['c9994d','98ab4f','a2ab45']),8,5)
 perform(1,'student',(-.544,-.328,.359),[stay,lift(0,0,0,-16),lift(.235,-.054,0,21),lift(.191,0,0,47)],axis=2,pin=1)
 scholar(-.547,-.327,.361,1.177,'47635f',.72,0)
 # Mountain is revealed as the gaze moves up past the chrysanthemums.
 perform(2,'hills',(1.994,1.824,.037),[lift(b=.81),lift(b=.854),stay,stay])
 for x,y,r,h,j in [(.131,1.736,1.271,2.396,4),(1.136,1.817,1.329,3.485,0),(1.989,1.678,1.187,3.049,4),(2.915,1.348,.993,2.554,0),(3.337,.911,.753,1.725,4)]:
  rockspire(x,y,0,r,h,j)
 perform(3,'dusk',(-1.189,1.461,3.014),[stay,stay,lift(0,0,-.136),lift(-.262,.033,-.482)])
 sun(-1.193,1.684,3.18,.474,'f48739')
 accent(3,'birds',(.347,.609,3.019),2,-9,0,.347,1.124,[.72,.306,.051,.047,1.7],3)
 for j in range(6):heron(-.309+j*.366,1.15+j*.087,3.159+.153*sin(j),.528+.055*sin(j*4),'513829')
 cue(2,'bamboo')
 frameFence((.319,-.954,.307),(2.887,-.623,.246),11,1.278)
 frameFence((2.887,-.623,.247),(3.26,.779,.153),6,1.286)
 for j in range(23):
  x=.278+.104*j;y=-1.089-.289*sin(3.84*j)
  if j%2==0:rush(x,y,.244,.77)
 accent(2,'bloom',(1.097,-.831,.334),2,-4,-.112,.02,1.143,[1.32,.019,0,.007,.923,2],2)
 for i in range(14):
  x=.247+.185*i;y=-1.27+.184*sin(i*6.68)+.183*sin(i*1.045)
  chrysanthemum(x,y,.252,.623+.59*(.5+.5*cos(1.356*i)),i%4)
 cue(3,'mist')
 haze(1.916,1.031,1.962,.825,'fff5db')
 shade(-2.082,.299,.369,3.337,2.185)

def flyingGoose(x,y,z,k=1,s=1,c='373334'):
 def p(a,b,h):return x+k*s*a,y+k*b,z+k*h
 # tapered neck, dark bill, fanned rudder feathers
 pourCurve([p(-.281,0,0),p(-.074,0,.027),p(.082,0,.025),p(.242,0,.056),p(.393,.027,.047)],[k*v for v in [.023,.074,.065,.025,.018]],c,9,4)
 ball(*p(.389,.024,.045),k*.049,k*.038,k*.04,c)
 tube(p(.419,.024,.041),p(.488,.026,.029),.023*k,'ea8a39',.011*k,6)
 for j in [-1,1]:
  for m in range(5):
   def wing(v):return p(-.204+.078*m-.121*v**2,j*(.028+(.447+.042*m)*v),.037+.263*sin(v*2.345)+.058*v*sin(m*.83))
   pourCurve([wing(t)for t in (0,.371,.671,1)],[k*r for r in [.031,.058,.045,.002]],['332c28','4e412f','68513a','4c372a','4b413d'][m],7,3)
def northHill():
 poemSet('northHill',[('行舟',-.632,-.984,.54),('帆悬',-.05,-.823,2.358),('海日',1.512,1.582,2.423),('归雁',-1.262,1.534,3.586)],(.166,.406,1),1.042,'jade')
 desc['seconds']=1.239
 jadeTile('3baca7','1a515b',4.4,2.607,.56)
 waves(132,'teal')
 cue(0,'banks')
 for s in [-1,1]:
  for j in range(5):
   x=s*(1.789+.47*j);y=2.056-.359*j
   rockspire(x,y,0,.764+.074*cos(j),(.616+.224*sin(j*.916)+.222*cos(j*1.058))*(3.491 if s<0 else 1.837),0 if j%2 else 4)
  shore=s*3.332
  bed(shore,.737,1,1.39,.227,0)
  shoal(shore-.695,-.207,1.393,.113,8)
  for j in range(5):blossom(shore-.44+.191*j,-.125+.214*sin(2*j),.25,.47+.087*j,2 if j%3 else 0,6)
  if s<0:roofs(-3.411,-.265,.247,.551)
  else:willow(3.472,-.506,.256,.621)
 haze(-2.647,.815,1.923,.76,'f7f3c2')
 perform(2,'dawn',(1.482,1.72,2.509),[lift(0,0,-.732,0,.739),lift(0,0,-.369,0,.797),stay,lift(.049,0,.211)],pin=2)
 sun(1.531,1.58,2.375,.653,'f78c34')
 haze(1.966,1.354,1.964,.712,'ffecb5')
 # Split glints stretch out below the source into the river.
 perform(2,'gilding',(1.313,.89,.028),[lift(0,0,0,0,.521),lift(0,0,0,0,.661),stay,stay],drift=[1.56,.048,.007,0,.21])
 for j in range(34):
  q=j/33;x=1.389-.336*q+.204*sin(3.81*j)
  y=1.838-q*3.78
  u=.062+.542*(.143+.833*sin(j*1.287)**2)*(1-.417*q)
  def flash(t,v):return x+u*(2*t-1),y+.016*sin(5*t+j)+(.076*v-.038)*sin(pi*t),.022
  flowShape(flash,6,1,['ffe492','f5b368','ec9958','f9daa3'][j%4])
 perform(3,'messengers',(-.931,1.746,3.338),[lift(-.596,-.329,0,0,.662),lift(-.361,0,.252,0,.767),lift(0,0,.207,0,.841),lift(.138,-.213,0,0,1.214)],pin=3,drift=[.89,-.135,.014,.048,2.04])
 for j in range(5):
  flyingGoose(-1.967+.492*j,1.612-.106*abs(j-2),3.711-.169*abs(j-2),.561+.055*sin(1.7*j))
 # A chine-built river vessel, capstan, lashed spars, mast and cabin.
 xc=-.637;yc=-.94
 def p(u,v,h):return xc+u,yc+v,h
 def row(w,d,h,b):return [p(w*cos(t),d*sin(t)*(.997+.17*cos(t)),h+b*cos(t)**6) for t in np.arange(48)*tau/48]
 travel=[stay,lift(.386,.013,0),lift(.568,0,0,1.611),lift(.959,.003,0,1.742)]
 base=p(.23,0,.3)
 for line,tag in [(0,'barque'),(1,'sail')]:
  perform(line,tag,base,travel,pin=line,drift=[1.58,.039,0,.018,.484])
  if not line:
   rows=[row(1.209,.207,-.041,.00),row(1.583,.386,.137,.05),row(1.769,.475,.278,.117),row(1.929,.515,.369,.242),row(1.945,.52,.428,.248)]
   for j in range(4):
    ringmesh(rows[j:j+2],['502d29','814129','bb6435','7a351d'][j],True)
    path(rows[j+1]+rows[j+1][:1],[.008,.011,.023,.027][j],['7e442f','edbc79','542e1d','fdc267'][j],6)
   geo(rows[-1],[tuple(range(48))],'d38c4a')
   for j in range(18):
    u=(j-8.5)*.17
    d=.516*sqrt(max(.032,1-(u/1.94)**2))*(.963+.174*u/1.8)
    box(*p(u,0,.427+.248*(u/1.942)**6),.165,d*1.859,.054,['c17f41','dea561','d0914e'][j%3])
   box(*p(-.848,0,.725),.793,.702,.48,'864d2f',.035)
   for s in [-1,1]:
    for j in range(3):
     box(*p(-1.112+.249*j,s*.355,.766),.177,.061,.224,'6b3822',.011)
     box(*p(-1.112+.249*j,s*.39,.766),.146,.042,.176,'efbb6d',.011)
    for j in range(4):box(*p(-1.209+j*.239,s*.391,.72),.021,.047,.484,'4b3526',.01)
   for j in range(18):
    q=(j/17-.5)*pi
    box(*p(-.842,.436*sin(q),.89+.244*cos(q)),.992,.079,.047,['254c57','345862','376265'][j%3],.012)
   for u in [-1.274,-.443]:
    path([p(u,.446*sin(q),.912+.248*cos(q))for q in np.linspace(-pi*.5,pi*.5,20)],.031,'f0b04e',6)
   scholar(*p(1.0,-.024,.479),.613,'32635e',.609,1)
   tube(p(.934,-.123,.903),p(1.616,-.824,.047),.021,'6c3a2a')
   for j in range(3):waterline(xc,yc,1.694+j*.226,.531+.137*j,'ddfff2',-.965*pi,-.043*pi)
  else:
   tube(p(.103,0,.439),p(.103,0,3.942),.068,'914f2a',.038,13)
   ball(*p(.103,0,3.946),.067,.067,.071,gold)
   for s in [-1,1]:
    tube(p(.103,-.017,3.592),p(1.721*s,0,.576),.013,'805e36',n=6)
   # Sail is a cambered linen membrane with individually curved battens.
   def q(a,t):return p(-.852+.274*t+a*(1.653-.381*t),-.073-.435*sin(pi*a)+.112*(a-.535)+.038*cos(t*12*pi),1.249+2.116*t+a*.297-(.197-.13*t)*sin(pi*a))
   for b in range(6):
    flowShape(lambda u,v:q(u,(v+b)/6),24,7,['eab960','fcd58c','ffdfa1','f9d68d','fff0c1','ffdf95'][b],'d7a865')
   for b in range(7):
    path([q(u,b/6)for u in np.linspace(-.036,1.036,20)],.024 if b in [0,6] else .014,'895123',6)
   for u in [0,.041,.957,1]:path([q(u,t)for t in np.linspace(0,1,28)],.016,'a6552d',6)
   for j in range(2):
    def pennon(t,v):return p(.122-.744*t,.071*sin(6*t),3.872-.147*v+.057*sin(t*6.21)-j*.037)
    flowShape(pennon,13,1,'c45921','c9532a')

def nightBird(x,y,z,k=1,magpie=False):
 # Two silhouettes. Perched head, visible coverts, cream breast and long tail.
 def p(a,b,h):return x+a*k,y+b*k,z+h*k
 top,wing,belly,chin,eye,rim,legs=(['192e48','214575','fbf3db','233049','151416','afcdcc','182e40']if magpie else['71614a','6b6257','fcf3da','a29075','211807','f9be22','ae703a'])
 for s in [-1,1]:
  tube(p(-.02,s*.07,.195),p(-.052,s*.071,0),.023*k,legs,n=7)
  for j in range(2):
   tube(p(-.055,s*.071,.016),p(.083,.069*s+.054*j,.013),.012*k,legs,n=6)
 for j in range(5):
  v=.029*(j-2)
  u=-.929 if magpie else -.709
  pourCurve([p(-.131,0,.305),p(-.381,v,.222),p(u+.066*abs(j-2),v*1.5,.142)],[.042*k,.051*k,.027*k],['19406d','186b84','294768'][j%3]if magpie else wing,8,2)
 ball(*p(-.021,0,.313),.306*k,.176*k,.23*k,top,19,12)
 ball(*p(.068,-.011,.261),.233*k,.183*k,.169*k,belly,19,12)
 ball(*p(.135,0,.51),.182*k,.172*k,.176*k,chin,18,11)
 for s in [-1,1]:
  for j in range(5):
   u=.018-j*.027;v=s*(.143+j*.009)
   pourCurve([p(u+.031,v,.363),p(u-.115,v*1.073,.389-j*.023),p(-.372+.022*j,.102*s,.321-.025*j)],[.032*k,.057*k,.016*k],(['16495a','1f749a','26486d','1a3856','255089'] if magpie else ['a38559','786048','766149','504a3c','403633'])[j],8,3)
  if not magpie:
   for j in range(3):path([p(.267-.024*j-.018*cos(t),s*.145*sin(t),.37-.05*j+.03*cos(t))for t in np.linspace(0,1.53,8)],k*.008,'805e45',6)
  ball(*p(.19,.141*s,.547),.049*k,.033*k,.049*k,rim)
  ball(*p(.193,.161*s,.545),.033*k,.022*k,.033*k,eye)
  ball(*p(.202,.183*s,.556),.012*k,.007*k,.012*k,'fff9c9')
 tube(p(.263,0,.475),p(.449,0,.47),.052*k,'472d17'if not magpie else ink,.002*k,10)
 tube(p(.261,0,.444),p(.412,0,.391),.026*k,'c38638'if not magpie else ink,.002*k,10)
def glimmer(x,y,k,c='f6f0bd',n=18):
 for j in range(n):
  u=x+k*(.181*sin(j*4.65)+.041*cos(j*2))
  v=y-k*j*.091
  w=k*(.24+.176*sin(6.813*j)+.164*(1-j/n))
  flowShape(lambda t,s:(u+w*(2*t-1),v+.018*cos(t*pi)+s*k*.064*sin(pi*t),.022),6,1,c if j%3 else '99d4cf')
def moonLetter():
 poemSet('moonLetter',[('子规',-2.125,-1.117,2.477),('五溪',-.469,.636,.122),('寄月',.23,1.69,3.226),('随君',.864,-1.254,.554)],(-.202,.432,1),1.031,'night')
 desc['fall']=['seed',26]
 jadeTile('2b7083','193847',4.212,2.671,.466)
 waves(119,'night')
 cue(1,'creeks')
 for j in range(5):
  side=(-1)**j
  x=2.007+.382*j;y=1.532-.476*j
  rockspire(x,y,.014,.931,3.54-j*.439,1 if j%2 else 2)
  for l in range(3):stone(x-.383-.206*l,y-.223,.016,.859,2)
 for j in range(4):
  x=-1.486+j*.86;y=1.902-.147*sin(j*2.277)
  rockspire(x,y,0,.867,1.443-.643*abs(cos(j*.961)),4 if j%2 else 1)
 for j in range(3):
  x=-.974+j*.631
  path([(x+u*.495+.184*sin(u*8+j),1.342-2.368*u,.02)for u in np.linspace(0,1,29)],.021,'91cece',6)
 cue(1,'pool')
 for j in range(5):
  u=-1.569+.392*j;v=.71+.189*sin(j*2.1)
  stone(u,v,.041,.556,2);waterline(u,v,.416,.178)
 cue(0,'willows')
 bed(-2.814,-.269,1.299,1.64,.278,3)
 willow(-2.827,-.112,.263,1.639)
 pourCurve([(-2.994,-.094,1.478),(-2.717,-.808,1.912),(-2.132,-1.112,2.072),(-1.39,-1.112,2.221)],[.119,.071,.042,.013],'6d462c')
 for j in range(14):
  u=-2.553+j*.079;v=-1.044-.132*sin(1.714*j);h=1.98+.014*j
  if j%2:
   for a in range(3):ball(u+.045*a,v-.027*a,h+.00,.019,.033,.043,'fffdde',7,4)
  else:leafShape((u,v,h),(u+.173,v-.1,h-.273),.044,'9da955',.679)
 accent(0,'bird',(-2.147,-1.102,2.106),1,-9,0,.02,1.036,[3.631,.0,0,.003,2.218,0])
 nightBird(-2.104,-1.112,2.073,.973)
 for i in range(4):rush(-3.429+.387*i,-1.371,.182,.764)
 cue(2,'poet')
 scholar(-2.091,-1.126,.271,.978,'b36b3f',1.21,0)
 # Twin copper reliefs show the arc of the same moon and its reflection.
 trace=[lift(-.943,.0,-.964,0,.769),lift(-.687,0,-.691,0,.857),stay,lift(1.018,-.094,.196)]
 perform(2,'moon',(.279,1.597,3.084),trace,pin=2,drift=[.84,.065,.016,.019,1.3])
 sun(.29,1.59,3.033,.679,'eee6b2',True)
 scrollCloud(.973,1.338,2.591,.711,'c4e4ee')
 perform(2,'glints',(.36,.792,.017),[lift(f[0],0,0,0,f[4])for f in trace],drift=[1.402,.029,.048,0,1.5])
 glimmer(.318,.839,.852)
 perform(3,'traveller',(.519,-1.314,.403),[lift(-.217,.06,0,-6),lift(.249,.048,0,-2),lift(.684,.024,0,3),lift(1.311,.144,0,1)],pin=3,drift=[1.318,.079,.027,.018,.937])
 boat(.495,-1.322,1.06)
 for j in range(2):waterline(.498,-1.322,1.671+j*.357,.605+j*.134,'adede3')
 cue(3,'road')
 bed(2.767,-.06,.621,.614,.232,3)
 pine(2.846,-.141,.224,.819)
 for j in range(4):duckweed(3.204+.132*j,-1.053-.47*sin(j*2.36),.609)
def drum(x,y,z,k=1):
 def p(u,v,h):return x+k*u,y+k*v,z+k*h
 for s in [-1,1]:
  tube(p(s*.293,0,0),p(s*.165,0,.459),.051*k,'923724',n=9)
  tube(p(0,s*.213,0),p(0,s*.108,.54),.046*k,'923324',n=8)
 for d,r,c in [(.298,.351,'b53121'),(.271,.389,'9d291b'),(.169,.42,'c23c2b'),(.123,.449,'982b22')]:
  tube(p(0,-d,.613),p(0,d,.613),r*k,c,n=21)
 disc(*p(0,-.302,.613),.311*k,.039*k,'ffcc81',28)
 arc(*p(0,-.334,.613),.323*k,.323*k,.017*k,gold)
 for j in range(14):
  a=tau*j/14
  ball(*p(.363*cos(a),-.282,.613+.362*sin(a)),.019*k,.026*k,.025*k,'f8bf63',8,4)
def springVillage():
 poemSet('springVillage',[('留客',1.895,-1.141,1.039),('又一村',-2.579,.284,1.404),('箫鼓',-.946,-1.325,.967),('乘月',1.309,1.356,3.135)],(.181,.483,1),1.023,'peach')
 desc['palettes']=['peach','peach','sun','night']
 desc['seconds']=1.31
 jadeTile('4faeae','37585a',4.258,2.591,.48)
 waves(71)
 cue(1,'valley')
 for j,(x,y,r,h) in enumerate([(-3.073,1.371,1.029,2.636),(-2.196,1.742,1.164,3.167),(-1.132,1.624,1.153,2.478),(.014,1.782,1.169,3.046),(.343,1.511,.74,2.441),(3.031,1.218,.871,1.776)]):rockspire(x,y,.014,r,h,4 if j%2 else 0)
 haze(-1.571,1.087,2.148,.759,'fff9df')
 bed(-2.166,-.417,1.911,1.755,.343,4)
 bed(2.141,-.056,1.988,2.156,.362,0)
 # The foreground bend occludes the hamlet until the second observation.
 perform(1,'turn',(-2.798,-.121,.338),[stay,lift(-.566,.213,0,3,.547),lift(-.507,.274,0,0,.489),lift(-.634,.199,0,0,.432)])
 rockspire(-2.541,-.316,.218,1.07,1.891,0)
 willow(-2.071,-.527,.304,.981)
 for j in range(3):blossom(-3.441+.318*j,-.471-.388*j,.29,.682+.217*j,0,8)
 cue(1,'village')
 roofs(-2.522,.458,.325,.85)
 roofs(-1.516,.518,.342,.64)
 frameFence((-3.433,-1.083,.247),(-1.935,-1.206,.322),6,.81)
 blossom(-1.051,.418,.356,.964,0)
 for i in range(8):
  box(-1.184-.339*sin(i*.847),-.531+.124*i,.364,.42,.15,.041,'cfa46d',.012,-.279*cos(i*.847))
 archedBridge(-.092,-.574,.364,.751,'b5472e')
 cue(0,'country')
 thatch(2.132,.58,.366,.903,1)
 blossom(2.956,.338,.34,1.612,0)
 bamboo(2.981,-.558,.314,.782,'52793b',5)
 lampPost(1.201,.158,.34,.669)
 for j in range(12):
  u=1.186+.921*(j/11);v=-.563+.922*sin(j*.136)
  box(u,v,.367,.254,.175,.031,'dcc38d',.006,-.413)
 for l in range(3):rush(2.404+.268*l,-1.097+.167*l,.273,.617)
 box(1.907,-1.133,.751,1.108,.713,.125,'b76837',.033)
 for a in [-1,1]:
  for s in [-1,1]:box(1.907+a*.413,-1.133+s*.259,.512,.087,.078,.361,'6c3323',.015)
 scholar(2.653,-1.019,.327,.661,'ae5432',-1.076,1)
 scholar(1.226,-1.08,.336,.692,'307374',1.184)
 for i in range(2):
  x=1.724+.294*i
  streets.revolve(x,-1.24,.819,[(.058,0),(.14,.081),(.14,.107),(.114,.089)],'fbf4d4',16)
  for j in range(9):
   a=j*2.412
   ball(x+.071*cos(a),-1.236+.086*sin(a),.921,.043,.032,.037,['d78334','94422c','74943d'][j%3],8,5)
 accent(0,'wine',(2.097,-1.052,.848),1,9,0,.113,1.078, [2.583,0,0,0,3.6,0],0)
 streets.revolve(2.1,-1.042,.833,[(.059,0),(.119,.065),(.131,.204),(.072,.244),(.049,.308),(.065,.339)],'e8cc9d',22)
 ribbon(2.1,-1.042,1.121,.051,.012,red)
 cyl(2.1,-1.042,1.183,.052,.038,walnut)
 cue(2,'fest')
 drum(-1.179,-1.356,.328,.771)
 scholar(-1.694,-1.407,.297,.633,'c65525',.733,1)
 scholar(-2.167,-1.641,.252,.527,'2a696e',.684,0)
 tube((-2.162,-1.808,.569),(-1.941,-1.671,.742),.015,'fbcc79')
 perform(2,'mallet',(-1.524,-1.621,.843),[stay,stay,lift(a=11),stay],axis=1,drift=[10,0,-.03,.053,18,2])
 tube((-1.55,-1.618,.783),(-1.121,-1.689,.907),.026,'b96425')
 ball(-1.121,-1.689,.907,.066,.063,.064,'bc3927')
 perform(3,'luna',(1.549,1.497,2.747),[lift(b=.321),lift(b=.363),lift(b=.442),lift(-.087,0,.259)],pin=3)
 sun(1.568,1.572,2.874,.615,moon=True)
 perform(3,'visiting',(.105,-.624,.807),[invisible(),invisible(),invisible(),stay])
 scholar(.043,-.612,.867,.581,'344b5b',1.24)
 tube((.278,-.771,.739),(.263,-.672,1.422),.021,'5b3d23')
def sheaf(x,y,z,k,n,sgn=1):
 # Flowering panicles with suspended anthers. Shallow sweep, before the full grain bends the stalk.
 for i in range(n):
  dx=.318*sgn+.179*cos(i*5.14);dy=.229*sin(i*2.331);h=.823+.202*sin(i*6.688)
  def pt(t):return(x+dx*k*(t*t-.21)+k*.109*cos(i*2.399),y+dy*k*t+.147*k*sin(i*2.399),z+h*k*(1.298*t-.442*t*t-.21*t**8))
  pourCurve([pt(t)for t in np.linspace(0,1,8)],[.014*k]*8,'a7bf53',6,2)
  for j in range(2):
   u=.189+.117*j
   a=i*2.39+2.35*j
   origin=pt(u)
   def blade(t,v):
    r=.348*k*t
    return origin[0]+r*cos(a)+.049*k*(2*v-1)*sin(pi*t)*sin(a),origin[1]+r*sin(a)-.049*k*(2*v-1)*sin(pi*t)*cos(a),origin[2]+k*(.489*t+.113*sin(t*3.79))
   flowShape(blade,5,1,'819e3e','68883a')
  for j in range(7):
   u=.664+j*.053;v=pt(u)
   side=(-1)**j
   a=(v[0]+k*side*.039,v[1]+k*.017*cos(j),v[2]+.039*k)
   tube(v,a,.009*k,'d2bd53',n=5)
   ball(*a,.022*k,.024*k,.049*k,'d6d16b'if j%3 else'e3d264',6,4)
   if j%3==1:
    for q in [-1,1]:ball(a[0]+q*.019*k,a[1]-.019*k,a[2]+.024*k,.013*k,.014*k,.026*k,'ffedbb',6,4)
def pondFrog(x,y,z,k,index):
 def p(a,b,h):return x+k*a,y+k*b,z+k*h
 skin='729b3d'if index%2 else'46834b'
 ball(*p(0,.035,.211),.253*k,.29*k,.168*k,skin,16,8)
 ball(*p(0,-.119,.298),.269*k,.199*k,.139*k,skin,18,10)
 for s in [-1,1]:
  ball(*p(.212*s,.12,.107),.144*k,.179*k,.094*k,skin,14,7)
  ball(*p(.142*s,-.123,.393),.084*k,.076*k,.084*k,skin,14,7)
  ball(*p(.142*s,-.169,.403),.061*k,.059*k,.062*k,'e9bb44',14,7)
  ball(*p(.141*s,-.212,.407),.044*k,.024*k,.041*k,'28251c',12,7)
  ball(*p(.146*s,-.238,.422),.014*k,.012*k,.013*k,'fffbde',7,4)
  pourCurve([p(.164*s,-.055,.235),p(.221*s,-.125,.096),p(.19*s,-.261,.035)],[.051*k,.039*k,.033*k],skin,8,3)
  for j in range(3):tube(p(.19*s,-.261,.035),p(.19*s+.044*(j-1),-.347-.037*sin(j),.026),.014*k,skin,.009*k,5)
  for j in range(5):ball(*p(.137*s,.017+.05*j,.362-.018*j),.026*k,.023*k,.019*k,'99c34c',7,4)
 path([p(.209*t,-.32+.092*t*t,.287+.048*t*t)for t in np.linspace(-1,1,17)],.011*k,'344024',5)
 perform(1,'sing'+str(index),p(0,-.208,.191),[stay,lift(0,-.031,.0,0,1.28),stay,stay],drift=[8.471-index*.811,0,-.025*k,.016*k,2.1,1])
 ball(*p(0,-.207,.211),.147*k,.117*k,.106*k,'f4efa5',14,8)
def riceNight():
 poemSet('riceNight',[('惊鹊',-2.029,-.154,1.818),('蛙声',-1.083,-1.375,.619),('疏雨',.454,1.111,2.575),('茅店',2.136,.437,1.384)],(-.194,.433,1),1.061,'night')
 desc['fall']=['rain',24];desc['seconds']=1.291
 jadeTile('286a7b','153548',4.34,2.782,.471)
 waves(128,'night')
 cue(2,'ridge')
 for x,y,r,h in [(-1.588,1.454,.839,1.912),(-.394,1.765,1.219,2.512),(.716,1.608,.941,3.017),(1.351,1.76,.982,2.488),(2.659,1.394,1.252,2.098),(3.573,1.098,.697,1.457)]:rockspire(x,y,0,r,h,1)
 accent(2,'smallstars',(.13,1.61,3.324),2,4,0,.096,1.136,[1.227,.056,0,.032,1.29])
 for i,(u,v,w) in enumerate([(-1.342,3.316,.076),(-.941,3.601,.094),(-.25,3.719,.044),(.422,3.677,.083),(.659,3.421,.046),(1.404,3.449,.065),(1.724,3.143,.059)]):
  ball(u,1.526,v,w*.61,w*.52,w*.64,'fff0af',9,6)
  for j in range(4):
   a=j*pi/2
   tube((u,1.526,v),(u+w*cos(a),1.526,v+w*sin(a)),.023,'fac665',.003,6)
 perform(2,'showers',(.311,.271,3.023),[lift(.85,.581,0,0,.463),lift(.757,.581,.015,0,.613),stay,lift(-.974,.123,.145,0,.711)])
 scrollCloud(.022,.573,2.759,1.021,'abc7cf')
 cue(0,'orchard')
 bed(-2.693,.318,1.593,1.664,.271,3)
 blossom(-2.861,.238,.264,1.761,4,11)
 pourCurve([(-2.891,.283,.583),(-2.72,-.116,1.113),(-2.359,-.078,1.302),(-1.838,-.277,1.528),(-1.599,-.273,1.897)],[.16,.089,.07,.054,.013],'634333')
 for j in range(4):leafShape((-1.718,-.27,1.633),(-1.512+.129*cos(j*2.873),-.216+.191*sin(j*2.5),1.679+j*.079),.076,'66914d',.551+.71*j)
 perform(0,'startled',(-2.046,-.159,1.497),[lift(.037,-.017,.399,0,1.157),stay,stay,lift(.068,0,.058)],pin=0,axis=1,drift=[3.821,.023,0,.075,6.33,0])
 nightBird(-2.044,-.174,1.491,1,True)
 sun(-2.724,1.114,2.906,.579,moon=True)
 glimmer(-.56,.723,.61)
 cue(0,'starGazer')
 scholar(-1.635,.196,.261,.683,'ab5030',1.149,1)
 for i in range(8):
  rush(-3.696+i*.302,.87,.2,.792)
 cue(1,'bank')
 bed(-2.331,-1.297,1.427,.893,.183,3)
 bed(2.571,-1.312,1.357,.908,.173,3)
 for j in range(3):
  y=-.794-.471*j
  perform(1,'flowers'+str(j),(-.041,y,.136),[stay,lift(0,0,.041,-1.5,1.025),stay,stay],axis=1,drift=[1.943+j*.117,.008,0,0,3.942])
  for i in range(5):
   for s in [-1,1]:sheaf((2.669+(i-1.984)*.328)*s,y,.136,.722+.268*(.5+.5*cos(2.391+i)),3,s)
 for i,(x,y,k) in enumerate([(-.963,-1.343,.91),(.779,-1.511,.692),(-.213,-1.949,.742)]):
  cue(1,'pond')
  stone(x-.071,y,.01,1.184*k,2)
  waterline(x,y,.592*k,.418*k,'67afab')
  cue(1,'frog'+str(i))
  pondFrog(x,y,.316*k,k,i)
 cue(3,'bridge')
 bed(2.535,.593,1.586,1.226,.294,3)
 archedBridge(-.01,.13,.223,.826,'865434')
 thatch(2.382,.587,.287,1.078,1)
 lampPost(1.563,-.431,.234,.536)
 perform(3,'grove',(2.537,-.13,.274),[stay,stay,stay,lift(1,.077,.032,5,.739)])
 blossom(2.29,-.196,.27,1.533,4,9)
 bamboo(2.885,-.444,.321,1.086,'607f46',6)
 perform(3,'light',(2.144,-.112,.672),[invisible(),invisible(),invisible(),stay])
 box(2.113,-.103,.745,.563,.043,.986,'ffca6e')
def brocadeKoi(x,y,z,k,heading,c):
 def p(u,v,h):return (x+k*(u*cos(heading)-v*sin(heading)),y+k*(u*sin(heading)+v*cos(heading)),z+h*k)
 # The caudal and paired fins trail behind a tapered Kōhaku silhouette.
 rows=[]
 for j,(u,r,t,b) in enumerate([(-.639,.027,.041,.216),(-.398,.085,.063,.148),(-.242,.137,.134,.077),(.041,.169,.181,.011),(.207,.137,.143,0),(.337,.129,.107,.008),(.409,.051,.047,.033)]):
  rows.append([p(u,b+r*cos(a),t*sin(a))for a in np.arange(15)*tau/15])
 ringmesh(rows,'fdf1ce',True)
 ball(*p(.241,.019,.068),.134*k,.127*k,.081*k,c,14,8,False,heading)
 ball(*p(-.127,.041,.093),.192*k,.115*k,.074*k,c,14,8,False,heading-.21)
 for s in [-1,1]:
  ball(*p(.31,.121*s,.038),.03*k,.021*k,.031*k,'291c18',10,6)
  for j in range(3):
   pourCurve([p(-.591,.23,0),p(-.699,.263+.043*s*j,0),p(-.943+.037*j,.269+.092*s*(j+.35),-.029)],[.023*k,.057*k,.007*k],c,6,3)
  pourCurve([p(.017,.103*s,0),p(-.019,.189*s,0),p(-.116,.263*s,.009)],[.038*k,.063*k,.013*k],'ef983e',7,3)
def bookPond():
 poemSet('bookPond',[('方塘',-.869,-2.319,.182),('云影',.031,1.698,2.319),('清水',-1.484,.30,.136),('源头',2.221,.553,1.296)],(.264,.939,1),1.036,'jade')
 desc['seconds']=1.221
 jadeTile('729d72','284d4b',4.302,3.036,.295)
 cue(0,'square')
 # Four by four stone-lined pond. Outer band, rock joints and still turquoise water.
 for s in [-1,1]:
  for j in range(10):
   for x,y,u,v in [(s*2.123,-.236+.427*(j-4.5),.216,.417),(.448*(j-4.5),-.236+s*2.134,.443,.231)]:
    box(x,y,.147,u,v,.277,['787663','7d8474','878677'][j%3],.027)
    box(x,y,.284,u*1.006,v*1.029,.079,['d0b987','e3cfab','dcc598','d4b689'][j%4],.019)
    if j%2:box(x,y,.318,u*.707,v*.77,.014,'d7bd92',.006)
 box(0,-.236,.013,4.051,4.041,.022,'317873')
 for i in range(195):
  x=R.uniform(-1.99,1.991);y=R.uniform(-2.23,1.78);d=R.uniform(.026,.169)
  color=R.choice(['125e63','40837c','6f9a82','61a796','629789'])
  ball(x,y,.038,d,.631*d,d*.219,color,8,4,False,i*1.473)
 for j in range(3):
  q=.636*j-1.373;u=[-1.43,-.974,.707][j];s=[.311,.526,-.339][j]
  perform(2,'carp'+str(j),(q,u,.137),[stay,stay,lift(-.374*j+.419,.397,0,.31+j*17,1.16),stay],drift=[1.042+.233*j,.112,-.146,.0,11.16])
  brocadeKoi(q,u,.126,.608+.151*j,s,['d83417','f6861e','cd3d21'][j])
 cue(2,'stillwater')
 box(0,-.236,.211,4.041,4.049,.009,'43c0be')
 cue(1,'cloudcue')
 clouds=[(-.959,.024,.007,.529,.197,.185),(-.566,-.022,.117,.421,.387,.339),(-.176,.032,.284,.431,.435,.461),(.297,-.011,.186,.524,.307,.37),(.773,.033,.03,.437,.359,.209),(.131,.092,-.061,1.411,.376,.19)]
 # Use the same ellipsoids in the sky and in the ray/pond reflection shader.
 pivot=(0,1.674,1.963)
 desc['reflection']=[list(pivot),clouds]
 perform(1,'sky',pivot,[lift(-.397,0,-.177),lift(.146,.062,.121),lift(-.088,-.204,0),lift(-.487,.153,.116)],pin=1,drift=[.743,.377,0,.032,0])
 for j,(x,y,z,a,b,c) in enumerate(clouds):ball(x,y+pivot[1],z+pivot[2],a,b,c,'fffaea'if j!=5 else 'e7edee',27,15)
 cue(0,'garden')
 bed(-3.042,.711,1.111,1.64,.213,4)
 bed(3.166,.454,1.017,1.742,.256,4)
 bed(-.236,2.342,2.188,.609,.168,0)
 for j in range(8):
  q=(j-3.5)*.893
  if j%3:stone(q,2.317,.138,.984)
  else:blossom(q,2.314,.128,.932,2,9)
  rush(q-.22,2.236,.074,.641)
 for j in range(11):
  q=(j-5)*.486
  v=2.571+.796*sin(j*1.85)
  if j%2:stone(v,q,.135,.717)
 pavilion(-3.021,.208,.229,.602,1,True,'30595c','944427')
 scholar(-2.892,-.027,.331,.612,'804933',.964)
 blossom(-3.495,1.432,.232,1.79,0,13)
 for i in range(9):box(-2.78-.429*sin(.589*i),-.57-.227*i,.128,.546,.224,.126,'bbab7d',.046,-.242*cos(i*.49))
 cue(3,'source')
 for j in range(5):stone(3.176+.379*cos(j*2.532),.841+.234*j,.22,.841+.259*j)
 for j in range(4):bamboo(3.367+.229*cos(j*2.78),.86+.377*j,.319,1.153+.162*j,'527b3e',4)
 tube((2.998,.716,.288),(2.998,.716,1.604),.091,'6f852d',.073)
 tube((3.39,.813,1.631),(1.557,.328,1.028),.127,'9eab44',.119,19)
 tube((1.551,.327,1.024),(1.513,.317,1.011),.098,'536037',.089,19)
 for j in range(4):
  p=Vector((3.39,.813,1.631));d=Vector((-1.833,-.485,-.603))
  tube(p+d*(.051+j*.277),p+d*(.084+j*.277),.143,'e2c058',.145,16)
 perform(3,'sourcejet',(1.522,.32,1.012),[invisible(),invisible(),invisible(),stay])
 for i in range(4):
  u=.044*cos(i*2.78);v=.026*i
  pourCurve([(1.536+u-.568*t,.292+v-.164*t,1.026-.155*t-.704*t*t) for t in np.linspace(.0,1,6)],[.048-.003*i]*6,'adefe9'if i%2 else'65d2d8',8,3)
 perform(3,'rings',(.934,.142,.225),[invisible(),invisible(),invisible(),stay],drift=[2.91,.0,.0,.0,7.19,3])
 for j in range(4):
  ribbon(.931,.142,.227,.126+.119*j,.011,'abebe2')
  for l in range(5):
   a=j*5.279+l*2.513;u=.106+.029*l
   ball(.956+u*cos(a),.172+u*sin(a),.272+.14*abs(sin(j+l*2)),.027,.026,.034,'fffee5',8,5)
 cue(2,'herbs')
 for j in range(8):
  x=-1.877+.204*(j%3);y=-.551-.205*j
  cyl(x,y,.23,.158,.019,['428856','9bb447','70ab65'][j%3],n=15)
  if j%4==1:ornament(x,y,.257,.699,True)
 for j in range(6):rush(2.81+.518*cos(j*2.251),-1.336+.597*sin(j*1.271),.132,.887,True)
def junk(x,y,k,canvas='e8cd97',flag='c64029',drift=1):
 def p(a,b,c):return x+a*k,y+b*k,.022+k*c
 rows=[]
 for d,w,z in [(.76,.203,.0),(.931,.314,.217),(1.059,.349,.301)]:
  rows.append([p(d*cos(a),w*sin(a),z+.147*cos(a)**6)for a in np.arange(32)*tau/32])
 ringmesh(rows,'7d4029',True)
 path(rows[-1]+rows[-1][:1],k*.021,'e7af5d',6)
 for i in [-1,1]:
  for j in range(6):
   u=-.644+j*.234
   tube(p(u,i*.266,.335),p(u+.271,i*.547,.017),.021*k,'713c26',n=6)
  tube(p(i*.703,0,.311),p(0,0,1.316),.01*k,'995430',n=6)
 tube(p(-.074,.0,.283),p(-.074,0,1.883),.038*k,'763c27')
 for j in range(5):
  def sail(u,v):
   t=(v+j)/5
   return p((u-.5)*(.849-.212*t),-.128*sin(u*pi),.482+t*1.027+u*.116)
  flowShape(sail,10,3,canvas,'c0874f')
  path([sail(t,0)for t in np.linspace(-.034,1.06,8)],.014*k,'aa5e3c',5)
 flowShape(lambda u,v:p(-.077+.559*u*drift,.051*sin(tau*u),1.879-.189*v+.053*sin(7*u)),9,1,flag,flag)
 waterline(x,y,1.176*k,.439*k,'e6d2a9')
def redBluff():
 poemSet('redBluff',[('折戟',-1.417,-1.621,.942),('磨洗',-.033,-1.644,.639),('东风',-.773,.584,1.684),('设想',2.552,.625,2.336)],(.073,.494,1),1.039,'sun')
 desc['palettes']=['sun','sun','peach','dusk']
 jadeTile('4b8a87','563830',4.257,2.604,.579)
 waves(107,'gold')
 cue(0,'sand')
 bed(-.394,-1.424,3.168,1.131,.247,5)
 for j in range(185):
  a=j*2.393;s=sqrt(j/184)
  u=-.446+2.821*s*cos(a);v=-1.44+.939*s*sin(a)
  r=.014+.046*R.random();ball(u,v,.248,r,r*.827,r*.428,R.choice(['b17b52','d69b61','ad784e','fcdb85','e4b974']),6,4)
 cue(2,'shore')
 for j in range(6):
  x=-3.373+.481*j;y=.247+.339*j
  rockspire(x,y,.01,.892,2.113+.627*sin(j*.857),3)
  if j%2==0:blossom(x-.032,y-.495,.193,.704,3,7)
 sun(-.613,1.771,2.87,.619,'ed7334')
 scrollCloud(.034,1.643,2.45,.785,'efd799')
 bed(2.731,.687,1.401,1.434,.246,2)
 perform(3,'mirage',(2.656,.686,.201),[lift(0,0,0,0,.641),lift(0,0,0,0,.641),lift(0,0,0,0,.696),stay],pin=3)
 pavilion(2.609,.793,.262,.828,2,False,'304748','ac3828')
 frameFence((1.417,-.13,.157),(3.461,-.063,.201),8,.807)
 for i in [-1,1]:blossom(2.554+1.023*i,.258,.228,.892,0,9)
 perform(2,'fleet',(-.091,.611,.171),[lift(.296,.328,0,-6,.711),lift(.448,.513,0,-2,.688),stay,lift(.484,.113,0,0,.673)],pin=2,drift=[1.318,.091,0,.029,.691])
 junk(-.236,.47,.863,'ffdda2')
 junk(.657,1.276,.532,'ffddaf','af4321')
 junk(-1.036,.087,.511,'f5c674','1f5b65')
 perform(2,'current',(-.316,.169,1.693),[invisible(),invisible(),stay,invisible()],drift=[1.7,.22,.081,.056,1.67])
 for i in range(4):
  z=1.233+.233*i;x=1.026-.315*i
  pts=[(x-t*1.972+.237*cos(1.633*t),.087-.212*i+.132*sin(t*tau),z+.096*sin(5*t))for t in np.linspace(0,1,11)]
  pourCurve(pts,[.002+.024*sin(pi*t)for t in np.linspace(.0,1,11)],'fff4c4',6,2)
 # A fractured shaft, rust on the cutting edge and a surviving metal rib.
 pivot=(-.39,-1.654,.618)
 def p(u,v,h):return pivot[0]-u*.992+h*.125,pivot[1]-v,pivot[2]+u*.125+h*.992
 rise=lift(.034,-.021,1.008,11,1.154)
 rest=lift(0,0,-.119,0,.943)
 for tag,number in [('blade',0),('grip',1),('rust',0)]:
  perform(number,tag,pivot,[stay,rise,rest,rest]if tag!='rust'else[stay,invisible(),stay,stay],axis=1,pin=number if tag!='rust'else-1)
  if tag=='grip':
   tube(p(-2.593,0,0),p(.413,0,0),.124,'693122',.112,20)
   for j in range(15):
    a=tau*j/15
    tube(p(-2.294,.103*cos(a),.102*sin(a)),p(-2.523-.279*R.random(),.119*cos(a),.117*sin(a)),.031,'b5743b'if j%2 else'8b492e',.009,6)
   for i in range(24):
    a=-1.837+i*.052
    tube(p(a,0,0),p(a+.044,0,0),.129,'9e562d'if i%3 else'87562d',n=20)
   for i in [-1.926,-.592,-.029,.374]:
    tube(p(i,0,0),p(i+.124,0,0),.149,'bd803f',.147,21)
    for d in [0,.098]:tube(p(i+d,0,0),p(i+d+.017,0,0),.163,'e2a847',.162,18)
   continue
  if tag=='rust':
   for j in range(116):
    u=R.uniform(.51,1.899);h=R.uniform(-1,1)*(.236-.145*(u-.5)/1.4)
    r=R.uniform(.011,.043)
    ball(*p(u,.087-abs(h)*.19-.023*(u-.516),h),r,r*.46,r*.945,R.choice(['b1773d','844227','7d4836','a65f30']),7,5)
   continue
  tube(p(.103,0,0),p(.814,0,0),.141,'4a4f46',.107,14)
  # Forged edges are two-tone and bevel inward to the central ridge.
  ringmesh([[p(x,0,-h),p(x,r,0),p(x,0,h),p(x,-r,0)]for x,h,r in [(.451,.088,.164),(.761,.244,.147),(1.288,.192,.116),(1.863,.097,.069),(2.314,.006,.006)]],'477578',False)
  tube(p(.711,.157,.037),p(2.192,.015,.014),.024,'cfc090',.009,6)
  for j in [-1,1]:
   path([p(u,0,j*h)for u,h in [(.481,.093),(.762,.243),(1.285,.194),(1.865,.096),(2.296,.007)]],.018,'cbc3ae',6)
  for s in [-1,1]:
   wing=[p(x,.037*s,h)for x,h in [(-.192,.085),(-.186,.249),(-.067,.409),(.27,.517),(.86,.647),(.633,.468),(.301,.376),(.223,.192),(.204,.084)]]
   geo(wing,[tuple(range(9)),tuple(range(8,-1,-1))],'52635f')
   path(wing+[wing[0]],.021,'9d8460',6)
  for j in range(4):
   ball(*p(.296,.142*cos(j*pi*.5),.142*sin(j*pi*.5)),.047,.041,.041,'cc9841')
 cue(0,'dunes')
 for j in range(14):
  q=.166+j*.17
  ball(q,-1.652+.066*sin(j),.253,.172,.284,.02+.077*(j/13),'e6bb74',10,4)
 for j in range(3):rush(-3.322,.044-.276*j,.032,.702,True)
def breaker(x,y,k=1,s=1,tint=0):
 # Carved relief. Nested curling ribbons and a receding wake. Forward normals on foam and its lip.
 darker=['154968','255469','176277'][tint]
 mid=['188598','277c8a','289ba3'][tint]
 bright=['55c9c1','52afc6','7bd0c1'][tint]
 foam='ecf6dc'
 def wave(u,v,e=0):
  # u along the wave from trough to crest, v across its width
  r=.977-.694*u
  a=-1.754+3.81*u**1.497
  w=.935+.081*sin(v*5.74)+.051*sin(v*12.153)
  o=.122*w*(1-u)+.044
  bx=r*cos(a)+.974*(u-1)**3+.123*v+.083*sin(7*v-2*u)*u
  h=(r*sin(a)+.94)*(.59+.446*sin(v*pi))*w+.036*sin(9*v+7*u)+.022*e-.176*max(0,1-4*u)
  return x+s*k*(bx+e*o),y+k*((v-.5)*1.422-.343*u+.16*sin(pi*u)),k*h+.01
 for j in range(4):
  c=[darker,mid,bright,'cef4df'][j]
  for side in [-1,1]:flowShape(lambda u,v:wave(.25*(u+j),v,side),9,13,c,c)
 for v in [0,1]:
  for j in range(4):
   c=[mid,mid,bright,'e2f1e8'][j]
   flowShape(lambda u,e:wave(.25*(u+j),v,e*2-1),10,1,c,c)
 for i in range(7):
  v=(i+.195)/7
  c=bright if i%3 else 'f1ffe2'
  q=[wave(t,v,1.119)for t in np.linspace(.051,.971,18)]
  path(q,.011*k,c,5)
 for m in range(18):
  v=m/17;u=.921+.066*cos(m*3.87);a,b,h=wave(u,v,0)
  w=k*(.056+.062*(.5+.5*cos(m*7.789)))
  ball(a,b,h,w*1.254,w,w*.879,foam,9,6)
  if m%2:
   tube((a,b,h),(a-.122*k*s,b+.054*k,h+.091*k),w*.66,foam,w*.19,6)
   ball(a-.172*k*s,b,h+.169*k,.023*k,.032*k,.034*k,foam,8,5)
 for i in range(14):
  q=R.random()
  a,b,h=wave(.16+.047*sin(i),q)
  ball(a,b,max(.016,h),.211*k,.123*k,k*(.061+.036*cos(i*2.18)),'87d6c8' if i%3 else foam,8,5)
def seaPine():
 poemSet('seaPine',[('山岛',-.701,.773,2.547),('丰茂',-.787,-.274,1.113),('洪波',2.053,-1.027,.842),('星汉',1.054,1.586,3.587)],(.159,.456,1),1.035,'jade')
 desc['palettes']=['jade','jade','dusk','night']
 desc['seconds']=1.271
 desc['extent']=[[-.2,4.039,-1.66],[.86,4.01,-1.658]]
 jadeTile('227c8f','173b53',4.241,2.732,.614)
 waves(139,'teal')
 cue(0,'island')
 bed(-.683,.622,2.026,1.286,.246,4)
 for j,(x,y,r,h) in enumerate([(-1.911,.573,.856,1.458),(-1.356,.74,1.128,2.298),(-.493,1.053,1.096,2.722),(.291,1.036,1.047,1.927),(.891,.759,.742,1.025)]):rockspire(x,y,0,r,h,4 if j%2 else 0)
 for j in range(22):
  q=j*.458;u=-.561+2.037*cos(q);v=.583+1.284*sin(q)
  stone(u,v,0,.483+.402*R.random())
 for i in range(4):waterline(-.736,.487,2.023+.139*i,1.39+.072*i,['53c4b5','7cc8ca','89eae1','329ba6'][i])
 perform(1,'pine',(-.889,-.124,.256),[stay,lift(0,0,-.029,-1,1.198),stay,stay],axis=1,drift=[2.437,.018,0,0,1.724,2])
 for j in range(11):
  u=-2.076+j*.263;v=.024+.149*sin(2.628*j)
  if j%4==2:blossom(u,v,.267,.607+.466*R.random(),3,7)
  else:pine(u,v,.27,.735+.415*R.random())
  rush(u,v-.349,.174,.594)
 cue(0,'edge')
 bed(-3.157,-.796,.771,.855,.273,0)
 rockspire(-3.306,-.768,.014,.847,.711,2)
 scholar(-3.135,-.886,.688,.777,'993026',1.118,2)
 perform(1,'cloak',(-3.139,-.891,1.277),[stay,stay,lift(a=-8,b=1.126),stay],drift=[2.834,-.019,.04,.03,5.31,2])
 flowShape(lambda u,v:(-3.023-.719*u,-.871+.226*v+.071*sin(tau*u),1.308-.354*v-.084*sin(tau*u)),17,4,'ae3223','b84426')
 for j,(x,y,k,s) in enumerate([(2.108,-1.287,1.073,-1),(2.826,.152,.819,-1),(1.987,1.317,.573,-1),(-.685,-1.91,.584,1),(-1.998,-1.491,.534,1),(-2.92,.151,.611,1)]):
  peak=lift(.04*s,-.092,.016,0,1.127 if j!=0 else 1.091)
  perform(2,'foam'+str(j),(x,y,.054),[lift(b=.751),lift(b=.627),peak,lift(b=.718)],pin=2 if j==0 else -1,drift=[1.366+.406*j,.05*s,.059,.044,1.592])
  breaker(x,y,k,s,j%3)
 perform(3,'lamp',(2.184,1.126,2.438),[lift(.029,0,-.52,0,.787),lift(0,0,-.654,0,.74),lift(.234,0,-.742,0,.711),stay])
 sun(2.165,1.137,2.457,.646,'f5802a')
 glimmer(2.269,1.438,.853,'fed778')
 perform(3,'moon',(-2.72,1.074,2.878),[invisible(),invisible(),invisible(),stay])
 sun(-2.714,1.166,2.912,.514,moon=True)
 glimmer(-2.771,.891,.644,'d6f4fa')
 perform(3,'beyond',(0,1.629,3.417),[invisible(),invisible(),invisible(),stay],drift=[.591,.083,.026,.027,1.54,3])
 for i in range(141):
  q=i/140;z=3.003+.681*sin(q*pi)+.126*sin(4*q*pi)
  x=-3.368+6.741*q
  y=1.592+.13*sin(27.9*i)
  z+=.437*cos(i*8.175)*R.random();r=.013+.031*R.random()
  ball(x,y,z,r,r,r,'eba435' if i%5 else 'ffc682',8,4)
  if i%13==0:
   for j in range(4):
    a=j*pi/2
    tube((x,y,z),(x+.101*cos(a),y,z+.101*sin(a)),.022,'f1ab31',.002,7)
 cue(3,'clouds')
 scrollCloud(-2.238,1.138,2.127,.753,'d0eef0')
 haze(1.78,.939,1.488,.728,'ffe9b4')
def spiritFish():
 # Kun is the imaginary fish in the text. A lateral caudal fan, gills and
 # overlapping swimming fins distinguish it from a literal modern whale.
 frame=[(-2.818,.048,.032,.92),(-2.726,.488,.368,.912),(-2.396,.785,.631,.94),(-1.856,.902,.763,.968),(-1.177,.931,.784,.96),(-.559,.792,.737,.91),(.017,.731,.583,.83),(.842,.51,.452,.791),(1.524,.272,.247,.89),(2.131,.109,.134,1.181),(2.352,.067,.086,1.361)]
 def side(u):return -.639+.129*u+.062*u*u
 def q(j,v):
  u,b,h,z=frame[j]
  return (u,side(u)+b*cos(v),z+h*sin(v))
 N=40;pts=[q(j,t) for j in range(len(frame)) for t in np.arange(N)*tau/N]
 vert,fc,pig,sm=A.buffers.setdefault(A.group,[[],[],[],[]]);base=len(vert);vert.extend(pts)
 for j in range(len(frame)-1):
  for i in range(N):
   z=sin((i+.5)*tau/N)
   a=base+j*N+i;b=base+j*N+(i+1)%N
   fc.append((a,b,b+N,a+N))
   col=['faead4','eee1c5','77cbc4','2d929c','22788c','266784','23597e','24466b','214266'][min(8,max(0,int((z+.58)*5.5)))]
   pig.append(col);sm.append(True)
 for s in [-1,1]:
  def p(u,d,h):return(u,side(u)+s*d,h)
  # Coral-gold gill, moon-white lateral line and an amber iris.
  for i in range(3):
   pts=[p(-1.41+.231*sin(a)-.083*i,.916-.284*cos(a)**2+.031*sin(a),.937+.521*cos(a))for a in np.linspace(.24,2.946,17)]
   pourCurve(pts,[.006+.02*sin(pi*j/16)for j in range(17)],'f7cc78' if i==0 else '1f425b',6,2)
  ball(*p(-2.184,.805,1.176),.198,.089,.193,'104362',17,10)
  ball(*p(-2.177,.864,1.169),.145,.069,.147,'eca742',17,10)
  ball(*p(-2.171,.916,1.173),.095,.036,.104,'192b42',15,10)
  ball(*p(-2.216,.948,1.218),.034,.021,.034,'fbf8c9')
  pourCurve([p(-2.781,.017,.783),p(-2.681,.397,.676),p(-2.42,.654,.633),p(-1.929,.857,.749)],[.031,.029,.028,.008],'1b415a',8)
  # Shimmering lightly raised scales along the flank, each a short open crescent.
  for j in range(19):
   t=4+j*.258;m=int(t);scale=t-m
   for l in range(5):
    a=.062+l*.234+.11*(j%2)
    if (j+l*9)%6==3:continue
    pts=[]
    for v in np.linspace(-1,1,6):
     angle=a+v*.107
     if s<0:angle=pi-angle
     q0=Vector(q(m,angle));q1=Vector(q(m+1,angle))
     pp=q0.lerp(q1,scale+.12*(1-v*v))
     pts.append(tuple(pp+Vector((-.023,.012*s,.007))))
    path(pts,.007,'92dfcd' if (j+l)%4 else 'ecc477',5)
  for n in range(4):
   pts=[p(-2.396+s*.018*j,.589+.062*j,.877+.051*cos(j))for j in range(4)]
   ball(*p(-1.993+.108*n,.856+.018*n,1.011+.074*sin(n*3.947)),.059,.032,.046,'9ed9bd',9,5)
  for j in range(11):
   v=j/10
   pourCurve([p(-1.21+.541*v,.837-.09*v,.777),p(-.904+.391*v,1.132,.721+.115*v),p(-.57+.526*v,1.433,.624+.219*v),p(.039+.669*v,1.741-.438*v,.591+.266*v)],[.051,.09,.069,.012],['13a09e','44bbc0','58cdb9'][j%3] if j not in (0,10) else 'fac571',8,4)
  # Fin rays and golden tips of the signature forked tail.
  def tail(t,v):
   return (2.045+t*(.451+.69*v)+(.103-.11*v)*sin(t*pi),side(2.14)+.174*t+.043*sin(v*pi),1.155+t*(.301+.048*v)+s*((.107+v*.892)*t+.087*v+.143*sin(t*pi)))
  for j in range(8):
   a=j/8
   flowShape(lambda t,v:tail(t,a+v/8),10,3,['24748a','348c9f','2d90a2','39a9ae','5bcec8','298d9c','6ccebb','ffcb74'][j],'4e939c')
   path([tail(t,a) for t in np.linspace(.13,1,9)],.012,'7ad9c2',5)
 # Dorsal ridge and trailing rays.
 for j in range(8):
  b=j*.083
  pts=[(-.646+b,side(-.652+b),1.403),(-.318+b,side(-.318+b),1.831-b*.322),(-.153+b,side(-.153+b),1.921-b*.42),(.331+b*.548,side(.32+b),2.09-b*.83)]
  pourCurve(pts,[.053,.069,.053,.012],'eec26a' if j==0 else '267686' if j%2 else '19978e',9)
def rocFeather(start,end,w,c1,c2,shaft,bend=.14,h=.056):
 a=Vector(start);d=Vector(end)-a
 lateral=Vector((-d.y,d.x,.0)).normalized()
 def pt(t,v):
  q=a+d*t+lateral*(w*v*(sin(pi*(t**1.161))**.717)+bend*sin(t*pi))
  q.z+=h*sin(pi*t)*(1-.7*v*v)+.022*v
  return tuple(q)
 for s,c in [(-1,c1),(1,c2)]:
  flowShape(lambda t,v:pt(t,v*s),10,2,c,c2)
  flowShape(lambda t,v:pt(.814+.179*t,v*s),5,2,shaft,shaft)
 for i in range(2):
  path([tuple(Vector(pt(t,0))+Vector((0,0,.014-.032*i)))for t in np.linspace(.03,.886,8)],.009,shaft,5)
def whaleWind():
 poemSet('whaleWind',[('鲲',-2.263,-1.169,1.391),('山作衬',2.385,1.217,.927),('化为鹏',-.014,.534,3.287),('垂天之云',-2.786,.914,3.477)],(-.304,.734,1),1.015,'jade')
 desc['hint']='点鲲与鹏作对照 · 拖动看鱼鳍和翼羽'
 desc['seconds']=1.427
 desc['extent']=[[-3.64,4.154,-.83],[3.638,4.161,-.779]]
 jadeTile('247f92','163e54',4.351,2.579,.633)
 waves(112,'teal')
 cue(1,'isle')
 for j in range(5):
  x=1.793+.413*j;y=1.649-.298*j
  rockspire(x,y,.02,.593,.455+.876*abs(sin(j*2.4)),4)
 for i in range(3):waterline(2.526,1.03,1.051+i*.202,.533+i*.193,'9cdbd8')
 for j in range(5):
  a=j*1.272;u=3.228*cos(a);v=1.821*sin(a);s=-1 if u>.2 else 1
  if j==1:continue
  perform(1,'breaker'+str(j),(u,v,.046),[stay,lift(b=1.11),stay,stay],drift=[1.965+.087*j,.037*s,.021,.025,1.103])
  breaker(u,v,.521+.107*sin(5*j),s,j%3)
 cue(0,'rim')
 for i in range(4):waterline(-.434,-.307,2.477+.214*i,1.339+i*.139,'b3ede4',-2.89,-.374)
 fishMotion=[stay,lift(-.027,-.079,.246,-3,1.171),lift(-.249,-.343,-.269,2,.763),lift(.337,-.696,-.499,8,.499)]
 perform(0,'kun',(0,-.538,.978),fishMotion,pin=0,drift=[1.58,.024,.014,.107,1.046])
 spiritFish()
 # The roc moves as a flock of primary, secondary and covert feathers
 # sculpted into two rigid wing panels, each pivoting on its own shoulder.
 pivot=(0,.606,2.662)
 stages=[lift(.662,.588,-.13,-9,.569),lift(.786,.642,.14,-3,.434),lift(.281,.023,0,-9,.876),lift(-.013,0,0,0,1.017)]
 for sign in [0,1,-1]:
  name='peng' if not sign else ('rightfan' if sign>0 else 'leftfan')
  perform(2 if not sign else 3,name,pivot,stages,axis=2,pin=2 if not sign else 3 if sign<0 else -1,drift=[1.193,.071,.033,.089,.671])
  if not sign:
   ball(.0,.551,2.546,.518,1.038,.481,'9a4821',25,13)
   ball(0,.319,2.378,.43,.781,.359,'efc875',26,14)
   for j in range(11):
    u=(j-5)*.197
    rocFeather((.291*u,.98,2.584),(1.284*u,2.61-.393*u*u,2.981+.154*abs(u)),.189,'a64a21','7a381f','ffcc69',.093*u)
   # Scalloped saddle and streaming neck feathers.
   for s in [-1,1]:
    for j in range(7):
     q=-.534+.212*j
     rocFeather((s*.14,q,2.965-.16*q*q),(s*(.426+.174*q),q+.481,2.778-.103*q*q),.15,'cb6d2e','ba551f','ffca65',s*.054)
   ball(-.036,-.29,2.839,.376,.485,.402,'ffdfa1',30,16)
   for s in [-1,1]:
    for j in range(6):
     v=j/5
     rocFeather((-.019+s*(.21+.124*v),-.469,3.109-.399*v),(s*(.706+.11*v),.125,3.371-.468*v),.094,'df9f3d'if j<2 else 'f9cf6d','e49339','ffe4a1',-.069*s)
    ball(-.046+s*.214,-.651,2.948,.092,.071,.088,'642d17',15,9)
    ball(-.046+s*.219,-.697,2.934,.062,.047,.068,'e0a028',13,6)
    ball(-.046+s*.227,-.734,2.932,.038,.028,.041,'321e19',10,6)
    ball(-.047+s*.231,-.754,2.963,.019,.014,.019,'fff5bc',9,5)
    pourCurve([(-.031+s*.13,-.702,2.989),(-.031+s*.237,-.674,3.051),(-.031+s*.382,-.542,3.065)],[.051,.057,.027],'b6551a')
   pourCurve([(-.043,-.597,2.819),(-.068,-.783,2.789),(-.107,-.993,2.672),(-.112,-1.016,2.521)],[.153,.162,.089,.008],'f29421',13,6)
   pourCurve([(-.046,-.583,2.69),(-.081,-.856,2.664),(-.09,-.975,2.631)],[.116,.091,.006],'9d4721')
   for j in range(3):
    q=(j-1)*.119
    pourCurve([(q,-.147,3.196),(q*1.093,.163,3.364),(q*2.19,.509+.051*j,3.514-.08*abs(j-1))],[.062,.081,.003],['db8f33','d94718','d67721'][j])
   continue
  # Each row has different camber. The longest primaries pass above the coverts.
  def pp(x,y,z):return(sign*x,y,z)
  for row in range(3):
   for j in range(16):
    v=j/15
    a=pp(.164+v*(1.826-.329*row),.671-.636*v+.102*sin(pi*v)-.076*row,2.602+.579*v+.074*row)
    b=pp(.732+v*(3.208-.507*row),1.92+.4*v-.33*sin(v*pi)-.556*row,2.711+1.316*v+.196*row-.46*v*row)
    c,d=[('613323','7a351d'),('af491f','d36621'),('df8931','bb4d20')][row]
    rocFeather(a,b,.254-.031*row,c,d,'fac665' if row!=1 else 'ef9240',sign*(.175-.06*row),.137)
  pourCurve([pp(.178,.264,2.69),pp(.816,.294,2.887),pp(1.534,.062,3.276),pp(2.347,.262,3.471),pp(3.107,.872,3.518)],[.206,.246,.189,.089,.014],'d27123',14)
  for j in range(12):
   v=j/11
   ball(*pp(.542+v*1.448,.186-.093*v+.102*sin(v*6.4),2.956+.472*v),.154,.14,.106,['f8bb45','ec9e31','fcce68'][j%3],10,6)
 cue(3,'wind')
 scrollCloud(-2.762,1.482,1.321,.803,'c2edef')
 haze(2.637,.916,1.343,.812,'e6f4ee')
def oldCypress(x,y,z,k=1,s=1):
 # Windswept branches leave the cliff almost horizontally. Needled tufts sit above.
 def p(u,v,h):return x+s*k*u,y+k*v,z+k*h
 for j in range(4):
  a=1.571*j
  pourCurve([p(.11,.046,.267),p(.08*cos(a),.08*sin(a),.091),p(.231*cos(a),.223*sin(a),-.064)],[.064*k,.049*k,.015*k],'5f4129',8,3)
 pourCurve([p(0,0,.0),p(.153,0,.33),p(.039,.012,.588),p(.312,.012,.809),p(.655,.018,.847),p(.627,-.045,1.211)],[.103*k,.082*k,.071*k,.059*k,.051*k,.018*k],'563b2e',12)
 for j,(u,v,h,a,b,c) in enumerate([(.083,.0,.398,.632,-.118,.573),(.14,.018,.727,-.236,.166,.967),(.281,.022,.805,.23,.053,1.124),(.574,0,.849,.978,-.024,.957),(.627,-.043,1.023,.802,.0,1.278)]):
  pourCurve([p(u,v,h),p(u*.35+a*.65,b,c-.181),p(a,b,c)],[.054*k,.03*k,.016*k],'674633',8)
  for m in range(6):
   q=2.39964*m;w=.127*k*(1.521-m*.107)
   xx,yy,zz=p(a+.175*cos(q),b+.147*sin(q),c+.063*sin(m*7.04))
   ball(xx,yy,zz,w,w*.829,w*.576,['1c523e','2d6f51','45884e','277460','4d9867','6bb471'][m],10,6)
   for l in range(3):
    r=q+l*.584
    tube((xx,yy,zz),(xx+w*1.15*cos(r),yy+w*sin(r),zz+w*(.479+.326*l)),.011*k,'417f55',.002*k,5)
def spireWall(x,y,r,d,h,k=0):
 palette=[['154550','2a5d60','437370','4e8084','6b9787','94ada1','629258'],['274451','3f5c66','506f74','739492','8baaa8','a8bdb0','77955b'],['264659','426277','688397','91a9ba','acc5bd','c6d4c6','a0ba9f']][k]
 # Ragged near-vertical fracture bands with long overlapping strata.
 seed=R.random()*6;N=41
 def point(v,j):
  q=j*tau/N
  width=(1-.42*v**4)*(.969+.078*cos(7*q+seed+v*.53)+.037*sin(13*q-v+seed)+.044*sin(31*q+.44*v)+.042*cos(9.12*v))
  off=.069*sin(7*q+v*1.51+seed)+.063*sin(2.213*q+v)+.027*sin(5*q+4*v)
  return x+.126*v+r*width*cos(q),y-.09*v+d*width*sin(q),h*v*(1+off*(.57+.361*v))
 for j in range(13):
  u=j/13.0;t=(j+1)/13.0
  row0=[point(u,i)for i in range(N)];row1=[point(t,i)for i in range(N)]
  for i in range(N):
   shadeid=int(.454*j+sin(i*3.777+seed)*.852+.29*sin((j+i)*.472))
   col=palette[max(0,min(5,shadeid))]
   l=(i+1)%N
   geo([row0[i],row0[l],row1[l],row1[i]],[(0,1,2,3)],col,False)
  if j%4==0:path(row0+[row0[0]],.012,palette[min(5,j//2)],5)
 for i in range(N):
  a,b=point(1,i),point(1,(i+1)%N)
  geo([a,b,(x+.08,y,h*.99)],[(0,1,2)],palette[-1]if i%4 else palette[-2])
  if i%5==1:
   ball(*a,.152*r,.123*d,.117*r,'459354'if i%2 else'38745e',8,5)
  if i%2==0:path([point(t,i)for t in np.linspace(.03,.856,11)],.011,palette[1+i%3],5)
def gorgePine():
 poemSet('gorgePine',[('素湍',-.913,-1.61,.103),('回清',.537,-.916,.059),('怪柏',-2.259,.101,3.319),('飞漱',1.667,-.207,1.593)],(.084,.644,1),1.049,'jade')
 desc['river']=True
 jadeTile('208679','1e4d52',4.181,2.597,.429)
 waves(81,'teal')
 cue(3,'cliff')
 for x,y,r,d,h,m in [(-2.771,1.472,1.063,.987,3.248,1),(-1.927,1.96,.732,.469,3.342,2),(-1.256,2.161,.712,.406,2.658,2),(-.899,1.791,.46,.58,1.765,1),(.953,1.924,.746,.54,2.442,2),(1.612,1.628,.972,.715,3.063,2),(2.507,1.551,1.016,.873,3.638,0),(3.206,1.067,.887,.877,2.78,1),(3.147,-.205,.97,.783,1.895,0),(3.11,-1.314,.854,.601,1.13,1),(-3.375,.443,.634,.971,2.576,0),(-2.491,.025,.862,.876,2.73,0),(-3.105,-.998,.796,.897,1.535,1)]:
  spireWall(x,y,r,d,h,m)
 cue(2,'summits')
 for i,(x,y,k,side,z) in enumerate([(-2.534,.137,.975,1,2.636),(-1.827,1.953,.637,-1,3.217),(2.533,1.47,.593,-1,3.57),(3.141,-.28,.732,-1,1.748),(3.441,.893,.719,-1,2.592),(-2.962,-1.036,.762,1,1.441)]):
  oldCypress(x,y,z,k,side)
 for j in range(12):
  a=j*2.39
  x=(2.524+.438*cos(a))*(1 if j%2 else -1)
  y=-1.69+.156*j
  stone(x,y,.102,.713+.388*abs(sin(a)))
  rush(x,y,.163,.717)
 perform(2,'overhang',(-2.257,.124,2.416),[stay,stay,lift(-.862,.142,-.31,0,.476),stay],drift=[.641,.106,0,.053,.92])
 haze(-2.348,-.456,2.189,.777,'d7f1eb')
 perform(3,'wisps',(2.53,.587,2.657),[stay,stay,stay,lift(.54,.08,.14,0,.636)],drift=[.752,.219,0,.041,1])
 haze(2.459,.271,2.866,.739,'e1f6ef')
 cue(3,'falls')
 for j in range(11):
  x=1.89+.047*j;y=.728+.046*sin(j*2.659);h=3.384+.117*sin(j*2.087)
  pts=[];rad=[]
  for t in np.linspace(.001,1,19):
   a=x-.523*t**.604+.052*sin(t*12+j);b=y-1.156*t+.064*sin(2.824*j+t*8)
   pts.append((a,b,.08+h*(1-t*t)));rad.append(float(.049+.017*sin(j)**2+.017*t))
  pourCurve(pts,rad,'dff6fa' if j%3 else '86dde6',8,2)
 cue(3,'spray')
 for i in range(84):
  q=i*2.398;a=R.uniform(.05,.134)
  ball(1.559+.487*cos(q),-.467+.269*sin(q),R.random()*.171+.049,a,a,.088,['c4fbfa','effaf7','bcebf1'][i%3],8,4)
 for i in range(4):waterline(1.564,-.42,.467+.105*i,.33+.11*i,'b7efea')
 cue(0,'stones')
 for j in range(9):
  x=-2.095+.166*j;y=-1.614+.211*cos(j*5.44)
  stone(x,y,.039,.613+.427*(sin(4.217*j)+1)*.41)
 perform(0,'whitewater',(-1.274,-1.475,.073),[stay,lift(b=.826),stay,stay],drift=[2.739,.026,.035,.028,1.591])
 for j in range(72):
  x=-2.113+R.random()*1.913;y=-1.304-.546*(.5+.5*sin(j*4.732))+.129*cos(j*1.026)
  k=.043+.101*R.random()
  ball(x,y,.093+.11*R.random(),k,k*1.184,k*.791,['f3fcea','b8f2f0','aff4e1'][j%3],7,5)
 for j in range(8):
  pp=[(-2.106+.239*j+.182*sin(t*6+j),-1.449-.657*t,.054+.22*(1-t*t))for t in np.linspace(.025,1,8)]
  pourCurve(pp,[.021]*8,'f7fff1',6,2)
 perform(1,'eddy',(.364,-.827,.036),[stay,lift(.0,.0,.0,98,1.172),stay,stay],drift=[2.076,0,0,.003,26])
 for j in range(6):
  path([(.364+(.316+.547*t)*cos(t*3.259+j*1.067),-.827+(.265+.407*t)*sin(t*3.259+j*1.067),.027)for t in np.linspace(.011,1,14)],.017,['74cfc4','92e1c6','b0efe7'][j%3],6)
 cue(1,'clear')
 for s in [-1,1]:
  for j in range(9):
   u=s*(.659+.123*j);v=1.313-.236*j
   flowShape(lambda t,k:(u+t*s*.636,v+.062*sin(t*9+j)+(.19+.081*sin(j))*(k-.5),.016),10,1,['347261','1a635b','21675c','356e62'][j%4])
 perform(1,'distant',(-.286,1.083,.162),[stay,lift(.162,-.413,0,-18,1.211),lift(.278,-.12,0,-8),stay],drift=[1.117,.041,.041,.019,1.063])
 boat(-.163,1.213,.487,True)
def produce():
 for name in ('riverSnow tower mountain night bird humble peach towerYue study teacher littlePool orchid paperBoat seeds classroom viewpoint umbrella rhetoric idiom correct punct chain detail argument limits').split()+list(__import__('course').riverbank()):
  if subset and name not in subset:continue
  globals()[name]();bake()
 publish('诗境与文章',names,meta,'ReadingWorlds.blend','readings.json','语文 · 50 个篇章与表达场景。请用场景选择器浏览。cue0 到 cue3 为点读部件。人物、建筑、山体和道具均是可编辑网格，课堂版叠加原文、批注与动态景物。',__file__)
if __name__=='__main__':produce()

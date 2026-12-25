"""Thirty conversation sets. Blender 5: blender -b -t 2 -P human/streets.py"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diorama import *
from course import scenes
catalog={o['id']:[o['name'],rev] for o,roles,q,rev in scenes()}
meta={};key=None;joints={}
def begin(lesson,floor='wood',trim=teal,view=(-.305,.449,1),fit=1.04):
 global key,desc
 joints.clear();key=lesson;start(key);R.seed(sum(map(ord,key))*21)
 desc=meta[key]=dict(view=view,fit=fit,signs=[],shadows=[])
 floorPlate(floor,trim)
def shadow(x,y,z,w,d,opacity=.34):
 desc['shadows'].append([w,d,z,x,-y,opacity])
def sign(x,y,z,w,h,text,c=jade,fg='fff4ce',cue=0):
 box(x,y,z,w+.035,.11,h+.038,c,.055)
 desc['signs'].append([x,z,round(-y+.065,4),w,h,text,'#'+c,'#'+fg,0,cue])
def actor(who,x,y,rot,shirt,k=1.1,prop='',z=.045):
 """Jointed cutaway figurine. Faces -Y at zero rotation."""
 role='host' if not who else 'guest'
 animate=key in meta and meta[key] is desc
 G(role)
 male=bool(catalog[key][1]^who)
 v=(sum(map(ord,key))+3*who)%5
 skin=['ebad7b','bd7851','f4ba88','dc9466','f6bd89'][v]
 hair=['37282b','49272a','273648','653d2a','282937'][v]
 pants=ink if not male else ['25405a','826245','25516a','936648','25394d'][v]
 def loc(a,b,h):return x+k*(cos(rot)*a-sin(rot)*b),y+k*(sin(rot)*a+cos(rot)*b),z+k*h
 def part(name='',pivot=None,parent=''):
  if not animate:return
  tag=role+('_'+name if name else '')
  G(tag)
  if pivot is not None:
   joints[tag]=(loc(*pivot),rot,role+'_'+parent if parent else None)
 def bead(a,b,h,w,d,t,c,n=14,j=9):
  ball(*loc(a,b,h),k*w,k*d,k*t,c,n,j,False,rot)
 def brick(a,b,h,w,d,t,c,r=0):
  box(*loc(a,b,h),k*w,k*d,k*t,c,k*r,rot)
 def bar(a,b,r,c,s=None,res=10):
  tube(loc(*a),loc(*b),r*k,c,k*(s if s is not None else r),res)
 def curve(pts,r,c):
  path([loc(*p) for p in pts],r*k,c,7)
 for i in [-1,1]:
  u=.138*i
  bar((u,0,.13),(u,-.009,.746),.097,pants,.118)
  bead(u,-.045,.115,.123,.202,.098,'f8f6ea')
  bead(u,-.058,.07,.125,.208,.046,dark)
  brick(u,-.15,.166,.14,.058,.024,shirt,.008)
  brick(u,-.118,.189,.125,.024,.014,ink)
 bead(0,0,.892,.313,.228,.433,shirt,18,12)
 bar((0,0,1.173),(0,0,1.346),.116,skin)
 bead(0,0,1.22,.183,.156,.062,W)
 for j in range(3):bead(.006,-.222,1.045-j*.109,.019,.022,.018,'fff1c6',7,5)
 if prop in ['apron','pass','coat']:
  for j in [-1,1]:bar((j*.14,-.159,1.201),(j*.087,-.226,1.004),.024,cream)
  if prop=='apron':
   brick(0,-.19,.864,.41,.104,.518,teal,.046);brick(0,-.251,.817,.242,.025,.136,'5db6a0',.01)
   brick(0,-.263,1.022,.246,.024,.072,cream,.009)
  else:
   brick(0,-.22,.941,.165,.043,.198,W,.013);brick(0,-.246,.99,.156,.01,.047,teal)
   brick(0,-.246,.919,.111,.009,.017,ink)
 if prop in ['bag','trail']:
  brick(0,.201,.956,.499,.285,.651,'265978' if prop=='bag' else '8d4b32',.122)
  brick(0,.356,.848,.411,.139,.286,'327b8c' if prop=='bag' else 'b9734b',.053)
  brick(0,.429,.872,.386,.02,.016,cream)
  brick(0,.363,1.102,.174,.046,.047,cream)
  for j in [-1,1]:
   curve([(j*.168,.14,1.126),(j*.193,0,1.23),(j*.201,-.18,1.129),(j*.224,-.183,.834),(j*.227,.113,.74)],.031,deep)
 part('head',(0,0,1.304))
 # round cheeks and a turned fringe
 bead(0,0,1.646,.387,.361,.412,skin,23,15)
 bead(0,.06,1.746,.403,.368,.384,hair,24,12)
 bead(-.137,-.154,1.928,.271,.169,.169,hair,15)
 bead(.134,-.166,1.927,.214,.163,.142,hair,16)
 if not male:
  if v in (0,1,3):bead(.104,.245,2.021,.215,.192,.207,hair,16);bead(.071,.276,1.965,.177,.183,.118,rose)
  else:
   for j in [-1,1]:bead(j*.319,.172,1.587,.117,.196,.321,hair)
 else:
  for j in range(4):bead(-.25+j*.15,-.184,1.968+.04*sin(j),.126,.114,.104,hair)
 for j in [-1,1]:
  bead(.37*j,0,1.615,.066,.065,.092,skin,10)
  part('eyes',(0,-.345,1.67),'head')
  bead(.139*j,-.345,1.67,.037,.025,.053,'242833',12)
  bead(.135*j,-.362,1.691,.013,.013,.016,'fffce9',8,5)
  part('head')
  curve([(.093*j,-.327,1.758),(.143*j,-.308,1.779),(.189*j,-.285,1.771)],.013,hair)
  bead(.215*j,-.29,1.565,.065,.028,.029,'d77963',10,5)
  up= j==(1 if rot<0 else -1)
  el=(j*.325,-.173,.884 if not up else .971)
  hand=(j*.221,-.392,1.01) if not up else (j*.322,-.427,1.259)
  if up:part('arm',(j*.198,-.045,1.128))
  else:part()
  bar((j*.198,-.045,1.128),el,.108,shirt,.088)
  if up:part('hand',el,'arm')
  bead(*el,.091,.097,.095,shirt,10,6)
  bar(el,hand,.093,shirt,.079);bead(*hand,.082,.096,.094,skin,11,7)
  bead(hand[0]-.047*j,hand[1]+.009,hand[2]+.052,.044,.052,.053,skin,8,5)
  part('head')
 if prop=='earphones':
  pts=[(.438*cos(a),.01,1.638+.565*sin(a)) for a in np.linspace(0,pi,19)]
  curve(pts,.035,ink)
  for j in [-1,1]:bead(.421*j,0,1.641,.093,.153,.175,ink);bead(.474*j,0,1.65,.049,.124,.131,shirt)
 if prop in ['cap','trail','coach']:
  bead(0,.006,2.014,.422,.363,.233,shirt,16);bead(0,-.318,1.986,.36,.235,.044,shirt,18)
  bead(0,-.331,2.111,.07,.043,.068,W)
 if prop=='scarf':
  part()
  bead(0,0,1.234,.278,.22,.111,red);brick(-.108,-.208,1.044,.121,.059,.34,'e8542a',.028)
 part('head')
 bead(0,-.362,1.595,.03,.022,.029,skin,10,6)
 part('smile',(0,-.346,1.513),'head')
 curve([(-.073,-.328,1.524),(-.034,-.341,1.505),(0,-.342,1.501),(.037,-.34,1.506),(.068,-.33,1.526)],.012,'783e34')
 if animate:
  # A nested mouth surface is hidden in the rest pose, so the smile and
  # the speech aperture never overlap. The browser scales it by the
  # recorded speech envelope, including silence within the same line.
  part('voice',(0,-.36,1.516),'head')
  bead(0,-.358,1.516,.063,.013,.049,'622e2a',18,10)
  bead(0,-.37,1.498,.038,.006,.014,'de8174',14,7)
  part()
def pair(ax=-.94,ay=-1.07,bx=1.007,by=-.762,ac='e99b33',bc='147f7a',a='bag',b='pass',ka=1.074,kb=1.109):
 actor(0,ax,ay,.799 if ax<bx else -.763,ac,ka,a);actor(1,bx,by,-.782 if ax<bx else .794,bc,kb,b)
def wall(c='c5dcca',h=3.54):
 G('wall')
 box(0,2.202,h/2,7.88,.231,h,c,.083)
 box(0,2.166,.246,7.901,.28,.476,'965733',.03)
 box(0,2.136,.474,7.914,.34,.074,'efb875',.023)
 box(0,2.184,h+.01,7.985,.364,.159,wood,.047)
 for j in [-1,1]:
  box(3.86*j,2.172,h*.5,.167,.316,h,wood,.038)
  box(3.85*j,2.002,h*.5,.092,.034,h-.061,oak,.013)
def window(x,y,z,w,h,c='77bacc',sill=True):
 box(x,y,z,w,.085,h,'fceace',.029)
 for i in range(2):
  for j in range(2):
   xx=x+(.5-i)*(w*.48);zz=z+(.5-j)*h*.482
   box(xx,y-.052,zz,w*.457,.045,h*.437,c if j==1 else 'a6ddea')
   beam((xx-.13,y-.081,zz-.149),(xx+.068,y-.081,zz+.176),.034,.009,'d6f3f0')
 if sill:box(x,y-.089,z-h/2,w+.121,.32,.093,'f0c485',.02)
def bookcase(x,y,z,w,h,rows,colors=colors):
 box(x,y+.211,z+h*.5,w+.021,.121,h,'78492e')
 for j in [-1,1]:
  box(x+j*(w*.5-.079),y,z+h*.5,.158,.514,h+.118,wood,.036)
  box(x+j*(w*.5-.079),y-.238,z+h*.5,.119,.06,h,oak,.012)
 for j in range(rows+1):
  box(x,y,z+j*h/rows,w+.014,.533,.096,oak,.022)
  if j>=rows:continue
  u=x-w*.5+.162
  while u<x+w*.5-.35:
   width=R.uniform(.112,.231);sz=R.uniform(.548,.894)*h/rows
   if u+width>x+w*.5-.146:break
   a=u+width*.5;b=z+j*h/rows+.048
   box(a,y,b+sz/2,width,.397,sz,R.choice(colors),.018)
   for yy in [.16,.79,.861]:box(a,y-.205,b+sz*yy,width*.716,.018,.024,linen)
   u+=width+.018
def warehouseLamp(x,y,z,c=teal):
 tube((x,y,z),(x,y,z+.54),.02,ink)
 cyl(x,y,z+.068,.083,.132,gold)
 cyl(x,y,z-.089,.298,.267,c,.075)
 cyl(x,y,z-.22,.29,.044,'ffda8f')
 ball(x,y,z-.229,.119,.119,.089,'fff5cc')
def archWindow(x,y,z,w,h,c):
 r=w/2
 box(x,y,z+(h-r)*.5,w,.089,h-r+.018,c)
 disc(x,y,z+h-r,r,.091,c)
 arc(x,y-.06,z+h-r,r,r,.064,oak,0,0,pi,17)
 for s in [-1,1]:
  box(x+s*r,y-.06,z+(h-r)*.5,.123,.107,h-r,oak)
  box(x+s*r*.49,y-.074,z+(h-r)*.5,.043,.051,h-r,cream)
 box(x,y-.064,z+h-r,w,.082,.061,cream)
 box(x,y-.069,z+h*.5,.041,.06,h,cream)
 box(x,y-.062,z+.2*h,w,.081,.058,cream)
 box(x,y-.06,z,w+.218,.317,.109,oak,.019)
def library():
 begin('library','wood',teal,(-.246,.418,1))
 wall('efe2b8',3.89)
 G('cue0');bookcase(-2.46,1.741,.124,2.676,3.534,4)
 bookcase(2.995,1.753,.124,1.588,3.49,4)
 G('window');archWindow(.523,1.933,.858,2.544,2.75,'93ced1')
 box(.489,1.432,.398,2.914,1.011,.692,'c98e53',.055)
 box(.502,1.43,.772,2.928,.886,.127,cream,.038);pots(1.462,1.383,.833,.847)
 G('cue2');clock(-.998,1.144,3.422,.826);bookstack(.83,1.369,.843,.814)
 G('cue1');desk(-.672,-.157,.041,4.083,.933,1.143,teal,'d6a05f')
 bookstack(-.85,-.195,1.192,.884)
 lamp(-2.368,-.143,1.191,1.21)
 cyl(-1.71,-.247,1.371,.117,.363,'ed9054')
 for i in range(5):
  t=-.128+i*.067;tube((-1.71+t*.4,-.237,1.49),(-1.71+t,-.24,1.733+R.random()*.147),.017,colors[i])
 box(.481,-.437,1.204,.47,.319,.027,'f5e8c6',.011,-.17)
 box(.489,-.486,1.22,.445,.067,.014,teal,a=-.17)
 G('cue5');box(3.074,.16,.778,1.01,.788,1.472,teal,.078)
 box(3.075,-.249,1.234,.739,.044,.22,dark,.022);box(3.075,-.273,1.148,.82,.175,.042,gold)
 sign(3.076,-.265,.784,.894,.253,'RETURN',deep,'fff3cf',5)
 bookstack(3.04,.17,1.523,.683)
 G('lamp');warehouseLamp(-2.989,.884,3.478,teal)
 G('cue0');sign(-.648,-.657,.694,1.944,.463,'LIBRARY','144b51',cream)
 G('greens');planter(-3.358,-1.22,.051,1.067)
 planter(2.704,1.124,.043,1.004)
 G('floor');box(1.174,-1.379,.046,3.30,1.446,.02,deep,.009)
 for j in range(2):
  for side in [-1,1]:
   box(1.174,-1.379+side*(.655-j*.059),.059,3.169-j*.107,.024,.006,gold)
   box(1.174+side*(1.584-j*.061),-1.379,.059,.025,1.336-j*.126,.006,gold)
 actor(0,1.173,-1.396,-1.086,'e69728',1.122,'bag',.062)
 actor(1,-.323,.602,.599,'15827c',1.134,'pass')
 shadow(-.63,-.217,.044,5.571,1.48,.36);shadow(3.108,.126,.051,1.72,1.53)
 shadow(-1.913,-.204,1.19,1.686,.828,.34)
def train():
 begin('train','stone',deep,(.35,.438,1))
 G('train')
 box(-.23,1.323,1.384,7.386,1.641,2.095,'f1e5c9',.283)
 box(-.23,.489,1.728,6.924,.071,.962,deep,.027)
 box(-.23,.475,.922,6.984,.079,.32,'147e8e',.028)
 box(-.23,.481,.706,6.973,.078,.061,saff)
 box(-.23,1.346,2.392,6.86,1.48,.204,'c1d6d9',.085)
 for j in range(7):
  x=-3.203+j*.971
  if j==4:
   for d in [-1,1]:
    box(x+d*.271,.43,1.325,.522,.11,1.921,teal,.043)
    box(x+d*.271,.363,1.738,.395,.024,.757,'8dc8d1',.01)
   continue
  box(x,.434,1.732,.824,.071,.748,'84bec7',.03)
  beam((x-.156,.389,1.436),(x+.192,.389,2.031),.045,.018,'c9e5e4')
 G('roof')
 for i in [-1,1]:
  box(3.701*i,.031,1.749,.16,.217,3.398,deep,.039)
  beam((3.701*i,.032,2.609),(2.873*i,.032,3.369),.101,.147,teal)
  box(3.701*i,.032,.278,.367,.331,.55,deep,.028)
 for i in range(10):box(-3.577+i*.793,.837,3.448,.786,1.971,.103,'2a7d80',.039)
 box(0,-.142,3.411,7.942,.133,.213,deep,.033)
 G('cue3');sign(-.048,-.235,3.227,3.213,.548,'6    OXFORD     10:15',ink,cream,3)
 G('cue3_timetable')
 clock(2.771,-.214,3.147,.997)
 # During the listening round the station badge occupies the clock mount.
 G('cue3_listening')
 cx,cy,cz=2.771,-.214,3.147
 disc(cx,cy,cz,.384,.125,ink)
 disc(cx,cy-.076,cz,.349,.025,cream)
 box(cx,cy-.103,cz+.029,.361,.056,.4,teal,.065)
 box(cx,cy-.133,cz+.081,.278,.027,.139,'e9ffff',.024)
 for d in [-1,1]:
  disc(cx+d*.104,cy-.14,cz-.093,.03,.022,cream,13)
  beam((cx+d*.087,cy-.112,cz-.139),(cx+d*.158,cy-.112,cz-.236),.05,.029,teal)
 G('cue0')
 for j in range(24):box(-3.7+j*.318,-.196,.046,.271,.105,.018,saff)
 G('cue2');bag(-2.233,-1.186,.035,.937,vivid);seat(2.558,-.615,.042,1,'bd6731')
 shadow(2.558,-.615,.046,2.596,1.265)
 pair(-1.134,-1.263,.895,-.948,'ec8749',deep,'bag','cap')

def facade(x,y,z,w,h,c,windowColor='86c4cf',door=True):
 box(x,y,z+h*.5,w,1.362,h,c,.058)
 for i in [-1,1]:
  box(x+i*(w/2-.075),y-.695,z+h*.478,.104,.127,h*.927,linen,.021)
  box(x+i*(w/2-.141),y-.741,z+h*.151,.122,.103,h*.3,cream)
 box(x,y,z+h,w+.167,1.526,.186,linen,.047)
 box(x,y-.765,z+h-.138,w+.074,.16,.098,cream)
 if door:
  box(x,y-.701,z+.821,w*.633,.17,1.639,ink,.017)
  for j in [-1,1]:
   box(x+j*w*.148,y-.818,z+.821,w*.268,.062,1.491,windowColor,.014)
   tube((x+j*.102,y-.923,z+.681),(x+j*.102,y-.923,z+1.01),.025,cream,n=8)
  box(x,y-.809,z+.087,w*.7,.28,.157,linen,.03)
 else:window(x,y-.69,z+.866,w*.789,1.274,windowColor)
 for k in [-1,1]:window(x+k*w*.213,y-.698,z+h*.702,w*.311,.601,windowColor,False)
def direction():
 begin('direction','street',blue,(.297,.471,1))
 G('cue1');facade(-2.67,1.549,.043,2.365,2.964,'be6141','56879a')
 sign(-2.678,.708,2.437,1.55,.416,'BANK','974429',cream,1)
 G('cue5');facade(.199,1.542,.044,2.668,3.757,'e1a84d','176195')
 sign(.15,.726,3.283,2.064,.406,'MUSEUM','245573',W,5)
 for side in [-1,1]:
  cyl(.193+side*1.024,.567,1.501,.094,2.87,cream,n=12)
  for h in [.178,2.943]:cyl(.193+side*1.024,.567,h,.156,.159,W,n=12)
 G('cue3');tree(3.183,1.54,.044,1.259,3);tree(2.157,1.498,.044,.926)
 seat(2.773,.527,.041,.953);bush(3.422,.303,.046,.993,'428048',True)
 G('street')
 box(0,-1.473,.045,7.972,1.841,.032,'536473')
 for i in range(9):
  x=-3.718+i*.924
  if x<-.827 or x>.732:box(x,-1.47,.065,.523,.047,.011,linen)
 for i in range(7):box(0,-.73-i*.248,.066,1.234,.129,.012,W)
 for i in [-1,1]:box(0,-1.474+i*.883,.065,7.871,.044,.013,cream)
 G('cue4');tube((-3.33,-.19,.064),(-3.33,-.19,2.476),.057,ink)
 for i in range(3):
  sign(-3.222+.105*(-1)**i,-.252,2.444-i*.312,1.184,.269,['PARK   ›','‹  BANK','MUSEUM  ›'][i],[teal,deep,blue][i],W,[3,1,5][i])
 pair(-1.262,-.703,1.181,-.417,'f4a447','25917f','bag','')
def stall(a,b,shade=teal,canvas='ed6440',width=7.13):
 G('canopy')
 for j in [-1,1]:
  box(width*.487*j,.351,1.872,.168,.165,3.677,wood,.05)
  box(width*.487*j,.351,.224,.271,.244,.415,shade,.026)
  beam((width*.487*j,.351,2.752),(width*.397*j,.351,3.55),.113,.112,oak)
 for j in range(15):
  x=(j-7)*width/15;c=canvas if j%2==0 else linen
  x1=x-width/30;x2=x+width/30
  ringmesh([[(x1,y,z-.112),(x1,y,z),(x2,y,z),(x2,y,z-.112)]for y,z in [(2.322,4.003),(.099,3.592)]],c)
  box(x,.102,3.508,width/15-.006,.186,.331,c,.064)
  disc(x,.102,3.382,width/30-.006,.175,c,16)
 G('cue0');sign(0,-.014,3.631,3.23,.536,a,shade,cream)
 G('cue4');desk(.034,.04,.04,5.07,.922,1.112,b)
def teaOrder():
 begin('teaOrder','wood',red,(-.286,.445,1))
 wall('87bdac',3.529)
 stall('LEMON   TEA','bb5831',teal)
 G('cue1');box(-2.172,1.917,1.737,2.413,.361,2.011,teal,.038)
 for j in range(3):
  box(-2.292,1.566,1.018+j*.59,1.818,.564,.071,cream,.02)
  for i in range(5):
   x=-2.985+i*.342;z=1.256+.589*j
   cyl(x,1.539,z,.132,.349,[rose,'e6ba4a',W,'b27440','207160'][(i+j)%5],.107,12)
   cyl(x,1.54,z+.183,.121,.059,ink,n=12)
 G('cue3')
 for i in range(3):
  x=.324+i*.51;z=1.187
  cyl(x,.011,z+.28,.177,.54,['ffb436','c87437','e9a728'][i],.219)
  cyl(x,.011,z+.53,.248,.07,W,n=18);cyl(x,.011,z+.28,.204,.096,teal)
  tube((x,.012,z+.53),(x+.068,.032,z+.863),.023,red,n=8)
  disc(x+.131,-.139,z+.534,.13,.044,saff,18);disc(x+.131,-.168,z+.534,.102,.022,cream,18)
 G('cue5');counterTill(-1.83,-.045,1.156,1.17)
 planter(3.092,-.937,.038,1.132);plant(-3.157,-1.298,.035,.857)
 box(2.217,1.898,1.763,1.707,.14,1.931,deep,.055)
 for i in range(4):
  box(2.169,1.772,2.239-i*.292,1.02,.025,.051,cream)
  disc(2.839,1.769,2.238-i*.292,.066,.035,[vivid,cream,gold,rose][i],12)
 G('cue2');sign(-.039,-.476,.679,2.282,.447,'S    /    M    /    L','963720',cream,2)
 actor(0,-.583,.945,.409,'eab743',1.12,'apron')
 actor(1,.913,-1.388,-1.119,'20829d',1.031,'bag')
 shadow(.031,.045,.048,6.1,1.891);shadow(.88,-.064,1.17,2.598,1.04)
def invite():
 begin('invite','grass',moss,(-.257,.454,1))
 G('cue2')
 box(0,1.453,.029,7.941,1.801,.082,'52acb3',.031)
 for j in range(42):
  x=R.uniform(-3.86,3.843);y=R.uniform(.639,2.245)
  box(x,y,.079,R.uniform(.078,.274),.019,.007,R.choice(['a4ded1','c9ede0','4598af']))
 for i in range(26):ball(-3.781+i*.301,.532,.067,.209,.231,R.uniform(.091,.246),R.choice(['858c74','d4be95','a6ab85']),8,5,True)
 G('garden')
 for x,y,s,c in [(-3.155,.397,1.43,1),(-2.064,.804,1.055,3),(2.011,1.158,1.041,0),(3.099,.603,1.507,0)]:tree(x,y,.063,s,c)
 G('cue0');seat(-2.938,-.511,.07,.951,'b65430')
 bush(3.418,-.485,.045,.87,leaf,True);bush(-3.534,-1.498,.047,.78,leaf,True)
 G('cue4')
 box(2.271,-1.445,.06,2.692,1.60,.052,'e46447',.024)
 for j in range(9):
  for i in range(5):
   if (i+j)%2:box(1.081+j*.298,-2.071+i*.311,.092,.292,.305,.009,linen)
 crate(2.688,-1.017,.1,1.065,.754,.592,'c18841')
 arc(2.678,-1.017,.622,.502,.462,.05,wood,0,0,pi,15)
 for i in range(7):ball(2.381+(i%3)*.321,-1.222+i//3*.291,.698,.148,.149,.164,[red,moss,saff][i%3],9,6)
 for j in range(3):box(1.622,-1.763,.157+j*.078,.477,.472,.075,[cream,leaf,oak][j],.034,.074)
 G('cue5')
 for i in range(2):
  x=-.643+i*1.145;ball(x,1.656,.214,.235,.127,.115,W);ball(x+.132,1.656,.346,.081,.085,.1,cream);ball(x+.217,1.635,.344,.085,.048,.037,orange)
 pair(-1.046,-1.114,.671,-.317,'c9553d',teal,'','cap')
def artStudio():
 begin('artStudio','wood',blue,(.292,.431,1))
 wall('e8c991',3.71)
 G('window');archWindow(-2.241,1.964,.688,2.237,2.859,'84bfcc')
 G('cue2')
 for side in [-1,1]:
  beam((1.646+side*.926,.762,.038),(1.646+side*.182,1.161,3.638),.127,.132,wood)
 box(1.646,1.102,2.263,2.544,.16,2.063,oak,.039);box(1.646,1.004,2.263,2.412,.052,1.94,'e7edc9',.015)
 disc(2.312,.956,2.797,.281,.038,'f7ac42',24)
 for i in range(12):
  x=1.153+R.uniform(-.412,.995);z=1.89+R.random()*1.161
  tube((1.452,.92,1.336),(x,.929,z),.052,walnut,.011,7)
  disc(x,.908,z,R.uniform(.112,.265),.046,R.choice(['eb8457','d75d3c','e7b83a']),12)
 box(1.645,.827,1.253,2.906,.506,.149,wood,.025)
 G('cue5');desk(-2.716,.266,.033,2.201,1.031,1.034,teal);cyl(-2.68,.079,1.336,.211,.472,blue,.256,16)
 for i in range(8):
  x=-2.84+i*.046
  tube((x,.081,1.493),(x+(x+2.67)*.97,.102,2.098-.107*(i%3)),.026,oak,n=7)
  ball(x+(x+2.67)*.97,.102,2.139-.107*(i%3),.036,.046,.13,colors[i])
 G('cue3')
 for j in range(5):
  x=-3.573+j*.392
  cyl(x,.552,1.296,.157,.394,colors[j],.151,12);cyl(x,.552,1.511,.162,.07,cream,n=12)
 G('cue0');sign(-2.717,-.306,.661,1.903,.404,'ART STUDIO',deep,cream)
 G('plants');planter(3.34,-.934,.033,1.335);pots(-3.436,.096,1.093,.792)
 pair(-1.196,-1.263,.792,-.863,'2688a5','ed8845','pass','apron')
def airport():
 begin('airport','stone',deep,(-.223,.437,1))
 G('runway')
 for j in range(6):window(-3.226+j*1.293,2.121,1.811,1.307,3.481,'69b8d0',False)
 for i in range(6):
  box(-3.217+i*1.282,2.016,1.012,1.221,.044,.363,'8199a6')
  box(-3.189+i*1.282,1.99,1.02,.61,.012,.023,W)
 G('cue0')
 # Aircraft in profile at a glass concourse.
 ball(-.77,1.774,2.011,2.492,.263,.338,W,24,11)
 for i in range(13):disc(-2.148+i*.25,1.528,2.082,.048,.026,deep,10)
 geo([(-2.123,1.694,2.186),(-2.791,1.694,3.014),(-3.178,1.694,3.051),(-2.87,1.694,2.037)],[(0,1,2,3),(3,2,1,0)],blue)
 geo([(-.27,1.491,1.982),(-1.492,.513,1.691),(-1.797,.551,1.713),(-.883,1.512,2.023)],[(0,1,2,3),(3,2,1,0)],'cadade')
 tube((-1.513,.999,1.643),(-.83,.999,1.643),.174,blue,n=15)
 G('cue1')
 for x in [1.21,3.528]:box(x,1.648,1.878,.134,.141,3.746,ink,.022)
 sign(2.379,1.547,3.312,2.734,.888,'GATE  12',deep,'fff1a5',1)
 sign(2.379,1.558,2.703,2.61,.306,'SEATTLE    •    ON TIME',jade,W,3)
 G('cue3');desk(2.427,.53,.043,2.159,.763,1.11,'266285',W)
 counterTill(2.771,.454,1.19,.912)
 G('cue5');box(-3.378,.259,.621,.763,.61,1.181,'749eb1',.066)
 box(-3.378,.334,1.311,.843,.79,.17,'cde1e5',.067);arc(-3.376,.309,1.386,.132,.209,.044,deep,0,0,pi,11)
 G('cue2');bag(-2.06,-1.364,.043,.946,'ce623c')
 pair(-.981,-1.042,.994,-.513,teal,deep,'bag','pass')
def market():
 begin('market','stone',jade,(.309,.432,1))
 stall('FARM   MARKET','c27137','145948','32905e',7.417)
 G('cue1');box(0,2.081,1.185,7.127,.237,2.373,'8a5735',.048)
 for i in range(14):box(-3.33+i*.51,1.943,1.195,.489,.115,2.36,'c18852')
 for l in range(2):
  box(0,1.698,.776+l*.849,7.01,.71,.123,oak,.019)
  for j in range(7):
   x=-3+j
   for i in range(3):
    cyl(x+(i-1)*.284,1.654,1.047+l*.854,.12,.443,[teal,moss,'dcb342','b34628'][(l+j)%4],.101,10)
    cyl(x+(i-1)*.284,1.654,1.284+l*.854,.103,.058,cream,n=9)
 def fruit(x,y,z,c,kind=0):
  crate(x,y,z,1.096,.754,.271)
  for i in range(8):
   u=x+.294*(i%3-1)+R.uniform(-.045,.045);v=y+(.147 if i//3 else -.147);h=z+(.426 if i>=6 else .276)
   ball(u,v,h,.158,.153,.138,c,9,6)
   if kind:ball(u+.052,v,h+.133,.079,.049,.043,leaf,7,5)
 for i,c in enumerate(['dd7132','ffa571','be3622','92b848']):
  G(['produce','cue0','cue2','produce'][i]);fruit(-1.816+i*1.226,.031,1.18,c,i<2)
 G('cue3');fruit(3.029,-1.124,.078,'e84725',1);fruit(-3.19,.094,.057,'d68e30')
 G('cue1');sign(-.47,-.479,.702,1.571,.431,'$3 / lb',deep,cream,1)
 actor(1,-.883,1.012,.21,'d99735',1.117,'apron')
 actor(0,1.562,-1.416,-1.049,'cf6537',1.07,'bag')
 shadow(.028,.011,.051,6.667,1.441,.423)
def sportball(x,y,z,r=.348):
 ball(x,y,z,r,r,r,'e5732a',21,14)
 for a in [0,pi/2]:arc(x,y,z,r*1.008,r*1.008,r*.034,'623d30',a,0,tau,22)
 path([(x+r*cos(t),y+r*sin(t),z)for t in np.linspace(0,tau,21)],r*.031,'623d30')
def basketball():
 begin('basketball','grass','2d7c81',(.253,.476,1.0))
 G('court')
 box(.032,-.436,.044,7.863,3.833,.077,'3b9394',.025)
 box(-.168,-1.036,.089,7.349,2.32,.02,'d78952')
 for s in [-1,1]:
  box(-.198,-.447+s*1.718,.089,7.453,.043,.018,W)
  box(-.188+s*3.689,-.447,.091,.049,3.467,.021,W)
 box(-.209,-.437,.107,.073,3.47,.028,W)
 def floorArc(x,y,r,a,b):
  path([(x+r*cos(t),y+r*sin(t),.119) for t in np.linspace(a,b,39)],.021,linen,6)
 floorArc(-.198,-.455,.855,0,tau);floorArc(3.467,-.439,1.708,pi/2,pi*1.5)
 G('park')
 for i in range(9):box(-3.726+i*.927,1.799,.782,.053,.05,1.513,teal)
 for h in [.107,.73,1.532]:box(0,1.75,h,7.58,.08,.059,'295d67')
 tree(-3.169,1.345,.04,1.357);tree(-1.841,1.716,.042,.986,3);tree(3.317,1.587,.033,.986)
 seat(-2.723,.479,.083,.83);bush(2.079,1.288,.035,.853,'3e8a58',True)
 G('cue4')
 cyl(2.425,.505,1.617,.073,3.073,deep)
 cyl(2.427,.51,.187,.254,.168,'bfd0c8')
 box(2.431,.354,3.081,2.161,.153,1.421,W,.061)
 box(2.431,.271,3.045,1.994,.02,1.269,'5ab7be')
 box(2.431,.249,2.874,.946,.024,.751,orange)
 box(2.431,.231,2.873,.812,.022,.642,W)
 path([(2.431+.41*cos(t),-.237+.41*sin(t),2.684)for t in np.linspace(0,tau,27)],.039,vivid)
 for a in np.linspace(0,tau,13)[:-1]:
  for j in [-1,1]:
   tube((2.431+.405*cos(a),-.237+.405*sin(a),2.662),(2.43+.253*cos(a+j*.62),-.237+.249*sin(a+j*.62),2.175),.011,W,n=5)
 G('cue5');sportball(.537,-1.586,.468,.352)
 actor(0,-1.061,-1.119,.795,'2877bd',1.083,'',.115)
 actor(1,.828,-.35,-.871,'23579d',1.182,'coach',.115)
def tent():
 begin('tent','grass','477354',(-.326,.446,1))
 G('cue2');box(-3.149,.01,.057,1.589,4.748,.069,'49a8b6')
 for i in range(31):
  box(-3.86+R.random()*1.414,R.uniform(-2.284,2.281),.098,.028,.061+.386*R.random(),.009,'a1e2d6')
 for i in range(16):
  ball(-2.331,-2.212+i*.286,.122,.167,.171,.149,'aa9f8b' if i%2 else '697d76',8,5,True)
 G('cue3')
 for x,y,k in [(-2.26,1.686,1.37),(-1.15,1.626,.904),(2.96,1.801,1.36),(3.699,.615,.81)]:pine(x,y,.08,k)
 G('cue0');box(1.155,.824,.148,3.238,2.589,.156,'7d8460',.063)
 for j in [-1,1]:
  beam((1.15+j*1.641,.854,.246),(1.15,.854,2.632),.097,2.787,'e49e32')
  beam((1.15+j*1.692,-.557,.181),(1.15,-.557,2.688),.086,.085,'27515a')
  tube((1.15,-.49,2.54),(1.155+2.098*j,-1.164,.117),.014,linen)
 geo([(-.474,-.535,.232),(1.154,-.535,2.589),(2.755,-.535,.232)],[(0,1,2),(2,1,0)],'f2bd52')
 geo([(.284,-.561,.248),(1.147,-.561,2.285),(1.991,-.561,.248)],[(0,1,2),(2,1,0)],'244651')
 G('cue5');bag(3.323,-1.419,.053,.916,teal)
 for i in range(4):
  tube((1.623,-1.657+i*.102,.141),(2.548,-1.336+i*.11,.141),.051,'adbec0',n=7)
 pair(-1.509,-.378,.093,-1.601,'d47624','1c6963','trail','bag')
def hotel():
 begin('hotel','stone',deep,(.299,.413,1))
 wall('eecb92',3.91)
 G('cue5')
 for j in range(2):
  x=-2.701+j*2.004
  box(x,1.989,1.652,1.806,.237,3.269,walnut,.043)
  for t in [-1,1]:
   box(x+.381*t,1.815,1.578,.737,.08,2.879,'b0c3c4',.031)
   box(x+.381*t,1.772,2.077,.636,.016,.091,linen)
   box(x+.381*t,1.772,1.284,.636,.016,.052,'899ba2')
  sign(x,1.822,3.044,1.49,.349,['LOBBY','↑  POOL'][j],deep if j==0 else jade,cream,j*5)
 G('cue1');sign(1.966,1.847,3.17,2.575,.557,'SEAVIEW',teal,'ffe2a1',1)
 for j in range(5):paintStar(1.33+j*.311,1.825,2.599,.111,gold)
 G('cue3');desk(2.998,.117,.044,1.747,.861,1.226,'855239',cream)
 lamp(2.763,.141,1.292,.85)
 for j in range(3):
  box(3.5,.042,1.354+j*.132,.453,.364,.12,'e8faf7',.052)
 planter(-3.485,-.243,.037,1.311)
 G('cue0');bag(-1.953,-1.481,.046,.923,'c86842')
 pair(-.837,-.895,1.233,-.37,'288978','264263','bag','pass')
def robotLab():
 begin('robotLab','stone',deep,(.332,.49,1))
 wall('bccddc',3.694)
 G('equipment');box(-.054,1.977,2.193,3.831,.18,2.041,ink,.081)
 box(-.054,1.85,2.209,3.594,.094,1.779,'133e53',.03)
 for j in range(13):
  x=-1.642+j*.264;box(x,1.785,2.137,.013,.014,1.484,'216076')
 for j in range(6):box(-.054,1.783,1.428+j*.246,3.261,.02,.013,'216076')
 for x in [-.591,.635]:disc(x,1.762,1.962,.185,.049,mint,16)
 box(.013,1.735,2.204,1.627,.065,.243,ice,.022);box(.023,1.721,2.447,1.088,.07,.343,mint)
 sign(0,1.764,3.294,2.62,.402,'ROBOTICS  LAB',deep,ice)
 for s in [-1,1]:
  box(2.786*s,1.891,1.887,1.396,.379,3.07,blue,.056)
  for i in range(7):
   box(2.786*s,1.616,.64+.388*i,1.377,.247,.327,'eae7d3',.05)
   box(2.786*s,1.476,.641+.388*i,.482,.075,.062,ink,.02)
 G('cue0');box(.075,-1.098,.317,1.549,.792,.276,'dd8e29',.077)
 box(.073,-1.131,.572,1.112,.799,.367,teal,.083)
 for j in [-1,1]:
  G('cue2' if j<0 else 'cue1')
  for x in [-.403,.524]:
   disc(x,-1.078+j*.464,.36,.289,.16,'213749')
   disc(x,-1.078+j*.566,.36,.179,.06,'d8e3dc')
   disc(x,-1.078+j*.589,.36,.086,.071,'c77830')
 G('cue3')
 path([(-.32,-1.27,.656),(-.41,-1.49,.692),(-.364,-1.573,.583),(-.228,-1.586,.542)],.028,red)
 G('cue5')
 box(.096,-1.12,.936,.622,.492,.391,linen,.056)
 for x in [-.065,.234]:disc(x,-1.39,.99,.11,.092,ink);disc(x,-1.449,.99,.054,.034,'64d7e6')
 tube((.29,-1.083,1.141),(.327,-1.083,1.388),.022,ink);ball(.327,-1.083,1.391,.051,.053,.05,vivid)
 for x in [-1.418,1.418]:box(x,-1.38,.072,.364,.135,.023,saff)
 pair(-2.043,-.781,1.892,-.37,'e89228','146fc2','pass','')
 shadow(.126,-1.056,.046,2.764,1.843)
def bandRoom():
 begin('bandRoom','wood',red,(-.311,.448,1))
 wall('eed8a3',3.641)
 G('wall');box(0,1.984,2.012,7.417,.173,2.79,'2a4155',.039)
 for i in range(24):
  x=-3.438+i*.299;box(x,1.848,2.061,.109,.101,.351+abs(sin(i*2.73))*1.611,'457b89',.035)
 sign(.139,1.624,3.031,2.209,.502,'LIVE  ROOM',red,cream,1)
 G('cue4')
 disc(-.238,.657,.784,.737,.527,'bf4031')
 disc(-.238,.374,.785,.71,.043,linen)
 for j in range(12):
  a=j*pi/6;disc(-.238+.635*sin(a),.339,.785+.638*cos(a),.035,.034,ink,n=7)
 for i in [-1,1]:
  x=-.21+i*.559;cyl(x,.615,1.594,.371,.526,'ce5732')
  for h in [1.339,1.849]:cyl(x,.615,h,.382,.067,'f7e5cb')
  cyl(i*1.522,.89,1.132,.033,2.171,ink)
  cyl(i*1.522,.89,2.188,.595,.08,'d8a443',.154)
  cyl(i*1.529,.89,2.264,.09,.112,'f5c762')
 G('cue0')
 x=-3.069
 ball(x,-.443,.714,.532,.136,.567,'ac4d28',20);ball(x,-.436,1.12,.429,.139,.411,'b3562d',20)
 box(x,-.45,1.855,.186,.188,1.591,walnut,.039)
 disc(x,-.563,1.01,.191,.042,'482c26');box(x,-.597,.677,.335,.056,.076,cream)
 for i in range(5):box(x+(i-2)*.03,-.646,1.627,.008,.01,1.925,'fff2c2')
 box(x,-.438,2.681,.281,.159,.449,'ab5c2d',.039)
 G('cue2');box(3.01,-.124,.711,1.139,.847,1.344,ink,.078)
 for h in [.443,1.043]:
  disc(3.039,-.577,h,.298,.167,dark);disc(3.039,-.68,h,.143,.072,'698b95')
 pair(-1.572,-1.296,1.439,-1.041,'c84728','288a93','','earphones')

def lostFound():
 begin('lostFound','wood',teal,(.264,.413,1))
 wall('a2ccbe',3.846)
 G('storage')
 for i in range(4):
  x=-2.929+i*1.94
  box(x,1.812,1.675,1.883,.32,3.292,wood,.035)
  for j in range(3):
   box(x,1.543,.59+j*1.019,1.672,.263,.887,'826047',.024)
   box(x,1.407,.182+j*1.017,1.846,.704,.121,oak,.018)
   if i<2:bookstack(x,1.357,.255+j*1.017,1.214)
   else:
    for k in [-1,1]:
     box(x+k*.396,1.33,.511+j*1.018,.675,.467,.521,['e3ac65','a4c6c2','c65e42'][j],.037)
     box(x+k*.396,1.092,.559+j*1.018,.381,.021,.135,linen)
 G('cue0');sign(0,1.404,3.409,3.645,.556,'LOST  &  FOUND',teal,cream)
 desk(-.41,-.019,.05,4.692,1.045,.982,'365669')
 G('cue2');bag(-1.739,-.083,1.056,.954,'21644d')
 paintStar(-1.738,-.36,1.648,.233,'ffcf36')
 G('cue4');box(-.611,-.152,1.067,.447,.58,.089,red,.025,.163)
 disc(-.133,-.241,1.177,.087,.035,gold);tube((-.133,-.235,1.176),(.142,-.252,1.074),.025,bronze)
 G('cue3');planter(3.187,.37,.038,1.047);bag(-3.372,-1.121,.036,.816,blue)
 actor(0,1.693,-1.487,-1.119,'df8429',1.044)
 actor(1,-.321,.803,.477,jade,1.126,'pass')
 shadow(-.41,.035,.046,6.382,2.002)
def canteen():
 begin('canteen','stone',teal,(-.228,.459,1))
 wall('e6c584',3.871)
 G('cue3');window(2.481,1.93,2.26,2.213,2.28)
 G('counter');desk(-1.246,1.322,.049,4.651,1.16,1.261,teal,cream)
 for i in range(4):
  x=-2.926+i*1.149
  box(x,1.278,1.383,1.016,.827,.189,ink,.066);box(x,1.279,1.461,.956,.774,.098,W,.033)
  for j in range(7):ball(x+.319*cos(j*2.4),1.292+.199*sin(j*2.4),1.561,.109,.143,.102,[red,saff,leaf,wood][i],7,4)
 for x in [-3.374,-.122,.963]:box(x,1.318,2.103,.068,.07,1.526,bronze)
 box(-1.217,1.327,2.789,4.886,1.109,.128,'ef9453',.046)
 sign(-1.242,1.681,3.285,2.883,.431,'CAFETERIA',teal,cream)
 G('cue0');seat(-2.672,-.564,.037,1.157,'df8050')
 box(-2.709,-1.541,.946,1.763,.886,.111,oak,.047)
 cyl(-2.717,-1.541,.498,.073,.938,deep)
 G('cue2')
 for j in range(3):box(2.858,.362,.243+.425*j,1.576,.955,.123,blue,.036)
 for i in [-1,1]:
  for j in [-1,1]:
   disc(2.858+i*.639,.362+j*.35,.152,.122,.104,dark)
   cyl(2.858+i*.639,.362+j*.35,.777,.038,1.20,'c2d4df')
 for i in range(7):box(2.858,.362,1.197+i*.061,1.111,.71,.051,cream,.021)
 sign(2.861,-.169,.74,1.103,.308,'TRAYS',deep,W,3)
 pair(-.89,-1.352,.829,-.813,rose,teal,'bag','')
def bus():
 begin('bus','street',blue,(.319,.427,1))
 G('cue3')
 box(.08,1.338,1.689,7.458,1.648,2.591,'d64d33',.249)
 box(.089,.533,2.164,7.307,.15,1.145,deep,.059);box(0,.482,1.508,7.315,.122,.112,linen,.027)
 box(.063,1.326,3.012,7.049,1.352,.18,W,.078)
 for i in range(8):
  x=-3.107+i*.898
  box(x,.423,2.168,.733,.099,.882,'8dc7d1',.044)
  beam((x-.223,.358,1.842),(x+.19,.358,2.499),.047,.021,'cce9dc')
 for x in [-2.264,2.472]:
  disc(x,.529,.523,.49,.203,'2a3745');disc(x,.39,.526,.273,.109,'acd0cf')
  disc(x,.302,.526,.132,.059,deep)
 for x in [-1.489,-.839]:
  box(x,.361,1.527,.616,.156,2.067,deep,.039)
  box(x,.259,1.739,.448,.109,1.392,'95cfda',.039)
 sign(.222,.299,2.734,2.816,.521,'9     HARBOR',ink,'ffdf8a',3)
 G('cue1');cyl(-3.39,-.45,1.729,.058,3.343,ink);disc(-3.39,-.536,3.197,.494,.148,deep)
 disc(-3.39,-.626,3.197,.405,.05,ice)
 box(-3.39,-.693,3.202,.506,.068,.324,teal,.024)
 box(-3.39,-.735,3.249,.381,.021,.085,W)
 sign(-3.382,-.511,2.262,1.227,.354,'CITY HALL',teal,W,1)
 G('street');seat(2.579,-.767,.044,1.043,oak);bush(3.409,-1.823,.067,.65,moss,True)
 pair(-1.389,-1.486,.745,-.971,'e3a33d',blue,'bag','pass')
def sneaker(x,y,z,k,c):
 ball(x+.072*k,y,z+.165*k,.417*k,.181*k,.138*k,c,13,7)
 box(x,y,z+.226*k,.53*k,.359*k,.24*k,c,.082*k)
 box(x+.071*k,y,z+.075*k,.769*k,.38*k,.1*k,'f3efda',.04*k)
 for i in range(3):
  box(x+k*(.088+i*.067),y,z+(.347-.024*i)*k,.031*k,.26*k,.027*k,ink)
 beam((x-.145*k,y-.181*k,z+.189*k),(x+.065*k,y-.18*k,z+.269*k),.05*k,.012*k,red)
def shoes():
 begin('shoes','wood','a05538',(-.314,.451,1))
 wall('9cc6b5',3.739)
 G('cue0');sign(.105,1.704,3.311,2.837,.516,'SOLE   CLUB',ink,cream)
 for i in [-1,1]:
  for j in range(4):
   z=.491+j*.839;x=2.617*i
   box(x,1.702,z,2.116,.762,.132,oak,.03)
   for l in [-1,1]:sneaker(x+.461*l,1.582,z+.068,.966,[jade,'253c61',red,cream][j])
 G('cue5');desk(-2.56,-.603,.046,2.057,.994,1.201,teal,oak)
 for i in [-1,1]:sneaker(-2.572,-.594+i*.226,1.263,1.401,W)
 sign(-2.549,-1.175,.807,1.136,.376,'8 ½',ink,W,5)
 G('cue3')
 for j in range(4):
  box(2.69,.098,.19+j*.368,1.363,.919,.327,vivid if j%2 else blue,.055)
  box(2.69,.098,.354+j*.368,1.403,.966,.086,linen,.024)
  box(2.359,-.372,.184+j*.369,.473,.024,.122,'ffdaa7')
 seat(2.71,-1.317,.057,1.012)
 pair(-.905,-1.205,.933,-.724,'2878a8',rose,'','pass')
def bread(x,y,z,k,c='cf793a'):
 ball(x,y,z+.118*k,.275*k,.134*k,.149*k,c,11,7)
 for j in [-1,0,1]:
  beam((x+(j*.122-.047)*k,y-.092*k,z+.231*k),(x+(j*.122+.031)*k,y+.086*k,z+.231*k),.032*k,.033*k,'ffda8e')
def bakery():
 begin('bakery','wood','b2542d',(.245,.436,1))
 wall('edc18a',3.776);G('breads')
 for j in range(3):
  z=.699+.725*j
  box(-1.808,1.559,z,3.641,.916,.095,wood,.027)
  for i in range(5):bread(-3.20+i*.701,1.404,z+.082,1.171,['dc9244','a95622','de7f33'][j])
 G('cue0');sign(-1.897,1.846,3.041,2.873,.579,'BAKERY','9a4425',cream)
 G('cue4');clock(2.883,1.885,2.928,1.313)
 G('cue2');desk(-.315,.133,.039,5.061,1.147,1.153,'86422b',cream)
 x=-1.513;y=.087
 cyl(x,y,1.294,.356,.155,teal);cyl(x,y,1.438,.731,.097,'b9dbda')
 for i in range(4):cyl(x,y,1.568+.133*i,.618,.145,'f6e2b8' if not i%2 else 'b45338')
 cyl(x,y,2.048,.632,.079,'fff4da')
 for j in range(12):
  a=j*pi/6;ball(x+.475*cos(a),y+.475*sin(a),2.149,.097,.092,.121,red if j%2 else rose,9,6)
  ball(x+.479*cos(a),y+.48*sin(a),2.228,.077,.046,.043,leaf,8,5)
 G('cue1');counterTill(1.651,.068,1.231,1.119);pots(3.138,.137,.092,1.2)
 G('cue5');crate(-3.46,-1.193,.054,.911,.788,.67)
 for i in range(4):
  u=-3.702+.148*i;v=-1.38+.15*(i%2);tube((u,v,.492),(u+.14*(i-2),v,1.867-.165*(i%3)),.124,'dc913e',.07,11)
 actor(0,1.827,-1.398,-1.021,teal,1.104,'bag')
 actor(1,-.195,1.237,.475,'b98c40',1.123,'apron')
def parcel(x,y,z,w,d,h,t=0):
 box(x,y,z+h*.5,w,d,h,'d29455',.05)
 box(x,y,z+h*.5,.221,d+.014,h+.023,'efd49d')
 box(x-w*.286,y-d/2-.016,z+h*.59,w*.252,.024,h*.386,W)
 for j in range(3):box(x-w*.287,y-d*.5-.029,z+h*.59+.054*(j-1),w*.144,.014,.016,ink)
def post():
 begin('post','stone',red,(-.274,.441,1))
 wall('afced0',3.626);G('cue0')
 for j in range(3):
  box(-2.102,1.621,.207+j*.977,3.106,.687,.094,oak,.02)
  for i in range(3):parcel(-3.126+i*.982,1.611,.256+j*.977,.838,.661,.587+.12*(i%2))
 G('cue1');sign(.036,1.799,3.171,3.136,.481,'POST   OFFICE','a12e27',W)
 clock(2.967,1.768,2.793,1.285)
 G('cue2');desk(-.065,.076,.031,4.698,1.115,1.123,'315678')
 box(-1.413,.003,1.293,1.371,.835,.237,ink,.058)
 box(-1.413,-.035,1.427,1.301,.824,.081,W,.025)
 parcel(-1.433,-.026,1.476,1.197,.716,.729)
 G('cue5');counterTill(1.707,-.051,1.174,1.062)
 box(.089,-.313,1.197,.409,.345,.029,W,.009,.142)
 G('mail');box(3.187,.076,.862,1.11,.849,1.643,red,.118)
 box(3.177,-.368,1.321,.804,.07,.185,ink,.029);sign(3.19,-.394,.867,.857,.354,'MAIL','a02f22',linen,0)
 planter(-3.331,-.631,.039,1.174)
 actor(1,-.214,1.071,.288,blue,1.163,'pass')
 actor(0,.933,-1.284,-1.126,'d78534',1.049,'bag')

def cinema():
 begin('cinema','carpet','9d3625',(.341,.466,1))
 wall(ink,3.892)
 G('drapes')
 for s in [-1,1]:
  for i in range(6):
   x=s*(2.28+.254*i)
   cyl(x,1.924,1.984,.174,3.751,'9b2b28' if i%2 else 'b6362c',n=12)
   cyl(x,1.912,.28,.184,.086,gold,n=11)
 G('cue0')
 box(0,1.982,2.011,4.436,.112,2.314,'f4daa5',.05)
 box(0,1.918,2.011,4.171,.067,2.11,'23405e')
 disc(.164,1.871,2.123,.701,.057,'ffde8d')
 # A retro space adventure poster, built from raised shapes
 for i in range(26):paintStar(R.uniform(-1.913,1.95),1.8,R.uniform(1.194,2.873),.043+.043*R.random(),cream)
 for x in [-1.47,-.62,.23,.99,1.54]:
  geo([(x-.722,1.826,1.041),(x,1.826,R.uniform(1.724,2.351)),(x+.694,1.826,1.041)],[(0,1,2),(2,1,0)],'338384')
 sign(0,1.352,3.438,3.294,.564,'C I N E M A',red,'fff0c8',2)
 for i in range(22):disc(-3.455+i*.329,1.271,3.787,.054,.059,'fff3b0',9)
 G('cue5')
 for x in [-3.347,-2.39,1.963,2.902]:
  for i in range(2):
   y=.691-i*1.165
   box(x,y,.511,.889,.834,.272,red,.107)
   box(x,y+.369,.873,.866,.241,1.012,'ae3834',.094)
   for s in [-1,1]:box(x+s*.382,y,.579,.11,.786,.456,deep,.032)
   cyl(x,y,.231,.115,.413,dark,n=11)
 sign(2.875,-1.129,.549,.979,.327,'ROW   5',ink,gold,5)
 pair(-.941,-1.137,.813,-.701,'ed933b','218e8f','bag','pass')
def museum():
 begin('museum','stone','98663c',(-.322,.407,1))
 wall('d1b484',3.989)
 G('gallery')
 for x in [-3.493,-.669,3.492]:
  cyl(x,1.572,1.949,.202,3.548,'efe1c5',n=14)
  for h in [.196,.408,3.636,3.82]:box(x,1.562,h,.702 if h in [.196,3.82] else .587,.658,.185,'eddbb8',.032)
 G('cue3')
 box(1.471,1.928,2.024,3.033,.261,2.317,walnut,.039);box(1.471,1.777,2.029,2.806,.074,2.091,'81bdc3')
 for i in range(10):
  y=.847+i*.25;x=.82+.235*sin(i)
  geo([(.097,1.724,y),(x+.115,1.724,y),(x+.194,1.724,y+.253),(.097,1.724,y+.253)],[(0,1,2,3),(3,2,1,0)],'ded79a')
 disc(1.109,1.681,2.213,.098,.037,red,11)
 sign(1.433,1.657,3.181,2.107,.379,'OLD  HARBOR',deep,cream,3)
 G('cue0')
 x=-2.374;y=-.089
 box(x,y,.747,1.567,1.427,1.401,'e0c492',.062)
 box(x,y,1.447,1.708,1.613,.132,walnut,.041)
 sign(x,y-.736,.788,1.133,.311,'PORCELAIN',deep,cream,0)
 rings=[(.353,.108,deep),(.519,.23,W),(.676,.36,'eadcbd'),(.721,.442,W),(.663,.594,W),(.519,.729,W),(.269,.819,W),(.232,1.096,W),(.387,1.172,W)]
 for j,((r,h,c),(r2,h2,c2)) in enumerate(zip(rings,rings[1:])):
  cyl(x,y,1.524+h2+h, r,2*(h2-h),'286fa3' if j in [0,4,7] else c,r2,28)
 cyl(x,y,3.874,.397,.042,deep,n=24)
 for t in np.linspace(0,tau,12)[:-1]:
  ball(x+.7*cos(t),y+.7*sin(t),2.412,.042,.086,.167,'1778a9',8,5,False,t)
 G('cue1')
 for u in [-3.53,-1.427]:
  cyl(u,-1.225,.527,.045,.975,gold);cyl(u,-1.225,.091,.181,.113,walnut)
  ball(u,-1.225,1.034,.077,.078,.088,gold)
 path([(-3.53+2.103*j/10,-1.225,.977-.276*sin(j*pi/10))for j in range(11)],.039,red)
 pair(-.172,-1.302,1.646,-.639,'31898e','da7844','bag','pass')
def skate():
 begin('skate','snow',deep,(.323,.446,1))
 G('ice')
 for i in range(68):
  box(R.uniform(-3.666,3.671),R.uniform(-2.372,2.287),.015,.189+R.random()*.383,.023,.005,'b4dbe2',a=.209)
 G('lockers')
 for i in range(6):
  x=-3.447+i*.826
  box(x,1.843,1.629,.796,.806,3.236,'236399' if i%2 else '257d9d',.043)
  for h in [.84,2.334]:
   box(x,1.418,h,.677,.062,1.333,'65b2c1',.021)
   box(x-.23,1.367,h,.05,.054,.246,ink,.022)
   for j in range(3):box(x,1.37,h+.271+j*.101,.419,.033,.031,deep)
 G('cue1');sign(-1.381,1.327,3.036,2.213,.484,'ICE  RINK',blue,W,1)
 G('cue3');clock(2.709,1.826,2.721,1.077);cyl(2.711,2,1.449,.077,2.767,ink)
 G('cue5');seat(2.504,.283,.041,1.241,red)
 G('cue0');desk(-2.854,.012,.032,1.983,1.051,1.039,teal)
 for s in [-1,1]:
  x=-2.854;y=.063+.242*s
  sneaker(x,y,1.271,1.274,W);box(x,y,1.173,.931,.041,.15,'697e8f',.01)
 sign(-2.854,-.559,.618,1.348,.354,'RENTALS',ink,cream,0)
 pair(-.966,-1.385,1.107,-.866,'e88d27','1e6b89','scarf','coach')
def coral(x,y,z,k,c):
 for i in range(5):
  a=i*2.399;h=R.uniform(.366,.762)*k;X=x+.278*k*cos(a);Y=y+.278*k*sin(a)
  tube((x,y,z),(X,Y,z+h),.076*k,c,.046*k,7)
  for s in [-1,1]:
   p=(X+s*.123*k,Y,z+h+.125*k);tube((X,Y,z+h*.771),p,.053*k,c,.032*k,7);ball(*p,.041*k,.04*k,.046*k,c,6,4)
def aquarium():
 begin('aquarium','stone',deep,(-.199,.416,1))
 G('tank');box(0,1.996,1.99,7.873,.623,3.887,deep,.171)
 box(0,1.667,2.019,7.569,.172,3.496,'247b98',.076)
 for i in range(19):
  x=-3.55+i*.389
  box(x,1.572,3.566,.407,.063,.231+R.random()*.291,'399ab1')
  disc(x,1.496,.942+R.random()*2.509,.057*R.random()+.018,.026,'a4ded5',10)
 box(0,.941,.303,7.819,1.231,.533,deep,.096)
 box(0,.939,.611,7.723,1.257,.073,'53c6bf',.021)
 for i in [-1,1]:
  box(i*3.795,1.119,2.127,.253,1.194,3.321,teal,.112)
  for j in range(4):coral(i*(3.187-.402*j),.891,.676,.799+R.random()*.787,[vivid,'e9b958','60ba88','ec8b71'][j])
 G('cue0')
 x=.219;y=.979;z=2.86
 ball(x,y,z,1.084,.553,.489,'7baf54',22,12)
 ball(x,y,z+.124,1.048,.577,.439,'34755b',20,11)
 for i in range(5):ball(x-.651+.322*i,y-.477+.224*((i-2)*.451)**2,z+.242,.161,.125,.191,'509458',8,5,True)
 ball(x-1.089,y-.151,z+.035,.317,.344,.284,'9fc45a')
 ball(x-1.237,y-.446,z+.086,.049,.028,.057,dark)
 for side in [-1,1]:
  ball(x+.761*side,y-.351,z-.279,.434,.277,.148,'86aa4f',12,8,False,.466*side)
 for i in range(9):
  x=R.uniform(-3.369,3.425);z=R.uniform(1.664,3.424)
  if abs(x)<1.61 and z>2.041:continue
  c=R.choice([saff,orange,'a2dddb'])
  ball(x,1.124,z,.246,.093,.159,c)
  geo([(x+.12,1.122,z),(x+.338,1.118,z+.139),(x+.338,1.109,z-.143)],[(0,1,2),(0,2,1)],c)
  disc(x-.108,1.024,z+.014,.026,.021,ink,7)
 G('cue3');sign(2.947,.294,.332,1.729,.336,'FEEDING  3:00',teal,W,3)
 pair(-1.682,-1.183,1.255,-1.164,'da753d',teal,'bag','pass',1.036,1.079)
def beach():
 begin('beach','sand',teal,(.243,.479,1))
 G('cue5')
 box(0,1.408,.055,7.943,1.913,.119,'48b3bd',.043)
 for i in range(31):
  x=-3.739+i*.248;ball(x,.42+.071*sin(i*.81),.121,.226,.114,.069,'e3f8eb',8,4)
  box(x,R.uniform(.607,2.331),.12,.314,.021,.012,'c4ebdb')
 for i in range(14):
  a=i*2.4;ball(2.553+.901*cos(a),1.263+.621*sin(a),.187,.44,.371,.322,'9f8566' if i%3 else 'c9a273',8,5,True)
 for j in range(5):cyl(2.526,1.287,.52+j*.51,.644-j*.056,.514,W if j%2==0 else red,.591-j*.056,22)
 cyl(2.526,1.287,2.862,.661,.185,deep)
 cyl(2.526,1.287,3.21,.446,.567,'ffe795',n=12)
 for i in range(8):
  a=i*pi/4;cyl(2.526+.422*cos(a),1.287+.422*sin(a),3.216,.027,.551,deep,n=6)
 cyl(2.526,1.287,3.622,.639,.385,red,.089,12)
 cyl(2.526,1.287,3.905,.034,.239,deep)
 G('cue1');desk(-2.804,-.223,.037,2.162,1.109,.858,teal)
 sign(-2.806,-.837,.607,1.757,.299,'CLEAN UP',teal,W,1)
 for i,c in enumerate([blue,moss]):
  G('cue3' if i else 'cue2')
  x=-3.292+i*.877
  cyl(x,-.202,1.263,.289,.699,c,.358,16);cyl(x,-.202,1.614,.371,.067,deep,n=16)
  for j in range(3):
   u=x-.166+j*.151;v=-.27+j*.064
   cyl(u,v,1.716,.095,.286,['94dfe2','b5cccb'][i],n=10)
   if not i:cyl(u,v,1.913,.047,.138,teal,n=8)
 pair(-.952,-1.098,1.189,-.918,'ed8a2c',jade,'cap','pass')
def garden():
 begin('garden','grass',jade,(-.273,.464,1))
 G('fence')
 for i in range(24):
  x=-3.794+i*.332;box(x,1.904,.728,.274,.102,1.386,'e5bf82',.028)
 for z in [.382,1.153]:box(0,1.781,z,7.842,.089,.102,'b8854a')
 tree(2.979,1.418,.047,1.457,0);tree(-3.051,1.333,.051,1.247,3)
 G('cue1')
 for row in range(2):
  x=-2.763+row*5.602
  box(x,-.846,.178,1.986,2.662,.317,wood,.037)
  box(x,-.842,.321,1.782,2.52,.078,'85563b',.021)
  for i in range(6):
   u=x+(.438 if i%2 else -.438);v=-1.726+i//2*.903
   if not row:
    tube((u,v,.352),(u,v,1.527),.029,walnut)
    bush(u,v,.478,.986,moss);bush(u,v,.97,.702,moss)
    for k in range(5):
     ball(u+.282*cos(k*2.37),v+.289*sin(k*2.37),.628+.143*k,.093,.089,.101,red if k%2 else vivid,8,5)
   else:bush(u,v,.343,.688,leaf,True)
 G('cue5')
 cyl(.598,1.155,.446,.353,.738,teal,.337,16)
 arc(.598,1.155,.781,.248,.372,.037,teal,0,0,pi,11)
 tube((.371,1.148,.318),(-.186,1.172,.877),.096,teal,.07)
 G('cue4')
 box(-.833,1.053,.225,.335,.099,.4,'5b6a65',.024)
 tube((-.833,1.053,.287),(-.692,1.057,1.626),.038,oak)
 box(-.697,1.042,1.632,.418,.096,.117,wood,.032)
 pair(-.828,-.447,1.021,-1.287,'247c97','e38641','cap','apron')

def observatory():
 begin('observatory','stone',deep,(.276,.416,1))
 G('sky')
 box(0,2.013,2.116,7.874,.282,4.187,'153457',.125)
 for i in range(87):
  x,y=R.uniform(-3.765,3.788),R.uniform(.443,4.027)
  if (x-2.313)**2+(y-3.207)**2<.846:continue
  if i%4:disc(x,1.823,y,R.uniform(.011,.034),.035,W,7)
  else:paintStar(x,1.824,y,R.uniform(.038,.084),'fcdf8b')
 G('cue3');disc(2.319,1.779,3.184,.787,.079,'f8eabd',35)
 for i in range(15):
  a=2.317*i;r=.653*R.random();disc(2.319+r*cos(a),1.715,3.184+r*sin(a),R.uniform(.036,.127),.033,'e2c893',11)
 G('rail')
 for j in range(16):box(-3.656+j*.491,1.316,.591,.054,.058,1.113,'759895')
 box(0,1.309,1.126,7.56,.077,.072,ice)
 G('cue0')
 for i in [-1,0,1]:
  tube((-.086,.346,1.932),(-.088+i*.85,.643 if i else -.334,.09),.064,deep,.039)
 a=Vector((-.877,.32,1.432));u=Vector((1.956,0,1.019))
 tube(a,a+u,.261,'ded8c7',.371,22)
 for t in [.016,.411,.92,1]:
  tube(a+u*(t-.044),a+u*t,.286+.122*t,ink,n=22)
 tube(a+u,a+u*1.014,.322,'4d8fab',n=21)
 tube(a-u*.189,a,.104,'264359',n=12)
 G('cue2');disc(-.109,.025,1.809,.145,.231,gold);disc(-.109,-.116,1.81,.094,.092,walnut)
 G('cue5');box(-3.042,-.824,.614,1.067,.715,1.154,blue,.078)
 box(-3.042,-.824,1.495,.732,.414,.543,ink,.059)
 disc(-3.044,-1.124,1.476,.189,.332,deep);disc(-3.044,-1.307,1.475,.153,.046,'539db3')
 pair(-1.742,-.659,1.744,-1.139,'d35d39','238175','scarf','bag')
def radio():
 begin('radio','wood',ink,(-.211,.403,1))
 wall('42566e',3.786);G('tiles')
 for j in range(14):
  for i in range(3):
   x=-3.49+j*.54;z=.913+i*.997
   box(x,1.926,z,.493,.316,.919,['2a435f','1b3a55','596775'][(i+j)%3],.073)
 G('cue0');sign(.043,1.572,3.174,2.364,.517,'ON   AIR','b72824',W)
 for s in [-1,1]:
  for j in range(10):box(s*(1.38+.213*j),1.531,3.182,.079,.076,.128+abs(.52*cos(1.422*j)),'7bd5c1')
 G('cue2');desk(.038,-1.459,.045,6.249,.926,1.107,'7b472f',oak)
 box(0,-1.436,1.277,2.073,.737,.169,deep,.044)
 for i in range(11):
  x=-.868+i*.17;box(x,-1.394,1.375,.035,.443,.023,black);box(x,-1.412+.15*sin(i),1.394,.113,.117,.079,red if not i%4 else linen)
 for j in [-1,1]:
  G('cue1' if j<0 else 'cue4')
  x=j*2.197
  cyl(x,-1.287,1.219,.243,.082,ink)
  path([(x,-1.287,1.256),(x-j*.226,-.921,2.033),(x-j*.61,-.783,1.627)],.041,deep)
  ball(x-j*.61,-.791,1.665,.152,.118,.227,black,13,8)
  box(x,-1.721,1.197,.661,.258,.045,W,a=.063*j)
  box(j*3.25,1.197,1.448,.823,.784,1.575,deep,.086)
  for z in [1.09,1.786]:
   disc(j*3.25,.776,z,.311,.109,dark,20);disc(j*3.25,.706,z,.154,.082,gold)
 G('cue5');clock(3.137,1.633,2.454,.857)
 pair(-1.273,-.213,1.317,-.117,'d37933',teal,'earphones','earphones',1.159,1.097)
def newsroom():
 begin('newsroom','wood',blue,(.318,.456,1))
 wall('92c9bd',3.789)
 G('cue1')
 for j in range(2):
  x=-1.862+3.641*j
  box(x,1.811,2.151,2.996,.101,2.727,linen,.036)
  box(x,1.741,2.179,2.776,.067,2.472,'78c5d3')
  for i in range(4):disc(x+.305*i-.836,1.692,2.61+j*.39,.154+.04*sin(i),.041,W,16)
  cx=x+.325;cz=2.978-j*.631
  geo([(cx-.515,1.646,cz),(cx,1.646,cz+.413),(cx+.489,1.646,cz),(cx,1.646,cz-.696)],[(0,1,2,3),(3,2,1,0)],red)
  path([(cx,1.627,cz-.676),(cx+.11,1.627,cz-.874),(cx-.46,1.627,cz-1.007)],.017,linen)
  for l in range(6):
   disc(x-1.001+.393*l,1.66,1.082,.277+R.random()*.129,.049,'539654',11)
  if j:sign(x,1.513,3.042,2.119,.389,'WEEKLY',ink,cream,2)
 G('cue0');box(-3.253,-.591,1.14,.04,.082,2.081,dark)
 for j in range(3):
  a=j*tau/3;tube((-3.256,-.571,1.447),(-3.256+.482*cos(a),-.572+.454*sin(a),.068),.029,deep)
 box(-3.256,-.592,1.989,.771,.441,.531,ink,.069);disc(-3.269,-.852,2.001,.204,.377,deep);disc(-3.27,-1.053,2.012,.131,.068,blue)
 G('cue4');desk(2.841,-.456,.037,1.866,1.041,.976,teal)
 box(2.89,-.041,1.552,1.244,.087,.974,ink,.032);box(2.89,-.094,1.565,1.103,.025,.773,'75cbd8')
 box(2.89,-.544,1.069,1.24,.756,.076,'bccad7',.025);box(2.891,-.405,1.12,1.014,.421,.032,deep)
 pair(-1.102,-1.024,1.032,-.725,'c0472b','226d9e','bag','pass')
def recycle():
 begin('recycle','grass','86543e',(-.319,.463,1))
 G('decor')
 for s in [-1,1]:
  tree(s*3.17,1.411,.033,1.297,1 if s>0 else 0)
  cyl(s*2.829,.919,1.712,.048,3.368,wood,n=9)
 bunting(-2.831,2.831,.914,3.218,.352)
 G('cue0');sign(.015,.965,2.862,2.73,.526,'BOOK   SWAP',teal,cream)
 G('cue3');desk(-2.46,-.018,.039,2.647,1.08,.996,'7a5133')
 bookstack(-3.123,-.059,1.062,.94);bookstack(-2.493,.176,1.058,1.127)
 for i in range(3):
  x=-2.21+.414*i;box(x,.536,1.874,.391,.087,1.048,linen,.012)
  box(x,.469,1.866,.347,.063,.884,'61b6c2')
  path([(x+.128*sin(k*2.6),.431,1.553+.117*k)for k in range(6)],.044,leaf)
 sign(-2.475,-.61,.582,1.195,.347,'TRAVEL',deep,linen,3)
 G('cue5');bookcase(2.769,.286,.14,1.831,2.155,3)
 sign(2.761,-.111,2.41,1.575,.394,'NOVELS',red,cream,5)
 G('cue4');crate(2.834,-1.31,.059,1.489,.92,.66);bookstack(2.734,-1.378,.626,1.084)
 pair(-.885,-1.122,.843,-.689,'d9703a','34927c','pass','bag')
def stage():
 begin('stage','wood','b04c2d',(-.23,.438,1))
 wall('e6ba79',3.874)
 G('cue2');archWindow(.797,1.857,.829,2.021,2.773,'397597')
 disc(1.118,1.734,2.88,.279,.031,'ffeca3')
 G('cue1')
 box(-1.68,1.892,1.447,1.831,.207,2.804,'723f2b',.05)
 for h in [.691,1.952]:
  box(-1.681,1.758,h,1.509,.136,1.096,'ba7540',.019)
  box(-1.681,1.693,h,1.359,.085,.98,wood,.018)
 ball(-1.131,1.529,1.328,.11,.087,.094,gold)
 box(-.485,1.914,1.628,.24,.348,.287,cream,.027);disc(-.483,1.723,1.637,.063,.049,gold)
 G('curtain')
 for s in [-1,1]:
  for i in range(5):
   x=s*(2.534+.269*i)
   cyl(x,1.288,1.911,.192,3.688,'c3392a' if i%2 else '8b291e',n=13)
   cyl(x,1.294,1.341,.195,.124,gold,n=10)
 for j in range(22):ball(-3.619+j*.343,1.316,3.873,.309,.326,.247,red,11,6)
 G('cue5');desk(2.601,-.679,.031,2.13,1.141,.996,'994925')
 lamp(2.991,-.556,1.064,1.211)
 G('cue4');box(2.214,-.838,1.067,.806,.466,.038,W,.017,-.17)
 disc(2.22,-1.05,1.077,.025,.035,red,n=10)
 G('cue0')
 for x in [-3.601,-2.83,-2.106,2.273,3.039,3.745]:
  cyl(x,-2.082,.106,.116,.16,dark,n=12);ball(x,-2.041,.208,.117,.114,.102,'ffe991',10,6)
 pair(-1.539,-1.249,.752,-.717,'196d78','c3572b','','earphones')

def produce():
 for id in catalog:
  if subset and id not in subset:continue
  globals()[id]();bake(joints)
 for ob in bpy.data.objects:
  if ob.name.endswith(('_voice','_listening')):
   ob.hide_render=True;ob.hide_viewport=True
 publish('Scene English',{k:v[0] for k,v in catalog.items()},meta,'SceneEnglish.blend','locations.json',
  '英语情境口语 · 30 个可独立编辑的场景。A、B 角色网格分别命名为 host 和 guest，cue0 到 cue5 对应可点选听力线索。head、eyes、smile、voice、arm、hand 的局部原点可用于点头、眨眼、开口和抬手。静态预览时隐藏 voice。文字招牌和播放指示由课堂端实时排版。\n\n使用 Pigment 顶点色绘制，工作台选择顶点色或材质预览。配套脚本与台词见 human 目录。',__file__)

if __name__=='__main__':produce()

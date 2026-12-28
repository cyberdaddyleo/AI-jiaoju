"""Fifty conversation sets. Blender 5: blender -b -t 2 -P human/streets.py"""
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
 def bead(a,b,h,w,d,t,c,n=16,j=11):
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
  # Turned suede heel, fabric heel tab, laces and trouser welt.
  for j in range(3):
   brick(u,-.169+j*.032,.183+j*.012,.117,.019,.013,snow,.005)
  bead(u,.106,.136,.056,.044,.057,shirt,10,6)
  bar((u,0,.193),(u,0,.231),.101,pants,.102,16)
  bar((u,.002,.227),(u,0,.236),.102,'527088' if pants==ink else 'c8ab78',.101,14)
 bead(0,0,.892,.313,.228,.433,shirt,26,18)
 for j in [-1,1]:
  curve([(j*.144,-.099,1.207),(j*.113,-.141,1.159),(j*.057,-.185,1.115),(0,-.189,1.125)],.014,'f3edda')
 if prop not in ('apron','coat','pass','scarf'):
  curve([(0,-.19,1.116),(0,-.223,.99),(0,-.231,.847),(0,-.209,.717)],.009,linen)
  brick(-.13,-.211,.962,.119,.018,.095,shirt,.008)
  brick(-.13,-.221,.996,.125,.011,.014,linen,.004)
  bead(-.133,-.224,.95,.008,.008,.009,gold,8,5)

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
   brick(0,-.247,.886,.086,.009,.009,shirt)
   brick(0,-.252,1.039,.076,.026,.026,gold,.009)
 if prop in ['bag','trail']:
  brick(0,.201,.956,.499,.285,.651,'265978' if prop=='bag' else '8d4b32',.122)
  brick(0,.356,.848,.411,.139,.286,'327b8c' if prop=='bag' else 'b9734b',.053)
  brick(0,.429,.872,.386,.02,.016,cream)
  brick(0,.363,1.102,.174,.046,.047,cream)
  for j in [-1,1]:
   curve([(j*.168,.14,1.126),(j*.193,0,1.23),(j*.201,-.18,1.129),(j*.224,-.183,.834),(j*.227,.113,.74)],.031,deep)
 part('head',(0,0,1.304))
 # round cheeks and a turned fringe
 bead(0,0,1.646,.387,.361,.412,skin,32,22)
 bead(0,.06,1.746,.403,.368,.384,hair,32,19)
 bead(-.137,-.154,1.928,.271,.169,.169,hair,15)
 bead(.134,-.166,1.927,.214,.163,.142,hair,16)
 if not male:
  if v in (0,1,3):bead(.104,.245,2.021,.215,.192,.207,hair,16);bead(.071,.276,1.965,.177,.183,.118,rose)
  else:
   for j in [-1,1]:bead(j*.319,.172,1.587,.117,.196,.321,hair)
 else:
  for j in range(4):bead(-.25+j*.15,-.184,1.968+.04*sin(j),.126,.114,.104,hair)
 for j in [-1,1]:
  bead(.37*j,0,1.615,.066,.065,.092,skin,14)
  bead(.388*j,-.046,1.609,.038,.021,.048,'cc795f',11,7)
  if not male:bead(.399*j,-.032,1.541,.022,.025,.025,'f3c860',10,6)
  if prop not in ('cap','trail','coach','earphones') and v in (1,3):
   # Round eyeglass rims with raised temple pieces.
   curve([(.141*j+.11*cos(a),-.383+.025*j*cos(a),1.66+.104*sin(a)) for a in np.linspace(0,tau,19)],.0095,'613d2a')
   curve([(.239*j,-.356,1.675),(.391*j,-.119,1.696),(.39*j,.002,1.682)],.011,'704532')
   bar((.038*j,-.408,1.678),(0,-.412,1.681),.01,'916432')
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
  bead(hand[0]-.057*j,hand[1]+.009,hand[2]+.052,.044,.052,.053,skin,11,7)
  for n in range(3):
   bead(hand[0]+(n-1)*.039,hand[1]-.068,hand[2]+.025,.026,.036,.051,skin,9,5)
  def wrist(u):return tuple(a+u*(b-a) for a,b in zip(el,hand))
  bar(wrist(.628),wrist(.757),.09,linen,.089,15)
  bar(wrist(.69),wrist(.715),.092,shirt,.091,15)
  part('head')
 if prop=='apron' and key=='dumpling':
  bar((0,.009,1.942),(0,.009,2.243),.393,snow,.356,30)
  bar((0,.009,1.98),(0,.009,2.034),.396,red,.393,30)
  for t in range(8):bead(.314*cos(t*pi/4),.241*sin(t*pi/4),2.301,.182,.182,.219,snow)
  bead(0,.017,2.354,.324,.315,.204,snow,20,10)
 if prop=='earphones':
  pts=[(.438*cos(a),.01,1.638+.565*sin(a)) for a in np.linspace(0,pi,19)]
  curve(pts,.035,ink)
  for j in [-1,1]:bead(.421*j,0,1.641,.093,.153,.175,ink);bead(.474*j,0,1.65,.049,.124,.131,shirt)
 if prop in ['cap','trail','coach']:
  bead(0,.006,2.014,.422,.363,.233,shirt,16);bead(0,-.318,1.986,.36,.235,.044,shirt,18)
  bead(0,-.331,2.111,.07,.043,.068,W)
  bead(0,-.001,2.243,.042,.04,.037,cream,11,6)
  for j in [-1,1]:
   curve([(.341*j*sin(a),-.221*sin(a),2.014+.235*cos(a)) for a in np.linspace(0,1.41,10)],.0097,linen)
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

## ENTER NEW ROOMS

# Miniatures for eight further live conversations. Positive Y is the far bank.
def revolve(x,y,z,rz,c,n=30,smooth=True):
 ringmesh([[(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z+h) for i in range(n)] for r,h in rz],c,smooth)
def lifeRing(x,y,z,r):
 for i in range(12):arc(x,y,z,r,r,.25*r,cream if i%3==0 else 'ed5530',0,i*pi/6,(i+1)*pi/6,4)
def starboard(x,y,z,k,flag,cabin,keyline):
 # Carved hull, rounded cabin, portholes and handrails.
 for i,(h,c) in enumerate([(.08,'c54227'),(.19,flag),(.34,flag),(.427,'f1f0db')]):
  t=(h-.21)*.52
  parts=[]
  for z1 in (h-.108,h):
   a=1.7+z1*.4;b=.487+z1*.187
   parts.append([(x+k*a*math.copysign(abs(cos(q))**.65,cos(q)),y+k*b*math.copysign(abs(sin(q))**.55,sin(q)),z+z1*k) for q in np.linspace(0,tau,36,endpoint=False)])
  ringmesh(parts,c)
 for j in range(8):
  u=x+(j-3.5)*.34*k
  disc(u,y-.55*k,z+.241*k,.064*k,.056*k,cream,n=14)
  disc(u,y-.586*k,z+.241*k,.046*k,.024*k,ink,n=14)
 box(x+.11*k,y,z+.696*k,2.386*k,.948*k,.624*k,cabin,.093*k)
 box(x+.113*k,y,z+1.03*k,2.5*k,1.032*k,.092*k,flag,.036*k)
 for j in range(6):
  u=x+(j-2.18)*.375*k
  box(u,y-.478*k,z+.778*k,.314*k,.065*k,.315*k,deep,.028*k)
  box(u,y-.515*k,z+.791*k,.268*k,.012*k,.242*k,ocean,.004)
  beam((u-.068*k,y-.53*k,z+.682*k),(u+.063*k,y-.53*k,z+.869*k),.024*k,.007*k,ice)
 for u in (-.466,.03):
  cyl(x+u*k,y+.021*k,z+1.234*k,.134*k,.41*k,flag,n=18)
  cyl(x+u*k,y+.021*k,z+1.428*k,.152*k,.082*k,dark,n=18)
 sign(x+(.848 if keyline!='OLD TOWN' else -.025)*k,y-.647*k,z+1.371*k,k*1.29,k*.378,keyline,deep,linen,1 if keyline=='OLD TOWN' else 3)
 for a in (-1,1):
  x0=x+1.413*a*k
  for q in [0,.256]:cyl(x0+a*q*k,y-.356*k,z+.597*k,.021*k,.334*k,cream,n=9)
  tube((x0-a*.05*k,y-.356*k,z+.758*k),(x0+a*.29*k,y-.356*k,z+.758*k),k*.02,cream,n=9)
  lifeRing(x+1.016*k*a,y-.527*k,z+.513*k,.132*k)
 u=x-.99*k
 cyl(u,y,z+1.37*k,.022*k,.738*k,'e3b666',n=10)
 for i in range(6):
  box(u-.044*k-i*k*.071,y+.042*k*sin(i*1.08),z+1.615*k,.079*k,.043*k,.181*k,red,.006)
def harbor():
 begin('harbor','sea',deep,(-.16,.643,1),1.013)
 G('water')
 box(0,0,.016,7.997,4.83,.077,'319fb3',.029)
 for i in range(52):
  x=R.uniform(-3.666,3.666);y=R.uniform(-.48,2.249)
  box(x,y,.056,R.uniform(.09,.51),R.uniform(.015,.044),.019,R.choice(['72cec9','c9efdc','48bece','24819c']),.007)
 G('cue1_ferry')
 starboard(-2.115,1.249,.048,.966,'ad4632','ffe1ad','OLD TOWN')
 G('cue3_ferry')
 starboard(1.943,1.269,.057,1.05,'1257b5',W,'GREEN IS.')
 G('pier')
 box(0,-1.401,.133,7.935,1.962,.249,walnut,.061)
 for i in range(21):
  x=(i-10)*.376
  box(x,-1.391,.281,.367,1.955,.09,['e4b17c','d6965f','db9f64','efbf87'][i%4],.019)
  for y in [-2.281,-.457]:cyl(x,y,.329,.018,.017,'a27553',n=7)
 for x in [-3.746,-2.612,-.268,1.731,3.731]:
  cyl(x,-.363,.435,.114,.825,walnut,n=16)
  cyl(x,-.363,.827,.132,.124,cream,n=16)
  for i in range(3):cyl(x,-.363,.686-i*.052,.122,.036,'d49542',n=14)
 G('cue0')
 sign(-3.042,1.103,2.294,1.466,.42,'FERRY','155057',cream)
 cyl(-3.044,1.223,2,.037,1.013,wood,n=12)
 G('cue4')
 desk(-2.777,-1.496,.334,2.104,.955,1.036,'167573',oak)
 sign(-2.768,-2.017,.939,1.414,.422,'TICKETS',deep,cream,4)
 counterTill(-3.379,-1.448,1.394,.81)
 G('cue5');box(-2.357,-1.754,1.428,.647,.34,.082,cream,.018,-.088)
 box(-2.326,-1.713,1.482,.606,.063,.027,red,a=-.088)
 G('cue2')
 cyl(3.497,-.761,1.083,.051,1.551,'6c4b2e')
 sign(3.075,-.86,1.753,1.598,.422,'DOCK  2  >','0c61af',cream,2)
 crate(3.152,-1.718,.339,1.274,1.009,.724)
 lifeRing(3.162,-2.273,.864,.351)
 actor(0,1.102,-1.664,-.777,'ef9b25',1.134,'trail',.331)
 actor(1,-.779,-1.202,.81,'1f6282',1.126,'pass',.331)
 shadow(.028,-1.525,.334,5.15,1.51,.31)
 joints['cue1_ferry']=((-2.115,1.249,.048),0,None);joints['cue3_ferry']=((1.943,1.269,.057),0,None)
def wheel(x,y,z,r,t=0):
 arc(x,y,z,r,r,.065,'152638',n=47)
 arc(x,y-.005,z,r-.065,r-.065,.026,'c5cecf',n=47)
 for i in range(16):
  a=i*tau/16+t
  tube((x,y+.039*(-1)**i,z),(x+(r-.067)*cos(a),y,z+(r-.067)*sin(a)),.01,'b4c4cb',n=6)
 disc(x,y,z,.077,.233,ink,16)
 disc(x,y-.118,z,.041,.024,gold,14)
def spanner(x,y,z,c):
 arc(x,y,z+.297,.105,.105,.042,c,0,2.267,7.103,14)
 arc(x,y,z-.263,.072,.072,.027,c,n=14)
 box(x,y,z,.092,.059,.511,c,.027);box(x,y-.02,z,.043,.042,.313,'52737f',.009)
def bikeShop():
 begin('bikeShop','stone','147470',(.32,.431,1),1.017)
 wall('d8b789',3.933)
 G('rack')
 box(-.826,1.997,1.872,5.861,.111,3.159,'285766',.037)
 for i in range(18):
  for j in range(8):
   disc(-3.5+i*.303,1.934,.798+j*.318,.025,.026,'1c3d4a',8)
 G('cue1')
 sign(-1.07,1.818,3.557,3.206,.591,'CYCLE WORKS','b24428',cream,1)
 for j in range(4):spanner(1.222+j*.581,1.81,3.104,snow)
 G('cue0_front');wheel(.848,1.264,1.461,.892)
 G('cue2_rear');wheel(-2.577,1.264,1.461,.892,.25)
 G('cue1_frame')
 crank=(-1.051,1.298,1.322);saddle=(-1.452,1.296,2.55);fork=(.445,1.301,2.45)
 for u,v,tint,r in [((-2.577,1.298,1.461),crank,'dd6033',.047),((-2.577,1.299,1.461),saddle,'ffc551',.052),(crank,saddle,'ed772b',.075),(saddle,fork,'ffbe38',.092),(crank,fork,'eb5b1e',.094)]:
  tube(u,v,r,tint,n=16)
 for j in [-1,1]:
  tube((.848,1.264+j*.151,1.461),(.463,1.27+j*.055,2.488),.049,'e66026')
 tube(saddle,(-1.53,1.292,2.772),.048,'b5ccd5')
 ball(-1.502,1.29,2.79,.366,.169,.079,dark,22,9)
 tube((.427,1.295,2.373),(.35,1.295,2.915),.065,ink)
 tube((.322,1.295,2.884),(.669,1.295,2.884),.044,'c1cbcd')
 tube((.665,.873,2.884),(.665,1.67,2.884),.048,'d0dae2')
 for h in [1.622,.912]:tube((.665,h-.08,2.884),(.665,h+.08,2.884),.083,dark)
 disc(-1.035,1.117,1.324,.295,.096,ink)
 arc(-1.035,1.056,1.324,.237,.237,.02,'cbdae0')
 path([(-1.156,1.03,1.798),(-1.035,1.028,1.324),(-.894,1.028,.895)],.041,cream)
 for x,z in ((-1.162,1.798),(-.891,.89)):box(x,.996,z,.271,.203,.081,black,.021)
 G('cue3')
 arc(.851,1.058,1.461,.841,.847,.03,'da3d24',start=1.298,end=2.031,n=14)
 tube((.214,.984,2.149),(.675,.984,2.362),.043,gold)
 disc(.579,.952,2.313,.075,.05,dark)
 path([(.607,.975,2.329),(.879,1.019,2.612),(.863,1.034,2.73),(.667,1.034,2.884)],.019,ink)
 G('cue4');desk(2.942,1.104,.04,1.786,1.122,1.021,teal)
 counterTill(2.911,1.132,1.09,.879)
 G('cue5');sign(2.991,1.84,2.131,1.565,.62,'13 : 30',deep,'ffe5a0',5)
 crate(3.088,-1.552,.036,1.223,1.195,.801)
 for i in range(3):spanner(2.786+.3*i,-1.44,.95+.107*i,['98afb8','dce4e7','738899'][i])
 G('tools');wheel(-3.069,-1.132,.771,.667)
 pair(-1.47,-1.383,1.119,-1.005,'267995','eda23b','bag','apron',1.082,1.147)
 shadow(-3.069,-1.136,.054,2.2,.638)
 joints['cue0_front']=((.848,1.264,1.461),0,None)


def rosebud(x,y,z,k,colors):
 # Overlapping cupped petal shells, outer whorl much flatter than inner.
 for j in range(9):
  r=k*(.36-.033*j)
  phi=j*2.399
  rows=[]
  for t in (0,.5,1):
   pts=[]
   for i in range(7):
    u=(i/6-.5)*2.;a=phi+u*1.254
    d=r*(.32+.6*t+.18*math.sin(pi*t))*(1-.083*u*u)
    pts.append((x+cos(a)*d,y+sin(a)*d,z+k*(.387*t-.134*u*u*t+.009*j)))
   rows.append(pts)
  faces=[(i,i+1,i+8,i+7) for i in list(range(6))+list(range(7,13))]
  geo(sum(rows,[]),faces+[f[::-1] for f in faces],colors[j%3],True)
def sunflower(x,y,z,k,cc=0):
 for j in range(16):
  a=j*tau/16;end=.458+.043*(j%3)
  c=['ffce34','ffaf15','f9d343'][j%3] if not cc else [snow,cream,'fae9ce'][j%3]
  ex=cos(a)*k;ey=sin(a)*k
  pos=lambda r,h:(x+ex*r,y+ey*r*.43+h*k,z+ey*r*.903)
  tube(pos(.146,0),pos(.356,.035),.056*k,c,.086*k,7)
  tube(pos(.356,.035),pos(end,.093),.086*k,c,.007*k,7)
 tube((x,y+.052*k,z-.032*k),(x,y-.076*k,z+.049*k),.205*k,'733c1b' if not cc else gold,n=19)
 for j in range(23):
  a=2.399*j;d=math.sqrt(j/23)*.172
  ball(x+d*k*cos(a),y-.08*k+.407*k*d*sin(a),z+.054*k+.906*k*d*sin(a),k*.029,k*.025,k*.027,('b0682d' if j%4 else 'ef9b27') if not cc else 'feac22',6,4)
def florals(x,y,z,k,code=0,count=4):
 c=deep if code==0 else jade if code==1 else 'ac6746'
 revolve(x,y,z,[(.23*k,.006),(.242*k,.048*k),(.306*k,.423*k),(.33*k,.439*k),(.334*k,.505*k),(.278*k,.517*k)],c,19)
 for h in (.08,.396):cyl(x,y,z+h*k,(.259 if h<.15 else .317)*k,.023*k,gold,n=19)
 for j in range(count):
  a=j*2.4-.6;w=.326*k
  xx=x+cos(a)*w;yy=y+sin(a)*w;zz=z+k*(1.211+.22*sin(a)+.168*(j==2))
  tube((x,y,z+.495*k),(xx,yy,zz),.024*k,'48783a',n=8)
  leafShape(((x+xx)*.5,(y+yy)*.5,z+.736*k),(xx+.31*k*cos(a),yy+.217*k*sin(a),zz-.075*k),.131*k,leaf,a+pi/2)
  if not code:rosebud(xx,yy,zz,k*.796,['f56675','f79b9e','c33c58'])
  else:sunflower(xx,yy,zz,k*(.755 if code==1 else .544),code==2)
def flowerShop():
 begin('flowerShop','wood','0f6a61',(-.169,.427,1),1.018)
 wall('ffdea0',3.62)
 window(.005,1.999,2.019,4.994,2.589,'9edbc3')
 stall('ROSE & LEAF','1a725b','075446','dd5c56',7.73)
 G('cue1')
 florals(-1.839,-.032,1.19,.959)
 G('cue2')
 florals(1.912,.058,1.191,.996,1,3)
 G('cue3')
 for i in [-1,1]:
  x=i*3.175
  crate(x,-.96,.04,1.166,.979,.721,'cf8d56')
  florals(x,-.928,.769,.926,0 if i<0 else 2,4)
  pots(x+.128,-1.933,.042,1.047)
 G('cue4')
 for i in range(3):
  x=-.573+.28*i
  tube((-.249,-.374,1.236),(x,-.288,1.592+.143*i),.021,moss,n=7)
  sunflower(x,-.289,1.592+.143*i,.55)
 for i in [-1,1]:box(-.229+i*.064,-.344,1.295,.116,.096,.117,red,.039)
 G('cue5')
 box(.671,-.263,1.371,.607,.111,.356,linen,.042)
 disc(.671,-.325,1.375,.081,.05,'b24637',n=16)
 box(.671,-.276,1.215,.635,.32,.077,wood,.021)
 sign(.142,-.479,.698,1.506,.374,'FLOWERS','145854',cream,5)
 G('vines')
 for j in [-1,1]:
  for i in range(9):
   x=j*(3.491-.253*i);y=-.138;z=3.207-.198*sin(i*.751)
   tube((x,y,z),(x-.263*j,y,3.207-.198*sin((i+1)*.751)),.014,pineGreen,n=6)
   leafShape((x,y,z),(x-.143*j,y-.087,z-.227),.092,'3b8750' if i%2 else '71ae53')
   if i%3==0:rosebud(x,y-.064,z-.234,.417,['fff4da','fad89e','fa9c8a'])
 actor(0,-1.102,-1.58,.793,'e5a032',1.083,'bag')
 actor(1,1.103,-1.289,-.743,'0a7059',1.15,'apron')
 shadow(0,.016,.033,6.11,1.434,.39)
def urn(x,y,z,k,n,col):
 # Glazed vessel profiles. Last two points turn back inside the open rim.
 profiles=[
 [(.208,0),(.216,.043),(.169,.094),(.287,.204),(.317,.391),(.277,.515),(.117,.649),(.105,.861),(.154,.896),(.158,.95),(.091,.959),(.074,.825),(.035,.737)],
 [(.154,0),(.175,.033),(.173,.073),(.324,.108),(.425,.214),(.472,.357),(.487,.442),(.439,.445),(.424,.301),(.324,.178),(.106,.113),(.009,.116)],
 [(.213,0),(.243,.054),(.266,.456),(.339,.763),(.254,.865),(.147,.931),(.156,.989),(.122,.994),(.096,.911),(.014,.857)]]
 prof=profiles[n]
 revolve(x,y,z,[(r*k,h*k) for r,h in prof],col,32)
 for ii in ([3,5,8] if n==0 else [2,5] if n==1 else [2,4]):
  r,h=prof[ii]
  cyl(x,y,z+k*h,(r+.009)*k,k*.031,'eed795',n=32)
 if n==0:
  for j in range(12):
   a=j*pi/6
   ball(x+.313*k*cos(a),y+.313*k*sin(a),z+.386*k,.031*k,.031*k,.104*k,linen,7,5)
def pottery():
 begin('pottery','wood','ab582b',(.29,.448,1))
 wall('ddb286',3.901)
 G('cue4')
 for i in range(3):
  z=.667+i*.924
  box(-1.353,1.58,z,4.574,.887,.116,walnut,.031)
  box(-1.353,1.092,z+.022,4.614,.105,.108,oak,.018)
  for j in range(5):
   x=-3.13+j*.871
   urn(x,1.517,z+.072,.758+.087*cos(i*2+j),[1,0,2,0,1][(j+i)%5],['1c837c','cf7340','fcddaa','26577f','bd4436','edac3c'][(i*3+j)%6])
  for e in (-1,1):
   box(-1.36+e*2.21,1.475,1.84,.107,.178,3.62,wood,.019) if not i else None
 G('cue5')
 sign(-1.458,1.074,3.764,2.513,.518,'CLAY STUDIO','9a3624',cream,5)
 G('kiln')
 x=2.566;y=1.054
 revolve(x,y,.038,[(1.067,0),(1.066,1.807),(.99,2.305),(.842,2.616),(.494,2.878),(.386,2.985),(.387,3.665),(.447,3.698),(.445,3.807),(.304,3.804),(.3,3.556)],'b15232',36)
 for z in (.294,.843,1.437,2.032,2.485,2.814,3.413):
  cyl(x,y,z,1.082 if z<1.58 else 1.064 if z<2.2 else .951 if z<2.583 else .694 if z<3 else .403,.048,'da906a',n=36)
 disc(x,.057,1.247,.682,.292,ink,36)
 disc(x,-.116,1.247,.586,.062,dark,36);arc(x,-.126,1.247,.601,.601,.032,bronze,n=36)
 for i in range(10):disc(x+.584*cos(i*tau/10),-.157,1.246+.584*sin(i*tau/10),.039,.053,gold,10)
 disc(x,-.159,1.247,.374,.047,'ea6627')
 disc(x,-.186,1.247,.239,.031,'ffce65')
 G('cue2')
 for j in (-1,1):
  for i in (-1,1):tube((.533*i,-.863+j*.332,.034),(.418*i,-.863+j*.296,.771),.073,walnut,n=10)
 box(0,-.866,.808,1.492,1.225,.217,teal,.036)
 cyl(0,-.853,.944,.654,.179,deep,n=40)
 cyl(0,-.853,1.027,.592,.059,'c7d0d5',n=40)
 G('cue0_throw');urn(.069,-.827,1.069,1.008,1,'c97649')
 G('cue1');cyl(-.735,-1.063,1.047,.169,.37,'b6814c',n=19)
 for i in range(4):
  u=-.884+.102*i;v=-1.096+.055*i
  tube((-.717,-1.079,1.211),(u,v,1.607+i*.047),.019,walnut,n=8)
  ball(u,v,1.63+i*.047,.039,.043,.113,colors[i],10,6)
 G('cue3');box(.176,-1.789,.145,.438,.521,.206,dark,.056)
 for i in range(5):box(.176,-1.953+.081*i,.252,.382,.036,.017,'9cb5bc',.006)
 G('pots');crate(-3.07,-.148,.029,1.48,1.146,.581)
 urn(-3.099,-.198,.621,1.367,0,'1d8098')
 urn(3.077,-1.534,.033,1.112,2,'1d7884')
 pair(-1.61,-1.124,1.451,-1.286,'2a7196','ce6b2b','scarf','apron',1.118,1.147)
 shadow(0,-.944,.036,2.82,1.855,.34)
 joints['cue0_throw']=((0,-.853,1.069),0,None)


def alpine(x,y,h,w):
 n=22
 ring=[]
 for level,r in [(0,1),(.34,.71),(.597,.49),(.732,.36),(.859,.177),(.982,.025)]:
  pts=[]
  for j in range(n):
   q=j*tau/n
   s=r*(.947+.12*cos(q*7+.23)+.041*sin(13*q))+.006
   t=level+sin(level*pi)*(.076*cos(q*5+.252)+.069*cos(q*9))
   pts.append((x+w*(s*cos(q)+.221*level),y+.71*w*s*sin(q),.034+t*h))
  ring.append(pts)
 for i in range(5):
  for j in range(n):
   k=(j+1)%n
   a,b,c,d=ring[i][j],ring[i][k],ring[i+1][k],ring[i+1][j]
   geo([a,b,c,d],[(0,1,2),(0,2,3)],R.choice(['94b7c2','6a939f','4f7685','507185']) if i<2 or i==2 and j%4==0 else R.choice(['e9f6f9','fafbf4','d2e3e8','fffefd']))
def cableCar():
 begin('cableCar','snow','8dafc3',(.126,.379,1),1.034)
 G('cue1')
 for x,h,w in [(-2.76,3.271,1.176),(-1.077,3.924,1.336),(.497,2.887,1.287),(2.34,3.92,1.478)]:
  alpine(x,1.419,h,w)
 for i in range(3):
  x=1.551+i*.544
  ball(x,.905,3.121+.104*cos(i*3),.719,.298,.226,ice if i else snow,14,7)
 G('cue0')
 for x,k in [(-3.507,2.167),(-2.723,1.464),(-1.951,1.747),(-.617,1.203),(.364,1.57),(1.565,1.007),(3.459,1.454)]:
  pine(x,.384,.038,k,True)
 G('ropeway')
 for yy in (-.362,-.158):
  tube((-3.971,yy,3.185),(3.875,yy,4.076),.032,dark)
 for x,z in [(-3.741,3.212),(3.689,4.056)]:
  tube((x,0,.041),(x,0,z+.094),.119,ink,.077)
  box(x,-.089,z+.091,.386,.791,.106,deep,.019)
  disc(x,-.331,z,.137,.16,deep,n=19);disc(x,-.42,z,.071,.046,'b0c1cc',n=14)
 G('cue2_cabin')
 x=.052;y=-.316;z=2.639
 for i in [-1,1]:
  disc(x+i*.23,y,3.632+.026*i,.102,.157,ink,n=18)
  disc(x+i*.23,y-.091,3.632+.026*i,.056,.045,gold,n=18)
  tube((x+i*.23,y,3.629+.026*i),(x,y,3.343),.042,ink)
 cyl(x,y,3.299,.072,.222,ink)
 box(x,y,z,1.856,.926,1.132,'c03322',.168)
 box(x,y,z+.113,1.871,.939,.673,'164560',.124)
 box(x,y,z+.546,1.989,1.049,.119,'fae7c9',.058)
 box(x,y,z-.218,1.87,.984,.08,'ffa923',.039)
 for i in range(3):
  xx=x+(i-1)*.567
  box(xx,y-.486,z+.114,.496,.057,.507,'8ac9d8',.026)
  beam((xx-.103,y-.531,z-.043),(xx+.031,y-.531,z+.276),.027,.009,'cbedf5')
 for j in (-1,1):
  box(x+j*.946,y,z+.128,.027,.632,.463,'8ecfe4',.012)
  box(x+j*.81,y-.489,z-.371,.081,.021,.077,cream,.011)
 G('cue4')
 desk(-2.946,-1.396,.025,1.868,1.278,1.183,'185365')
 counterTill(-2.623,-1.329,1.249,.87)
 sign(-2.938,-2.051,.696,1.527,.363,'TICKETS',deep,cream,4)
 G('cue5')
 box(-3.546,-1.316,1.708,.075,.114,1.104,walnut,.019)
 sign(-3.026,-1.385,2.034,1.615,.494,'16 : 15',red,cream,5)
 G('cue3')
 for xx in (2.681,3.396):
  pole=(xx,-1.328,.046);end=(xx-.12,-1.328,1.551)
  tube(pole,end,.067,walnut,.051)
 sign(2.977,-1.382,1.313,1.551,.473,'CLOSED',red,W,3)
 for a in [0,.818]:
  for yy in (-1.721,-.936):
   tube((2.107+a,yy,.197),(2.107+a,yy,.811),.044,deep)
   ball(2.107+a,yy,.791,.072,.068,.078,saff,10,6)
  tube((2.107+a,-1.721,.751),(2.107+a,-.936,.751),.032,vivid)
 pair(-1.194,-1.379,1.199,-1.267,'e6922b','185473','trail','scarf',1.031,1.072)
 shadow(-2.94,-1.413,.036,2.59,1.487)
 joints['cue2_cabin']=((.052,-.316,2.64),0,None)
def turtle(x,y,z,k,c='41743b'):
 # Rounded green sea turtle. Hexagonal scutes sit on a domed carapace.
 def at(a,b,h):return (x+k*a,y+k*b,z+k*h)
 def pt(a,b,h,r,s,t,col,N=16,M=9,angle=0):
  ball(*at(a,b,h),r*k,s*k,t*k,col,N,M,False,angle)
 for i in (-1,1):
  pt(i*.61,-.023,-.056,.197,.494,.066,'50965b',16,8,i*.892)
  pt(i*.346,.471,-.008,.135,.289,.064,'6c9d4a',14,7,i*.551)
  for j in range(4):pt(i*(.448+.086*j),-.217+.081*j,.002,.048,.067,.021,'356547',7,4,i*.857)
 pt(0,-.088,-.026,.496,.663,.188,'efcd6c')
 pt(0,-.731,.038,.212,.267,.155,'7aaf4e')
 for side in (-1,1):
  pt(side*.135,-.876,.112,.049,.053,.052,black,11,6)
  pt(side*.133,-.906,.132,.021,.021,.023,W,8,5)
  pt(side*.054,-.976,.053,.017,.019,.014,pineGreen,7,5)
 pt(0,0,.034,.52,.709,.259,'eacc71',24,14)
 for j in range(5):
  n=6 if j==1 or j==3 else 4 if j==0 or j==4 else 7
  for i in range(n):
   b=(j-2)*.235;a=(i-(n-1)*.5)*.145
   def shell(theta,r):
    u=a+math.cos(theta)*r*.084;v=b+math.sin(theta)*r*.147
    h=math.sqrt(max(0,1-(u/.532)**2-(v/.724)**2))*.264+.035
    return at(u,v,h+.046*(1-r))
   ringmesh([[shell(pi/6+t*pi/3,r) for t in range(6)] for r in (.986,.681,.164)],['316449','447333','467b47','56813c','83a947'][(i+j)%5],True)
def rescue():
 begin('rescue','wood','177a76',(-.27,.514,1))
 wall('8cd0cd',3.438)
 G('cue2')
 window(.093,1.968,1.728,7.246,2.629,'4ab1bc')
 for i in range(3):
  for dx in (-1,1):
   path([(i*1.736-.954,.99,2.45+.241*sin(i)),(i*1.736-.954+.144*dx,.996,2.621+.241*sin(i)),(i*1.736-.954+.318*dx,.996,2.626+.241*sin(i))],.029,ink)
 sign(.056,1.749,3.231,3.866,.603,'SEA TURTLE RESCUE','085964',linen,2)
 G('cue1');desk(-2.917,1.249,.036,1.613,1.044,.924,teal)
 lifeRing(-2.941,1.758,2.133,.506)
 box(-2.849,1.228,1.051,.832,.557,.157,deep,.038)
 box(-2.849,1.221,1.15,.737,.496,.078,cream,.037)
 G('cue0')
 x=.298;y=.536
 for i in [-1,1]:
  box(x+i*2.058,y,.728,.24,1.924,1.44,'12596e',.059)
 box(x,y,.625,4.287,1.856,1.205,'2a95ad',.145)
 box(x,y,.983,4.399,1.974,.49,'16a3c3',.113)
 box(x,y,1.166,3.995,1.629,.311,'38c0c8',.091)
 for i in (-1,1):
  box(x,y+i*.942,1.317,4.419,.138,.166,linen,.052)
  box(x+i*2.146,y,1.317,.139,1.95,.166,linen,.051)
 for i in range(33):
  box(x+R.uniform(-1.957,1.957),y+R.uniform(-.701,.701),1.325,.073+R.random()*.167,.036,.009,'91efdb',.004)
 for i in range(5):
  disc(x+(i-2)*.747,y-.923,.604,.262,.074,cream,n=24)
  disc(x+(i-2)*.747,y-.969,.604,.226,.071,'73cdce',n=24)
  disc(x+(i-2)*.747-.073,y-1.006,.678,.067,.013,ice,n=12)
 G('cue0_turtle');turtle(.366,.399,1.553,1.136)
 G('cue3')
 for i in range(5):
  leafShape((.983,.264,1.369),(1.176+.481*sin(i+1),.102+.297*cos(i),1.395),.106,'76ab3b',i)
 G('cue4')
 for xx,yy in [(3.091,.911),(-3.307,-1.449)]:
  revolve(xx,yy,.038,[(.314,0),(.412,.719),(.441,.737),(.438,.795),(.386,.789),(.371,.555)],'2088a3',24)
  arc(xx,yy,.752,.436,.533,.021,cream,start=0,end=pi,n=17)
 G('cue5')
 tube((3.608,-.404,.108),(2.759,-.404,2.019),.037,wood)
 arc(2.639,-.4,2.197,.422,.424,.041,deep,n=27)
 for i in range(7):
  v=(i-3)*.101;t=math.sqrt(.412**2-v*v)
  tube((2.639+v,-.397,2.197-t),(2.639+v,-.397,2.197+t),.009,ice,n=6)
  tube((2.639-t,-.397,2.197+v),(2.639+t,-.397,2.197+v),.009,ice,n=6)
 crate(3.016,-1.399,.049,1.38,1.318,.794)
 sign(3.031,-2.069,.577,1.247,.379,'CLEANUP',jade,W,5)
 pair(-1.489,-1.137,1.373,-1.406,'ec793b','1b8389','cap','pass')
 shadow(.315,.448,.032,5.124,2.566,.33)
 joints['cue0_turtle']=((.366,.399,1.553),0,None)


def herbPot(x,y,z,k,green='327052',size=1):
 revolve(x,y,z,[(k*r,k*d) for r,d in [(.26,0),(.271,.044),(.331,.415),(.37,.429),(.368,.526),(.336,.546),(.314,.498)]],'bd5d38',25)
 cyl(x,y,z+.531*k,.329*k,.017*k,'66442c')
 for i in [0,1]:cyl(x,y,z+(.36+.097*i)*k,(.335 if not i else .375)*k,.021*k,cream,n=23)
 tube((x,y,z+.539*k),(x-.035*k,y+.02,z+k*(.548+size*1.401)),.036*k,green,.021*k)
 for i in range(8):
  a=i*2.399+2.64;r=(.592-i*.014)*k*size;z0=z+(.693+i*size*.142)*k
  length=.252*k*size;w=r*.396
  def loc(f,u):
   d=r*(1.16*f+.038*u*u);h=z0+length*(2.42*f-1.92*f*f+.413*u*u+.329*f*i)
   return (x+d*cos(a)-w*u*sin(a),y+d*sin(a)+w*u*cos(a),h)
  verts=[]
  for f in np.linspace(.02,1,8):
   for j in (-1,0,1):verts.append(loc(f,j*(sin(f*pi)*.906+.005)))
  faces=[(3*q+j,3*q+3+j,3*q+4+j,3*q+j+1) for q in range(7) for j in (0,1)]
  geo(verts,faces+[r[::-1] for r in faces],[green,'6caa36','90b444','2f9564'][i%4],True)
  path([loc(f,0) for f in (0,.25,.49,.756,.971)],.008*k,'dae27a',n=5)
def glasshouse():
 begin('glasshouse','stone','228577',(-.095,.417,1),1.014)
 G('cue3')
 for i in range(7):
  x=(i-3)*1.106
  window(x,2.241,1.672,1.109,3.298,'a8d9c8',False)
  box(x,2.247,3.574,1.079,.065,.518,'bfe3e7',.022)
 for i in range(8):
  x=(i-3.5)*1.106
  box(x,2.138,1.971,.092,.175,3.919,teal,.012)
  beam((x,2.111,3.881),(x,.618,4.496),.081,.084,teal)
 box(0,.626,4.52,7.913,.151,.142,'115959',.036)
 box(0,2.122,3.883,7.921,.198,.148,teal,.023)
 for i in (-1,1):
  box(3.872*i,.534,2.046,.148,.148,4.031,teal,.033)
  beam((3.872*i,.557,3.889),(3.872*i,1.013,4.334),.102,.099,teal)
  beam((3.872*i,.539,3.873),(3.872*i,.632,4.483),.102,.099,teal)
  for j in range(7):
   x=3.445*i;z=3.383-j*.237;u=x+.243*cos(j*3.1)
   tube((x,.624,z+.253),(x,.624,z),.016,jade,n=6)
   leafShape((x,.619,z+.212),(u,.419,z-.06),.119,[pineGreen,moss,leaf][j%3],.669*j)
 sign(-.162,.544,4.112,2.812,.492,'GREENHOUSE','135b52',cream,3)
 G('cue0')
 desk(-2.551,1.233,.055,2.145,1.225,.925,wood,oak)
 herbPot(-2.573,1.237,1.004,1.193,'21653c',1.079)
 sign(-2.593,.616,.589,.462,.422,'A',jade,W)
 G('cue1')
 desk(2.535,-.629,.054,2.196,1.143,.927,wood,oak)
 herbPot(2.637,-.642,1.002,1.193,'226643',.622)
 sign(2.641,-1.222,.584,.462,.422,'B',deep,W,1)
 G('cue2')
 xx=-3.21;yy=-1.249
 cyl(xx,yy,.466,.397,.832,'278ca0',.33,n=23)
 arc(xx-.31,yy,.604,.278,.317,.043,teal,n=19)
 arc(xx,yy,.897,.289,.516,.052,teal,start=0,end=pi,n=20)
 tube((xx+.175,yy,.331),(xx+.848,yy,1.077),.107,'278ca0',.069)
 tube((xx+.786,yy,1.003),(xx+.887,yy,1.131),.07,'388392',.149)
 G('cue4')
 crate(.286,1.397,.042,2.694,.927,.688)
 for i in (-1,0,1):bush(.127+i*.837,1.37,.516,.973,'378d49',True)
 G('cue5');box(.144,1.334,.443,1.401,.762,.821,teal,.088)
 for ix in range(3):
  box(2.177+ix*.581,1.588,.566,.433,.411,1.024,'d2a56c',.032)
  pots(2.177+ix*.587,1.576,1.067,1.078)
 box(.158,.84,.961,.81,.329,.504,ink,.077)
 disc(.15,.641,.953,.203,.146,teal,n=28)
 disc(.15,.544,.953,.158,.163,dark,n=28)
 disc(.151,.437,.954,.094,.039,'76cdd1',n=23)
 box(-.088,.84,1.245,.224,.149,.056,cream,.011)
 pair(-1.077,-1.492,.923,-.819,'de6431','275a77','bag','pass',1.111,1.133)
 shadow(2.51,-.646,.061,3.34,1.762)
def climb():
 begin('climb','stone','2c637e',(-.251,.374,1),1.032)
 wall('f9be66',4.172)
 G('cue0')
 for i in range(6):
  x=1.007+(i-2.5)*.898
  box(x,1.973,2.183,.88,.313,3.713,['1d7e85','388b8d','22818c','264d66','36637c','234f63'][i],.048)
  for j in range(7):
   z=.615+.513*j
   xx=x+.192*sin(i*9+j*4)
   for e in (-1,1):disc(x+.349*e,1.813,z,.018,.03,'b6cbcf',n=7)
   col=['fa7d28','f7c841','cbd256','f05862','eeeabe'][(i+j%2)%5]
   ball(xx,1.787,z,.109+.056*(j%3),.123,.099+.043*(i%2),col,9,5,True)
   disc(xx,1.669,z,.024,.036,ink,n=9)
 box(.898,1.136,.185,5.66,1.762,.297,'26788d',.083)
 for x in (-1.45,.05,1.511,3.167):
  tube((x,2.046,3.964),(x,1.272,4.023),.055,dark)
  disc(x,1.251,4.015,.127,.086,ink)
  disc(x,1.189,4.018,.084,.068,gold)
  a=(x-.083,1.211,4.009)
  b=(x-.109,1.151,.34)
  tube(a,b,.024,linen)
  if x>.2:path([(x+.099,1.241,4.038),(x+.096,1.286,2.315),(x-.021,1.241,1.179),(x-.225,1.274,.943)],.023,red)
  arc(x-.126,1.253,.86,.081,.163,.021,gold,n=16)
 G('cue1')
 sign(-2.789,1.906,3.543,1.808,.555,'CLIMB',red,cream,1)
 sign(-2.77,1.876,2.847,1.837,.447,'10:00  /  14:00',deep,linen,1)
 G('cue2')
 clock(-2.622,1.508,1.818,1.16)
 G('cue3')
 desk(-2.86,.356,.042,1.875,1.413,1.121,deep,oak)
 counterTill(-2.83,.243,1.235,1.008)
 G('cue4')
 x=2.923;y=-1.336
 for h in [.17,.726,1.272]:
  box(x,y,h,1.815,1.101,.132,walnut,.047)
  for i in (-1,1):sneaker(x+i*.4-.048,y-.22,h+.069,.88,[saff,'53bbb5',vivid][int(h*1.91)])
 for i in [-1,1]:
  box(x+.842*i,y+.113,.711,.094,.904,1.403,walnut,.032)
 G('cue5')
 sign(x,-1.963,.759,1.663,.321,'SHOE RENTAL',red,cream,5)
 G('cord')
 for i in range(5):
  tube((-.616+.175*i,-.582,.059),(-.463+.175*i,-.582,.059),.034,gold,n=8)
 pair(-1.39,-1.331,.73,-1.035,'1b8285','ec7540','bag','pass',1.14,1.102)
 shadow(x,-1.244,.041,2.884,1.514)



# Streets, rivers and workshops. Animation origins are mechanical axes
# in metres in the geometry's coordinate system. Projected labels stay
# out of GLB geometry to preserve the resolution of the live type.
def pivot(tag,x,y,z,parent=None):
 G(tag);joints[tag]=((x,y,z),0,parent)
def pillar(x,y,z,h,c=jade):
 revolve(x,y,z,[(.127,0),(.139,.06),(.129,.16),(.084,.31),(.074,.33),(.054,h-.043),(.093,h-.028),(.082,h)],c,13)
 ball(x,y,z+h+.042,.077,.077,.084,gold,13,7)
def swag(x1,x2,y,h):
 pts=[(x1+(x2-x1)*j/20,y,h-.184*sin(pi*j/20))for j in range(21)]
 path(pts,.014,walnut,6)
 for j in range(1,20,2):
  a,b,c=pts[j]
  cyl(a,b,c-.02,.029,.05,walnut,n=8)
  ball(a,b,c-.084,.048,.049,.068,'ffdd81',9,6)
def hring(x,y,z,r,t,c,n=38):
 path([(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z) for i in range(n+1)],t,c,7)

def fairWheel():
 begin('fairWheel','stone',red,(.193,.364,1),1.063)
 x,y,z=-.957,1.348,2.954
 G('cue0')
 for j in [-1,1]:
  v=y+.488*j
  for s in [-1,1]:
   box(x+s*1.31,v,.173,.64,.366,.287,ink,.044)
   tube((x+s*1.31,v,.268),(x,v,z),.086,teal,.117,14)
   tube((x+s*1.31,v-.063,.274),(x,v-.067,z),.031,honey,n=10)
   disc(x+s*1.309,v-.138,.182,.047,.11,gold)
  tube((x-1.06,v,.716),(x+1.06,v,.716),.048,teal)
 disc(x,y,z,.136,1.451,ink)
 pivot('cue0_rim',x,y,z)
 for b in [-1,1]:
  v=y+b*.204
  for r,col,sz in [(1.829,red,.058),(1.566,'fce4a2',.053),(.918,'e46442',.035),(.392,gold,.028)]:
   arc(x,v,z,r,r,sz,col,n=64)
  for i in range(12):
   a=i*pi/6
   def pt(r,d=0):return (x+r*cos(a+d),v,z+r*sin(a+d))
   tube(pt(.129),pt(1.831),.034,linen,n=8)
   for s in [-1,1]:
    tube(pt(.913),pt(1.583,s*pi/6),.021,honey,n=7)
    tube(pt(1.571),pt(1.828,s*pi/12),.018,red,n=6)
    a1,v1,b1=pt(1.826,pi/12)
   ball(a1,v1-.042,b1,.072,.066,.071,'ffee9d',10,6)
 for i in range(12):
  a=pi*i/6;u=x+1.829*cos(a);w=z+1.829*sin(a)
  disc(u,y-.207,w,.061,1.036,deep,n=12)
  disc(u,y-.763,w,.082,.085,gold,n=11)
 back=y
 y-=.686
 # Cabins hang vertically as the wheel turns. Each is counter-rotated.
 for i in range(12):
  a=i*pi/6;u=x+1.829*cos(a);w=z+1.829*sin(a)
  c=[jade,vivid,blue,saff][i%4]
  pivot('cue5_car'+str(i),u,y,w,'cue0_rim')
  tube((u,y,w),(u,y,w-.179),.032,ink)
  box(u,y,w-.385,.496,.32,.333,'9cdceb',.062)
  box(u,y,w-.488,.579,.364,.178,c,.079)
  box(u,y,w-.553,.47,.327,.058,bronze,.028)
  box(u,y,w-.175,.6,.447,.143,c,.066)
  box(u,y,w-.223,.598,.449,.043,cream,.019)
  for j in [-1,0,1]:
   box(u+.242*j,y-.15,w-.31,.029,.064,.196,linen,.012)
  for j in [-1,1]:disc(u+.124*j,y-.181,w-.491,.027,.028,W,n=10)
 y=back
 G('cue0')
 disc(x,y-.547,z,.373,.177,red,n=44)
 disc(x,y-.646,z,.302,.037,cream,n=44)
 disc(x,y-.679,z,.254,.071,jade,n=36)
 paintStar(x,y-.722,z,.229,saff)
 G('cue2')
 x=2.546;u=.97
 desk(x,u,.026,2.164,1.251,1.116,red,oak)
 for j in [-1,1]:pillar(x+.893*j,u+.359,.037,2.657,red)
 for i in range(9):
  b=x+(i-4)*.259;c=vivid if i%2 else linen
  beam((b,u+1,2.793),(b,u-.84,2.369),.257,.127,c)
  box(b,u-.829,2.29,.263,.172,.262,c,.071)
  ball(b,u-.823,2.202,.13,.086,.132,c,12,7)
 G('cue1')
 sign(x,u+.287,2.991,2.122,.539,'SKY WHEEL',red,cream,0)
 sign(x,u-.714,.714,1.683,.427,'20 MIN WAIT',teal,linen,1)
 G('cue3')
 counterTill(x+.452,u,1.181,1)
 for j in range(3):
  for k in range(2):hring(x-.72+.265*j,u-.182,1.212+k*.107,.097,.043,[jade,red,blue][j],16)
 G('cue4')
 for i in [-1,1]:
  for j in range(3):pillar(i*1.72+j*.94*i,-1.798,.025,.694)
  for j in [0,1]:
   path([(i*(1.72+.94*j+.094*t),-1.798,.677-.146*sin(pi*t/10))for t in range(11)],.037,red)
 G('land')
 for i in [-1,1]:bush(i*3.577,.095,.024,1.18,leaf,True)
 pair(-.829,-1.268,.91,-1.019,'f3a826','167e8a','bag','pass',1.064,1.107)

def spool(x,y,z,c,k=1):
 cyl(x,y,z+.164*k,.112*k,.289*k,c,n=21)
 for i in range(6):cyl(x,y,z+.065*k+i*.038*k,.121*k,.033*k,c,n=18)
 for h in [.023,.312]:cyl(x,y,z+h*k,.129*k,.04*k,linen,n=19)
 cyl(x,y,z+.336*k,.047*k,.012*k,walnut,n=14)

def tailorShop():
 begin('tailorShop','wood',walnut,(-.291,.432,1),1.072)
 wall('8bb3a8',3.624)
 G('cue0')
 sign(.57,2.002,3.143,3.186,.591,'MAPLE  TAILORS',deep,cream)
 window(2.956,2.011,2.596,1.358,1.695,'75b1c8')
 sign(-2.662,1.989,3.142,1.545,.515,'ALTERATIONS',walnut,cream,0)
 # Wool jackets suspended on turned wood hangers.
 x,y=-2.48,.89
 for i in [-1,1]:
  pillar(x+i*1.168,y,.047,2.627,walnut)
  box(x+i*1.168,y,.15,.132,1.178,.152,walnut,.062)
 tube((x-1.208,y,2.623),(x+1.208,y,2.623),.049,bronze)
 for i,col in enumerate([red,teal,blue]):
  q=x+(i-1)*.685;v=y+.141*(1-i)
  arc(q,y,2.579,.082,.089,.018,gold,pi*.41,0,pi*1.53,13)
  for s in [-1,1]:
   tube((q,y,2.46),(q+s*.333,v,2.216),.037,oak)
   tube((q+s*.204,v,2.111),(q+s*.329,v-.08,1.468),.113,col,.097,14)
   tube((q+s*.329,v-.08,1.491),(q+s*.341,v-.085,1.437),.101,cream,n=12)
  box(q,v,1.802,.524,.317,.951,col,.086)
  for s in [-1,1]:
   beam((q+.19*s,v-.166,2.283),(q+.012*s,v-.166,2.032),.096,.041,linen)
   box(q+s*.156,v-.164,1.581,.142,.024,.057,cream,.009)
  for k in range(4):disc(q,v-.164,2.025-.156*k,.024,.04,gold,n=9)
 G('cue1')
 x=-2.873;y=-1.271
 revolve(x,y,.043,[(.46,0),(.461,.072),(.21,.13),(.154,.201),(.078,.22),(.055,1.388)],walnut)
 revolve(x,y,1.072,[(.372,0),(.383,.09),(.311,.274),(.27,.479),(.375,.761),(.366,.951),(.32,1.032),(.14,1.081),(.124,1.15)],'dfab78',29)
 for c,h,r in [(honey,2.251,.173),(deep,1.55,.285),(gold,1.584,.289)]:cyl(x,y,h,r,.076,c,n=28)
 for i in [-1,1]:
  path([(x+i*r,y-d,z)for r,d,z in [(.241,.209,1.524),(.292,.227,1.809),(.288,.198,2.043),(.168,.095,2.143),(.082,.129,2.09),(.112,.381,1.792),(.207,.336,1.274)]],.021,cream)
 ball(x,y,2.353,.102,.102,.102,walnut,16,9)
 G('cue2')
 desk(1.693,.912,.035,3.757,1.651,1.192,teal,'ca8452')
 for i in range(9):spool(.236+i*.361,1.456,1.253,palette[i%8],1.093)
 box(.754,.718,1.269,1.163,.768,.073,red,.036,-.12)
 G('cue3')
 box(1.578,.11,1.295,3.428,.193,.041,'f7ce67',.014)
 for i in range(55):
  box(.017+i*.058,.106,1.322,.009,.124 if i%5==0 else .066,.017,ink)
 G('cue4')
 clock(-.55,1.958,2.199,1.254)
 G('cue5')
 # Cast iron sewing machine with a balanced flywheel.
 x,y,z=2.247,.722,1.259
 box(x,y,z+.058,1.603,.742,.114,walnut,.042)
 box(x,y,z+.143,1.447,.528,.075,ink,.029)
 box(x+.394,y,z+.532,.397,.369,.84,deep,.126)
 box(x-.03,y,z+.857,1.233,.359,.356,ink,.126)
 box(x-.507,y,z+.715,.28,.352,.596,ink,.099)
 box(x+.13,y-.181,z+.857,.616,.025,.021,gold)
 for d in [-1,1]:disc(x+d*.294,y-.18,z+.861,.043,.043,gold,n=16)
 tube((x-.5,y,z+.121),(x-.5,y,z+.517),.028,ice,n=10)
 tube((x-.453,y,z+.358),(x-.453,y,z+.572),.044,bronze,n=11)
 box(x-.498,y,z+.221,.146,.092,.044,W)
 spool(x+.221,y,z+1.028,rose,.873)
 x+=.687;z+=.873
 pivot('cue5_drive',x,y,z)
 arc(x,y,z,.324,.324,.049,dark,pi*.5,n=28)
 for i in range(6):tube((x,y,z),(x,y+.312*cos(i*pi/3),z+.312*sin(i*pi/3)),.024,gold,n=6)
 tube((x-.126,y,z),(x+.141,y,z),.076,ink)
 G('cue5')
 for j in range(3):
  for u in range(4):spool(.833+.373*u,1.584,1.934+j*.312,palette[(u+3*j)%8],.775)
  box(1.388,1.781,1.896+.312*j,1.571,.632,.067,walnut,.012)
 pair(-.846,-1.035,1.139,-1.286,'cb6235','176564','bag','apron',1.14,1.087)


def dragonCrew():
 begin('dragonCrew','wood',teal,(-.246,.466,1),1.043)
 G('bank')
 box(0,1.399,.083,7.992,1.97,.12,'4fb7bf',.045)
 for i in range(62):
  u=(i%13-6)*.602;v=.566+(i//13)*.403
  box(u+.11*sin(i),v+.087*cos(i),.149,.098+.349*R.random(),.033,.012,['f4f8ce','96e0d8','398f9d'][i%3])
 for i in range(9):
  cyl(-3.808+.952*i,.362,.226,.109,.439,walnut,n=14)
  for h in [.308,.37]:cyl(-3.808+.952*i,.362,h,.117,.039,cream,n=16)
 G('cue0')
 y=1.364
 def prow(s):
  return (s*2.722,.466*(1-.659*s**6),.226+.39*s**4)
 for j,col in enumerate([red,'bf381e',teal,'11634b',gold,red]):
  rows=[]
  for s in np.linspace(-1,1,30):
   x,r,z=prow(s)
   v=r*(.742+.062*j);w=z+[0,.155,.249,.403,.521,.593][j]
   h=[.163,.119,.163,.13,.124,.081][j]
   rows.append([(x,y-v,w),(x,y+v,w),(x,y+v,w+h),(x,y-v,w+h)])
  ringmesh(rows,col)
 for f in [-1,1]:
  for i in range(20):
   x,r,z=prow((i-9.5)/10)
   for j in [0,1]:
    k=.058*j
    b=y+f*r*.936
    ball(x+k,b,z+.298+j*.133,.159,.044,.119,['098578','178b6c','42a078','25804c'][(i+j*3)%4],11,6)
    ball(x-.031+k,b+f*.022,z+.26+j*.133,.089,.041,.045,saff,9,5)
 for i in range(8):
  x,r,z=prow((i-3.5)*.227)
  box(x,y,z+.697,.317,r*1.809,.074,'eeaf55',.032)
  for k in [-1,1]:cyl(x,y+k*r*.687,z+.74,.031,.023,bronze,n=8)
 # Creek dragon with layered jaw, nostrils, horn forks and a gilded mane.
 G('cue1')
 x=-2.733;z=1.91
 for t in np.linspace(0,1,9):
  ball(x+.368-.418*t,y,.961+t,.237,.239+.114*t,.299,teal,13,9)
  ball(x+.13-.453*t,y,.961+t,.126,.236,.132,saff,13,7)
 for i in range(11):
  u=i/10
  p=(x+.242+.4*u,y,2.087-1.011*u)
  tube(p,(p[0]+.218+.17*sin(pi*u),y,2.505-1.406*u),.136,red,.002)
 ball(x,y,z,.443,.399,.416,'159378',22,13)
 ball(x-.418,y,z-.155,.469,.326,.143,red,21,10)
 ball(x-.477,y,z+.076,.448,.321,.162,'f7c149',23,11)
 ball(x-.792,y,z+.194,.142,.255,.129,vivid,19,11)
 for i in [-1,1]:
  ball(x-.262,y+i*.312,z+.211,.196,.144,.203,linen,20,12)
  ball(x-.321,y+i*.409,z+.191,.107,.083,.122,ink,16,11)
  ball(x-.357,y+i*.466,z+.238,.037,.027,.042,snow,10,7)
  ball(x-.793,y+i*.152,z+.277,.063,.066,.064,deep,10,7)
  tube((x-.57,y+i*.249,z+.022),(x-.55,y+i*.235,z-.105),.055,'fff9de',.008)
  path([(x-.431,y+i*.361,z+.287),(x-.269,y+i*.391,z+.414),(x-.111,y+i*.361,z+.486),(x+.131,y+i*.344,z+.412)],.051,red)
  seq=[(x+.061,y+i*.24,z+.239),(x+.167,y+i*.303,z+.531),(x+.394,y+i*.359,z+.641),(x+.511,y+i*.414,z+.863)]
  for t in range(3):tube(seq[t],seq[t+1],.095-t*.015,gold,.013 if t==2 else .083)
  tube(seq[1],(x+.133,y+i*.372,z+.779),.049,gold,.002)
  path([(x-.751+.796*t,y+i*(.223+.398*sin(t*pi*.812)),z+.17-.456*t+.119*sin(t*6.28))for t in np.linspace(0,1,15)],.018,gold,6)
 G('cue5')
 for i in range(7):
  a=(i-3)/3
  tube((2.398,y,.863),(3.589-.322*abs(a),y+a*.336,1.613+a*.617),.165,[red,honey,jade][i%3],.017)
 tube((2.292,y+.12,1.09),(2.292,y+.12,3.41),.039,walnut)
 for j in range(11):
  x=2.292+j*.139
  beam((x,y+.12,3.203-.301*j/11),(x+.149,y+.12,3.203-.301*(j+1)/11),.618*(1-j/11),.05,vivid)
 ball(2.292,y+.12,3.427,.072,.072,.078,saff)
 G('cue2')
 x=-1.518;u=1.244;z=1.026
 revolve(x,u,z,[(.307,0),(.386,.054),(.506,.192),(.525,.407),(.499,.576),(.418,.688)],red)
 for k in [0,.631]:cyl(x,u,z+k+.043,.449,.106,walnut,n=42)
 cyl(x,u,z+.731,.418,.028,linen,n=34)
 for k in range(18):
  a=k*tau/18
  ball(x+.46*cos(a),u+.46*sin(a),z+.612,.044,.044,.049,saff,9,7)
 # A little seated drummer. The raised hand is the beater pivot.
 G('cue5_caller')
 q=x+.868
 ball(q,y+.126,z+.92,.276,.232,.383,'216086',20,11)
 ball(q-.087,y+.126,z+1.476,.309,.276,.33,'f5b67e',20,12)
 ball(q-.012,y+.152,z+1.601,.327,.279,.281,'39242b',18,11)
 cyl(q-.046,y+.124,z+1.641,.341,.086,vivid,n=28)
 ball(q-.291,y-.087,z+1.481,.034,.033,.034,ink,10,6)
 ball(q-.388,y+.083,z+1.481,.034,.033,.034,ink,10,6)
 tube((q,y-.047,z+1.019),(x+.793,u,z+1.25),.078,blue,.075)
 ball(x+.793,u,z+1.25,.105,.091,.099,'f4b077',13,8)
 for j in [-1,1]:
  tube((q+.028,y+j*.163,z+.743),(q-.134,y+j*.181,z+.452),.079,ink,.068)
  tube((q-.134,y+j*.181,z+.452),(q-.037,y+j*.211,z+.052),.069,ink,.055)
 pivot('cue4_mallet',x+.793,u,z+1.25)
 tube((x+.793,u,z+1.25),(x-.027,u,z+1.131),.036,oak,.066)
 ball(x-.029,u,z+1.131,.101,.094,.099,red,15,9)
 for i in range(4):
  x=.292+i*.503
  pivot('cue3_oar'+str(i),x,y-.445,1.055)
  tube((x-.302,y-.129,1.93),(x+.162,y-.69,.534),.035,'d97729')
  tube((x-.408,y-.128,1.936),(x-.191,y-.128,1.936),.039,walnut)
  beam((x+.115,y-.654,.69),(x+.273,y-.824,.235),.186,.069,'ed8e33')
  beam((x+.132,y-.671,.638),(x+.171,y-.709,.531),.19,.073,'e84020')
 G('edge')
 for f in [-1,1]:
  x=3.307*f;v=-1.356
  lifeRing(x,v,.564,.377)
  for s in [-1,1]:
   pillar(x+s*.499,v+.145,.022,.679,walnut)
   tube((x-.512,v+.145,.679),(x+.512,v+.145,.679),.036,cream)
 pair(-.88,-1.371,1.005,-1.251,'6a3893','d94c2a','cap','coach',1.039,1.061)

def filmSet():
 begin('filmSet','wood',ink,(.289,.372,1),1.07)
 wall('132b4a',4.047)
 G('cue0')
 for i in range(84):
  x=R.uniform(-3.747,3.691);z=R.uniform(.747,3.886)
  if i%9:disc(x,2.057,z,.012+R.random()*.029,.039,'a6bdef',8)
  else:paintStar(x,2.021,z,.057+.072*R.random(),linen)
 x=-1.382;y=1.371;z=1.984
 pivot('cue0_moon',x,y,z)
 ball(x,y,z,1.236,.588,1.236,'f0dea4',36,23)
 for i in range(19):
  r=R.uniform(.239,1.018)
  u=r*cos(i*2.4);v=r*sin(i*2.4)
  a=x+u;b=y-.574*(1-(r/1.236)**2)**.5;c=z+v
  k=.053+R.random()*.098
  ball(a,b,c,k,k*.74,k,'c8ab86',11,6)
  ball(a+.026,b-.021,c+.014,k*.773,k*.771,k*.807,'deca96',12,7)
 # Lathed retro rocket with swept fins and a porthole.
 x=.819;y=1.557;z=1.379
 pivot('cue2_rocket',x,y,z)
 revolve(x,y,z,[(.231,.087),(.342,.215),(.443,.602),(.426,1.133),(.353,1.362),(.266,1.562)],linen,31)
 revolve(x,y,z,[(.337,1.395),(.239,1.608),(.051,1.832),(.009,1.901)],red,26)
 for j in [-1,1]:
  beam((x+j*.312,y,z+.66),(x+j*.681,y,z-.014),.183,.13,red)
  beam((x+j*.297,y,z+.27),(x+j*.593,y,z+.091),.152,.108,red)
 for d,r,col in [(.424,.231,red),(.479,.177,gold),(.508,.154,deep),(.546,.113,blue)]:
  disc(x,y-d,z+.941,r,.091,col,25)
 disc(x-.041,y-.601,z+.983,.041,.019,W,11)
 cyl(x,y,z+.081,.329,.13,ink,.232)
 for i,col in enumerate([vivid,saff]):
  ball(x,y-.039*i,z-.151,.189-.081*i,.163,.329-i*.131,col,17,10)
 G('cue1')
 for i in range(8):
  box(-2.625+.628*i,1.72,.378,.611,.136,.477,ink,.029)
  for k in [-1,1]:box(-2.625+.628*i,1.638,.385+.173*k,.441,.027,.059,linen)
 G('cue3')
 x=2.807;v=1.622;b=2.223
 box(x,v,b,1.561,.293,.943,black,.04)
 sign(x,v-.189,b,1.341,.54,'TAKE  03',dark,cream,3)
 box(x,v,b+.64,1.582,.221,.236,ink,.044)
 for i in range(6):beam((x-.708+i*.256,v-.13,b+.556),(x-.604+i*.256,v-.13,b+.731),.124,.057,linen)
 G('cue4')
 x=3.188;y=-.677;z=1.459
 for i in range(3):
  a=i*tau/3+.361
  u=x+.554*cos(a);v=y+.554*sin(a)
  tube((u,v,.077),(x,y,z),.054,dark,.042,12)
  ball(u,v,.07,.093,.066,.044,ink)
 box(x,y,z+.29,.914,.529,.593,ink,.073)
 for j in [-1,1]:
  disc(x+j*.271,y,z+.814,.287,.291,dark,32)
  disc(x+j*.271,y-.166,z+.814,.217,.049,'587693',32)
  for k in range(5):disc(x+j*.271+.123*cos(1.257*k),y-.208,z+.814+.123*sin(1.257*k),.057,.04,ink,11)
 tube((x-.4,y,z+.276),(x-.683,y+.051,z+.276),.134,black,.246,20)
 G('cue5')
 x=-3.353;y=-.916
 for i in range(3):
  a=i*tau/3
  tube((x+.509*cos(a),y+.509*sin(a),.066),(x,y,.63),.036,ink)
 cyl(x,y,1.479,.041,1.998,black)
 ball(x,y,2.596,.311,.293,.293,red,15,11)
 tube((x+.101,y,2.61),(x+.535,y+.071,2.49),.18,deep,.41,16)
 tube((x+.472,y+.059,2.501),(x+.553,y+.071,2.482),.368,'fffaca',.374,16)
 pair(-1.083,-1.431,1.093,-1.388,'de7741','4273a6','earphones','scarf',1.117,1.064)


def hillTram():
 begin('hillTram','stone',ink,(.269,.431,1),1.063)
 x=.826;y=1.193
 G('cue0')
 for k in [-1,1]:box(0,y+k*.381,.063,8,.098,.11,'6b7975',.027)
 for i in range(22):box((i-10.5)*.349,y,.042,.164,1.101,.042,walnut,.006)
 for j in [-1,1]:
  pillar(j*3.683,y+.447,.056,3.778,ink)
  tube((j*3.683,y+.452,3.673),(j*3.683,y-.412,3.673),.031,ink)
 tube((-3.753,y,3.638),(3.753,y,3.638),.024,dark)
 # Axle boxes, fluted bodywork, sprung trolley and enamel roundels.
 pivot('cue0_tram',x,y,0)
 for col,h,w,r in [(ink,.422,4.756,.272),('9b2520',.698,4.876,.41),('c73b29',1.029,4.987,.451),('f0d19a',1.324,5.034,.163),('9a2821',1.451,4.984,.125),(cream,1.901,4.978,.949),(red,2.41,5.067,.142),('eddcc4',2.541,5.189,.147)]:
  d=1.467 if h>2.4 else 1.307
  box(x,y,h,w,d,r,col,.071)
 box(x,y,2.694,4.149,1.137,.207,'583f35',.087)
 for j in range(10):
  box(x+(j-4.5)*.391,y,2.826,.259,.813,.131,walnut,.046)
 for a in [-1,1]:
  for v in [x-1.777,x-1.135,x+1.135,x+1.777]:
   disc(v,y+a*.437,.343,.268,.324,dark)
   disc(v,y+a*.594,.343,.172,.078,'78878c')
   disc(v,y+a*.651,.343,.078,.039,bronze)
  for i in range(7):
   xx=x+(i-3)*.697
   box(xx,y+a*.659,1.916,.584,.053,.683,'34677a',.016)
   box(xx,y+a*.69,1.996,.576,.017,.476,'75b9c4',.008)
   beam((xx-.191,y+a*.705,1.833),(xx+.057,y+a*.705,2.184),.036,.009,'bfe2df')
   box(xx,y+.704*a,2.192,.604,.028,.039,linen)
  v=x+a*2.499
  for q in [-1,1]:
   box(v,y+.287*q,1.967,.078,.484,.579,'2c5368',.029)
   box(v+a*.038,y+.287*q,2.024,.032,.474,.353,'71acbf',.012)
   tube((v,y+.391*q,.787),(v+a*.089,y+.391*q,.787),.097,linen,n=21)
   tube((v,y,1.103),(v+a*.138,y,1.103),.192,ink,.163,24)
  tube((v+a*.133,y,1.103),(v+a*.158,y,1.103),.143,'ffeb9f',n=21)
  box(x,y+a*.664,.814,4.944,.038,.03,gold)
 for i in range(46):
  box(x+(i-22.5)*.106,y-.662,1.008,.023,.027,.316,'9a3323')
 for a in [-1,1]:
  path([(x,y,2.983),(x+.486*a,y,3.276),(x,y,3.626)],.037,dark)
 tube((x-.276,y,3.601),(x+.293,y,3.601),.042,black)
 G('cue1')
 box(-2.911,1.719,1.563,.133,.267,3.07,teal,.053)
 sign(-2.826,1.551,3.016,1.666,.56,'OLD TOWN',jade,cream,0)
 sign(-2.826,1.524,2.382,1.626,.456,'END CLOSED',red,cream,1)
 G('cue2')
 pillar(3.48,-1.041,.033,2.795,teal)
 clock(3.471,-1.068,2.833,1.217)
 G('cue3')
 x=-2.797;y=-1.094
 box(x,y,.314,1.82,1.153,.572,'386852',.081)
 for i in range(3):
  u=x+(i-1)*.517
  pots(u,y,.632,1.098+.16*cos(i))
 sign(x,y-.62,.383,1.796,.404,'FLOWER MARKET',deep,linen,3)
 G('cue4')
 seat(2.437,-1.384,.039,.859)
 G('cue5')
 for i in range(5):
  box(.046,-2.139+.082*i,.046,1.726,.045,.018,'ffedb5',.012)
 pair(-.903,-1.17,.829,-.797,'e88722','25536b','bag','coach',1.086,1.138)

def harvest(x,y,z,k,c):
 ball(x,y,z,k*.105,k*.099,k*.094,c,12,8)
 ball(x+.042*k,y+.007*k,z+.052*k,k*.066,k*.081,k*.058,c,10,7)
 tube((x,y,z+k*.069),(x-.025*k,y+.015*k,z+.157*k),.012*k,walnut,n=7)
 leafShape((x,y,z+.095*k),(x+.087*k,y-.037*k,z+.173*k),.043*k,pineGreen,1.39)
def fruitTree(x,y,k,col):
 def v(a,b,c):return x+a*k,y+b*k,.042+c*k
 tube(v(0,0,0),v(.122,-.041,1.798),.169*k,walnut,.088*k,11)
 for a in range(6):
  t=a*1.034
  tube(v(0,0,.221),v(.369*cos(t),.308*sin(t),.012),.126*k,'764431',.013*k,9)
  p=v(.093,0,.586+.116*a)
  q=v(.683*cos(t),.649*sin(t),1.487+.296*(a%3))
  tube(p,q,.082*k,'8d4b32',.046*k,9)
 for j in range(9):
  a=j*2.399
  d=(.791-.061*j)if j<8 else 0
  u=d*cos(a);b=d*sin(a);h=1.61+.121*j
  green=['4d913d','23724b','55a255','639f35','689f44']
  ball(*v(u,b,h),k*.541,k*.498,k*.498,green[(j+2)%5],11,8)
  for l in range(6):
   t=1.0472*l
   X=u+.356*cos(t);Y=b+.347*sin(t)
   ball(*v(X,Y,h+.155*cos(2*t+1)),.291*k,.244*k,.227*k,green[(j+l+3)%5],9,6)
  for l in [0,1,2]:
   ang=a+l*.893-.893
   X=u+.635*cos(ang);Y=b+.603*sin(ang)
   harvest(*v(X,Y,h-.157+.114*l),1.149*k,col if (j+l)%3 else ('eb4221' if col=='db3024' else 'c5db43'))
def appleFarm():
 begin('appleFarm','grass',walnut,(-.246,.429,1),1.061)
 G('cue1')
 for i in range(16):
  x=(i-7.5)*.476
  box(x,1.933,.593,.227,.147,1.112,cream,.033)
  cyl(x,1.936,1.203,.156,.209,linen,.005,4)
 for h in [.388,.911]:box(0,2.017,h,7.809,.084,.133,'cf994f')
 for i in range(13):
  x=(i-6)*.591
  if abs(x+.336)>1.477:bush(x,1.235,.011,.943,moss,True)
 G('cue0')
 fruitTree(-2.637,.858,1.068,'acd341')
 G('cue2')
 fruitTree(2.412,.768,1.231,'db3024')
 G('cue3')
 x=-2.968;y=-1.431;z=.053
 for i in range(24):
  a=i*pi/12
  box(x+.519*cos(a),y+.519*sin(a),z+.309,.146,.071,.561,[oak,wood,honey][i%3],.023,a+pi/2)
 for h in [.131,.51]:hring(x,y,z+h,.551,.033,dark)
 cyl(x,y,z+.397,.489,.117,walnut,n=27)
 arc(x,y,z+.569,.514,.481,.029,'875031',.431,0,pi,19)
 for i in range(17):
  r=.401*(1-i/17)**.54
  harvest(x+r*cos(2.399*i),y+r*sin(2.399*i),z+.531+i*.014,1.186,'c82917' if i%3 else 'f05921')
 G('cue4')
 for i in range(5):
  a=1.411*i+.231
  harvest(2.347+.481*cos(a),-.972+.445*sin(a),.163,1.336,'e24427')
 G('cue5')
 x=-.125;y=1.46
 for j in [-1,1]:
  box(x+1.027*j,y,1.552,.149,.163,3.033,wood,.018)
  ball(x+1.027*j,y,3.104,.139,.139,.147,oak,11,6)
 sign(x,y-.075,2.627,2.255,.716,'$8  /  BASKET',walnut,cream,5)
 sign(x,y-.097,3.264,2.378,.514,'APPLE  ORCHARD',red,linen,2)
 G('cue3')
 x=3.172;y=-1.559
 crate(x,y,.041,1.191,1.158,.659)
 for i in range(3):
  for j in range(3):harvest(x+(i-1)*.292,y+(j-1)*.305,.657+.062*cos(i+j),1.437,'be3823')
 for j in range(5):harvest(x+.241*cos(j*1.257),y+.247*sin(j*1.257),.886,1.271,'eb5329')
 pair(-1.085,-1.129,.87,-1.028,'168392','db7126','bag','apron')


def balloonTrip():
 begin('balloonTrip','grass',ink,(.213,.346,1),1.06)
 x=-1.862;y=.909
 shadow(x,y,.049,3.125,2.473,.51)
 pivot('cue0_airship',x,y,.138)
 # Patterned textile panels animated as a complete hanging assembly.
 profile=[(.309,1.249),(.323,1.362),(.428,1.541),(.817,1.956),(1.166,2.524),(1.347,3.023),(1.371,3.347),(1.311,3.694),(1.239,3.902),(1.007,4.228),(.721,4.46),(.399,4.599),(.014,4.636)]
 for i in range(16):
  for j,((a,h),(b,k)) in enumerate(zip(profile,profile[1:])):
   col=[vivid,'f49336',saff,red][i%4]
   if j in [1,2,5,6,9,10]:col=([linen,teal,'ffeb97',jade][i%4] if j in [5,6]else 'f9dd98' if i%2 else 'd44926')
   def row(r,z):
    u=[]
    for l in range(7):
     t=2*pi*(i+l/6)/16;v=r*(1+.052*sin(pi*l/6))
     u.append((x+v*cos(t),y+v*sin(t),z))
    return u
   geo(row(a,h)+row(b,k),[(s,s+1,s+8,s+7)for s in range(6)],col,True)
  if i%2==0:
   t=i*pi/8
   path([(x+r*cos(t),y+r*sin(t),z) for r,z in profile],.013,'b25d28',6)
 for n in range(8):
  a=n*pi/4
  tube((x+.293*cos(a),y+.293*sin(a),.647),(x+.431*cos(a),y+.431*sin(a),1.551),.017,deep)
  tube((x+.431*cos(a),y+.431*sin(a),1.551),(x+.84*cos(a),y+.84*sin(a),1.969),.013,walnut)
 hring(x,y,1.246,.309,.034,walnut)
 cyl(x,y,.846,.151,.184,dark,n=14);cyl(x,y,.953,.107,.044,gold,n=15)
 pivot('cue3_car',x,y,.347,'cue0_airship')
 box(x,y,.458,.756,.644,.464,wood,.103)
 for i in range(6):box(x,y,.267+i*.075,.761+.012*i,.662,.046,['e4ab6d','bc783b'][i%2],.019)
 for i in range(8):box(x+(i-3.5)*.107,y-.33,.481,.022,.031,.394,'d99758')
 box(x,y,.711,.861,.727,.099,walnut,.046)
 G('cue1')
 x=3.585;v=.342;z=3.928
 pillar(x,v,.019,z,deep)
 pivot('cue1_wind',x,v,z)
 for k in range(7):
  f=k/7;g=(k+1)/7
  tube((x-f*1.341,v-.174*f,z-f**2*.29),(x-g*1.341,v-.174*g,z-g**2*.29),.221-f*.119,red if k%2==0 else snow,.221-g*.119,18)
 G('cue5')
 x=1.514;y=1.461
 desk(x,y,.048,2.983,1.339,1.157,teal,oak)
 sign(x,y+.245,2.837,2.756,.548,'VISITOR CENTER',ink,cream,5)
 for j in [-1,1]:pillar(x+j*1.39,y+.504,.03,2.438)
 for j in range(13):
  b=x+(j-6)*.245
  beam((b,y+.494,2.571),(b,y-.771,2.263),.246,.097,'f1a438' if j%2 else cream)
  box(b,y-.783,2.163,.241,.119,.274,honey if j%2 else cream,.049)
 G('cue2')
 sign(x+.057,y-.719,.771,2.541,.404,'TICKETS',red,linen,2)
 counterTill(x-.699,y,1.221,.871);pots(x+.803,y,1.201,.93)
 G('cue4')
 for c,u in [(red,2.551),(jade,3.196)]:bag(u,-1.542,.076,.94,c)
 for i in range(4):bush(-3.534+i*.447,-1.599,.044,.818,leaf,True)
 pair(-.852,-1.196,1.019,-1.117,'1d72af','d24b29','bag','pass')

def crescent(x,y,z,k,a=0):
 # Filled half-moon with a pleated seam. The pressed folds follow the arch.
 def p(u,v,w):
  return x+k*(u*cos(a)-v*sin(a)),y+k*(u*sin(a)+v*cos(a)),z+k*w
 curve=np.linspace(-1,1,23)
 mesh=[]
 for t in curve:
  h=(1-t*t)**.61
  u=.34*t;d=.12*t*t
  mesh.append([p(u,d+.154*h*cos(t0),.035+.117*h+.137*h*sin(t0))for t0 in np.linspace(0,2*pi,16,endpoint=False)])
 ringmesh(mesh,linen,True)
 for i in range(11):
  a1=(i-5)/5.66;u=.329*a1;v=.117*a1*a1
  h=(1-a1*a1)**.623
  beam(p(u-.042,v,.047+.208*h),p(u+.012,v-.021,.056+.333*h),.087*k,.054*k,'ffefc6')
  beam(p(u+.012,v-.04,.053+.33*h),p(u+.045,v-.019,.059+.223*h),.033*k,.037*k,'e4c495')
 path([p(.326*t,.113*t*t,.073+.318*(1-t*t)**.63)for t in curve],.018*k,'fff6d1',6)

def basketSteam(x,y,z,k):
 for j in range(3):
  h=z+j*.209*k
  cyl(x,y,h+.131*k,.659*k,.231*k,'d49b5d',n=37)
  for i in [.026,.173]:hring(x,y,h+i*k,.657*k,.023*k,'b67137',35)
 cyl(x,y,z+.636*k,.602*k,.039*k,'86502c',n=34)
 for j in range(3):crescent(x+.311*k*cos(j*2.094),y+.327*k*sin(j*2.094),z+.65*k,k*.719,j*2.094+1.571)

def dumpling():
 begin('dumpling','wood',red,(-.252,.49,1),1.077)
 wall('fee1b1',3.68)
 G('cue0')
 box(0,1.992,2.437,7.652,.109,1.674,'b6472b')
 for i in range(14):box((i-6.5)*.553,1.905,2.425,.047,.057,1.664,wood)
 for i in range(4):box(0,1.886,1.727+.451*i,7.498,.046,.048,oak)
 sign(0,1.785,2.946,3.406,.688,'DUMPLING  CLASS',teal,linen)
 for i in [-1,1]:
  x=i*3.011
  cyl(x,1.204,3.489,.031,.456,walnut)
  ball(x,1.204,2.859,.349,.357,.512,'e54027',18,12)
  for k in range(11):
   t=k*2*pi/11
   path([(x+.349*cos(t)*cos(u),1.204+.361*sin(t)*cos(u),2.859+.511*sin(u))for u in np.linspace(-1.196,1.196,9)],.012,'ff9f44',6)
  for s in [-1,1]:cyl(x,1.204,2.859+.451*s,.161,.106,gold)
  cyl(x,1.204,2.182,.044,.324,red,n=7)
 G('cue1')
 desk(0,1.089,.047,6.915,1.499,1.2,red,'d49253')
 for j,col in enumerate(['fae7c8','93d3cb','eee8dd']):
  u=-1.609+j*.841;v=1.086
  revolve(u,v,1.293,[(.19,0),(.219,.046),(.347,.266),(.373,.341),(.343,.368),(.296,.301)],col)
  for k in range(17):
   ball(u+.262*cos(k*2.399)*(k/17)**.55,v+.255*sin(k*2.399)*(k/17)**.55,1.637+.132*(1-k/17),.068,.053,.074,[moss,rose,leaf,'edd093','ae6e48'][k%5],8,5)
 G('cue2')
 tube((-1.594,1.07,1.638),(-1.292,1.235,2.213),.026,oak)
 ball(-1.284,1.23,2.19,.061,.061,.059,walnut)
 basketSteam(2.576,.933,1.246,.91)
 G('cue4')
 x=-2.909;y=-1.261
 desk(x,y,.039,1.839,1.501,.99,jade,wood)
 basketSteam(x,y,1.065,1.103)
 basketSteam(-2.782,1.115,1.233,.867)
 G('cue3')
 x=0;y=-1.541
 box(x,y,.931,2.641,1.442,.188,'dca36a',.064)
 for i in [-1,1]:
  for j in [-1,1]:box(x+i*1.136,y+j*.518,.477,.174,.174,.861,walnut,.017)
 for i in range(5):cyl(x-.889,y+.096,1.043+.026*i,.294,.021,linen,n=23)
 cyl(x,y,1.036,.517,.018,'f0c17b',n=30)
 crescent(x,y-.076,1.052,1.614,-.128)
 tube((x+.711,y+.478,1.163),(x+.969,y-.52,1.163),.081,wood)
 tube((x+.757,y+.281,1.163),(x+.922,y-.353,1.163),.141,oak)
 G('cue5')
 x=2.943;y=-1.284
 desk(x,y,.043,1.693,1.591,1.014,walnut,'c98445')
 box(x,y,1.122,1.546,1.498,.07,'fcdeb0',.024)
 for j in range(3):
  for i in [-1,1]:crescent(x+i*.332,y+(j-1)*.428,1.159,.869,-.033)
 pair(-1.543,-.447,1.42,-.361,'117e7b','e04f26','apron','apron',1.134,1.112)


def naturalLine(pts,rad,c,n=10,steps=4):
 # Smooth, tapered brushstroke with Catmull-Rom spine and parallel-transport section.
 pp=[Vector(p)for p in pts];size=len(pp);knots=[]
 for j in range(size-1):
  p,q,r,s=[pp[min(size-1,max(0,k))] for k in (j-1,j,j+1,j+2)]
  for t in np.linspace(0,1,steps,endpoint=False):
   t=float(t);mid=q+.5*t*(r-p+t*(2*p-5*q+4*r-s+t*(3*q-3*r+s-p)))
   knots.append((mid,rad[j]+t*(rad[j+1]-rad[j])))
 knots.append((pp[-1],rad[-1]));rows=[];u=None
 for j,(p,r)in enumerate(knots):
  d=(knots[min(len(knots)-1,j+1)][0]-knots[max(0,j-1)][0]).normalized()
  if u is None:u=d.orthogonal().normalized()
  v=d.cross(u).normalized();u=v.cross(d).normalized()
  rows.append([p+r*(u*cos(t)+v*sin(t))for t in np.linspace(0,2*pi,n,endpoint=False)])
 ringmesh(rows,c,True)
def flamingo(x,y,z,k,s,pose):
 def p(u,v,h):return (x+s*k*u,y+k*v,z+k*h)
 def bead(u,v,h,a,b,d,c,n=14):ball(*p(u,v,h),a*k,b*k,d*k,c,n,round(n*.65))
 def curve(points,radii,c):naturalLine([p(*q)for q in points],[r*k for r in radii],c)
 pink='fca292';darkrose='da564b';body='ffbc9b'
 for j in [-1,1]:
  pts=[(-j*.106,j*.076,1.638),(-j*.084,j*.096,.832),(j*.117,j*.123,.01)]
  if pose==1 and j==1:pts=[(.036,.083,1.741),(-.061,.079,1.065),(.483,.051,1.399)]
  for u,v in zip(pts,pts[1:]):tube(p(*u),p(*v),k*.031,darkrose,n=9)
  bead(*pts[1],.05,.04,.058,darkrose,9)
  if pts[-1][2]<1:
   for a in [-1,1]:tube(p(*pts[-1]),p(pts[-1][0]+.172,pts[-1][1]+a*.081,.008),.016*k,darkrose,.005*k,n=6)
 bead(-.083,0,1.587,.682,.328,.373,pink,22)
 if pose==2:
  curve([(.369,0,1.663),(.737,0,1.573),(.886,0,1.276),(.955,0,.811),(1.064,0,.364),(1.17,0,.066)],[.233,.102,.084,.074,.074,.086],body)
  bead(1.21,0,.037,.195,.149,.117,pink)
  bead(1.331,-.021,.014,.078,.12,.034,black,9)
 else:
  curve([(.354,0,1.582),(.579,0,1.853),(.592,0,2.108),(.26,0,2.408),(.247,0,2.821),(.57,0,3.046)],[.272,.127,.106,.081,.083,.094],body)
  bead(.611,0,3.047,.231,.153,.191,body,17)
  curve([(.71,0,3.046),(.87,0,3.002),(.978,0,2.877)],[.126,.105,.084],'ffe4cb')
  curve([(.962,0,2.899),(1.006,0,2.779),(.974,0,2.686)],[.089,.07,.012],ink)
  for a in [-1,1]:
   bead(.677,.142*a,3.089,.041,.02,.043,ink,10)
   bead(.687,.161*a,3.097,.011,.011,.011,W,7)
 for j in [-1,1]:
  if pose:
   bead(-.144,j*.181,1.69,.544,.195,.255,'fa806d',15)
   for t in range(7):
    curve([(.151-.057*t,j*.297,1.799),(-.303-.05*t,j*.318,1.584+(.042*t)),(-.55-.052*t,j*.222,1.596+(.03*t))],[.078,.086,.006],['ff8a76','e46055','ffc9a2','ffa386'][t%4])
  else:
   for n in range(10):
    t=n/9
    curve([(.152,j*.238,1.741),(.097-.56*t,j*.598,1.924+.165*t),(.145-.913*t,j*.849,2.02+.123*t),(.161-1.126*t,j*1.11,2.049+.761*(1-t))],[.104,.111,.127,.011],dark if n>5 else 'e46055')
   for n in range(7):
    curve([(.216,j*.22,1.699),(.176-.578*n/7,j*.508,2.021),(.218-.906*n/7,j*.822,2.49-.277*n/7)],[.136,.128,.023],['f48264','f8a589','ffab9a'][n%3])
def reedbeds(x,y,m=1):
 for j in range(18):
  u=x+.271*sin(j*2.401);v=y+.211*cos(j*2.401)
  z=.087;h=m*(.316+.875*R.random())
  leafShape((u,v,z),(u+.287*cos(j),v+.219*sin(j),h),.087,'6c963c' if j%2 else '257f55',j*2.41)
  if j%6==0:
   cyl(u,v,.6,.021,.976,'578f47',n=6)
   ball(u,v,1.194,.069,.069,.181,wood,9,6)
def birdHide():
 begin('birdHide','wood',jade,(.132,.537,1),1.069)
 G('cue0')
 box(0,1.144,.089,7.937,2.433,.154,'52a7b6',.062)
 for i in range(58):
  box(R.uniform(-3.72,3.72),.236+.445*(i%5)+.137*cos(i),.171,R.uniform(.075,.372),.027,.009,['b1e5d4','47bec5','e4f3db'][i%3])
 for i in range(12):
  x=-3.567+.643*i
  if abs(x)>3 or i in [3,7,8]:reedbeds(x,1.99,1.171+.386*cos(i))
 G('cue3')
 flamingo(-2.647,1.125,.176,1.05,1,0)
 G('cue1')
 flamingo(-.226,1.453,.167,1.115,-1,1)
 G('cue2')
 flamingo(3.024,1.483,.157,1.117,-1,2)
 for r in [.256,.416,.718]:
  path([(1.689+r*cos(t),1.483+r*.672*sin(t),.181)for t in np.linspace(.22,tau-.426,32)],.014,'cefcf1',7)
 for i in range(3):reedbeds(3.505,.429+i*.362,1.143)
 G('cue4')
 for i in range(9):
  x=(i-4)*.931
  box(x,-.187,.518,.107,.112,1.042,walnut,.014)
  box(x,-.187,1.069,.171,.182,.077,oak,.022)
 for z in [.417,.998]:box(0,-.187,z,7.932,.142,.095,wood,.009)
 G('cue5')
 x=2.931;y=-1.292
 desk(x,y,.033,1.608,1.176,.973,teal,oak)
 for j in [-1,1]:
  u=x+.182*j
  tube((u,y+.331,1.248),(u,y-.197,1.208),.134,ink,.184,20)
  for t,r,c in [(-.232,.184,dark),(-.28,.143,blue),(-.319,.091,ink),(.349,.108,walnut)]:
   disc(u,y+t,1.208,r,.062,c,19)
 box(x,y,1.192,.432,.173,.073,deep)
 G('cue0')
 box(-3.151,-1.291,.653,.125,.146,1.282,walnut,.022)
 sign(-3.151,-1.424,1.334,1.351,.477,'WETLANDS',teal,cream,0)
 bush(-3.329,-1.036,.051,.938,leaf,False)
 pair(-1.38,-1.522,.334,-1.367,'d97728','207259','cap','trail',1.079,1.122)

def chessman(x,y,z,k,kind,c,f):
 def carved(profile,b=None):
  revolve(x,y,z,[(r*k,h*k)for r,h in profile],b or c,16)
 base=[(.119,0),(.127,.035),(.124,.072),(.094,.102),(.069,.119)]
 carved(base+[(.042,.209),(.077,.227),(.078,.252),(.044,.259)])
 cyl(x,y,z+.068*k,.121*k,.011*k,bronze,n=16)
 def orb(a,b,d,r):ball(x+a*k,y+b*k,z+d*k,r*k,r*k,r*k,c,11,7)
 if kind=='p':orb(0,0,.314,.075);return
 if kind=='r':
  carved([(.052,.238),(.094,.328),(.103,.387)])
  for a in range(4):
   box(x+.089*k*cos(a*1.57),y+.089*k*sin(a*1.57),z+.404*k,.057*k,.057*k,.071*k,c)
 if kind=='n':
  naturalLine([(x+a*k*f,y,z+h*k)for a,h in [(0,.17),(-.038,.316),(-.024,.444),(.043,.462),(.104,.422)]],[k*r for r in [.079,.076,.086,.065,.041]],c,8)
  tube((x,y,z+k*.457),(x-.04*k*f,y,z+.583*k),.027*k,c,.002,7)
 if kind=='b':carved([(.051,.231),(.043,.289),(.092,.366),(.048,.457),(.001,.526)])
 if kind in 'qk':
  carved([(.051,.243),(.034,.339),(.087,.358),(.078,.381),(.052,.402),(.086,.512),(.063,.543)])
  if kind=='k':
   box(x,y,z+.603*k,.037*k,.036*k,.144*k,c,.004)
   box(x,y,z+.621*k,.12*k,.037*k,.031*k,c)
  else:orb(0,0,.584,.042)
def chessCafe():
 begin('chessCafe','wood','456355',(.211,.47,1),1.056)
 wall('24716b',3.461)
 G('cue0')
 window(-2.857,2.014,2.113,1.57,2.021,'77adbc')
 window(2.857,2.014,2.113,1.57,2.021,'77adbc')
 sign(0,1.941,2.935,3.392,.67,'CHESS  CLUB',walnut,cream)
 G('cue1')
 for j in [-1,1]:
  x=j*1.533
  box(x,1.877,1.529,.906,.409,.094,walnut,.036)
  chessman(x,1.746,1.578,1.573,'q' if j==-1 else 'k',linen if j==-1 else ink,-j)
 x=0;y=-.967
 box(x,y,1.067,2.584,2.61,.246,walnut,.058)
 for i in [-1,1]:
  for j in [-1,1]:
   revolve(x+1.034*i,y+1.074*j,.032,[(.128,.026),(.151,.134),(.088,.217),(.125,.592),(.096,.612),(.116,.923)],wood,11)
 G('cue2')
 box(x,y,1.218,2.346,2.346,.072,oak,.032)
 for i in range(8):
  for j in range(8):
   u=x+(i-3.5)*.283;v=y+(j-3.5)*.283
   box(u,v,1.272,.28,.28,.037,'35675b' if (i+j)%2 else 'efdba4')
   if i not in (0,1,6,7):continue
   kind='p' if i in (1,6)else 'rnbkqbnr'[j]
   if i==1 and j==3:
    pivot('cue2_pawn',u,v,1.293)
    chessman(u,v,1.293,.953,'p',linen,1)
    G('cue2')
   else:chessman(u,v,1.293,.953,kind,linen if i<2 else ink,1 if i<2 else -1)
 G('cue3')
 sign(0,-2.268,.926,1.831,.416,'TABLE  3',jade,linen,3)
 G('cue4')
 desk(0,1.232,.034,1.996,.877,1.085,teal,wood)
 box(0,1.116,1.56,1.69,.472,.86,'742c23',.077)
 for j in [-1,1]:
  clock(j*.387,.897,1.591,.876)
  cyl(j*.556,1.109,2.046,.089,.164,gold,n=13)
  cyl(j*.556,1.109,2.114,.138,.061,honey,n=20)
 G('cue5')
 for j in [-1,1]:
  seat(j*2.543,.652,.034,1.153,'91432d')
  planter(j*3.343,-1.459,.032,.899)
 pair(-1.849,-.473,1.722,-.447,'b34a37','336d88','bag','pass',1.134,1.148)


def shadowPlay():
 begin('shadowPlay','wood','893525',(-.211,.356,1),1.07)
 G('cue1')
 # Parchment window with a fretwork surround.
 redWood='893024';darkWood='562529';lit='ffdc90';black='532c24'
 box(0,1.933,2.227,7.297,.288,4.363,darkWood,.077)
 box(0,1.74,2.471,6.833,.141,3.534,lit,.056)
 G('cue1_scrim')
 box(0,1.633,2.751,6.152,.073,2.941,'ffeeb9',.032)
 G('cue1')
 for j in [-1,1]:
  x=j*3.321
  for i in range(8):
   xx=x+j*(i-3.5)*.119
   cyl(xx,1.437,2.432,.088,3.674,['aa3525','cb4530','b52c24'][i%3])
   for a in [0,1]:cyl(xx,1.437,1.593+a*.119,.089,.074,gold,n=13)
  box(j*3.804,1.396,2.273,.143,.293,4.192,redWood,.047)
  ball(j*3.804,1.391,4.425,.127,.118,.143,gold)
 for h in [.991,4.289]:
  box(0,1.499,h,7.894,.403,.326,redWood,.056)
  for s in [-1,1]:box(0,1.263,h+s*.131,7.731,.034,.021,gold)
  for j in range(17):
   x=(j-8)*.446
   for f in [-1,1]:
    for b in [-1,1]:beam((x+.159*f,1.281,h),(x,1.281,h+b*.108),.028,.013,honey)
   disc(x,1.276,h,.032,.039,saff,n=9)
 for j in range(12):cyl(-3.516+.639*j,1.871,.481,.078,.902,walnut)
 G('cue0')
 # Cut-out pine and a low ledge, in the same plane as the animal.
 x=1.996;y=1.553
 naturalLine([(x,y,1.256),(x-.186,y,1.894),(x+.116,y,2.446),(x-.092,y,3.517)],[.154,.092,.106,.037],black)
 for j in range(7):
  a=-1 if j%2==0 else 1
  h=2.275+j*.243;t=(1-j*.1)
  tube((x,y,h-.443),(x+a*t*.726,y,h-.131),.059,black,.031)
  for k in range(5):
   u=x+a*t*(.316+.133*k)
   ball(u,y,h-.193+.096*sin(.78*k),.231,.051,.174-(j%3)*.014,'734027',10,6)
 G('cue3')
 for i in range(7):
  x=-.511+i*.194
  ball(x,1.576,1.388,.277,.046,.118+.252*sin(pi*i/6),darkWood,10,7,True)
 for x in [-2.63,1.252,2.629]:
  for i in range(7):
   pts=[(x,1.521,1.281),(x+.055*cos(i),1.538,1.542),(x+.121*cos(i),1.528,1.728+.21*sin(i))]
   path(pts,.016,black,6)
 G('cue4')
 disc(-.291,1.538,3.581,.326,.053,'ffa058',39)
 x=-1.617;y=1.386;z=2.17
 pivot('cue2_rabbit',x,y,z)
 ball(x,y,z,.451,.059,.32,black,21,11)
 ball(x-.432,y,z,.133,.07,.124,black)
 ball(x+.357,y,z+.286,.284,.071,.241,darkWood,17,10)
 ball(x+.499,y,z+.211,.237,.067,.119,'4d2a20')
 for i in [-1,1]:
  u=x+.296+i*.139
  curve=[(u,y,z+.388),(u-.117+i*.082,y,z+.811),(u-.327+i*.157,y,z+1.084)]
  naturalLine(curve,[.052,.097,.009],black)
  path([(u-.061,y-.096,z+.604),(u-.108+i*.088,y-.098,z+.821),(u-.198+i*.129,y-.071,z+.941)],.019,lit)
 disc(x+.459,y-.07,z+.343,.057,.028,lit)
 disc(x+.47,y-.096,z+.347,.029,.021,black)
 disc(x+.731,y-.066,z+.212,.035,.019,red)
 for j in [-1,1]:
  u=x+j*.211;v=x+j*.586
  naturalLine([(u,y,z-.093),(u+.012,y,z-.19),(v,y,z-.395),(v+.152,y,z-.392)],[.121,.108,.083,.018],black)
  disc(u,y-.096,z-.156,.043,.016,gold,14)
 tube((x,y,z),(x-.205,y,z-1.029),.016,black)
 G('cue5')
 x=3.109;y=-1.09
 for j in [-1,1]:pillar(x+j*.563,y,.034,1.663,walnut)
 tube((x-.794,y,1.669),(x+.794,y,1.669),.068,walnut)
 for i in [-1,1]:
  p=x+i*.255
  revolve(p,y,1.016,[(.225,0),(.219,.051),(.161,.119),(.134,.369),(.086,.401)],'c99035')
  ball(p,y,1.021,.067,.057,.072,walnut)
  cyl(p,y,1.554,.021,.332,red)
 G('cue4')
 x=-3.01;y=-1.337
 box(x,y,.101,.816,.746,.141,walnut,.036)
 for j in [-1,1]:
  for i in [-1,1]:cyl(x+.286*j,y+.286*i,.621,.024,1.023,walnut,n=7)
 box(x,y,.66,.532,.523,.867,'ffb847',.031)
 box(x,y,1.192,.815,.731,.127,walnut,.046)
 cyl(x,y,1.296,.437,.218,teal,.137,6)
 ball(x,y,1.449,.087,.086,.084,gold)
 pair(-.928,-.989,1.037,-.977,'128080','d84b2c','scarf','',1.016,1.021)

def weatherClub():
 begin('weatherClub','grass',deep,(.184,.403,1),1.076)
 G('cue0')
 # Stevenson screen with opposed louvers and a ventilated double sun shield.
 x=-2.612;y=1.031
 for a in [-1,1]:
  for b in [-1,1]:
   box(x+.691*a,y+.548*b,.724,.117,.112,1.409,linen,.018)
   box(x+.691*a,y+.548*b,.092,.347,.333,.172,dark,.024)
 for i in [-1,1]:beam((x-.699*i,y-.555,.253),(x+.689*i,y-.554,1.228),.07,.058,W)
 box(x,y,1.934,1.556,1.212,1.272,ink,.038)
 for i in range(10):
  h=1.368+i*.118
  for j in [-1,1]:
   box(x,y+.649*j,h,1.624,.148,.077,'f3f3e9',.014)
   box(x+.817*j,y,h,.122,1.268,.081,'dfedec',.015)
   box(x+.816*j,y+.652,h,.129,.093,.128,W)
 for j in [-1,1]:
  box(x+.803*j,y-.65,1.951,.136,.155,1.341,'fafcf0',.029)
  for t in [1.515,2.383]:box(x+.803*j,y-.739,t,.147,.039,.077,ink)
 for i in range(2):
  box(x,y,2.644+i*.162,1.931+i*.161,1.616,.129,'f5f9e8',.026)
 sign(x,y-.794,2.078,1.309,.397,'MET STATION',deep,linen,0)
 G('cue1')
 for i in range(12):
  u=-3.821+i*.692
  box(u,2.164,.469,.121,.098,.881,cream,.016)
 for h in [.464,.74]:box(0,2.201,h,7.853,.092,.079,oak)
 for i in [-1,1]:bush(i*3.501,.181,.039,.751,leaf,True)
 # Three-cup rotor on an independent, capped axle.
 x=2.61;y=1.113
 pillar(x,y,.063,3.837,ink)
 for j in range(3):
  a=j*tau/3
  tube((x,y,2.254),(x+.783*cos(a),y+.799*sin(a),.102),.027,'85989c')
 pivot('cue1_cups',x,y,3.724)
 for j in range(3):
  a=j*tau/3
  u=x+.899*cos(a);v=y+.899*sin(a)
  tube((x,y,3.726),(u,v,3.726),.039,dark)
  rows=[]
  for t in np.linspace(.031,pi*.519,9):
   b=.254*cos(t);r=.251*sin(t)
   rows.append([(u-b*sin(a)+r*cos(q)*cos(a),v+b*cos(a)+r*cos(q)*sin(a),3.724+r*sin(q))for q in np.linspace(0,tau,20,endpoint=False)])
  ringmesh(rows,red,True,False)
  ringmesh([list(reversed(row))for row in rows],red,True,False)
 G('cue4')
 tube((x-.866,y,2.962),(x+.798,y,2.962),.031,teal,n=8)
 for j in [-1,1]:tube((x-.942,y,2.962),(x-.56,y,2.962+.153*j),.037,teal,n=10)
 box(x+.623,y,2.962,.368,.047,.305,teal,.019)
 G('cue2')
 x=-2.846;y=-1.371
 desk(x,y,.034,1.447,1.234,.919,jade,wood)
 box(x-.143,y,1.012,1.053,.744,.084,linen,.031)
 for j in range(7):box(x-.13,y+(j-3)*.079,1.065,.887,.019,.009,blue)
 G('cue5')
 box(x+.253,y,1.118,.393,.711,.081,ink,.052,.212)
 box(x+.253,y,1.157,.35,.64,.015,teal,.019,.212)
 G('cue0')
 x=0;y=.757
 cyl(x,y,.089,.755,.142,'cdcec0',n=34)
 for z,r,h,c in [(.278,.426,.311,ink),(.538,.519,.223,teal),(1.087,.42,1.071,'9ad2dc'),(1.551,.471,.131,deep),(1.761,.576,.31,'bbc5be')]:
  cyl(x,y,z,r,h,c,n=41)
 cyl(x,y,1.932,.683,.159,dark,n=36)
 cyl(x,y,2.027,.594,.071,'789398',n=32)
 cyl(x,y,2.066,.182,.024,ink,n=29)
 for i in range(16):
  box(x,y-.419,.678+i*.051,.34 if i%5==0 else .179,.029,.017,deep)
 G('cue3')
 sign(x,y-.606,.443,1.103,.354,'12 mm',teal,linen,3)
 G('cue4')
 x=3.199;y=-1.415
 for j in [-1,1]:pillar(x+.557*j,y,.034,1.284,walnut)
 box(x,y,1.112,1.154,.101,.768,linen,.029)
 for j in range(6):box(x+(j-2.5)*.159,y-.066,.996+.153*sin(j),.109,.043,.321+.273*sin(j),'3589b1')
 pair(-1.071,-1.296,1.104,-1.204,'247d71','e87231','bag','pass',1.065,1.122)

def produce():
 for id in catalog:
  if subset and id not in subset:continue
  globals()[id]();bake(joints)
 for ob in bpy.data.objects:
  if ob.name.endswith(('_voice','_listening')):
   ob.hide_render=True;ob.hide_viewport=True
 publish('Scene English',{k:v[0] for k,v in catalog.items()},meta,'SceneEnglish.blend','locations.json',
  '英语情境口语 · 50 个可独立编辑的场景。A、B 角色网格分别命名为 host 和 guest，cue0 到 cue5 对应可点选听力线索。head、eyes、smile、voice、arm、hand 的局部原点可用于点头、眨眼、开口和抬手。静态预览时隐藏 voice。文字招牌和播放指示由课堂端实时排版。\n\n使用 Pigment 顶点色绘制，工作台选择顶点色或材质预览。配套脚本与台词见 human 目录。',__file__)

if __name__=='__main__':produce()

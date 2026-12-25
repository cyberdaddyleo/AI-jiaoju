"""Miniatures for topographic maps, cross-sections, transport and regional geography.
Blender --background --factory-startup --python-exit-code 1 -P life/landmarks.py
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from museum import *
grape='7e3cb3';rose='e4586b';apricot='ff9b56';sapphire='3061b4';cyan='2ca8c1';cobalt='376fa9'

from regions import road,cottage,tower
from math import pi,log
def surveying():
 G('beacon')
 for z,r,h,C,s in [(.081,.579,.162,'6b675c',.552),(.201,.483,.132,pearl,.463),(.463,.447,.451,red,.386),(.891,.386,.405,pearl,.326),(1.287,.326,.394,red,.256),(1.518,.443,.088,navy,None),(1.779,.251,.447,'b3eaff',None),(2.035,.353,.114,navy,None),(2.196,.353,.211,red,.05)]:
  cyl(0,0,z,r,h,C,s if s else r,32)
 for j in range(12):
  a=j*pi/6
  tube((.411*cos(a),.411*sin(a),1.549),(.411*cos(a),.411*sin(a),1.746),.012,navy)
  if j%2==0:tube((.242*cos(a),.242*sin(a),1.562),(.242*cos(a),.242*sin(a),1.987),.023,navy)
 arc3(0,0,1.739,.411,.019,navy)
 box(0,-.427,.48,.214,.063,.423,navy,.037)
 for z,y in [(.921,-.347),(1.237,-.294)]:box(.06,y,z,.126,.061,.198,navy,.033)
 G('academy')
 for j in [-1,1]:
  box(j*.686,0,.501,.918,.774,1.002,ochre,.04)
  box(j*.686,0,1.023,.978,.832,.113,red,.038)
  for h in range(3):
   for u in range(3):
    box(j*.686+(u-1)*.259,-.395,.207+h*.276,.18,.047,.149,'296186',.007)
   box(j*.686,-.412,.118+h*.276,.887,.077,.046,pearl,.009)
 box(0,-.031,.619,.651,.919,1.24,pearl,.033)
 box(0,0,1.318,.81,1.082,.102,red,.023)
 box(0,-.528,.223,.411,.083,.473,sapphire,.017)
 clock(0,-.551,.88,.217)
 for s in [-1,1]:leafTree(1.146*s,-.451,.01,.535,1)
 G('pitch')
 bevel(0,0,.049,2.216,1.452,.093,.66,rust)
 bevel(0,0,.106,1.932,1.225,.026,.559,'f08e64')
 bevel(0,0,.129,1.614,1.02,.03,.48,'6eb65c')
 for s in [-1,1]:
  box(.631*s,0,.143,.025,.647,.013,pearl)
  box(0,.327*s,.144,1.286,.022,.013,pearl)
 box(0,0,.147,.024,.664,.014,pearl)
 arc3(0,0,.151,.131,.012,pearl,28,6)
 G('entryGate')
 for x in [-.756,-.593,.593,.756]:box(x,0,.324,.131,.279,.648,rust,.013)
 box(0,0,.685,1.897,.324,.144,clay,.036)
 box(0,-.184,.69,.949,.038,.119,pearl,.013)
 for j in range(13):box(.079*(j-6),0,.167,.031,.106,.334,navy,.006)
 G('orbiter')
 box(0,0,0,.684,.717,.779,gold,.08)
 for s in [-1,1]:
  tube((0,0,0),(1.795*s,0,.006),.043,navy)
  box(s*1.073,0,.063,1.133,.762,.071,pearl,.037)
  for j in range(5):
   for t in range(3):
    box(1.073*s+.219*(j-2),.236*(t-1),.103,.205,.217,.034,['144582','315ab0','2360a1'][(j+t)%3],.009)
    box(1.073*s+.219*(j-2),.236*(t-1),.016,.205,.217,.037,navy,.008)
 for z,h,r,color in [(.42,.114,.314,pearl),(.542,.139,.197,navy),(-.453,.131,.264,navy),(-.558,.143,.183,cyan)]:
  cyl(0,0,z,r,h,color)
 tube((0,-.33,0),(0,-.65,-.134),.07,pearl)
 droplet(0,-.672,-.143,.233,.108,.248,'ccdce4',.312)
 G('finder')
 for j in range(3):
  a=2.0943*j
  p=(.534*cos(a),.534*sin(a),.026)
  q=(.11*cos(a),.11*sin(a),1.174)
  tube(p,q,.026,jet);tube(tuple(Vector(p).lerp(Vector(q),.361)),q,.039,gold)
 cyl(0,0,1.202,.223,.124,navy)
 cyl(0,0,1.29,.207,.073,pearl)
 box(0,0,1.553,.413,.289,.373,apricot,.04)
 box(0,-.159,1.563,.276,.044,.235,navy,.012)
 tube((.022,.09,1.76),(.022,.09,1.991),.045,navy)
 cyl(.022,.09,2.023,.242,.121,'f6f5e4',.179,21)
 G('parkland')
 stratum(0,0,0,5.616,3.467,.295)
 road(0,0,.023,5.611,.431)
 for i in range(9):
  x=-2.401+.618*i
  leafTree(x,1.09,.037,.672+.05*cos(i),i%3)
  if i%3==0:leafTree(x,.538,.036,.489,0)
 waterPatch(1.663,-.984,.037,.845,.616)
 for x in [-2.014,-1.129]:bush(x,-1.073,.047,.428,'86a758')
 G('biRock')
 # Vesicles cut into the irregular surface, with dark floors and brighter rims.
 def shaped(v):return abs(v)**.648*(1 if v>=0 else -1)
 pores=[(.093*sin(j*3.61)+tau*j/41,.971*(sin(j*32.68)),.083+.072*sin(j*1.11)**2)for j in range(41)]
 def rock(t,z):
  d=min(((cos(z)*(sin(t-a)*.5 if cos(t-a)>.0 else 1))**2+(z-b)**2)/r**2 for a,b,r in pores)
  cut=.13*exp(-d*5)
  k=.968-.481*cut+.063*cos(5*t+2*z)*cos(z)+.054*sin(4*t-2*z)*cos(z)+.044*sin(8*t)*sin(4*z)*cos(z)+.03*cos(26*z+31*t)*cos(z)
  return (.871*shaped(cos(t)*cos(z))*k,.59*shaped(sin(t)*cos(z))*k,.627+.627*shaped(sin(z))*k),d
 def patch(j,h):return rock(j*tau/90,(h/49-.5)*3.129)
 for j in range(90):
  for h in range(49):
   P=[patch(j,h),patch(j+1,h),patch(j+1,h+1),patch(j,h+1)]
   v=min(t[1]for t in P)
   c='18212b' if v<.115 else '374145' if v<.29 else '696960' if v<.374 else ['504e4b','49484a','565250'][(h*7+j*83)%3]
   geo([t[0]for t in P],[(0,1,2,3)],c)
 G('sStone')
 for j in range(6):
  z=.111+j*.152
  bevel(0,0,z,1.663+.142*sin(j),1.262+.072*cos(j),.158,.302,['ca7841','aa5d32','df9b50','e7a360','c57847','e2a86d'][j])
  for u in range(17):
   a=2.398*u+j
   ball(.555*cos(a),-.623-.033*cos(j),z+.057*sin(2*a),.022,.013,.008,'efa863' if u%2 else '965632',6,4)
 G('marble')
 bevel(0,0,.582,1.619,1.087,1.161,.222,'ecece4',.039)
 for j in range(7):
  path([(-.591+.141*t,-.545,.155+.132*j+.077*sin(t*.83+.61*j)+.031*sin(t*2+1.16*j))for t in range(9)],.011+.008*sin(j),'9fabb5' if j%2 else 'c6c9bd')
 G('imprint')
 for j in range(3):
  a=2.347*j
  droplet(.244*cos(a),.251*sin(a),.04,.521,.46,.181,'a17545',.041,a)
 for j in range(17):
  a=j*.331
  x=-.584+j*.064;y=.092*sin(a)
  box(x,y,.281,.061,.083,.052,cream,.017)
  for sign in [-1,1]:
   tube((x,y,.286),(x-.061,y+sign*(.046+.119*sin(.536*a)),.29),.018,pearl,n=7)
 for sign in [-1,1]:
  for x in [-.26,.24]:
   tube((x,0,.284),(x+.098,.268*sign,.29),.032,cream)
   tube((x+.098,.268*sign,.29),(x-.071,.334*sign,.29),.029,cream)
 ball(.521,-.082,.297,.16,.121,.048,cream,8,5)
 ball(.557,-.121,.335,.035,.033,.017,jet,7,5)
 G('waterfront')
 for z,w,h,c in [(.057,1.366,.114,'80d2e6'),(.121,1.327,.063,'2e94b6')]:bevel(0,0,z,w,1.065,h,.084,c)
 box(-.441,0,.219,.499,1.076,.151,clay,.029)
 for j in range(2):box(.199,(2*j-1)*.315,.223,.903,.162,.153,cream,.018)
 tube((-.376,.246,.217),(-.376,.246,.963),.066,gold)
 tube((-.669,.246,.919),(.51,.246,.919),.048,apricot)
 tube((.419,.246,.934),(.419,.246,.521),.019,navy)
 box(.413,.246,.431,.292,.35,.188,red,.014)
if __name__=='__main__':
 display_kits([('survey','测绘与矿物',surveying)],'区域地理 · 观察模型','GeographyCases.blend','landmarks.json',__file__)

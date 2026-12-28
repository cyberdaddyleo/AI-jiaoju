"""Mechanical composition and stoichiometry models in local instrument coordinates.
Run the whole collection or pass one kit ID after --.
"""
from pathlib import Path
import sys, json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from refinery import *
from mathutils import Euler
def formulaRack():
 # Full 3D models, shared by the molecular balance and the particle counter.
 def model(name,symbols,points,bonds,D):
  G(name)
  pts=np.array(points,float)
  pts-=.5*(pts.min(0)+pts.max(0))
  radii=np.array([{'C':.462,'O':.466,'H':.329}[e] for e in symbols])
  hi=(pts+radii[:,None]).max(0);lo=(pts-radii[:,None]).min(0)
  pts-=.5*(hi+lo)
  k=float(D/max(hi-lo));pts*=k;radii*=k
  for (x,y,z),e,r in zip(pts,symbols,radii):
   tone={'C':'25344b','H':'dcf1ff','O':'ed3625'}[e]
   ball(x,y,z,r,r,r,tone,33 if e!='H'else 27,23 if e!='H'else 18)
  for ia,ib,*count in bonds:
   for shift in ([-.148,.148]if count else[0.]):
    a=Vector(pts[ia]);b=Vector(pts[ib])
    a.z+=shift*k;b.z+=shift*k
    r=k*(.085 if count else .119)
    for i,j,c,h in [(0,.424,lead,1.022),(.414,.567,alloy,1),(.558,1,steel,1.032),(.395,.446,silver,1.133),(.544,.615,silver,1.146)]:
     tube(a.lerp(b,i),a.lerp(b,j),r*h,c,n=16)
 a=radians(52.25)
 model('unitWater','OHH',[(0,0,0),(-sin(a),0,-cos(a)),(sin(a),0,-cos(a))],[(0,1),(0,2)],2.455)
 model('unitGas','OCO',[(-1.219,0,0),(0,0,0),(1.219,0,0)],[(0,1,2),(1,2,2)],2.692)
 data=next(t for t in json.loads((here.parent/'edition'/'sugars.json').read_text()) if t['chebi']==17925)
 # Align axes by the principal plane of the sugar ring. Preserve chirality.
 points=np.array(data['points'])
 ring=points[data['rings'][0]]
 _,_,basis=np.linalg.svd(ring-ring.mean(axis=0))
 if np.linalg.det(basis)<0:basis[2]*=-1
 B=np.array(Euler((.976,-.166,.146)).to_matrix())@basis
 points=points@B.T
 model('unitSugar',data['el'],points,data['bonds'],3.118)
 G('formulaDeck')
 # Rotating miniature on an enamel handwheel.
 for z,r,h,c in [(0,1.398,.069,ink),(.048,1.432,.055,blue),(.112,1.405,.149,steel),(.145,1.441,.058,silver),(.19,1.369,.094,lead),(.244,1.272,.049,pearl)]:
  drum(0,0,z,r,h,c,.014,72)
 for j in range(77):
  a=j*tau/77
  box(1.388*cos(a),1.388*sin(a),.093,.029,.026,.077,alloy,.004,a)
 for r,c in [(.81,silver),(.983,ink),(1.204,brass)]:hoop(0,0,.271,r,.012,c,73,6)
 for j in range(32):
  a=j*tau/32
  box(1.117*cos(a),1.117*sin(a),.278,.091 if j%4==0 else .057,.024,.013,ink,.003,a)
 drum(0,0,.292,.314,.059,brass)
 drum(0,0,.332,.236,.065,lead)
 G('formulaConsole')
 for x in [-1.693,1.693]:
  for y in [-.847,.847]:footing(x,y,-.411,.151)
 skirt(4.092,2.424,.199,-.444,-.298,ink,.022)
 skirt(4.132,2.468,.188,-.38,-.189,steel,.023)
 skirt(4.126,2.479,.188,-.242,-.168,blue)
 skirt(4.125,2.46,.197,-.204,.146,alloy,.032)
 skirt(4.106,2.437,.187,.084,.189,ivory,.019)
 for i0 in [-1,1]:
  for j in [-1,1]:bolt(i0*1.883,j*1.024,.196,.057,.027)
  knob(i0*1.709,-1.212,-.087,.227,blue2 if i0<0 else teal)
  ribs(i0*1.353,-1.23,-.077,.189,3)
 meterBox(0,-1.186,-.117,2.462,.489,.162)
 G('counterTray')
 # Real volume is not implied; the lifted tiles mark quarter-mole groups.
 skirt(4.618,1.098,.118,0,.126,ink,.017)
 skirt(4.605,1.072,.107,.079,.164,steel)
 skirt(4.577,1.084,.121,.142,.225,alloy)
 for j in range(8):
  x=(j-3.5)*.527
  skirt(.498,.782,.046,.211,.251,night,.013,x,0)
  raised(x,-.556,.123,.469,.174,.014,lead)
 G('countTile')
 skirt(.429,.696,.073,0,.176,steel)
 skirt(.419,.698,.07,.12,.186,'77c8c5')
 skirt(.397,.671,.056,.167,.203,ivory)
 for i in [-1,1]:
  for j in range(3):box(i*.152,-.153+j*.091,.206,.027,.026,.011,silver,.003)
 G('moleCounter')
 # A tared scale (sample represented by a molecular symbol), two independent
 # tally drums and a display. The readouts are drawn in model coordinates.
 for i in [-1,1]:
  for j in [-1,1]:footing(i*1.491,j*.408,0,.176)
 skirt(3.623,1.247,.16,0,.111,ink)
 skirt(3.631,1.27,.159,.066,.196,steel,.023)
 skirt(3.606,1.253,.156,.162,.269,alloy)
 for i in [-1,1]:
  x=1.461*i
  bolt(i*1.63,-.431,.284,.051,.048)
  drum(x,0,.329,.182,.146,ink)
  drum(x,0,.517,.104,.31,steel)
  drum(x,0,.521,.109,.037,brass)
 raised(0,.397,1.839,3.636,2.578,.65,ink,.061,.143)
 raised(0,-.201,1.843,3.585,2.527,.082,silver,.031,.113)
 raised(0,-.269,1.837,3.533,2.455,.145,ink,.032,.098)
 for z in [1.289,2.406]:
  meterBox(0,-.413,z,3.101,1.034,.097)
 for x in [-1.637,1.637]:
  for z in [.771,2.887]:cross(x,-.421,z,.046)
  for z in [1.173,1.284,1.395]:front(x,-.438,z,.035,.048,teal if x<0 else orange,.008,15)
 for i in range(17):box(.164*i-1.309,0,3.136,.073,.353,.018,lead,.008)
 G('massIndicator')
 # A separate physical row for each element under discussion.
 raised(0,.273,0,3.59,.747,.537,ink,.029,.131)
 raised(0,-.232,0,3.565,.684,.053,silver,.016,.108)
 raised(0,-.276,0,3.483,.637,.049,night,.012,.091)
 for x in [-1.657,1.662]:cross(x,-.325,0,.044)
 for j in [-1,1]:
  box(j*1.167,.126,0,.187,.151,.883,steel,.023)
 G('compositionDial')
 x=0
 for j in [-1,1]:
  for k in [-1,1]:footing(j*1.299,k*.611,-2.339,.154)
  box(j*.568,.322,-1.751,.241,.456,.92,lead,.042)
 skirt(3.477,1.637,.207,-2.406,-2.165,ink,.027)
 skirt(3.51,1.65,.2,-2.287,-2.144,steel,.018)
 skirt(3.491,1.616,.199,-2.169,-2.028,alloy,.022)
 meterBox(0,-.817,-2.19,2.352,.451,.12)
 for j in [-1,1]:knob(1.414*j,-.819,-2.206,.155,orange if j>0 else blue)
 for y,r,h,c in [(.252,1.834,.401,ink),(.197,1.868,.138,steel),(.131,1.859,.083,alloy),(.071,1.824,.131,lead),(.032,1.788,.124,ivory),(-.028,1.527,.07,steel)]:
  front(0,y,0,r,h,c,.021,104)
 i=index()
 for j in range(100):
  a=pi/2-j*tau/100
  box(1.668*cos(a),1.668*sin(a),0,.215 if j%5==0 else .109,.021 if j%5==0 else .013,.019,ink,.002,a)
 for r,c in [(1.776,brass),(1.511,silver)]:hoop(0,0,.012,r,.016,c,96)
 twist(i,(0,-.052,0))
 G('compositionHub')
 front(0,0,0,.474,.504,lead)
 front(0,-.257,0,.462,.102,brass)
 front(0,-.289,0,.429,.095,ink)
 i=index();hoop(0,0,.033,.382,.013,blue2);twist(i,(0,-.307,0))

def valenceBalance():
 G('valueBase')
 for k in [-1,1]:
  for j in [-1,1]:
   footing(3.322*k,.67*j,-.22,.142)
   bolt(3.498*k,.666*j,0,.046,.025)
 skirt(7.51,1.937,.146,-.268,-.139,ink,.024)
 skirt(7.53,1.955,.156,-.226,-.157,steel,.015)
 skirt(7.497,1.916,.152,-.161,-.053,silver,.014)
 skirt(7.481,1.912,.157,-.105,.008,ivory,.02)
 skirt(2.013,1.522,.197,0,.146,ink,.022)
 skirt(1.974,1.498,.204,.124,.179,alloy)
 for j in [-1,1]:
  bottom=(.793*j,.17,.147)
  tube(bottom,(.146*j,.17,3.224),.127,lead,.096)
  tube((.535*j,.16,1.691),(.129*j,.151,3.279),.058,alloy)
  for y in [-1,1]:bolt(.82*j,y*.496,.174,.057,.019)
  skirt(2.176,1.513,.181,0,.076,lead,.016,j*2.427)
  skirt(2.068,1.411,.157,.067,.095,silver,.012,j*2.427)
  for i0 in range(10):box(2.427*j+(i0-4.5)*.176,-.639,.099,.067,.092,.018,brass)
 meterBox(0,-.511,.671,1.797,.817,.237)
 raised(0,-.31,1.646,1.759,.65,.212,steel,.019)
 meterBox(0,-.522,1.648,1.72,.605,.198)
 knob(-.726,-.762,1.642,.092,blue2)
 knob(.726,-.762,1.642,.092,red)
 box(0,.176,2.518,.448,.271,1.427,lead,.038)
 front(0,.054,3.242,.29,.621,silver)
 i=index()
 for a,b,c,z in [(.86,1.492,ink,.01),(.916,1.466,alloy,.042),(.95,1.403,ivory,.06)]:
  rows=[[(r*cos(t),r*sin(t),z)for t in np.linspace(radians(66),radians(114),57)]for r in (a,b)]
  for j in range(56):geo([rows[0][j],rows[1][j],rows[1][j+1],rows[0][j+1]],[(0,1,2,3)],c)
 for j in range(-20,21):
  a=radians(90+j)
  lo=1.159 if j%5==0 else 1.283
  path([(r*cos(a),r*sin(a),.074)for r in (lo,1.379)],.017 if j%5==0 else .009,teal if j==0 else steel,6)
 for j in [-1,1]:
  tube((j*.075,.224,0),(.405*j,.873,0),.039,silver)
 twist(i,(0,0,3.242))
 for i in [-1,1]:
  box(i*.396,.078,2.99,.072,.132,.983,silver,.019)
  box(i*.291,0,2.58,.249,.184,.124,steel,.011)
 meterBox(0,-.091,2.577,1.337,.434,.215)
 G('valueBeam')
 box(0,-.143,0,4.955,.106,.228,bronze,.044)
 box(0,-.199,0,4.797,.061,.168,'edb449',.016)
 for i in range(-20,21):box(i*.114,-.237,.019,.018,.023,.107 if i%5==0 else .056,ink)
 for j in [-1,1]:
  front(2.424*j,-.176,0,.208,.162,steel)
  front(2.424*j,-.261,0,.142,.073,gold)
  cross(2.424*j,-.306,0,.063)
 for y,r,d,c in [(-.269,.277,.168,ink),(-.342,.226,.083,brass),(-.402,.132,.111,silver)]:
  front(0,y,0,r,d,c)
 cross(0,-.463,0,.068)
 tube((0,-.157,.167),(0,-.157,1.267),.036,red,.014)
 path([(-.046,-.157,1.151),(0,-.157,1.302),(.046,-.157,1.151)],.018,red,6)
 G('valuePan')
 for i in [-1,1]:
  for j in [-1,1]:
   tube((.819*i,.498*j,.082),(0,-.066,2.14),.021,steel,n=9)
   front(i*.826,j*.502,.079,.063,.062,brass)
   cross(i*.826,j*.502-.041,.079,.03)
 skirt(1.856,1.167,.102,-.124,-.067,lead,.009)
 skirt(1.864,1.175,.113,-.091,.031,brass,.023)
 skirt(1.756,1.107,.106,.017,.064,pearl)
 meterBox(0,-.514,-.051,1.525,.331,.157)
 G('valueToken')
 skirt(.41,.483,.094,0,.219,'fff5ea',.028)
 skirt(.386,.451,.082,.201,.244,'e9e9ed',.01)
 for i in [-1,1]:box(.193*i,-.123,.111,.027,.182,.094,'c5cfda',.007)
 G('formulaBench')
 # Three magazines, one for each independent coefficient.
 for i0 in [-1,1]:
  for j0 in [-1,1]:footing(i0*3.194,j0*.633,-.539,.152)
 skirt(7.464,1.748,.144,-.594,-.462,ink,.023)
 skirt(7.476,1.771,.152,-.511,-.402,steel)
 skirt(7.456,1.758,.155,-.435,-.143,alloy,.022)
 skirt(7.433,1.726,.163,-.223,-.089,ivory,.019)
 meterBox(0,-.849,-.332,4.928,.533,.137)
 for j in [-1,1]:knob(j*3.092,-.891,-.327,.196,blue2 if j<0 else teal)
 G('formulaWall')
 # Rear counting rail, with an engraved scale for one through six units.
 box(0,.217,1.704,.961,.105,3.307,alloy,.042)
 box(0,.157,1.704,.896,.031,3.208,pearl,.022)
 for j in [-1,1]:
  box(j*.477,.099,1.686,.065,.143,3.203,ink,.029)
  for z in [.151,3.139]:cross(j*.477,.019,z,.032)
 for i in range(6):
  z=.347+.512*i
  raised(0,.19,z,.824,.461,.074,'cee6ee'if i%2 else'd8e9f1',.019)
  skirt(.892,.712,.033,z-.255,z-.222,steel,.009,0,-.151)
  box(0,-.513,z-.245,.884,.024,.055,alloy,.012)
 G('formulaDrum')
 meterBox(0,.161,0,1.005,.437,.331)
 raised(0,-.182,-.002,.818,.344,.029,'214869',.011)
 cross(.452,-.211,.017,.021)
 cross(-.452,-.211,.017,.021)

def reactants():
 G('benchApparatus')
 # Adjustable central twin-clamped dispenser; ports are independently pickable.
 for i0 in [-1,1]:
  for j in [-1,1]:
   footing(i0*.663,.45*j,-.12,.101)
   bolt(i0*.646,.441*j,.082,.049,.025)
 skirt(1.683,1.194,.086,-.156,-.083,ink)
 skirt(1.697,1.212,.099,-.114,.034,lead)
 skirt(1.637,1.16,.079,.014,.069,alloy)
 drum(0,0,.156,.289,.233,ink)
 drum(0,0,.225,.219,.16,brass)
 drum(0,0,2.432,.089,4.43,silver)
 for k in range(57):box(.041,-.082,4.557-k*.068,.088 if k%5==0 else .041,.017,.014,steel,.003)
 drum(0,0,4.676,.117,.238,ink)
 hoop(0,0,4.729,.119,.017,alloy)
 for k in [3.018,4.311]:
  drum(0,0,k,.151,.212,steel)
  knob(0,-.169,k,.131,orange)
  axial(.848,0,k,.057,1.681,silver)
  axial(.819,0,k,.089,.257,lead)
  for j in [-1,1]:axial(.737+.145*j,0,k,.104,.039,brass)
  skirt(.439,.489,.069,k-.079,k+.079,steel,.014,1.699)
  cross(1.698,-.262,k,.064)
 G('inletBottle')
 # Slim graduated reservoir with a ribbed cap, metal collar and hanging droplet.
 for z,r,h,c in [(1.199,.325,1.709,pearl),(.351,.372,.093,blue),(.251,.303,.147,silver),(.134,.209,.126,lead),(.054,.107,.098,alloy),(2.031,.366,.101,steel),(2.107,.382,.139,blue2)]:
  drum(0,0,z,r,h,c)
 for j in range(38):
  a=j*tau/38;box(.383*cos(a),.383*sin(a),2.102,.012,.021,.108,silver,0,a)
 for j in range(21):
  w=.139 if j%5==0 else .073
  box(.14-w*.48,-.312,.456+.072*j,w,.019,.014,lead,.004)
 raised(-.102,-.294,1.174,.156,1.506,.051,'2196d2')
 meterBox(-.012,-.302,1.185,.581,.342,.111)
 knob(.207,-.141,.181,.126,teal)
 G('aromaJar')
 # Lidded supply jar with faceted crystals. White cap and blue seal.
 lathe([(0,.57),(.023,.678),(.098,.722),(.206,.735),(1.429,.735),(1.511,.718),(1.563,.678),(1.691,.448),(1.768,.445)],'668c9e',0,0,48)
 for z,r,h,c in [(.048,.71,.089,lead),(.265,.749,.088,blue2),(.804,.741,.878,ivory),(1.188,.755,.089,aqua),(1.775,.467,.104,alloy),(1.977,.544,.334,ink),(2.124,.543,.078,steel)]:
  drum(0,0,z,r,h,c)
 for i in range(33):
  a=i*tau/33
  box(.543*cos(a),.543*sin(a),1.972,.031,.04,.219,steel,.007,a)
 for j in range(3):hoop(0,0,.491+j*.056,.739,.012,silver)
 meterBox(0,-.702,.852,1.082,.498,.099)
 G('weighSpade')
 # Deep metal measuring spoon
 for z,r,h,c in [(0,.448,.064,steel),(.039,.457,.047,alloy),(.069,.422,.04,pearl)]:drum(0,0,z,r,h,c,.011,48)
 hoop(0,0,.098,.434,.037,silver)
 axial(.964,0,.024,.051,1.13,alloy)
 axial(1.392,0,.032,.088,.482,teal)
 for j in range(4):axial(1.466+.039*j,0,.031,.094,.015,steel)
 for i0 in range(84):
  a=i0*2.3999;r=.0369*sqrt(i0)
  box(r*cos(a),r*sin(a),.104+(.342-r)*.325,.067,.049,.077,ivory if i0%3 else pearl,.011,a)
 G('crystalsBlue')
 # Irregular hexagonal facets rather than particles with identical orientation.
 for j in range(4):
  h=[.454,.226,.317,.238][j]
  x,y=[(0,0),(-.087,.029),(.099,.049),(.066,-.116)][j]
  i=index()
  rows=[]
  for z,r in [(0,.077),(.739*h,.116),(.859*h,.072),(h,.009)]:
   rows.append([(r*cos(t*tau/6),r*sin(t*tau/6),z)for t in range(6)])
  ringmesh(rows,['7852d7','9973ee','885ddd','683ac6'][j],True,False)
  for t in [2,5]:path([p[t]for p in rows],.004,'dcd9ff',4)
  twist(i,(x,y,.009),(.314*sin(2*j),.317*cos(3*j),.714*j))
 G('calciumRock')
 # Rough grains, with no implied crystal habit.
 rng=np.random.default_rng(1089)
 for i0 in range(7):
  x,y=rng.uniform(-.112,.115,2)
  z=rng.uniform(.054,.097)
  ball(x,y,z,.116,.09,.108,[ivory,'deceb6','d5e2d9',pearl,'c5c8ba','e8dab5','f5f7f2'][i0],8,5)
 G('sampleTrayB')
 skirt(2.23,1.949,.192,0,.196,lead)
 skirt(2.246,1.976,.18,.119,.229,silver)
 skirt(2.214,1.931,.153,.189,.273,pearl)
 meterBox(0,-.961,.116,1.282,.371,.116)
 for i in [-1,1]:knob(.815*i,-.962,.139,.10,blue2 if i<0 else orange)
 for z,r,t,c in [(.32,.901,.103,ink),(.387,.854,.056,steel),(.419,.82,.036,alloy)]:
  drum(0,0,z,r,t,c)
 # Glazed porcelain evaporation basin
 lathe([(.452,.461),(.499,.614),(.582,.684),(.713,.758),(.802,.802),(.851,.821),(.861,.793),(.736,.721),(.613,.651),(.543,.478),(.539,.001)],ivory,0,0,64)
 hoop(0,0,.846,.816,.016,silver,53)
 G('gasVault')
 # A detachable model bell jar for the mass accounting exercise.
 skirt(2.113,1.963,.164,.012,.272,lead)
 skirt(2.126,1.976,.166,.174,.268,alloy)
 meterBox(0,-.932,.137,1.236,.393,.153)
 for i in [-1,1]:knob(.792*i,-.985,.151,.109,teal if i<0 else blue2)
 for z in [.36,2.224]:
  drum(0,0,z,.91,.137,steel)
  drum(0,0,z+.018,.921,.068,silver)
 for x in [-1,1]:
  for y in [-1,1]:
   a=.654*x;b=.639*y
   drum(a,b,1.274,.031,1.946,silver,n=16)
   for v in [.383,2.212]:
    drum(a,b,v,.078,.126,ink,n=18)
    bolt(a,b,v+.088,.058,.042,brass)
 drum(0,0,2.315,.594,.066,alloy)
 drum(0,0,2.383,.298,.152,lead)
 for j in range(12):
  a=tau*j/12
  bolt(.472*cos(a),.472*sin(a),2.363,.028,.014,steel)
 G('gasButton')
 drum(0,0,.026,.236,.098,brass)
 drum(0,0,.17,.303,.262,orange)
 drum(0,0,.279,.284,.088,'ffd274')
 for k in range(19):
  a=k*tau/19
  box(.292*cos(a),.292*sin(a),.176,.022,.028,.138,bronze,.004,a)
 G('countStrip')
 raised(0,.097,0,1.548,.448,.248,ink,.024)
 raised(0,-.122,0,1.487,.41,.067,steel,.011)
 raised(0,-.176,0,1.372,.356,.039,night,.009)
 for j in [-1,1]:cross(j*.699,-.205,0,.028)

def supportFixtures():
 G('retortPillar')
 skirt(.699,.695,.091,.019,.107,ink)
 skirt(.678,.68,.08,.084,.16,alloy)
 drum(0,0,.193,.152,.223,steel)
 drum(0,0,1.875,.059,3.501,silver)
 for z in [1.321,3.407]:
  drum(0,0,z,.112,.209,lead)
  knob(0,-.091,z,.076,orange)
  tube((0,0,z),(0,-.411,z),.037,ink,n=12)
 drum(0,0,3.685,.098,.149,steel)
 G('acidProbe')
 # Inert combination probe, floating digital head and etched collar.
 meterBox(0,.238,.063,1.307,.742,.511)
 for i in [-1,1]:
  knob(i*.458,-.316,-.058,.076,blue2 if i<0 else teal)
  ribs(.459*i,-.277,.245,.113,3)
 for z,r,h,c in [(-.361,.214,.163,ink),(-.485,.19,.112,steel),(-.569,.169,.069,brass),(-.733,.126,.289,blue),(-1.285,.085,1.074,silver),(-1.687,.092,.287,lead)]:
  drum(0,0,z,r,h,c,.012)
 ball(0,0,-1.837,.079,.079,.107,'63bbc9',18,11)
 for i in range(12):drum(0,0,-.84-.061*i,.09,.014,ink,.002,16)
 G('transferCell')
 for j in [-1,1]:
  for i in [-1,1]:footing(.977*j,.977*i,-.371,.109)
 skirt(2.402,2.327,.266,-.39,-.224,ink)
 skirt(2.427,2.351,.298,-.321,-.083,steel,.027)
 skirt(2.42,2.344,.282,-.13,-.022,alloy)
 drum(0,0,-.02,1.122,.083,pearl)
 for z,r,c in [(0,1.108,blue),(-.036,1.129,teal)]:hoop(0,0,z,r,.021,c)
 meterBox(0,-1.156,-.182,1.578,.417,.156)
 for i in [-1,1]:knob(i*.931,-1.121,-.202,.115,teal if i<0 else orange)
 G('flaskArm')
 skirt(2.956,2.836,.265,-.396,-.211,lead)
 skirt(2.963,2.837,.268,-.317,-.249,ink)
 skirt(2.968,2.844,.274,-.228,-.153,teal)
 skirt(2.956,2.841,.281,-.162,-.058,pearl)
 drum(0,0,-.031,1.183,.073,silver)
 hoop(0,0,.014,1.131,.026,ink)
 for i0 in [-1,1]:
  for j in [-1,1]:bolt(i0*1.193,j*1.101,-.052,.044,.048)
 meterBox(0,-1.391,-.221,1.899,.451,.133)
 for i in [-1,1]:knob(i*1.144,-1.386,-.221,.136,blue2 if i<0 else teal)
 drum(.14,.957,.097,.164,.236,steel)
 drum(.14,.957,1.672,.074,3.167,silver)
 drum(.14,.957,3.293,.121,.165,lead)
 box(.14,.606,3.165,.13,.741,.106,lead,.029)
 hoop(0,0,3.165,.277,.037,alloy)
 knob(.217,-.205,3.185,.048,teal)
 G('dropArc')
 # Clipped spiral of facets with no overlap between runs.
 for j in range(6):
  a=j*2.39;r=.121+.0991*j
  x=r*cos(a);y=r*sin(a)
  drip=.233*(1-abs(j-2.5)*.264)
  lathe([(-.97+j*.423,.012),(-.891+j*.423,drip*.431),(-.823+j*.423,drip*.382),(-.682+j*.423,.011)],'96dcff',x,y,14)
 G('ionicStand')
 skirt(1.179,.97,.162,-.227,.034,lead,.029)
 skirt(1.154,.963,.161,-.119,.1,pearl)
 meterBox(0,-.488,-.046,.931,.369,.112)
 drum(0,0,.2,.289,.212,steel)
 drum(0,0,1.942,.097,3.294,alloy)
 for z in [.326,1.543,2.29,3.15,3.591]:
  drum(0,0,z,.169,.158,lead)
  cross(0,-.174,z,.054)
 # Guided, wedge-shaped pointer and a conductor carrying the sign
 for i in range(11):box(.034,-.087,2.362+i*.062,.096 if i%5==0 else .045,.016,.013,steel,.003)
 G('energyShift')
 # A temperature track with a cross-hatched ceramic base.
 skirt(5.662,1.823,.173,-.473,-.324,ink,.026)
 skirt(5.703,1.87,.186,-.392,-.236,steel,.04)
 skirt(5.66,1.856,.184,-.271,-.139,silver,.019)
 skirt(5.627,1.852,.187,-.161,-.052,ivory,.026)
 for j in [-1,1]:
  for i in [-1,1]:
   footing(2.477*j,.698*i,-.442,.153)
   bolt(2.412*j,.677*i,-.044,.038,.029)
 meterBox(0,-.919,-.207,3.095,.446,.159)
 for j in [-1,1]:
  ribs(1.918*j,-.919,-.339,.398,5)
  knob(2.374*j,-.928,-.24,.172,teal if j<0 else orange)
 for j in [-1,1]:
  drum(j*2.556,0,.047,.119,.192,lead)
  drum(j*2.556,0,1.636,.058,3.143,silver)
  drum(j*2.556,0,3.167,.148,.116,steel)
  bolt(j*2.556,0,3.262,.088,.074)
  for i0 in range(22):box(2.556*j,-.061,.202+.133*i0,.121 if i0%5==0 else .066,.014,.013,ink)
 G('glassPiston')
 for z,r,d,c in [(.016,.466,.048,ink),(.068,.477,.066,steel),(.11,.453,.035,brass)]:drum(0,0,z,r,d,c)
 for j in range(24):
  a=2*pi*j/24;box(.474*cos(a),.474*sin(a),.066,.018,.025,.047,silver,.003,a)
 drum(0,0,.145,.352,.067,ivory)
 hoop(0,0,.181,.305,.012,steel)
 G('heatKnob')
 knob(0,0,0,.197,orange)
 for i in range(23):
  a=2*pi*i/23
  front(.123*cos(a),-.127,.123*sin(a),.019,.029,brass,.007,8)
 cross(0,-.165,0,.069)

def kineticAssembly():
 # Double-lipped reaction vessel with jacket clamps, removable head, and an
 # exchangeable magnetic carrier. Its transparent volumes are drawn at runtime.
 G('kineticFrame')
 for s in [-1,1]:
  for t in [-1,1]:footing(s*1.049,t*.863,-.509,.138)
 skirt(2.771,2.729,.395,-.548,-.386,ink,.028)
 skirt(2.819,2.764,.416,-.484,-.316,steel,.028)
 skirt(2.799,2.735,.412,-.362,-.088,silver)
 skirt(2.795,2.733,.417,-.196,-.104,teal)
 skirt(2.798,2.738,.416,-.137,-.052,ivory)
 for z,r,h,c in [(-.049,1.252,.079,steel),(.016,1.203,.061,ink),(.046,1.167,.069,alloy)]:
  drum(0,0,z,r,h,c,.009,56)
 hoop(0,0,.081,1.147,.029,lead)
 hoop(0,0,.088,1.117,.019,ivory)
 for i0 in range(4):
  a=i0*pi*.5+.749
  bolt(1.533*cos(a),1.504*sin(a),-.046,.047,.048)
 for j in [-1,1]:
  x=j*1.224
  for z,r,h,c in [(.016,.114,.139,ink),(.139,.127,.173,steel),(1.57,.057,2.83,silver),(2.833,.099,.283,teal),(3.008,.131,.084,ink),(3.114,.101,.129,steel)]:
   drum(x,.187,z,r,h,c)
  for z in [.191,.436,2.777,2.891,3.132]:hoop(x,.187,z,.071,.021,brass,16,6)
  for z in [.152,3.014]:
   box(1.081*j,.187,z,.363,.153,.081,lead)
  knob(x,.065,2.829,.067,orange)
 meterBox(0,-1.323,-.302,1.727,.43,.156)
 for j in [-1,1]:
  knob(j*1.024,-1.258,-.278,.136,teal if j<0 else orange)
  for i0 in range(3):front(j*(.947+.081*i0),-1.334,-.454,.017,.015,mint if i0==0 else lead,.003,8)
 G('kineticCap')
 for z,r,h,c in [(0,1.093,.096,ink),(.056,1.157,.093,steel),(.128,1.128,.106,alloy),(.183,1.101,.059,pearl),(.227,.965,.053,ivory)]:
  drum(0,0,z,r,h,c,.013,56)
 hoop(0,0,.137,1.144,.021,ink)
 hoop(0,0,.243,.911,.013,silver)
 for j in range(14):
  a=j*pi/7
  bolt(1.035*cos(a),1.035*sin(a),.218,.044,.027)
 for j in [-1,1]:
  x=j*.619
  for z,r,h,c in [(.276,.183,.096,lead),(.324,.161,.073,brass),(.397,.106,.118,ink),(.526,.094,.181,silver),(.636,.117,.079,steel)]:
   drum(x,-.213,z,r,h,c,.014,18)
  for k in range(5):hoop(x,-.213,.445+.028*k,.094,.008,ivory,17,6)
 for j in range(2): # return tubes at the back
  x=.368+j*.384
  x0=-x
  path([(x0,.228,.259),(x0,.233,.514),(x0*.872,.266,.633),(x0*.69,.332,.692),(x*.69,.332,.692),(x*.872,.266,.633),(x,.233,.514),(x,.228,.269)],.042,steel if j else orange,14)
  for s in [-1,1]:drum(x*s,.23,.331,.079,.148,lead,.008,16)
 for z,r,h,c in [(.281,.341,.068,blue),(.326,.293,.066,steel),(.459,.228,.221,silver),(.567,.253,.064,ink),(.6,.229,.053,teal)]:
  drum(0,0,z,r,h,c)
 for j in range(21):
  a=j*2*pi/21;box(.23*cos(a),.23*sin(a),.451,.017,.021,.157,lead,.006,a)
 G('tapHandle')
 axial(0,0,.071,.052,.417,steel)
 for s in [-1,1]:axial(.159*s,0,.071,.071,.149,'f7fcff')
 drum(0,0,.056,.104,.132,'e0edf5')
 bolt(0,0,.132,.041,.023)
 G('kineticWhorl')
 drum(0,0,.108,.159,.161,ink)
 drum(0,0,.209,.101,.073,silver)
 for j in range(4):
  i=index()
  box(.423,0,.163,.611,.077,.171,alloy,.022)
  box(.451,-.038,.156,.428,.013,.028,lake,.006)
  twist(i,(0,0,0),(0,0,j*pi/2))
 G('barrierGrip')
 for i0 in range(3):front(0,.009-i0*.041,0,.238-.031*i0,.068,[ink,alloy,amber][i0],.011,32)
 front(0,-.134,0,.106,.062,orange,.016)
 for k in range(6):
  a=k*pi/3
  cross(.19*cos(a),-.093,.19*sin(a),.013)
 G('energyShelf')
 skirt(1.094,.808,.105,-.091,-.047,lead)
 skirt(1.127,.849,.109,-.063,.021,steel)
 skirt(1.093,.815,.091,-.016,.049,ivory)
 meterBox(0,-.423,-.007,.967,.31,.096)
 for i0 in [-1,1]:
  for j0 in [-1,1]:bolt(i0*.456,j0*.312,.051,.034,.017)
 for i0 in range(7):
  box((i0-3)*.087,.219,.063,.043,.156,.034,teal,.005)
 G('fractionBowl')
 lathe([(-.049,.127),(-.017,.188),(.085,.323),(.209,.372),(.257,.373),(.27,.356),(.261,.341),(.169,.296),(.049,.169),(.019,.082)],ivory,n=28)
 hoop(0,0,.223,.375,.019,steel,28,6)
 drum(0,0,.084,.211,.074,silver)
 G('grainGroup')
 rng=np.random.default_rng(1823)
 for j in range(43):
  a=j*2.4
  r=.0415*sqrt(j)
  w=rng.uniform(.046,.071)
  i=index();box(0,0,0,w*1.696,w*1.466,w*1.588,'edfaff' if j%3 else'beccde',.019)
  twist(i,(r*cos(a),r*sin(a),.217+(.289-r)*.566+.017*sin(a)),(a,a*.73,a*1.272))

def analysisBench():
 G('transitionBench')
 skirt(7.112,1.416,.143,-.483,-.297,night,.037)
 skirt(7.139,1.446,.143,-.416,-.215,lead,.024)
 skirt(7.102,1.434,.143,-.307,-.109,silver,.021)
 skirt(7.102,1.414,.143,-.184,-.116,teal)
 skirt(7.071,1.367,.143,-.138,-.006,ivory)
 for i in [-1,1]:
  for j in [-1,1]:
   footing(i*2.933,j*.476,-.443,.174)
   bolt(i*3.319,j*.515,-.009,.049,.018)
  knob(i*2.934,-.706,-.227,.211,lake if i<0 else teal)
  ribs(i*2.161,-.736,-.236,.862,8)
  x=i*2.657
  for z,r,h,c in [(.031,.247,.089,steel),(.107,.19,.089,lead),(.177,.171,.079,teal)]:
   drum(x,0,z,r,h,c)
  x=3.386*i
  for z,r,h,c in [(.067,.108,.158,ink),(2.166,.046,4.207,silver),(4.262,.093,.137,lead)]:
   drum(x,.189,z,r,h,c)
  for k in range(21):box(x-.04*i,.136,.32+k*.186,.166 if k%5==0 else .097,.012,.023,ink)
 meterBox(0,-.741,-.234,3.164,.496,.193)
 G('assayBench')
 skirt(5.928,5.315,.31,-.471,-.274,ink)
 skirt(5.949,5.333,.34,-.402,-.148,steel,.022)
 skirt(5.929,5.317,.314,-.292,-.025,alloy)
 skirt(5.91,5.304,.314,-.127,-.056,blue)
 skirt(5.858,5.263,.277,-.087,.008,ivory)
 skirt(5.576,4.512,.168,.001,.066,silver,.014,y=.284)
 skirt(5.474,4.427,.168,.037,.101,pearl,.014,y=.284)
 for j in range(4):
  for k in range(5):
   x=(k-2)*1.051;y=.284-(j-1.5)*1.054
   drum(x,y,.119,.426,.069,lead,.011,32)
   drum(x,y,.146,.385,.041,silver,.011,32)
   hoop(x,y,.176,.386,.01,ivory,28,5)
   box(x,y-.448,.121,.634,.142,.016,steel,.011)
 i=index()
 meterBox(0,0,0,2.962,.498,.085)
 twist(i,(0,-2.266,.126),(pi*.388,0,0))
 for i0 in [-1,1]:
  for j0 in [-1,1]:
   x=2.764*i0;y=2.471*j0
   bolt(x,y,.024,.047,.044)
   footing(x*.943,y*.952,-.428,.112)
  for z,r,h,c in [(.033,.201,.048,lead),(.074,.188,.107,ink),(.139,.177,.084,teal if i0<0 else amber),(.174,.136,.049,ivory)]:
   drum(i0*2.405,-2.266,z,r,h,c,n=28)
  for j0 in range(4):drum(i0*(1.66+.122*j0),-2.276,.029,.037,.026,[teal,mint,steel,steel][j0],.004,12)

# PIECES

sets=[
  ('formulaCase','化学 · 组成与计量',[valenceBalance,formulaRack,]),
  ('solutionWorks','化学 · 溶液与计量',[analysisBench,kineticAssembly,supportFixtures,reactants,]),
 # SETS
]
if __name__=='__main__':
 renderKits(sets,'化学计量与实验室','ChemistryApparatus.blend','stations.json',__file__)

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from museum import *
grape='7e3cb3';rose='e4586b';apricot='ff9b56';sapphire='3061b4';cyan='2ca8c1';cobalt='376fa9'

shade=['3c883b','75ad35','66a93e','347a2c','579b46','86b92e']
def forms():
 G('moss')
 for j in range(23):
  a=j*2.417;r=.98*sqrt(j/23)
  x,y=r*cos(a),r*sin(a)
  t=.419+.241*sin(a)
  tube((x,y,0),(x,y,t),.035,'759534',.009,n=6)
  for u in range(9):
   f=u*2.424
   blade((x,y,t*.086*u),(x+.141*cos(f),y+.151*sin(f),t*.086*u+.188),.066,shade[(j+u)%6])
  if j%3==1:
   p=(x+.079*cos(a),y,t+.964)
   tube((x,y,.354),p,.017,clay,n=7)
   droplet(*p,.089,.071,.202,'b28128',.776,.42)
   tube((p[0]+.119,y+.044,p[2]+.114),(p[0]+.219,y+.112,p[2]+.246),.078,amber,.012)
 for j in range(16):
  a=j*2.397;t=j*.251
  sweep([(.741*cos(a),.684*sin(a),0,.019),(.744*cos(a),.686*sin(a),-.127,.013),(.817*cos(a),.804*sin(a),-.243-.071*cos(t),.005)],clay,5)
 G('frond')
 sweep([(0,0,-.199,.041),(.017,.014,.771,.024),(.153,.027,1.864,.008)],jade)
 for j in range(14):
  z=.18+j*.117;r=.64*sin(.284+.147*j)**.39*(1-(j/16)**2)
  for s in [-1,1]:
   a=.061*z*z*.733
   p=(a,0,z);q=(a+s*r,.027,z+.313-.008*j)
   blade(p,q,.093-.002*j,shade[j%3],0,-.014,True)
   for i in range(4):
    t=.239+i*.137
    for n in [0,1]:
      ball(a+s*r*t,-.041,z+(.313-.008*j)*t-.032+.069*n,.018,.026,.018,'b57020'if i%2 else 'ce902c',7,5)
 G('fernBush')
 for j in range(9):
  a=j*2.399;v=.113+.107*j
  b=cursor()
  tube((0,0,.053),(0,.028,1.493),.031,'488237',.011)
  for i in range(12):
   z=.154+i*.109;r=.44*sin(.5+.18*i)**.79*(1-(i/14)**2)
   for s in [-1,1]:blade((0,0,z),(r*s,0,z+.207),.074,shade[(j+i)%6],.0,-.062)
  pose(b,(0,0,0),(v,0,a))
  sweep([(0,0,0,.032),(.28*sin(a),.291*cos(a),-.182,.018),(.641*sin(a),.585*cos(a),-.462,.003)],'b88749',7)
 G('cone')
 for j in range(54):
  a=j*2.399;v=j/54
  r=.331*sin(.31+v*2.76)**.549
  droplet(r*cos(a),r*sin(a),v*1.316,.228,.158,.091,['9c602a','b46b35','a46733','834724'][j%4],-.643,a)
  if sin(a)<-.597:ball((r+.066)*cos(a),(r+.066)*sin(a),v*1.316+.137,.058,.049,.067,ochre,9,5)
 cyl(0,0,.622,.182,1.457,rust,.114)
 G('stonefruit')
 for r,c,z in [(1,'f66750',0),(.943,'ffe19a',.013),(.857,'ffc584',.022)]:
  ringmesh([[(r*cos(t)*cos(u),r*sin(t)*cos(u),.986*r*sin(u)+z) for t in (tau*k/36 for k in range(36))]for u in (-1.56+i*.156 for i in range(11))],c,True)
 droplet(0,0,.026,.313,.507,.147,'9b4223',.037,0,20)
 droplet(0,0,.079,.217,.333,.139,ochre,.032)
 for j in range(24):
  a=j*2.399
  ball(.251*cos(a),.379*sin(a),.087,.034,.041,.046,'c98443',8,5)
 tube((0,.91,-.065),(-.11,1.308,-.206),.059,'805325',.042)
 blade((-.063,1.158,-.148),(.832,1.559,-.101),.227,'518932',pi*.5,.108,True)
 G('lotus')
 for j in range(3):
  a=j*2.51
  x,y,h=.69*cos(a),.75*sin(a),.755+.26*sin(j)
  tube((0,0,.173),(x,y,h),.036,'418337')
  ball(x,y,h,.674,.624,.075,shade[j],22,7)
  for l in range(16):
   t=l*tau/16
   tube((x,y,h+.083),(x+.585*cos(t),y+.571*sin(t),h+.05),.009,'91bb65',.004,n=5)
 tube((0,0,.144),(.126,0,1.53),.032,'688d39')
 for j in range(23):
  a=j*2.399;r=.36-j*.007
  droplet(.126+r*cos(a),r*sin(a),1.607+.009*j,.412,.178,.117,['ffb5c2','ffd4dc','ed729c'][j%3],-.371-.029*j,a)
 cyl(.126,0,1.86,.092,.312,'ffd274',.205,16)
 for j in range(9):
  ball(.126+.149*sin(j*2.36),.141*cos(j*2.36),2.029,.038,.037,.031,'d69528',8,5)
 for j in range(4):
  ball(.371*(j-1.5),0,-.057,.224,.137,.122,'ecdb98')
  for a in range(3):tube((.371*(j-1.5),0,-.087),(.41*(j-1.5)+.136*cos(a*2.41),.155*sin(a*2.41),-.344-.177*cos(a)),.024,'bf945c',.006,6)
 G('kelp')
 for j in range(6):
  tilt=.179*sin(2.4*j)
  def pt(t,r):
   z=t*(1.274+.48*cos(j*2.382));x=.346*sin(j*2.398)*(1+z)+.167*sin(3.718*t)-.136*t
   q=r*sin(t*pi)**.731
   return (x+.328*q,.232*cos(j*2.399)+.098*cos(10*t)+.142*q*sin(16*t+j),z+.066*q*cos(18*t))
  rows=[]
  for l in range(20):
   t=.001+.998*l/19
   rows.append([pt(t,r) for r in [-1,0,1]]+[tuple(Vector(pt(t,0))+Vector((0,-.073,0)))])
  ringmesh(rows,['75561b','89621d','aa862f','6d6325'][j%4],True)
  tube((.346*sin(j*2.398),.232*cos(j*2.399),.057),(0,0,-.168),.047,'836326')
 G('banana')
 for j in range(6):
  x=j*.149;y=.168*sin(j)
  p=[(0,0,0,.066),(.037+.314*x,y,.15,.121),(.121+x,y,.45,.157),(.222+x,y,.811,.152),(.325+x,y,1.131,.144),(.236+x,y,1.385,.079),(.162+x,y,1.48,.036)]
  i=cursor()
  sweep(p,['ffbd16','e5bc26','f5d844'][j%3],13)
  tube(p[-2][:3],p[-1][:3],.043,'886025',.046)
  pose(i,(0,0,0),(0,-.55,j*1.114))
 cyl(0,0,.016,.13,.463,'a59735',.173,n=8)
 G('cob')
 for r,col in [(1,'ffb617'),(.91,'fff0c7')]:
  ringmesh([[(r*.72*cos(t)*cos(u),r*sin(t)*cos(u),.569*r*sin(u)+.13*(1-r))for t in (j*tau/27 for j in range(27))]for u in (-1.554+i*.156 for i in range(11))],col,True)
 droplet(.192,-.421,.041,.299,.416,.089,'df9428',.041,.191)
 droplet(.214,-.361,.115,.184,.303,.082,'fcd372',.042,.134)
 blade((.167,-.593,.183),(.247,-.179,.187),.07,jade,pi*.36)
 G('halves')
 for s in [-1,1]:
  droplet(.483*s,0,0,.476,.821,.343,'ffde8b',.027,.077*s,18)
  droplet(.133*s,.064,.236,.126,.373,.153,'e8b35c',.027,-.112*s,15)
  blade((.067*s,-.114,.362),(.237*s,.233,.377),.076,'7cad45',pi*.5)
 tube((.009,-.042,.313),(.041,-.501,.263),.099,'ebc264',.049)


def sections():
 G('cuticle')
 for j in range(4):
  for a in range(9):
   x=(a-4)*.446
   bevel(x,(j-1.5)*.429,0,.441,.421,.211,.094,'93c157'if (a+j)%2 else 'bad578',.031)
   droplet(x-.083,(j-1.5)*.433,.092,.09,.061,.031,'62932e',.053,.27)
 G('palisade')
 for j in range(3):
  for a in range(11):
   x=(a-5)*.357;y=(j-1)*.538
   h=.076*sin(a*2.4+j)
   ball(x,y,0,.182,.234,.462+h,'70aa41'if(a+j)%2 else'8dbc4e',11,8)
   for k in range(4):
    v=k*1.368-.484
    r=.168*cos(v)
    droplet(x+.141*sin(v),y-r,.546*(k/4-.33),.056,.068,.124,'277323',.41*k,0,9)
 G('sponge')
 for j in range(3):
  for a in range(7):
   x=(a-3)*.573;y=(j-1)*.522
   ball(x,y,.123*sin(a*2.39+j),.243,.196,.209,shade[(j+a)%6],9,6)
   for s in [-1,1]:droplet(x+s*.087,y-.167,.173*sin(a*2.39+j),.061,.045,.06,jade)
 G('bundle')
 for i in range(8):
  a=i*tau/8;x=.278*cos(a);z=.253*sin(a)
  tube((x,-1.086,z),(x,.871,z),.122,'45879a'if z>=-.001 else'd99533')
  for r,c in [(.118,'e59736' if z<-.01 else '88ccdf'),(.068,'955926'if z<-.01 else '275473')]:
   tube((x,-1.199+.119*r,z),(x,-1.088,z),r,c,n=14)
 tube((0,-1.19,0),(0,.877,0),.169,'e0c683')
 G('blade')
 # Broad dicot leaf, curved margin and raised branching venation.
 def patch(t,q):
  w=.82*sin(t*pi)**.735*(1.342-.481*t)
  return ((t-.5)*3.448,w*q,.211*sin(pi*t)+.173*q*q*sin(t*pi)-.26*t*t)
 for s in [-1,1]:
  q=[tuple(patch(.001+i*.998/35,j/7*s))for i in range(36)for j in range(8)]
  F=[]
  for i in range(35):
   for j in range(7):
    a=i*8+j;F.append(tuple([a,a+8,a+9,a+1][::s]))
  geo(q,F,'64a321'if s<0 else'74ae33',True)
  for j in range(10):
   t=.059+j*.083
   sweep([patch(t+l*.017,.096*l*s)+(.024-.0017*l,)for l in range(10)],'b2d456',6)
 sweep([patch(k*.02,0)+(.032-.00051*k,)for k in range(51)],'bada58',9)
 tube((-2.371,0,-.123),(-1.713,0,.006),.042,'74a433')
 G('grana')
 for s in [1,.939,.866]:
  ringmesh([[(1.931*s*cos(t)*cos(f),1.317*s*sin(t)*cos(f),.918*s*sin(f)+.191*(1-s))for t in (tau*i/42 for i in range(42))]for f in (-1.555+j*.141 for j in range(12))],['427639','79ad33','c5de66'][int(16*(1-s))],True)
 pts=[(-.968,.307),(-.273,.641),(.596,.606),(1.118,.015),(.568,-.586),(-.349,-.704),(-1.16,-.432),(-.084,.017)]
 for i,(x,y) in enumerate(pts):
  tube((x,y,.191),(*pts[i-1],.191),.064,'5e9225')
  for j in range(4+i%3):
   cyl(x,y,.123+j*.079,.269,.068,'317f30',n=20)
   cyl(x,y,.131+j*.079,.259,.044,'64ae2e',n=20)
 G('winterBud')
 stalk([(0,0,0),(0,0,.361),(0,0,.81),(0,0,1.199)],[.156,.171,.144,.066],'6e9b37')
 for j in range(11):
  a=j*2.4;r=.517-j*.036
  droplet(r*cos(a),r*sin(a),.884+j*.047,.142,.182,.708,['80411a','a7581f','bb7328','6c9435','7eab31','98b534'][min(j,5)],-.197+.046*j,a)
 G('seedBud')
 tube((0,0,.002),(0,0,.725),.122,'609433',.045)
 for j in range(6):
  a=j*2.4
  blade((0,0,.214+j*.093),(.624*cos(a),.714*sin(a),.81+j*.119),.219,shade[j],a,.121,True)
 G('floret')
 tube((0,0,.0),(0,0,1.317),.064,'498832',.031)
 for s in [-1,1]:blade((0,0,.463+s*.119),(.71*s,.079,.721-.161*s),.229,limeLeaf,.361,.148,True)
 for j in range(14):
  a=tau*j/14
  droplet(.364*cos(a),.364*sin(a),1.342,.342,.154,.111,'f68291' if j%2 else 'ffaca7',-.236,a)
 for j in range(13):
  a=j*2.398
  tube((.168*cos(a),.168*sin(a),1.36),(.264*cos(a),.264*sin(a),1.596),.016,cream)
  ball(.264*cos(a),.264*sin(a),1.605,.053,.048,.063,amber,8,5)
 cyl(0,0,1.47,.082,.44,'6ca42b',.049)
 ball(0,0,1.732,.107,.109,.071,'90b838',10,6)
limeLeaf='89b935'
if __name__=='__main__':
 display_kits([('herbs','植物标本与种子',forms),('tissues','叶片、叶绿体与花芽',sections)],'自然博物 · 植物标本馆','Herbarium.blend','plants.json',__file__)

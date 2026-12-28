"""Machined bases for the tactile geometry sets. Cameras face the -Y side.
The classroom runtime adds the changing parts to these precision fixtures.
blender -b -t 2 --factory-startup --python-exit-code 1 -P human/brass.py
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from diorama import *
ink='142e50';alloy='adc8de';bright='edf8ff';edge='557b96';enamel='f2f8fd'
ocean='036ac1';azure='489ef7';teal='008d8a';gold='df9641';grey='d9ebf6';line='839eb4'
mid=3.174
metadata={};names={}
def setRig(k,n):
 start(k);names[k]=n;metadata[k]={'view':[.185,.268,1],'height':mid}
def emit():
 for tag,(vert,faces,colors,shades) in A.buffers.items():
  vert[:]=[(x,-z,y+mid)for x,y,z in vert]
 bake()
def profile(w,d,r,z,b=0,n=9):
 return [((w*.5-r)*X+cos((i+j/n)*pi*.5)*(r-b),(d*.5-r)*Y+sin((i+j/n)*pi*.5)*(r-b),z)for i,(X,Y)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])for j in range(n+1)]
def shell(w,d,r,z,t,c,b=.026):
 rows=[profile(w,d,r,t,b),profile(w,d,r,t+b*.46,b*.17),profile(w,d,r,t+b),profile(w,d,r,z-b),profile(w,d,r,z-.24*b,.19*b),profile(w,d,r,z,b)]
 ringmesh(rows,c,True,False)
 for j in (0,-1):
  n=len(rows[j]);geo(rows[j],[tuple(range(n)) if j else tuple(reversed(range(n)))],c)
def studs(x,y,s=1,ang=.527):
 for z,r,d,c in [(-.008,.091,.054,ink),(.019,.08,.035,alloy),(.044,.061,.026,bright)]:
  cyl(x,y,z,r*s,d,c,n=16)
 box(x,y,.059,.088*s,.014*s,.008,edge,0,ang)
def support(w,d,accent):
 G('support')
 for i in [-1,1]:
  for j in [-1,1]:
   u=(w*.5-.53)*i;v=(d*.5-.393)*j
   cyl(u,v,-.348,.221,.115,ink,.239)
   cyl(u,v,-.308,.235,.063,edge)
   cyl(u,v,-.305,.237,.027,alloy)
 shell(w-.096,d-.092,.372,-.253,-.412,ink,.036)
 shell(w+.033,d+.033,.418,-.115,-.291,accent,.025)
 shell(w+.006,d+.006,.399,-.084,-.148,alloy,.019)
 shell(w+.02,d+.02,.416,-.033,-.11,ink,.022)
 shell(w-.002,d-.002,.399,-.011,-.047,bright,.013)
 G('porcelain')
 shell(w-.094,d-.094,.379,.0,-.03,enamel,.009)
 G('trim')
 for sign in [-1,1]:
  for j in [-1,1]:studs(sign*(w*.5-.257),j*(d*.5-.253),.918,sign*j*.649)
  for j in range(5):
   box(sign*(w*.5-.129),(j-2)*.101,.007,.091,.043,.012,alloy,.005)
  for m in [-1,1]:
   box(sign*(w*.5-.032),m*(d*.5-.693),-.147,.055,.335,.142,ink,.031)
   box(sign*(w*.5-.003),m*(d*.5-.691),-.146,.021,.241,.063,alloy,.009)
def ruler(height,w,c,dy=1):
 n=int(w/.1)
 for j in range(-n,n+1):
  h=.074 if j%5 else .132
  box(j*.1,height-dy*h*.5,.002,.011 if j%5 else .018,h,.006,c)

def lathe(x,y,p,c,n=54):
 ringmesh([[(x+u*cos(j*tau/n),y+u*sin(j*tau/n),v)for j in range(n)] for u,v in p],c,True,False)

def collar(x,y,z,r,c,b=.012,n=42):
 path([(x+r*cos(t),y+r*sin(t),z)for t in np.linspace(0,tau,n+1)],b,c,8)

def wheel(x,y,z,s,paint=gold):
 for i,(u,v,r,h,c) in enumerate([(.141,.133,0,.084,ink),(.134,.121,.064,.023,alloy),(.113,.112,.101,.073,paint),(.092,.085,.141,.018,bright)]):
  cyl(x,y,z+r*s,u*s,h*s,c,v*s,n=44)
 for j in range(21):
  a=j*tau/21
  box(x+.111*s*cos(a),y+.111*s*sin(a),z+.096*s,.019*s,.014*s,.05*s,bright,.004*s,a)
 box(x,y,z+.152*s,.117*s,.021*s,.009*s,edge,.003,.667)
 collar(x,y,z+.071*s,.117*s,'fff5bc',.006*s,34)

def surround(w,d,r,z,depth,col):
 ringmesh([profile(w,d,r,z-depth),profile(w,d,r,z-.009,.002),profile(w,d,r,z,.017),profile(w,d,r,z,.055),profile(w,d,r,z-.011,.073),profile(w,d,r,z-depth,.074)],col,True,False)

def carrier(w,d):
 G('machinedRail')
 surround(w-.027,d-.027,.383,.029,.079,edge)
 surround(w-.087,d-.087,.36,.046,.075,'7295b9')
 surround(w-.145,d-.145,.331,.048,.071,ink)
 for j in [-1,1]:
  for k in [-1,1]:
   x=j*(w*.5-.324);y=k*(d*.5-.31)
   cyl(x,y,.011,.132,.027,ink,.116,n=30)
   collar(x,y,.029,.111,'83d5ef',.009,28)
   cyl(x,y,.039,.075,.038,bright,.069,n=6)
   cyl(x,y,.06,.037,.007,edge,.029,n=6)
   for i in range(3):
    box(x-j*(.205+.042*i),y,.015,.021,.076,.008,'7192af',.003,.28)
 G('aluminium')
 for j in [-1,1]:
  x=(w*.5+.016)*j
  box(x,0,-.123,.107,d*.63,.175,ink,.045)
  box(x+.036*j,0,-.095,.082,d*.556,.119,alloy,.034)
  for i in range(-7,8):
   box(x+.052*j,.114*i,-.011,.031,.043,.084,'7490b3',.009)
  box(x-.158*j,0,.027,.152,d*.453,.043,'d0e8f3',.019)
  box(x-.145*j,0,.045,.079,d*.425,.025,'366188',.009)
  box(x-.153*j,0,.064,.029,d*.418,.018,'81c9ed',.008)
  for k in [-1,1]:
   y=(d*.5-.854)*k
   box(x-.188*j,y,.039,.176,.455,.116,ink,.044)
   box(x-.184*j,y,.103,.142,.412,.052,alloy,.017)
   for u in range(5):box(x-.198*j,y-.123+.062*u,.137,.088,.024,.024,'637e96',.005)
   box(j*(w*.5-.922),k*(d*.5-.057),-.206,.975,.201,.451,ink,.051)
   box(j*(w*.5-.922),k*(d*.5+.02),-.203,.909,.047,.276,'456989',.022)
   for i in range(9):
    box(j*(w*.5-.636-i*.071),k*(d*.5+.046),-.201,.027,.008,.167,alloy)
 G('fineTrim')
 for sign in [-1,1]:
  y=(d*.5-.137)*sign
  box(0,y,.029,w-1.093,.063,.052,'24577d',.018)
  box(0,y+.014,.055,w-1.139,.011,.024,'b5def2',.005)
  for x in [-w*.354,w*.354]:
   box(x,y,.057,.36,.083,.067,ocean,.018)
   for ix in [-1,0,1]:box(x+.048*ix,y,.094,.014,.047,.009,bright,.003)

def calipers():
 setRig('calipers','绘图仪零件 · 圆心、夹座与滑块')
 G('pivot')
 lathe(0,0,[(1.03,-.33),(1.182,-.312),(1.26,-.146),(1.271,.042),(1.173,.139),(.789,.139)],ink,38)
 lathe(0,0,[(1.125,.116),(1.203,.127),(1.157,.227),(.893,.274),(.797,.233)],'b2d8f2',44)
 for j in range(16):
  a=j*tau/16
  box(1.133*cos(a),1.133*sin(a),.193,.104,.076,.067,'dae9ef',.012,a)
 collar(0,0,.284,.899,'f0fcff',.074,35)
 G('cap')
 lathe(0,0,[(.981,.09),(.947,.321),(.874,.512),(.719,.677),(.557,.774),(.331,.836),(.012,.865)],'ffffff',36)
 cyl(0,0,.851,.236,.048,'f9fcff',.213,n=26)
 G('sliderX')
 box(0,0,.031,.484,.109,.189,ink,.038)
 box(0,0,.109,.462,.152,.123,alloy,.028)
 box(0,0,.163,.426,.116,.041,'1072cb',.017)
 for i in range(6):
  x=(i-2.5)*.057
  box(x,0,.194,.024,.076,.024,'bddcf2',.004)
 for x in [-.166,.166]:cyl(x,0,.19,.027,.032,'ffa131',n=9)
 geo([(-.086,-.076,.119),(.086,-.076,.119),(0,-.207,.119)],[(0,2,1)],'ec6a17')
 G('links')
 for j in [-1,1]:
  box(0,j*.045,.008,1,.034,.073,'d0eaff',.012)
  box(0,j*.07,.014,1,.024,.059,'367ab4',.009)
  box(0,j*.055,.053,1,.008,.006,'f8fcff',.002)
 box(0,0,-.021,.989,.099,.022,'155897',.006)
 for i in range(1,20):
  x=i/20-.5
  box(x,.05,.059,.003,.065 if i%5==0 else .034,.008,ink,.001)
 G('flange')
 lathe(0,0,[(.207,-.015),(.258,.007),(.262,.053),(.246,.077),(.137,.095)],ink,51)
 collar(0,0,.076,.246,bright,.017)
 collar(0,0,.088,.211,gold,.009)
 cyl(0,0,.082,.124,.051,alloy,.106,n=33)
 for j in range(12):
  a=tau*j/12
  box(.168*cos(a),.168*sin(a),.091,.063,.027,.018,bright,.004,a)
 G('dish')
 for z,a,h,c,b in [(.0,1.767,.049,ink,.388),(.046,1.881,.072,alloy,.411),(.087,1.893,.051,'ffba56',.403),(.134,1.817,.084,'375c80',.39),(.164,1.775,.058,'d3ebfa',.353)]:
  box(0,z,.208,a,h,b*2,c,.025)
 for x in [-.779,.779]:
  box(x,.073,.644,.21,.105,.04,ink,.019)
  for u in [-1,1]:cyl(x+.048*u,.073,.672,.026,.026,'7297af',n=18)
 G('weight')
 def profileY(points,n=48):
  ringmesh([[(r*cos(tau*i/n),h,-r*sin(tau*i/n)) for i in range(n)] for r,h in points],'ffffff',True,True)
 profileY([(.361,.00),(.399,.014),(.415,.057),(.415,.323),(.391,.362),(.35,.376),(.119,.385),(.114,.423),(.162,.446),(.167,.486),(.153,.507),(.142,.521)],38)
 for h,r in [(.055,.417),(.306,.417),(.445,.158)]:
  path([(r*cos(t),h,r*sin(t)) for t in np.linspace(0,tau,43)],.011,'d5e7ef',6)
 G('band')
 for h,r in [(.072,.416),(.343,.406)]:
  path([(r*cos(t),h,r*sin(t)) for t in np.linspace(0,tau,45)],.012,'ffdd86',6)
 for i in range(12):
  a=tau*i/12
  x=.162*cos(a);z=.162*sin(a)
  box(x,.478,z,.014,.038,.013,'ffce65',.002)
 G('stud')
 wheel(0,0,.019,.786)
 for tag,(vert,faces,colors,shades) in A.buffers.items():
  vert[:]=[(x,-z,y)for x,y,z in vert]
 bake(isolated=True)
 # The individual components share a convenient local origin in the web
 # kit. Spread them on a bench in the source file to make editing easy.
 for i,obj in enumerate(A.collection.objects):
  obj.location=((i%3-1)*3.51,0,(1-i//3)*2.97)


def drafting():
 setRig('drafting','解析几何 · 坐标工作台')
 support(8.734,5.729,ocean)
 carrier(8.734,5.729)
 G('rules')
 for sign in [-1,1]:
  ruler(sign*2.631,3.732,edge,sign)
  box(0,sign*2.631,.009,7.536,.018,.008,edge,.003)
  for i in range(5):
   box(sign*(4.183),sign*(.648+i*.205),.006,.048,.121,.011,azure if i<4 else ocean,.005)
 for j in [-1,1]:
  for i in range(13):
   x=j*1.07+i*.073;y=-2.838
   box(x,y,-.196,.033,.068,.063,'91cbf1',.012)
 emit()
def rose():
 setRig('dial','角与弦 · 分度仪')
 G('spindle')
 for r,z,h,c,r2 in [(2.302,-.442,.128,ink,2.414),(2.526,-.354,.089,alloy,2.583),(2.629,-.273,.129,ink,2.636),(2.643,-.187,.051,gold,2.633),(2.674,-.136,.051,teal,2.668),(2.662,-.068,.112,edge,2.645),(2.643,-.047,.061,bright,2.61),(2.575,-.017,.036,teal,2.592),(2.526,-.015,.047,enamel,2.537)]:
  if c==enamel:
   G('porcelain')
   geo([(2.532*cos(i*tau/144),2.532*sin(i*tau/144),.009) for i in range(144)],[tuple(range(144))],c)
  cyl(0,0,z,r,h,c,r2,n=144)
 G('ruleLip')
 lathe(0,0,[(2.581,-.028),(2.719,-.008),(2.739,.048),(2.703,.088),(2.59,.106),(2.555,.088),(2.519,.036),(2.492,.016)],'325b87',140)
 for r,h,z,c in [(2.752,.032,.036,'96ccfc'),(2.524,.025,.024,'f1b25e'),(2.643,.021,.108,'bddeeb'),(2.342,.009,.016,'8ab4dd'),(1.821,.008,.016,'d1eafb')]:
  collar(0,0,z,r,c,h,138)
 for i in range(12):
  t=(i+.5)*tau/12
  x=2.646*cos(t);y=2.646*sin(t)
  wheel(x,y,.107,.52,teal if i%3 else gold)
 for i in range(48):
  t=tau*i/48
  box(2.621*cos(t),2.621*sin(t),.117,.075,.016,.021,'75c7e5',.004,t)
 G('stationaryRule')
 for j in range(360):
  t=j*tau/360
  r=2.471;h=.161 if j%30==0 else .098 if j%5==0 else .057
  c=ink if j%30==0 else edge if j%5==0 else line
  box((r-h*.5)*cos(t),(r-h*.5)*sin(t),.013,h,.027 if j%30==0 else .011,.009,c,0,t)
  if j%3==0:box(2.687*cos(t),2.687*sin(t),-.107,.093,.074,.188,alloy if j%4 else bright,.012,t)
  if j%90==0:
   u=2.512*cos(t);v=2.512*sin(t)
   cyl(u,v,.028,.044,.062,gold,n=12)
 for r,z,w,c in [(2.248,.016,.008,'97b8ce'),(2.001,.016,.007,'b5c9de')]:
  path([(r*cos(t),r*sin(t),z) for t in np.linspace(0,tau,145)],w,c,5)
 emit()
def meter():
 setRig('meter','数轴 · 直线滑轨')
 G('body')
 for sign in [-1,1]:
  x=3.479*sign
  box(x,0,-.47,.613,1.323,.185,ink,.077)
  box(x,0,-.335,.505,1.483,.182,alloy,.062)
 shell(8.269,1.514,.336,-.197,-.313,ink,.028)
 shell(8.291,1.489,.329,-.111,-.219,ocean,.038)
 shell(8.311,1.52,.32,-.038,-.142,alloy,.043)
 G('porcelain')
 shell(8.217,1.438,.286,0,-.058,enamel,.016)
 G('micrometer')
 for j in [-1,1]:
  y=.669*j
  box(0,y,-.003,7.647,.057,.092,'497295',.015)
  box(0,y,.041,7.509,.022,.019,'b3d8f5',.004)
  box(0,y+.051*j,.002,7.732,.023,.044,ink,.01)
  for k in [-1,1]:
   x=j*3.574
   wheel(x,k*.588,.034,.606,ocean)
   box(x-.238*j,k*.602,.036,.263,.063,.097,ink,.022)
   box(x-.238*j,k*.601,.084,.178,.029,.019,'88e3ed',.007)
 G('runners')
 for y in [-.539,.547]:
  box(0,y,.001,7.483,.039,.021,edge,.009)
  box(0,y-.026,.021,7.467,.014,.017,bright,.007)
 for sign in [-1,1]:
  box(sign*3.979,0,.024,.181,1.274,.111,ocean,.047)
  box(sign*3.698,.927,-.021,.136,.856,.117,alloy,.022)
  cyl(sign*3.691,1.076,.011,.145,.129,ink,n=12)
  wheel(sign*3.691,1.076,.069,1.05)
  box(0,1.077,-.036,7.403,.107,.081,alloy,.036)
  box(0,1.102,-.026,7.331,.024,.094,bright,.007)
  for i in [-1,1]:studs(sign*3.766,i*.506,.718,sign*i*.723)
 emit()
def dice():
 setRig('chance','概率 · 计数矩阵')
 support(6.866,5.508,teal)
 carrier(6.866,5.508)
 for sign in [-1,1]:
  for i in range(14):
   x=(i-6.5)*.347
   box(x,-2.599,.007,.026,.087,.021,teal if i%5==0 else line,.004)
 G('tray')
 box(.012,-.057,.001,4.985,4.278,.016,'c8dbe4',.008)
 box(.012,-.055,.002,4.897,4.193,.021,'7995a7',.005)
 emit()
def rail():
 setRig('sampleBase','统计 · 数据柱底座')
 G('column')
 for i in [-1,1]:
  box(i*3.126,-2.436,-.019,.716,.188,1.156,ink,.064)
  box(i*3.126,-2.402,-.019,.759,.067,1.116,alloy,.017)
  box(i*3.126,-2.323,.062,.653,.092,.725,ink,.027)
 box(0,-2.019,-.107,8.021,.619,.85,ink,.074)
 box(0,-2.121,-.048,8.154,.553,1.01,ocean,.104)
 box(0,-2.116,.071,8.137,.483,1.072,alloy,.057)
 box(0,-2.093,.134,7.921,.394,1.127,bright,.071)
 box(0,-1.866,.639,7.683,.041,.044,teal,.009)
 for sign in [-1,1]:
  box(sign*3.904,-2.116,.123,.286,.507,1.121,ink,.061)
  cyl(sign*3.91,-2.117,.682,.074,.046,gold,n=14)
 G('gauge')
 for x in [-3.829,3.829]:
  wheel(x,-2.117,.747,.819)
  box(x,-1.893,.074,.476,.096,1.082,alloy,.028)
 for j in range(61):
  x=(j-30)*.115
  box(x,-1.896,.694,.016,.087 if j%5 else .151,.013,edge,.002)
 for sign in [-1,1]:
  x=sign*3.071
  box(x,-2.45,.568,.616,.087,.08,alloy,.011)
  for n in range(9):box(x+(n-4)*.059,-2.451,.628,.031,.089,.072,ink,.009)
 emit()
def eq():
 setRig('beams','等式 · 平衡仪')
 G('baseStand')
 for w,y,v,z,h,c in [(3.179,-2.003,1.093,-.016,.217,ink),(3.161,-1.888,1.096,-.016,.127,alloy),(2.92,-1.83,.967,-.012,.089,bright),(2.244,-1.738,.709,-.012,.12,ocean),(1.496,-1.66,.691,-.024,.103,ink)]:
  box(0,y,z,w,h,v,c,.037)
 for j in [-1,1]:
  box(j*1.061,-2.102,.01,.275,.088,.937,ink,.035)
  for k in [-1,1]:box(j*1.314,-1.849,k*.402,.136,.093,.137,edge,.029)
 G('pillar')
 for a,b,c,z in [(.779,.169,ink,-.086),(.667,.101,alloy,.027),(.585,.081,ocean,.051)]:
  loop=lambda x:[(-a,-1.621,x),(a,-1.621,x),(b,-.089,x),(-b,-.089,x)]
  ringmesh([loop(z-.22),loop(z)],c)
 for z,w,h,c in [(.136,.355,.12,ink),(.202,.296,.104,alloy),(.26,.263,.15,gold)]:cyl(0,-.115,z,w,h,c,n=36)
 G('needle')
 for rr,h,w,c in [(1.007,-.438,.086,ink),(.968,-.382,.097,alloy),(.948,-.324,.124,'d3e7fd'),(.752,-.263,.043,'063b67')]:
  path([(rr*sin(t),rr*cos(t)-.115,h)for t in np.linspace(-.66,.66,43)],w,c,10)
 for j in range(-7,8):
  t=j*.08;r=.961
  box(r*sin(t),r*cos(t)-.115,-.197,.018,.117 if j%5 else .197,.027,edge if j else ocean,.005,-t)
 for j in [-1,1]:
  box(j*.188,.279,-.461,.087,1.159,.161,ink,.021,-j*.396)
  wheel(j*1.318,-1.888,.522,.789)
  for k in range(8):
   x=j*(.097+k*.056)
   box(x,-1.288,.068,.027,.294,.052,ink,.01)
   box(x,-1.288,.094,.011,.265,.012,'99d4fa',.003)
  path([(j*.606,-1.61,.104),(j*.186,-.408,.104)],.032,alloy,8)
 for x in [-1.302,1.302]:
  box(x,-2.086,.513,.36,.017,.051,'9ee5fc',.006)
 emit()
if __name__=='__main__':
 for make in [drafting,rose,meter,dice,rail,eq,calipers]:
  if not subset or make.__name__ in subset:make()
 publish('数学器具',names,metadata,'Mathematics.blend','fixtures.json','数学实验桌 · 可编辑的刻度与支承件。模型按场景分组，曲线、弦、测量点与滑块由课堂端按参数实时装配。',__file__)

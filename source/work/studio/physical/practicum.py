"""Adjustable teaching instruments. Each detachable object's origin is its
working datum. Coordinates are those of the scale before the WebGL camera.
blender -b -t 2 --factory-startup --python-exit-code 1 -P physical/practicum.py
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from workshop import *

def metrology():
 G('ruler')
 # 7 cm x 10 tick subdivisions, face parallel to the object
 for z,h,c in [(.013,1.011,bronze),(.062,.964,gold),(.092,.898,'ffea9a')]:
  box(0,0,0,7.696,z,h,c,.022)
 for i in range(71):
  x=i*.1-3.5;t=.311 if i%10==0 else .222 if i%5==0 else .136
  box(x,-.049,.451-t*.5,.018 if i%5==0 else .013,.012,t,black)
 for i in [-1,1]:
  box(i*3.796,0,0,.134,.136,1.029,ink,.021)
  for j in [-1,1]:cross(i*3.803,-.073,j*.372,.034)
 G('oakBox')
 box(0,0,.359,1.582,1.107,.707,'bd7838',.059)
 for i in [-1,1]:
  box(0,.553*i,.363,1.515,.028,.601,'e6a351',.011)
  for j in [-1,1]:
   box(.667*j,.569*i,.361,.181,.058,.675,'ac572d',.009)
   for t in [.128,.602]:cross(.671*j,i*.606,t,.048)
  box(.771*i,0,.361,.061,1.019,.618,'db883a',.012)
 for j in range(4):
  box(0,.254*(j-1.5),.701,1.51,.243,.069,'e3954c' if j%2 else 'f3b465',.016)
 for i in range(4):
  path([(-.53,-.571,.155+i*.133),(-.171,-.571,.118+i*.132),(.09,-.571,.15+i*.117),(.529,-.571,.143+i*.127)],.007,'d28d3c',5)
 G('watch')
 i=index()
 for z,r,h,c in [(0,.923,.232,ink),(.136,.893,.096,silver),(.198,.854,.071,ivory),(.202,.799,.078,pearl)]:
  drum(0,0,z,r,h,c,.018,64)
 ticks(0,0,.249,.794,60,c=ink,r2=.838)
 twist(i,(0,0,0))
 for j in [-1,0,1]:
  i=index()
  drum(0,0,.958,.092,.174,lead);drum(0,0,1.065,.141,.129,gold if not j else blue2)
  twist(i,(0,0,0),(0,j*.711,0))
 G('benchBalance')
 # Centre at the knife edge. Empty trays at height .78
 skirt(3.715,1.608,.153,-1.303,-1.106,ink)
 skirt(3.61,1.6,.146,-1.143,-.924,blue)
 skirt(3.304,1.395,.115,-.967,-.897,alloy)
 for i in [-1,1]:
  for t in [-1,1]:footing(1.469*i,.512*t,-1.29,.165)
  knob(i*1.327,-.804,-1.043,.102)
  tube((i*.495,.12,-.932),(i*.123,.12,.086),.095,steel,.071,12)
  box(i*1.981,0,.191,.115,.408,.846,steel,.038)
  tube((i*1.981,0,.522),(i*1.981,0,.842),.092,ink,n=16)
  lathe([(.633,.301),(.658,.621),(.717,.864),(.831,.916),(.837,.871),(.746,.814),(.695,.616),(.674,.416)],silver,i*1.981)
  drum(i*1.981,0,.678,.74,.044,alloy)
  hoop(i*1.981,0,.835,.896,.028,steel)
  for j in [-1,1]:
   box(i*1.05,.134,.241*j,1.996,.167,.141,blue,.034)
   tube((i*.107,.159,0),(i*1.863,.159,.242*j),.049,blue2,n=8)
  box(i*2.353,.14,0,.606,.167,.083,lead,.017)
  i0=index();drum(0,0,0,.115,.233,brass);twist(i0,(i*2.419,.14,0),(0,pi*.5,0))
  for j in range(5):
   i0=index();drum(0,0,0,.124,.027,bronze);twist(i0,(i*2.346+i*j*.041,.14,0),(0,pi*.5,0))
 box(0,-.191,-.139,3.846,.138,.381,ivory,.03)
 box(0,-.268,-.303,3.886,.107,.069,lead,.018)
 for j in range(51):
  a=.134 if j%5==0 else .078
  box(-1.75+j*.07,-.269,.024-.5*a,.022 if j%5==0 else .013,.016,a,ink)
 front(0,.022,0,.21,.252,ink)
 for j in [-1,1]:
  tube((j*.323,0,0),(j*.613,0,.683),.036,steel)
  tube((0,0,.199),(j*.242,0,.67),.041,silver)
 box(0,0,.764,1.272,.139,.379,ivory,.032)
 for j in range(21):
  box(.055*(j-10),-.071,.829,.024 if j%5==0 else .015,.019,.164 if j%5==0 else .108,red if j==10 else black)
 box(0,-.075,.431,.052,.052,.888,red,.011)
 G('sliderMass')
 for y in [-.068,.07]:box(.139,y,-.122,.282,.062,.461,brass,.022)
 box(.14,0,.116,.28,.174,.11,bronze,.027)
 box(.018,-.107,-.123,.031,.012,.411,red)
 cross(.134,-.13,-.119,.078)
 G('massGram')
 lathe([(0,.329),(.022,.383),(.089,.39),(.112,.368),(.426,.368),(.469,.339),(.471,.15),(.597,.147),(.599,.202),(.736,.193),(.761,.154)],brass)
 for z in [.127,.166,.397,.67]:hoop(0,0,z,.369 if z<.43 else .196,.011,bronze)
 G('springBody')
 skirt(.822,.567,.115,-1.209,1.213,ink)
 skirt(.769,.587,.119,-1.164,1.194,blue)
 for j in [-1,1]:
  skirt(.821,.589,.11,1.128*j-.065,1.128*j+.065,steel)
  cross(.308*j,-.297,1.139,.052)
 box(.126,-.313,0,.392,.044,2.128,ivory,.018)
 box(-.185,-.302,0,.211,.031,2.09,night,.012)
 for i in range(26):
  a=.17 if i%5==0 else .092
  box(-.05+a*.5,-.341,.997-i*.08,a,.018,.023 if i%5==0 else .014,ink)
 i=index();hoop(0,0,0,.181,.036,steel,24,8);twist(i,(0,0,1.421))
 drum(0,0,1.222,.095,.139,brass)
 G('thermos')
 lathe([(.01,.716),(.057,.777),(.167,.787),(.242,.786),(2.071,.781),(2.263,.673),(2.695,.661),(2.724,.609),(2.722,.589),(2.282,.607),(2.094,.706),(.166,.71)],silver,n=52,caps=False)
 for z,h,r,c in [(.127,.251,.79,ink),(.246,.089,.811,bronze),(1.221,1.824,.791,teal),(2.092,.144,.812,ink),(2.236,.073,.745,brass),(2.632,.059,.686,bronze)]:
  drum(0,0,z,r,h,c,.014,52) if z<2.17 else hoop(0,0,z,r,h*.46,c)
 for j in range(4):hoop(0,0,2.336+j*.075,.674,.023,ivory)
 path([(.71,0,1.931),(1.062,0,1.918),(1.197,0,1.783),(1.197,0,.886),(1.086,0,.75),(.76,0,.75)],.104,lead)
 box(0,-.78,1.583,.593,.069,.178,ivory,.026)
 G('thermosCap')
 drum(0,0,.297,.841,.567,blue);drum(0,0,.584,.817,.082,lead)
 drum(0,0,.612,.679,.071,pearl);hoop(0,0,.024,.814,.028,alloy)
 for j in range(31):
  t=j*tau/31;box(.831*cos(t),.831*sin(t),.314,.037,.077,.263,steel,.012,t)

def traffic():
 G('express')
 # Train car along the x-axis
 skirt(3.826,1.069,.283,.185,.652,ink)
 skirt(3.97,1.118,.322,.361,.951,ivory)
 skirt(3.902,1.074,.261,.806,1.142,blue2)
 skirt(3.827,1.049,.281,.976,1.157,ivory)
 for v in [-1,1]:
  box(0,.558*v,.463,3.52,.036,.116,blue,.016)
  for i in range(2):
   x=(i-.5)*2.863
   for d in [-1,1]:
    front(x+.138*d,.488*v,.161,.152,.125,black,.007)
    front(x+.138*d,.556*v,.161,.095,.026,silver,.004)
   box(x,.561*v,.715,.402,.062,.392,ink,.022)
  for i in range(7):
   x=(i-3)*.337
   box(x,.558*v,.715,.281,.084,.266,ink,.026)
   box(x,.596*v,.712,.237,.029,.202,'3984af',.014)
   box(x-.05,.613*v,.793,.107,.004,.022,aero)
  box(1.979*v,0,.792,.043,.734,.348,ink,.018)
  for i in [-1,1]:front(1.978*i,v*.38,.348,.073,.092,gold,.007)
 skirt(1.062,.807,.087,1.14,1.261,alloy);skirt(1.052,.69,.064,1.193,1.289,steel)
 for j in range(8):box(.118*(j-3.5),0,1.291,.058,.606,.026,ink)
 G('track')
 for j in range(17):box((j-8)*.416,0,.035,.242,1.476,.072,'9d6341',.018)
 for i in [-1,1]:
  box(0,.393*i,.094,7.344,.129,.069,steel,.011)
  box(0,.393*i,.149,7.338,.083,.052,alloy,.012)
  for j in range(17):bolt((j-8)*.416,i*.492,.079,.028,.019)
 G('marker')
 for i in [-1,1]:
  cyl(i*.516,0,.783,.043,1.566,steel)
  drum(.516*i,0,.088,.16,.178,ink)
 box(0,0,1.574,1.939,.122,.87,blue,.058)
 box(0,-.064,1.61,1.786,.029,.646,ivory,.026)
 box(0,-.081,1.303,1.792,.029,.106,gold,.017)
 for i in [-1,1]:cross(.876*i,-.083,1.949,.035)
 G('tug')
 def hull(x,y,z,w,d,h,C):
  rows=[]
  for zz,scale in [(z,.86),(z+.354*h,.947),(z+h,1)]:
   rows.append([(x+a*w/2*scale,y+b*d/2*scale,zz)for a,b in [(-1,-.51),(-.834,-.968),(.516,-1),(.86,-.602),(1,0),(.86,.602),(.516,1),(-.834,.968),(-1,.51)]])
  ringmesh(rows,C,True,False);geo(rows[2],[tuple(range(9))],C)
 hull(0,0,-.494,3,1.339,.553,blue)
 hull(0,0,.047,3.031,1.35,.084,ivory)
 hull(0,0,.121,3.063,1.378,.096,red)
 skirt(1.347,1.169,.083,.211,.746,ivory,x=-.268)
 skirt(1.084,1.091,.069,.652,1.138,blue2,x=-.294)
 for j in range(3):
  box(-.75+j*.451,-.604,.491,.298,.037,.257,ink,.011)
  box(-.782+j*.451,-.626,.557,.14,.012,.047,steel)
 for j in range(2):box(-.529+j*.455,-.556,.921,.344,.045,.244,night,.01)
 box(.187,0,.936,.164,.929,.249,ink,.014)
 skirt(1.219,1.216,.068,1.094,1.206,ivory,x=-.271)
 cyl(-.547,0,1.492,.112,.581,ink);cyl(-.547,0,1.668,.127,.154,red)
 tube((-.028,0,1.19),(-.028,0,1.764),.024,ivory)
 box(.087,0,1.628,.27,.042,.176,orange,.012)
 for i in [-1,1]:
  drum(.809,.38*i,.242,.097,.177,lead)
  for j in range(3):tube((.87,0,.244),(1.102,.312*i,.343),.027,alloy,n=10)
 G('textbooks')
 for n,(x,y,z,w,d,h,a,c) in enumerate([(.017,.005,0,1.796,1.118,.2,.064,blue),(-.04,-.035,.2,1.571,1.293,.184,-.134,red),(0,0,.384,1.508,1.195,.252,.022,teal)]):
  for q in [0,h-.023]:box(x,y,z+.011+q,w,d,.023,c,.009,a)
  box(x,y,z+.47*h,w*.973,d*.969,h*.787,ivory,.014,a)
  box(x-w*.48*cos(a),y-w*.48*sin(a),z+.5*h,.029,d,h,c,.009,a)
  for j in range(6):box(x,y-d*.494,z+.033+.022*j,w*.942,.011,.006,silver,.001,a)
  if n==2:
   for j in range(4):box(x-.302,y-.024+j*.156,z+h,.63,.091,.01,gold,.001,a)
 G('skis')
 for i in [-1,1]:
  y=i*.432
  box(0,y,.079,4.988,.493,.16,'e5542b' if i>0 else blue2,.064)
  box(-.33,y,.142,3.91,.349,.062,ivory,.02)
  box(.846,y,.192,1.785,.227,.041,orange)
  for j in [-1,1]:
   box(j*2.451,y,.122,.581,.479,.17,ink,.061)
   box(j*2.527,y,.286,.527,.431,.215,blue,.061)
   box(j*.636,y,.217,.246,.457,.222,black,.052)
   box(j*.621,y,.349,.212,.276,.082,silver,.029)
  for j in range(4):box(-1.291-j*.247,y,.186,.136,.374,.031,blue)

def export_kit():
 names={};meta={}
 for k,fn,title in [('metrology',metrology,'计量 · 质量与长度'),('traffic',traffic,'载具 · 观察与受力')]:
  if subset and k not in subset:continue
  start(k);fn();bake()
  items=list(A.collection.objects);cols=3;rows=math.ceil(len(items)/cols)
  for j,ob in enumerate(items):
   center=sum((Vector(coord)for coord in ob.bound_box),Vector())/8;s=2.224/max(ob.dimensions)
   ob.location=Vector(((j%cols-1)*2.964,0,((rows-1)/2-j//cols)*2.462))-center*s
   ob.scale=(s,s,s)
  names[k]=title;meta[k]={'view':[.139,.267,1],'height':0,'parts':[o.name.split('_',1)[1]for o in items]}
 publish('课堂观察仪器',names,meta,'PracticalLab.blend','practicum.json','部件以工作轴心建模。开关、指针、游码、挂钩和运动轨迹在网页端按参数装配。',__file__)
if __name__=='__main__':export_kit()

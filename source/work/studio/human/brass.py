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
def drafting():
 setRig('drafting','解析几何 · 坐标工作台')
 support(8.734,5.729,ocean)
 G('rules')
 for sign in [-1,1]:
  ruler(sign*2.729,3.72,line,sign)
  box(0,sign*2.727,.009,7.536,.018,.008,edge,.003)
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
 for r,z,h,c,r2 in [(2.302,-.442,.128,ink,2.414),(2.526,-.354,.089,alloy,2.583),(2.629,-.273,.129,ink,2.636),(2.643,-.187,.051,gold,2.633),(2.674,-.136,.051,teal,2.668),(2.662,-.068,.112,edge,2.645),(2.643,-.016,.069,bright,2.61),(2.575,-.017,.036,teal,2.592),(2.526,-.015,.047,enamel,2.537)]:
  cyl(0,0,z,r,h,c,r2,n=144)
 G('stationaryRule')
 for j in range(144):
  t=j*tau/144
  r=2.471;h=.161 if j%12==0 else .098 if j%3==0 else .057
  c=ink if j%12==0 else edge if j%3==0 else line
  box((r-h*.5)*cos(t),(r-h*.5)*sin(t),.013,h,.027 if j%12==0 else .013,.009,c,0,t)
  box(2.661*cos(t),2.661*sin(t),-.119,.032,.055,.098,alloy if j%4 else bright,.008,t)
  if j%36==0:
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
 shell(8.217,1.438,.286,0,-.058,enamel,.016)
 G('runners')
 for y in [-.539,.547]:
  box(0,y,.001,7.483,.039,.021,edge,.009)
  box(0,y-.026,.021,7.467,.014,.017,bright,.007)
 for sign in [-1,1]:
  box(sign*3.979,0,.024,.181,1.274,.111,ocean,.047)
  box(sign*3.698,.927,-.021,.136,.856,.117,alloy,.022)
  cyl(sign*3.691,1.076,.011,.145,.129,ink,n=12)
  cyl(sign*3.691,1.076,.073,.091,.078,gold,n=15)
  box(0,1.077,-.036,7.403,.107,.081,alloy,.036)
  box(0,1.102,-.026,7.331,.024,.094,bright,.007)
  for i in [-1,1]:studs(sign*3.766,i*.506,.718,sign*i*.723)
 emit()
def dice():
 setRig('chance','概率 · 计数矩阵')
 support(6.866,5.508,teal)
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
 emit()
for make in [drafting,rose,meter,dice,rail,eq]:
 if not subset or make.__name__ in subset:make()
publish('数学器具',names,metadata,'Mathematics.blend','fixtures.json','数学实验桌 · 可编辑的刻度与支承件。模型按场景分组，曲线、弦、测量点与滑块由课堂端按参数实时装配。',__file__)

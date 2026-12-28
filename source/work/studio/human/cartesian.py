"""Parametric mathematics · reusable 3D metrology and counting implements.
The mechanical centres in the source are laid out after export. Geometry is
authored facing +Z, then baked into local pointing and axial coordinates.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from brass import *
import diorama
from mathutils import Euler
amber='ffae3e';ice='e7f6ff';indigo='26529c';brass='ebb347'
copper='c3742f';pearl='f3fbff';rubber='253950';arm='334f6c';black='102336'
def metricKnob(x,y,size=1):
 for r,z,h,c in [(.389,.021,.078,ink),(.364,.061,.061,edge),(.333,.122,.113,alloy),(.338,.217,.112,'6289a9'),(.331,.264,.053,arm),(.299,.296,.048,ice),(.269,.32,.031,'223f56')]:
  cyl(x,y,z*size,r*size,h*size,c,n=54)
 for j in range(32):
  a=tau*j/32
  box(x+.343*size*cos(a),y+.343*size*sin(a),.175*size,.016*size,.026*size,.156*size,alloy,.004*size,a)
 for i in [-1,1]:
  for j in [-1,1]:
   u,v=x+i*.151*size,y+j*.15*size
   cyl(u,v,.341*size,.019*size,.014*size,bright,n=10)
def annular():
 G('plotTrunnion')
 for z,r,h,c in [(.002,.224,.052,ink),(.042,.209,.066,alloy),(.091,.191,.046,edge),(.135,.169,.058,'fbfdfc'),(.159,.116,.044,arm),(.196,.089,.049,alloy)]:
  cyl(0,0,z,r,h,c,n=36)
 for i in range(10):
  a=tau*i/10
  cyl(.149*cos(a),.149*sin(a),.168,.015,.018,edge,n=9)
 box(0,0,.226,.082,.015,.008,edge,.002,.812)
 G('slideBody')
 # Measuring slide. The core is tinted per vector in the classroom.
 box(.5,0,0,1,.143,.077,'effaff',.017)
 box(.479,0,.041,.917,.047,.021,'b3cee8',.008)
 for j in range(16):
  x=(j+.6)/16
  box(x,.046,.042,.005,.042 if j%4==0 else .022,.009,'567a9b',.001)
 G('slideIndents')
 for s in [-1,1]:box(.5,s*.071,.016,.996,.016,.031,alloy,.006)
 for i in [.082,.886]:
  box(i,0,.062,.041,.126,.018,ice,.004)
  for j in [-1,1]:cyl(i,j*.045,.077,.012,.017,ink,n=10)
 G('vectorPointer')
 # Tip stays at local origin at every angle. Recessed bevel at trailing edge.
 rows=[]
 for z,f in [(-.059,.937),(-.043,1),(.037,1),(.056,.925)]:
  rows.append([((x+.19)*f-.19,y*f,z) for x,y in [(-.354,-.159),(0,0),(-.354,.159),(-.32,.056),(-.32,-.056)]])
 ringmesh(rows,'f5faff',False,True)
 for j in [-1,1]:
  box(-.199,j*.058,.058,.168,.012,.009,'c7def1',.002,-j*.428)
 G('traceCursor')
 cyl(0,0,.024,.134,.047,ink,n=38)
 cyl(0,0,.081,.114,.067,alloy,n=36)
 cyl(0,0,.119,.103,.049,edge,n=36)
 cyl(0,0,.145,.084,.034,brass,n=36)
 for j in range(14):
  a=tau*j/14
  box(.109*cos(a),.109*sin(a),.091,.026,.013,.048,ice,.004,a)
 G('pilotMark')
 cyl(0,0,.161,.074,.025,pearl,.067,n=24)
 cyl(0,0,.178,.056,.016,'eff9ff',.039,n=24)
 G('zeroSeal')
 cyl(0,0,.04,.089,.062,edge,n=24)
 collar(0,0,.092,.071,ice,.018,21)
 cyl(0,0,.083,.057,.037,'26b595',n=24)
 G('indexCarriage')
 box(0,0,.057,.502,.163,.141,ink,.026)
 box(0,0,.135,.475,.216,.109,alloy,.027)
 box(0,0,.193,.432,.193,.083,edge,.027)
 for s in [-1,1]:
  for j in range(4):box((.087+.033*j)*s,.019,.239,.012,.107,.018,bright,.006)
  cyl(.157*s,-.065,.23,.025,.019,ink,n=10)
 box(0,-.012,.227,.104,.232,.035,amber,.014)
 cyl(0,.067,.259,.039,.031,'fffde3',n=16)
 for j in [-1,1]:box(j*.044,-.136,.254,.127,.034,.027,copper,.009,j*.647)
 G('turnSelector')
 # White index ring and inset detents for four transforms.
 cyl(0,0,.016,.656,.11,arm,n=64)
 cyl(0,0,.084,.627,.083,alloy,n=64)
 cyl(0,0,.122,.608,.031,pearl,n=64)
 collar(0,0,.149,.584,edge,.014)
 for j in range(32):
  a=j*tau/32;r=.547
  if j%8==0:
   cyl(r*cos(a),r*sin(a),.172,.045,.044,teal,n=16)
   cyl(r*cos(a),r*sin(a),.196,.028,.015,'e9feff',n=12)
  else:
   box(.552*cos(a),.552*sin(a),.151,.08 if j%4==0 else .052,.014,.014,edge,.004,a)
 G('selectorRotor')
 metricKnob(0,0,1)
 box(0,.293,.336,.052,.312,.031,amber,.01)
 box(0,.369,.355,.021,.153,.016,'fff0bd',.004)
 G('readGuide')
 box(0,0,.042,1.471,.713,.123,ink,.055)
 box(0,0,.121,1.436,.68,.092,alloy,.04)
 box(0,0,.165,1.354,.621,.058,black,.034)
 for s in [-1,1]:
  for t in [-1,1]:
   cyl(s*.637,t*.268,.195,.02,.014,alloy,n=9)
 G('indexWell')
 box(0,0,.044,.928,3.717,.098,edge,.044)
 box(0,0,.103,.871,3.651,.076,alloy,.028)
 box(0,0,.145,.815,3.581,.053,pearl,.019)
 for j in range(31):
  y=.105*(j-15)
  box(-.221,y,.182,.198 if j%5==0 else .107,.015,.026,edge,.005)
 box(.103,0,.183,.151,3.335,.039,arm,.017)
 box(.103,0,.209,.062,3.316,.04,alloy,.015)
 for s in [-1,1]:box(.104,s*1.664,.218,.291,.057,.038,ink,.013)
 G('guideSlide')
 box(0,0,.042,.472,.183,.128,arm,.028)
 for j in [-1,1]:box(.171*j,0,.116,.063,.193,.034,alloy,.009)
 for j in range(4):box((j-1.5)*.061,0,.161,.022,.146,.04,'bcdaee',.007)
 for s in [-1,1]:box(.319*s,0,.017,.176,.057,.06,amber,.011)
 G('scaleBacking')
 box(0,0,.003,.215,3.738,.047,arm,.023)
 box(0,0,.049,.085,3.53,.073,alloy,.016)
 box(0,0,.089,.027,3.524,.022,bright,.004)
 for s in [-1,1]:
  box(0,s*1.731,.093,.235,.174,.14,edge,.04)
  wheel(0,s*1.74,.159,.43)
def exportParts():
 setRig('mathParts','函数 · 轨迹与测量机构')
 annular()
 counting()
 delineate()
 metadata['mathParts']['parts']=list(A.buffers)
 for tag,(v,f,col,normal)in A.buffers.items():v[:]=[(x,-z,y) for x,y,z in v]
 bake(isolated=True)
 for i,o in enumerate(A.collection.objects):
  o.location=(((i%5)-2)*2.76,0,(2-i//5)*3.866)
# MORE
def counting():
 # Token, relief on both sides, milled edge, bearing housing and dial.
 G('tossDisc')
 for z,r,h,c in [(0,.583,.128,brass),(-.064,.596,.014,'fff5aa'),(.064,.596,.014,'ffdb6a')]:
  cyl(0,0,z,r,h,c,n=64)
 for s in [-1,1]:
  cyl(0,0,s*.071,.519,.027,'f6af2e' if s>0 else 'a96021',n=58)
  collar(0,0,s*.082,.562,'e39429',.031,56)
  collar(0,0,s*.086,.491,'fff7b7',.013,52)
  for k in range(28):
   a=tau*k/28
   cyl(.449*cos(a),.449*sin(a),s*.092,.012,.021,'fffad3',n=8)
 for j in range(63):
  a=j*tau/63
  box(.586*cos(a),.586*sin(a),0,.017,.019,.111,'ffec9f',.003,a)
 rows=[]
 for z,f in [(.078,.94),(.104,1),(.152,.88)]:
  rows.append([((.369 if i%2==0 else .177)*f*cos(pi/2+i*pi/5),(.369 if i%2==0 else .177)*f*sin(pi/2+i*pi/5),z)for i in range(10)])
 ringmesh(rows,'fff2a7',False,True)
 for j in [-1,1]:
  box(0,j*.081,-.119,.546,.083,.059,'fff0bb',.015,.179)
 collar(0,0,-.101,.359,'ffe280',.021,38)
 G('tossStation')
 for r,z,h,col in [(.876,-.073,.068,ink),(.892,-.012,.062,edge),(.884,.021,.026,bright),(.847,.047,.064,arm),(.789,.107,.041,'0e344f')]:
  cyl(0,0,z,r,h,col,n=64)
 collar(0,0,.117,.804,alloy,.018)
 for j in range(25):
  a=j*tau/25
  box(.734*cos(a),.734*sin(a),.133,.053,.018,.011,'86c3e8',.004,a)
 for i in [-1,1]:
  x=i*.721
  box(x,0,.461,.173,.223,.766,edge,.041)
  for s in [-1,1]:box(x+.081*s,0,.429,.02,.162,.51,alloy,.009)
  tube([x-i*.151,0,.767],[x+i*.078,0,.767],.077,alloy,n=24)
  box(x,0,.813,.129,.187,.114,arm,.019)
  wheel(x,0,.891,.438)
 G('countEdge')
 box(0,0,0,.982,.132,.972,edge,.027)
 box(0,.046,0,1,.073,.973,alloy,.026)
 box(0,.093,0,.949,.053,.927,ice,.022)
 for s in [-1,1]:
  for t in [-1,1]:
   x=s*.393;z=t*.369
   tube((x,.119,z),(x,.132,z),.038,ink,n=10)
   box(x,.136,z,.042,.008,.009,alloy,.003)
  box(.396*s,.029,.483,.071,.097,.039,ink,.009)
 G('countCollar')
 box(0,0,0,1,.118,1,edge,.034)
 box(0,.062,0,.946,.067,.959,alloy,.017)
 box(0,.091,0,.899,.053,.895,arm,.016)
 for s in [-1,1]:
  box(.378*s,.027,.513,.091,.111,.083,bright,.015)
 G('meanRider')
 box(0,0,0,.488,.254,.235,arm,.047)
 box(0,0,.141,.46,.219,.13,alloy,.026)
 box(0,0,.211,.371,.172,.033,'ed7023',.011)
 for s in [-1,1]:
  cyl(.166*s,0,.235,.035,.026,pearl,n=11)
  box(.166*s,0,.253,.032,.013,.008,edge,.003)
 G('datumPost')
 box(0,1.832,-.128,.176,3.626,.191,edge,.044)
 box(0,1.822,-.001,.131,3.621,.134,alloy,.017)
 box(0,1.825,.099,.114,3.564,.081,'e9f3fd',.014)
 for j in range(21):box(.042,.102+j*.1735,.151,.133 if j%5==0 else .069,.016,.021,arm,.004)
 for j in [0,3.651]:
  box(0,j,.031,.244,.169,.296,arm,.022)
  wheel(0,j,.189,.559)
 G('cubeTray')
 box(0,0,.028,.536,.531,.081,edge,.041)
 box(0,0,.082,.547,.565,.053,ice,.03)
 box(0,0,.116,.514,.528,.037,alloy,.012)
 for j in [-1,1]:
  for i0 in [-1,1]:cyl(i0*.221,j*.221,.143,.019,.022,ink,n=8)
 G('royalCube')
 box(0,0,0,.552,.552,.552,'fbffff',.089)
 G('dieDivots')
 marks=[[],[4],[0,8],[0,4,8],[0,2,6,8],[0,2,4,6,8],[0,2,3,5,6,8]]
 axes=[None,(0,0,1),(1,0,0),(0,1,0),(0,-1,0),(-1,0,0),(0,0,-1)]
 for f in range(1,7):
  n=Vector(axes[f]);u=n.orthogonal().normalized();v=n.cross(u)
  if f==1 or f==6:u=Vector((1,0,0));v=Vector((0,1,0))
  for j in marks[f]:
   p=(j%3-1)*.14*u+(j//3-1)*.14*v
   tube(p+.272*n,p+.28*n,.049 if f>1 else .071,pearl,.046 if f>1 else .065,n=16)
def delineate():
 G('triangleRail')
 # Zero of the local rail is at the two end pin axes.
 for y,w,h,c in [(-.053,6.514,.22,arm),(-.032,6.574,.186,alloy),(-.027,6.484,.153,teal)]:
  box(0,y,-.019,w,h,.079,c,.021)
 for i0 in range(51):
  x=(i0-25)*.122
  box(x,-.053,.031,.014,.111 if i0%5==0 else .054,.021,ice,.004)
 for s in [-1,1]:
  x=s*3.037
  for z,w,d,h,c in [(-.059,.693,.487,.167,ink),(-.003,.576,.397,.208,edge),(.037,.459,.303,.126,ice)]:
   box(x,-.014,z,w,d,h,c,.051)
  for j in [-1,1]:studs(x+.215*j,-.137,.469)
 G('traveler')
 box(0,0,0,.361,.288,.112,ink,.044)
 box(0,0,.063,.367,.253,.091,alloy,.039)
 box(0,0,.121,.311,.226,.04,edge,.018)
 for i0 in [-1,1]:box(.113*i0,0,.149,.016,.189,.019,ice,.004)
 wheel(0,0,.145,.503,amber)
 G('measureBar')
 box(0,.5,.023,.091,1,.074,alloy,.016)
 box(.038,.5,.064,.013,.977,.019,edge,.005)
 box(-.044,.5,.069,.019,.978,.024,teal,.004)
 for j in range(1,24):
  box(-.009,j/24,.071,.079 if j%4==0 else .034,.005,.018,edge,.001)
 G('axisClamp')
 for z,r,h,c in [(.012,.153,.081,ink),(.068,.152,.066,alloy),(.103,.127,.051,edge),(.131,.119,.037,ice)]:
  cyl(0,0,z,r,h,c,n=24)
 wheel(0,0,.149,.565,brass)
 G('eccentric')
 # Sliding fixture for one of the two focal pins.
 box(0,0,.039,.339,.447,.103,arm,.022)
 box(0,0,.112,.301,.379,.079,alloy,.022)
 cyl(0,0,.184,.144,.181,teal,n=26)
 collar(0,0,.25,.139,edge,.024)
 wheel(0,0,.281,.786)
 G('axisRunner')
 for i in [-1,1]:
  box(0,.088*i,-.011,1,.046,.076,edge,.01)
  box(0,.079*i,.039,1,.024,.026,ice,.008)
 for j in range(49):
  box((j-24)/49,.138,.044,.002,.121 if j%4==0 else .06,.009,arm,.003)
 G('wheelClutch')
 box(0,0,0,.429,.123,.129,arm,.028)
 box(0,0,.052,.405,.089,.127,alloy,.017)
 for s in [-1,1]:wheel(.137*s,0,.118,.417,brass)
 G('logicBead')
 for r,z,h,c in [(.154,.003,.057,'ccddec'),(.151,.047,.077,'ffffff'),(.133,.089,.053,'efefff')]:
  cyl(0,0,z,r,h,c,n=32)
 for j in range(14):
  a=j*tau/14
  box(.142*cos(a),.142*sin(a),.081,.012,.021,.032,'96aec7',.004,a)
 G('vennShelf')
 shell(7.816,4.692,.328,-.124,-.281,arm)
 shell(7.858,4.712,.318,-.078,-.154,alloy)
 shell(7.769,4.653,.311,-.053,-.103,ink,.019)
 shell(7.723,4.604,.256,-.014,-.063,ice,.014)
 for j in [-1,1]:
  box(0,2.181*j,.005,6.858,.063,.034,arm,.015)
  box(0,2.177*j,.014,6.776,.023,.022,alloy,.008)
  for i in [-1,1]:
   studs(i*3.613,2.084*j,.818)
   box(3.887*j,1.548*i,-.093,.106,.639,.154,teal,.049)
 G('radialGuide')
 box(.497,0,0,.999,.136,.083,'ffffff',.026)
 for s in [-1,1]:box(.5,.05*s,.017,.948,.018,.071,'bed2f7',.005)
 for j in range(1,21):
  box(j/21,.007,.052,.006,.071 if j%4==0 else .039,.017,'314f78',.003)
 G('screwLever')
 # Brass travelling nut and an eccentric porcelain pin.
 box(0,0,.033,.244,.257,.094,edge,.036)
 box(0,0,.092,.231,.247,.067,alloy,.022)
 box(0,0,.123,.147,.194,.029,ice,.013)
 wheel(0,0,.148,.609,ocean)
 for j in [-1,1]:
  box(.14*j,0,.021,.049,.138,.103,arm,.017)
  box(.14*j,0,.071,.033,.113,.018,brass,.009)
if __name__=='__main__':
 exportParts()
 publish('数学实验室',names,metadata,'DraftingInstruments.blend','machinery.json','数学教具 · 可拖动读数机构。曲线、向量方向、概率序列均按参数实时驱动。',__file__)

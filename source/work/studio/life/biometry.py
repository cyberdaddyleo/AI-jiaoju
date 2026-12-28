"""Blender, Y up in teaching coordinates. Phenotype pairs, sample tray and
the adjustable mechanical recorder shared by ecology and field measurements.
"""
from pathlib import Path
import sys
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'human'))
from diorama import *
import diorama
diorama.D=out
polar='eaf8ff';edge='617e92';steel='b0ccde';mint='16a38f';ice='d3eeef';frost='eff8f3'
navy='1b3954';sun='fdba42';dark='193246';ceramic='f5fbfc';slate='385a74'
names={};meta={}
def openKit(k,n):
 start(k);names[k]=n;meta[k]={'view':[.11,.154,1],'height':0}
def finishKit():
 meta[A.collection.name]['parts']=list(A.buffers)
 for tag,(v,f,c,n) in A.buffers.items():v[:]=[(x,-z,y) for x,y,z in v]
 bake(isolated=True)
 for i,o in enumerate(A.collection.objects):
  o.location=(((i%4)-1.5)*2.26,0,(.43-i//4)*2.47)
def hull(w,h,r,z,b=0):
 return [((w*.5-r)*u+(r-b)*cos((i+j/9)*pi*.5),(h*.5-r)*v+(r-b)*sin((i+j/9)*pi*.5),z)for i,(u,v)in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))for j in range(10)]
def case(w,h,z,d,r,col):
 b=min(d*.318,r*.36)
 ringmesh([hull(w,h,r,z-d/2,b),hull(w,h,r,z-d/2+b,0),hull(w,h,r,z+d/2-b,0),hull(w,h,r,z+d/2,b)],col)
def shell():
 openKit('fieldMeter','测量 · 机械记录仪')
 G('labSurround')
 # 4.0 by 3.4 window. Face is a replaceable dynamic part, not printed lettering.
 for w,h,z,d,r,c in [(4.231,3.631,-.252,.124,.276,navy),(4.28,3.68,-.144,.189,.262,slate),(4.257,3.657,-.063,.082,.232,'82a8b7'),(4.202,3.602,-.034,.046,.206,polar),(4.155,3.555,-.014,.035,.178,'bdd1d8'),(4.046,3.446,-.006,.023,.14,'325264')]:
  case(w,h,z,d,r,c)
 for sign in [-1,1]:
  for half in [-1,1]:
   x,y=sign*2.011,half*1.731
   cyl(x,y,.005,.047,.019,edge,n=16)
   cyl(x,y,.017,.039,.015,steel,n=18)
   box(x,y,.027,.064,.012,.007,slate,.001,sign*half*.482)
  x=sign*1.411
  for y,c,w,d,t in [(-1.795,edge,.58,.143,.271),(-1.753,'d5e5ed',.511,.101,.187),(-1.899,navy,.703,.11,.466),(-1.947,'152c41',.681,.053,.434)]:
   box(x,y,-.158,w,d,t,c,.029)
  for j in range(4):
   box(sign*2.122,.095*j-.144,-.109,.083,.036,.152,navy,.011)
 for i in range(21):
  x=(i-10)*.077
  box(x,-1.753,.011,.015,.048 if i%5==0 else .029,.012,edge,.004)
 for j in range(3):cyl(-1.743+j*.124,1.756,.007,.03,.023,[mint,'59bad7',sun][j],n=15)
 G('labRider')
 box(0,.002,0,.247,.127,.065,navy,.021)
 box(0,-.021,.042,.184,.088,.031,sun,.014)
 for j in [-1,0,1]:box(j*.047,-.018,.065,.012,.046,.019,'fff2ba',.005)
 for h,f in [(0,1),(.026,1)]:
  v=[(-.087,-.05,.017+h),(.087,-.05,.017+h),(0,-.131,.017+h)]
  geo(v,[(2,1,0)],sun)
 G('slidingTile')
 for w,h,z,d,r,col in [(1.,1.,-.134,.178,.071,'89b9c8'),(.998,.998,-.045,.025,.063,'cee5ed'),(.987,.987,-.017,.048,.058,'ffffff')]:
  case(w,h,z,d,r,col)
 G('tileKnuckle')
 for z,r,h,col in [(0,.169,.062,navy),(.044,.159,.043,steel),(.075,.131,.041,navy),(.106,.104,.048,sun),(.134,.082,.027,'ffe383')]:
  cyl(0,0,z,r,h,col,n=32)
 for j in [-1,0,1]:box(.037*j,0,.153,.013,.077,.013,'fcf6bd',.003)
 G('boardClip')
 box(0,0,-.023,.394,.185,.071,navy,.023)
 box(0,0,.018,.347,.143,.051,steel,.018)
 for j in [-1,1]:
  cyl(.123*j,0,.049,.037,.032,slate,n=12)
  box(.123*j,0,.067,.046,.009,.009,ice,.002,.695)
 finishKit()

def seedform(wrinkled):
 G('foldedPea' if wrinkled else 'roundPea')
 # The hilum is a separate raised rim over a shallow notch.
 def pt(theta,lat):
  x,y,z=cos(theta)*cos(lat),sin(lat),sin(theta)*cos(lat)
  d=.052*exp(-11*(x-.259)**2-8*(y+.078)**2)*max(z,0)
  r=1+.022*sin(6*x+y)*cos(5*y-z)+.017*sin(7*z+3*x)-d
  if wrinkled:
   groove=cos(6.11*x+2.3*y+1.62*sin(3*z))*cos(6.13*y+4*z+x)
   crease=sin(10.62*z+7*x-4*y+2.4*sin(x*7+z))
   r*=.944+.056*groove+.023*crease-.113*(1-groove)**2*.25-.069*exp(-7*crease*crease)*max(.0,-groove)-.061*exp(-11*(z+.455)**2)
  return (x*r*1.023,y*r*.977,z*r)
 rows=[[pt(tau*i/56,(j/30-.5)*pi*.994) for i in range(55,-1,-1)]for j in range(31)]
 ringmesh(rows,'fff9ec',True)
 x,y,z=pt(1.283,-.044)
 ball(x,y,z,.109,.234,.031,'b7813a',23,11,False,-.2)
 ball(x,y,z+.024,.079,.198,.027,'ebc77b',22,11,False,-.202)
 ball(x+.014,y+.039,z+.046,.038,.108,.019,'fff5d1',16,8,False,-.21)
 for j in range(38):
  a,b=R.uniform(0,tau),R.uniform(-1.13,1.13)
  x,y,z=pt(a,b)
  k=R.uniform(.008,.022)
  ball(x,y,z,k,k*.681,k*.498,'f1dea0' if j%2 else 'fffbd3',7,4)
def peas():
 openKit('peaTray','豌豆 · 子叶颜色和种子形态')
 seedform(False);seedform(True)
 G('sampleStand')
 # Ring stand with an open back and rubber rests.
 for r,h,y,col in [(1.022,.078,-.774,navy),(1.013,.024,-.721,steel),(.963,.078,-.677,'abbfd1'),(.902,.043,-.618,ceramic),(.822,.042,-.589,'b8d9cf'),(.774,.038,-.562,'3f716c')]:
  tube((0,y-h/2,0),(0,y+h/2,0),r,col,n=68)
 for i in range(60):
  a=tau*i/60
  p=lambda r,y:(r*cos(a),y,r*sin(a))
  tube(p(.941,-.695),p(.941,-.642),.017 if i%5==0 else .011,dark if i%5 else 'cd9d34',n=7)
 for s in [-1,1]:
  for k in [-1,1]:
   tube((s*.588,-.816,k*.499),(s*.588,-.893,k*.499),.124,navy,n=20)
   tube((s*.517,-.562,k*.277),(s*.517,-.297,k*.277),.062,steel,n=18)
   ball(s*.517,-.297,k*.277,.091,.064,.091,'c2dcc4',12,8)
 G('genotypeDock')
 case(2.131,.551,-.077,.17,.09,navy)
 case(2.084,.503,.011,.059,.067,'b8ced7')
 case(2.011,.458,.052,.037,.05,'fcfff5')
 for s in [-1,1]:
  cyl(s*.894,0,.084,.049,.046,slate,n=16)
  box(s*.894,0,.11,.055,.011,.007,ice,.002,.57)
 finishKit()
if __name__=='__main__':
 shell();peas()
 publish('测量与观察',names,meta,'Biometry.blend','biometry.json','比例尺、数值显示、样本颜色与具体材料由活动页按参数加载。',__file__)

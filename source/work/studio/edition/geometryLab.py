"""Geometric instruments with physical hinges, paper models, sections and projection screens."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measures import *
from chemistry import tinyArrow
azure='107eaa';naval='194663';copper='b86525';green='067c68';orange='d7611e';ink='153751'
steel='9fb7c3';silver='b9d3db';yolk='fec035';periwinkle='8087eb'
def spatial(key,title,grade='高中',view=(.512,.621,1),fit=1.057,group='立体几何',orbit=True):
 o=museum(key,title,grade,group,view,fit,orbit)
 o.info['spatial']=True
 return o
def standard(o,tags,question,formula,a,b,c,why,steps,controls,presets,hint,**rest):
 o.study(tags,question,formula,[a,b,c],why,steps=steps,layers=False,controls=controls,presets=presets,hint=hint,**rest)
 o.export()
def knob(p,axis=Z,k=1,c=brass):
 cyl(p,.136*k,.081*k,c,axis,32,.018*k,kind='gold')
 cyl(p,.103*k,.129*k,naval,axis,32,.016*k,kind='enamel')
 cyl(p,.071*k,.156*k,ivory,axis,28,.024*k,kind='porcelain')
def winch(p,k=1,c=brass):
 ball(p,.141*k,c,22,15,kind='enamel')
 ring(p,.122*k,.024*k,'fff6d2',26,6,kind='gold')
def angleBadge(at,a,b,w=.258,c=ink,d=.016):
 p=V(at);u=V(a).normalized()*w;v=V(b).normalized()*w
 pipe([p+u,p+u+v,p+v],d,c,8,kind='enamel')
def nicePlate(z=-.127,w=4.78,d=3.28,c='c8e0e7'):
 plate((0,0,z-.211),w,d,.214,naval)
 box((0,0,z+.011),(w-.117,d-.117,.044),c,.019,kind='porcelain')
def sheetTicks(z,x1,x2,y1,y2,step=.254,c='548498'):
 for x in fr(x1,x2,round((x2-x1)/step)):
  bar((x,y1,z),(x,y2,z),.0047,c,5,'print')
 for y in fr(y1,y2,round((y2-y1)/step)):
  bar((x1,y,z),(x2,y,z),.0047,c,5,'print')

def cylinderRoute():
 o=spatial('cylinderRoute','圆柱上的最短路线 · 剪开验证','初中',(.235,.422,1),1.025)
 H=3.209;D=H*3/4/pi
 def p(t,z,r=D):return V((r*sin(t),-r*cos(t),z))
 part('侧面','圆柱高 8 cm，底面周长 12 cm。沿背面接缝剪开，曲面变成宽 12 cm、高 8 cm 的长方形。',p(-1.011,.721),(0,0,0),azure,'ice')
 grid(127,14,lambda u,v:p((u-.5)*tau*.9998,H*(v-.5)),lambda u,v:mix('88d8f3','0c82a7',abs(v-.5)*1.87),False)
 for i in [-1,1]:
  pipe([p(t,i*H/2)for t in fr(-pi+.021,pi-.021,138)],.033,naval,11,kind='enamel')
  bar(p(i*(pi-.05),-H/2),p(i*(pi-.05),H/2),.022,copper,9,'gold')
 for j in range(-5,6):
  v=j*pi/6;bar(p(v,-H/2),p(v,H/2),.004,'4e91aa',5,'print')
 for j in range(-3,4):pipe([p(t,j*H/8)for t in fr(-pi+.018,pi-.018,112)],.004,'277797',6,kind='print')
 for t in fr(-pi+.023,pi-.023,48):
  for s in [-1,1]:bar(p(t,s*H/2),p(t,s*(H/2-.088)),.008,brass,6,'gold')
 part('下端 A','起点固定在下底边缘。角度改变时，两端绕轴线相对张开，所对应的短弧也随之改变。',p(-pi/2,-H/2),(0,0,0),green,'enamel')
 winch(p(-pi/2,-H/2),.932,jade)
 part('上端 B','终点在上底边缘，垂直高度差始终等于圆柱高。当两点相隔半圈时，沿两个相反方向绕行的最短长度相等。',p(pi/2,H/2),(0,0,0),orange,'enamel')
 winch(p(pi/2,H/2),.932,peach)
 part('最短路线','沿面绕行的橙色路径展开后恰好为对角线。终点在相邻重复展开图上还有别的位置，取较短的圆弧对应的那一条。',p(.12,.122),(0,0,0),orange,'enamel')
 pipe([p(t*pi,t*H,D+.026)for t in fr(-.5,.5,100)],.041,'f56516',15,kind='enamel')
 pipe([p(t*pi,t*H,D+.061)for t in fr(-.5,.5,100)],.009,'ffe8b9',7,kind='porcelain')
 part('底面短弧','底面弧长对应展开图中直角三角形的一条直角边。相隔 180° 时，弧长为 6 cm。',p(-.385,-H/2),(0,0,0),green,'resin',minor=True)
 pipe([p(t*pi,-H/2,D+.051)for t in fr(-.5,.5,85)],.037,jade,11)
 part('高度差','蓝色线段与轴线平行，长度始终为 8 cm。展开后它与绿色短弧形成的线段互相垂直。',p(pi/2,.39),(0,0,0),naval,'enamel',minor=True)
 dash(p(pi/2,-H/2,D+.039),p(pi/2,H/2,D+.039),14,.023,'165995')
 angleBadge(p(pi/2,-H/2,D+.038),-Y,Z,.148,naval,.014)
 part('行进点','拖动行进点观察线段在圆柱侧面和长方形上的对应位置。曲面展开时，沿面距离保持不变。',p(0,0,D+.047),(0,0,0),plum,'gold',minor=True)
 ball(p(0,0,D+.047),.117,brass,22,14,kind='gold')
 ring(p(0,0,D+.047),.114,.017,ivory,23,7,kind='resin')
 standard(o,'圆柱侧面最短路径 蚂蚁爬圆柱 勾股定理 展开图 弧长','圆柱高 8 cm、底面周长 12 cm，两端相隔半圈且分别在两底边缘，沿侧面的最短路程是多少？','弧长 s = 12 × θ / 360°，沿侧面最短路程 d = √(8² + s²)。','10 cm','14 cm','8 cm','半圈对应展开图中的水平距离为 6 cm，另一条直角边为 8 cm。由勾股定理，最短路程为 10 cm。',
 ['拖动上下端点，改变两端的圆周角度差。','左右拖动侧面，将圆柱展开。','对照直角边和斜边，播放行进点。'],[slider('unrollP','侧面展开',0,100,21,1,'%'),slider('arcP','方位角差',45,180,180,5,'°'),slider('walkP','行进位置',0,100,39,1,'%')],[['半圈展开',dict(unrollP=100,part=3)],['四分之一圈',dict(arcP=90,unrollP=100,part=4)],['回到圆柱',dict(unrollP=0)]],'左右拖侧面展开 · 拖动端点改角度 · 拖动行进点',first=3)

def coneSheet():
 o=spatial('coneSheet','圆锥表面积 · 弧线怎样合拢','高中',(.136,.398,1),1.017)
 L=3.18;s=.4;q=sqrt(1-s*s);z=1.884;R=L*s
 def p(u,d=L):return V((s*sin(u)*d,-s*cos(u)*d,z-d*q))
 part('侧面扇形','沿母线剪开圆锥侧面得到扇形，展开时母线长度不变。扇形半径为 5 cm，圆心角为 144°。',p(-.897,1.958),(0,0,0),'106488','ice')
 grid(121,27,lambda u,v:p((2*u-1)*(pi-.004),v*(L-.038)+.038),lambda u,v:mix('0d73a7','41c4cc',.629*u+.277*v),False)
 for n in range(1,5):pipe([p(t,n*L/5) for t in fr(-pi+.022,pi-.022,94)],.005,'85d8e2',6,kind='resin')
 for n in range(-11,12):bar(p(n*pi/12,.172),p(n*pi/12),.006,'5bb1c9',6,'print')
 part('底面圆盘','底面半径 r = 2 cm，底面面积是 πr²。展开时圆盘绕前方切线向下翻，圆周与扇形的弧长相同。',V((.613,-.421,z-L*q-.038)),(0,0,0),'ac4a16','enamel')
 center=V((0,0,z-L*q))
 cyl(center-Z*.036,R,.067,peach,n=81,b=.026,kind='resin')
 for h in [-.072,.002]:
  ring(center+Z*h,R-.093,.012,ivory,70,7,kind='print')
  bar(center+Z*h,center+X*(R-.011)+Z*h,.021,'833420',9,'wood')
  knob(center+Z*h,Z,.53)
 for j in range(36):
  a=tau*j/36
  v=V((cos(a),sin(a),0))
  for h in [-.076,.002]:bar(center+Z*h+v*(R-.146),center+Z*h+v*(R-.092),.011,ivory,6,'print')
 part('剪开母线','母线长 l = 5 cm。看背后两条深蓝色包边分开后成为扇形的两条半径。',p(2.99,2.316),(0,0,0),ink,'enamel')
 for s0 in [-1,1]:
  t=s0*(pi-.05)
  bar(p(t,.122),p(t),.028,naval,12,'enamel')
  for j in range(1,10):
   q0=p(t,L*j/10);l=p(t)-p(t,.01)
   cyl(q0,.038,.051,brass,l,15,.006,kind='gold')
 part('扇形弧长','侧面展开后的弧长仍等于底面周长 4π cm。侧面积等于弧长乘母线长的一半。',p(.68),(0,0,0),orange,'gold',minor=True)
 pipe([p(t) for t in fr(-pi+.045,pi-.045,126)],.046,lemon,14,kind='gold')
 for j in range(-15,16):
  t=j*.194
  bar(p(t),p(t,L-.136),.013,ivory,8,'enamel')
 part('锥顶','这个点是扇形圆心。转动和展开的过程中，圆心到弧线上任一点的距离都等于母线的长度。',(0,0,z),(0,0,0),green,'enamel',minor=True)
 winch((0,0,z),.793,jade)
 standard(o,'旋转体表面积 圆锥侧面展开 扇形 母线长 圆心角','圆锥底面半径 2 cm，母线长 5 cm，含底面的表面积是多少？','S侧 = πrl，S底 = πr²，S表 = πr(l + r)。','14π cm²','10π cm²','20π cm²','弧长为 4π cm，半径为 5 cm，所以侧面积为 10π cm²。再加底面积 4π cm² 得 14π cm²。',
 ['点选底面，观察半径与母线。','打开侧面，对照两条包边。','展开到底，将扇形弧长和底面周长对比。'],[slider('cutCone','剪开展平',0,100,33,1,'%'),menu('showFoot','底面圆盘',['隐藏','显示'],1)],[['圆锥',dict(cutCone=0,part=2)],['侧面展开',dict(cutCone=100,showFoot=0)],['完整展开图',dict(cutCone=100,part=1)]],'左右拖动母线展开 · 点击底面翻转 · 双击观察',first=0)


def projectionBox():
 o=spatial('projectionBox','三视图 · 搭一搭再投影','初中',(-.791,.813,1),1.023)
 def panel(p,dx,dy,nx,ny,c):
  o0=V(p);u=V(dx);v=V(dy);w=u.cross(v)
  mat=M((u,v,w)).transposed();a=nx*.728;b=ny*.728
  def pos(x,y,z):return o0+u*x+v*y+w*z
  box(pos(0,0,-.102),(a+.239,b+.239,.184),naval,.071,mat,kind='enamel',rounds=3)
  box(pos(0,0,-.047),(a+.166,b+.166,.119),brass,.038,mat,kind='gold')
  box(pos(0,0,-.031),(a+.093,b+.097,.128),'c7dce1',.031,mat,kind='porcelain')
  for i in [-1,1]:
   for j in [-1,1]:screw(pos(i*(.5*a+.04),j*(.5*b+.04),.031),.659,w,'steel')
  for i in range(nx):
   for j in range(ny):
    x=(i-(nx-1)/2)*.728;y=(j-(ny-1)/2)*.728
    box(pos(x,y,.031),(.719,.72,.017),'e7f1f1',.008,mat,kind='print',rounds=1)
    if not c:continue
    o.variant=i+nx*j
    box(pos(x,y,.047),(.664,.664,.034),c,.016,mat,kind='wax')
    for r,s in [(.607,.561),(.573,.527)]:
     bar(pos(x-r*.5,y+s*.5,.068),pos(x+r*.5,y+s*.5,.068),.007,ivory,6,'resin')
    o.variant=None
 part('主视图','沿正前方向后看，同一左右位置只显示最高一列的轮廓。蓝色投影按左、中、右三列排列。',(0,1.213,2.182),(0,0,0),azure,'enamel')
 panel((0,1.312,1.616),X,Z,3,4,'2f86c5')
 part('左视图','从左向右看，在右侧投影板上比较各个前后位置的最大高度。转动模型到正左方，检查遮挡前后的结果。',(1.236,.41,1.316),(0,0,0),orange,'enamel')
 panel((1.312,0,1.616),-Y,Z,3,4,'ec802a')
 part('俯视图','从上往下看，绿色方格表示该位置至少有一块积木。隐藏积木后直接看底板，试着判断仅凭俯视图能否算出总数。',(-.885,-.897,.049),(0,0,0),green,'enamel')
 panel((0,0,-.048),X,Y,3,3,None)
 for d in range(2):
  ax=X if not d else Y;p0=V((0,1.289,.103))if not d else V((1.289,0,.103))
  for v in fr(-1.026,1.026,8):
   cyl(p0+v*ax,.085,.241,brass,ax,19,.013,kind='gold')
  bar(p0-ax*1.201,p0+ax*1.201,.064,naval,13,'steel')
  for u in [-1,1]:knob(p0+ax*1.212,ax,.785,ink)
 for t in itertools.product([-.983,.983],repeat=2):
  cyl((t[0],t[1],-.281),.142,.138,ink,n=16,kind='rubber')
 fields=[]
 A=[1,2,0,2,3,1,1,4,2]
 make=lambda v:{'pile'+str(j):k for j,k in enumerate(v)}
 for i in range(9):
  a=i%3;b=i//3;x=(a-1)*.728;y=(b-1)*.728
  name=['前排','中排','后排'][b]+['左列','中列','右列'][a]
  part(name,'选中一格后上下拖动，或者按增减按钮，改变这一格的积木数量。观察正面和侧面的投影是否一定随之改变。',(x,y,.531),(0,0,0),naval,'enamel',minor=True)
  fields.append(dict(slider('pile'+str(i),name,0,4,A[i],1,'块'),hidden=True))
  box((x,y,.016),(.702,.703,.054),'f4f9f5',.022,kind='porcelain')
  box((x,y,.046),(.663,.668,.013),'1a9c7c',.006,kind='print')
  for j,c in enumerate(['2196bc','33bbae','f6ab28','e96939']):
   o.variant=j
   v=.409+.714*j
   box((x,y,v),(.704,.704,.704),c,.052,kind='enamel',rounds=4)
   ring((x,y,v+.355),.169,.009,tint(c,.777),27,5,kind='wax')
   cyl((x,y,v+.351),.149,.019,tint(c,1.107),n=26,b=.009,kind='wax')
  o.variant=None
 standard(o,'正投影 三视图 搭积木 小正方体 俯视图 主视图 左视图','只告诉你哪几格在俯视图中被占用，能否确定所有积木的总块数？','俯视看占位，主视看各列最高处，左视看各排最高处。','一般不能，同一格能叠不同高度','一定能，数俯视图方格就行','一定能，将三张图相加即可','同一格叠 1 块或 4 块，俯视图中都只看到 1 格。调整未超过同行、同列最高点的积木时，甚至三幅投影也可能全部相同。',
 ['拖动积木，改变同一位置的堆叠数量。','隐藏积木，展开两面投影板，核对三个方向的图形。','比较“相同投影甲”和“相同投影乙”，解释方块数量差异。'],[slider('fanOut','展开投影板',0,90,18,1,'°'),menu('maskPile','积木',['显示','隐藏'])]+fields,[['相同投影甲',dict(part=7,**make([1,3,1,3,1,1,1,1,2]))],['相同投影乙',dict(part=7,**make([1,3,1,3,3,1,1,1,2]))],['投影展开',dict(part=0,maskPile=1,fanOut=90)],['从零搭建',dict(part=7,**make([0]*9))]],'上下拖叠块 · 点空格选列 · 隐藏积木看投影',first=0)


def laser(p,q,c='ef551e',r=.041):
 link(p,q,r,c,'gold','enamel')
 d=(V(q)-V(p)).normalized()
 for i in [0,1]:
  v=V([p,q][i])
  cyl(v,r*2.18,r*4.21,naval,d,22,r*.368,kind='enamel')
  cyl(v,r*1.907,r*4.958,brass,d,22,r*.31,kind='gold')
  cyl(v,r*1.491,r*5.497,c,d,22,r*.297,kind='resin')
def beamPlane():
 o=spatial('beamPlane','直线与平面 · 寻找公共点','高中',(.438,.568,1),1.024)
 part('参照平面','透明板表示向四周无限延伸的平面。板的边缘只是观察范围，不能靠线段是否碰到有限的边框来判断相交。',(-1.697,-1.074,.027),(0,0,0),azure,'ice')
 box((0,0,0),(5.018,3.247,.041),'2bafd2',.019,kind='ice',rounds=3)
 sheetTicks(.024,-2.244,2.244,-1.253,1.253,.249,'3d8da8')
 for y in [-1.608,1.608]:
  box((0,y,.0),(5.161,.098,.083),naval,.027,kind='enamel')
  for j in range(41):
   x=(j-20)*.12
   bar((x,y,.048),(x,y-copysign(.107 if j%5==0 else .051,y),.048),.009,brass,6,'gold')
 for x in [-2.493,2.493]:
  box((x,0,.0),(.081,3.217,.084),naval,.027,kind='enamel')
  for y in [-1.598,1.598]:
   knob((x,y,0),Z,.984,brass)
   cyl((x,y,-.64),.036,1.17,steel,n=14,kind='steel')
   cyl((x,y,-1.252),.143,.162,naval,n=24,kind='enamel')
 part('实验直线','橙杆表示一条直线。上下拖杆改变倾角，角度为零时，再改变夹头高度，比较平行与包含。',(1.672,0,0),(0,0,0),orange,'enamel')
 laser((-2.83,0,0),(2.83,0,0),'ed5817',.056)
 for j in range(-12,13):
  cyl((j*.193,0,0),.061,.016,ivory,X,12,.005,kind='print')
 part('交点','亮球位于直线和平面的公共点。倾角过小、夹头抬高时，交点可能落到观察窗外，直线和平面依然相交。',(0,0,.016),(0,0,0),green,'resin')
 ball((0,0,.0),.133,jade,25,14,kind='porcelain')
 for i,c in [(.189,'04665d'),(.283,'14937d')]:ring((0,0,.045),i,.015,c,40,7,kind='enamel')
 part('升降夹头','夹头控制直线中心距平面的有向高度。负值在平面下方，零表示夹头的转动轴落在平面内。',(0,-.139,.0),(0,0,0),'905d2a','gold',minor=True)
 cyl((0,.695,0),.055,1.587,brass,Y,22,.011,kind='gold')
 knob((0,-.111,.0),Y,1.254)
 box((0,1.399,0),(.392,.277,.261),steel,.058,kind='steel')
 cyl((0,1.249,0),.102,.211,naval,Y,26,.013,kind='enamel')
 part('升降导轨','导轨方向垂直于参照平面，黄线表示平面所在的零刻度。',(0,1.421,1.114),(0,0,0),ink,'enamel',minor=True)
 for s in [-1,1]:
  x=.122*s
  cyl((x,1.472,.016),.039,2.284,steel,n=19,kind='steel')
  for a in [-1,1]:box((0,1.459,1.23*a),(.504,.342,.172),naval,.061,kind='enamel')
 box((.284,1.506,0),(.194,.051,2.431),naval,.026,kind='enamel')
 for j in range(-11,12):
  box((.274,1.47,j*.096),(.139 if j%5==0 else .079,.042,.018),ivory if j else brass,.005,kind='print')
 standard(o,'直线和平面的位置关系 空间几何 平行 包含 线面相交','实验直线保持与参照平面方向平行，夹头高度为零。这时公共点有几个？','直线在平面内有无数个公共点，平行时有 0 个，相交时有 1 个。','无数个','0 个','只有 1 个','倾角为 0 且直线上有一点在平面内，整条直线落在平面内。上下移动夹头后，直线与平面平行。',
 ['将夹头移到正值，倾角设为 0°。','将夹头降到零，再给直线一个非零倾角。','减小倾角，观察交点移出板面后的位置关系。'],[slider('riseP','夹头高度',-1,1,.48,.04,''),slider('tiltP','有向倾角',-58,58,31,1,'°')],[['平行',dict(tiltP=0,riseP=.72,part=1)],['平面内',dict(tiltP=0,riseP=0,part=3)],['交于一点',dict(tiltP=29,riseP=-.48,part=2)],['交点在窗外',dict(tiltP=6,riseP=.88,part=1)]],'拖动橙杆改倾角 · 拖夹头调高度 · 转动看交点',first=1)
def footVector():
 o=spatial('footVector','点到平面距离 · 法向投影','高中',(-.541,.475,1),1.038,group='空间向量')
 def loc(x,y):return V((x,y,.75*x))
 unitN=V((-.6,0,.8))
 part('斜面 α','平面方程为 4z − 3x = 0，坐标原点 O 在平面内。斜面上的两个方向与单位法向量都垂直。',loc(.983,1.204),(0,0,0),azure,'ice')
 w=1.941
 box((0,0,0),(2.5*w,3.246,.043),'4ebaca',.016,rot(y=-atan(.75)),kind='ice')
 edge_loop([loc(x,y)for x,y in [(w,1.623),(-w,1.623),(-w,-1.623),(w,-1.623)]],.036,naval,'gold')
 for s in [-1,1]:
  for t in [-1,1]:knob(loc(w*s,t*1.622),unitN,.832)
 for j in range(-5,6):
  v=j*.259
  bar(loc(v*1.211,-1.613),loc(v*1.211,1.613),.006,'518ba5',6,'print')
  bar(loc(-w,v),loc(w,v),.007,'518ba5',5,'print')
 part('原点 O','从 O 向空间点 P 作向量。把它沿单位法向量投影，再取绝对值，就能得到点到平面的距离。',(0,0,.027),(0,0,0),ink,'enamel',minor=True)
 winch((0,0,0),.746,naval)
 part('空间点 P','上下或左右拖动 P。为便于对照，纵深坐标 y 固定为 −1。P 落在斜面上时，距离为零。',(-.564,-.572,1.721),(0,0,0),orange,'enamel')
 ball((0,0,0),.146,peach,24,14,kind='resin')
 ring((0,0,0),.149,.019,ivory,27,7,Y,'porcelain')
 part('垂足 H','H 在平面上，PH 与平面垂直。PH 的长度就是从 P 到这个平面的最短距离。',(.454,-.572,.34),(0,0,0),green,'enamel')
 knob((0,0,0),unitN,.86)
 angleBadge(unitN*.014,unitN,(.8,0,.6),.178,naval,.014)
 part('垂线段 PH','线段沿平面的法线方向。用单位法向量与 OP 向量作点积，符号表示 P 位于平面的哪一侧。',(.452,0,0),(0,0,0),orange,'enamel')
 dash((0,0,0),(1,0,0),12,.031,'e45914')
 part('单位法向量','取 n = (−3/5, 0, 4/5)。它的长度为 1，方向垂直于斜面 α。',unitN*.446,(0,0,0),'057b6a','enamel',minor=True)
 tinyArrow(V((0,0,0)),unitN*.572,.046,jade,'resin')
 part('向量 OP','蓝色箭头连接原点 O 与空间点 P。投影长度的绝对值与所选的平面内起点无关。',(.529,0,0),(0,0,0),naval,'enamel',minor=True)
 tinyArrow(V((0,0,0)),X,.027,denim,'enamel')
 part('平面内的分量','从 O 到 H 的线段在平面内。移动 P 后，OH 和 PH 的向量和仍然是 OP。',(.593,0,0),(0,0,0),azure,'enamel',minor=True)
 bar((0,0,0),(1,0,0),.023,jade,10,'enamel')
 standard(o,'点面距离 空间向量 正射影 点积 平面方程 法向量','若 P 的坐标为 (0, −1, 3)，它到平面 4z − 3x = 0 的距离是多少？','d = |−3x + 4z| / 5。单位法向量为 (−3/5, 0, 4/5)。','2.4','3','12','把 (0, −1, 3) 代入，距离为 |0 + 12| ÷ 5 = 2.4。',
 ['找到法向量和垂足。','上下或左右拖动橙色点，观察垂距。','将坐标改为 x = 2、z = 1.5，判断距离。'],[slider('coordVX','横坐标 x',-2.5,2.5,-1,.1),slider('coordVZ','竖坐标 z',-2.5,3,3,.1)],[['正侧',dict(coordVX=0,coordVZ=3)],['落在面上',dict(coordVX=2,coordVZ=1.5,part=2)],['另一侧',dict(coordVX=.5,coordVZ=-2.2,part=4)]],'在平面上方拖动 P · 点选法向量 · 双击单独观察',first=2)


def archScale(o,r,base,fromT,toT,c=naval,wide=1):
 p=V(base)
 def edge(t,r):return p+V((cos(t)*r,0,sin(t)*r))
 n=max(76,round(121*(toT-fromT)))
 for s in [1,-1]:
  grid(n,2,lambda u,v:edge(lerp(fromT,toT,u),r+(.15*v-.041)*wide)-Y*s*.049,c,False,s==1,kind='enamel')
 for d,k in [(-.041,brass),(.107,steel)]:
  grid(n,3,lambda u,v:edge(lerp(fromT,toT,u),r+d*wide)+Y*(v-.5)*.098,k,False,kind='gold')
  pipe([edge(t,r+d*wide)-Y*.051 for t in fr(fromT,toT,n)],.009,brass,5,kind='gold')
 for i,t in enumerate(fr(fromT,toT,round(degrees(toT-fromT)/2))):
  z=.111 if i%5==0 else .054
  bar(edge(t,r+.098*wide)-Y*.057,edge(t,r+(.098-z)*wide)-Y*.057,.012 if i%5==0 else .006,ivory,5,'print')
def projectionAngle():
 o=spatial('projectionAngle','线面角 · 正射影量角器','高中',(.394,.458,1),1.048)
 O=V((-1.718,0,0));L=3.306
 part('底面 α','蓝色底板表示平面。橙色斜线与它的正射影所成锐角，就是斜线与平面所成的角。',(-.943,-.986,-.039),(0,0,0),naval,'enamel',minor=True)
 nicePlate(-.071,4.59,2.461,'cbe4ec')
 sheetTicks(-.032,-1.853,1.853,-.961,.961,.298,'91b6c6')
 for j in range(31):
  x=-1.716+.11*j
  bar((x,-.552,-.029),(x,-.713-.141*(j%5==0),-.029),.011,naval,6,'print')
 part('量角刻度','刻度弧在测角平面内，从底板起算。30° 时，高度是斜线段长度的一半。',O+X*2.019+Y*.078+Z*2.658,(0,0,0),'945317','gold',minor=True)
 archScale(o,L,O+Y*.154,0,pi/2,naval,1.256)
 for i in range(1,9):
  phi=i*pi/18;u=cos(phi)*X+sin(phi)*Z
  dash(O+Y*.163+u*(L-.513),O+Y*.163+u*(L-.298),3,.008,steel)
  loc=O+Y*.148+u*(L-.153)
  disk(loc,.153,.057,'eaf3f0','porcelain')
  ring(loc,.154,.012,brass,22,6,FR,'gold')
  numeral(loc+FR*.034,str(i*10),.129,naval)
 for v in [X,Z]:knob(O+L*v+Y*.152,Y,.863)
 part('斜线段','拖动金色端点改变线面角。橙色杆的长度固定不变。竖直时线面角为 90°，正射影退化为一个点。',O+X*2.136,(0,0,0),orange,'resin')
 link(O,O+X*L,.066,peach)
 winch(O+X*L,1.13,brass)
 for j in range(11):cyl(O+X*(.315+.259*j),.068,.013,'fff4d3',X,14,.005,kind='print')
 knob(O,Y,1.339)
 part('正射影','从斜线段上端向底面作垂线，连接垂足与斜线的底端。蓝色投影长等于斜线段长乘线面角的余弦。',O+X*1.695,(0,0,0),azure,'enamel')
 bar(O,O+X*L,.055,denim,17,'enamel')
 part('垂直高度','绿色虚线段始终垂直底面。高度与斜线段长之比是线面角的正弦。',O+Z*1.707,(0,0,0),green,'enamel')
 dash(O,O+Z*L,15,.029,jade)
 part('垂足','垂足在平面内。蓝色正射影与垂线段相互垂直。向左或向右拖动垂足，改变投影的长度。',O,(0,0,0),green,'enamel',minor=True)
 knob(O,Y,.776)
 angleBadge(O+FR*.031,-X,Z,.179,green,.018)
 part('线面角','黄色扇形表示线面角。这里斜线和它的正射影在同一个竖直平面内。',O+X*.526+Z*.349,(0,0,0),'9e580b','resin')
 grid(61,6,lambda u,v:O+FR*.066+(.196+.669*v)*(X*cos(pi*u/2)+Z*sin(pi*u/2)),lambda u,v:mix('ffdd53','ffaa1a',u),False,kind='wax')
 pipe([O+FR*.069+.865*(X*cos(t)+Z*sin(t))for t in fr(0,pi/2,54)],.017,'cf5a0d',8,kind='enamel')
 standard(o,'空间向量 斜线与平面所成角 正射影 直角三角形 垂线段','线段长 10 cm，线面角 30°，端点到平面的高度是多少？','投影长 = L cos θ，高度 = L sin θ。','5 cm','5√3 cm','10 cm','30° 的正弦是 1/2，所以高度等于 10 × 1/2 = 5 cm。',
 ['拖动橙杆，观察投影与垂直高度。','旋转到刻度盘正面，读出角度。','把斜杆竖起，说明正射影退化成什么。'],[slider('inclineV','线面角',0,90,41,1,'°')],[['30°',dict(inclineV=30)],['等腰直角',dict(inclineV=45,part=4)],['垂直底面',dict(inclineV=90,part=2)]],'拖动斜杆或垂足改变角度 · 点击刻度演示',first=2)
def normalCompass():
 o=spatial('normalCompass','线面垂直 · 两条直线够吗','高中',(.681,.722,1),1.072)
 part('实验圆台','一个圆盘表示平面 α 的一部分。蓝杆和绿杆都在该平面内，橙杆穿过圆心。',(-1.686,-1.019,-.094),(0,0,0),naval,'porcelain',minor=True)
 for z,r,h,c,k in [(-.429,2.286,.174,naval,'enamel'),(-.321,2.256,.067,brass,'gold'),(-.231,2.178,.179,ink,'enamel'),(-.108,2.114,.129,'c8e4e9','porcelain')]:
  cyl((0,0,z),r,h,c,n=113,b=.029,kind=k)
 for j in range(72):
  v=V((cos(j*pi/36),sin(j*pi/36),0))
  bar(2.082*v-Z*.037,(1.938 if j%3==0 else 2.022)*v-Z*.037,.009,ink,7,'print')
 for r in [.43,.868,1.311,1.791,2.097]:
  ring((0,0,-.043),r,.008,'799da7',72,7,kind='print')
 for j in range(6):
  t=j*tau/6+.147
  cyl((1.836*cos(t),1.836*sin(t),-.588),.149,.176,ink,n=23,kind='rubber')
 part('面内直线 a','蓝杆方向固定。橙杆在与蓝杆垂直的竖直平面内摆动，所以它倾斜时也可以和蓝杆垂直。',(-1.356,.0,.0),(0,0,0),denim,'enamel')
 laser((-1.852,0,0),(1.852,0,0),denim,.051)
 part('面内直线 b','切换绿杆的位置。只有与前一条直线相交时，这两条面内直线才能共同用于垂直判定。',(0,-1.228,0),(0,0,0),green,'enamel')
 laser((0,-1.687,0),(0,1.687,0),jade,.054)
 part('检验杆','橙杆竖直时与圆台垂直。拖动橙杆使其倾斜，看它能否继续与两条平行的直线所成的角都为 90°。',(0,0,1.961),(0,0,0),orange,'enamel')
 laser((0,0,0),(0,0,2.607),peach,.064)
 winch((0,0,2.609),1.036,brass)
 cyl((0,0,.157),.083,.273,brass,n=22,kind='gold')
 angleBadge((0,0,0),X,Z,.294,naval,.024)
 part('第二直角','当蓝杆、绿杆在圆心相交，并且检验杆竖直时，标出它与绿杆的直角。',(0,-.345,.338),(0,0,0),green,'enamel',minor=True)
 angleBadge((0,0,0),-Y,Z,.346,jade,.026)
 part('中轴','以蓝杆为转轴调节倾角。将绿杆平行移开后，再改变橙杆角度，可以找出原判定中相交条件的必要性。',(0,0,0),(0,0,0),ink,'gold',minor=True)
 knob((0,0,.0),X,1.483)
 standard(o,'直线与平面垂直 判定 反例 两条相交直线 异面直线的夹角','如果一条直线与同一平面内的两条平行直线所成的角都是直角，就能判断它垂直这个平面吗？','若一条直线和一个平面内的两条相交直线都垂直，则它与这个平面垂直。','不能，两个方向实际相同','能，任意两条直线即可','能，只要橙杆足够长','两条平行线的方向相同。把绿杆放到平行位置再倾斜橙杆，就得到一个具体反例。',
 ['点绿杆，让两杆互相平行。','拖动橙杆，使其偏离竖直方向。','将绿杆恢复相交位置，对比它和橙杆的夹角。'],[menu('pairN','面内两线',['相交','平行']),slider('offN','偏离竖直',-54,54,0,1,'°')],[['满足判定',dict(pairN=0,offN=0)],['只垂直一条',dict(pairN=0,offN=37)],['平行线反例',dict(pairN=1,offN=38)]],'点绿杆切换平行或相交 · 拖动橙杆使其倾斜',first=3)



def dihedralDial():
 o=spatial('dihedralDial','二面角 · 铰链与平面角','高中',(1.16,.792,1),1.038)
 h=1.796;d=2.493
 def wing(c,edge,trim):
  box((0,-d*.5,0),(h*2,d-.031,.057),c,.024,kind='ice')
  for s in [-1,1]:
   box((s*h,-d*.5,0),(.114,d,.121),edge,.034,kind='enamel',rounds=4)
   bar((s*(h-.107),-.116,.045),(s*(h-.107),-d+.081,.045),.013,trim,6,'gold')
   for j in range(19):
    y=-.237-j*.104
    box((s*h,y,.066),(.094 if not j%3 else .049,.012,.011),ivory,.004,kind='print')
  box((0,-d,0),(h*2+.101,.115,.128),edge,.048,kind='enamel')
  for i in range(11):
   x=-1.566+i*.313
   bar((x,-.143,.032),(x,-d+.083,.032),.006,c,6,'print')
   if i%2:bar((h-.066,-i*.21,.032),(-h+.066,-i*.21,.032),.006,c,6,'print')
  for i in [-1,1]:
   screw((i*h,-d+.134,.067),1,Z,'gold')
   screw((i*h,-d+.134,-.067),1,-Z,'gold')
 part('固定半平面','蓝色板从公共棱出发，表示一个固定的半平面。沿板面内的蓝杆可以找到垂直于棱的方向。',(-1.132,-1.641,.031),(0,0,0),azure,'enamel')
 wing('58bad5',naval,brass)
 part('活动半平面','沿公共棱开合橙色板。两面在公共棱同一点作出的两条面内垂线，构成二面角的平面角。',(1.122,-1.577,.014),(0,0,0),orange,'enamel')
 wing('fdad3b',orange,'d3b269')
 part('公共棱','两块板沿此直线铰接，在棱上可以任取一点测量。拖动棱上的圆形滑块，检查角度是否改变。',(-1.409,0,0),(0,0,0),'976415','steel')
 cyl((0,0,0),.091,3.971,steel,X,36,.021,kind='steel')
 for j in range(15):
  x=(j-7)*.222
  cyl((x,0,0),.122,.211,brass if j%2 else ink,X,24,.016,kind='gold'if j%2 else'enamel')
  ring((x,0,0),.124,.009,ivory,32,7,X,'gold')
 for i in [-1,1]:knob((i*1.931,0,0),X,1.651)
 part('棱上取点','沿棱移动这个测角装置，观察两根短杆如何在各自板面内保持垂直于棱。',(0,0,0),(0,0,0),green,'enamel',minor=True)
 cyl((0,0,0),.181,.244,green,X,32,.03,kind='enamel')
 for s in [-1,1]:ring((.104*s,0,0),.165,.017,'fee8a7',30,7,X,'gold')
 part('固定垂线','平面角的一条边，在蓝板内与棱垂直。',(0,-1.31,.043),(0,0,0),denim,'enamel',minor=True)
 link((0,0,.05),(0,-2.27,.05),.042,denim)
 angleBadge((0,0,.062),X,-Y,.377,ink,.022)
 winch((0,-2.262,.061),.661,'1060ac')
 part('活动垂线','平面角的另一条边，随橙板转动，始终位于橙板内且垂直于棱。',(0,-1.29,-.05),(0,0,0),orange,'enamel',minor=True)
 link((0,0,-.05),(0,-2.27,-.05),.042,'e64b13')
 angleBadge((0,0,-.062),X,-Y,.377,copper,.022)
 winch((0,-2.259,-.053),.661,'df4919')
 part('平面角','弧形扇区始终在垂直于公共棱的截面上。同一组相交平面构成的相邻二面角互为补角。',(.021,-.618,.619),(0,0,0),green,'resin')
 grid(74,11,lambda u,v:(.012,-(.201+.822*v)*cos(pi*u),(.201+.822*v)*sin(pi*u)),lambda u,v:mix('44cebb','08a47d',v),False,kind='resin')
 pipe([(.017,-1.026*cos(t),1.026*sin(t))for t in fr(0,pi,97)],.024,green,8,kind='enamel')
 for j in range(19):
  t=pi*j/18
  bar((.023,-.937*cos(t),.937*sin(t)),(.023,-1.024*cos(t),1.024*sin(t)),.012,ivory,5,'print')
 standard(o,'二面角的平面角 垂直于棱 补角 折叠','二面角的平面角是 65°，与它相邻并组成平角的二面角是多少？','同一条棱上，垂直于棱的截面截出的角度不随取点位置变化。','115°','65°','25°','两个相邻的二面角在垂直于棱的截面中形成一对邻补角，180° − 65° = 115°。',
 ['点选公共棱。','拖动橙板开合，观察扇形变化。','保持角度不动，沿公共棱左右移动测角装置。'],[slider('foldA','二面角',18,176,69,1,'°'),slider('cutAlong','沿棱取点',-1.17,1.17,.43,.01)],[['直二面角',dict(foldA=90)],['钝二面角',dict(foldA=125)],['靠近棱端',dict(cutAlong=-1.07,part=3)]],'拖动橙板开合 · 拖动绿色滑块沿棱测量 · 转动看截面',first=6)
def parallelLift():
 o=spatial('parallelLift','面面平行 · 升降检验台','高中',(.46,.527,1),1.047)
 part('固定底板 α','底板所在平面固定。蓝、橙两条检测杆所在的上板可以倾斜。转动模型观察两块板的距离是否处处相等。',(-1.346,-.995,.021),(0,0,0),naval,'porcelain')
 nicePlate(-.048,5.089,3.679,'d6ecee')
 sheetTicks(-.012,-2.18,2.18,-1.39,1.39,.326,'75a0ab')
 part('上板 β','上板和底板不重合。倾斜时，蓝色杆仍与底面平行，而橙色杆不再平行于底面。',(-1.033,-.878,0),(0,0,0),green,'ice')
 box((0,0,0),(3.779,2.417,.055),'15bbad',.023,kind='ice')
 for x in [-1.891,1.891]:
  box((x,0,0),(.097,2.446,.104),green,.026,kind='enamel')
  for y in [-1.204,1.204]:knob((x,y,0),Z,.791)
 for y in [-1.213,1.213]:
  box((0,y,0),(3.841,.093,.116),green,.031,kind='enamel')
 for a in range(-6,7):
  bar((.273*a,1.127,.031),(.273*a,-1.119,.03),.005,'198499',5,'print')
 for a in range(-3,4):
  bar((-1.838,.258*a,.03),(1.837,.258*a,.03),.005,'198499',5,'print')
 part('检测杆 a','蓝杆和上板转轴同向。上板绕它转动时，这条直线始终与底面平行。因此只找到一条平行线不足以判定两面平行。',(0,-.847,.071),(0,0,0),denim,'enamel')
 laser((0,-1.156,.069),(0,1.156,.069),denim,.049)
 part('检测杆 b','橙杆和蓝杆在上板内相交。橙杆两端等高时，它也平行于底面，这时可以判定上板与底板平行。',(1.248,0,.063),(0,0,0),orange,'enamel')
 laser((-1.742,0,.069),(1.742,0,.069),peach,.046)
 knob((0,0,.072),Z,.815)
 part('升降架','拖动升降架调整上板中心的高度。两板平行时，移动上板只改变两面间的距离。',(0,1.55,1.504),(0,0,0),'895e21','steel',minor=True)
 for s in [-1,1]:
  cyl((s*.172,1.506,1.179),.053,2.341,steel,n=28,b=.014,kind='steel')
  for q in [2.316,.113]:cyl((s*.172,1.506,q),.124,.199,ink,n=29,b=.021,kind='enamel')
 box((0,1.519,2.409),(.645,.315,.114),naval,.041,kind='enamel')
 box((0,1.519,1.194),(.154,.088,2.336),naval,.028,kind='enamel')
 for i in range(23):
  box((0,1.463,.1+.096*i),(.081 if i%5 else .148,.019,.018),ivory,.006,kind='print')
 part('左端垂距','从橙色杆左端向底板作垂线。读数按杆的轴线高度显示。',(-1.736,0,.493),(0,0,0),'27726d','enamel',minor=True)
 dash((0,0,0),Z,12,.019,jade)
 part('右端垂距','观察右端和左端的高度差。这里蓝杆已与底面平行，所以再检查橙杆即可。',(1.736,0,.493),(0,0,0),'27726d','enamel',minor=True)
 dash((0,0,0),Z,12,.019,jade)
 part('铰链','沿转轴转动上板时，注意两条板面内的检测线必须相交。',(0,1.346,.008),(0,0,0),ink,'enamel',minor=True)
 box((0,1.529,0),(.524,.232,.322),brass,.042,kind='gold')
 cyl((0,1.288,0),.086,.593,naval,Y,n=28,b=.015,kind='enamel')
 knob((0,1.159,0),Y,1.083)
 standard(o,'平面与平面平行 两条相交直线 线面平行','在上板内找到一条平行于底面的直线，是否足以判定上下两面平行？','一个平面内有两条相交直线都平行于另一个平面，可判定两平面平行。','不足，还可绕这条线转动','能，只需要一个方向','能，只要板面有厚度','倾斜上板时蓝杆仍与底板平行，但橙杆不再平行。判定需要面内相交的两条直线。',
 ['倾斜上板，找出与底面一直保持平行的杆。','把左右端调到等高。','保持调平状态上下移动，观察两板的位置关系。'],[slider('levelB','上板倾角',-24,24,16,1,'°'),slider('elevB','中心高度',.94,2.17,1.41,.01)],[['两面平行',dict(levelB=0,part=3)],['只有一杆平行',dict(levelB=-23,part=2)]],'上下拖绿板改变高度 · 拖动橙杆调平 · 比较左右垂距',first=3)
def skewStick():
 o=spatial('skewStick','异面直线 · 平移求角','高中',(.421,.847,1),1.031)
 h=2.238
 part('上下平行的底面','两条直线分别位于两个平行平面内，方向不平行，因此它们不在同一个平面内。',(-1.437,-1.071,0),(0,0,0),azure,'enamel',minor=True)
 for z in [0,h]:
  ring((0,0,z),1.892,.06,naval,86,10,kind='enamel')
  ring((0,0,z),1.761,.017,brass,85,7,kind='gold')
  cyl((0,0,z),1.871,.028,'5fb6d4',n=89,b=.011,kind='ice')
  for j in range(72):
   a=j*pi/36
   p=V((cos(a),sin(a),0))
   bar(Z*(z+.021)+1.759*p,Z*(z+.021)+p*(1.883 if j%3==0 else 1.821),.008,naval,6,'print')
 for j in range(3):
  x=1.901*cos(j*2*pi/3+.451);y=1.901*sin(j*2*pi/3+.451)
  cyl((x,y,h/2),.044,h,steel,n=18,kind='steel')
  for t in [0,h]:knob((x,y,t),Z,.995)
 part('底线 a','固定在下平面的蓝色直线。平移橙色杆，使它经过这条蓝线上的中心点，方向保持不变。',(-1.19,0,0),(0,0,0),denim,'enamel')
 laser((-1.781,0,0),(1.781,0,0),denim,.047)
 part('上方直线 b','橙杆在上平面内绕中心转动。夹角读数取平移后形成的锐角或直角。',(1.091,0,h),(0,0,0),orange,'enamel')
 laser((-1.778,0,h),(1.778,0,h),peach,.053)
 knob((0,0,h),Z,.867)
 part('平移副本','拖动黄色副本向下平移，保持方向不变。这个副本与底线相交时，就可以比较两条直线的方向。',(-.974,0,h),(0,0,0),copper,'gold')
 link((-1.711,0,h),(1.711,0,h),.038,brass,'gold')
 for j in [-1,1]:winch((1.671*j,0,h),.691,lemon)
 part('角度比较','下方两线相交，出现一对补角。选择不超过 90° 的那个角，作为异面直线所成的角。',(.493,.186,.073),(0,0,0),green,'resin')
 grid(46,5,lambda u,v:((.116+.663*v)*cos(pi*u/2),(.116+.663*v)*sin(pi*u/2),.043),jade,False,kind='resin')
 pipe([(.782*cos(t),.782*sin(t),.051)for t in fr(0,pi/2,53)],.021,'7bd1a9',8,kind='porcelain')
 part('平移方向','竖直虚线连接上下圆心，副本沿此方向下移。',(0,0,1.03),(0,0,0),naval,'enamel',minor=True)
 dash((0,0,0),(0,0,h),21,.013,naval)
 standard(o,'异面直线的夹角 平移 平行线 空间角','平移后两条直线形成一个 125° 的角，那么原来两异面直线所成的角是多少？','若方向角差为 θ 且 0° < θ < 180°，取 min(θ, 180° − θ)。','55°','125°','65°','125° 的邻补角为 55°，所取的夹角不大于 90°。',
 ['转动上方直线改变方向。','把副本平移到下方平面。','对比一锐一钝两个角，核对选取的角。'],[slider('yawV','方向角差',12,168,125,1,'°'),slider('lowerV','向下平移',0,100,66,1,'%')],[['直角',dict(yawV=90,lowerV=100,part=4)],['锐角',dict(yawV=47,lowerV=100,part=4)],['钝角的邻补角',dict(yawV=128,lowerV=100,part=4)]],'拖动橙杆转向 · 拖黄色副本向下平移',first=3)



def tetraBase():
 o=spatial('tetraBase','三棱锥 · 换个底面再求高','高中',(.613,.639,1),1.035)
 O=V((-1.893,-1.262,0));A=O+X*3.786;B=O+Y*2.524;C=O+Z*1.893
 part('共用底棱','两种算法共用长为 6 cm 的棱。红色和绿色两个三角形在这条棱处成直角。',O.lerp(A,.628),(0,0,0),'905f2c','gold',minor=True)
 laser(O,A,brass,.041)
 for j in range(1,6):
  cyl(O+(A-O)*(j/6),.062,.041,ink,X,16,.012,kind='enamel')
 part('底面一','绿色直角三角形的两直角边分别为 6 cm 和 4 cm。将它作为底面，对应的高是 3 cm。',(O+A+B)/3,(0,0,0),green,'resin')
 face([O,A,B],jade,'resin')
 for j in range(1,6):
  t=j/6
  bar(O.lerp(A,t)+Z*.007,B.lerp(A,t)+Z*.007,.006,'6fe2c4',5,'print')
 for j in range(1,4):
  t=j/4
  bar(O.lerp(B,t)+Z*.007,A.lerp(B,t)+Z*.007,.006,'6fe2c4',5,'print')
 angleBadge(O+Z*.029,X,Y,.259,ivory,.019)
 part('底面二','橙色直角三角形的两直角边分别为 6 cm 和 3 cm。将它作为底面，对应的高改为 4 cm。',(O+A+C)/3,(0,0,0),orange,'resin')
 face([O,A,C],peach,'resin')
 for j in range(1,6):
  t=j/6;bar(O.lerp(A,t)-Y*.007,C.lerp(A,t)-Y*.007,.006,'ffdc99',5,'print')
 for j in range(1,3):
  t=j/3;bar(O.lerp(C,t)-Y*.007,A.lerp(C,t)-Y*.007,.006,'ffdc99',5,'print')
 angleBadge(O-Y*.027,X,Z,.266,ivory,.019)
 part('3 cm 棱','橙色棱垂直于绿色底面，以绿色为底时它就是高。旋转到底后，这条棱会落在新的底面内。',O.lerp(C,.578),(0,0,0),orange,'enamel')
 link(O,C,.055,'ca471c')
 for j in range(1,3):cyl(O.lerp(C,j/3),.071,.036,brass,Z,15,.008,kind='gold')
 winch(C,.991,peach)
 part('4 cm 棱','青绿色棱垂直于橙色面。把橙色面转到底部时，它会成为对应的高。',O.lerp(B,.577),(0,0,0),green,'enamel')
 link(O,B,.055,'138662')
 for j in range(1,4):cyl(O.lerp(B,j/4),.071,.036,brass,Y,15,.008,kind='gold')
 winch(B,.991,jade)
 part('其余侧面','转动前后，所有棱长与面形始终不变。四个三角形围成同一个三棱锥。',(A+B+C)/3,(0,0,0),azure,'ice',minor=True)
 for p,q in [(A,B),(B,C),(A,C)]:link(p,q,.031,naval)
 for v in [O,A]:knob(v,X,1.241)
 face([A,B,C],arctic);face([O,B,C],arctic)
 part('水平参照台','选择绿色或橙色底面，比较各自的面积和对应高度。中间转动状态只用于观察。',(.947,-1.608,-.061),(0,0,0),naval,'enamel',minor=True)
 nicePlate(-.158,4.706,3.516,'b5cdd6')
 sheetTicks(-.11,-1.893,1.893,-1.262,1.262,.631,'547b97')
 standard(o,'三棱锥换底求高 等体积法 空间几何 体积不变','同一三棱锥以 12 cm² 的面为底时高是 3 cm，改以 9 cm² 的面为底时高是多少？','V = S₁h₁/3 = S₂h₂/3。换底要同步换高。','4 cm','3 cm','9 cm','同一立体的体积不变，12 × 3 = 9 × h₂，所以 h₂ = 4 cm，体积始终是 12 cm³。',
 ['观察两条与底面垂直的候选棱。','拖动彩色面绕共用底棱转动。','对照转换前后的底面积、高与体积。'],[slider('baseTurn','翻转角',0,90,0,1,'°')],[['底面一',dict(baseTurn=0,part=3)],['底面二',dict(baseTurn=90,part=4)],['半途观察',dict(baseTurn=45,part=5)]],'点击或上下拖动彩色面换底 · 观察对应的高',first=2)
def boxSphere():
 o=spatial('boxSphere','长方体外接球 · 直径在哪里','高中',(.542,.527,1),1.051)
 R0=1.989;O=V((0,0,0))
 part('外接球','球面经过长方体的全部八个顶点。改变长、宽、高后，观察球面半径与体对角线。',(-1.487,-.862,.984),(0,0,0),azure,'ice')
 ball(O,R0,'65bcdc',76,41,kind='ice')
 ring(O,R0,.012,'73abc8',100,7,Z,'resin')
 for t in [0,1.047,2.094]:
  ring(O,R0,.009,'6a9bb1',100,6,X*cos(t)+Y*sin(t),'resin')
 part('长方体','上下拖动改变高度，左右拖动改变长度。顶点都保持在同一个球面上。',(1,-1,.374),(0,0,0),naval,'enamel')
 cube_frame(1,.042,'245680',False)
 for j in range(3):
  for s in [-1,1]:
   p=[0,0,0];w=[1.987]*3
   p[j]=s;w[j]=.019
   box(p,w,'3dc6ba'if j==2 else'85cce4',.007,kind='ice')
 part('八个顶点','长方体的四条体对角线等长且互相平分。因此外接球的球心是这些体对角线的中点。',(1,-1,1),(0,0,0),green,'enamel',minor=True)
 for x,y,z in itertools.product([-1,1],repeat=3):
  winch((x,y,z),.759,'faab20')
 part('体对角线','连接相对顶点的橙色线段通过球心，长度等于外接球直径。改变尺寸后，观察直径与半径的比值。',(.79,.79,.79),(0,0,0),orange,'resin')
 link((-1,-1,-1),(1,1,1),.054,peach)
 part('球心','球心在长方体中心，到任意顶点的距离都相等。',(0,0,0),(0,0,0),'955120','gold')
 winch((0,0,0),.847,brass)
 part('底面对角线','先在底面内用勾股定理求出底面对角线，再把它和高作为两条直角边，求体对角线。',(-.451,-.451,-1),(0,0,0),green,'enamel',minor=True)
 dash((-1,-1,-1),(1,1,-1),21,.023,jade)
 bar((1,1,-1),(1,1,1),.046,jade,13,'resin')
 angleBadge((1,1,-1),(-1,-1,0),Z,.228,naval,.023)
 standard(o,'长方体的外接球 半径 体对角线 勾股定理 空间几何','棱长分别为 3、4、12 的长方体，外接球半径是多少？','体对角线 d = √(a² + b² + c²)，外接球半径 R = d / 2。','6.5','5','13','体对角线长为 √(3² + 4² + 12²) = 13，通过球心，是外接球的直径。',
 ['先隐藏球面，比较两条对角线。','调整长、宽、高，检查橙色端点。','恢复球面，从不同方向观察八个顶点。'],[slider('edgeX','长',2,12,7,.5),slider('edgeY','宽',2,12,5,.5),slider('edgeZ','高',2,12,4,.5),menu('globeOn','外接球',['隐藏','显示'],1)],[['正方体',dict(edgeX=6,edgeY=6,edgeZ=6)],['3、4、12',dict(edgeX=3,edgeY=4,edgeZ=12)],['只看对角线',dict(globeOn=0,part=5)]],'拖动长方体调节长和高 · 点球心切换球面',first=3)



def prismMorph():
 o=spatial('prismMorph','从棱柱到棱锥 · 让上底收缩','高中',(.48,.593,1),1.039)
 H=2.68;r=1.876
 part('下底面','切换三角形、正方形、正六边形，比较底边条数与侧棱条数。下底在收缩上底时保持不动。',(-.457,-.66,0),(0,0,0),azure,'resin')
 part('上底或顶点','向内缩小上底，侧面逐渐变成梯形。当上底收拢成一点，模型成为棱锥，顶面的棱不再计数。',(.514,-.983,H),(0,0,0),green,'resin')
 part('侧棱','蓝色杆连接上下相应顶点。棱锥的所有侧棱交于同一顶点，棱柱的侧棱互相平行。',(1.411,-.53,H*.617),(0,0,0),naval,'enamel')
 part('侧面','底边有几条，侧面就有几个。本模型只表示直棱柱、正棱台和正棱锥。',(.363,-1.233,1.065),(0,0,0),orange,'ice',minor=True)
 part('高','中心的虚线给出两个平行底面之间的距离。收拢到锥顶后，它仍是锥顶到底面的垂线。',(0,0,H*.418),(0,0,0),copper,'enamel',minor=True)
 dash((0,0,0),(0,0,H),16,.024,bronze)
 for n in [3,4,6]:
  o.variant=n
  poly=[r*V((sin((2*j+1)*pi/n),-cos((2*j+1)*pi/n),0)) for j in range(n)]
  top=[v+H*Z for v in poly]
  piece(0,'resin')
  face(poly,'379ece','resin')
  edge_loop(poly,.047,naval,'gold')
  for v in poly:
   winch(v,.735,brass)
   dash((0,0,.01),v,9,.009,ivory)
  piece(1,'resin')
  face(top,'38bbaf','resin')
  edge_loop(top,.052,green,'gold')
  for v in top:winch(v,.754,brass)
  piece(2,'enamel')
  for p,q in zip(poly,top):link(p,q,.043,'195e9b')
  piece(3,'ice')
  for i,a in enumerate(poly):
   j=(i+1)%n
   face([a,poly[j],top[j],top[i]],'f18732'if i==n-1 else'67cfe0')
 o.variant=None
 piece(1,'gold')
 winch((0,0,H),.862,peach)
 piece(0,'enamel')
 for z,r,t,c,k in [(-.242,2.057,.158,ink,'enamel'),(-.142,2.024,.063,brass,'gold'),(-.091,1.999,.084,'abcbd2','porcelain')]:
  cyl((0,0,z),r,t,c,n=77,b=.024,kind=k)
 for j in range(48):
  t=j*tau/48;v=V((cos(t),sin(t),0))
  bar(v*1.889-Z*.04,v*1.979-Z*.04,.009,naval,6,'print')
 standard(o,'多面体 棱柱棱锥棱台 顶点 面 棱数 正方形 立体几何','四棱台的上底收拢到一个顶点后，形成的四棱锥有几条棱？','n 棱柱与 n 棱台有 3n 条棱，n 棱锥有 2n 条棱。','8 条','12 条','5 条','四棱锥保留下底面 4 条棱和 4 条侧棱，一共有 8 条。',
 ['切换下底边数。','拖动上底改变边长比，比较侧面的形状。','收缩至零，重新数面、顶点与棱。'],[menu('sidesU','下底形状',['三角形','正方形','正六边形'],1),slider('scaleU','上、下底边长比',0,100,54,1,'%')],[['直棱柱',dict(scaleU=100)],['正棱台',dict(scaleU=56)],['正棱锥',dict(scaleU=0,part=1)]],'左右拖动上底改变形状 · 点底座切换边数',first=1)
def coneRatio():
 o=spatial('coneRatio','平行截锥 · 长度、面积和体积','高中',(-.476,.414,1),1.063)
 h=3.446;r=1.796;T=V((0,0,h))
 def P(t,k=1):return V((r*k*cos(t),r*k*sin(t),h*(1-k)))
 part('原圆锥','透明圆锥表示完整锥体。截平面与底面平行时，上方小圆锥与原圆锥相似。',P(3.92,.761),(0,0,0),azure,'ice')
 grid(82,9,lambda u,v:P(u*tau,1-v*.999),arctic)
 cyl((0,0,-.111),r+.091,.14,naval,n=94,b=.052,kind='enamel')
 cyl((0,0,-.043),r+.049,.052,'c3e3e8',n=94,b=.019,kind='porcelain')
 ring((0,0,-.077),r+.086,.014,brass,90,8,kind='gold')
 ring((0,0,0),r,.047,naval,88,8,kind='enamel')
 for j in range(6):bar(P(j*pi/3),T,.012,'186688',8,'enamel')
 for x in [-1,1]:knob(P(0 if x==1 else pi),Z,.72,brass)
 ball(T,.086,brass,20,14,kind='gold')
 part('相似小锥','拖动平行截面，小锥的半径和高同时按相似比 k 变化。它和原锥共用顶点。',P(-1.411,.533),(0,0,0),orange,'resin')
 grid(86,28,lambda u,v:P(u*tau,1-v*.999),lambda u,v:mix('fd8530','ffbd55',v),kind='resin')
 part('平行截面','橙色截圆的半径为原锥底面半径的 k 倍，面积为原底面积的 k² 倍。',P(-.789),(0,0,0),'b64c13','resin')
 cyl((0,0,0),r,.039,'f5812c',n=72,b=.011,kind='enamel')
 ring((0,0,0),r,.058,'df5c15',87,8,kind='gold')
 bar((0,0,.033),P(-.817)+Z*.033,.027,ivory,9,'porcelain')
 for j in range(4):
  u=tau*j/4;winch(P(u),.556,'feda4a')
 part('刻度尺','右侧从锥顶往下量。每一大格代表全高的十分之一。拖动标尺或截圆即可调整高度比。',(2.166,.0,1.771),(0,0,0),naval,'enamel',minor=True)
 box((2.166,.0,h/2),(.286,.139,h+.162),naval,.031,kind='enamel')
 for j in range(51):
  v=h*j/50
  bar((2.026,-.083,v),(2.026+(.216 if j%5==0 else .086),-.083,v),.012,ivory,5,'print')
 for z in [-.087,h+.087]:box((2.168,0,z),(.326,.161,.09),brass,.021,kind='gold')
 part('截面指针','指针与截圆处于同一高度。把指针调到中点，分别读出长度比、面积比和体积比。',(2.161,-.131,1.716),(0,0,0),orange,'enamel',minor=True)
 facet([(1.866,0),(2.081,.125),(2.346,.127),(2.347,-.125),(2.081,-.125)],-.122,.076,peach,ivory)
 screw((2.243,-.199,0),.817,FR,'gold')
 part('三个比值','从左至右三根色柱分别表示 k、k² 和 k³。0 < k < 1 时，体积比小于面积比，面积比小于长度比。',(-2.576,-.266,1.106),(0,0,0),green,'enamel',minor=True)
 for i in range(3):
  x=-3.578+.671*i
  cyl((x,0,.037),.304,.19,naval,n=31,b=.021,kind='enamel')
  cyl((x,0,3.026),.274,.053,brass,n=25,b=.017,kind='gold')
  box((x,-.284,3.043),(.529,.097,.367),[naval,'b44414',green][i],.046,kind='enamel')
  numeral((x-(.041 if i>0 else 0),-.339,3.039),'k',.225,ivory)
  if i:numeral((x+.078,-.339,3.114),str(i+1),.122,ivory)
  for w in [-1,1]:
   cyl((x+.218*w,.0,1.538),.017,2.988,steel,n=9,kind='steel')
  for j in range(11):bar((x+.192,-.102,.163+j*.28),(x+.277,-.104,.163+j*.28),.013,naval,5,'print')
  o.variant=i
  cyl((x,0,1.561),.192,2.8,[denim,peach,jade][i],n=29,b=.036,kind='resin')
  o.variant=None
 baseFrame((-.813,0,-.179),6.654,1.351)
 standard(o,'相似锥体与平行截面 截面面积 体积比 锥体相似比','平行截面到锥顶的距离为原高的一半，小锥的体积是原锥的几分之几？','相似比 k，截面与底面面积比 k²，体积比 k³。','1/8','1/4','1/2','小锥与原锥相似，半径和高都减半。底面积为 1/4，体积为 1/8。',
 ['上下移动截面。','对照左侧蓝、橙、绿三根柱的高度。','令 k = 1/2，比较三个读数。'],[slider('sliceK','锥高比 k',10,100,63,1,'%')],[['一半高',dict(sliceK=50)],['四分之一高',dict(sliceK=25)],['完整圆锥',dict(sliceK=100)]],'拖动截面或指针 · 点击比值柱连续对照',first=2)


# SPATIAL
if __name__=='__main__':
 for f in [cylinderRoute, coneSheet, projectionBox, beamPlane, footVector, projectionAngle, normalCompass, dihedralDial, parallelLift, skewStick, tetraBase, boxSphere, prismMorph, coneRatio]:
  if active(f.__name__):f()
 publish('math','SpatialInstruments','studio-')

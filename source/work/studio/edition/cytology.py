"""Blender components for the existing chromosome and area lessons.
White arm geometry is dyed blue/red at runtime so numerical states reuse a mesh.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anatomy import *
def labItems():
 o=body('cytology','细胞模型零件',(0,.15,1),1.03,group='细胞')
 part('染色单体用组件','按复制、分离状态组合。',(0,0,0),(0,0,0),'435caa')
 def shape(t,a):
  return (.006*sin(t*22),.009*cos(17*t),.185*t)
 pipe([shape(t,0)for t in arc(-1,1,63)],lambda t:.03+.007*cos(6*t)-.004*cos(22*t),'fffffd',16)
 for j in [-1,1]:
  ball(shape(j,0),.04,'fbf9f3',15,10)
  def coil(t):
   p=V(shape(t,0));a=t*40+j*pi/2
   return p+V(((.022+.007*cos(6*t))*cos(a),.025*sin(a),0))
  pipe([coil(t)for t in arc(-1,1,113)],.018,'faf9ff',8)
 part('细胞质截面','为计数视图留出清晰的前景。',(1.53,0,0),(0,0,0),'36aea1','wax')
 def center(a,r):return V((1.54+r*cos(a),.329+.053*r*r,r*sin(a)))
 def point(u,v):
  a=u*tau
  r=(.001+.999*v)*(.99+.008*sin(8*a)+.01*cos(a*19))
  return center(a,r)
 grid(104,23,point,lambda u,v:tint(mix('def6ec','7fc8b8',.594*v**1.28),.982+(.047*sin(16*u+v*12)+.031*sin(u*65-v*11))*v),flip=True)
 for j in range(110):
  a=rnd(0,tau);r=sqrt(rnd(.37,.973))
  brush([center(a+t*.2,r+t*.046*cos(2*t))-Y*.005 for t in arc(-.43,.43,9)],rnd(.002,.005),'79b3a4' if j%3 else 'c6e8bf',5)
 for j in range(107):
  p=center(rnd(0,tau),sqrt(rnd(.476,.922)))-Y*.028
  bead(p,rnd(.009,.021),R.choice(['74b886','80baac','589fa2','ecd681']))
 part('细胞膜弧缘','细胞边界。',(-1.732,0,0),(0,0,0),'0e787a','resin')
 def edge(r,t,d):return (-1.732+cos(t)*r*(1+.012*cos(t*11)),d,r*sin(t)*(1+.008*sin(t*17)))
 for d,r,w,c in [(.144,.959,.036,'137978'),(.225,.93,.028,'36b393'),(.075,.966,.021,'80e1ca')]:
  pipe([edge(r,t,d)for t in arc(0,tau,180)[:-1]],w,c,10,True)
 for t in arc(0,tau,135)[:-1]:
  bead(edge(.967,t,.048),.021,'6addbf')
  bead(edge(.946,t,.094),.019,'1b9499')
 part('核膜','有丝分裂间期的核膜和核孔示意。',(0,0,1.821),(0,0,0),'6342ae')
 for r,t,w,c in [(1,.04,.047,'9673c7'),(.938,.041,.025,'c785d2')]:
  pipe([(r*cos(a),t+.026*sin(a*8),1.821+r*sin(a))for a in arc(0,tau,94)[:-1]],w,c,10,True)
 for i in range(17):
  a=tau*i/17
  ring((cos(a)*.973,-.01,1.821+sin(a)*.973),.051,.019,'b88ee4',14,6,Y)
 part('刻度台','面积体积比教具，玻璃载物板上的每个边角都能提供方向参照。',(0,0,-1.91),(0,0,0),'275077','enamel')
 cyl((0,0,-1.991),1.758,.154,'21415d',n=112,b=.045)
 cyl((0,0,-1.93),1.769,.022,'65adc0',n=112,b=.009)
 cyl((0,0,-1.893),1.71,.07,'a5d4cf',n=112,b=.023)
 cyl((0,0,-1.849),1.583,.021,'e0f6e9',n=104,b=.008)
 ring((0,0,-1.861),1.585,.017,'3b7477',96,9)
 for i in range(90):
  a=i*tau/90
  box((cos(a)*1.651,sin(a)*1.651,-1.853),(.076 if i%5==0 else .034,.013,.007),'29505e',.001,rot(z=a),rounds=1)
 for s in [-1,1]:
  for t in [-1,1]:
   x,y=s*1.081,t*1.081
   for d,a,b in [(0,s*.099,0),(pi/2,0,t*.099)]:
    box((x-a,y-b,-1.834),(.208,.019,.021),'446964',.005,rot(z=d))
   cyl((s*.957,t*.957,-2.117),.118,.108,'213445',n=18,b=.027)
 part('原块','按体积不变的条件进行等分，按等分数绘制新增的表面。',(3.616,0,0),(0,0,0),'17988a','resin')
 box((3.616,0,0),(1,1,1),'ffffff',.033,rounds=5)
 for n,axes in [(0,(1,2)),(1,(2,0)),(2,(0,1))]:
  for s in [-1,1]:
   for j in range(43):
    p=[3.616,0,0];p[n]+=s*.5;p[axes[0]]+=rnd(-.382,.382);p[axes[1]]+=rnd(-.382,.382)
    bead(p,rnd(.003,.012),R.choice(['eef1fc','adf4da','c3fff3']))
 part('分离后的切面','橙色面在小块分开后才能接触外界。',(-3.604,0,0),(0,0,0),'e67723')
 box((-3.604,0,0),(.895,.006,.895),'f88828',.002,rounds=3)
 for j in range(17):
  x=rnd(-.391,.391);z=rnd(-.397,.384)
  ball((-3.604+x,-.006,z),rnd(.006,.016),'ffca7a',6,4)
 # Two orthogonal short cylinders and the pericentriolar fan.
 part('纺锤体一极','两根短筒表示中心粒，只用来定位分裂的两极。',(0,0,-3.312),(0,0,0),'a16d25','gold')
 origin=V((0,0,-3.312))
 for s in [-1,1]:
  pole=origin+s*.057*X
  d=V((0,.543,.84)) if s<0 else V((1.,-.39,.04)).normalized()
  h=align(d)
  cyl(pole,.029,.115,'aa5227',d,n=18,b=.007)
  for k in range(9):
   a=k*tau/9
   tip=pole+h@V((.039*cos(a),.039*sin(a),0))
   bar(tip-d*.069,tip+d*.069,.011,'ffbe41' if k%2 else 'ef8b1e',8,bevel=.004)
  for j in [-1,1]:
   ring(pole+d*j*.054,.041,.006,'ffd992',22,7,d)
 for j in range(16):
  a=j*tau/16
  d=rnd(.135,.224)
  brush([origin+V((t*cos(a)-.01*sin(34*t),.053+t*.3,t*sin(a))) for t in arc(.045,d,7)],.0043,'dda35b',6)
 part('线粒体截面','双层膜和朝内折叠的膜嵴。',(1.064,0,-3.312),(0,0,0),'da6d24','resin')
 def bean(u,w,d):
  return V((1.064+u,d,-3.312+w+.025*cos(13*u+.2)))
 for h,k,r,c in [(.056,1.046,.014,'b4582d'),(.044,.918,.0095,'ffbc59'),(.076,.941,.012,'db582c')]:
  pipe([bean(k*.14*cos(a),k*.059*sin(a),h)for a in arc(0,tau,56)[:-1]],r,c,9,True)
 grid(52,11,lambda u,v:bean(.147*cos(u*tau)*v,.055*sin(u*tau)*v,.084-.044*v**2),'b94c27',flip=True)
 for j in range(6):
  x=(j-2.5)*.038;d=.044*sqrt(1-(x/.136)**2)
  k=1 if j%2==0 else -1
  curve([bean(x-.011,d*k,.036),bean(x-.005,0,.034),bean(x+.002,-d*.71*k,.034),bean(x+.013,-d*.714*k,.034),bean(x+.016,0,.033),bean(x+.017,d*k,.033)],.0056,'ffda7a',7,3)
 part('读数标记','标明原立方体的顶角。',(-.861,.01,-3.312),(0,0,0),'356577','enamel')
 o2=V((-.861,0,-3.312))
 for v in [X,Y,-Z]:
  box(o2+v*.082,tuple(.181 if a else .027 for a in v),'a5e3cb',.008,rounds=2)
 ball(o2,.026,'ebfff8',10,7)
 build(o)
 bpy.context.window.scene=scenes[0]
 for sc in list(bpy.data.scenes):
  if not sc.objects:bpy.data.scenes.remove(sc)
 assert 'FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'CytologyTools.blend'),compress=True)
if __name__=='__main__':labItems()

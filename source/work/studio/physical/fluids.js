import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {figure} from './motion.js'
import {springScale,meshRock} from './scales.js'
export function basin(d,width=5.8,height=2,depth=2.34){
 const {brick,ghost,box}=d
 const base=brick(width+.18,.194,depth+.159,navy,0,-.123,0,.047)
 const water=box(width,height,depth,sky,0,height*.5,0,d.root,ghost(.383))
 const top=box(width,.019,depth,0x67d3ed,0,height,0,d.root,ghost(.463))
 for(const z of [-1,1])for(const x of [-1,1]){
  brick(.047,height+.33,.052,alloy,width*x*.5,(height+.33)*.5,depth*z*.5)
 }
 return {water,top,base}
}
export async function fluids(c,k){
 const d=await desk(c,'hardware traffic metrology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===17){
   piece('footplate',0,0,0,[1.692,1,1.619])
   const cup=vial(-1.722,.061,0,1.359,2.921,.837,sky,root,0)
   const plate=rig(-1.455,1.201,0)
   rod([0,0,0],[.369,0,0],.095,steel,plate)
   disk(.503,.141,navy,0,0,0,plate,true).rotation.y=PI/2
   const probe=rig(.06,0,.008,1,PI*.5,plate)
   disk(.447,.134,brass,0,0,0,probe,true)
   disk(.383,.144,red,0,0,0,probe,true)
   tube([[-1.455,1.201,0],[-1.414,3.351,0],[-.836,3.833,0],[.437,3.76,0],[.986,3.379,0],[.986,2.82,0]],.056,black)
   const points=[[.986,2.876,0],[.986,.771,0],[1.117,.359,0],[1.617,.163,0],[2.105,.346,0],[2.219,.78,0],[2.219,3.373,0]]
   tube(points,.124,alloy,root,ghost(.313),92)
   tube([[.986,1.046,0],...points.slice(1,-1),[2.219,2.371,0]],.085,red)
   for(let i of [1.046,2.371])broken([.836,i,0],[2.784,i,0],red)
   vector([2.57,1.046,0],[2.57,2.371,0],orange)
   const lbl=plaque('Δh',[2.968,1.737,.258],warm)
   const depth=vector([-2.558,2.511,.411],[-2.558,1.196,.411],blue)
   return steps('朝右 探头中心保持在同一深度。|朝上 看两臂液面高度差有没有变化。|朝下 同种静止液体里，同一深度各方向压强相等。',n=>{plate.rotation.z=[0,PI/2,-PI/2][n];lbl.set(n?'Δh 不变':'Δh')},{view:[.253,.269,1],links:[plate,depth,lbl]})
 }
 if(k===18||k===19||k===143){
   const cap=k===143,straw=k===19
   piece('footplate',0,0,0,[1.412,1,1.372])
   if(k===18){
    const left=vial(-1.331,.212,0,1.029,3.248,.57)
    const right=vial(1.781,.212,0,.447,3.748,.52)
    rod([-1.331,.451,0],[1.781,.451,0],.198,sky)
    rod([-1.331,.451,0],[1.781,.451,0],.237,alloy,root,ghost(.275))
    for(const x of [-1.331,1.781])disk(x<0?1.13:.566,.187,steel,x,.107,0)
    const guide=broken([-2.826,0,1.072],[2.652,0,1.072],orange)
    const note=plaque('等高',[-.137,2.761,1.044],hi)
    return steps('连通 两边都开口，底部相通，装同一种水。|加水 比较稳定后两边的自由液面。|放水 容器粗细不等会改变同一水平面上的压强吗？',n=>{
     const h=[1.916,2.723,1.065][n]
     left.set(h/3.248);right.set(h/3.748);guide.position.y=h+.222;note.set('同一水平面',[-.018,h+.724,1.023])
    },{view:[.028,.193,1]})
   }
   vial(0,.071,0,1.665,2.283,.641)
   if(straw){
     const tube=rod([.698,.323,0],[.698,4.323,0],.223,0x66a3dd,root,ghost(.431))
     for(let y of [.337,4.301])hoop(.222,.021,steel,.698,y,0)
     const liquid=rod([.698,.323,0],[.698,1.556,0],.169,blue)
     const arrows=[-.918,-.375,.134].map(x=>vector([x,3.164,.288],[x,1.624,.288],orange,root,.041))
     const up=vector([1.242,1.629,.292],[1.242,3.647,.292],blue)
     const lbl=plaque('大气压',[-.846,3.72,0],warm)
     const dec=plaque('管内气压减小',[.847,4.659,0],hi)
     return steps('静止 吸管上端敞开，内外液面相平。|吸气 吸气使吸管上方的气压减小。|水柱上升 观察气压差和水的运动方向。',i=>{
       dec.visible=i>0;up.visible=i===2
       segment(liquid,[.698,.323,0],[.698,[1.541,2.585,4.112][i],0])
     },{view:[.212,.218,1],extent:[[0,5.134,0]]})
   }
   for(const x of [-.748,.748]){
     const radius=x>0?.316:.132,y=x>0?2.634:4.052
     rod([x,.553,0],[x,4.512,0],radius,sky,root,ghost(.327))
     rod([x,.547,0],[x,y,0],radius*.833,blue)
     hoop(radius,.018,alloy,x,4.515,0)
     hoop(radius*.879,.029,blue,x,y,0)
   }
   const marks=[4.052,2.634,1.517].map(y=>broken([-1.731,y,.517],[1.73,y,.517],orange))
   const left=plaque('细管',[-1.519,3.531,0],hi),right=plaque('粗管',[1.531,3.29,0],hi)
   return steps('同种液体 两支玻璃管的内径不同。|比高度 从自由液面量到管内液面。|看曲面 同种浸润液体在更细的管中上升更高。',n=>{
    marks.forEach(o=>o.visible=n>0);left.set(n===2?'上升较高':'细管');right.set(n===2?'上升较低':'粗管')
   },{view:[.052,.198,1]})
 }
 if(k===20){
   piece('footplate',0,0,0,[1.601,.956,1.003])
   for(const q of [-1,1]){
    rod([q*2.66,.017,-.571],[q*2.66,4.048,-.571],.051,steel)
    piece('bearing',q*2.66,.024,-.571,.815)
   }
   rod([-2.702,3.918,-.571],[2.706,3.918,-.571],.064,navy)
   const parts=[]
   for(const q of [-1,1]){
     const x=q*.993
     const page=rig(x,3.88,-.083)
     rod([x,3.9,-.806],[x,3.9,.746],.049,brass)
     brick(.073,3.064,1.438,0xe2bd72,0,-1.569,0,.023,page)
     brick(.079,.083,1.463,blue,0,-3.061,0,.011,page)
     brick(.261,.236,.528,blue,0,-.04,0,.034,page)
     const a=vector([q*2.33,1.944,.184],[q*1.028,1.944,.184],orange,root,.051)
     parts.push([page,q,a])
   }
   const arrows=[-.314,.05,.398].map((x,i)=>vector([x,3.67,.177],[x,i===1?.277:.933,.177],blue,root,.034))
   const tag=plaque('纸条竖直',[0,4.526,0],hi)
   return steps('静止 比较两张纸条内外的空气。|吹气 中间空气流速变大，静压较小。|观察 比较内外两侧的推力。',n=>{
     parts.forEach(([part,q,arr])=>{arr.visible=n>0;part.rotation.z=n===2?-q*.243:0})
     arrows.forEach(o=>o.visible=n>0);tag.set(['纸条竖直','中间流速大','向中间靠拢'][n])
   },{view:[.444,.198,1],extent:[[0,4.958,0]]})
 }
 if(k===21){
   piece('footplate',-.127,.01,0,[1.929,.989,1.585])
   vial(.518,.061,0,1.54,2.142,.721)
   const g=rig(.598,0,0)
   const scale=springScale(d,0,4.016,0,.796,g)
   const stone=meshRock(d)
   stone.rotation.z=PI*.5;stone.scale.setScalar(.675)
   g.add(stone)
   const rope=rod([0,0,0],[0,1,0],.02,navy,g)
   const reading=plaque('5 N',[0,4.172,0],hi)
   const up=vector([1.281,.852,0],[1.281,2.534,0],orange,root,.053)
   const hint=plaque('浮力',[1.964,2.726,0],warm)
   return steps('空气中 记下空气中的重力读数。|完全浸没 物体不碰杯底，查看测力计。|看差值 示数减小的部分和排开水的重力有什么关系？',n=>{
    const u=n?3:5
    scale.set(u);g.position.x=n?.214:-2.349
    reading.set(u+' N',[g.position.x+1.053,4.179,0])
    stone.position.set(-.142,.918,0)
    segment(rope,[-.142,4.016-(1.393+u*.241)*.796,.265],[-.142,1.187,0])
    up.visible=hint.visible=n===2
   },{view:[.134,.189,1],extent:[[-3.339,5.258,0],[3.022,0,0]]})
 }
 if(k===23){
   const cup=vial(0,.116,0,1.774,4.358,.813,sky,root,0)
   disk(1.859,.187,alloy,0,.047,0)
   const float=rig(0,1.528,.058)
   ball(.642,orange,0,0,0,float)
   const grav=vector([0,0,.673],[0,-1.063,.673],red,float,.041)
   const force=vector([0,0,.679],[0,1.329,.679],blue,float,.041)
   const label=plaque('0.8 g/cm³',[-1.718,2.729,.1],warm)
   return steps('浸没 小球的密度与水的密度相比较。|受力 对比向上的浮力和向下的重力。|刚释放 根据合力方向判断最初的运动。',n=>{
     float.position.y=n===2?2.364:1.516;force.visible=grav.visible=n>0
     label.set(['0.8 g/cm³','浮力较大','合力向上'][n])
   },{view:[.178,.203,1]})
 }
 if(k===22||k===87||k===100){
   const river=k===87,sea=k===22
   const lake=basin(d,river?7.35:6.616,sea?1.724:.883,river?5.974:2.742)
   const vessel=rig(sea?0:-.617,sea?1.732:.864,0,river?.662:sea?1.348:1)
   piece('tug',0,0,0,1,river?PI*.5:0,vessel)
   if(river){
     for(const z of [-1,1])brick(7.392,.311,.548,0x7aa754,0,.863,3.042*z,.087)
     const v=vector([-1.802,1.176,2.337],[-1.802,1.176,-2.489],blue)
     const a=vector([-1.802,1.176,-2.489],[1.817,1.176,-2.489],orange)
     broken([-1.802,1.193,2.337],[1.817,1.193,-2.489],navy)
     const mark=plaque('60 m',[-2.779,1.315,0],hi),label=plaque('水流 3 m/s',[.093,1.343,-3.181],warm)
     return steps('船头 船头垂直河岸，横渡分速度为 4 m/s。|水流 沿岸运动只造成顺流方向的位移。|合成 沿虚线抵达对岸，注意垂直方向的距离。',n=>{
       a.visible=label.visible=n>0
     },{view:[.1,1.473,1],tween(i,f,t){
       const ratio=(f*(1-t)+i*t)/2;vessel.position.set(-1.802+ratio*3.619,.876,2.337-ratio*4.826)
     }})
   }
   if(sea){
     const text=plaque('河水',[0,4.576,0],hi)
     const line=broken([-2.975,1.724,1.516],[2.948,1.724,1.516],navy,root,.184,.028)
     const arrows=[vector([-2.445,.395,.448],[-2.445,1.786,.448],blue,root,.058),vector([2.381,3.019,.448],[2.381,1.629,.448],orange,root,.058)]
     return steps('河水 漂浮时，浮力等于船和货物的总重。|海水 保持船和载重不变，换到密度更大的液体。|水线 浮力相同，比较水线以下的体积。',n=>{
       lake.water.material.color.set(n?mint:sky)
       vessel.position.y=n?1.894:1.724;line.visible=n===2;arrows.forEach(a=>a.visible=n<2)
       text.set(['河水','密度更大','排水体积示意'][n])
     },{view:[.277,.221,1],extent:[[0,4.972,0]]})
   }
   const actor=figure(d,.255,1.134,0,.641)
   const right=vector([1.247,2.443,0],[2.838,2.443,0],orange,root,.043)
   const left=vector([-1.868,1.674,0],[-3.23,1.674,0],blue,root,.043)
   const note=plaque('初动量为零',[0,3.376,0],hi)
   return steps('人和船 先把人和船一起看作一个系统。|起跳 观察水平方向上的相互作用。|分离 忽略外力冲量，系统总动量保持为零。',n=>{
      right.visible=left.visible=n>0;note.set(['初动量为零','人向右跳','水平方向'][n])
   },{view:[.164,.301,1],extent:[[0,3.72,0]],tween(i,f,t){
     const a=(f*(1-t)+i*t)/2;vessel.position.x=-.617-.756*a
     actor.position.set(.254+a*2.211,1.136+3.29*a*(1-a),.321)
   }})
 }
}

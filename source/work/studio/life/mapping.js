import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
const descriptions={
 5:'常规定向 从教学楼向操场看，在图中的哪个方位？|指向标向右 把箭头方向当北，再判断纸面的上方。|经纬网 同在北半球同一经线，纬度数值较大者偏北。',
 6:'低地 从起伏程度和总体海拔两方面判断。|边缘陡降 对照边缘和中部的起伏。|四周与中部 旋转地形，从两条剖面方向观察。',
 7:'河谷 等高线向数值较高的一侧弯曲。|山脊 等高线向数值较低的一侧弯曲。|鞍部 两山间相对低的山口在哪里？',
 11:'卫星影像 从电磁波信息获取地表影像。|定位接收机 记录野外样点的位置。|空间叠加 让多个图层使用相同坐标再进行分析。',
 64:'一万分之一 图上 1 厘米代表实地 100 米。|十万分之一 图上 1 厘米代表实地 1 千米。|对照 图幅相同，哪幅能画出街巷？',
 65:'等高距 从外向内，每上升一圈增加 50 米。|内圈 内圈是 450 米，图中没有 500 米等高线。|山顶 检查 480 米是否落在合理的范围。',
 66:'找北 指向标指示北方。|读海拔 从图下端往上看，海拔依次升高。|看河道 从高处向低处流，河道向南延伸。',
 155:'第一年 确认影像的季节和范围。|十年后 同一地点，比较相近时相的影像。|季节变化 换成另一季节，水面差异可能来自季节涨落。',
 156:'记录 样点位置可以由卫星定位获得。|叠加 把样点放到对应的坡度图层。|筛选 对照颜色，选出落在陡坡上的点。',
 157:'林下 样点全部在树下，可代表开阔区域吗？|空地 只在开阔地设点可能产生相反偏差。|分区抽样 要考虑不同地表的差异与面积比例。'
}
export async function mapping(c,k){
 const d=await desk(c,'survey expedition district')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=descriptions[k]
 if(k===5)return showcase(d,script,(g,i)=>{
   const b=rig(0,0,0,1,0,g);b.rotation.x=i===2?.676:.89
   bed(d,b,5.613,3.837,i===2?0x72cdd7:0xb9d96d)
   if(i!==2){
     const x0=i?.112:-1.169,z0=i?-.928:.891,x1=i?.112:1.139,z1=i?.932:-1.016
     box(5.621,.041,.235,steel,0,.035,0,b);box(.14,.039,3.852,alloy,i?-1.425:0,.038,0,b)
     piece(i?'entryGate':'academy',x0,.046,z0,.827,0,b)
     piece('pitch',x1,.037,z1,.936,0,b)
     if(i)north(d,b,1.284,-.834,.091,-PI/2,1.173)
     flag(d,g,i?'校门':'教学楼',i?-1.241:-1.367,i?1.513:.809,2.644,1.426)
     flag(d,g,'操场',i?-1.748:1.312,i?-.639:1.68,2.644,1.123)
   }else{
     for(let a=-2;a<=2;a++)rod([a*.85,.037,-1.928],[a*.85,.037,1.928],.017,white,b)
     for(let s of [-1,1]){
       rod([-2.771,.044,s*.977],[2.767,.041,s*.977],.022,s===1?amber:white,b)
       flag(d,g,s===1?'10°N':'15°N',-1.943,-s*.616,1.823,1.102)
     }
     piece('waterfront',0,.017,-.977,.868,0,b)
     piece('beacon',0,.025,.977,.542,0,b)
     north(d,b,2.287,-.82,.057)
   }
   return {title:['教学楼与操场','北向指示 · N','同一经线'][i]}
 })
 if(k===6)return showcase(d,script,(g,i)=>{
   const H=(x,z)=>i===0?.185+.064*sin(x*3)+.027*cos(z*7)+rough(x,z)*.27:i===1?.145+1.643*ridge(hypot(x*.92,z*1.42),2.211,.121)+rough(x,z):.183+1.284*(1-hill(x,z,1.813,1.036))+rough(x,z)*1.548
   const f=relief(d,g,H,{tone:(x,z,y)=>y>1.594?0xdab572:y>1?0xa59469:y>.51?0x709747:0xaac649})
   f.plot(t=>[f.X(t),0],.038,white)
   if(i===2)f.plot(t=>[0,f.Y(t)],.038,white)
   if(i===0)for(const [x,z]of [[-2,-1.15],[2.177,.677]])place(d,g,f,'farmstead',x,z,.279)
   if(i===1)vector([-2.817,.117,.116],[-2.817,1.763,.116],orange,g,.043)
   return {title:['平坦低地 · 20～60 m','台面约 1 800 m · 边缘陡降','两条剖面方向'][i]}
 },{pitch:.53,yaw:-.171})
 if([7,65,66].includes(k))return landforms(d,k,script)
 if(k===157)return showcase(d,script,(g,i)=>{
    piece('parkland',0,0,0,1,0,g)
    for(let j=0;j<6;j++){
      const x=(j%3-1)*1.747,z=i===2?j>=3?.781:-.72:i===1?.491+floor(j/3)*.777:-.479-floor(j/3)*.911
      if(z>.3&&x>1)continue
      const y=z<0?1.236+(j>=3?.277:0):.521
      rod([x,.042,z],[x,y,z],.024,navy,g)
      map(String(j+1),[x,y,z],orange,.443,g)
    }
    return {title:['只在树下','只选开阔地','样点覆盖不同生境'][i]}
 },{pitch:.605,yaw:-.084})
 if(k===64)return showcase(d,script,(g,i)=>{
   for(let l=0;l<2;l++){
    if(i<2&&l!==i)continue
    const plate=rig(i===2?4.953*(l-.5):0,0,0,1,0,g)
    bed(d,plate,4.664,3.738,l?0xb4cc77:0xeadebb)
    if(!l){
      for(let x of [-1.251,0,1.251])for(let z of [-.859,.859]){
        piece('farmstead',x,0,z,.398,0,plate)
      }
      for(let z of [-1.641,0,1.64])box(4.637,.083,.238,steel,0,.019,z,plate)
      for(let x of [-.631,.631])box(.223,.079,3.738,steel,x,.022,0,plate)
    }else{
      tube(range(42,i=>[-.76+.356*cos(i*.156),.013,i/41*3.546-1.774]),.104,river,plate)
      piece('metropolis',.483,.045,.08,.481,-.242,plate)
      for(let t=0;t<7;t++)piece('larch',-1.531+.387*sin(t*1.24),.067,1.445*(t/3-1),.188+.096*cos(.73*t),0,plate)
      rod([-2.299,.097,.646],[2.296,.097,-.414],.076,white,plate)
    }
    flag(d,plate,l?'1 ∶ 100 000':'1 ∶ 10 000',0,-.097,2.431,2.791).rotation.x=-.937
   }
   return {title:'同样的图幅 · 示意比例'}
 },{pitch:1.04})
 return remote(d,script,k)
}
function landforms(d,k,script){
 const {rig,hoop,ball,tube,rod,vector}=d
 return showcase(d,script,(g,i)=>{
   if(k===65||k===7&&i===2){
     const saddle=k===7
     const H=(x,z)=>saddle?.196+1.257*(hill(x+1.159,z,1.06,.911)+hill(x-1.159,z,1.06,.911)):.239+1.68*max(0,1-hypot(x*.681,z)/1.87)
     const f=relief(d,g,H)
     if(saddle){
       for(const s of [-1,1])for(let j=1;j<5;j++){
         const u=.16*j
         f.plot(t=>[1.159*s+u*cos(2*PI*t),.873*u*sin(2*PI*t)],.021,0xffe1ab,91)
       }
       ball(.106,orange,0,H(0,0)+.084,0,g)
     }else{
       const r=(480-450)*1.87/200
       for(let j=0;j<4;j++){
         const q=r+j*1.87/4
         f.plot(t=>[q*cos(2*PI*t)/.681,q*sin(2*PI*t)],.024,i&&j===0?orange:white,94,.025)
       }
       const n=i===2?480:i===1?450:300
       const y=i===2?1.931:i===1?1.678:.422,z=i===2?0:i===1?r:r+1.87*3/4
       const x=i===2?.001:i===1?r*.259:.047
       ball(.092,orange,x,y+.092,z,g)
       flag(d,g,n+' m',1.839,2.075,2.014,1.636,hi).rotation.x=-.746
       rod([x,y+.093,z],[1.676,2.041,2.039],.022,orange,g)
     }
     return {title:saddle?'两山之间 · 相对低处':'等高距 50 m'}
   }
   const s=k===7&&i===1?-1:1
   const u=x=>.548*(1.151*exp(-abs(x)*1.6)-.52)
   const H=(x,z)=>1.146-(z+s*u(x))*.452
   const f=relief(d,g,H,{h:4.58,tone:(x,z,y)=>y>1.727?0xcba978:y>1.369?0xafb250:y>.939?0x82ad4d:0x6fb35a})
   for(let j=-1;j<=1;j++){
     f.plot(t=>[f.X(t),-j*1.164-s*u(f.X(t))],.034,0xffecb7,95,.036)
     if(k===7||i>0)flag(d,g,(300+j*100)+'',-2.104,1.359+j*.525,-j*1.164+.253,.984,textInk,'#fffdf7',.398).rotation.x=-.93
   }
   if(s===1&&(k===7||i>=1)){
    f.plot(t=>[0,f.Y(t)],.074,blue)
    if(k===66&&i===2)vector([0,H(0,-.872)+.203,-.872],[0,H(0,1.172)+.202,1.172],white,g,.044)
   }
   north(d,g,2.236,.029,2.254,0,.866)
   return {title:k===7?s===1?'等高线弯向高处 · m':'等高线弯向低处 · m':'北高南低 · 地形剖视'}
 },{pitch:k===65?.862:1.073})
}
function remote(d,script,k){
 const {rig,piece,box,brick,ball,rod,tube,poly,vector,ghost}=d
 const pond=(g,w=1,col=river,y=.076)=>{
   const area=range(53,j=>{const t=PI*j*2/53,r=1+.15*sin(3*t)+.139*cos(t*4);return [1.647*r*cos(t)*w,r*sin(t)*w]})
   poly(area,.057,col,0,y,0,g).rotation.x=-PI/2
 }
 return showcase(d,script,(g,i)=>{
   if(k===11&&i===0||k===155){
     bed(d,g,5.711,3.634,0xb4c475)
     if(k===155&&i>0)pond(g,.795,amber)
     pond(g,k===11?.994:[.795,.951,.631][i],river,.129)
     if(k===11)pond(g,.673,cove,.201)
     for(let n=0;n<6;n++)piece('bushes',-2.31+4.516*(n%2),.025,1.334*(floor(n/2)-1),.43,0,g)
     if(k===11){
       piece('orbiter',1.23,2.331,-.569,.726,.246,g)
       for(let s of [-1,1])rod([1.237,2.011,-.554],[1.125*s,.188,0],.024,orange,g)
     }
     return {title:k===11?'汛前后 · 深蓝为新增水面':['基期 · 秋季','十年后 · 秋季','同年 · 枯水季'][i]}
   }
   if(k===156&&i===0||k===11&&i===1){
     bed(d,g,4.443,2.917)
     piece('finder',.647,.04,.07,1.15,0,g)
     piece('ranger',-.977,.029,.049,1.271,.816,g)
     for(let j=0;j<3;j++)d.map('ABC'[j],[j-1.4,.15,.969],orange,.427,g)
     return {title:'测量 · 获取位置'}
   }
   const many=k===11||i===1
   const H=(x,z)=>1.235*ridge(x+1.61+.243*z,.919,.161)
   const rel=relief(d,g,H,{w:4.672,h:3.319,nx:44,ny:28,tone:(x,z,y)=>y>.227&&y<1.082?0xe08543:0xa0be5b})
   for(let t=0;t<(many?2:1);t++){
     const layer=rig(0,1.518+t*.684,0,1,0,g)
     if(many)brick(rel.w,.043,rel.h,t?0x85d0eb:white,0,0,0,.021,layer,ghost(.256))
     if(t===0)for(let x of [-.146,.622,1.412])for(let z of [-.71,.248])piece('farmstead',x,many?.051:.038,z,.214,0,layer)
     if(!t&&!many)layer.position.y=.025
     if(k===11&&t===1)box(.173,.043,3.318,steel,.583,.043,0,layer)
   }
   if(k===156)for(let [j,x]of [-.929,-.711,.639,1.608].entries()){
     const z=[.874,-.079,.328,-.576][j],h=rel.L(x,z)+.042
     if(i===2&&(h<.28||h>1.097))continue
     rod([x,h,z],[x,2.696,z],.021,navy,g)
     d.map('ABCD'[j],[x,2.696,z],blue,.414,g)
   }
   return {title:k===11?'道路、利用类型与坡度':'橙色 · 较陡的坡面'}
 },{pitch:k===155?.941:.542,yaw:-.214})
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {oscilloscope} from './waves.js'
export async function induction(c,k){
 const d=await desk(c,'electric hardware atomworks acoustic')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===125){
   const {path,info,green,yellow,left,right}=oscilloscope(d)
   path(x=>sin(16*PI*x),0x76acff,.86,.446)
   path(x=>sin(6*PI*x),0xff704e,-.86,.446)
   left.set('紫外线');right.set('红外线')
   const marks=[.86,-.86].map((y,j)=>{
     const g=rig(),L=6/(j?3:8)
     for(let a=0;a<=6/L;a++)rod([a*L-3.44,y-.365,.087],[a*L-3.44,y+.365,.087],.02,0xf1f6ff,g)
     return g
   })
   const note=plaque('相同的时间尺度',[0,2.513,0],hi)
   return steps('比较波形 同一时间长度内，数出每种波的振动次数。|数周期 竖线之间相隔一个周期。|比较频率 频率是单位时间内完成的振动次数。',i=>{
     marks.forEach(g=>g.visible=i===1)
     note.set(['相同的时间尺度','一个完整周期','f = 1 / T'][i])
   },{view:[.084,.135,1],extent:[[0,3.031,0]]})
 }
 if(k===113||k===115||k===119){
   const rodF=k===113,dual=k===115
   piece('fieldPlate',0,0,0,[1.27,.884,1])
   const B=plaque(dual?'0.20 T  ·  向里':'0.5 T  ·  向里',[0,2.773,.024],hi)
   const pole=rig(-1.705,0,.276)
   const txt=plaque('',[0,-2.773,.012],textInk)
   if(dual){
    for(let v of [-1,1]){
     brick(5.859,.139,.632,v>0?red:blue,0,v*1.867,.259)
     for(let j=-3;j<=3;j++)fixed(v>0?'+':'−',j*.815,v*1.87,.595,.203,.216,'#fff')
    }
    const E=rig()
    for(let j of [-1,1])vector([j*2.423,1.566,.283],[j*2.423,-1.43,.283],sky,E,.031)
    fixed('600 V/m',2.482,-.247,.436,1.051,.283,hi,root,'#edfbff')
    piece('proton',0,0,.183,.168,0,pole)
    broken([-2.871,0,.291],[2.842,0,.291],steel)
    const vec=[]
    for(let s of [-1,1]){
     const a=rig(0,0,0,1,0,pole)
     vector([0,s*.184,.184],[0,s*1.272,.184],s<0?red:blue,a,.037)
     fixed(s<0?'电场力':'磁场力',.833,s*1.083,.234,1.351,.362,s<0?oxide:hi,a)
     vec.push(a)
    }
    vector([.183,0,.179],[.93,0,.179],mint,pole,.036)
    return steps('入射 选择正电粒子沿水平方向向右入射。|电场力 匀强电场中向下的力为 qE。|平衡 洛伦兹力与电场力大小相等、方向相反。',n=>{
     vec.forEach((v,j)=>v.visible=n>j)
     txt.set(['直线运动','F电 = qE','qvB = qE'][n])
    },{view:[.136,.217,1],extent:[[0,-3.178,0],[0,3.282,0]],tween(i,f,t){pole.position.x=(i*t+f*(1-t)-1)*.974}})
   }
   for(let s of [-1,1]){
    rod([-2.615,s*1.304,.205],[2.744,s*1.304,.205],.078,steel)
    for(let x of [-2.626,2.735])piece('socket',x,s*1.304,.169,.759)
    if(!rodF)rod([-2.626,s*1.317,.23],[-2.626,s*.702,.23],.04,navy)
   }
   if(!rodF){piece('ohmic',-2.626,0,.232).rotation.z=PI/2;fixed('2 Ω',-2.05,.107,.307,.691,.333)}
   rod([0,1.58,.051],[0,-1.58,.051],.11,brass,pole)
   for(let s of [-1,1])piece('wireGrip',0,s*1.3,-.222,.554,0,pole)
   const force=vector([.186,0,.185],[1.44,0,.185],orange,pole,.039)
   const flow=vector([-.309,-1.08,.258],[-.309,.99,.258],blue,pole,.046)
   const desc=fixed(rodF?'安培力':'5 m/s',.811,.336,.226,1.364,.318,warm,pole)
   const mark=fixed(rodF?'0.20 m':'0.4 m',0,-1.973,.321,1.447,.368,hi,pole)
   if(rodF){flow.set([-.309,1.078,.258],[-.309,-.982,.258]);pole.position.x=0}
   return steps(rodF?'导线 有效长度就是处于磁场中的长度。|通电 电流方向与磁场垂直。|安培力 安培力的大小取决于磁场、电流和有效长度。':'闭合导轨 观察导体棒和电阻构成的闭合回路。|向右移动 棒长、速度和磁场方向两两垂直。|感应电流 先算动生电动势，再除以回路电阻。',i=>{
    flow.visible=i>=(rodF?1:2);force.visible=desc.visible=i>=(rodF?2:1)
    txt.set((rodF?['直导线','I = 2 A','F = BIL']:['导轨与电阻','E = BLv','I = E / R'])[i])
   },{view:[.154,.201,1],extent:[[0,3.42,0],[0,-3.451,0]],tween(i,f,t){if(!rodF)pole.position.x=-1.327+1.323*(i*t+f*(1-t))}})
 }
 if(k===116){
   piece('footplate',0,-1.973,0,[1.796,1.307,2.365])
   for(let j=-1;j<=1;j++)for(let q=-1;q<=1;q++)vector([-2.749,j*1.103,q*1.096],[2.782,j*1.103,q*1.096],blue,root,.032)
   const loop=rig()
   rod([0,-1.786,0],[0,1.838,0],.049,alloy)
   for(let j=0;j<4;j++)hoop(1.608,.046,j%2?tan:brass,0,0,(j-1.5)*.097,true,loop)
   disk(1.573,.019,amber,0,0,0,loop,true,ghost(.265))
   vector([0,0,0],[0,0,2.207],orange,loop,.041)
   const up=plaque('0.4 T',[0,2.623,0],hi)
   return steps('平行 线圈平面和蓝色磁感线平行。|试转线圈 橙色箭头表示平面的法线。|垂直 比较穿过线圈的有效面积。',n=>up.set(['平行  ·  0.4 T','倾斜 45°','垂直'][n]),{tween(i,f,t){loop.rotation.y=-(i*t+f*(1-t))*PI/4},view:[.414,.479,1],extent:[[0,3.087,0]]})
 }
 if(k===124){
   piece('circuitBoard')
   const leads=[]
   for(let v of [-1,1]){
    brick(.139,1.532,1.061,v<0?red:blue,v*.374,1.049,.035)
    wire([[v*.374,1.049,.056],[v*2.614,1.049,.056],[v*2.614,-.861,.056],[v*1.29,-.861,.056]],.049,v<0?navy:red)
    for(let j of [-1,0,1])leads.push([map(v<0?'+':'−',[v*.376,1.055+.526*j,.62],v<0?red:blue,.297),v])
   }
   // The two coil leads meet the axis at the first and last windings.
   coil([-1.316,-.861,.041],[1.316,-.861,.041],.614,tan,11,.057)
   for(let s of [-1,1])rod([1.316*s,-.861,.041],[1.316*s,-.247,.041],.051,tan)
   const current=vector([-.787,.062,.734],[.778,.062,.734],mint,root,.044)
   const notice=plaque('电场能',[0,2.831,0],hi)
   return steps('充满电 电容器带电量最大时，回路电流为零。|放电 电容器两端电压减小，磁场能增大。|电荷为零 理想电路总能量不变，此时能量存在哪里？',i=>{
    leads.forEach(([m],j)=>m.visible=i===0||i===1&&j%3===1)
    if(i)current.set([-i*.76,.082,.734],[i*.76,.082,.734])
    current.visible=i>0;notice.set(['电场能','能量转移','电容器不带电'][i])
   },{view:[.236,.239,1],extent:[[0,3.378,0]]})
 }
 const approach=k===117
 piece('footplate',0,-1.257,0,[2.008,1.049,1.259])
 const centre=approach?1.621:.425
 const g=rig(centre,0,0,1)
 for(let s of [-1,1]){
    piece('solenoidEnd',s*1.218,0,0,1,s>0?0:PI,g)
    brick(.287,.302,.919,steel,s*1.226,-1.004,0,.044,g)
 }
 coil([-1.145,0,0],[1.145,0,0],.745,tan,13,.055,g)
 if(approach){
   wire([[-1.145,.745,0],[-1.612,.745,0],[-1.612,-1.044,0],[1.617,-1.044,0],[1.617,.745,0],[1.144,.745,0]],.032,navy,g)
   const moving=rig(-2.421,0,0)
   for(let s of [-1,1]){
     brick(1.298,.869,.962,s===1?red:blue,s*.649,0,0,.051,moving)
     fixed(s>0?'N':'S',.651*s,0,.502,.733,.591,'#fff',moving)
   }
   const inwards=vector([-1.069,.866,0],[.961,.866,0],red,moving,.039)
   const flux=vector([1.031,1.319,0],[-1.323,1.319,0],blue,g,.053)
   const label=plaque('闭合线圈',[.572,2.152,0],hi)
   return steps('极性 观察磁铁靠近线圈的一端。|靠近 向右的磁通量增大。|感应磁场 感应磁场阻碍磁通量的增加。',i=>{inwards.visible=i===1;flux.visible=i===2;label.set(['N 极朝向线圈','向右靠近','感应磁场向左'][i])},{view:[-.563,.399,1],extent:[[0,2.671,0]],tween(i,f,t){moving.position.x=-2.432+.497*(i*t+f*(1-t))}})
 }
 piece('supply',-2.517,0,0,.911).rotation.z=PI/2
 wire([[-2.517,.797,0],[-2.517,1.198,0],[2.711,1.198,0],[2.711,.747,0],[1.57,.747,0]],.046,red)
 wire([[-2.517,-.769,0],[-2.517,-.843,0],[-1.145,-.843,0],[-1.145,.745,0],[-.715,.745,0]],.046,navy)
 const I=vector([1.63,1.536,0],[-1.135,1.536,0],blue)
 const emf=vector([1.15,-.985,1.211],[-1.129,-.985,1.211],orange,root,.052)
 const note=plaque('原电流',[0,2.448,0],hi)
 return steps('原电流 蓝色箭头表示通过线圈的电流方向。|电流减小 电流变化引起线圈的磁通量变化。|自感作用 橙色箭头表示自感电动势的方向。',i=>{
   I.set([1.576,1.642,0],[i?.493:-1.235,1.642,0]);emf.visible=i===2
   note.set(['通过线圈','电流变小','阻碍电流减小'][i])
 },{view:[.362,.263,1],extent:[[0,2.982,0]]})
}

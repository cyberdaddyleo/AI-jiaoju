import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'

export function dial(d,x,y,z,k=1,parent=d.root){
 const {piece,rig,fixed,rod,disk}=d
 const g=rig(x,y,z,k,0,parent)
 piece('watch',0,0,0,1,0,g)
 for(let i=0;i<12;i++){
   const a=PI*i/6
   fixed(String(i*5),.537*sin(a),.537*cos(a),.256,.248,.195,textInk,g)
 }
 const hand=rig(0,0,.267,1,0,g)
 rod([0,-.13,0],[0,.728,0],.025,red,hand)
 disk(.067,.06,orange,0,0,.319,g,true)
 return {g,set(t){hand.rotation.z=-PI*t/30}}
}
export function springScale(d,x,y,z,k=1,parent=d.root){
 const {piece,rig,fixed,rod,brick,coil,hoop}=d
 const g=rig(x,y,z,k,0,parent)
 piece('springBody',0,0,0,1,0,g)
 for(let i=0;i<=5;i++)fixed(i,.213,.998-.4*i,.382,.172,.224,textInk,g)
 const spring=coil([0,0,0],[0,-1,0],.066,brass,12,.013,g)
 spring.position.set(-.17,1,.361)
 const needle=brick(.336,.041,.037,red,-.058,1,.402,.009,g)
 const bar=rod([-.169,.987,.344],[-.169,-1.47,.344],.026,alloy,g)
 const hook=hoop(.102,.023,steel,-.169,-1.47,.344,true,g)
 const set=v=>{
  const l=.4*v
  spring.scale.y=.018+l;needle.position.y=1-l;hook.position.y=-1.371-.241*v
  d.segment(bar,[-.169,1-l,.344],[-.169,hook.position.y+.083,.344])
 }
 set(0)
 return {g,set}
}
export function weigh(d,x,y,z,k=1,parent=d.root){
 const g=d.rig(x,y,z,k,0,parent);d.piece('scale',0,0,0,1,0,g)
 const score=d.fixed('0.0 g',0,-.31,1.681,1.482,.304,'#64f1d4',g)
 const set=s=>score.set(s+' g')
 return {g,set,display:score}
}
export function pendulum(d,idx){
 const {piece,rig,rod,ball,disk,wire,plaque,fixed,steps}=d
 piece('footplate',-.191,0,0,[1.592,1,1.038])
 const timer=dial(d,1.502,1.68,.34,1.069)
 piece('bearing',1.494,0,.323)
 rod([1.48,.159,.31],[1.48,1.203,.31],.071,steel)
 piece('bearing',-2.592,.012,-.398)
 rod([-2.592,.151,-.398],[-2.592,3.736,-.398],.06,steel)
 rod([-2.766,3.633,-.398],[-.65,3.633,-.398],.062,alloy)
 for(const u of [-2.592,-1.163])piece('cleat',u,3.633,-.398,.797)
 rod([-1.163,3.633,-.398],[-1.163,3.633,.17],.055,navy)
 const arm=rig(-1.163,3.633,.17)
 rod([0,0,0],[0,-2.997,0],.016,navy,arm)
 disk(.147,.097,brass,0,-2.781,0,arm)
 ball(.306,blue,0,-2.997,0,arm,{metalness:.366})
 d.broken([-1.163,3.633,.096],[-1.163,.654,.096],steel)
 const lbl=plaque('1 次',[1.55,3.426,.214],hi)
 const read=fixed('',1.496,.306,.608,2.031,.32,textInk)
 let len=1,amp=.146
 const g=idx===128?PI*PI:9.8
 function paint(t){
   const per=2*PI*sqrt(len/g)
   arm.rotation.z=amp*cos(t*2*PI/per)
   timer.set(t)
 }
 let time=0
 const settings={view:[.072,.145,1],extent:[[-2.842,0,0],[2.822,3.998,0]],ms:1.51}
 const nav=idx===1?'单次 测一次完整往返，起止点与运动方向都要一致。|累积 连续测量多次，再除以完整往返次数。|比误差 计时误差相近时，总时间越长相对误差越小。':'量摆长 从悬点量到摆球球心。|小角度 用较小的角度释放，取多次平均周期。|算周期 用总用时除以完整振动次数。'
 return steps(nav,i=>{
   const count=idx===1?[1,10,20][i]:20
   len=1;amp=i===1?.104:.163
   arm.scale.y=len;arm.children[2].scale.y=.306/len
   const per=2*PI*sqrt(len/g)
   lbl.set(count+' 次  ·  '+(idx===128?'40.0':dig(per*count,2))+' s')
   read.set(i===2&&idx===128?'T = 40.0 s / 20':'L = '+dig(len)+' m')
   time=per*count
   paint(time)
 },{...settings,tween(i,from,t){paint(time-(1-t)*min(1,round(time/(2*PI*sqrt(len/g))))*2*PI*sqrt(len/g))}})
}
export async function scales(c,idx){
 const d=await desk(c,'hardware wetlab metrology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(idx===1||idx===128)return pendulum(d,idx)
 if(idx===0){
   piece('ruler',0,-.111,0)
   for(let i=0;i<8;i++)fixed(i,i-3.5,-.221,.078,.367,.431,textInk)
   fixed('cm',-2.99,-.392,.052,.438,.211,textInk)
   const x1=1.2-3.5,x2=5.65-3.5
   piece('oakBox',(x1+x2)/2,.414,-.55,[(x2-x1)/1.582,1.626,.873])
   const L=broken([x1,.331,.13],[x1,1.881,.13],blue,root,.14,.023),R=broken([x2,.331,.13],[x2,1.881,.13],orange,root,.14,.023)
   const a=plaque('1.20 cm',[x1,2.075,0],hi),z=plaque('5.65 cm',[x2,2.075,0],warm)
   const dist=vector([x1,1.799,.147],[x2,1.799,.147],mint,root,.035)
   return steps('起点 木块左端和零刻线并不重合。|末端 根据最小分度，再估读一位。|作差 两个端点都要保留到相同的小数位。',i=>{z.visible=R.visible=i>0;dist.visible=i===2},{view:[0,.104,1],extent:[[0,2.227,0],[0,-1,0]],links:[L,R,dist]})
 }
 if(idx===2){
   const meter=weigh(d,-1.2,.586,0)
   const load=piece('massGram',-1.197,.606,0,1.216)
   const h=plaque('',[-1.166,2.527,0],hi),marks=[]
   for(let i=0;i<3;i++){
    const x=1.288+i*.785
    brick(.666,2.143,.147,0xc6d9e8,x,1.185,.014)
    const g=rig(x,.66,.171);brick(.599,.385,.226,orange,0,0,0,.031,g);marks.push(g)
    fixed(i+1,x,-.003,.191,.514,.278)
    fixed('+2',0,0,.121,.468,.319,'white',g)
   }
   fixed('示值偏差 / g',2.076,2.55,.113,2.329,.337)
   return steps('空秤 未放物体，观察显示窗是否归零。|放砝码 用标称 50 克的砝码比较示值。|重复三次 同方向、同大小的偏差能靠平均抵消吗？',i=>{
    const used=i!==0
    meter.set(used?'52.0':'2.0');load.visible=used;h.set(used?'标准质量 50 g':'未放物体')
    marks.forEach((v,j)=>v.visible=i===2||!j)
   },{view:[.087,.311,1],extent:[[0,3.102,0]]})
 }
 if(idx===3){
   piece('benchBalance')
   piece('oakBox',-1.981,.71,0,.782)
   piece('massGram',1.751,.699,.01,1)
   piece('massGram',2.419,.697,.012,.554)
   const slider=piece('sliderMass',-1.75+.7*2.4,.012,.348,1)
   for(let i=0;i<=5;i++)fixed(i,-1.75+.7*i,-.181,.298,.187,.207,textInk)
   const marks=[plaque('待测物',[-2.04,1.731,0],hi),plaque('50 g ＋ 10 g',[1.972,1.837,0],warm),plaque('左缘 2.4 g',[-.051,-.626,.657],wet)]
   return steps('左物 检查指针是否对准分度盘中央。|右码 把右盘砝码的质量相加。|游码 读游码左缘对应的刻度，再与砝码质量相加。',n=>marks.forEach((o,i)=>o.visible=i<=n),{links:[marks[0],marks[1],[slider,marks[2]]],view:[.019,.138,1],extent:[[0,2.196,0]]})
 }
 if(idx===4||idx===5){
   const salt=idx===5
   const meter=weigh(d,-1.774,.594,0,1)
   const left=salt?vial(-1.753,.625,-.029,.916,2.281,.689,sky,root,20):null
   const height=3.629,k=height*.83/60,base=.304+height*.07
   const glass=vial(1.784,.298,0,.623,height,0,sky,root,60)
   disk(.956,.244,navy,1.784,.143,0)
   disk(.899,.097,alloy,1.784,.253,0)
   for(let n=0;n<=6;n++)fixed(10*n,1.756,base+k*n*10,.73,.372,.238,textInk)
   const stone=salt?null:meshRock(d)
   const label=plaque('30 mL',[2.949,1.92,0],hi)
   const str=broken([1.911,0,.667],[2.926,0,.667],orange)
   const flag=plaque(salt?'95 g':'54 g',[-1.73,salt?3.432:2.314,.1],warm)
   function set(i){
     const x=salt?i===0?0:40:i===2?50:30
     meter.set(salt?i===0?95:51:54)
     label.set(x?x+' mL':'空量筒',[2.934,base+k*x,.184]);str.position.y=base+k*x
     glass.set(x?.07+.83*x/60:0)
     if(salt){left.set(i?.282:.689);flag.set(i===0?'95 g':'51 g')}
     else{
       stone.position.set(i===2?1.784:-1.761,i===2?1.322:1.025,0)
       stone.rotation.z=i===2?0:PI/2;meter.set(i===2?0:54)
       flag.visible=i!==2
     }
   }
   const nav=salt?'称总重 盐水和杯子一起称量。|倒入量筒 读出倒进量筒的盐水体积。|称剩余 前后质量之差对应量筒中的盐水。':'称质量 石块干燥时称量。|读水面 视线与水面齐平，先读初始体积。|浸没 体积增量就是不吸水石块的体积。'
   return steps(nav,set,{view:[.084,.17,1],links:[meter.g,glass.g,stone]})
 }
 if(idx===6){
   piece('footplate',0,0,0,[1.594,.927,1.034])
   const plates=[]
   for(let i=0;i<10;i++)plates.push(brick(2.56,.226,1.514,i%2===0?sky:blue,1.592,.132+i*.25,0,.033))
   const thin=brick(2.57,.2,1.514,orange,-1.59,.123,0)
   const larger=plaque('1 μm',[1.582,3.146,.221],hi)
   const rest=plaque('80 nm',[-1.588,.91,0],warm)
   return steps('薄膜 橙色薄膜的厚度是 80 纳米。|叠层 右边每层代表 100 纳米。|统一单位 比较前，把微米与纳米换成相同单位。',i=>{
    larger.set(i===2?'1000 nm':i===1?'每层 100 nm':'1 μm')
    for(const [j,v] of plates.entries())v.position.y=.132+j*(i===1?.324:.25)
    larger.position.y=i===1?3.696:3.072
   },{view:[.286,.298,1],extent:[[0,3.944,.2]],links:[thin,plates]})
 }
 if(idx===7){
   const body=piece('thermos',-1.453,.021,.05)
   const lid=piece('thermosCap',-1.453,2.521,0)
   const liner=brick(.382,2.939,1.428,0xf0bf5e,1.273,1.593,0)
   const sheet=brick(.139,2.979,1.526,steel,.996,1.601,0)
   const skin=brick(.139,2.979,1.526,alloy,1.51,1.601,0)
   const p=plaque('隔热层',[1.624,3.657,0],hi)
   const arrows=[1,1.6,2.2].map(y=>vector([.318,y,.29],[2.868,y,.29],red,root,.051))
   return steps('杯壁 对照右侧放大的夹层结构。|热流 温差相同时，观察向外传热的快慢。|换材料 选择导热能力较弱的夹层，比较热流箭头。',n=>{
    arrows.forEach(v=>{v.visible=n>0;v.scale.x=n===2?.705:1})
    lid.position.y=n===0?3.018:2.521;p.set(['夹层结构','热流较大','热流较小'][n]);liner.material.color.set(n===2?mint:amber)
   },{view:[.383,.304,1],extent:[[0,3.997,0]],links:[body,skin,liner]})
 }
 if(idx===11){
   piece('footplate',0,0,0,[1.388,.987,1])
   piece('bearing',-1.871,.023,-.334)
   rod([-1.871,.225,-.334],[-1.871,5.372,-.334],.064,steel)
   rod([-1.928,5.205,-.343],[.281,5.205,-.343],.06,steel)
   piece('cleat',-1.877,5.21,-.349)
   rod([0,5.205,-.312],[0,5.205,.169],.044,navy)
   const scale=springScale(d,0,3.713,0)
   const m=piece('massGram',-.173,.162,.344,1.352)
   const tip=plaque('300 g',[1.383,1.131,0],warm)
   const hook=hoop(.124,.023,steel,-.169,1.262,.342,true)
   const mark=plaque('0 N',[1.191,4.731,.327],hi)
   const no=plaque('2 N 量程',[1.503,3.262,.28],oxide)
   return steps('调零 竖直放置，空载时指针对准零刻线。|估大小 用 G = mg 预估，先排除量程不足的仪器。|挂到量程内 在 5 N 量程的测力计上观察指针。',i=>{
     const on=i===2;scale.set(on?3:0)
     mark.set(on?'3 N':'0 N',[1.197,on?3.521:4.731,.397])
     tip.set(on?'300 g':i?'0.30 kg':'300 g')
     m.position.x=hook.position.x=on?-.169:1.55
     m.position.y=on?.466:.033;hook.position.y=on?1.591:1.148
     no.visible=i===1
   },{view:[.11,.137,1],extent:[[2.682,1,0]]})
 }
}
export function meshRock(d){
 const shape=new d.T.SphereGeometry(1,10,7).scale(.538,.948,.538),m=d.mesh(shape,steel,0,0,0,d.root,{roughness:.681,flatShading:true})
 m.rotation.set(0,.39,0);return m
}

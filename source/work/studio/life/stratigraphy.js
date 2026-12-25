import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
const instructions={
 8:'浅部 地壳与地幔间有一处地震波突变界面。|深部 横波在这里消失，纵波速度骤降。|刚性层 地壳和上地幔顶部组成一个刚性整体。',
 9:'第一块 熔岩在地表快速冷却，保留了部分气孔。|第二块 沙粒经压实和胶结，层理较清晰。|第三块 石灰岩在高温等条件下重结晶。',
 10:'拱起 查看标志层弯曲方向和层序。|下弯 观察中部保留了哪些岩层。|错断 沿相同颜色的岩层追踪断面两侧。',
 68:'海岸轮廓 两块陆地的轮廓大致相合。|比对岩层 比较两岸古老岩层的类型和时代。|比对化石 两地出现相似的古陆生动物化石。',
 69:'近岸 海底坡度小，水深缓慢增加。|坡折 接近 150 米处，剖面坡度改变。|深海 经过陡坡后到达数千米深海底。',
 109:'岩层 先沉积成层，颜色标示不同层次。|侵入 追踪深色岩脉切过的岩层。|判断 穿入另一岩层的岩脉形成更晚。',
 110:'看地表 中部低、两侧高，地貌上是谷地。|追岩层 地表起伏和岩层弯曲方向相同吗？|比年龄 未倒转时，中心较老是背斜的证据。',
 111:'标志层 先找到橙色的标志层。|裂面 有裂隙并不一定有位移。|错开 裂面两侧的标志层高度不同。',
 112:'裂隙 岩石在原处产生裂隙。|原地破碎 碎块仍留在原来的位置。|迁移 若碎屑又被水带走，就发生了搬运。',
 113:'早期 先观察较宽的旧河床。|下切 河流下切，旧河床留在较高处。|多级阶地 平台上的砾石提示这里曾是河床。',
 114:'山谷 山区河道狭窄且坡陡。|山口 离开山口后比降变缓，挟沙能力减弱。|平原 砾石、沙和细泥由近及远逐渐变细。',
 115:'谷形 观察宽阔的谷底与陡峭的两壁。|作用过程 冰体对谷底和谷壁都有侵蚀作用。|物质证据 两侧冰碛物常由大小混杂的碎屑组成。'
}
export async function stratigraphy(c,k){
 const d=await desk(c,'survey expedition volcanic')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const notes=instructions[k]
 if(k===8){
  return showcase(d,notes,(g,i)=>{
    const shell=['内核','外核','地幔','上地幔顶部','地壳']
    const radii=[0,.33,.961,1.521,1.664,1.813]
    const colors=[0xffcc4d,0xe55322,0xd68e54,0xa5a763,0x388179]
    const center=rig(-1.297,0,-.154,1,0,g)
    for(let j=0;j<5;j++){
      const r=radii[j+1],a=radii[j]
      const sides=i===2&&j>=3?mint:colors[j]
      mesh(new T.RingGeometry(a,r,108,1),sides,0,0,.006,center,{side:T.DoubleSide})
      mesh(new T.SphereGeometry(r,64,36,PI,PI),sides,0,0,-.007,center,{side:T.DoubleSide})
    }
    const h=radii[[4,2,3][i]]
    hoop(h,.035,white,0,0,.032,true,center)
    const meta=i===0?['地壳','地幔']:i===1?['地幔','外核']:['地壳','上地幔顶部']
    const targets=i===0?[1.739,1.212]:i===1?[1.269,.758]:[1.729,1.589]
    for(let j=0;j<2;j++){
     const u=j===0?.401:-.412,x=-1.297+targets[j]*cos(u),y=targets[j]*sin(u)
     ball(.067,white,x,y,.101,g)
     rod([x,y,.082],[1.485,y*1.063,.25],.02,navy,g)
     flag(d,g,meta[j],2.141,y*1.063,.304,2.241)
    }
    return {title:['地壳底面 · 浅部已放大','约 2 900 km · 地幔与外核之间','岩石圈 · 厚度示意'][i]}
  })
 }
 if(k===9)return museum(d,notes,[['玄武岩 · 气孔',['biRock']],['砂岩 · 层理',['sStone']],['大理岩 · 重结晶',['marble']]])
 if(k===10||k===110||k===109||k===111)return tectonic(d,k,notes)
 if(k===68)return showcase(d,notes,(g,i)=>{
   const r=i===0?.733:1.103
   for(let s of [-1,1]){
     const shape=[[s*1.736,-1.471],[s*1.736,1.494],...range(38,n=>[.459*sin(n*.174)+.147*cos(n*.394),1.494-n/37*2.965])]
     for(let [t,y,col]of [[.282,-.428,0x8a6045],[.218,-.182,i?orange:0xc07945],[.211,.034,meadow]]){
      poly(shape,t,col,s*r,y,0,g).rotation.x=-PI/2
     }
     if(i>0){
      for(let j=0;j<3;j++)rod([s*(r+.242),.184,-.447+.272*j],[s*(r+1.791),.173,-.665+.272*j],.056,j===1?rusty:amber,g)
     }
     if(i===2)piece('imprint',(r+.858)*s,.172,.684,.914,.319,g)
   }
   if(i)broken([-.984,.246,-.178],[.984,.246,-.178],orange,g,.162,.033)
   return {title:['两岸轮廓 · 形状示意','同一时期的地层','古陆生动物化石'][i]}
 },{pitch:.83,yaw:.031})
 if(k===69)return showcase(d,notes,(g,i)=>{
   const H=x=>x< -2.71?.809:x<-.771?.504-.154*(x+2.71):x<.51?.205-(x+.771)*1.469:-1.676+.038*sin(13*x)
   section(d,g,H,{base:-2.19,depth:1.832,shade:x=>x< -2.707?meadow:sand})
   flood(d,g,6.225,1.881,.556,-2.189)
   const x=[-1.914,-.775,1.774][i],y=H(x)
   ball(.081,orange,x,y,1.041,g)
   vector([x,1.232,1.08],[x,y+.143,1.056],orange,g,.041)
   flag(d,g,['近岸','约 150 m','数千米'][i],x,1.509,1.046,2.046)
   return {title:'海底地形 · 深度按分段比例示意'}
 },{pitch:.288,yaw:.161})
 if(k===112)return showcase(d,notes,(g,i)=>{
   bed(d,g,5.747,2.763,sand)
   if(!i){
    piece('boulder',-.847,.011,0,2.221,.29,g)
    for(let s of [-1,1])vector([-.814+s*1.147,.932,0],[-.874+s*1.728,.932,0],orange,g,.043)
   }else{
    for(let n=0;n<19;n++){
     const x=-.796+.796*cos(n*2.4)*sqrt(n/19),z=.732*sin(n*2.4)*sqrt(n/19),f=.209+.328/(1+.36*n)
     piece('boulder',x+(i===2&&n%2?2.131:0),.021,z,f*2.033,n,g)
    }
    if(i===2){
      for(let j=0;j<4;j++)tube(range(32,n=>[-2.71+n/31*5.422,.034,j*.215+.143*cos(n*.332+j)]),.083,river,g)
      vector([.09,.883,.394],[2.076,.883,.394],river,g,.054)
    }
   }
   return {title:['冷热变化 · 岩石开裂','风化碎屑 · 原地','水流搬运 · 对比'][i]}
 },{pitch:.442})
 if(k===114)return fan(d,notes)
 const ice=k===115
 return showcase(d,notes,(g,i)=>{
   const H=x=>ice?2.316-2.114*ridge(x,1.931,.211)+.074*sin(x*4.117):1.812-.476*(ridge(x,2.723,.035)+(i>=1?1.298*ridge(x,1.736,.044):0)+(i>=2?1.223*ridge(x,.784,.041):0))
   const low=H(0)
   section(d,g,H,{depth:3.573,shade:ice?0x9cabbb:0x9eaf56,base:-.481,layers:(x,t)=>-.481+t*2.83})
   if(ice&&i===1){
     const s=[...range(72,j=>{const x=3.613*(j/71-.5);return [x,H(x)]}),[1.807,1.658],[0,1.814],[-1.807,1.653]]
     poly(s,3.59,0x71d5ed,0,0,0,g,ghost(.694))
   }else if(!ice){
     brick([4.94,3.091,1.335][i],.133,3.637,river,0,low+.076,0,.027,g)
     vector([0,low+.216,-1.119],[0,low+.216,.696],white,g,.041)
   }
   if(i===2)for(let t=0;t<(ice?1:2);t++)for(let s of [-1,1])for(let j=0;j<13;j++){
     const x=(ice?1.35:t?2.16:1.194)*s+.17*sin(7*j),z=3.121*(j/12-.5)
     piece('boulder',x,H(x),z,(ice?.157:.113)+.077*cos(j*3.734),j,g)
   }
   return {title:ice?['U 形谷 · 剖面','冰川侵蚀 · 示意','冰碛物'][i]:['初始河床','下切后','阶地与旧河床砾石'][i]}
 },{pitch:.402,yaw:iYaw(k)})
}
const iYaw=k=>k===115?.113:-.163
const rusty=0xa75b33
function tectonic(d,k,script){
 const {rig,rod,brick,piece,poly,vector,broken,box}=d
 return showcase(d,script,(g,i)=>{
  const fault=k===111||k===10&&i===2,pierce=k===109,uplift=k===10&&i!==2?i===1?-1:1:k===110?1:0
  const low=k===110
  const move=fault&&i===2?.717:0
  const levels=[0x8c6240,0xcb8e54,0x985536,0xf7bb58,0xd27445,0x7d9b57,0xc4c780]
  const arc=x=>uplift*.935*exp(-.388*x*x)
  const form=x=>low?1.562-.388*exp(-.791*x*x):1.714+(uplift?.76:0)*arc(x)+(x<0&&fault?move:0)
  const height=(x,t)=>-1.107+t*3.16+arc(x)+(x<0&&fault?move:0)
  const n=fault&&i?2:1
  for(let j=0;j<n;j++){
    const shift=j===0&&n===2?move:0
    const x=j*3.037-3.027
    section(d,g,form,{w:n===1?6.083:2.996,depth:2.472,left:x,base:-1.107+shift,layers:height,levels,shade:meadow})
  }
  if(low&&i)for(let j=0;j<2;j++){
    const x=j===0?0:2.234,y=min(form(x)-.126,height(x,.481))
    vector([x,y+.681,1.48],[x,y+.109,1.47],navy,g,.039)
    if(i===2)flag(d,g,j?'较新':'较老',x,y+1.026,1.477,1.421)
  }
  if(pierce&&i){
    const p=[[-.972,-1.101],[-.432,.456],[.07,.917],[.489,1.717],[.856,1.717],[.244,.709],[-.147,.237],[-.563,-1.101]]
    poly(p,2.501,0x364c59,0,0,0,g)
    if(i===2)vector([-2.412,1.203,1.374],[-.267,.733,1.374],white,g,.051)
  }
  if(fault&&i===2){
    for(let j of [-1,1])vector([j*.467,.578+j*.575,1.372],[j*.467,.578-j*.575,1.372],white,g,.052)
  }
  return {title:({10:['背斜 · 岩层拱起','向斜 · 岩层下弯','断层 · 两侧错动'],109:['沉积层','岩脉侵入','切割关系'],110:['地形与地层','中心岩层向上拱','地层相对年龄'],111:['连续标志层','裂隙 · 未见明显错动','断层 · 标志层错开']})[k][i]}
 },{pitch:.212,yaw:.173})
}
function fan(d,script){
 const {piece,rod,vector}=d
 return showcase(d,script,(g,i)=>{
   const spread=(x,z)=>max(0,z+.36)>abs(x)*.893
   const f=relief(d,g,(x,z)=>.166+2.07*ridge(z+2.027,1.731,.304)*(1-.627*hill(x,0,.341))+.051*cos(z*2.1)+.066*rough(x,z),{h:4.253,tone:(x,z,y)=>y>1?granite:y>.601?0x9d894a:i===2&&spread(x,z)?sand:meadow})
   f.plot(t=>[0,2.052*(t-1)],.097,river)
   if(i)for(let j=-3;j<=3;j++)f.plot(t=>[t*t*j*.51,t*2.065],.032,cove)
   if(i===2)for(let j=0;j<77;j++){
     const z=.492+1.458*j/76,x=.875*z*cos(j*2.392)
     place(d,g,f,'boulder',x,z,.202/(z*2.16),j)
   }
   return {title:['谷口','河流分汊','冲积扇 · 近粗远细'][i]}
 },{pitch:.732,yaw:-.083})
}

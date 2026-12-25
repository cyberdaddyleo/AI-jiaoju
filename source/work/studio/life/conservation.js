import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
import {terrain} from './glassAtlas.js'
import {kit,port,dairy,wayTown,rails,road,pasture,basin,irrigate} from './locality.js'
const notes={
 21:'海上云系 观察低压中心附近的螺旋云带。|沟谷 夹带泥沙和石块的水流沿沟谷运动。|山坡 滑体沿滑动面整体向下移动。',
 22:'致灾强度 其他条件相近时，比较短时降水的差异。|受影响对象 同一洪泛区内，暴露的人口和资产增加。|防灾能力 疏通排水通道有利于减轻内涝。',
 55:'调水 连接水源区与需水区。|输气 通过管道连接气田与消费地。|输电 发电站和用电地之间架设电力线路。',
 56:'生态补偿 受益区可以为上游保护提供资金支持。|水库调度 多座水库协调下泄时间与流量。|共同监测 上下游在交界处按相同口径记录数据。',
 57:'耕作层 耕地的数量和质量都影响粮食安全。|原料来源 拓展产区并加强回收利用。|清洁电力 优化能源结构并提高设备效率。',
 102:'渔获组成 比较大鱼与幼鱼的相对数量。|连续变化 观察幼鱼比例和成鱼数量怎样变。|资源恢复 保护繁殖群体并给幼鱼生长时间。',
 149:'水源地 找到相对富水的流域。|需水地 另一流域的需求与本地可用量不匹配。|跨流域 把部分可调水量引向缺水地区。',
 150:'草地 草地生长有一定恢复速度。|压力增加 放牧压力持续高于草地的恢复能力。|长期变化 地表覆盖度下降，风蚀可能加剧。',
 151:'水源保护 上游为保护水源承担发展成本。|下游受益 清洁水源向下游流动。|补偿方向 资金支持可从受益地区流向保护地区。',
 152:'同样面积 两块农田面积相同。|水土条件 比较土壤肥力与灌溉保障程度。|产能 除面积外，耕地质量也影响生产能力。',
 153:'原值 以单位排放和总产值都为 100 作为基期。|分开看 单位排放减 10%，总产值增 20%。|合起来看 总量指数取两个相对变化的乘积。',
 158:'淹水深度 两地的淹水深度相同。|暴露度 对照受影响的人口和资产数量。|潜在损失 结合淹水强度和暴露程度做出判断。'
}
export async function conservation(c,k){
 const d=await desk(c,kit+' instrument')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=notes[k]
 if([21,22,158].includes(k))return hazards(d,k,script)
 if([55,56,149,151].includes(k))return links(d,k,script)
 if(k===153)return showcase(d,script,(g,i)=>{
   const table=i===2?[90,120,108]:i===1?[90,120]:[100,100,100]
   for(let j=0;j<3;j++){
     const x=(j-1)*1.912,h=table[j]*.023
     if(table[j]!=null){
      brick(1.141,h,.641,[mint,blue,orange][j],x,h/2,0,.061,g)
      flag(d,g,String(table[j]),x,h+.331,.034,1.431)
     }
     flag(d,g,['单位排放','总产值','总排放'][j],x,-.421,.05,1.628)
   }
   broken([-2.847,2.3,.365],[2.791,2.3,.365],navy,g,.133)
   return {title:['基期指数 = 100','指数 · 90 与 120','0.90 × 1.20 = 1.08'][i]}
 },{pitch:.146,yaw:.091})
 if(k===102)return showcase(d,script,(g,i)=>{
   const small=i===1?13:i===2?7:5
   const large=i===1?2:i===2?3:5
   brick(6.746,3.692,.24,0x368fb5,0,.42,-.665,.086,g)
   for(let j=0;j<small;j++)piece('coastFish',(j%7-3.11)*.911,-.822+.554*floor(j/7),0,.503,.114,g)
   for(let j=0;j<large;j++)piece('coastFish',(j%3-1)*2.061,.364+.886*floor(j/3),0,1.16,-.217,g)
   if(i===2){
     for(let j=0;j<12;j++)rod([-3.191+j*.561,.047,.328],[-3.198+j*.561,-1.224,.328],.011,white,g,ghost(.383))
     for(let j=0;j<3;j++)rod([-3.196,-.557*j,.328],[3.191,-.557*j,.328],.02,white,g,ghost(.463))
     flag(d,g,'减少幼鱼误捕',0,-1.826,0,3.062)
   }
   return {title:['早期渔获 · 组成示意','近期渔获 · 幼鱼增多','恢复阶段 · 限捕示意'][i]}
 })
 return showcase(d,script,(g,i)=>{
   if(k===57){
    if(!i){
      irrigate(d,g,2,true)
      vector([-.841,.226,1.723],[-.841,-.12,1.723],amber,g,.044)
    }else if(i===1){
      bed(d,g)
      piece('foundry',.426,.069,-.374,.921,0,g)
      for(let j=0;j<10;j++)piece('biRock',-2.092+.454*cos(j*2.39),.031,.912*sin(j*2.399),.338,j,g)
      for(let j=0;j<3;j++)rod([-1.933,.505,j-.881],[-1.182,.772,.061],.049,orange,g)
      for(let j=0;j<6;j++)disk(.184,.144,steel,2.172,.112+j*.145,.784,g)
      vector([2.151,1.177,.717],[1.102,1.276,.717],mint,g,.038)
    }else{
      bed(d,g)
      for(let a of [-1.966,-.612])piece('turbine',a,.043,a*.29,.751+a*.041,.116,g)
      piece('foundry',1.546,.046,.166,1.028,0,g)
    }
    return {title:['耕地保护与灌排','多来源与回收','清洁供电与效率'][i]}
   }
   if(k===152){
     for(let j=0;j<2;j++){
       const a=rig((j*2-1)*1.59,0,0,1,0,g)
       bed(d,a,2.914,2.74,i===0?meadow:j?sand:0x669635)
       if(i){
         piece(j?'dryBed':i===1?'paddy':'wheat',0,.019,0,1.077,0,a)
         if(j===0)brick(.191,.174,2.666,river,-1.294,.032,0,.029,a)
       }
       flag(d,a,i===0?'1 公顷':j?'乙 · 缺水':'甲 · 灌溉',0,-.342,1.848,2.176).rotation.x=-.451
     }
     return {title:'面积相同 · 示意'}
   }
   bed(d,g,6.051,3.578,[0x8ec945,0xc0b450,0xd19345][i])
   for(let j=0;j<[43,23,4][i];j++)spray(d,g,2.782*cos(j*2.436),.039,1.631*sin(j*2.734),[.924,.492,.21][i],0x789c39,6)
   for(let j=0;j<(!i?2:6);j++)piece('dairy',(j%3-1)*1.813,.101,(floor(j/3)-.5)*1.677,.688,j%2?.217:-.109,g)
   if(i===2)for(let s=0;s<3;s++)vector([-.973,1.376,s-.809],[1.731,1.376,s-.809],sand,g,.037)
   return {title:['植被覆盖较高','超载放牧','植被稀疏 · 荒漠化风险'][i]}
 },{pitch:.486,yaw:k===152?0:.168})
}
function links(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
    if(k===56||k===151){
      if(k===56&&i===1){
       basin(d,g,'canyon',2)
       return {title:'多库联合调度'}
      }
      const f=relief(d,g,(x,z)=>.156+(.764-.195*x)*ridge(x+2.561,1.60,.596)*(.811-.45*hill(z,0,.479))-.117*hill(z,0,.367))
      f.plot(t=>[f.X(t),.116*cos(t*6)],.168,river)
      for(let j=0;j<22;j++)place(d,g,f,'larch',-2.657+1.682*(j*5%22)/22,j%2?-.492-.917*abs(cos(j)):.491+1.124*abs(sin(j)),.502+.226*cos(j))
      place(d,g,f,'metropolis',1.825,-.236,.803,-.128)
      if(k===56&&i===2){
       place(d,g,f,'ranger',-.376,.446,.762,-.353)
       place(d,g,f,'ranger',.379,.466,.806,.276)
       place(d,g,f,'gauging',.015,.093,.816)
      }else{
        vector([-1.242,1.227,.541],[1.698,.619,.547],blue,g,.053)
        if(k===56||i===2){
          vector([1.453,2.139,.59],[-1.939,2.139,.59],amber,g,.044)
          flag(d,g,'生态补偿',0,2.594,.723,1.876,warm)
        }
      }
      return {title:k===56?i===2?'共同监测':'上游保护与下游受益':['上游 · 水源涵养','水流方向','生态补偿方向'][i]}
    }
    const water=k===149||i===0
    bed(d,g)
    piece('metropolis',1.858,.042,-.301,.883,0,g)
    if(water){
     brick(1.162,.141,3.452,cove,-1.781,.034,-.002,.124,g)
     piece('dam',-1.78,.052,-.386,.646,.182,g)
     if(k===55||i===2){
      brick(3.961,.126,.367,river,.025,.057,.783,.029,g)
      vector([-1.157,.25,.761],[1.304,.252,.763],white,g,.043)
     }else flag(d,g,i?'需水区':'水源区',i?1.817:-1.617,i?2.189:1.659,0,1.871)
    }else if(i===1){
      piece('tanks',-1.58,.052,.024,.958,0,g)
      for(let j=0;j<2;j++){
       const z=.897+.367*j
       rod([-1.924,.187,z],[1.893,.187,z],.112,steel,g)
       for(let t=-3;t<=3;t++)rod([.457*t,.187,z],[.457*t+.073,.187,z],.127,amber,g)
      }
      vector([-1.216,1.011,.978],[1.162,1.012,.978],orange,g,.039)
    }else{
      piece('turbine',-2.11,.051,-.033,.633,0,g)
      for(let j of [-1,0,1])piece('voltage',1.117*j,.047,.717,.532,0,g)
      for(let s of [-1,1])tube(range(29,t=>[-1.117+t*2.234/28+.38*s,1.139-.12*abs(sin(t*PI/14)),.723]),.012,steel,g)
    }
    return {title:(k===55?['调水','输气','输电']:['相对富水','需水集中','跨流域水资源调配'])[i]}
 },{pitch:.413,yaw:-.129})
}
function hazards(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
   if(k===21){
    if(!i){
      const a=rig(0,0,0,1,0,g)
      bed(d,a,5.93,4.416,0x2373a7)
      const clouds=d.series('raincloud',84,a)
      for(let j=0;j<84;j++){
        const t=2*PI*(j%3)/3+j/84*4.047,r=.246+1.857*j/84
        clouds.addPart(r*cos(t),.222,r*sin(t),.244+.052*sin(j),t)
      }
      clouds.build()
      a.rotation.x=.774
    }else if(i===1){
      const f=relief(d,g,(x,z)=>.145+(.691-z*.296)*1.62*(1-.553*hill(x,0,.866))+.395*(1-hill(x,0,1.073))+rough(x,z),{tone:granite})
      f.plot(u=>[.114*cos(u*5.61),f.Y(u)],.221,loam,52,.143)
      for(let j=0;j<21;j++)place(d,g,f,'boulder',.254*cos(j*2.396),1.731*(j/10-.989),.317,j).position.y+=.241
      showers(d,g,0,2.736,-.677,1.007,19)
    }else{
      section(d,g,x=>.177+2.059*ridge(x+2.976,2.089,.523),{base:-.472,depth:2.596})
      const slide=rig(.49,.838,0,1,0,g);slide.rotation.z=-.429
      brick(2.811,.758,2.617,sand,0,0,0,.113,slide)
      brick(2.821,.09,2.646,meadow,0,.4,0,.041,slide)
      for(let j of [-1,0,1])piece('larch',.81*j,.427,.423*cos(j*2.61),.683,0,slide)
      vector([-.269,.924,1.409],[1.626,.087,1.419],white,g,.052)
    }
    return {title:['热带海面 · 螺旋云系','泥石流 · 沟谷','滑坡 · 整体滑动'][i]}
   }
   for(let j=0;j<2;j++){
     const a=rig((j-.5)*3.401,0,0,1,0,g)
     bed(d,a,3.165,2.896)
     const city=k===158?!j:!!(j&&i)
     if(k===22&&i===1&&!j)piece('wheat',0,.067,0,.866,0,a)
     else piece(city?'metropolis':'farmstead',0,.061,-.221,city?.831:.793,.056,a)
     if(k===22&&i===0)showers(d,a,0,1.99,0,.883,j?24:6)
     else{
       brick(3.178,k===22&&i===2&&j?.086:.451,2.948,sky,0,k===22&&i===2&&j?.053:.23,0,.076,a,ghost(.57))
       if(k===22&&i===2&&j)vector([-.823,.386,.984],[1.222,.396,.984],blue,a,.042)
       if(k===158&&!i)rod([-1.358,0,1.376],[-1.358,.472,1.376],.035,orange,a)
       if(k===158&&i)for(let h=0;h<(j?1:5);h++)piece('adult',.473*(h-(j?0:2)),.112,.997,.614,.036,a)
     }
     flag(d,a,j?'乙':'甲',0,-.396,1.856,1.134).rotation.x=-.435
   }
   return {title:(k===22?['短时降水强度','农田与住宅','排水能力']:['同样水深 · 假设条件','暴露的人口与资产','其他条件相同'])[i]}
 },{pitch:k===21?.339:.446,yaw:.112})
}

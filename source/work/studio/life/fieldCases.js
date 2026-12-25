import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
import {terrain} from './glassAtlas.js'
import {kit,port,dairy,wayTown,rails,road,pasture,basin,irrigate} from './locality.js'
const notes={
 32:'峡谷 上游河流地势落差大。|黄土高原 泥沙从受冲刷的坡地进入干流。|平原 河床不断淤高后，局部高于两岸地面。',
 33:'上游 峡谷河段通过梯级电站利用落差。|中游 湖泊可以暂蓄部分洪水。|下游 水运干线连接内陆与沿海港口。',
 34:'黑土 看表层深色的肥沃耕作层。|山林 森林在涵养水源的同时提供多种栖息地。|草原 长期超载放牧会降低草地覆盖度。',
 35:'东北平原 热量条件限制一年内的生长季长度。|华北平原 一年中先后收获两季作物。|黄土缓坡 沿等高线修筑梯田，缩短连续坡长。',
 37:'山前绿洲 水流从高山流向盆地边缘。|地下暗渠 盖层减少水面与干燥空气接触。|滴灌 管道把水输送到作物根部。',
 38:'河谷 海拔较低，热量相对充足。|牧业 厚毛帮助牦牛适应寒冷环境。|河源湿地 草地、湖泊与沼泽共同调蓄水量。',
 91:'剖面 耕作层位于地表。|冲刷 大雨冲走坡面疏松的表土。|损失 更深、更浅色的土壤逐渐裸露。',
 92:'相同条件 两坡降水、坡度与土质相同。|甲坡 根系和地表覆盖有助于保持土壤。|乙坡 相对裸露的坡面更易被冲刷。',
 93:'春季 气温回升，作物恢复生长。|需水 冬小麦生长需要水分。|供水 降水少时，供需之间的矛盾加剧。',
 97:'山麓 地下水受高山冰雪融水等补给。|竖井 观察地面井口与地下暗渠的关系。|输水 暗渠内水面受阳光和干风的影响较小。',
 98:'高原 高海拔地区热量有限。|河谷 山地之间的河谷地势较低。|农田 比较谷地和两侧高原面的热量条件。',
 99:'岩石裂隙 石灰岩中的裂隙提供水流通道。|下渗 降水沿裂隙下渗，地表不易留水。|地下河 部分水在地下通道汇集流动。',
 100:'历史街区 胡同与传统院落承载着城市记忆。|古建筑 传统建筑的空间格局和工艺也是文化遗产。|公共文化 博物馆承担收藏、研究、展示等功能。'
}
export async function fieldCases(c,k){
 const d=await desk(c,kit+' instrument')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=notes[k]
 if(k===37||k===97||k===99)return aquifer(d,k,script)
 if([34,35,91,92,93].includes(k))return agronomy(d,k,script)
 return showcase(d,script,(g,i)=>{
   if(k===100){
     bed(d,g,6.231,3.614,0xafd078)
     if(i!==0)piece('cultureHall',0,.071,-.369,1.076,0,g)
     else{
       for(let j=0;j<6;j++)piece('camp',1.88*(j%3-1),.057,1.015*(floor(j/3)*2-1),1.034,PI*floor(j/3),g)
       road(d,g,0,.04,0,6.1,.574)
     }
     if(i===2)for(let j=0;j<4;j++)piece(j%2?'adult':'junior',-.47+j*.344,.043,1.118,.481,PI+j*.138,g)
     if(i!==0)for(let s of [-1,1])piece('larch',s*2.618,.054,.898,.767,0,g)
     return {title:['传统院落与街巷','古建筑 · 形制示意','公共展陈活动'][i]}
   }
   if(k===32||k===33){
    if(!i)basin(d,g,'canyon',k===32?1:2)
    else if(i===1&&k===32){
      const f=relief(d,g,(x,z)=>.342+1.314*(1-hill(x,0,.749))*abs(cos(z*6+x*1.3))**.34-.279*hill(x,0,.392),{tone:0xc88f42})
      f.plot(u=>[0,f.Y(u)],.239,0xe4b65a,61,.081)
      for(let j of [-1,1]){
        for(let v of [-1,0,1])vector([j*1.663,1.941,v*1.167],[j*.144,.56,v*1.139],orange,g,.037)
      }
    }else if(i===1){
      const f=relief(d,g,(x,z)=>.168-.552*hill(x-1.053,z+.514,.945,.824)-.331*hill(x+1.117,z-.568,.774,.752)-.436*hill(0,z-.276*sin(x*1.673),1,.313),{water:.047})
      for(let x of [-1.092,1.077])vector([x,.227,.233*sin(x*1.763)],[x,.236,-.946*x],blue,g,.047)
      for(let x of [-2.184,2.093])place(d,g,f,'camp',x,1.16,.806)
    }else if(k===32){
      const H=x=>.068+.974*ridge(x,1.298,.05)-.245*ridge(x,.837,.054)
      section(d,g,H,{depth:2.927,base:-.571,shade:x=>abs(x)<1.349?sand:meadow})
      brick(1.768,.221,2.958,0xc18d33,0,.908,0,.027,g)
      for(let s of [-1,1])piece('camp',s*2.143,.069,-.031,.943,.174,g)
      broken([-2.751,.792,1.541],[2.748,.792,1.541],white,g,.164,.016)
      vector([1.572,.125,1.542],[1.572,.748,1.542],orange,g,.036)
    }else port(d,g,'rail')
    return {title:(k===32?['黄河上游 · 峡谷','中游 · 支流输入泥沙','下游 · 局部地上河']:['金沙江 · 梯级开发','中游 · 河湖相连','下游 · 江海联运'])[i]}
   }
   if(k===38&&i===1){
     bed(d,g,5.634,3.256)
     for(let j=0;j<19;j++)spray(d,g,2.451*cos(j*2.296),.023,1.397*sin(j*2.471),.436,0x698b3d,5)
     piece('yak',-.618,.067,.364,1.586,.299,g);piece('yak',1.425,.042,-.743,.924,.414,g)
   }else if(k===38&&i===2){
     const f=relief(d,g,(x,z)=>.069+.207*abs(x*.619)+.093*cos(3.844*x-z)+.109*sin(z*3.67)+rough(x,z),{water:.193})
     for(let j=0;j<27;j++){
       const x=2.676*cos(j*2.398),z=1.531*sin(j*1.678)
       if(f.L(x,z)>.219)spray(d,g,...f.at(x,z),.399,0x69861e,4)
     }
   }else{
     const H=(x,z)=>.063+1.361*(1-ridge(x,1.584,.224))*(1+.087*cos(z*3.713+x))+.089*rough(x,z)
     const f=relief(d,g,H,{tone:(x,z,h)=>h>1.409?white:h>.659?granite:meadow})
     f.plot(t=>[.062*cos(t*9.421),f.Y(t)],.123,river)
     if(k===38||i===2){
       for(let t of [-1,1]){
         place(d,g,f,'wheat',t*.686,.293,.391,0)
         place(d,g,f,'camp',t*.746,-.924,.423,0)
       }
     }
     if(k===98)flag(d,g,['高原面','河谷','相对温暖'][i],i===0?2.087:0,i===0?2.031:.962,.202,2.185)
   }
   return {title:(k===38?['青稞种植带 · 河谷','高寒牧场 · 牦牛','高原河源湿地']:['高处热量受限','地势较低','河谷农业'])[i]}
 },{pitch:k===100?.413:k===32?.357:.503,yaw:-.184})
}
function agronomy(d,k,script){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script,(g,i)=>{
  if(k===91||k===34&&i===0){
    const H=x=>.894-.2*x-(i===2?.283*ridge(x,.843,.153):0)
    section(d,g,H,{base:-.885,depth:2.854,levels:[0xb78152,0xb78653,0xac723a,0x704625,0x493024],shade:0x493024,layers:(x,u)=>min(H(x),-.885+(.894-.2*x+.885)*u)})
    if(i===0){
     for(let j=0;j<5;j++)piece('wheat',1.113*(j-2),H(1.113*(j-2)),0,.492,.034,g).rotation.z=-.197
     flag(d,g,'黑土表层',-.796,1.021,1.626,2.148)
    }else{
     showers(d,g,-.661,2.711,-.491,1.118,17)
     vector([-1.591,1.423,.824],[2.329,.681,.824],blue,g,.054)
     for(let j=0;j<29;j++){
       const x=-1.495+3.642*j/29
       ball(.047+.044*cos(j),0x573626,x,H(x)+.114,.819+.323*sin(2.37*j),g)
     }
    }
    return {title:['耕作层与下方土层','坡面径流','表层变薄 · 局部裸露'][i]}
  }
  if(k===34){
    if(i===1){
      const f=relief(d,g,(x,z)=>.193+hill(x+.521,z,2.246,1.349)+rough(x,z))
      for(let j=0;j<28;j++)place(d,g,f,'larch',2.539*cos(j*2.399),1.589*sin(1.407*j),.591+.143*sin(j))
    }else{
      pasture(d,g,'dry')
      for(let j=0;j<4;j++)piece('dairy',1.223*(j-1.5),.028,.622+.453*sin(j),.529,j%2?.736:0,g)
    }
    return {title:i===1?'山地林场':'放牧压力与植被'}
  }
  if(k===35){
    if(i===0){
     irrigate(d,g,2,true)
     flag(d,g,'一年一熟',1.886,1.909,.038,2.182)
    }else if(i===1){
     bed(d,g)
     piece('wheat',-1.458,.037,0,.956,0,g)
     piece('maize',1.436,.047,0,.884,0,g)
     vector([-.728,1.058,0],[.721,1.058,0],orange,g,.046)
     flag(d,g,'小麦季',-1.473,1.768,.379,1.579)
     flag(d,g,'玉米季',1.456,1.768,.379,1.579)
    }else{
     for(let j=0;j<6;j++){
       const h=2.841-.417*j,x=(j-2.5)*.881
       brick(.906,h,3.418,sand,x,h*.5,0,.037,g)
       brick(.844,.094,3.327,meadow,x,h+.024,0,.034,g)
       for(let t=-2;t<=2;t++)spray(d,g,x,h+.132,.619*t,.658,lime)
     }
    }
    return {title:['东北 · 生长季较短','华北 · 两季衔接','黄土高原 · 等高梯田'][i]}
  }
  if(k===92){
    for(let j=0;j<2;j++){
      const a=rig(3.108*(j-.5),0,0,.823,0,g)
      const f=relief(d,a,(x,z)=>.898-.422*z-(i===2&&j?.476*hill(x,0,.297):0),{w:3.442,h:3.861,tone:j?sand:meadow})
      if(!j)for(let n=0;n<14;n++)place(d,a,f,'larch',1.364*cos(n*2.4),1.508*sin(n*1.419),.472)
      showers(d,a,0,2.913,-.531,1.054,14)
      if(j&&i===2)f.plot(u=>[0,f.Y(u)],.084,0xb37a36)
      flag(d,a,j?'乙 · 裸地':'甲 · 林地',0,-.424,2.459,2.566).rotation.x=-.389
    }
    return {title:'相同坡度、降雨和土质'}
  }
  bed(d,g)
  piece('wheat',-1.374,.087,0,.97,0,g)
  piece(i===2?'dryBed':'wheat',1.171,.076,.166,.965,0,g)
  solar(d,g,1.494,2.048,0,.523)
  if(i)for(let j=0;j<4;j++)vector([-2.127+j*.461,1.702,.416],[-2.127+j*.461,.678,.416],blue,g,.032)
  return {title:['春季升温','小麦返青需水','降水少 · 供水不足'][i]}
 },{pitch:.443,yaw:k===35?.228:.137})
}
function aquifer(d,k,script){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script,(g,i)=>{
   const karst=k===99
   if(k===37&&!i){
    const f=relief(d,g,(x,z)=>.122+max(.0,-z+.42)*(1.095+.128*cos(x*5))*(1-.692*hill(x,0,.692))+rough(x,z),{tone:(x,z,y)=>y>1.816?white:y>.731?granite:abs(x)<1.684?meadow:sand})
    f.plot(t=>[0,f.Y(t)],.146,river)
    for(let t of [-1,1])place(d,g,f,'camp',t*.943,.812,.724)
    return {title:'山麓绿洲 · 河流供水'}
   }
   if(k===37&&i===2){
    bed(d,g,5.956,2.818,sand)
    for(let j=0;j<3;j++){
     const z=.897*(j-1)
     rod([-2.648,.094,z],[2.678,.094,z],.061,navy,g)
     for(let t=0;t<7;t++){
      const x=.788*(t-3)
      disk(.171,.069,blue,x,.056,z+.179,g)
      spray(d,g,x,.069,z+.279,.973,0x529134)
     }
    }
    return {title:'滴灌 · 水到根部'}
   }
   const stage=karst?i:k===37?2:i
   const H=x=>karst?.891+.316*cos(x*4)+.171*cos(x*9.7):.163-.208*x+1.021*ridge(x+2.511,.631,.207)
   section(d,g,H,{depth:2.338,base:-1.651,shade:karst?0x96b746:sand,levels:karst?[0xaba090,0xb4aca2,0xccbdab,0xa29684]:[0xa57248,0x9a6841,0xd19653]})
   if(karst){
     for(let j=0;j<5;j++){
       const x=1.134*(j-2)
       wire([[x,H(x),1.205],[x-.186,.329,1.205],[x+.175,-.123,1.205],[x-.044,-.83,1.205]],.044,i?blue:navy,g)
       if(i)vector([x+.338,H(x)+.144,1.294],[x+.338,-.494,1.294],blue,g,.032)
     }
     if(i)showers(d,g,0,2.521,.032,1.212,16)
     if(i===2)tube(range(39,j=>[-2.974+j*.156,-.894+.153*sin(.33*j),1.211]),.139,river,g)
     return {title:['石灰岩裂隙','地表水转入地下','地下排水通道'][i]}
   }
   const a=x=>-.606-.161*x
   brick(1.186,.335,2.386,river,-2.333,-.144,0,.063,g,ghost(.741))
   piece('camp',2.185,H(2.185),-.176,.852,.274,g).rotation.z=-.205
   if(stage)for(let j=0;j<5;j++){
      const x=-1.566+.781*j
      rod([x,a(x),1.206],[x,H(x)+.041,1.206],.072,navy,g)
      hoop(.087,.033,granite,x,H(x)+.049,1.119,false,g)
   }
   if(stage===2){
     rod([-2.178,a(-2.178),1.199],[2.899,a(2.899),1.199],.114,blue,g)
     vector([-.813,a(-.813),1.367],[1.022,a(1.022),1.367],white,g,.034)
   }
   solar(d,g,.841,1.962,0)
   return {title:['山麓地下水','竖井 · 剖面','向低处输送 · 地下暗渠'][stage]}
 },{pitch:k===37?.418:.279,yaw:.164})
}

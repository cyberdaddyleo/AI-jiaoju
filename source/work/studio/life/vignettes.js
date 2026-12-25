import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
import {terrain} from './glassAtlas.js'
import {kit,port,dairy,wayTown,rails,road,pasture,basin,irrigate} from './locality.js'
const notes={
 41:'岛屿地形 山地连片，可供建设的沿海平原较少。|临港工业 大宗原料经海运到港后就近加工。|板块活动 太平洋板块沿俯冲带下沉，地震活动频繁。',
 42:'海上通道 马来半岛与苏门答腊岛之间的航线。|下游平原 河流冲积形成低平土地，便于耕种与通行。|热带作物 低纬湿热的环境适合多种热带经济作物。',
 43:'雨季 风从印度洋吹来，水汽充沛。|推迟降水 灌溉不足，耕地缺水。|稻田 炎热多雨与平坦地形利于水田农业。',
 44:'西欧牧场 牧草条件与城市消费共同影响农业。|亚洲北部 气候寒冷，河流冰期长。|长距离输送 产地向消费地连续输送大量油气。',
 45:'出口港 观察油井、储罐和码头的空间联系。|荒漠绿带 沿河地带有稳定的淡水来源。|沿海供水 海水淡化可以增加当地的淡水来源。',
 46:'刚果盆地 高温多雨的环境下形成多层植被。|东非草原 比较雨季和干季草木的颜色。|单一出口 收入过于依赖一种原料，价格风险较集中。',
 47:'中部平原 大片连片耕地便于大型机械连续作业。|五大湖附近 凉湿气候利于草场，消费市场广。|雨林砍伐 森林减少会影响植被中的碳储量。',
 77:'河谷 地形如何影响聚落可用的土地？|河口平原 看到河网附近的耕地了吗？|城市 河流同时影响供水和交通。',
 78:'正常雨季 观察夏季来自印度洋的水汽。|推迟到来 雨季较短且雨量减少，土壤水分偏低。|提前结束 降水不足会限制雨养农业。',
 80:'气候 西欧沿海受到海洋影响。|牧草 温和湿润，牧草生长良好。|消费地 城市对乳制品的稳定需求推动生产。',
 81:'地理位置 在干旱的东北非找到尼罗河。|河谷 沿河有较可靠的淡水与农业用地。|分布 聚落沿河谷和三角洲集中。',
 82:'五大湖 观察湖区与周围城市的位置。|自然条件 凉湿环境利于牧草生长。|市场 鲜奶便于供应附近人口密集的城市。',
 86:'沿海平原 找到日本主要城市所在的沿海地带。|原料进港 船舶把进口矿石等大宗原料直接运到港口。|产品出港 临港加工使产品能较便利地装船出口。'
}
export async function vignettes(c,k){
 const d=await desk(c,kit+' weatherkit volcanic')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,notes[k],(g,i)=>{
   if(k===41||k===86){
     if(!i){
       const m=terrain(d,g,'japan',{zoom:1.327})
       m.pin([139.69,35.68],'东京',.859,.718)
       m.pin([135.5,34.69],'大阪',-.643,.621)
       return {title:'本州 · 地形与沿海城市'}
     }
     if(k===41&&i===2){
       const shape=x=>x<-1.641?.427+.221*cos(3.21*x):x<.475?.43-.686*(x+1.641):-.511+.044*cos(x*6)
       section(d,g,shape,{base:-1.474,depth:1.361})
       piece('crater',-1.742,.351,-.04,.556,.13,g)
       tube([[3.026,-.686,.776],[1.147,-.742,.776],[.559,-.996,.776],[-.625,-1.813,.776],[-1.194,-2.118,.776]],.128,steel,g)
       vector([2.489,-.278,.926],[1.308,-.278,.926],blue,g,.052)
       vector([.438,-.931,.986],[-1.131,-2.065,.986],orange,g,.052)
       flag(d,g,'洋壳',1.891,.257,.802,1.461)
       return {title:'岛弧附近的板块俯冲 · 剖面示意'}
     }
     port(d,g,i===1?'unload':'leave')
   }
   if(k===42||k===77){
     if(!i&&k===42){
        const m=terrain(d,g,'malacca')
        m.trace([[95,6.5],[99.491,4.114],[101.189,2.734],[103.638,1.183],[104.317,1.222],[107.91,4.11]],orange,.035)
        m.pin([101.825,4.357],'马来半岛',.191,-.641)
        m.pin([101.587,.468],'苏门答腊岛',-.969,.583)
        return {title:'从印度洋前往南海 · 航线示意'}
     }
     if(k===42&&i===2){
       bed(d,g)
       for(let j=0;j<9;j++)piece('palmTree',(j%3-1)*1.789,.053,(floor(j/3)-1)*1.113,.78+.247*sin(j*2.417),j,g)
       showers(d,g,.751,2.533,-.43,.973,14)
     }else basin(d,g,k===77&&i===0?'plain':'delta',i)
   }
   if(k===43||k===78){
     if(!i){
       const m=terrain(d,g,'indus')
       for(let j=0;j<3;j++)m.trace([[59+j*11,3.49],[62.38+j*11,9.47],[72.46+j*9.82,16.745+4.14*j]],0xff9228,.041,.169)
       return {title:'印度洋 → 南亚 · 西南季风'}
     }
     irrigate(d,g,k===43&&i===2?1:0,true)
     if(k===78&&i===2)piece('dryBed',1.311,.076,.114,1.142,0,g)
   }
   if(k===44){
     if(!i)dairy(d,g,'wet')
     else if(i===1)pasture(d,g,'ice')
     else{
       bed(d,g,6.286,3.048)
       for(let j=0;j<2;j++){
        const z=.721+j*.343
        rod([-2.275,.147,z],[2.179,.147,z],.112,steel,g)
        for(let t=-3;t<4;t++)rod([t*.573,.147,z],[t*.573+.069,.147,z],.129,amber,g)
       }
       piece('tanks',1.818,.031,-.435,1.154,-.041,g);piece('metropolis',-1.753,.04,-.382,.943,.344,g)
       vector([1.182,1.141,.734],[-1.172,1.141,.734],orange,g,.052)
     }
   }
   if(k===45||k===81){
     if(k===45&&i!==1)port(d,g,i===0?'oil':'water')
     else if(k===81&&i) {
       const a=rig(0,0,0,.951,PI,g)
       basin(d,a,'nile',i-1)
       north(d,g,2.576,.526,.331)
     }else{
       const m=terrain(d,g,'nile',{tint:({value})=>value>41&&value<92?0xe4b764:null})
       m.course([[32.8,18.281],[30.303,19.32],[30.431,20.71],[31.529,22.059],[32.896,24.092],[32.711,25.617],[32.687,26.192],[31.284,27.202],[30.788,28.666],[31.245,30.157]],mint,.048)
       m.pin([31.23,30.04],'开罗',.887,.623)
       return {title:'尼罗河下游 · 绿带位置示意'}
     }
   }
   if(k===46){
     if(i===0)pasture(d,g,'canopy')
     if(i===1)for(let j=0;j<2;j++){
       const a=rig((j-.5)*3.321,0,0,.523,0,g)
       pasture(d,a,j?'dry':'rain')
       flag(d,g,j?'干季':'雨季',(j-.5)*3.321,-.276,1.191,1.726).rotation.x=-.337
     }
     if(i===2){
       port(d,g)
       for(let j=0;j<7;j++)piece('biRock',-1.393+.521*cos(j*2.408),.223,.485+.341*sin(j*2.4),.331,j,g)
       vector([-2.386,2.684,.357],[-1.317,1.085,.357],red,g,.072)
       flag(d,g,'矿价下降',-.462,2.176,.216,2.267,warm)
     }
   }
   if(k===47){
    if(!i)irrigate(d,g,2,true)
    else if(i===1)dairy(d,g,'market')
    else pasture(d,g,'cut')
   }
   if(k===80||k===82){
     if(!i){
       const m=terrain(d,g,k===80?'britain':'usa')
       if(k===80){
        m.pin([-.116,51.509],'伦敦',.891,.714)
        m.trace([[-16.332,51],[-11.236,51.316],[-5.19,52.007]],orange)
       }else{
        m.pin([-87.631,41.881],'芝加哥',-.435,.93)
        m.pin([-83.049,42.33],'底特律',1.138,.648)
       }
       return {title:k===80?'西欧 · 英国沿海':'北美五大湖附近'}
     }
     dairy(d,g,i===1?k===80?'wet':'pasture':'city')
   }
   const list={
    41:['','港口与加工厂',''],42:['','河流下游平原','湿热带 · 油棕'],43:['','雨季推迟','平原水田'],44:['湿润牧场','冬季冰期长','管道连续输送'],45:['油田与出口港','','海水淡化 · 供水示意'],
    46:['高温多雨 · 森林','东非草原 · 季节差异','单一原料出口风险'],47:['连片农田与机械化','牧场与城市市场','植被碳储量下降'],77:['可用低地','河口农田','聚落分布'],78:['','播种期缺水','雨季缩短'],80:['','湿润牧场','乳品市场'],81:['','河谷','沿河聚落'],82:['','凉湿牧场','乳品供应'],86:['','进口原料','产品出口']
   }
   g.rotation.set(k===77||k===81?.704:.467,-.124,0,'XYZ')
   return {title:list[k][i]}
 })
}

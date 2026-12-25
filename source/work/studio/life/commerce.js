import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
import {terrain} from './glassAtlas.js'
import {kit,port,dairy,wayTown,rails,road,pasture,basin,irrigate} from './locality.js'
import {linePlot} from '../physical/motion.js'
const topics={
 49:'水源 观察干旱盆地农田与渠道的相对位置。|热量 山谷与高坡的无霜期可能不同。|需求 订单变化直接影响近郊种植选择。',
 50:'原料 收获后不易存放，靠近原料地有利。|动力 用电量大，重视电价和供电保障。|技术 研发活动常需要人才和科研资源。',
 52:'鲜切花 远距离、时限短、对运费不敏感。|矿石 港口之间大批运送，交货期宽松。|多点配送 送达地点分散，路线和时间需灵活。',
 53:'沿坡绕行 里程可能加长，但坡度较小。|跨江 往来时间从一小时缩短到二十分钟。|冷链 保鲜运输可扩大销售半径。',
 54:'沿海到内陆 部分生产环节改变了所在地区。|产业集群 零部件与整机厂集中布局，便于协作。|产业转型 新产业减弱对单一资源的依赖。',
 101:'地形 连片平地便于组织灌排。|水源 稳定供水能维持田面浅水。|耕作 观察连片水田与渠道的关系。',
 143:'运输前 鲜奶有较强的时效要求。|冷链 低温运输有助于延长可运输时间。|距离 远处的牧场也可能纳入采购范围。',
 144:'起点 每吨售价扣除成本后，还剩 240 元。|再远些 每增加 1 千米，单位净收益减少 2 元。|临界点 触摸曲线图，找到单位净收益为零的位置。',
 145:'分散 两地之间需要运送配套零件。|集聚 相关工厂布局在同一园区。|比较 就近配套可以减少中间运输和协作成本。',
 146:'深谷线 路线跨越多处深谷，需要较多桥梁。|缓坡线 沿缓坡选线可减少大跨度跨越。|比较 综合考虑路线长度、桥隧和地形。',
 147:'原来 大宗货物先在港口集散。|铁路 新增线路直达内陆。|腹地 港口可以服务更远的货源地和目的地。',
 148:'采矿业 先看就业集中在哪一个领域。|资源衰减 单一部门萎缩会影响大量岗位。|转型 发展多类产业能够分散就业风险。',
 154:'设计 在甲国完成设计。|零部件 乙国企业供应零部件。|装配 丙国企业完成组装，形成跨国分工。'
}
export async function commerce(c,k){
 const d=await desk(c,kit+' orrery')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=topics[k]
 if(k===144)return margin(d,script)
 if([54,145,148,154].includes(k))return network(d,k,script)
 if(k===53||k===146)return roads(d,k,script)
 return showcase(d,script,(g,i)=>{
   const heading={
    49:['灌溉水源','生长期差异','近郊蔬菜'],
    50:['甘蔗与糖厂','电力供应','高校、研发与设计'],
    52:['航空 · 时效','海运 · 大宗散货','公路 · 灵活配送'],
    101:['平坦的低地','水田灌排','水田农业'],
    143:['鲜奶采收','冷链运输','加工与配送'],
    147:['海港','铁路进港','海铁联运 · 腹地扩大']
   }
   if(k===52){
     if(!i){
      bed(d,g,5.731,3.422,0x91af62)
      road(d,g,0,.031,-.843,5.694,.823)
      piece('jetliner',.693,.888,-.66,1.242,.384,g)
      piece('bouquets',-1.592,.054,.762,.798,0,g)
      piece('coolTruck',.635,.065,.944,.938,0,g)
     }else if(i===1)port(d,g,'unload')
     else{
      bed(d,g)
      road(d,g,0,.055,.628,5.819,.597)
      for(let j of [-1,0,1])piece('shop',1.774*j,.047,-.498,.853,-.074*j,g)
      piece('pickup',-.76,.103,.722,1.118,0,g)
      for(let j of [0,1])vector([1.717*j,.718,1.15],[1.719*j,.718,.113],orange,g,.038)
     }
   }
   if(k===49||k===101){
     if(k===49&&i===0||k===101){
       if(k===101&&!i){
        const f=relief(d,g,(x,z)=>.052+.02*x+.056*rough(x,z))
        f.plot(t=>[f.X(t),.456*sin(t*5.5)],.126,river)
        place(d,g,f,'camp',.966,-1.008,.863)
       }else{
        irrigate(d,g,1,false)
        if(k===49)solar(d,g,-1.823,1.803,-.69)
        if(i===1)for(let s of [-1,1])for(let z of [-.752,.758])vector([.093*s,.542,z],[1.161*s,.542,z],blue,g,.039)
       }
     }
     if(k===49&&i===1){
      const H=(x,z)=>.132+2.091*ridge(x+1.796,1.467,.324)+.086*rough(x,z)
      const f=relief(d,g,H)
      for(let x of [-1.539,1.65])for(let j=-1;j<=1;j++)place(d,g,f,'greenTree',x+.194*j,j*.746,.746,j*.457)
      vector([.042,.416,-.143],[.042,2.292,-.143],orange,g,.042)
     }
     if(k===49&&i===2){
      bed(d,g)
      road(d,g,0,.049,1.119,5.784)
      piece('cabbages',-1.716,.057,-.373,.917,.235,g)
      piece('metropolis',1.458,.057,-.417,.92,.127,g)
      piece('coolTruck',-.354,.079,1.099,1.159,.043,g)
     }
   }
   if(k===50){
      bed(d,g)
      road(d,g,0,.06,1.126,5.779)
      if(!i){
        piece('mill',1.732,.093,-.377,.953,0,g)
        for(let j of [-1,0,1])brick(.62,.168,1.906,loam,-1.358+j*.694,.091,-.482,.054,g)
        for(let j=0;j<28;j++){
          const x=-1.383+(j%7-3)*.29,z=(floor(j/7)-1.5)*.406-.468,h=1.281+.163*cos(j)
          rod([x,.183,z],[x,h,z],.049,lime,g)
          for(let f=0;f<3;f++)disk(.055,.043,0x819c3a,x,.437+.291*f,z,g)
          spray(d,g,x,h,z,.538,0x61aa32,5)
        }
        piece('pickup',-.508,.116,1.241,1.025,0,g)
      }else if(i===1){
       piece('voltage',-1.348,.029,-.357,1.081,0,g)
       piece('foundry',1.182,.072,-.171,.98,0,g)
       vector([-.943,1.558,.583],[.893,1.558,.583],orange,g,.053)
      }else{
       piece('usCampus',-1.381,.033,-.273,.797,0,g)
       piece('workshop',1.435,.035,-.128,1.022,0,g)
       for(let t of [-1,1])piece('adult',.361*t,.061,.586,.886,-.681*t,g)
      }
   }
   if(k===143)dairy(d,g,['pasture','chill','processing'][i],true)
   if(k===147){
     port(d,g,i?'rail':'industry')
     if(i===2)vector([.782,1.618,.061],[-2.448,1.618,.061],orange,g,.072)
   }
   return {title:heading[k][i]}
 },{pitch:k===101?.61:.449,yaw:-.174})
}
function margin(d,script){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const p=linePlot(d,0,0,0,6.417,3.923,0,.4)
 const {g,X,Y,sheet,trace,cursor}=p
 sheet(range(6,n=>[n*.2,n*40]),range(6,n=>[n*.2,80*n-160]),'km','元/t')
 trace([[0,1],[.6,.4]],mint);trace([[.6,.4],[1,0]],red)
 const spot=cursor(f=>1-f),tag=fixed('',0,2.468,0,4.639,.488,textInk,g,'#f6fcff')
 function select(n){spot(n/200);tag.set(n+' km    '+dig(240-2*n)+' 元 / t',n>120?warm:wet);d.c.refresh()}
 const pane=mesh(new T.PlaneGeometry(6.221,3.824),white,0,0,.21,g,ghost(.001))
 d.cursor(pane,pt=>select(clamp(round(200*(pt.x-X(0))/(X(1)-X(0))),0,200)))
 return steps(script,i=>select([0,70,120][i]),{view:[0,0,1],extent:[[-3.63,0,0],[3.63,0,0],[0,-2.315,0],[0,2.836,0]]})
}
function network(d,k,script){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script,(g,i)=>{
   if(k===154){
     const titles=['甲 · 设计','乙 · 元件','丙 · 装配']
     for(let j=0;j<3;j++){
      const a=rig((j-1)*2.367,0,0,.821,0,g)
      bed(d,a,2.481,2.522,j>i?alloy:meadow)
      if(j<=i)piece(['workshop','foundry','mill'][j],0,.047,0,.946,.156,a)
      if(j&&j<=i)vector([-1.939,.621,.092],[-1.023,.621,.092],orange,a,.051)
      flag(d,a,titles[j],0,-.434,1.797,2.439).rotation.x=-.427
     }
     return {title:'一件产品的跨国分工 · 示意'}
   }
   if(k===145||k===54&&i<2){
     const spread=i===0
     bed(d,g,6.153,3.763)
     road(d,g,0,.073,.879,6.091)
     piece('foundry',spread?1.831:0,.048,-.629,.896,0,g)
     for(let a of [-1,1])piece('workshop',spread?-1.883:-1.83*a,.033,spread?.736*a-.259:-.507,spread?.527:.643,0,g)
     piece('pickup',spread?.226:.784,.122,.913,.866,0,g)
     if(spread)vector([1.248,1.327,.461],[-1.247,1.327,.461],orange,g,.05)
     if(i===2)for(let t of [-1,1])vector([1.537*t,1.582,.19],[.457*t,1.582,.19],mint,g,.048)
     return {title:(k===145?['异地配套','同一园区','就近协作']:['部分环节转移','产业集聚'])[i]}
   }
   bed(d,g,6.113,3.429,sand)
   road(d,g,0,.064,.837,6.126)
   for(let t=0;t<3;t++){
     const x=1.942*(t-1)
     if(i===2)piece(['shop','workshop','foundry'][t],x,.059,-.514,.823,0,g)
     else if(t===1)piece('foundry',x,.046,-.577,.888,.112,g)
     else for(let a=0;a<(i===0?6:1);a++)piece('biRock',x+.422*sin(a*2.4),.017,-.546+.427*cos(a),.481-.018*a,a,g)
   }
   for(let j=0;j<(i===1?2:7);j++)piece('adult',.628*(j-3),.059,1.358,.627,.164*j,g)
   return {title:['采矿与加工','矿藏衰减 · 岗位减少','产业多元化'][i]}
 },{pitch:.432,yaw:.13})
}
function roads(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
   if(k===53&&i===1){
    bed(d,g)
    brick(2.513,.174,3.633,cove,0,.085,0,.026,g)
    piece('overpass',0,.153,0,.993,.01,g)
    piece('taxi',-.719,.672,0,.631,0,g)
    for(let a of [-1,1])piece('workshop',a*2.231,.057,-.768,.69,0,g)
    flag(d,g,'60 → 20 分钟',0,2.081,0,2.737)
    return {title:'跨江通勤时间'}
   }
   if(k===53&&i===2){
     wayTown(d,g,'rail')
     piece('coolTruck',-1.296,.096,.363,.802,0,g)
     return {title:'产地与市场 · 冷链铁路'}
   }
   if(k===53){
     const f=relief(d,g,(x,z)=>.173+2.093*hill(x,z,1.614,1.511)+.641*hill(x-1.814,z-.467,.539,1.039))
     f.plot(t=>[1.963*cos(t*1.231*PI-.324),1.702*sin(t*1.231*PI-.324)],.074,navy)
     f.plot(t=>[1.963*cos(t*1.231*PI-.324),1.702*sin(t*1.231*PI-.324)],.019,white,50,.097)
     place(d,g,f,'taxi',-.966,1.488,.428,-.441)
     return {title:'盘山公路 · 迂回上升'}
   }
   const f=relief(d,g,(x,z)=>.137+.131*(x+3)+(1-ridge(z-.914,.68,.153))*(1.123-.966*ridge(x+.718,.445,.057)-1.085*ridge(x-1.343,.424,.063)))
   if(i!==1){
     const h=x=>1.413+.131*(x+3)
     rod([-2.891,h(-2.891),-.833],[2.891,h(2.891),-.833],.082,orange,g)
     for(let x of [-1.08,-.796,-.451,1.141,1.51])rod([x,f.L(x,-.833),-.833],[x,h(x),-.833],.053,alloy,g)
   }
   if(i!==0)f.plot(u=>[f.X(u),.801],.088,blue)
   return {title:['横跨深谷','沿缓坡','相似里程 · 工程量不同'][i]}
 },{pitch:.414,yaw:-.136})
}

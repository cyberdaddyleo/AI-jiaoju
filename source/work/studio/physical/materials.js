import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

export const materialsCases=[47,49,52,55,58,77,96,102,103,122,131,132,10,41,70,74,128]
const tip={
 10:'燃料 可燃物耗尽后，能否继续燃烧？|空气 密闭罩内的氧含量随燃烧逐渐减少。|温度 观察未点燃的蜡烛，它缺少什么条件？',
 41:'形状 碎片仍然是玻璃，变化的是形状。|生锈 比较新出现的红褐色物质与铁。|物态 冰化成水后，微粒种类是否改变？',
 47:'黄铜 齿轮由铜与锌组成，比较合金和单质。|钢材 观察钢梁的横截面，钢以铁为主。|铜芯 金属铜容易拉成细丝，且导电性好。',
 49:'漆层 比较有漆和无漆部分与空气的接触。|合金 添加合适元素，改变材料的耐蚀性。|生锈 找出铁表面的水和空气。',
 52:'易拉罐 圆柱形的罐身以铝合金为主。|陶瓷杯 观察烧制后的陶瓷制品。|购物袋 找到制品与聚乙烯之间的联系。',
 55:'氧化铝 观察氧化物与酸碱反应的共同特点。|氢氧化铝 比较两侧样品的沉淀是否发生变化。|表面膜 放大观察铝表面覆盖的致密薄层。',
 58:'芯片 观察晶圆与封装后的芯片。|光纤 光的传播路径位于石英玻璃纤芯中。|玻璃 传统钠钙玻璃由多种含硅原料制成。',
 70:'燃料 追踪生成物中的碳与氢来自哪里。|二氧化碳 氧气只能提供氧，碳元素来自哪里？|水 水中的氢是否来自氧气？',
 74:'空气 比较相同木条在两种条件下的现象。|氧气 用相同的木条比较燃烧的旺盛程度。|对照 找到两组之间发生改变的条件。',
 77:'颗粒物 观察监测仪记录的颗粒物。|二氧化碳 它与颗粒物是两个不同的监测指标。|判断 一个指标下降，能否替代另一个指标的记录？',
 96:'石灰墙 墙面新涂的石灰浆中含有氢氧化钙。|空气 观察空气中进入墙面的二氧化碳。|硬化 墙体表面的新物质中含有碳。',
 102:'新鲜铝面 观察铝材表层。|接触空气 铝与氧反应形成极薄的氧化物层。|保护 比较致密氧化膜与疏松铁锈。',
 103:'玻璃纤维 观察多束纤维在同一方向上的排列。|树脂 观察包裹纤维并使纤维结合的材料。|截面 同一块材料里能辨认出几种组分？',
 122:'单晶硅 比较晶圆上的微小单元。|集成电路 观察芯片内部的半导体部分。|石英光纤 观察传光的玻璃纤芯。',
 128:'粉末 观察甲的许多小颗粒。|整块 与乙的整体表面进行比较。|等质量 同样用量，哪组接触外界的面积更大？',
 131:'平衡 图中两种固体与二氧化碳共存。|加固体 保持温度和气相体积不变。|分压 判断平衡表达式中是否包含纯固体。',
 132:'平衡 保持温度和容器容积不变。|惰性气体 金色粒子不参与反应。|比较分压 原有反应气体的量和气相体积都未变。'
}
export async function materials(c,k){
 const d=await desk(c,'hardware wetlab analyst industry electric')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return station(d,tip[k],(g,i,L)=>{
   const {beaker,bulb,therm,dish,glass,granules,level,flame,candle,electronic,bubbles}=L
   const P=(id,x=0,y=0,z=0,size=1,a=0)=>piece(id,x,y,z,size,a,g)
   const tag=(name,x=0,y=0,z=0,w=2.249)=>fixed(name,x,y,z,w,.372,textInk,g,'#f6fbff')
   const floor=(W=1)=>P('island',0,0,0,[W,1,1])
   const small=(id,x,y,z,size=.67,rotation=[0,0,0])=>molecule(d,id,g,{xyz:[x,y,z],size,rotation,selectable:false})
   const arrow=(a,b,col=blue)=>vector(a,b,col,g,.039)
   const fibers=(x,y,z)=>{
      const cover=rig(x,y,z,1,0,g)
      rod([-2.689,0,0],[-.241,0,0],.537,0xffa326,cover)
      rod([-.549,0,0],[-.302,0,0],.566,navy,cover)
      for(let j=0;j<7;j++){
         const u=(j%3-1)*.216,v=(Math.floor(j/3)-.8)*.216
         const pts=[[-.238,u,v],[.303,u,v],[1.377,2.413*u,2*v],[2.812,3.251*u,2.96*v]]
         tube(pts,.084,sky,cover,ghost(.49));tube(pts,.046,white,cover,{emissive:sky,emissiveIntensity:.926})
         ball(.082,sky,...pts.at(-1),cover,{emissive:0xbbefff,emissiveIntensity:1.69})
      }
      cover.rotation.y=-.476;cover.rotation.z=-.231
   }
   const rust=(x,old=true,wet=false)=>{
      const plate=rig(x,.571,0,1,0,g)
      brick(2.414,1.092,1.626,steel,0,0,0,.044,plate)
      brick(2.187,.892,1.654,0x536c88,0,0,0,.028,plate)
      if(old)for(let u=0;u<56;u++){
        const x=.999*sin(3.1519+u*1.614),z=.616*sin(1.279*u)
        const o=ball(.055+.082*(1+cos(u*4.21)),u%2?0x97411b:0xbb5626,x,.559,z,plate)
        o.scale.y*=.561
      }
      if(wet)for(let j=0;j<4;j++)ball(.181,blue,(j-1.5)*.574,.741+.044*sin(j),.26*cos(2*j),plate,ghost(.606)).scale.y=.132
      for(let j of [-1,1])disk(.087,.061,alloy,j*.878,.124,.839,plate,true)
   }
   if(k===10||k===70){
    floor(k===10?.693:1)
    if(k===10){
      candle(g,0,0,0,i===0?.026:1.704,false,1.142)
      if(i===1){
         glass(joinShape(d,[[-.5,1],[-.4,1],[.385,1],[.489,.858],[.5,0]]),g,0,1.668,0,1.201,3.33)
         hoop(1.211,.039,steel,0,.08,0,false,g)
         disk(.221,.221,mint,0,3.431,0,g)
      }else if(!i){disk(.438,.083,0xffddd3,0,.416,0,g)}
      return ['蜡已燃尽','隔绝外界空气','未达到着火点'][i]
    }
    candle(g,-2.024,0,0,1.373,true,1.101)
    arrow([-.907,1.896,.047],[.122,1.896,.047])
    const f=(s,y,t)=>{small(s,1.746,y,0,.747);tag(t,1.751,y-.789,0,1.36)}
    if(i!==2)f('carbon',i?1.888:2.846,'CO₂')
    if(i!==1)f('water',i?1.888:1.126,'H₂O')
    return ['燃烧产物','碳元素守恒','氢元素守恒'][i]
   }
   if(k===74){
    floor()
    for(let t=0;t<2;t++){
      const x=(t-.5)*3.218
      const jar=beaker(g,x,.07,0,1.073,3.217,0,clear,'',0)
      tag(t?'氧气':'空气',x,.541,1.105,1.144)
      rod([-.135,.283,.004],[.098,1.572,.04],.079,0x986034,jar)
      if(i===t||i===2)flame(jar,.091,t?2.122:1.809,0,t?1.574:.868)
    }
    return ['空气中的木条','氧气中的木条','比较亮度'][i]
   }
   if(k===41){
    floor(.763)
    if(i===0){
      for(let j=0;j<6;j++){
       const q=j*2.411
       const o=poly([[-.574,-.416],[.702,-.291],[.52,.167],[-.289,.546]],.081,sky,1.236*cos(q),.273,.681*sin(q),g,ghost(.591))
       o.rotation.set(1.26,q,.383)
      }
    }else if(i===1)rust(0,true)
    else{
      const jar=beaker(g,0,.011,0,1.077,2.337,.568)
      for(let j=0;j<4;j++){
        const a=j*PI/2,o=brick(.634,.571,.588,0x73c9eb,.531*cos(a),1.414,.55*sin(a),.071,jar,{roughness:.166,metalness:.091})
        o.rotation.set(a*.351,a,.186)
      }
    }
    return ['玻璃碎片','铁表面的锈层','冰与液态水'][i]
   }
   if(k===47){
    floor(.83)
    const p=P(['valveWheel','beamI','alloyWire'][i],0,[1.231,.696,.747][i],0,[1.048,1.166,1.293][i],-.28)
    if(i===0){p.rotation.x=.912;brick(.372,1.083,.331,navy,0,.625,-.443,.068,g);disk(.556,.156,steel,0,.098,-.443,g)}
    if(i===2)p.rotation.z=.087
    return ['铜锌合金','工字钢','铜芯导线'][i]
   }
   if(k===49){
    floor(.783)
    if(i===0){
     for(let j of [-2,-1,0,1,2]){
       const x=j*.813
       rod([x,0,0],[x,2.781,0],.151,steel,g)
       if(j!==2)rod([x,0,0],[x,2.726,0],.163,mint,g)
       ball(.183,brass,x,2.786,0,g)
     }
     for(let y of [.481,2.11])brick(4.319,.213,.201,mint,0,y,.132,.034,g)
    }else if(i===1)P('beamI',0,.67,0,1.113)
    else{rust(0,true,true);small('oxygen',-.591,2.353,0,.776);small('water',.731,2.095,0,.514)}
    return ['保护漆层','耐蚀合金','氧气与水'][i]
   }
   if(k===52){
     floor()
     const ids=['can','teacup','tote']
     for(let j=0;j<3;j++){
      const p=P(ids[j],(j-1)*2.167,.036,0,(i===j?1.145:.698)*[1.101,1.048,.887][j])
      hoop(.983,.032,j===i?orange:steel,(j-1)*2.167,.075,0,false,g)
     }
     return ['易拉罐 · 罐身','陶瓷制品','塑料购物袋'][i]
   }
   if(k===55&&i!==2){
     floor()
     for(let s of [-1,1]){
       const jar=beaker(g,1.599*s,.027,0,1.082,2.54,.651,clear,s<0?'酸溶液':'强碱溶液')
       granules(jar,27,.864,.233,.103,chalk,i?'grain':'chip')
       const spoon=P('spoon',1.599*s,3.019,0,1.543,-.1)
     }
     return i?'Al(OH)₃ 与两种溶液':'Al₂O₃ 与两种溶液'
   }
   if(k===102||k===55){
     floor()
     const x=i===2?-1.551:0
     brick(2.682,1.141,1.892,steel,x,.61,0,.042,g)
     brick(2.553,1.108,1.914,alloy,x,.605,0,.02,g)
     if(i){
       brick(2.728,.122,1.921,mint,x,1.23,0,.029,g)
       tag('Al₂O₃',x,1.675,0,1.246)
       if(i===2)rust(1.555,true)
       else small('oxygen',-.08,2.358,0,.65)
     }
     fixed('Al',x,.641,1.015,1.063,.428,textInk,g)
     return ['铝 · 表面剖示','氧化膜 · 厚度放大','致密与疏松'][i]
   }
   if(k===58||k===122){
    const kind=k===58?[1,2,3][i]:i
    if(kind<=1){
      floor()
      const a=P('wafer',-1.746,1.313,0,.974,-.232),b=P('chipCase',1.585,1.166,.076,.832,.178)
      a.rotation.x=.777;b.rotation.x=.796
      hoop(1.498,.045,orange,kind?1.586:-1.75,1.24,-.118,true,g)
    }else if(kind===2){
      fibers(0,0,0)
    }else{
      floor(.746)
      for(let j=0;j<4;j++)brick(3.397,.124,1.788,0x60d5d1,0,.17+.249*j,0,.014,g,ghost(.465))
      brick(.153,1.788,1.932,0x60d5d1,-1.811,.978,0,.023,g,ghost(.585))
    }
    return ['单晶硅 · 晶圆','集成电路','光纤 · 石英纤芯','钠钙玻璃'][kind]
   }
   if(k===103){
      for(let j=0;j<5;j++){
         if(i!==0)brick(4.195,.272,2.143,0xd5a441,.322*j,.295*j,0,.031,g,ghost(.298))
         if(i!==1)for(let n=-6;n<=6;n++){
          if(j%2)rod([n*.291+.325*j,.295*j,-1.112],[n*.291+.325*j,.295*j,1.123],.064,0x32a9be,g)
          else rod([-2.104+.325*j,.295*j,n*.16],[2.101+.325*j,.295*j,n*.16],.064,0x6190da,g)
         }
      }
      g.rotation.set(.331,.3,0)
      return ['编织玻璃纤维','树脂基体 · 分层示意','复合截面'][i]
   }
   if(k===96){
      floor(.774)
      for(let v=0;v<3;v++)for(let j=0;j<4;j++){
        const x=1.119*(j-1.5)
        brick(1.104,.511,.754,0xae573b,x,.267+.529*v,0,.032,g)
      }
      brick(4.441,1.581,.081,i===2?0xe7dfcd:0xecf3fe,0,.816,.424,.039,g)
      fixed(i===2?'CaCO₃':'Ca(OH)₂',0,.782,.48,2.547,.536,textInk,g)
      if(i>0){small('carbon',-.221,3.247,0,.731);arrow([.08,2.809,.247],[.08,1.687,.247])}
      return ['石灰浆','二氧化碳','碳酸钙'][i]
   }
   if(k===77){
     floor()
     const device=P('meter',-1.732,.051,0,1.218)
     const data=['PM 2.5 ↓','CO₂ ？','独立测量'][i]
     fixed(data,-1.73,1.316,.766,2.014,.419,'#8affc4',g)
     P('radio',-2.239,2.74,-.275,.621)
     if(i!==1){
       for(let j=0;j<14;j++)
         ball(.068+.069*cos(j*7)**2,steel,1.784+.898*sin(j*4.962),1.125+.877*cos(j*1.737),.481*cos(j),g)
     }
     if(i!==0)small('carbon',1.693,i===1?1.849:2.843,0,.842)
     return ['颗粒物监测','温室气体监测','不能互代的读数'][i]
   }
   if(k===128){
      floor()
      for(const s of [-1,1]){
        const x=s*1.572
        const pan=dish(g,x,.277,0,1.21,s<0?'甲 · 粉末':'乙 · 块状')
        if(s<0)granules(pan,131,.848,.514,.126,0x7fa3bf,'chip')
        else brick(1.033,.819,1.092,0x7fa3bf,0,.435,0,.059,pan)
        if(i===2||s===2*i-1)arrow([x,2.145,0],[x,1.529,0],orange)
      }
      return ['颗粒与表面积','整体外表面','相同质量的样品'][i]
   }
   if(k===131||k===132){
     const inert=k===132
     floor(.784)
     const chamber=beaker(g,0,0,0,1.599,2.733,0,clear,'',0)
     P('cell',0,2.718,0,[1.593,1,1.593])
     if(!inert){
       const deposit=rig(-.726,0,0,1,0,chamber),right=rig(.739,0,0,1,0,chamber)
       granules(deposit,i?51:18,.674,i?.631:.312,.098,0xffde9f)
       granules(right,21,.642,.413,.12,chalk)
     }
     for(let j=0;j<9;j++){
       const x=1.067*sin(j*4.987),z=.913*cos(j*2.34),y=.954+.601*(j%3)+.048*sin(j)
       if(inert){
         ball(.145,j%2?blue:mint,x,y,z,chamber)
         if(i&&j<6)ball(.112,amber,-x,y+.279,-z,chamber)
       }else small('carbon',x,y,z,.248,[.11,j*.506,j*.431])
     }
     return (inert?['密闭容器','加入惰性气体','定温 · 定容']:['CaCO₃ ⇌ CaO + CO₂','增加碳酸钙','气体分压'])[i]
   }
 },{pitch:.324,yaw:-.227})
}

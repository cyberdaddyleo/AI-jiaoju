import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

import {ionsIn} from './solutions.js'
export const changesCases=[8,9,11,12,15,17,40,42,44,48,62,69,73,98,99,100,109,110,114,116,118]
const guide={
 8:'两物结合 先看反应物与生成物各有几种。|分解 观察一种物质分解后的产物种类。|置换 比较反应前后的单质和化合物。',
 9:'沉淀 两种可溶性盐溶液混合后有固体生成。|气体 可见气泡从固体表面逸出。|中和 没有明显现象时，也可能生成水。',
 11:'氯化银 从微粒角度比较反应前后的银离子和氯离子。|水 氢离子和氢氧根结合，电荷怎样变化？|硫酸钡 二价离子按怎样的比例结合成难溶盐？',
 12:'放出气体 观察酸与碳酸盐反应时产生的气泡。|白色沉淀 结合银离子分析氯离子的去向。|蓝色沉淀 回忆铜离子与氢氧根的反应。',
 15:'食盐水 均一、透明，静置不分层。|油与水 分散的小液滴可以聚并形成液层。|粉笔灰 注意颗粒能否在重力作用下沉降。',
 17:'食盐 溶于水的部分完全电离，红蓝表示离子。|醋酸 大部分粒子仍然以分子形式存在。|蔗糖 小球表示完整的中性分子。',
 40:'冰水 两种状态下微粒的种类是否相同？|海水 已过滤的海水仍含可溶的盐。|氧气 比较微粒，看是否只有同一种分子。',
 42:'主要成分 对照体积分数最大的一段。|支持燃烧 找到接近五分之一的部分。|稀有气体 少量成分里也有相对含量较大的气体。',
 44:'水样甲 相同条件下，观察泡沫与浮渣。|水样乙 对照另一杯的泡沫量。|水垢 壶壁上的水垢含有钙镁化合物。',
 48:'锌片 金属表面生成红色固体。|铜片 溶液颜色变化，观察析出的金属。|作对照 铜片放入硫酸锌，观察是否发生变化。',
 62:'现象 直接描述观察到的状态变化。|推论 由现象推断气体成分，结论需要证据。|对照 明确哪一杯用于比较。',
 69:'温度 在同样压强下先比较温度。|体积 粒子数相同，温度不同时体积可以不同。|条件 判断体积比前，哪些条件应保持相同？',
 73:'相同压强 注意两种液体的沸点。|液氮先沸腾 比较负数温度的高低。|继续升温 氧气的沸点高于氮气。',
 98:'氯化钠 观察在水中分散的两种离子。|硝酸钾 比较另一份溶液的粒子。|混合 混合后没有生成气体、沉淀或弱电解质。',
 99:'甲与乙 甲能使乙的离子还原成金属乙。|乙与丙 观察第二次置换后的沉积物。|活动性 由两条证据推断三者的先后顺序。',
 100:'开始 铁片和硫酸铜溶液分处两相。|置换 有铁溶解，同时有铜析出。|质量差 固体变化量等于析出的铜减去消耗的铁。',
 109:'同温同压 比较两个相同体积的容器。|数粒子 等体积理想气体含有相同数目的分子。|比质量 保持物质的量相同，比较摩尔质量。',
 110:'液态水 18 克水在题设条件下主要为凝聚态。|气体 比较相同物质的量下两种状态的体积。|适用条件 检查状态、压强和温度是否满足要求。',
 114:'无光时 两杯分散系看起来都均匀透明。|照射 从侧面观察光通过时的路径。|比较 产生光散射的粒子大小有什么不同？',
 116:'纯碱 比较每个化学式单位的碳原子数。|小苏打 同样数量的化学式单位含多少碳原子？|守恒 结合反应条件，关注碳元素的去向。',
 118:'铝离子 起初溶液中没有可见沉淀。|出现沉淀 观察固体量变化的趋势。|继续加碱 氢氧化铝与过量强碱反应后固体减少。'
}
export function gases(d,g,L,x,y,code,n=6,tag='',h=2.683,k=1){
 const a=d.rig(x,y,0,k,0,g)
 const vessel=L.beaker(a,0,0,0,1.171,h,0,clear,'',0)
 d.piece('cell',0,h,0,[1.156,.925,1.156],0,a)
 if(tag)d.fixed(tag,0,h*.19,1.223,1.984,.342,textInk,a,'#fcfcff')
 for(let j=0;j<n;j++){
  const p=[.713*(j%3-1),.831+(floor(j/3)+.36)*(h-.891)/ceil(n/3),.496*cos(j*2.49)]
  if(code==='Ar')bead(d,'Ar',p,a,.166,false)
  else molecule(d,code,a,{size:code==='carbon'?.209:.293,xyz:p,rotation:[j*.21,j*.712,j*1.114],selectable:false})
 }
 return vessel
}
export async function changes(c,k){
 const d=await desk(c,'hardware wetlab analyst industry')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return station(d,guide[k],(g,i,L)=>{
  const {beaker,bulb,dish,ph,therm,drop,sample,level,electronic,granules,bubbles}=L
  const P=(id,x=0,y=0,z=0,size=1,u=0)=>piece(id,x,y,z,size,u,g)
  const stage=(w=1)=>P('island',0,0,0,[w,1,1])
  const tag=(t,x,y,z,w=1.993,col=textInk)=>fixed(t,x,y,z,w,.343,col,g,'#f8fbff')
  const to=(a,b,col=orange)=>vector(a,b,col,g,.041)
  const small=(id,x,y,z,size=.687,rotation=[0,0,0])=>molecule(d,id,g,{xyz:[x,y,z],size,rotation,selectable:false})
  if(k===8&&i!==2){
    stage()
    const pan=dish(g,-1.894,.26,0,.987,i?'CaCO₃':'CaO')
    granules(pan,51,.912,.458,.127,0xbac4c6)
    to([-.675,1.162,.046],[.677,1.162,.046])
    const after=dish(g,1.768,.257,0,.983,i?'CaO':'Ca(OH)₂')
    granules(after,43,.792,.501,.131,white,'cube')
    if(i)small('carbon',1.937,1.83,0,.667)
    else{drop(g,-1.87,2.121,0,sky,1.113);tag('H₂O',-.884,2.675,0,1.24)}
    return i?'CaCO₃ → CaO + CO₂':'CaO + H₂O → Ca(OH)₂'
  }
  if(k===9||k===11||k===12||k===118){
    const mode=k===118?i===0?'raw':i===1?'gel':'dissolved':k===9?['silver','gas','neutral'][i]:k===11?['silver','neutral','barium'][i]:['gas','silver','copper'][i]
    const [formula,spread,label,color]={
     raw:['Al³⁺','Al³⁺','无沉淀',clear],gel:['Al³⁺ + 3OH⁻','Al(OH)₃','白色沉淀',chalk],
     dissolved:['Al(OH)₃ 与过量强碱','可溶含铝物种','固体减少',chalk],
     silver:['Ag⁺ + Cl⁻','AgCl','白色沉淀',chalk],gas:['碳酸盐与酸','CO₂','气泡逸出',clear],
     neutral:['H⁺ + OH⁻','H₂O','无明显现象',clear],barium:['Ba²⁺ + SO₄²⁻','BaSO₄','白色沉淀',chalk],copper:['Cu²⁺ + 2OH⁻','Cu(OH)₂','蓝色沉淀',cupric]
    }[mode]
    stage(.865)
    const vessel=beaker(g,-1.309,0,0,1.132,2.731,.685,clear)
    if(mode==='gas'){
      granules(vessel,28,.816,.298,.12,alloy)
      bubbles(vessel,28,.776,2.361,.231)
      small('carbon',1.341,1.579,0,.714)
    }else if(mode==='neutral')small('water',1.359,1.57,0,1)
    else{
      const a=dish(g,1.389,.253,0,.899)
      if(mode!=='raw'){
       granules(vessel,mode==='dissolved'?5:51,.858,mode==='dissolved'?.06:.576,.026,color,'grain')
       if(mode!=='dissolved')granules(a,38,.869,.598,.105,color)
      }
      tag(spread,1.42,1.255,0,2.388)
    }
    tag(label,1.341,2.674,0,2.293)
    return formula
  }
  if(k===15||k===17||k===98){
    stage()
    for(let j=0;j<3;j++){
     const x=(j-1)*2.181
     const a=beaker(g,x,.011,0,.917,2.427,k===15&&j===1?.466:.754,clear,'',0)
     const name=(k===15?['食盐水','油和水','粉笔灰']:k===17?['NaCl','CH₃COOH','蔗糖']:['NaCl','KNO₃','混合后'])[j]
     tag(name,x,2.913,0,1.671,i===j?warm:textInk)
     if(i===j)hoop(.977,.045,orange,0,.058,0,false,a)
     if(k===15){
        if(j===1){
          level(a,.917,.681,1.219,lemon,.65)
          bubbles(a,7,.531,.641,.381,lemon,true)
        }
        if(j===2){granules(a,36,.827,.374,.077,chalk);bubbles(a,17,.61,1.113,.429,alloy,true)}
     }else if(k===17)ionsIn(d,a,j===1?7:8,j===1?['+', '−','+~−','+~−','+~−','+~−','+~−']:j?['sugar']:['+','−'],2,1.546,.137,.802)
     else ionsIn(d,a,j===2?8:4,j===2?['K⁺','Cl⁻','Na⁺','NO₃⁻']:j?['K⁺','NO₃⁻']:['Na⁺','Cl⁻'],2,1.436,.214,.707)
    }
    return (k===15?['溶液','液滴分层','颗粒沉降']:k===17?['完全电离','部分电离','中性分子']:['Na⁺、Cl⁻','K⁺、NO₃⁻','离子共存'])[i]
  }
  if(k===40){
    stage(.721)
    if(i===2)gases(d,g,L,0,0,'oxygen',9,'O₂')
    else{
     const a=beaker(g,0,0,0,1.182,2.463,.656,clear,i?'过滤后的海水':'冰和水')
     if(!i)for(let j=0;j<5;j++){const u=j*2*PI/5
       const o=brick(.553,.544,.574,0x7dc9ed,.659*cos(u),1.689,.683*sin(u),.071,a)
       o.rotation.set(j*.31,j*.853,.218)}
     else ionsIn(d,a,4,['+','−'],2,.466,.172,1.037)
    }
    return ['H₂O · 两种物态','溶解的盐','只含 O₂'][i]
  }
  if(k===42){
    stage()
    const active=['nitrogen','oxygen','Ar'][i]
    gases(d,g,L,-1.874,0,active,6,['N₂','O₂','Ar'][i],2.548,.931)
    const p=rig(1.312,1.517,0,1,0,g)
    p.rotation.x=PI*.503
    const ranges=[0,.78,.99,.9993,1]
    for(let j=0;j<4;j++){
       const span=(ranges[j+1]-ranges[j])*PI*2
       const plan=mesh(new T.CylinderGeometry(1.339,1.339,j===i?.443:.197,98,1,false,2*PI*(ranges[j]-.221),span),[blue,red,amber,alloy][j],0,0,0,p)
       if(i===j)plan.position.y=.168
    }
    return ['氮气 · 约 78%','氧气 · 约 21%','氩气 · 约 0.93%'][i]
  }
  if(k===44){
    stage()
    for(let j=0;j<2;j++){
     const a=beaker(g,(j-.5)*3.211,0,0,1.077,2.42,.613,clear,j?'乙':'甲')
     granules(a,j?56:9,.929,j?.696:.194,1.567,j?0xe0eff8:0xe0c48b,'grain')
     if(j===0)bubbles(a,13,.746,.262,1.448,0xcca66a,true)
    }
    if(i===2){
     const cup=P('teacup',0,.038,1.39,.925)
     const a=rig(0,.284,1.416,.819,0,g)
     granules(a,34,.68,.627,.036,0xb4ae9f)
    }
    return ['少泡沫 · 多浮渣','多泡沫 · 少浮渣','水垢示意'][i]
  }
  if(k===8||k===48||k===99||k===100){
    stage()
    const fe=k===100,a=fe?['Fe','CuSO₄','Cu']:k===99?[['甲','乙的盐','乙'],['乙','丙的盐','丙'],['甲','丙的盐','丙']][i]:k===8?['Zn','CuSO₄','Cu']:[['Zn','CuSO₄','Cu'],['Cu','AgNO₃','Ag'],['Cu','ZnSO₄','—']][i]
    for(let j=0;j<2;j++){
     const changed=j===1&&a[2]!=='—'&&(!fe||i>0)
     const color=changed?(fe?0x75b991:a[2]==='Ag'?cupric:clear):a[1]==='CuSO₄'?cupric:clear
     const x=(j-.5)*3.188,b=beaker(g,x,.023,0,1.079,2.234,.637,color,'',6)
     const slab=brick(.832,2.981,.161,elementColors[a[0]]||steel,0,1.692,0,.031,b)
     if(fe)slab.material.color.set(steel)
     if(changed)for(let v=0;v<31;v++){
       ball(.082+.041*sin(v*2.457),elementColors[a[2]]||tan,.338*cos(v*2.54),.309+v*.034,.11,b)
     }
     fixed(a[0],0,2.714,.116,.676,.395,'#fff',b,'#184264')
     tag(j?changed?'析出 '+a[2]:fe?'铁片':'无析出':a[1],x,.531,1.134,1.498)
    }
    return fe?['铁片与硫酸铜','Fe → Fe²⁺','失去 Fe · 得到 Cu'][i]:a[0]+' 与 '+a[1]
  }
  if(k===62||k===114){
    const scatter=k===114
    stage()
    for(let j=0;j<2;j++){
      const x=(j-.5)*3.081,p=beaker(g,x,.018,0,1.02,2.456,.661,j===1&&!scatter?0xb9c5c0:clear,'',0)
      tag(scatter?j?'乙':'甲':j?'实验组':'空气对照',x,.436,1.063,1.612)
      if(scatter&&i!==0){
         if(j)rod([-.936,1.126,.036],[.936,1.126,.036],.055,red,p,{transparent:true,opacity:.916,emissive:0xff2211,emissiveIntensity:.54}).renderOrder=6
         if(j&&i===2)bubbles(p,32,.927,.544,.882,white,true)
      }else if(!scatter){
         if(j===1){bubbles(p,38,.912,1.292,.207,white,true);disk(.984,1.517,white,0,.823,0,p,false,ghost(.697))}
         tube([[.112,.644,.107],[.112,2.614,.107],[.106,2.977,.095],[.691,3.238,.044]],.041,steel,p)
      }
    }
    if(scatter){
      rod([-3.67,1.132,.049],[-2.985,1.132,.049],.175,navy,g)
      if(i)for(let x of [-2.831,0,2.944])rod([x-.366,1.132,.049],[x+.377,1.132,.049],.015,red,g)
    }
    return (scatter?['均匀透明','从侧面观察','粒子与散射']:['直接观察','推断成分','相同条件的对照组'])[i]
  }
  if(k===116){
    stage()
    for(let j=0;j<2;j++){
      const x=(j-.5)*3.199
      const a=dish(g,x,.239,0,1.091,j?'NaHCO₃':'Na₂CO₃');granules(a,42,.826,.393,.048,chalk)
      if(i===j||i===2){
        if(i===2)small('carbon',x,2.034,0,.761)
        else small('carbonate',x,2.085,0,.741)
      }
    }
    return ['碳酸钠 · 1 mol','碳酸氢钠 · 1 mol','完全转化为 CO₂'][i]
  }
  if(k===73){
    stage()
    for(let j=0;j<2;j++){
      const x=(j-.5)*3.132
      const a=beaker(g,x,.038,0,1.066,2.412,i>j?.338:.655,j?cupric:clear,j?'液氧':'液氮')
      if(i>j)bubbles(a,31,.848,2.337,.631)
      tag(j?'−183 ℃':'−196 ℃',x,3.358,0)
    }
    return ['液态空气 · 示意','较低沸点','比较先后顺序'][i]
  }
  if(k===69||k===109||k===110){
    stage()
    if(k===110){
      const b=beaker(g,-1.481,.022,0,1.075,2.69,.494,clear,'18 g 液态水')
      gases(d,g,L,1.531,0,'oxygen',8,'气体对照',2.689)
      if(i===2)tag('0 ℃ · 101 kPa',0,3.953,0,2.876)
      return ['液态','气体','检查适用条件'][i]
    }
    for(let j=0;j<2;j++){
     const a=(j-.5)*3.29
     gases(d,g,L,a,0,k===69?'oxygen':j?'nitrogen':'carbon',8,k===69?j?'较高温度':'较低温度':j?'N₂':'CO₂',k===69?j?3.109:2.214:2.628)
    }
    return (k===69?['同一压强','相同粒子数','温度造成的差异']:['同温同压','等体积','44 g/mol 与 28 g/mol'])[i]
  }
 })
}

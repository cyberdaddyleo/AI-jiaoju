import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {flatPart} from './slide.js'
const coral=0xdd5042,plasma=0xffc649,vein=0x3b83cf,artery=0xd03038,fat=0xf2a251
function blood(d,g,x,y,z,r=.274,rot=.101){
 const o=flatPart(d,'biconcave',g,x,y,z,r,0,.397+rot)
 o.rotation.z=rot
 o.scale.z*=.84
 return o
}
function cells(d,g,count=8){
 for(let j=0;j<count;j++){
   let x=(j-(count-1)/2)*4.78/count
   blood(d,g,x,-.016+.16*sin(j*2.18),.096*sin(3.81*j),.212+.019*sin(j),.432*cos(2*j))
 }
}
function capillary(d,g,y=0,dir=1,n=9){
 const b=d.rig(0,y,0,1,0,g)
 d.rod([-2.594,0,0],[2.594,0,0],.431,coral,b,d.ghost(.272))
 for(let s of [-1,1]){
   d.hoop(.431,.028,artery,s*2.59,0,0,true,b).rotation.y=PI*.5
   for(let j=0;j<8;j++)oval(d,b,(j-3.5)*.621,s*.425,0,.372,.042,.218,0xe88a7c)
 }
 cells(d,b,n)
 if(dir)d.vector([-1.881*dir,0,.484],[1.931*dir,0,.484],dir===1?artery:vein,b,.023)
 return b
}
function nutrient(d,g,x,y,z,c=amber){return d.ball(.083,c,x,y,z,g)}
export async function body(c,k){
 if([21,25,52,111,117].includes(k))return systems(c,k)
 if([104,105,110,112,177,186].includes(k))return gut(c,k)
 const d=await desk(c,'organelle thorax organs')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===0){
  const heart=await c.load('heart.glb')
  return museum(d,'一个细胞 看单个红细胞的双凹形态。|一片组织 许多心肌细胞和细胞间质共同构成。|一个器官 心脏由多种组织构成，完成泵血。',[
   ['红细胞 · 表面积与运输',[o=>blood(d,o,0,0,0,1,.58)]],['心肌 · 多个细胞相互连接',['heartMuscle']],['心脏 · 器官水平',[g=>g.add(heart)]]],{bed:false})
 }
 if(k===18){
  const vessel=rig()
  const layer=rod([-2.559,0,0],[2.559,0,0],.967,plasma,vessel,ghost(.48))
  for(let s of [-1,1])hoop(.969,.048,brass,s*2.559,0,0,true,vessel).rotation.y=PI*.5
  const a=rig(),b=rig()
  for(let i=0;i<21;i++)blood(d,a,2.238*cos(i*2.39),.537*sin(i*2.339),.251*cos(i*3.121),.291,.372*sin(i*.866))
  piece('phagocyte',1.618,.155,-.327,.53,.191,vessel)
  for(let i=0;i<15;i++)mesh(new T.DodecahedronGeometry(.064+.023*sin(i)),0xb37bb6,1.334*cos(i*2.4),.563*sin(i*2.4),.163*cos(i*2.117)+.518,b)
  const areas=[layer,a,b]
  const card=plaque('血浆',[0,1.47,0])
  return steps('血浆 液体部分能运输多种物质。|红细胞 观察红细胞边缘与中央的厚度。|血小板 找到体积较小、形状不规则的碎片。',i=>{
    card.set(['血浆','红细胞','血小板'][i])
    layer.material.opacity=i===0?.32:.13
    ;[a,b].forEach((o,t)=>o.traverse(m=>{if(m.isMesh)m.material.emissive.setHex(i===t+1?0x752209:0)}))
  },{indexed:true,view:[.33,.298,1],links:areas,extent:[[0,1.917,0],[0,-1.819,0]],tween(i,f,t){
    const u=(j)=>((f===j?1-t:0)+(i===j?t:0))
    for(let j=0;j<b.children.length;j++)b.children[j].scale.setScalar(1+1.171*u(2))
    a.position.z=.768*u(1)
  }})
 }
 if(k===19)return showcase(d,'离开心脏 红色箭头标明血流离开心脏。|回到心脏 比较管壁、管腔和静脉瓣。|物质交换 薄壁有利于和周围组织交换物质。',(g,i)=>{
   if(i===2){
    capillary(d,g,0,0,10);for(let j=0;j<8;j++){
     const x=(j-3.5)*.598,v=(j%2?1:-1)
     oval(d,g,x,1.112*v,-.179,.411,.306,.351,0xffbe99)
     vector([x,.314*v,.281],[x,.875*v,.204],v>0?blue:orange,g,.022)
    }
   }else{
    const o=rig(0,0,0,1,-.51,g),r=i?.731:.517
    for(let m=0;m<=1;m++){
     const t=m?r:.914
     const ob=mesh(new T.CylinderGeometry(t,t,3.911,55,1,true,0,PI*1.63),m?(i?0x4a99ce:0xcd574b):i?vein:artery,0,0,0,o,{side:T.DoubleSide})
     ob.rotation.z=PI/2
    }
    const ring=new T.RingGeometry(r,.914,56,1,.061,PI*1.632)
    for(let s of [-1,1]){
     const edge=mesh(ring,i?0xaacbdd:0xfca797,s*1.955,0,0,o,{side:T.DoubleSide});edge.rotation.y=1.571
     if(i)tube([[.348,s*r,0],[-.106,s*.56,0],[-.344,s*.199,0]],.103,0xf6d5a3,o)
    }
    vector([i?2.62:-2.62,.01,.071],[i?-2.624:2.62,.01,.071],i?blue:red,o,.059)
    flag(d,g,'心脏侧',-1.964,-1.195,0,1.671)
   }
   return {title:['动脉 · 管壁较厚','静脉 · 较大的管腔','毛细血管 · 单层内皮细胞'][i]}
 },{pitch:.26})
 if(k===20||k===55)return showcase(d,k===20?'在肺部 氧从肺泡进入血液。|随血运输 大部分氧与血红蛋白结合。|到组织 二氧化碳从组织进入血液。':'血管内 观察红细胞周围的液体。|组织之间 观察血管外细胞间隙中的液体。|淋巴管 组织液的一部分进入毛细淋巴管。',(g,i)=>{
   const oxygen=k===20
   const vessel=capillary(d,g,oxygen&&!i?-.261:.176,0)
   if(oxygen){
    if(i===0)piece('alveoli',0,1.401,-.92,.689,.061,g)
    if(i!==0)for(let j=0;j<6;j++)oval(d,g,(j-2.5)*.846,-1.129,.091,.522,.385,.373,0xfeb79f)
    for(let j=0;j<9;j++){
     const x=(j-4)*.477,y=[1.137,.222,-1.044][i]
     let col=i===2?steel:blue
     ball(.079,col,x,y,.346,g)
     if(i===2)for(let s of [-1,1])ball(.06,red,x+.122*s,y,.343,g)
     if(i!==1&&j%2===0)vector([x,y*.77,.427],[x,-.136,.396],i===2?orange:blue,g,.024)
    }
    if(i===1)vector([-2.198,1.179,.148],[2.176,1.179,.134],artery,g,.041)
   }else{
    vessel.position.y=.938
    for(let j=0;j<6;j++){
      const x=(j-2.5)*.859
      oval(d,g,x,-.312,0,.358,.348,.409,0xf2b690)
      ball(.116,0xac535b,x+.033,-.264,.342,g)
    }
    rod([-1.917,-1.32,.019],[2.476,-1.32,.019],.272,lime,g,ghost(.489))
    ball(.272,0x83b54f,-1.916,-1.317,.021,g)
    for(let a=0;a<22;a++)nutrient(d,g,-1.973+a*.191,[.94,.265,-1.31][i]+.088*sin(a*2.425),.314,[amber,blue,mint][i])
    if(i===2)for(let j=-2;j<=2;j++)vector([j*.862+.004,.219,.277],[j*.862,-1.156,.274],mint,g,.017)
   }
   return {title:(oxygen?['肺泡和毛细血管','红细胞运氧','组织与毛细血管']:['血浆','组织液','淋巴液'])[i]}
 },{pitch:.214,yaw:.031})
 if(k===107)return showcase(d,'横截面 甲的总横截面积为乙的 5 倍。|等流量 单位时间内两处流过相同体积的血。|比速度 相同体积除以横截面积，比较前进距离。',(g,i)=>{
  for(let s of [-1,1]){
    const y=s*.924,r=s===1?.714:.714/sqrt(5)
    rod([-2.618,y,0],[2.62,y,0],r,s===1?blue:orange,g,ghost(.22))
    for(let q of [-1,1])hoop(r,.039,s===1?blue:orange,q*2.618,y,0,true,g).rotation.y=1.571
    if(i){
     const w=s===1?.831:4.155
     rod([-2.48,y,0],[-2.48+w,y,0],r*.883,s===1?sky:brass,g,ghost(.746))
     vector([-2.227,y,r+.106],[-2.227+w,y,r+.106],navy,g,.034)
    }
    flag(d,g,(s===1?'甲 ':'乙 ')+(i===2?s===1?'v':'5v':s===1?'5S':'S'),1.975,y,r+.227,1.384)
  }
  return {title:['甲乙两处 · 面积之比 5∶1','同一时间内 · 通过相同体积','平均流速与总横截面积成反比'][i]}
 },{yaw:.383,pitch:.162})
 return showcase(d,'舒张 血液从左心房流入左心室。|收缩 房室瓣关闭，防止血液回流。|射血 主动脉瓣开放，血液进入主动脉。',(g,i)=>{
    const x=-.612
    for(const s of [-1,1]){
     const y=s>0?1.121:-1.006
     oval(d,g,x,y,0,s===1?.827:1.064,.987,.65,0xe56059,ghost(.467))
     flag(d,g,s>0?'左心房':'左心室',-2.329,y,.48,1.548)
    }
    tube([[.067,-.614,0],[.777,.06,0],[1.033,1.591,0],[1.577,1.808,0],[2.016,1.211,0]],.312,red,g,ghost(.471))
    for(let s of [-1,1]){
     rod([x+.587*s,.086,.036],[x+(i?.037:.311)*s,i?.163:-.432,.039],.089,0xd59847,g)
     rod([.806+s*.28,.364,.078],[.8+s*(i===2?.249:.024),i===2?.742:.423,.083],.061,amber,g)
    }
    if(i===0)vector([x,1.526,.451],[x,-.947,.463],red,g,.053)
    if(i===2)vector([.61,-.122,.28],[1.026,1.421,.312],red,g,.044)
    flag(d,g,'二尖瓣',-1.989,.065,.627,1.518,warm)
    flag(d,g,'主动脉',2.199,.3,.491,1.342,oxide)
    return {title:['左心室舒张','左心室开始收缩','主动脉射血'][i]}
 },{pitch:.071})
}

async function systems(c,k){
 const d=await desk(c,'organs thorax organelle')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===25){
   const ovaries=[-1,1].map(s=>piece('ovary',1.099*s,-.101,0))
   const ov=piece('oviducts'),wall=piece('uterus')
   const groups=[ovaries,ov,wall],points=[[-1.128,-.073,.24],[-.884,.627,.125],[-.13,.267,.519]]
   const p=ball(.082,amber,...points[0]),mark=plaque('',points[0],oxide)
   mark.userData.offset=[-.145,-.139]
   const route=new T.CatmullRomCurve3([points[0],[-1.347,.155,.155],[-1.209,.533,.145],points[1],[-.476,.654,.19],[-.337,.478,.439],points[2]].map(q=>d.vec(...q)))
   return steps('卵巢 卵巢产生卵细胞并分泌有关激素。|输卵管 受精通常在输卵管内完成。|子宫 早期胚胎在子宫内膜着床。',i=>{
    mark.set(['卵巢','输卵管','子宫内膜'][i],points[i])
    for(let t=0;t<3;t++)for(let o of [groups[t]].flat())o.material.emissive.setHex(t===i?0x612009:0)
   },{indexed:true,links:groups,view:[.19,.21,1],extent:[[0,1.263,0],[0,-1.256,0]],tween(i,f,t){route.getPoint((f*(1-t)+i*t)*.5,p.position)}})
 }
 if(k===117)return showcase(d,'结构 胎盘附着于子宫壁，脐带连接胎盘与胎儿。|氧和营养 观察母体一侧向胎儿一侧的物质交换。|代谢产物 二氧化碳等可经胎盘进入母体血液。',(g,i)=>{
   const face=brick(4.892,.442,1.424,0xe46565,0,1.461,0,.117,g)
   const bed=oval(d,g,0,.802,0,2.127,.65,.744,0xda655c,ghost(.524))
   for(let j=0;j<9;j++){
    const x=-1.674+j*.421
    tube([[.143*x,-.397,.04],[.55*x,.061,.117],[x,.412,.106],[x+.168,.928,.041]],.059,j%2===1?vein:artery,g)
   }
   for(let s of [-1,1])tube(range(34,j=>[.166*s*sin(j*.338),-2.16+.061*j,.18*cos(j*.338)*s]),.117,s===1?artery:vein,g)
   for(let j=-2;j<=2;j++)if(i!==0){
    const sign=i===1?1:-1
    vector([j*.758,.882+.681*sign,.757],[j*.758,.878-.679*sign,.692],i===1?mint:amber,g,.033)
   }
   flag(d,g,'母体侧',0,2.046,0,1.915)
   flag(d,g,'胎盘',2.071,.711,.792,1.106,oxide)
   flag(d,g,'脐带',-.887,-.918,.074,1.103)
   flag(d,g,'胎儿侧',1.171,-1.864,0,1.895)
   return {title:['胎盘绒毛 · 交换示意','氧和营养物质','二氧化碳等代谢产物'][i]}
 },{pitch:.145,yaw:.169})
 if(k===52){
  const a=rig()
  const parts=['germDisk','yolk','shell'].map(n=>flatPart(d,n,a,0,0,0,1,0,.346))
  const points=[[.171,-.141,.656],[.466,-.22,.533],[1.214,.62,.074]]
  const pin=d.pin('',[0,0,0],parts[0],oxide);pin.userData.offset=[.194,-.225]
  const mark=hoop(.177,.017,red,.17,.678,.142,false,parts[0])
  return steps('胚盘 观察卵黄表面的小圆盘。|卵黄 鸟胚发育所需的主要营养来自这里。|卵壳 外层有许多微小气孔，便于气体交换。',i=>{
    const [x,y,z]=points[i]
    d.change(pin,['胚盘','卵黄','卵壳'][i],true,[x,z,-y]);mark.visible=i===0
    parts.forEach((q,j)=>q.material.emissive.setHex(i===j?0x452005:0))
   },{indexed:true,view:[0,.016,1],links:parts,extent:[[0,1.427,0],[0,-1.317,0]]})
 }
 if(k===111)return showcase(d,'原尿 每日形成原尿约 180 L。|尿液 放大看图中保留的一小部分。|重吸收 观察返回体内的 99 格占比。',(g,i)=>{
   for(let j=0;j<100;j++)brick(.298,.298,.237,i&&j===99?orange:i===2?mint:sky,(j%10-4.5)*.335-1.235,(floor(j/10)-4.5)*.335,0,.05,g)
   flag(d,g,['180 L','1.8 L','178.2 L'][i],1.879,.144,0,2.221,i===1?warm:wet,'#ffffff',.631)
   flag(d,g,['原尿','最终排出','重吸收'][i],1.879,.912,0,1.916)
   if(i===1)vector([1.601,.473,0],[.562,1.472,0],orange,g,.031)
   return {title:'每一格代表 1.8 L · 体积比例示意'}
 },{pitch:.169,yaw:.069})
 return showcase(d,'滤过 部分血浆成分越过过滤结构进入肾小囊。|重吸收 水和有用物质从肾小管进入血液。|去向 沿两侧输尿管找到储存尿液的器官。',(g,i)=>{
  if(!i){
   piece('nephron',0,0,0,1,.031,g)
   for(let t=-2;t<=2;t++){
    const y=t*.631
    vector([.394*cos(y),.433*sin(y),.444],[.875*cos(y),.981*sin(y),.416],sky,g,.022)
   }
   tube([[.797,-.46,0],[1.42,-.78,.166],[1.68,-.21,.071],[2.036,-.061,0]],.138,fat,g)
  }else if(i===1){
   capillary(d,g,-.698,0)
   rod([-2.573,.757,0],[2.538,.757,0],.362,amber,g,ghost(.449))
   for(let j=-4;j<=4;j++){
    const x=j*.522
    nutrient(d,g,x,.728,.311,j%2?mint:blue);vector([x,.599,.427],[x,-.53,.428],j%2?mint:blue,g,.022)
   }
   flag(d,g,'肾小管',.062,1.494,0,1.78)
   flag(d,g,'毛细血管',-.073,-1.643,0,1.982,oxide)
  }else{
   for(let s of [-1,1]){
    const a=piece('kidney',s*1.11,1.026,0,.732,0,g)
    a.scale.x*=-s
    tube([[s*.49,-.058,.119],[s*.428,-.566,.131],[s*.278,-.931,.158]],.061,0xe7ac55,g)
   }
   piece('bladder',0,-1.364,.04,1.029,0,g)
  }
  return {title:['肾小球与肾小囊','肾小管周围的物质交换','肾脏、输尿管与膀胱'][i]}
 },{pitch:.175,yaw:.132})
}

async function gut(c,k){
 const d=await desk(c,'organs thorax organelle')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===186||k===112){
   const liver=k===186
   return showcase(d,liver?'血糖下降 两餐之间仍需维持血糖供应。|肝糖原 肝脏可向血液释放葡萄糖。|肌糖原 肌糖原主要用于肌肉自身运动。':'胰腺 追踪消化液和激素的不同去向。|经导管 消化液经胰管进入小肠。|入血 胰岛细胞分泌的激素进入血液。',(g,i)=>{
     capillary(d,g,-1.033)
     if(liver&&i===2){
       for(let j=0;j<4;j++)piece('redFibre',-.944+.619*j,.986,0,.926,.321,g)
     }else if(liver)piece('liver',0,.177,0,1.481,.19,g)
     else{
      piece('pancreas',.308,.844,0,1,0,g)
      tube([[-.854,1.815,0],[-1.864,1.501,.011],[-1.947,.793,.04],[-1.471,.173,.054],[-.713,.157,0]],.237,0xf09266,g)
     }
     const endocrine=liver?i===1:i===2
     for(let j=0;j<20;j++){
       if(liver&&!i&&j>5)continue
       const x=(j*.731%1-.5)*3.431
       nutrient(d,g,x,-.917+.158*sin(2.44*j),.48,liver?amber:blue)
     }
     if(endocrine)for(let j=-1;j<=1;j++)vector([j*.711,.782,.569],[j*.626,-.633,.661],liver?orange:blue,g,.034)
     if(!liver&&i===1)vector([.213,1.06,.5],[-1.724,.52,.484],orange,g,.036)
     return {title:liver?['两餐之间','肝脏 · 血糖来源','骨骼肌 · 自身利用'][i]:['胰腺与胰管','外分泌途径','内分泌途径'][i]}
   },{pitch:.168,yaw:.123})
 }
 if(k===110)return showcase(d,'代谢产物 细胞呼吸产生二氧化碳。|呼气 二氧化碳由肺排出。|未消化残渣 食物残渣与细胞代谢废物来源不同。',(g,i)=>{
  if(!i){
   for(let t=0;t<3;t++)flatPart(d,'skinTile',g,t-1,0,0,.961)
   for(let j=-1;j<=1;j++)vector([j,.211,.191],[j,.911,.1],steel,g,.027)
  }else if(i===1){
   piece('alveoli',0,.03,0,.878,.39,g)
   vector([.476,1.04,.013],[1.71,1.485,.076],steel,g,.033)
  }else{
   const path=[[-1.572,-.942,0],[-1.572,1.227,0],[.068,1.059,0],[1.563,1.226,0],[1.489,-.441,0],[.441,-1.023,0],[0,-1.511,0]]
   tube(path,.336,0xd98a5b,g,ghost(.484))
   range(49,j=>{const t=j/48,p=new T.CatmullRomCurve3(path.map(p=>d.vec(...p))).getPointAt(t)
    ball(.143,brass,p.x+.097*sin(j*2.4),p.y,.016,g)})
  }
  return {title:['细胞 · 代谢产物','肺 · 呼出二氧化碳','大肠 · 未消化的食物残渣'][i]}
 },{pitch:.184})
 const layer=k===104,ca=k===105
 return showcase(d,layer?'平滑面 先看同样长度的一段内壁。|皱襞 表面弯曲，接触面积增加。|小肠绒毛 放大观察绒毛表面的起伏。':ca?'肠腔 食物中的钙先位于消化道内。|吸收 观察钙从肠腔向血液移动的方向。|维生素 D 维生素 D 有助于肠道对钙的吸收。':'肠腔 肠腔与外界相通。|上皮 观察消化液和组织液中间的细胞层。|细胞之间 组织液是内环境的组成部分。',(g,i)=>{
   if(layer&&i<2){
    brick(4.776,.229,1.816,coral,0,-.371,0,.101,g)
    for(let j=0;j<5;j++)tube(range(36,l=>[.133*l-2.332,-.138+(i?.546:0)*sin(l*PI/5)**2,.373*j-.768]),.212,0xf79d76,g)
   }else if(layer)piece('villi',0,0,0,1,-.336,g)
   else{
    capillary(d,g,-1.142)
    for(let j=0;j<8;j++)flatPart(d,'skinTile',g,(j-3.5)*.612,.023,.056,.584)
    for(let j=0;j<21;j++){
     const x=(j%11-5)*.414,y=(i===2&&j%2?-.47:.854)+.109*cos(j*2.169)
     nutrient(d,g,x,y,.244,ca?blue:i===2&&j%2?mint:amber)
    }
    if(ca&&i)for(let j=-2;j<=2;j++)vector([j*.773,.743,.194],[j*.773,-.787,.316],blue,g,.02)
    if(!ca||i===0)flag(d,g,'肠腔',0,1.39,.288,1.351)
    if(ca&&i===2)flag(d,g,'维生素 D',0,1.39,.288,2.236)
   }
   return {title:layer?['平滑内壁','皱襞与表面积','绒毛 · 局部放大'][i]:ca?'肠上皮 · 钙的吸收':'分清内外 · 消化道',legend:layer?[]:ca?[['钙',blue]]:[['消化液',amber],['组织液',mint]]}
 },{pitch:layer?.316:.114,yaw:layer?.274:.118})
}

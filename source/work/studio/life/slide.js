import {names as cellNames,notes as cellNotes} from './micro.js'
import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
const violetInk='#6339a7'
export function flatPart(d,name,g,x=0,y=0,z=0,s=1,angle=0,tilt=.217){
 const p=d.piece(name,x,y,z,s,0,g)
 p.rotation.set(PI*.5+tilt,angle,0,'ZXY')
 return p
}
export async function slide(c,k){
 if([6,138,141].includes(k))return membrane(c,k)
 if([1,74,75,131].includes(k))return tissue(c,k)
 const d=await desk(c,'pondlife organelle')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const flat=(name,g,...a)=>flatPart(d,name,g,...a)
 if(k===2||k===76){
   const g=rig(),shell=flat('slipper',g,0,0,0,1,.086,.104)
   const foods=[[.353,.495],[-.613,-.442],[1.222,.196],[-.87,.323]].map(([x,z])=>piece('foodPocket',x,0,z,1,0,shell))
   const out=[[-1.344,-.063],[1.483,-.147]].map(([x,z])=>piece('expeller',x,0,z,.853,0,shell))
   const marks=[[-1.632,-.681,.164],[.353,.495,.267],[-1.344,-.063,.333]]
   const markers=marks.map(([x,z,y],i)=>hoop([.276,.25,.388][i],.026,orange,x,y,z,false,shell))
   const captions=['纤毛','食物泡','伸缩泡']
   const pin=d.pin('纤毛',[0,.43,0],shell,textInk);pin.userData.offset=[.126,-.071]
   const mv=vector([1.633,1.206,0],[.769,1.206,0],mint)
   const os=range(6,i=>ball(.054,blue,0,0,0))
   const food=range(3,i=>ball(.054,brass,0,0,0))
   const stream=range(16,i=>ball(.044,sky,2.646*cos(i*2.4),1.696*sin(i*2.4),-.24,root,ghost(.285)))
   return steps(k===2?'体表 体表的纤毛协调摆动，帮助运动。|摄食 食物泡内的颗粒被消化。|排水 伸缩泡收缩时排出多余水分。':'运动 单个细胞依靠纤毛运动。|摄食 食物泡在一个细胞内完成消化。|调节水分 一个细胞也能独立进行多项生命活动。',i=>{
    markers.forEach((q,j)=>q.visible=j===i);d.change(pin,captions[i],true,[marks[i][0],marks[i][2]+.043,marks[i][1]])
    os.forEach(o=>o.visible=i===2);food.forEach(o=>o.visible=i===1);mv.visible=i===0
   },{indexed:k===2,view:[0,0,1],links:[shell,foods,out],ms:.97,extent:[[0,-1.974,0],[0,1.974,0],[-2.916,0,0],[2.916,0,0]],tween(i,f,t){
     g.position.x=i===0?.317*(1-t):0
     os.forEach((o,j)=>o.position.set(-1.349-.671*t-.054*j,-.049+t*.667+.105*j,.642))
     out.forEach(o=>o.scale.setScalar(i===2?.841-.317*sin(t*PI):.853))
     food.forEach((o,j)=>o.position.set(.182+.163*j+.56*t,-1.226+.239*j+t*.899,.337))
   }})
 }
 if(k===86||k===87||k===132){
   const shell=o=>flat('yeast',o)
   const simple=o=>flat('bacillus',o,0,0,0,1,.29)
   const virion=o=>{flat('capsid',o,0,0,0,1,0,.079);flat('filament',o,0,0,0,1,0,.079)}
   const film=o=>flat('filament',o)
   if(k===87)return museum(d,'整体 观察内部成分和外壳之间的位置关系。|内层 观察遗传物质，图示只表达空间关系。|对照 完整细胞中还能找到哪些结构？',[
    ['病毒 · 切面示意',[virion]],['遗传物质 · 示意',[film]],['比较结构复杂程度',[virion,'甲 · 病毒'],[simple,'乙 · 细胞']]],{bed:false})
   if(k===86)return museum(d,'两种结构 观察紫色遗传物质的周围。|甲 细胞质中能看到独立的细胞核。|乙 遗传物质所在区域没有核膜包围。',[
    ['比较 · 成形的细胞核',[shell,'甲'],[simple,'乙']],['甲 · 核膜内有遗传物质',[shell]],['乙 · 拟核区域',[simple]]],{bed:false})
   return showcase(d,'结构 观察中央未被核膜包围的遗传物质。|获得能量 蓝细菌能进行光合作用。|比较 细胞类型的判断依据是有无核膜。',(g,i)=>{
    if(i===2){
     for(const s of [-1,1]){
      const x=s*1.696
      illustrate(d,g,s===-1?simple:shell,x,.12,0,2.831,2.518,0,0)
      flag(d,g,s===-1?'无核膜':'有核膜',x,-1.581,0,1.572)
     }
    }else{
     const a=flat('bacillus',g,0,0,0,1.248,.133,.274)
     for(let s of [-1,1])for(let j=0;j<2;j++){
      const h=(.481-.099*j)*s
      tube([[-1.019,.061,h*.723],[0,.069,h],[1.018,.061,h*.774]],.038,mint,a)
     }
     if(i)for(let j=-1;j<=1;j++)vector([j+.382,1.624,.491],[j,.889,.49],orange,g,.041)
    }
    return {title:['蓝细菌 · 结构简图','含有光合色素','拟核与细胞核'][i],legend:i===2?[]:[['遗传物质',violet]]}
   })
 }
 if(k===72){
   const cells=await c.load('plant.glb')
   root.add(cells)
   const v=cells.getObjectByName('pPart5'),n=cells.getObjectByName('pPart0'),w=cells.getObjectByName('pPart4')
   // Three parts drive the guided comparison. Other visible organelles
   // remain addressable without moving on to an unrelated step.
   for(const i of [1,2,3,6,7,8,9])c.identify(cells.getObjectByName('pPart'+i),cellNames[i],cellNotes[i])
   v.material.vertexColors=false;v.material.color.setHex(0xa241ac);v.material.needsUpdate=true
   const pin=plaque('液泡',[-.566,0,.69],violetInk)
   return steps('液泡 紫甘蓝的花青素等色素存在于细胞液中。|细胞核 比较细胞核与液泡的位置和大小。|细胞壁 这层外部结构主要起支持和保护作用。',i=>{
    pin.set(['液泡','细胞核','细胞壁'][i],[[-.566,0,.69],[.786,.383,.751],[.212,-1.693,.236]][i])
    ;[v,n,w].forEach((o,j)=>o.material.emissive.setHex(i===j?0x432c06:0))
   },{view:[-.134,.306,1],links:[v,n,w]})
 }
 return inside(d,k)
}
function inside(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const flat=(name,g,...a)=>flatPart(d,name,g,...a)
 const ribo=o=>{
   flat('ribosome',o,0,0,0,1,0,.962)
   tube([[-1.5,0,.12],[-.561,-.193,.348],[.637,-.197,.318],[1.553,.131,.156]],.046,0x315995,o)
   let p=[.126,.41,0]
   range(9,j=>{
    const q=[.192*j-.141,.678+.163*sin(.83*j)+j*.066,.441*cos(j*.78)]
    rod(p,q,.035,orange,o);ball(.117,[orange,red,amber,lime][j%4],...q,o);p=q
   })
 }
 if(k===7)return museum(d,'合成 氨基酸在这里连接成多肽。|加工 扁平膜囊与小囊泡参与加工、分拣。|降解 多种水解酶在单层膜以内工作。',[
  ['核糖体 · 从信使 RNA 到多肽',[ribo]],['高尔基体 · 堆叠的膜囊',['golgi']],['溶酶体 · 酶与膜',[o=>flat('vesicle',o)]]],{bed:false})
 if(k===9){
   return showcase(d,'起点 糖酵解在细胞质基质中进行。|基质 丙酮酸进一步氧化，释放二氧化碳。|内膜 氧在内膜相关反应中参与生成水。',(g,j)=>{
    flat('mitoFold',g)
    if(j===0){
     range(8,i=>{const x=.233*i-1.148,y=1.731-.046*i
       ball(.115,lime,x,y,.031,g)})
     for(const s of [-1,1])vector([s*.283,1.312,.172],[s*.477,.473,.26],orange,g,.028)
    }else if(j===1){
     for(let i=0;i<6;i++){
      const t=i*PI/3,x=1.995*cos(t),y=1.382*sin(t)
      for(let s of [-1,0,1])ball(.089,s?red:steel,x+s*.156,y,.238,g)
      vector([x*.506,y*.4,.346],[x*.851,y*.825,.259],orange,g,.029)
     }
    }else{
     range(7,i=>{const x=(i-3)*.351
      ball(.069,red,x,.678,.487,g);ball(.068,red,x+.123,.714,.485,g)
      rod([x+.041,.558,.52],[x,.303,.411],.027,sky,g)
     })
     flag(d,g,'嵴 · 内膜折叠',0,-1.097,0,2.457)
    }
    return {title:['线粒体外 · 葡萄糖分解','线粒体基质 · CO₂ 释放','内膜 · 氧参与水的生成'][j]}
   })
 }
 if(k===139)return showcase(d,'合成 粗面内质网上有核糖体。|转运 囊泡包裹蛋白质并运送到高尔基体。|分拣 经加工的蛋白质由囊泡运往不同位置。',(g,i)=>{
   const p=flat('roughER',g,-3.488,.074,0,.94,0,.382)
   piece('golgi',1.308,-.628,.037,.862,-.156,g)
   vector([-1.229,.139,.524],[-.064,.139,.491],mint,g,.033)
   for(let j=0;j<4;j++)ball(.147,i===1?orange:sky,-1.125+.309*j,.372+.228*sin(j),.376,g)
   hoop([1.278,.756,1.344][i],.04,amber,[-2.012,-.662,1.285][i],.082,.839,true,g).scale.y=i===1?.758:1
   flag(d,g,'粗面内质网',-1.984,-1.609,0,2.246);flag(d,g,'高尔基体',1.337,-1.609,0,1.971)
   return {title:['分泌蛋白 · 起点','囊泡转运','加工和分拣'][i]}
 })
 return showcase(d,'定位 观察细胞核外的双层核膜。|放大 在核膜上找到由蛋白质组成的核孔。|方向 成熟的信使 RNA 从细胞核进入细胞质。',(g,i)=>{
   if(!i)flat('microNucleus',g,0,0,0,1,.349,.481)
   else{
    const a=flat('poreRing',g,0,0,0,1,0,i===1?.76:1.344)
    for(const s of [-1,1])for(let j=0;j<2;j++)brick(1.72,.103,1.046,0xb29bd6,1.366*s,(j-.5)*.236,0,.041,g).rotation.x=i===1?.735:.199
    if(i===2){
      tube(range(41,n=>[.156*sin(n*.751),.076*(n-20),.151*cos(n*.745)]),.045,orange,g)
      vector([.912,-1.357,.627],[.912,1.336,.627],orange,g,.024)
      flag(d,g,'细胞核',-.85,-1.186,0,1.291);flag(d,g,'细胞质',-.796,1.25,0,1.321)
    }
   }
   return {title:['核膜表面 · 核孔','核孔复合体','信使 RNA 的移动方向'][i]}
 })
}

async function tissue(c,k){
 const d=await desk(c,'organelle wildlife')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const cells=(g,name,n=4,m=3)=>{
  const skin=name==='skinTile'
  for(let j=0;j<m;j++)for(let i=0;i<n;i++){
    const a=flatPart(d,name,g,(i-(n-1)*.5)*.946+(skin?.43*(j%2):0),(j-(m-1)*.5)*.771,.052*sin(j*2+i),1,0,0)
    if(skin)a.rotation.z=.174*sin(j*6.53+i*3)
  }
 }
 if(k===1)return showcase(d,'伸长 纵向伸长时细胞数目没有改变。|分裂 比较分裂前后细胞与细胞核的数量。|分化 同一起点形成不同形态和功能的细胞。',(g,i)=>{
   flatPart(d,'cellTile',g,-1.706,0,0,1.331)
   vector([-.848,0,.153],[.369,0,.158],orange,g,.041)
   if(!i){
    const a=flatPart(d,'cellTile',g,1.471,0,0,1.356)
    a.scale.z*=2.527
   }else if(i===1)for(const s of [-1,1])flatPart(d,'cellTile',g,1.471,.532*s,0,1.231)
   else{
    const a=rig(1.592,.914,0,.872,0,g)
    cells(a,'cellTile',3,1)
    for(let s of [-1,1])rod([.732,-1+.205*s,0],[2.402,-1+.205*s,0],.193,amber,g)
    for(let j=0;j<10;j++)hoop(.19,.025,0xa9662b,.841+j*.162,-.799,0,true,g).rotation.y=1.571
   }
   return {title:['比较体积','比较细胞数量','比较形态和功能'][i]}
 })
 if(k===74)return showcase(d,'个体 先观察一株植物。|器官 从整体分出根、茎、叶等结构。|组织 将叶片继续放大，观察排列紧密的细胞。',(g,i)=>{
   if(i===0)piece('panicle',0,0,0,1,0,g)
   else if(i===1){
    for(let j=0;j<4;j++){
     const x=(j-1.5)*1.327
     if(j===0)for(let l=-5;l<=5;l++)tube([[x,.891,0],[x+l*.068,.194,.142],[x+l*.094,-.916+.09*sin(l),-.029]],.031,ochre3,g)
     if(j===1){disk(.144,1.936,lime,x,0,0,g);for(let l=-1;l<=1;l++)hoop(.148,.043,0x388836,x,l*.585,0,false,g)}
     if(j===2){oval(d,g,x,0,0,.36,.976,.131,lime).rotation.z=-.266;rod([x-.235,-1.031,.137],[x+.239,.857,.136],.021,0xffefbd,g)}
     if(j===3){
       rod([x,-.911,0],[x,.443,0],.059,mint,g)
       range(6,j=>{const t=j*PI/3;oval(d,g,x+.29*cos(t),.459+.29*sin(t),0,.192,.192,.095,pink)})
       ball(.231,amber,x,.447,.12,g)
     }
     flag(d,g,'根茎叶花'[j],x,-1.406,0,.786)
    }
   }else cells(g,'cellTile')
   return {title:['植物体 · 示意','同一层次的四种结构','再放大 · 从组织到细胞'][i]}
 },{pitch:.188})
 return showcase(d,k===75?'口腔内壁 观察动物表面的上皮细胞。|叶表皮 植物体表的细胞也能起保护作用。|对照 保护功能相似，两种组织的名称相同吗？':'根尖 相邻植物细胞之间有清楚的细胞壁。|肠壁 观察人体肠壁的一小片细胞。|共同点 植物和动物的组织都由什么构成？',(g,i)=>{
  const skin=k===75
  if(i!==2)cells(g,(i===0)===skin?'skinTile':'cellTile')
  else for(const s of [-1,1]){
    const x=s*1.634,a=rig(x,0,0,.919,0,g)
    cells(a,s<0?'cellTile':'skinTile',3,3)
    flag(d,g,s<0?'植物':'动物',x,-1.62,0,1.461)
  }
  return {title:i===2?'两种组织的基本单位':(k===75?['口腔上皮','叶表皮']:['根尖 · 细胞层','肠壁 · 细胞层'])[i]}
 },{pitch:.307,yaw:.236})
}
const ochre3=0xca8e4b
async function membrane(c,k){
 const d=await desk(c,'histology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const g=rig()
 const carrier=k===6
 const halves=range(2,i=>rig(0,0,0,1,0,g))
 const pore=rig(0,0,0,1,0,g)
 const freeColumns=[]
 for(let s of [-1,1]){
   const a=halves[s<0?0:1]
   a.rotation.x=s===1?0:PI
   const layer=d.series('lipid',68,a)
   for(let i=0;i<16;i++)for(let j=0;j<4;j++){
     const x=(i-7.5)*.262,z=(j-1.5)*.262
     if(carrier&&abs(x)<.441){
      if(j<3)freeColumns.push(piece('lipid',x,.025,z,.986,i+j,a))
      continue
     }
     layer.addPart(x,.021*sin(i*2.187+j*.958),z,.991,2.26*i)
   }
   layer.build()
   if(carrier)piece('port',s*.301,0,.155,1.152,s>0?PI:0,pore)
 }
 piece('glycan',-1.774,0,-.314,1.047,0,g)
 const arr=range(2,i=>vector([0,0,0],[0,1,0],i?orange:blue,g,.029))
 const dots=range(21,i=>ball(.074,sky,0,0,0,g))
 const upper=plaque('',[0,1.726,0]),lower=plaque('',[0,-1.706,0])
 const bead=ball(.103,orange,0,0,.786,g)
 const head=flag(d,g,'亲水端',.964,.986,.741,1.461,hi)
 const tail=flag(d,g,'疏水尾部',.39,.063,.816,1.701,warm)
 const atp=flag(d,g,'消耗 ATP',1.35,-1.063,.889,1.596,oxide)
 const volume=k===141
 const script=carrier?'氧气 从较高浓度一侧直接通过脂双层。|葡萄糖 比较经载体的顺浓度梯度运输。|钠离子 钠钾泵消耗 ATP，向外运出钠离子。':volume?'向外 每秒有 100 个水分子向外移动。|向内 同时有 100 个水分子移向内侧。|净变化 出入数目相等时，微观运动仍在继续。':'膜全貌 观察双层排列的磷脂分子。|头部 极性头部与膜两侧的水溶液接触。|尾部 疏水尾部彼此相对，朝向膜内部。'
 return steps(script,i=>{
    const up=carrier&&i===2
    upper.set(carrier?['氧气浓度较高','外侧葡萄糖较多','细胞外 · Na⁺ 较多'][i]:volume?(i===1?'细胞外':'每秒向外 100 个'):'细胞外液')
    lower.set(carrier?['氧气浓度较低','细胞内','细胞内 · Na⁺ 较少'][i]:volume?(i===0?'细胞内':'每秒向内 100 个'):'细胞内液')
    head.visible=k===138&&i===1;tail.visible=k===138&&i===2;atp.visible=up
    freeColumns.forEach(o=>o.visible=!i)
    pore.visible=carrier&&!!i
    arr.forEach((a,j)=>{
      const v=j?1:-1,x=volume?v*.629:.023
      a.set([x,1.136*v,.706],[x,-1.136*v,.706])
      a.visible=carrier?(up?j===0:j===1):volume&&(i===2||i===j)
    })
    bead.visible=carrier
    dots.forEach((o,j)=>{
      o.position.set(-1.981+3.872*((j%8+.24*(j%3))/8),j<(carrier?16:10)?.746+.413*(.5+.5*sin(j*2.486)):-.874-.212*cos(j*2.412),.197*sin(j*2.4))
      o.material.color.setHex(carrier?[0xd0782a,0xe3982e,0x7650ce][i]:sky)
    })
 },{indexed:carrier,view:[.116,.266,1],extent:[[0,-2.184,0],[0,2.181,0]],ms:.973,tween(i,f,t){
    bead.position.y=(1.117-t*2.228)*(i===2?-1:1)
    if(k===138)for(let s of [-1,1])halves[s<0?0:1].position.y=s*((f===2?1-t:0)+(i===2?t:0))*.222
 }})
}

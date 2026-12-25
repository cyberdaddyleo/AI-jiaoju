import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {flatPart} from './slide.js'
import {linePlot} from '../physical/motion.js'
const leaf=0x61a627,moss=0x398f36,pollen=0xf7a618,heart=0xe55369
export async function plants(c,k){
 if([10,11,12,94,96].includes(k))return section(c,k)
 if([15,97,98,148,149,150,151,152,194].includes(k))return photosynthesis(c,k)
 if([16,17,93,95,100,190,191,192,210].includes(k))return shoots(c,k)
 const d=await desk(c,'herbs tissues histology wildlife bugs botany')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const show=(script,frame)=>museum(d,script,frame)
 const face=name=>o=>flatPart(d,name,o)
 const seed=face('halves'),cob=face('cob'),peach=face('stonefruit')
 if(k===45)return show('苔藓 找到细小的假根和顶端的孢蒴。|蕨类 找根、茎、叶，留意繁殖方式。|种子植物 两者都产生种子，但种子外部不同。',[
   ['葫芦藓 · 放大示意',['moss']],['肾蕨 · 根与羽状叶',['fernBush']],['观察种子的着生部位',['cone','松球果'],[peach,'桃果实']]])
 if(k===46)return show('种鳞 侧面观察松的球果和种鳞。|果实 看桃核周围的果皮。|比较 常绿能否代替种子有无果皮包被的证据？',[
   ['松 · 种子着生在种鳞上',['cone']],['桃 · 切面',[peach]],['种子是否有果皮包被',['cone','松'],[peach,'桃']]])
 if(k===79)return show('海带 观察叶状体和固着器。|荷花 找到根、根状茎、叶和花。|水生环境 水生习性与有无花是两个判断依据。',[
   ['海带 · 藻体',['kelp']],['荷 · 根状茎、叶与花',['lotus']],['比较两个水生种类',['kelp','海带'],['lotus','荷']]])
 if(k===80){
  const spores=o=>{for(let j=0;j<4;j++)ball(.173,j%2?brass:amber,.323*sin(j*2.38),.321*cos(j*2.3),.218*cos(j*3),o)}
  return show('叶片背面 找到叶背成列的孢子囊群。|孢子 孢子与已经具有胚的种子有什么区别？|比较 旋转观察菜豆两片子叶之间的胚轴。',[
    ['蕨叶背面 · 褐色孢子囊群',['frond','',1,.043,0]],['孢子 · 单细胞示意',[spores]],['放大倍数不同',[spores,'蕨类孢子'],[seed,'菜豆种子']]])
 }
 if(k===91)return show('籽粒 淡黄色的大块区域占籽粒大部分。|菜豆 观察两片厚实的子叶。|储存组织 比较两者储存营养物质的主要部位。',[
  ['玉米籽粒 · 纵切',[cob]],['菜豆 · 去掉种皮后',[seed]],['结构对照',[cob,'玉米 · 胚乳'],[seed,'菜豆 · 子叶']]])
 if(k===13)return showcase(d,'风力 空气流动可将轻小的花粉带向另一株。|动物 观察蜜蜂身上粘附的花粉。|同一朵花 判断花粉来源与传播媒介有什么区别。',(g,i)=>{
   const o=rig(0,0,0,1,0,g);o.rotation.x=.321
   if(i===0){
    range(3,j=>{
     const x=(j-1)*2.253
     rod([x,-1.273,0],[x,.794,0],.063,leaf,o)
     for(let t=0;t<5;t++){
      let s=t%2?1:-1
      oval(d,o,x+.417*s,-1.011+.251*t,0,.526,.103,.126,moss+0x031900*t).rotation.z=.264*s
     }
     range(5,t=>{const X=x+.203*(t-2)
      rod([x,.682,0],[X,1.319,0],.023,brass,o)
      oval(d,o,X,1.302,0,.051,.209,.052,pollen)
     })
     oval(d,o,x+.204,-.264,.221,.154,.349,.143,amber)
     for(let t=-2;t<=2;t++)rod([x+.213,0,.24],[x+.366+.082*t,.315,.276],.013,tan,o)
    })
    for(let l=0;l<22;l++)ball(.048,pollen,-1.8+.169*l,1.427+.161*sin(l*2.4)-.53*sin(PI*l/19)**2,.162,o)
    for(let u of [-1,1])vector([u*1.16-.798,1.883,.443],[u*1.16+.843,1.883,.371],sky,o,.029)
   }else{
    if(i===1){
     piece('floret',-1.147,0,0,1,0,o)
     piece('floret',1.174,0,0,1,0,o)
     piece('bee',-.368,1.813,0,.498,.249,o)
     for(let j=0;j<19;j++)ball(.035,amber,-1.039+.121*j,1.713+.53*sin(j*.166)+.086*sin(2.44*j),.211,o)
    }else{
     piece('floret',0,0,0,1,-.29,o)
     tube([[.223,1.603,.161],[.258,1.848,.123],[.159,1.942,.044],[.059,1.838,.044]],.016,orange,o)
     vector([.099,1.908,.036],[.008,1.761,0],orange,o,.014)
     for(let t=0;t<6;t++)ball(.026,amber,.238-.033*t,1.711+.137*sin(t*.61),.127,o)
    }
   }
   return {title:['禾本科植物 · 风传花粉','访花昆虫 · 传粉示意','自花传粉 · 来源示意'][i]}
 })
 // New individuals produced by seed, a runner or plantlets on the leaf margin.
 return showcase(d,'种子 观察种子内的胚。|匍匐茎 草莓沿地面伸出的茎上长出子株。|叶缘 注意落地生根叶片边缘的小植株。',(g,i)=>{
  if(!i){
   illustrate(d,g,peach,-1.296,0,0,2.096,2.416)
   vector([-.011,0,0],[.648,0,.044],mint,g,.033)
   piece('sprouted',1.472,-.814,0,6,.318,g)
   flag(d,g,'种子内有胚',-1.243,-1.527,0,2.162)
   flag(d,g,'幼苗',1.621,-1.527,0,1.361)
  }else if(i===1){
   brick(5.592,.657,1.671,tan,0,-.346,0,.129,g)
   tube([[-1.686,.154,0],[-.836,.318,0],[0,.131,0],[.952,.151,.132],[1.833,.076,0]],.044,0xb27445,g)
   for(let j=0;j<3;j++){
    const x=(j-1)*1.72
    piece('seedBud',x,.093,0,1.268-.334*j,j,g)
    for(let l=-2;l<=2;l++)tube([[x,.118,0],[x+.141*l,-.051,.885],[x+.23*l,-.478+.124*cos(l*1.37),.92]],.025,0xffe0b4,g)
    if(!j){oval(d,g,x+.301,.362,.171,.209,.241,.215,red);spray(d,g,x+.307,.527,.217,.286)}
   }
  }else{
   piece('blade',0,0,0,1.06,0,g).material.side=T.DoubleSide
   range(14,j=>{
    const t=.128+(j%7)*.12
    const p=rig((t-.5)*3.611,.238*sin(t*3.141)+.172-.236*t,(j<7?1:-1)*.819*sin(t*PI)**.735*(1.35-.491*t),.247+.097*cos(j),j,g)
    piece('seedBud',0,0,0,1.029,0,p)
    for(let l=-1;l<=1;l++)rod([0,0,0],[l*.246,-.696,.154],.037,0xf6b977,p)
   })
  }
  return {title:['桃 · 由受精卵发育成胚','草莓 · 母株与子株','落地生根 · 叶缘上的幼株'][i]}
 },{pitch:.46,yaw:.176})
}

async function section(c,k){
 const d=await desk(c,'herbs tissues organelle')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===10){
   const rootTip=rig(0,0,0,1,0)
   const areas=range(3,i=>rig(0,0,0,1,0,rootTip))
   let y=-1.392
   const labels=['分生区','伸长区','成熟区'],mids=[]
   ;[[.149,5],[.526,3],[.375,4]].forEach(([h,n],j)=>{
      const part=areas[j]
      mids.push(y+n*h/2)
      range(n,i=>{
       const Y=y+(i+.5)*h
       range(9,l=>{
        const a=l*PI*2/9,x=.542*cos(a),z=.542*sin(a)
        const base=rig(x,Y,z,1,PI*.5-a,part)
        brick(.378,h*.984,.305,[0x82c690,0xb9d77a,0xffcc82][j],0,0,0,.042,base)
        oval(d,base,0,0,.154,.051,min(h*.334,.094),.029,[mint,leaf,tan][j])
        if(j===2&&sin(i*3.94+a*2.38)>.192){
          const q=.886+.428*sin(i+a)
          tube([[0,0,.089],[.061,.081,.532],[.091,.24,q*.841],[.087,.45+.233*cos(i*2.41+a),q]],.034,0xf5b44f,base)
        }
       })
       disk(.468,h,mint,0,Y,0,part)
      })
      y+=n*h
   })
   for(let j=0;j<5;j++){
    const r=.727-.104*j
    oval(d,rootTip,0,-1.412-j*.171,0,r,.219,r,0xc89961+0x070303*j)
   }
   const target=hoop(.822,.034,red,0,0,0)
   const tag=plaque('',[-1,0,.741],warm)
   tag.userData.offset=[-.136,-.075]
   return steps('数目增加 密集的小细胞不断分裂。|长度增加 从下往上比较细胞的长度。|根毛 旋转观察细长的根毛如何扩大表面积。',i=>{
    tag.set(labels[i],[-.719,mids[i],.056])
   },{indexed:true,links:areas,view:[.388,.165,1],extent:[[-2.41,.071,0],[2.41,0,0]],tween(i,f,t){target.position.y=mids[f]*(1-t)+mids[i]*t}})
 }
 if(k===94){
  const a=rig(0,0,0,1,0);a.rotation.x=.898
  const rings=range(9,j=>{
    const r=1.996-.192*j
    return disk(r,1.236+.003*j,j===0?0x754423:j===1?lime:j%2?0xc77d36:0xf8c06d,0,0,0,a)
  })
  const stem=hoop(1.74,.052,mint,0,.693,0,false,a)
  const mark=plaque('形成层',[1.701,.719,.017],wet,a)
  mark.userData.offset=[.142,.038]
  return steps('年轮 看同心圆上的深浅变化。|形成层 观察树皮内侧的一圈分生组织。|逐年加厚 形成层向内产生新的木质部。',i=>{
    mark.set(['年轮','形成层','新生木质部'][i],[[.858,.663,.096],[1.706,.663,.075],[1.579,.714,.073]][i])
    stem.visible=i===1
   },{links:[rings.slice(3),rings[1],rings[2]],view:[-.091,.398,1],extent:[[0,2.263,.034],[0,-2.263,.034]],tween(i,f,t){
    rings[2].scale.y=1.242+.314*((f===2?1-t:0)+(i===2?t:0));rings[2].position.y=(rings[2].scale.y-1.242)*.5
   }})
 }
 if(k===11)return showcase(d,'导管 无机盐和水从根沿木质部向上运输。|筛管 成熟叶产生的糖可运到果实。|气孔 二氧化碳经叶表皮的小孔进入。',(g,i)=>{
  if(i!==2){
    for(let s of [-1,1]){
     const color=s<0?sky:orange,x=.328*s
     disk(.272,3.14,color,x,0,0,g,false,ghost(.72))
     range(9,n=>hoop(.27,.024,s<0?blue:tan,x,(n-4)*.369,0,false,g))
     const t=i===1?1:-1
     if(t===s)range(3,j=>vector([x,j-1+.286*t,.346],[x,j-1-.318*t,.346],white,g,.044))
     flag(d,g,s<0?'导管':'筛管',x*3.991,.041,.26,1.131,s<0?hi:warm)
    }
    if(i===1){
     flatPart(d,'blade',g,.714,1.829,0,.596,.255,.246)
     ball(.429,red,.651,-1.889,0,g)
    }else for(let l=-2;l<=2;l++)tube([[0,-1.54,0],[.221*l,-1.816,0],[.453*l,-2.163,.086]],.049,tan,g)
  }else{
   guard(d,g,1.0)
   for(let j=-1;j<=1;j++)vector([.201*j,.976,1.496],[.201*j,-.901,-.836],sky,g,.021)
  }
  return {title:['木质部 · 向上运输','韧皮部 · 从叶到果实','二氧化碳进入叶片'][i]}
 },{pitch:.127,yaw:.121})
 // Leaf section. Vertical distances change, tangential coordinates stay fixed.
 const upper=piece('cuticle',0,.91),fence=piece('palisade',0,.343),sponge=piece('sponge',0,-.47)
 const lower=piece('cuticle',0,-.916),v=piece('bundle',.644,-.306,.075)
 const objects=[[upper,lower],[fence,sponge],v]
 const pin=plaque('',[.726,1.051,.641],wet)
 pin.userData.offset=[.159,-.086]
 const order=k===96?[1,0,2]:[0,1,2]
 return steps(k===96?'栅栏组织 靠近上表皮，细胞排列紧密。|上表皮 透明表皮可让光进入。|叶脉 叶脉中的输导组织连接叶片和茎。':'表皮 叶片表面的细胞排列紧密。|叶肉 注意含有较多叶绿体的细胞。|叶脉 从切面看输送水和有机物的管道。',i=>{
   const a=order[i]
   for(let t=0;t<objects.length;t++)for(const o of [objects[t]].flat())o.material.emissive.setHex(t===a?0x243607:0)
   pin.set([k===96?'上表皮':'表皮',k===96?'栅栏组织':'叶肉','叶脉'][a],[[1.242,1.527,.385],[.884,.529,.66],[.683,-.211,1.84]][a])
 },{indexed:k===12,links:order.map(t=>objects[t]),view:[.229,.486,1],extent:[[0,-1.934,1.022],[0,1.938,-.931]],tween(i,f,t){
  let sep=.132+.47*(((order[f]!==2)?1-t:0)+(order[i]!==2?t:0))
  upper.position.y=.94+sep;lower.position.y=-.927-sep;v.position.z=.017+.839*((order[f]===2?1-t:0)+(order[i]===2?t:0))
 }})
}
function guard(d,g,open){
 for(let s of [-1,1]){
    d.tube(range(17,l=>[s*(.257+.476*open*sin(l/16*PI)),(l-8)*.164,.028]),.261,leaf,g)
    for(let j=0;j<8;j++)d.ball(.054,mint,s*(.252+.478*open*sin((j+.5)*PI/8)),(j-3.5)*.303,.263,g)
 }
}

function miniature(d,g,x,y,z,height,w,weak=false,slope=0){
 const {rig,rod,ball,piece,tube,brick}=d
 const o=rig(x,y,z,w,0,g)
 const p=f=>[slope*f*f,height*f,0]
 tube(range(11,j=>p(j/10)),.061,weak?0xb09042:0x428842,o)
 for(let j=0;j<6;j++){
   const s=j%2?-1:1
   const a=rig(...p(.413+j*.106),1,.294*cos(j*3),o)
   const q=piece('blade',s*(.404-j*.023),.117,0,.237-.013*j,s===1?0:PI,a)
   q.rotation.z=s*.301;q.rotation.x=1.202
   q.material.side=d.T.DoubleSide
   if(weak){q.material.vertexColors=false;q.material.color.setHex(0xf6d345)}
 }
 oval(d,o,slope,height+.084,0,.079,.172,.08,0x75b838)
 return o
}
async function shoots(c,k){
 const d=await desk(c,'herbs tissues organelle botany')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const v=(script,fn,opts)=>showcase(d,script,fn,opts)
 if(k===93)return museum(d,'冬芽 外层鳞片保护幼嫩结构。|展开 围绕芽轴的幼叶逐渐展开。|新梢 注意茎的长轴如何延伸。',[
  ['冬芽 · 鳞片与芽轴',['winterBud']],['萌动 · 幼叶伸展',['seedBud']],['由芽轴到嫩茎',[o=>miniature(d,o,0,0,0,2.061,1)]]])
 if(k===16)return v('果实成熟 观察成熟果实释放信号影响邻近果实。|气孔关闭 缺水时保卫细胞形态发生改变。|促进分裂 注意细胞数目及叶片状态。',(g,i)=>{
   if(!i){
    for(const s of [-1,1]){
     const p=piece('banana',s*1.26,-.637,0,1,.187*s,g)
     if(s===1){p.material.vertexColors=false;p.material.color.setHex(0x9ac92c)}
    }
    for(let j=0;j<21;j++)ball(.04+.011*sin(3*j),orange,.662*cos(2.411*j),.935+.446*cos(2.064*j),.181*sin(j*2.439),g)
    vector([-.548,1.721,0],[.686,1.721,.044],orange,g,.037)
   }else if(i===1){
    const a=rig(-1.221,0,0,1,0,g),b=rig(1.221,0,0,1,0,g)
    guard(d,a,1);guard(d,b,.043);vector([-.168,0,0],[.38,0,.149],orange,g,.024)
   }else{
    flatPart(d,'cellTile',g,-1.289,0,0,1.14)
    for(let s of [-1,1])flatPart(d,'cellTile',g,.954,.435*s,0,1.09)
    vector([-.589,0,0],[.272,0,0],orange,g,.037)
   }
   return {title:['气体信号 · 邻近果实','水分不足 · 气孔开度','细胞分裂与生长'][i]}
 })
 if(k===95)return v('对照 甲、乙初始条件相同。|观察结果 记录植株高度与叶色。|比较 用相同标尺比较，注意唯一改变的条件。',(g,i)=>{
   for(let s of [-1,1]){
    const x=s*1.488
    pot(d,g,x,-.789,.852)
    const height=!i?.922:s===1?1.479:2.511
    miniature(d,g,x,-.789,0,height,.976,i>0&&s===1,.066*s)
    flag(d,g,s===1?'乙 · 缺氮':'甲 · 对照',x,-1.843,0,1.932,s<0?wet:warm)
    if(i===2)broken([x,-.592+height,0],[0,-.592+height,0],s===-1?blue:orange,g,.173,.021)
   }
   if(i===2){
    rod([0,-.786,0],[0,2.353,0],.032,navy,g)
    for(let j=0;j<16;j++)rod([0,-.786+j*.21,0],[j%2?.079:.155,-.786+j*.21,0],.022,navy,g)
   }
   return {title:['生长起点','相同时间后','比较高度与颜色'][i]}
 },{pitch:.154})
 if(k===100||k===192){
  const graft=k===100
  return v(graft?'砧木 乙植株提供根系和下段茎。|接穗 用两种颜色区分上下两段枝条。|结果 观察果肉来自哪一段枝条上的花。':'顶芽 观察顶端和叶腋中的芽。|顶芽受损 主茎顶端受到损伤。|侧芽生长 观察多个侧枝的伸长。',(g,i)=>{
   pot(d,g,0,-1.111,1.168)
   const bottom=graft?.113:i===0?1.743:1.352
   rod([0,-1.118,0],[0,bottom,0],graft?.114:.079,graft?tan:mint,g)
   if(graft){
    if(i){
     rod([0,.094,0],[0,1.833,0],.113,leaf,g)
     for(let j=0;j<4;j++)hoop(.137,.043,0xc6d2de,0,j*.066-.015,0,false,g)
     for(let s of [-1,1]){
      rod([0,.889+.274*s,0],[s*1.081,1.739,.041],.066,leaf,g)
      flatPart(d,'blade',g,s*1.258,1.913,.04,.29,.318*s)
      if(i===2){
       rod([s*.736,1.454,.021],[s*.736,1.169,.049],.021,tan,g)
       oval(d,g,s*.736,.928,.041,.278,.316,.267,amber)
       oval(d,g,s*.736,1.144,.041,.168,.211,.166,amber)
      }
     }
     flag(d,g,'甲 · 接穗',1.007,.124,.155,1.462)
    }
    flag(d,g,'乙 · 砧木',-1.065,-.413,.165,1.586,warm)
   }else{
    if(i===0){piece('seedBud',0,1.57,0,.455,.261,g);hoop(.381,.037,amber,0,1.861,.307,true,g)}
    else disk(.087,.029,0xd7a56c,0,bottom,0,g)
    for(let j=0;j<5;j++){
      const s=j%2?-1:1,y=j*.39-.622
      flatPart(d,'blade',g,.628*s,y,.029,.288,s*.237)
      if(i===2){
       const q=rig(0,y,0,1,0,g)
       q.rotation.z=-.921*s;miniature(d,q,0,0,0,1.586,.74)
      }else oval(d,g,s*.19,y+.146,0,.091,.147,.084,leaf).rotation.z=-.376*s
    }
   }
   return {title:(graft?['乙品种 · 砧木','观察接口','接穗开花结果']:['顶芽生长旺盛','顶端受损','侧芽伸长形成分枝'])[i]}
  },{pitch:.149,yaw:.144})
 }
 if(k===210)return v('体细胞 图示起点是一个已分化的植物细胞。|发育 观察分化出的不同结构。|完整植株 一种细胞能否形成完整个体？',(g,i)=>{
   if(i===0)flatPart(d,'cellTile',g)
   if(i===1){
     for(let j=0;j<5;j++)flatPart(d,'cellTile',g,.446*cos(j*2.4),.446*sin(j*2.4),.111*j,.61)
     piece('seedBud',0,.271,0,1,.325,g)
   }
   if(i===2){piece('floret',0,0,0,1,.26,g);for(let n=-3;n<=3;n++)tube([[0,0,0],[.12*n,-.291,.031],[.198*n,-.67+.063*cos(n),0]],.021,0xe0af68,g)}
   return {title:['一个细胞','不同组织和器官','完整植株 · 结果示意'][i]}
 })
 return tropism(d,k)
}
function pot(d,g,x,y,size){
 const q=d.rig(x,y,0,size,0,g)
 d.mesh(new d.T.CylinderGeometry(.681,.461,.696,32),0xc46638,0,-.376,0,q)
 d.disk(.703,.175,0xe6844e,0,-.076,0,q)
 d.disk(.641,.069,0x6d462c,0,.016,0,q)
}
function tropism(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=k===17?'向光 幼苗茎尖朝有光的一侧弯曲。|根向下 根尖对重力表现为正向反应。|茎向上 横卧后，茎与根的弯曲方向相反。':k===190?'单侧光 光从右方照来。|两侧差异 观察背光面的细胞长度。|向光弯曲 哪一侧伸长更快，弯曲内侧还是外侧？':'初始 横放时比较根的两侧。|生长差异 近地侧伸长受抑制，远地侧伸长较快。|结果 向下弯曲后，比较内外两条弧线。'
 return showcase(d,script,(g,i)=>{
   const light=k===190||k===17&&!i
   const rootward=k===191||k===17&&i===1
   const stage=k===17?2:i
   if(light){
    pot(d,g,-.549,-1.071,1)
    miniature(d,g,-.549,-1.068,.043,2.632,.941,false,[0,.238,1.13][stage])
    piece('sun',1.819,1.668,0,.676,0,g)
    range(3,j=>vector([1.581,.667+.239*j,.033],[.914,.474+.25*j,.033],orange,g,.031))
    if(stage===1)for(let s of [-1,1]){
     const x=s===-1?-1.919:.56
     for(let j=0;j<4;j++)brick(.294,s===-1?.498:.253,.187,s===-1?mint:leaf,x,-.559+(s===-1?.512:.276)*j,0,.041,g)
     flag(d,g,s===-1?'背光侧':'向光侧',x,-.994,0,1.193)
    }
   }else{
    const m=rootward?-1:1
    const angle=[.036,.438,1.423][stage]
    const p=(t,h=0)=>[-1.593+1.361*t+1.449*sin(t*angle),m*(.232+(cos(t*angle)-1)*-1.71)+h,.09]
    const shift=[.038,.287,.834][stage]
    const q=(t,h=0)=>{const [x,y,z]=p(t);return [x,y-m*shift+h,z]}
    oval(d,g,-1.961,.194*m-m*shift,.003,.55,.347,.317,amber)
    tube(range(21,j=>q(j/20)),.143,rootward?0xeaa65a:leaf,g)
    if(rootward){
     const end=q(1)
     oval(d,g,...end,.182,.267,.181,brass).rotation.z=stage===0?1.54:.339
     if(stage)for(let s of [-1,1]){
      const xx=stage===1?.025:.797,v=s===1?.331:.184
      for(let l=0;l<5;l++)brick(v,.146,.134,s===1?blue:amber,xx+(l-2)*v*1.113,s*.996,0,.029,g)
     }
    }else piece('seedBud',...q(1),.7,0,g)
    for(let j=0;j<3;j++)vector([-2.528+.481*j,-.397,-.411],[-2.528+.481*j,-1.241,-.411],steel,g,.027)
    flag(d,g,'重力方向',-2.042,-1.592,-.211,1.651)
   }
   return {title:(k===17?['单侧光照','根的向地性','茎的背地性']:k===190?['光从右侧照来','细胞长度示意','弯曲方向']:['横放 · 起始位置','两侧的伸长量','向地弯曲'])[i],legend:k===191&&i?[['远地侧',blue],['近地侧',amber]]:[]}
 })
}

async function photosynthesis(c,k){
 const d=await desk(c,'tissues botany')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const frame=(script,fn,opts)=>showcase(d,script,fn,opts)
 if(k===15||k===149||k===150){
   const samples=k===15
   const track=k===149
   const script=samples?'光反应 观察成叠的类囊体和放出的氧。|碳固定 在基质中追踪二氧化碳与五碳化合物。|还原 三碳化合物利用 ATP 和 NADPH 参与还原。':track?'标记水 用蓝色追踪水中的氧原子。|水的光解 观察类囊体附近两个蓝色氧原子。|释放氧气 新形成的氧分子带有来自水的标记。':'光充足 三碳化合物的生成与消耗大致平衡。|光突然减弱 ATP 与 NADPH 的供应减少。|短时间内 生成仍在继续，还原减缓，比较三碳化合物的量。'
   return frame(script,(g,i)=>{
     const a=flatPart(d,'grana',g,0,0,0,1,.067,.373)
     if(track||samples&&i===0){
       const x=track&&i===2?0:.869
       piece('sun',-1.591,1.653,0,.517,0,g)
       for(let t=-1;t<2;t++)vector([-1.334,.19*t+1.722,.522],[-.708,.31*t+.474,.627],amber,g,.03)
       for(let s of [-1,1]){
        const X=x+s*(!track||i===2?.138:.517),Y=track&&i===1?.337:1.674
        ball(.138,blue,X,Y,.795,g)
        if(track&&i!==2){
         for(let t of [-1,1])ball(.081,white,X+t*.131,Y+.149,.836,g)
        }
       }
       if(!track||i===2)vector([.422,.524,.893],[x,1.424,.866],blue,g,.033)
       return {title:track?['水 · 带标记的氧原子','示踪 · 类囊体膜附近','放出的 O₂'][i]:'光反应 · 在类囊体膜上发生',legend:[['氧原子',blue]]}
     }
     if(samples){
       const y=1.893
       for(let s of [-1,1]){
         const n=i===1?s<0?1:5:3
         for(let j=0;j<n;j++)ball(.143,s<0&&i===1?orange:navy,s*(.571+.293*j),y,.032,g)
       }
       flag(d,g,i===1?'CO₂ + C₅ → 2C₃':'ATP + NADPH',0,-1.676,.222,2.867)
       if(i===1)fixed('+',0,y,.061,.382,.411,textInk,g)
       else for(let s of [-1,1])vector([.203*s,-1.434,.651],[.838*s,-.674,.81],orange,g,.033)
       return {title:i===1?'基质中 · 固定碳':'基质中 · 还原',legend:[['碳',navy]]}
     }
     const shade=piece('sun',-2.308,1.66,0,.44,0,g);if(i)shade.material.color.setScalar(.226)
     const count=i===2?5:3
     for(let j=0;j<count;j++){
      for(let n=-1;n<=1;n++)ball(.093,navy,(j-2)*.734+n*.181+.277,1.609,.114,g)
     }
     vector([-2.251,1.118,0],[-1.338,1.551,0],mint,g,.044)
     vector([1.936,1.602,0],[2.816,1.106,0],orange,g,i?.02:.049)
     return {title:['光强稳定','光减弱','短时积累 · 示意'][i],legend:[['生成',mint],['消耗',orange]]}
   })
 }
 if(k===97||k===148){
   const iodine=k===97
   return frame(iodine?'初始 比较同一叶片的不同区域。|光照 观察哪些部位能接收光线。|显色记录 比较处理前后两处颜色差异。':'白光 白光照射叶片时能看到绿色。|红光 较多红光被叶绿素吸收。|绿光 绿光的反射和透过比例较大。',(g,i)=>{
     const a=flatPart(d,'blade',g,0,0,0,1.323,.082,.573)
     a.material.side=T.DoubleSide
     if(iodine){
      if(i===1)brick(1.165,2.63,.113,black,.041,.086,1.246,.043,g).rotation.z=.05
      if(i===2){
       // Draw the sharp edges on the original leaf surface, including its veins.
       a.material.vertexColors=false
       c.finish(a.material);a.material.customProgramCacheKey=()=>'iodine-mask'
       a.material.onBeforeCompile=(shader)=>{
        shader.vertexShader='varying float iodineX;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n iodineX=position.x;')
        shader.fragmentShader='varying float iodineX;\n'+shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n diffuseColor.rgb=abs(iodineX-.042)<.446?vec3(.817,.452,.057):vec3(.008,.048,.267);')
       }
       flag(d,g,'原遮光区',.077,-1.463,0,1.847,warm)
      }else if(i===1){
       for(let j=-2;j<=2;j++)vector([.819*j,1.97,1.362],[.819*j,1.039,1.433],amber,g,.032)
      }
     }else{
      const t=i===1?red:i===2?leaf:amber
      range(5,j=>{
       const x=(j-2)*.581
       const color=i?t:[red,amber,leaf,blue,violet][j]
       vector([x-.417,1.937,.287],[x,.527,.26],color,g,.022)
       if(i===2||i===0&&j===2||i===1&&!j)vector([x+.042,.514,.288],[x+.647,1.577,.967],color,g,.022)
      })
     }
     return {title:iodine?['预先耗尽淀粉的叶片','叶片中部遮光','碘液显色 · 资料示意'][i]:['光的组成示意','红光 · 吸收较多','绿光 · 吸收较少'][i]}
   })
 }
 if(k===98||k===151||k===194){
  const hours=k===194
  if(hours)return frame('甲 连续黑暗 11 小时，超过 10 小时。|乙 见光打断黑暗，前后两段要分别计时。|并排比较 连续时长和累计时长是两个不同的量。',(g,i)=>{
   for(let j=0;j<2;j++){
    const y=.744-j*1.488
    const active=i===2||i===j
    flag(d,g,j?'乙':'甲',-3.369,y,0,.617,active?hi:textInk)
    for(let t=0;t<13;t++){
     const x=(t-6)*.434,light=j===1?t===6:t>10
     brick(.417,.663,.185,active?light?amber:navy:light?0xedd8a2:alloy,x,y,0,.042,g)
     if(light)ball(.093,0xfff9a3,x,y,.132,g)
    }
    if(!j)flag(d,g,'11 h',-.434,y-.669,0,1.324,hi)
    else for(let s of [-1,1])flag(d,g,'6 h',s*1.56,y-.648,0,1.103,hi)
   }
   return {title:'连续黑暗 · 每格 1 小时',legend:[['黑暗',navy],['见光',amber]]}
  },{pitch:.183})
  if(k===98)return frame('看叶面积 甲的叶面积是乙的两倍。|总失水量 甲失水 4 克，乙失水 3 克。|单位面积 分别除以各自面积后再比较。',(g,i)=>{
   for(let s of [-1,1]){
    const x=s*1.563
    const a=flatPart(d,'blade',g,x,.456,.07,s<0?.751:.531,.27,.081);a.material.side=T.DoubleSide
    const val=s<0?[100,4,.04][i]:[50,3,.06][i]
    const h=i===0?val/85:i===1?val*.318:val*21
    if(i)for(let l=-1;l<=1;l++)vector([x+l*.358,1.069,0],[x+l*.357,.992+h*.693,.168],blue,g,.025)
    flag(d,g,(s<0?'甲  ':'乙  ')+val+[' cm²',' g',' g/cm²'][i],x,-.733,0,2.806)
   }
   return {title:['叶面积 · 相对比例','相同时间内的总量','用总失水量除以叶面积'][i]}
  })
  return frame('净吸收 叶片每小时净吸收 8 mg 二氧化碳。|呼吸释放 呼吸作用每小时还释放 3 mg。|总量 总固定量等于净吸收量加呼吸释放量。',(g,i)=>{
   const vals=[8,3,11]
   for(let j=0;j<3;j++){
     const x=(j-1)*1.729,h=.211*vals[j],color=[mint,orange,blue][j]
     if(j<=i){
      disk(.534,h,color,x,h*.5,0,g)
      flag(d,g,vals[j]+' mg',x,h+.399,0,1.385,j===1?warm:hi)
     }
     flag(d,g,['净吸收','呼吸释放','光合固定'][j],x,-.498,0,1.617)
   }
   return {title:i===2?'8 + 3 = 11 mg':'一小时内的 CO₂ 收支'}
  },{pitch:.251,yaw:.112})
 }
 const {g,X,Y,sheet}=linePlot(d,0,0,0,6.127,3.849),fn=(x,t)=>.051+(.568+.281*t)*(1-exp(-6.998*x))
 sheet([],[],'光强','净光合')
 const traces=range(2,t=>tube(range(51,j=>[X(j/50),Y(fn(j/50,t)),.08]),.034,t?mint:blue,g,{},51))
 const mark=ball(.106,orange,0,0,.144,g)
 const cap=flag(d,g,'提高 CO₂ 浓度',X(.564),Y(.748),.16,2.264)
 return steps('随光增强 在光强很低时，观察曲线斜率。|原平台 继续提高光强，净光合速率几乎不变。|增加二氧化碳 比较两条曲线在强光下的平台高度。',i=>{
  traces[1].visible=cap.visible=i===2
 },{view:[.024,.096,1],tween(i,f,u){
   const x=(1-u)*[.167,.896,.896][f]+u*[.167,.896,.896][i]
   mark.position.set(X(x),Y(fn(x,(1-u)*(f===2)+u*(i===2))),.146)
 }})
}

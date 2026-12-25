import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {chain} from './metabolism.js'
const chlorophyll=0x93b73f,amberLeaf=0xfcb535
const script={
 33:'差异 已有可遗传的深、浅体色。|选择 深色地面上哪一类更不显眼？|多代以后 比较种群中的体色比例。',
 34:'地层 比较不同岩层中的生物遗体和遗迹。|同源器官 观察功能不同的前肢中的骨骼排列。|分子证据 找两条链中相同的符号位置。',
 35:'一种生物 只看池塘中的全部鲫鱼。|所有生物 把其他物种加入观察。|生物与环境 加入阳光、水和底泥等环境因素。',
 36:'制造有机物 观察水草与光的关系。|取食 看兔子的食物来自哪里。|分解 枯木为腐生真菌提供有机物。',
 37:'捕食 比较捕食者与被捕食者。|竞争 两种草本植物争夺有限的光。|互利 蜜蜂得到食物，开花植物得到传粉帮助。',
 38:'原栖息地 保留森林和动物原本的生活环境。|迁地 在原分布区以外保护珍稀植物。|修复 湿地恢复连通后，水鸟重新出现。',
 40:'垂直方向 查看乔木、灌木和草本的高度。|水平方向 沿岸由干到湿比较植物。|时间方向 同一地点的优势植物随时间改变。',
 41:'声音 雄蛙通过鸣声传递信息。|气味 观察蚂蚁跟随气味的行进路线。|行为 蜜蜂用舞蹈表达食物方位等信息。',
 44:'同一物种 比较不同品种的栽培稻。|多个物种 观察湖中生活的多种鱼。|多个系统 观察森林、草地与湿地。',
 61:'观察 先数树荫下面的麻雀。|解释 树下是否更凉快，还需要温度证据。|提出问题 比较同一时刻树荫下和空地上的数量。',
 62:'空间范围 湖边的样地是否覆盖了整个校园？|时间范围 冬季记录能否代表全年？|重复记录 跟随同一只白鹭的五个位置。',
 64:'实体结构 旋转视角适合观察器官的空间布局。|箭头模型 箭头由被取食者指向取食者。|数量模型 按每年扩大到原来两倍进行推算。',
 69:'第一组 温暖且有光。|第二组 寒冷且无光。|两项差异 比较时同时改变了几个条件？',
 71:'记录 先比较两块地的树和鸟。|环境差异 观察两块地的安静程度。|结论 两个量一起变化，需留意其他因素。',
 125:'看层位 甲和乙所在岩层的位置不同。|先后顺序 按题设由下往上比较形成时间。|证据范围 岩层先后不能单独说明直接祖先关系。',
 126:'起点 草中的能量从哪里来？|取食关系 兔吃草，箭头从草指向兔。|继续传递 狐吃兔，观察第二段箭头。',
 127:'藻类 同一质量下，藻类中平均浓度为 1。|小鱼 小鱼中的平均浓度为 8。|大鱼 用相同单位比较三者平均浓度。',
 130:'样地甲 统计有几种不同的植物。|样地乙 区分个体数量与物种数量。|比较 看两地各自记录到了几种植物。',
 198:'原栖息地 鹿群在原有环境下的数量长期波动。|栖息地缩小 可利用面积比原来小。|食物减少 思考环境容纳量的变化方向。',
 199:'年龄结构 幼年鸟在当前种群中占比较高。|迁移 年度总数还受迁入迁出的影响。|存活 幼年比例不能单独决定来年总量。',
 200:'白天 甲鸟在白天取食。|夜间 乙鸟在夜间捕食同类昆虫。|共同资源 对照时间、地点和食物。',
 201:'裸岩 初始没有土壤。|弃耕地 观察原来保留的土壤和种子。|比较 识别两种演替起点的差异。',
 205:'田鼠增多 捕食者可获取的食物增多。|随后变化 猫头鹰数量随之增加。|回到起点 捕食压力上升，抑制田鼠继续增长。',
 207:'来水 水流汇入湿地。|调蓄 湿地滞留一部分来水，减缓洪峰。|净化 湿地发挥调节水质的作用。',
 208:'矿物质 作物利用土壤中的矿质元素。|重新吸收 残体中的一部分元素返回土壤。|能量流动 看能量以热等形式离开系统。',
 214:'单年记录 已有资料只有当年产量。|时间跨度 长期趋势还缺少哪些年份的记录？|评价指标 只看产量能否判断水、土壤等影响？'
}
function floorTile(d,g,x,z,w,depth,color=chlorophyll,h=.489){
  d.brick(w,h,depth,0x9e6338,x,-.51*h,z,.122,g)
  d.brick(w+.029,.096,depth+.021,color,x,.032,z,.044,g)
}
function pool(d,g,x,z,w,depth){
 d.brick(w,.11,depth,0x236c87,x,.063,z,.069,g)
 d.brick(w-.04,.046,depth-.051,0x50b7c2,x,.131,z,.022,g)
 for(let j=0;j<9;j++){
  const u=x+.346*w*cos(j*2.48),v=z+.411*depth*sin(2.31*j)
  d.rod([u-.173,.173,v],[u+.173,.173,v],.016,0xb7e9e3,g)
 }
}
export async function natureStudy(c,k){
  if([34,125].includes(k))return records(c,k)
  if([64,126,127,205].includes(k))return eating(c,k)
  if([61,62,69,71,130,199,214].includes(k))return survey(c,k)
  if([40,38,198,201,207,208].includes(k))return parks(c,k)
  const d=await desk(c,'reserve habitat wetlands bugs wildlife tissues botany')
  const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
  return showcase(d,script[k],(g,i)=>{
   const sun=(x=1.916,y=2.59)=>piece('sun',x,y,-.974,.729,0,g)
   if(k===33){
    const color=i===0?0xbd9265:0x694537
    brick(5.237,.343,3.281,color,0,-.14,0,.24,g)
    for(let j=0;j<12;j++){
     const type=i===2?j<2?0:1:j%2
     piece('beetle'+type,(j%4-1.5)*1.181,.056,(floor(j/4)-1)*.987,.449,2.386*j,g)
    }
    return {title:['初始体色差异','环境中的可见度','多代后的构成 · 示意'][i]}
   }
   floorTile(d,g,0,0,5.442,3.658)
   if(k===35||k===44||k===36&&!i||k===41&&!i){
    if(k===44&&i===0){
     for(let t=0;t<8;t++)piece('panicle',(t%4-1.5)*1.117,.08,t<4?-.647:.664,.72+.136*(t%4),.146*t,g)
     return {title:'遗传多样性 · 同种不同品种'}
    }
    pool(d,g,0,.255,4.793,2.71)
    if(k===35||k===44){
     if(i===2){
      piece('fir',-2.087,.053,-1.212,1.391,.312,g);piece('oak',1.978,.113,-1.26,.779,2.31,g);sun()
     }
     if(i!==2||k===35)for(let j=0;j<5;j++){
      const o=piece('carp',-.612+.707*(j%3)-.386*cos(j),.388+.124*(j%2),-.287+.368*j,.228+.041*(j%3),j%2?2.229:.197,g)
      if(k===44){
        o.scale.y*=j%2?.719:1.032
        o.material.color.setHex([0xffefa5,0x67c6c9,0x62705f][j%3])
      }
     }
     if(i&&k===35){piece('frog',-1.996,.171,.748,.341,.55,g);piece('egret',1.527,.131,-.63,.658,.418,g)}
    }
    if(k===36||k===35&&i>0||k===44){
     for(let j=0;j<8;j++)spray(d,g,2.112*sin(2.396*j),.094,-.688,.686+.53*sin(j*.772),0x5b9619)
    }
    if(k===36){
     sun()
     for(let j=0;j<4;j++)vector([1.445,.14*j+2.124,-.644],[.633-j*.678,1.074,-.293],amber,g,.033)
    }
    if(k===41){
     for(let t of [-1,1])piece('frog',t*1.756,.16,0,.562,t<0?2.672:.363,g)
     for(let j=0;j<3;j++){
      tube(range(14,t=>[-.482+.326*j+.18*sin(PI*t/13),.297+t*.055,.391]),.027,sky,g)
     }
    }
    return {title:({35:['池中全部鲫鱼','生物群落','池塘生态系统'],44:['品种','物种多样性 · 鱼类示意','生态系统多样性'],36:['水生植物 · 光合作用'],41:['物理信息 · 蛙鸣']})[k][i]}
   }
   if(k===36){
    if(i===1){
      piece('rabbit',.788,.1,0,1.464,.35,g)
      for(let j=0;j<8;j++)spray(d,g,-1.469+.689*sin(j*2.39),.097,.767*cos(j*2.341),.915)
    }else{piece('log',0,.082,0,1.244,-.234,g);piece('fungi',0,1.217,0,.979,.079,g)}
    return {title:i===1?'消费者 · 野兔':'分解者 · 真菌'}
   }
   if(k===37){
    if(!i){
     piece('owl',-1.252,.056,0,1.168,.37,g)
     piece('mouse',1.267,.063,.531,.834,.434,g)
     vector([.798,.73,.143],[-.349,1.204,0],orange,g,.04)
    }else if(i===1){
     for(let s of [-1,1])piece(s===1?'seedBud':'floret',s*.533,.063,0,1.287,0,g)
     sun(0,2.898)
     for(let j=0;j<4;j++)vector([.279*(j-1.5),2.501,-.973],[.619*(j-1.5),1.791,0],amber,g,.028)
    }else{
     piece('floret',-.639,.112,0,1.119,0,g)
     piece('bee',.659,1.854,0,.773,.117,g)
    }
    return {title:['捕食 · 能量方向','竞争 · 有限的光','互利 · 访花与传粉'][i]}
   }
   if(k===200){
     if(i===0)sun()
     if(i===1)ball(.379,0xffdb86,-1.646,2.684,-.63,g)
     if(i!==1)piece('sparrow',-1.589,.141,.274,.998,2.561,g)
     if(i!==0)piece('owl',1.419,.102,.114,1.062,-.591,g)
     for(let j=0;j<5;j++)piece('beetle1',.733*cos(j*2.399),.109,.476+.746*sin(j*2.044),.198,1.439*j,g)
     return {title:['白天取食','夜间取食','时间差异 · 食物相同'][i]}
   }
   if(i===1){
    const p=range(40,j=>[-2.266+.116*j,.168,.786*sin(j*.194)])
    for(let j=0;j<40;j++)ball(.035,orange,...p[j],g)
    for(let j of [2,10,18,26,34])piece('ant',...p[j],.407,atan2(cos(.194*j)*1.357,-1),g)
   }else{
    const path=range(87,j=>[1.666*sin(j*PI/43),.209,.821*sin(j*2*PI/43)])
    tube(path,.027,orange,g)
    piece('bee',.103,.976,-.143,.751,.428,g)
   }
   return {title:i===1?'化学信息 · 蚂蚁踪迹':'行为信息 · 舞蹈示意'}
  },{pitch:k===33?.899:k===41?.593:.399,yaw:.116})
}
async function records(c,k){
 const d=await desk(c,'reserve organs')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script[k],(g,i)=>{
  if(k===125||!i){
   range(5,j=>brick(4.657,.726,1.75,[0x714638,0xb27651,0xdda468,0xb48965,0xcdb886][j],0,(j-2)*.726,0,.052,g))
   piece('fishBone',-.183,.722,.892,.807,.031,g)
   for(let a of [-1,1])piece('fossil',a*.682,-.717,.888,.886,0,g)
   for(let s of [-1,1])flag(d,g,s===-1?'甲':'乙',-1.822,.724*s,.966,.637)
   if(k===125&&i===1)vector([1.614,-.8,.981],[1.614,1.093,.984],mint,g,.047)
   return {title:k===125?['未倒置的沉积层','由下到上 · 相对年代','直接证据 · 层位先后'][i]:'化石证据 · 不同层位'}
  }
  if(i===1){
    for(let s of [-1,1]){
      const x=1.649*s
      const a=rig(x,.076,0,s===1?.51:.692,0,g)
      piece('upper',0,0,0,1,0,a)
      const h=piece('forearm',0,0,0,s===1?1:.741,0,a)
      h.rotation.z=-1.51;h.rotation.x=.926
      if(s===-1)oval(d,a,.216,-1.134,0,.88,1.556,.496,sky,ghost(.246))
      flag(d,g,s===1?'人 · 上肢':'鲸 · 前肢',x,-1.991,0,1.826)
    }
  }else{
   for(let s of [-1,1])chain(d,g,range(10,j=>[.446*(j-4.5),s*.711+.127*sin(j),.031]),s===1?[blue,amber,red,lime]:[blue,amber,red,mint,blue,amber,red,lime,blue,amber])
   for(let j=0;j<10;j++)if(j!==3)broken([.446*(j-4.5),-.491,0],[.446*(j-4.5),.482,0],steel,g,.179,.016)
  }
  return {title:i===1?'同源骨骼 · 相对位置示意':'同源蛋白质 · 符号对照'}
 },{pitch:.223,yaw:.164})
}

async function eating(c,k){
 const d=await desk(c,'habitat reserve wetlands')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const heart=k===64?await c.load('heart.glb'):null
 return showcase(d,script[k],(g,i)=>{
  if(k===64&&i===0){
   g.add(heart);return {title:'实物结构 · 四腔心脏'}
  }
  if(k===64&&i===2){
   for(let j=0;j<4;j++){
    const x=(j-1.5)*1.452
    for(let l=0;l<2**j;l++)ball(.123,lime,x+((l%4)-1.483)*.264,.316*floor(l/4),0,g)
    flag(d,g,[1,2,4,8][j]+'',x,-.507,0,.995,hi)
   }
   return {title:'年增长倍数为 2 · 以起点为 1'}
  }
  if(k===205){
   for(let j=0;j<4+(i===0?3:0);j++)piece('mouse',-1.807+.591*(j%2),-1.466+.702*floor(j/2),0,.399,.321,g)
   for(let j=0;j<(i===0?1:3);j++)piece('owl',1.017+.669*(j%2),-.969+1.152*floor(j/2),0,.58,-.325,g)
   vector([-.938,1.059,.166],[.646,1.056,.166],mint,g,.041)
   flag(d,g,'食物增加',-.181,1.566,0,1.81)
   if(i===2){
    vector([.619,-.849,.031],[-.722,-.849,.031],orange,g,.041)
    flag(d,g,'抑制增长',-.06,-1.721,0,1.96,warm)
   }
   return {title:['田鼠增多','猫头鹰增多','负反馈 · 反向作用'][i]}
  }
  const fish=k===127
  for(let j=0;j<3;j++){
   const x=(j-1)*2.384,show=j<=i||k===64
   const item=illustrate(d,g,fish?j?'carp':o=>{for(let j=0;j<12;j++)ball(.167,lime,.441*cos(2.39*j),.411*sin(j*2.46),.227*cos(3.32*j),o)}:['ferns','rabbit','fox'][j],x,0,0,j===1&&fish?1.169:1.792,1.573,.278,.397)
   item.traverse(o=>{if(o.material&&!show){o.material.transparent=true;o.material.opacity=.234}})
   flag(d,g,(fish?['藻类','小鱼','大鱼']:['草','兔','狐'])[j],x,-1.261,0,1.343)
   if(fish&&show)flag(d,g,String([1,8,35][j]),x,1.127,0,1.091,warm)
   if(j>0&&show)vector([x-1.456,0,.426],[x-.941,0,.426],orange,g,.039)
  }
  return {title:fish?'相同质量 · 污染物平均浓度':'食物链 · 物质和能量方向'}
 })
}
async function survey(c,k){
 const d=await desk(c,'habitat reserve herbs tissues wildlife botany bugs')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script[k],(g,i)=>{
   if(k===62){
    floorTile(d,g,0,0,5.46,3.08)
    pool(d,g,-.497,.354,3.694,1.945)
    if(i===0){
     for(let j=0;j<4;j++)piece('oak',j-1.643,.052,-1.169,.867,.44*j,g)
     for(let j=0;j<6;j++)piece('ferns',1.596+.753*cos(j*2.416),.079,.643*sin(j*2.94),.79,.6*j,g)
     wire([[-2.379,.21,-.66],[1.446,.21,-.66],[1.446,.21,1.367],[-2.379,.21,1.367],[-2.379,.21,-.66]],.037,orange,g)
    }else if(i===1){
      brick(5.44,.076,3.11,0xe2f4ff,0,.098,0,.058,g)
      for(let s of [-1,1])piece('fir',1.729*s,.14,-.948,1.162,0,g)
      flag(d,g,'冬季记录',0,1.226,0,1.944)
    }else{
      for(let j=0;j<5;j++){
       const a=piece('egret',1.951-j*.881,.154,.413,.716,.413,g)
       if(j!==4){a.material.transparent=true;a.material.opacity=.173+j*.087}
      }
    }
    return {title:['湖边一块样地','一个季节','同一只白鹭 · 连拍示意'][i]}
   }
   if(k===61){
    floorTile(d,g,0,0,5.664,3.591)
    piece('oak',-1.394,.055,-.543,1.609,.117,g)
    oval(d,g,-1.282,.09,.456,1.344,.024,1.204,navy,ghost(.234))
    for(let j=0;j<6;j++)piece('sparrow',-2.163+j%3*.842,.156,.145+.788*floor(j/3),.368,.314+j*.543,g)
    if(i===1)flag(d,g,'温度更低？',1.021,1.41,0,2.265)
    if(i===2)flag(d,g,'空地数量？',1.184,.739,0,2.36)
    return {title:['计数 · 午后树荫下','假设 · 还需测量','比较 · 同一时段'][i]}
   }
   if(k===199){
    floorTile(d,g,0,0,5.516,3.062)
    for(let j=0;j<10;j++){
     const x=(j%5-2)*.983,z=j<5?-.631:.711
     piece('sparrow',x,.158,z,j<7?.338:.58,.26+j*.047,g)
    }
    if(i===1)for(let s of [-1,1])vector([s*2.369,1.746,-.137],[s*.681,1.746,-.134],s===1?orange:blue,g,.047)
    if(i===2)flag(d,g,'出生、死亡与迁移',0,1.478,0,3.1)
    return {title:['年龄构成 · 幼鸟较多','还需要迁移信息','下一年总量由多项因素决定'][i]}
   }
   if(k===214){
    floorTile(d,g,0,0,5.514,2.861)
    for(let j=0;j<6;j++)piece('panicle',(j-2.5)*.746,.081,.31,.771,j,g)
    if(i===2)pool(d,g,.128,1.164,4.714,.436)
    flag(d,g,['本年产量 ↑','后续年份 ？','水质 ？　土壤 ？'][i],0,2.291,0,3.643)
    return {title:['短期记录','时间范围','多种环境指标'][i]}
   }
   const both=k===71||i===2
   for(let j=0;j<2;j++){
    if(!both&&i!==j)continue
    const x=both?1.702*(j*2-1):0
    floorTile(d,g,x,0,3.006,3.415)
    if(k===69){
     piece('seedBud',x,.073,.268,j===0?1.713:1.115,.179,g)
     if(!j)piece('sun',x-.651,2.728,-.421,.481,0,g)
     flag(d,g,j?'寒冷 · 黑暗':'温暖 · 明亮',x,-.541,2.034,2.337).rotation.x=-.34
    }else if(k===71){
     for(let l=0;l<(j?1:4);l++)piece('fir',x+(l-1.529)*.523,.076,-.861,.833+.125*cos(l),0,g)
     for(let a=0;a<(j?1:5);a++)piece('sparrow',x+(a-2)*.512,.102,.528,.268,.716,g)
     flag(d,g,i===0?j?'乙地':'甲地':j?'乙 · 较嘈杂':'甲 · 较安静',x,-.411,2.056,2.371).rotation.x=-.34
    }else{
     for(let n=0;n<(j?18:30);n++){
       const t=n%(j?6:3),name=['ferns','floret','seedBud','panicle','fernBush','frond'][t]
       piece(name,x+(n%6-2.5)*.471,.084,(floor(n/6)-(j?1:2))*(j?.939:.589),[.422,.328,.368,.317,.258,.264][t],.418,g)
     }
     flag(d,g,j?'乙 · 18 株':'甲 · 30 株',x,-.413,2.092,2.21).rotation.x=-.68
    }
   }
   return {title:k===69?'两组幼苗的条件':k===71?'多项因素 · 两块地记录':'相同面积 · 物种与个体'}
 },{pitch:k===130?.724:k===61?.468:.358,yaw:.054})
}
async function parks(c,k){
 const d=await desk(c,'habitat reserve wildlife herbs tissues botany')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script[k],(g,i)=>{
  if(k===38||k===40||k===198||k===207){
    const flood=k===207||k===38&&i===2,trees=k===38&&!i||k===40&&!i||k===198&&i===0
    const scene=rig(0,0,0,k===198&&i?.811:1,0,g)
    if(trees)piece('forestFloor',0,0,0,1,0,scene)
    else floorTile(d,scene,0,0,5.387,3.473)
    if(flood){
     pool(d,g,0,0,4.739,2.398)
     for(let j=0;j<11;j++)spray(d,g,2.201*cos(j*2.417),.09,1.208*sin(j*2.417),1.217+.219*sin(j*2.324))
     if(k===207){
      for(let j=0;j<4;j++)vector([-3.374,.303,.45*j-.605],[-1.231,.303,.45*j-.605],sky,g,.042)
      for(let j=0;j<2;j++)vector([1.168,.312,.49*j],[2.977,.319,.49*j],blue,g,i===0?.027:.057)
      if(i===2)piece('egret',.592,.107,-.213,.753,.42,g)
     }else for(let s of [-1,1])piece('egret',s*.739,.131,.364*s,.77+.081*s,.68*s,g)
    }else if(k===38){
     if(!i)piece('stag',.135,.031,0,.946,.419,g)
     else{
      for(let j=0;j<4;j++){
       const x=(j-1.5)*1.165
       disk(.47,.573,tan,x,.365,0,g)
       piece(['fernBush','floret','moss','seedBud'][j],x,.697,0,.687,.428,g)
       flag(d,g,'0'+(j+1),x,.393,.504,.538)
      }
     }
    }else if(k===40){
      if(i===1)pool(d,g,1.64,0,1.988,3.061)
      for(let j=0;j<8;j++){
       const x=.568*(j-3.714)
       piece(i===0?j%3?'ferns':'drybush':i===1?j<3?'drybush':j<6?'ferns':'lotus':j<4?'ferns':'drybush',x,.077,.265+.651*sin(j*2.41),.48+.104*(j%4),j*.833,g)
      }
      if(i===2)vector([-1.946,1.497,0],[1.96,1.497,0],orange,g,.035)
    }else{
      piece('stag',.684,.068,.127,.809,.648,g);piece('doe',-.813,.071,.081,.741,-.124,g)
      if(i===1)for(let j=0;j<8;j++)piece('ferns',1.719*cos(j*.798),.064,.954*sin(j*.798),.628,.314,g)
      if(i)wire([[-2.517,0,-1.824],[2.517,0,-1.824],[2.517,0,1.824],[-2.517,0,1.824],[-2.517,0,-1.824]],.026,orange,g)
      if(i===2)scene.children[1].material.color.setHex(0xcd9355)
    }
    return {title:({38:['就地保护','迁地保护 · 植物园','湿地生态修复'],40:['垂直结构','水平结构','群落演替 · 时间顺序'],198:['原环境 · 数量在 800 附近波动','面积缩小','资源减少 · 容纳量如何改变？'],207:['来水','湿地蓄水 · 过程示意','水质调节与栖息地']})[k][i]}
  }
  if(k===201){
    for(let t=0;t<2;t++){
     if(i!==2&&i!==t)continue
     const x=i===2?(t-.5)*3.419:0
     if(!t){
      for(let j=0;j<12;j++){
       const a=mesh(new T.DodecahedronGeometry(.669),j%2?steel:alloy,x+(.786*(j%3-1)),.056*sin(j),.713*(floor(j/3)-1.5),g,{flatShading:true})
       a.scale.y=.719;a.rotation.y=2.44*j
      }
     }else{
      floorTile(d,g,x,0,2.964,3.089,0x9d7441)
      for(let j=0;j<17;j++)piece(j%3?'dormant':'sprouted',x+1.136*cos(j*2.536),.108,.919*sin(j*.741),1.753,.183*j,g)
     }
     flag(d,g,t?'保留土壤':'裸岩',x,1.337,0,1.92)
    }
    return {title:'演替起点比较'}
  }
  floorTile(d,g,0,0,5.176,2.37)
  for(let j=-2;j<=2;j++)piece('panicle',.34*j,.042,-.021,.825,j,g)
  if(i===2){
   piece('sun',-1.873,2.451,0,.677,.321,g)
   vector([-1.468,2.021,0],[-.603,1.173,0],orange,g,.041)
   vector([.798,1.193,0],[2.323,2.283,0],orange,g,.041)
   flag(d,g,'散热',2.325,2.684,0,1.27)
  }else{
   for(let s of [-1,1]){
    if(s>0&&!i)continue
    const x=s*1.416
    vector([x,s===1?1.291:.237,.387],[x,s>0?.194:1.382,.387],mint,g,.046)
    range(6,l=>ball(.078,amber,x+.253*cos(l*2.431),.178,.132+.273*sin(l*.882),g))
   }
  }
  return {title:['矿质元素 · 吸收','物质循环利用','能量单向流动'][i]}
 },{pitch:.42,yaw:.168})
}

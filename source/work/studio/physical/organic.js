import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {showcase,fitIn} from '../src/discovery.js'
import {bead,stick,molecule,formula,legend,polymer,sugar,elementColors} from './species.js'
// The three stations stay accessible during a quiz. In a three-part lesson the
// question index also moves to the corresponding station, leaving answers intact.
const collections={
 31:['多糖 植物常把葡萄糖单元连成储能物质。|肽键 注意连接两个氨基酸残基的部分。|无机盐 含钙盐可以提供钙元素。',['starch','glycyl','calcite'],['淀粉 · 环骨架','二肽示例','CaCO₃ · 组成示意'],[null,[2,3,4]]],
 32:['单键 两个碳原子间有一对共用电子。|双键 观察碳骨架周围氢原子数的变化。|三键 比较碳碳键和氢原子的位置。',['ethane','ethene','ethyne'],['CH₃—CH₃','CH₂＝CH₂','HC≡CH'],[[0,1],[0,1],[0,1]]],
 33:['碳链 比较分子组成相差的原子团。|支链 碳原子总数是否相同？连接方式呢？|书写方向 调换书写方向，原子的连接关系变了吗？',['ethane/propane','butane/isobutane','ethanol/ethanol'],['乙烷和丙烷','C₄H₁₀ · 两种连接','乙醇 · 两个角度']],
 34:['乙醇 氧原子的一侧连接碳，另一侧连接什么？|乙酸 观察羰基和羟基是否连接在同一碳上。|乙酸乙酯 观察两个碳链之间的含氧部分。',['ethanol','ethanoic','acetate'],null,[[2,8],[1,2,3],[1,2,3]]],
 35:['换原子 对比甲烷和氯甲烷，找出被替换的原子。|开双键 比较乙烯与产物中的碳碳键。|脱去小分子 对比乙醇和脱去水分子后的碳骨架。',['methane/chloro','ethene/addition','ethanol/ethene'],['CH₄ → CH₃Cl','CH₂＝CH₂ → BrCH₂CH₂Br','CH₃CH₂OH → CH₂＝CH₂']],
 36:['乙醇 找出连接在饱和碳上的羟基。|乙醛 什么原子直接连接在羰基碳上？|乙酸 比较末端碳原子连接的氧原子数。',['ethanol','acetaldehyde','ethanoic'],null,[[1,2,8],[1,2,6],[1,2,3]]],
 37:['甲基 观察苯环外饱和碳原子上的三个氢。|羟基 比较氧原子与苯环的相对位置。|羧基 环外的碳和两个氧原子怎样相连？',['toluene','phenol','benzoic'],['C₆H₅CH₃','C₆H₅OH','C₆H₅COOH'],[[0],[0],[0,1,2]]],
 38:['多糖 淀粉由许多葡萄糖单元连接而成。|油脂 以短链三酯示意甘油与脂肪酸形成的连接。|蛋白质 以二肽示意连接氨基酸残基的肽键。',['starch','lipid','glycyl'],['淀粉 · 局部骨架','三酯结构示意','二肽 · 局部示意'],[null,[1,2,3,7,8,10,11,12,14],[2,3,4]]],
 39:['乙烯 打开双键中的一个键可形成新的连接。|聚酯 链中形成酯基，同时产生水。|聚乙烯 留意长链中反复出现的两个碳原子。',['ethene','polyester','pe'],['CH₂＝CH₂','聚酯 · 局部模型','—CH₂—CH₂—'],[[0,1],[3,4,5,7,8,9]]],
 151:['氯化氢 绿色是氯，浅色是氢。|共用电子 观察一对电子在两个原子之间的位置。|极性 电负性较大的一端对电子吸引较强。',['hcl','hbond','hpolar'],['HCl','一对共用电子','极性共价键']],
 152:['球棍模型 先数碳氢单键，再看碳碳双键。|σ 键 每一对成键原子之间只有一个 σ 键。|π 键 垂直于分子平面的轨道发生侧向重叠。',['ethene','sigma','pi'],['H₂C＝CH₂','σ 键骨架','π 电子云示意'],[[0,1]]],
 153:['碳原子 观察一个碳原子连接的三个原子。|键角 三个成键方向近似位于同一平面。|侧面观察 留出未杂化的 p 轨道形成 π 键。',['ethene','sigma','pi'],['乙烯','平面三角形 · 约 120°','垂直于分子平面'],[[0]]],
 154:['氨分子 数一数氮原子周围的共用电子对。|水分子 比较氧原子的成键数和孤电子对数。|并排比较 半透明区域标记中心原子的孤电子对。',['nh3pairs','h2opairs','nh3pairs/h2opairs'],['NH₃','H₂O','NH₃　·　H₂O']],
 155:['二氧化碳 两个碳氧键的方向在同一直线上。|水分子 两个氢氧键之间存在夹角。|比较结构 两个大小相等的键偶极能否正好抵消？',['carbon','water','carbon/water'],['O＝C＝O','H₂O','CO₂　·　H₂O']],
 156:['乙醇 寻找可用来形成氢键的 O—H。|二甲醚 氧的两侧分别连着什么原子？|分子间 同种分子之间能否形成氢键？',['ethanol','ether','ethanol/ether'],['CH₃CH₂OH','CH₃OCH₃','同分异构体'],[[2,8],[1]]],
 157:['中心离子 观察中心的铜离子。|配体 一个氨分子用一个氮原子配位。|数配位原子 数出直接连在中心离子周围的氮原子。',['copper','ligand','complex'],['Cu²⁺','NH₃ · 一个配位原子','[Cu(NH₃)₄]²⁺']],
 161:['结构 先找出连接羟基的碳原子。|碳骨架 隐去氢原子，沿碳链逐个计数。|支链 括号中的甲基也含有碳原子。',['butanol','butanol','butanol'],['(CH₃)₂CHCH₂OH','骨架 · 省略氢','甲基支链'],[[3,4],null,[2]]],
 162:['选主链 先找连续的最长碳链。|看支链 观察支链连接在哪一个碳原子上。|编号方向 让取代基的位置编号尽量小。',['methylbutane','methylbutane','methylbutane'],['CH₃CH₂CH(CH₃)CH₃','甲基支链','从近端起编'],[[0,1,2,4],[3],[4,2]]],
 163:['一种连接 链状烯烃的双键减少了两个氢。|另一连接 观察碳链首尾相连后的氢原子数。|比较 只知道原子数，能否唯一确定结构？',['butene','ring','butene/ring'],['1-丁烯','环丁烷','C₄H₈ · 两种结构'],[[0,1]]],
 164:['端位双键 双键一端是否连着两个相同基团？|同侧 观察两个甲基相对于双键的位置。|异侧 试想双键能否自由旋转。',['butene','cis','trans'],['1-丁烯','2-丁烯 · 顺式','2-丁烯 · 反式'],[[0,1],[0,3],[0,3]]],
 165:['找碳原子 依次判断各个碳连着哪些基团。|看中间碳 观察相连的羟基、羧基、甲基和氢。|转动观察 转动模型，确认四个连接方向。',['lactic','lactic','lactic'],['CH₃CH(OH)COOH','四个连接方向','乳酸 · 一种构型'],[null,[1],[0,2,3,9]]],
 166:['端位 观察碳链两端甲基的对称关系。|中间 中间碳原子所连的氢属于另一种环境。|换角度 从另一侧比较替换一个氢的结果。',['propane','propane','propane'],['CH₃CH₂CH₃','中间的亚甲基','端部的两个甲基'],[[0,2],[1],[0,2]]],
 167:['甲苯 除去氢原子，只剩哪种元素？|苯酚 观察苯环外氧原子的位置。|比较 烃只由碳和氢两种元素组成。',['toluene','phenol','toluene/phenol'],['C₆H₅CH₃','C₆H₅OH','比较元素组成'],[null,[0]]],
 168:['苯酚 找出直接与氧相连的环碳。|苯甲醇 注意氧和苯环之间多出的碳原子。|比较 羟基与苯环是否直接相连？',['phenol','benzyl','phenol/benzyl'],['C₆H₅OH','C₆H₅CH₂OH','羟基的位置'],[[0,1],[0,1,2]]],
 169:['丙酮 羰基碳两侧都连接着碳。|丙醛 比较羰基碳与末端氢的关系。|比较 两个分子的羰基分别位于哪里？',['propanone','propanal','propanone/propanal'],['CH₃COCH₃','CH₃CH₂CHO','C₃H₆O · 羰基位置'],[[1,2],[2,3,9]]],
 170:['乙酸乙酯 找到连接两个碳片段的酯基。|酸的部分 对比水解产物中的羧酸。|醇的部分 观察单键氧另一侧的碳原子数。',['acetate','ethanoic','ethanol'],null,[[1,2,3],[1,2,3],[1,2,8]]],
 171:['甘氨酸 找出氨基与羧基的位置。|加质子 比较带正电的产物中氮连接的氢原子数。|失质子 羧基失去质子后形成羧酸根。',['glycine','glycinium','glycinate'],['H₂NCH₂COOH','H₃N⁺CH₂COOH','H₂NCH₂COO⁻'],[null,[0],[2,3,4]]],
 172:['麦芽糖 比较水解前两个环的大小和类型。|蔗糖 分别观察六元环和五元环。|葡萄糖 观察六元环，注意环上还有一个氧原子。',['maltose','sucrose','sugarring'],['环骨架 · 省略支链','环骨架 · 省略支链','葡萄糖 · 环骨架']],
 173:['酯基 以甘油三酯的连接方式作示意。|找连接点 观察标亮的酯基，一处对应一份碱。|比较甘油 以甘油的三个羟基核对酯基数目。',['lipid','lipid','glycerol'],['三酯 · 短链示意','按酯基计量','甘油'],[null,[1,2,3,7,8,10,11,12,14],[0,3,5]]],
 174:['链节 看看主链上连着的甲基支链。|还原双键 把主链上相邻的两个碳还原为双键。|对比乙烯 乙烯聚合后能否得到甲基支链？',['pp','propene','ethene'],['聚合物 · 局部链段','CH₂＝CHCH₃','CH₂＝CH₂'],[null,[1,2],[0,1]]]
}


export function organicPlate(d,g,id,options={}){
 const {T,piece,rig,ball,hoop,rod,vector,ghost,root,tube}=d
 const stickAtom=(s,xyz,r)=>bead(d,s,xyz,g,r)
 if(['starch','maltose','sucrose','sugarring'].includes(id)){
   sugar(d,g,id);g.rotation.x=.306
   return ['C','O']
 }
 if(id==='calcite'){
    stickAtom('Ca',[-1.8,0,0],.639)
    molecule(d,'carbonate',g,{xyz:[.941,0,0]})
    return ['Ca','C','O']
 }
 if(id==='pe'||id==='pp'){
    polymer(d,g,6,id==='pp');return ['C','H']
 }
 if(['copper','ligand','complex'].includes(id)){
    if(id!=='ligand')stickAtom('Cu',[0,0,0],.603)
    for(let j=0;j<(id==='ligand'?1:id==='complex'?4:0);j++){
       const a=j*PI*.5,R=id==='ligand'?0:1.979,x=R*cos(a),y=R*sin(a)
       stickAtom('N',[x,y,0],.45)
       if(R)stick(d,g,[0,0,0],[x,y,0],brass,.104)
       for(let u=0;u<3;u++){
         const f=PI*2*u/3+.233
         const point=[x+.372*cos(a)-.982*sin(a)*cos(f),y+.372*sin(a)+.982*cos(a)*cos(f),.982*sin(f)]
         stickAtom('H',point,.284);stick(d,g,[x,y,0],point)
       }
    }
    g.rotation.set(.537,.264,.193)
    return id==='ligand'?['N','H']:id==='complex'?['Cu','N','H']:['Cu']
 }
 if(id==='hbond'||id==='hpolar'){
   const pos=id==='hpolar'?.169:.092
   stickAtom('Cl',[.953,0,0],.617);stickAtom('H',[-.953,0,0],.375)
   stick(d,g,[-.953,0,0],[.953,0,0],alloy,.052)
   for(let i of [-1,1])ball(.072,blue,pos,i*.105,.136,g)
   if(id==='hpolar')vector([-.667,.666,0],[.626,.666,0],orange,g,.034)
   return ['Cl','H']
 }
 if(id==='h2opairs'||id==='nh3pairs'){
    const water=id==='h2opairs'
    stickAtom(water?'O':'N',[0,0,0])
    const vecs=water?[[-.79,-.613,0],[.79,-.613,0],[0,.577,.817],[0,.577,-.817]]:[[-.816,-.333,.471],[.816,-.333,.471],[0,-.333,-.943],[0,.999,0]]
    for(const [i,v]of vecs.entries()){
      if(i<(water?2:3)){const end=v.map(x=>x*1.153);stickAtom('H',end);stick(d,g,[0,0,0],end)}
      else{
       const a=v.map(x=>x*.717)
       const o=ball(.373,0x5e85ea,...a,g,ghost(.298));o.scale.z=.591
       o.quaternion.setFromUnitVectors(d.vec(0,0,1),d.vec(...v).normalize())
       for(let s of [-1,1])ball(.085,blue,a[0]+s*.122,a[1],a[2],g)
      }
    }
    g.rotation.y=-.626;g.rotation.x=.193
    return [water?'O':'N','H']
 }
 if(id==='sigma'||id==='pi'){
   for(const s of [-1,1]){
    const x=.676*s
    stickAtom('C',[x,0,0],.416)
    for(const u of [-1,1]){
     const h=[x+s*.557,u*.942,0];stickAtom('H',h);stick(d,g,[x,0,0],h,mint,.087)
    }
   }
   stick(d,g,[-.676,0,0],[.676,0,0],mint,.091)
   if(id==='pi')for(let i of [-1,1]){
      const obj=ball(.357,i>0?amber:violet,0,0,i*.71,g,ghost(.533))
      obj.scale.set(1.235,.315,.434)
   }
   g.rotation.x=id==='pi'?1.193:.192
   return ['C','H']
 }
 const obj=molecule(d,id,g,options)
 return obj.elements
}
export async function organic(c,k){
 const d=await desk(c)
 const [script,types,titles,spots]=collections[k]
 return showcase(d,script,(scene,i)=>{
    const ids=types[i].split('/'),els=[],duo=ids.length===2,sizes=[]
    for(const [j,name] of ids.entries()){
       const body=d.rig(0,0,0,1,0,scene)
       const theta=k===33&&j===1&&i===2?PI:i===2&&[165,166].includes(k)?.817:0
       const elements=organicPlate(d,body,name,{rotation:[0,theta,0],highlight:spots?.[i],hydrogen:!(i===1&&[161,162].includes(k))})
       els.push(...elements)
       if(duo){
         const dims=new d.T.Box3().setFromObject(body,true)
         sizes.push([body,dims.getSize(d.vec()),dims.getCenter(d.vec())])
       }
    }
    if(duo){
       const w=(sizes[0][1].x+sizes[1][1].x+.977)
       sizes.forEach(([obj,s,x],t)=>{obj.position.sub(x);obj.position.x+=(t?1:-1)*(w-s.x)*.5})
    }
    return {title:titles?.[i]||formula(types[i]),legend:legend(els)}
 })
}

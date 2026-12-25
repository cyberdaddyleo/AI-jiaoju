import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

export const solutionCases=[16,18,19,20,61,87,88,89,90,91,92,93,94,97,111,112,113,135,136,137,141,182]
const guide={
16:'30 克 在相同温度下，用同样多的水作比较。|36 克 比较所加盐量与溶解度上限。|40 克 达到平衡后，杯底还会不会有晶体？',
18:'氢离子 根据氢离子浓度的指数判断 pH。|氢氧根 先由浓度求 pOH，再与 pH 联系。|中性 25 ℃ 下，氢离子与氢氧根离子浓度相等。',
19:'氯化铵 考察铵根离子对水解平衡的影响。|醋酸钠 醋酸根与水反应生成氢氧根。|氯化钠 比较钠离子和氯离子的水解倾向。',
20:'离子积大 离子积超过溶度积，观察固相的趋势。|恰好相等 溶解和沉淀速率相等。|离子积小 与固体接触时，观察固体量的变化趋势。',
61:'水温 先找实验中有意改变的条件。|计时 观察并记录哪些可测量的结果？|水量 两组实验应尽量保证其他条件相同。',
87:'甲溶液 是否饱和只和此时的溶解能力比较。|乙溶液 先看标签上的质量分数。|比较 浓度的比较看质量分数的实际值。',
88:'溶剂 把溶解度所对应的水作为基准。|饱和液 分母是盐和水的质量之和。|换算 若有 100 克溶液，按相同比例折算。',
89:'原溶液 先辨认原来的水和盐各有多少。|蒸发 盐的总量不变，只有水减少。|平衡 计算剩余的水在该温度下能溶解多少盐。',
90:'高温 由盐与水的比例算出原来的水量。|降温 忽略水分损失，找出不变的量。|低温 比较降温前后能溶解的盐的质量。',
91:'第一杯 盐的质量等于溶液质量乘以质量分数。|第二杯 用同样的方法求第二杯里盐的质量。|合并 两杯里的盐和溶液质量要分别求和。',
92:'起始 读取溶解前的温度。|溶解 观察固体逐渐消失的过程。|比较 近似绝热，考虑温度降低时能量转移的方向。',
93:'酸性样品 酚酞加入酸性溶液后观察颜色。|中性样品 和酸性样品有明显色差吗？|碱性样品 以明显的显色作为对照。',
94:'盐酸 看清标签上的溶液质量与浓度。|碱液 比较参加反应的两种溶质的质量。|混合 将溶质的质量比与所需质量比作比较。',
97:'反应前 称量碳酸钙与盐酸，合计起始质量。|气体逸出 反应过程中减少的质量来自哪里？|反应后 反应完全且没有其他损失，按守恒求解。',
111:'选体积 假设取 1 L 溶液，换算成毫升。|算质量 用密度算溶液质量，再乘质量分数。|物质的量 用摩尔质量把溶质的质量换成摩尔数。',
112:'化学式 找到一个化学式单位里的钠原子数。|电离 只考虑题设中的完全电离。|计量关系 溶液体积相同，浓度比等于物质的量之比。',
113:'第一份 每个氯化钠化学式单位含一个氯。|第二份 每个氯化钙化学式单位含两个氯。|混合 合并氯离子的量，同时考虑总体积。',
135:'弱酸 粒子示意中，成对相连表示未电离分子。|加水 观察同样多的酸分散在更大的体积里。|新平衡 区分电离比例与单位体积内的离子数。',
136:'中性 两种离子的浓度相等。|离子积 两个相等的数相乘得到十的负十二次方。|求 pH 先求出中性时的氢离子浓度。',
137:'加酸 用等体积的小杯比较氢离子和氢氧根的量。|加碱 扣除等量反应的氢离子。|混合 剩余氢离子分布在原来两倍的体积中。',
141:'离子浓度 查看阳离子和阴离子的浓度。|求离子积 两个一价离子的浓度相乘。|比较 将乘积和溶度积进行数量级比较。',
182:'滴定前 模型中的醋酸属于弱酸。|等量点 等物质的量恰好反应后主要生成醋酸钠。|水解 比较醋酸根与水作用前后氢氧根的浓度。'
}


export function ionsIn(d,g,count,symbols,countX=3,h=2.328,offset=.339,width=1.38){
 const batch=d.rig(0,0,0,1,0,g)
 const rows=ceil(count/countX)
 for(let j=0;j<count;j++){
    let sym=symbols[j%symbols.length]
    const pos=[(j%countX-(countX-1)/2)*width/(countX-1),offset+h*((floor(j/countX)+.5)/rows),.262*sin(j*2.348)]
    const paired=sym.includes('~')
    if(paired){
       const t=d.rig(...pos,1,0,batch);t.rotation.z=.504*sin(j*3.864)+.42
       const [s,t1]=sym.split('~')
       d.ball(.104,red,-.105,0,0,t);d.ball(.156,blue,.134,0,0,t)
    }else if(sym==='sugar')d.ball(.132,amber,...pos,batch)
    else if(sym==='+'||sym==='−')d.map(sym,pos,sym==='+'?red:blue,.296,batch)
    else d.fixed(sym,...pos,.613,.321,sym.includes('⁺')?oxide:hi,batch,'#effaff')
 }
 return batch
}
export async function solutions(c,k){
 const d=await desk(c,'hardware wetlab analyst metrology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return station(d,guide[k],(g,i,L)=>{
  const {beaker,bulb,dish,ph,therm,drop,sample,level,electronic,granules,bubbles}=L
  const P=(id,x=0,y=0,z=0,size=1,u=0)=>piece(id,x,y,z,size,u,g)
  const floor=(w=1)=>P('island',0,0,0,[w,1,1])
  const tag=(text,x,y,z,w=1.91,fg=textInk)=>fixed(text,x,y,z,w,.355,fg,g,'#f9fdff')
  const to=(a,b,col=orange)=>vector(a,b,col,g,.041)
  const bar=(x,aa,bb,names,selected=0)=>{
    const y=.694,u=.749,height=2.857
    const a=rig(x,.032,0,1,0,g)
    brick(2.093,3.493,.237,navy,0,1.817,-.26,.104,a)
    brick(1.977,3.36,.083,0xe6f3ff,0,1.817,-.108,.044,a)
    for(let j=0;j<2;j++){
      const H=(j?bb:aa)*2.048,x=(j-.5)*.908
      if(H>0)brick(.571,H,.215,j?orange:blue,x,y+H*.5,0,.044,a)
      fixed(names[j],x,.361,.16,.837,.287,textInk,a)
      fixed(names[j+2],x,y+.286+H,.143,.834,.316,j?warm:hi,a)
    }
  }
  if(k===16||k===61||k===87){
    if(k===16){
     floor()
     for(let j=0;j<3;j++){
       const x=(j-1)*2.194,z=0
       const a=beaker(g,x,.017,z,.893,2.411,j?.666:.628,clear,['30 g','36 g','40 g'][j])
       if(j===2)granules(a,32,.743,.186,.086,chalk,'cube')
       if(j===i){hoop(.988,.053,orange,0,.04,0,false,a);to([x,3.587,0],[x,2.583,0])}
     }
     return '100 g 水 · 溶解上限 36 g'
    }
    floor()
    for(let j=0;j<2;j++){
      const a=beaker(g,(j-.5)*3.29,0,0,1.177,2.454,.656,clear,k===61?'100 g 水':j?'乙 · 15%':'甲 · 5%')
      if(k===61){
        const icon=piece('probe',-.223,.782,0,1.574,0,a)
        fixed(j?'40°C':'20°C',-.216,3.427,.31,.681,.31,'#adf7ec',a)
        for(let s of [-1,1])brick(.487,.474,.45,0xffefce,.399*s,.277,.145,.047,a)
        if(i===1){
          const t=rig(.767,2.918,.541,.54,0,a)
          piece('watch',0,0,0,1,0,t)
          rod([0,0,.326],[j?.685:-.468,j?.057:.509,.326],.04,red,t)
        }
      }else{
        const name=j?'未饱和':'已饱和';tag(name,(j-.5)*3.29,2.926,0,1.566)
        if(i===j||i===2)hoop(1.236,.045,orange,0,.063,0,false,a)
      }
    }
    return (k===61?['改变水温','测量溶解时间','控制水量']:['甲 · 5%','乙 · 15%','比较质量分数'])[i]
  }
  if(k===18||k===19||k===93||k===136||k===182){
    floor()
    const chem=k===18?['[H⁺] = 10⁻³','[OH⁻] = 10⁻³','[H⁺] = [OH⁻]']:k===19?['NH₄Cl','CH₃COONa','NaCl']:k===93?['酸性','中性','碱性']:k===182?['CH₃COOH','CH₃COONa','水解']:['[H⁺] = [OH⁻]','Kw = 10⁻¹²','[H⁺] = 10⁻⁶']
    const desc=k===18?['c(H⁺) · mol/L','c(OH⁻) · mol/L','25 ℃ · 中性']:k===19?['铵根离子','醋酸根离子','钠离子与氯离子']:k===93?['酚酞 · 酸性','酚酞 · 中性','酚酞 · 碱性']:k===182?['弱酸','等量中和','CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻']:['中性溶液','氢离子与氢氧根','比较温度条件']
    if(k===136||k===182){
      const jar=beaker(g,-1.631,0,0,1.238,2.773,.72,clear,'',0)
      ionsIn(d,jar,6,k===136?['+','−']:i===0?['+~−']:i===1?['Na⁺','Ac⁻']:['Na⁺','Ac⁻','OH⁻','HAc','Na⁺','H₂O'],2,1.731,.107,1.063)
      const meter=P('meter',1.69,0,0,1.164)
      fixed(k===136?['中性','10⁻¹²','10⁻⁶'][i]:['HAc','NaAc','Ac⁻ → OH⁻'][i],1.693,1.193,.769,1.988,.463,'#b7fff8',g)
      fixed(k===136?['浓度相同','两者乘积','氢离子浓度'][i]:['醋酸','醋酸钠','水解'][i],1.66,2.252,0,2.617,.37,hi,g)
    }else{
      const color=k===93&&i===2?0xeb247e:clear
      const jar=beaker(g,-1.672,0,0,1.138,2.584,.65,color)
      tag(chem[i],-1.682,1.077,1.172,1.948)
      if(k===93)drop(g,-1.691,3.286,0,clear,.934)
      else{
         const strip=rig(-1.697,2.506,0,1,0,g);strip.rotation.z=-.163
         brick(.475,2.397,.065,0xffefcb,0,0,0,.024,strip)
         brick(.476,.721,.068,(k===18?[0xf96732,blue,lime]:[amber,mint,lime])[i],0,-.816,0,.029,strip)
      }
      P('meter',1.628,0,0,1.183)
      fixed(k===93?'酚酞':k===18?'pH':i===2?'中性':i?'偏碱':'偏酸',1.626,1.228,.761,1.979,.466,'#b9ffec',g)
      if(k!==93)ph(g,1.59,2.637,0,k===18?[3,11,7][i]:NaN,.574)
      else tag('指示剂',1.581,2.431,0)
    }
    return desc[i]
  }
  if(k===20||k===141){
    floor()
    const jar=beaker(g,-1.677,.02,0,1.207,2.788,.722,clear,'',0)
    const amount=k===20?[43,21,4][i]:i===2?42:0
    if(amount)granules(jar,amount,.889,amount*.011,.125,0xd0aa43)
    ionsIn(d,jar,6,['+','−'],3,1.052,.744,1.456)
    bar(1.487,k===20?[1,.637,.281][i]:1,k===20?.637:.207,['Q','Kₛₚ',k===20?'':i?'10⁻⁸':'?',k===20?'':'10⁻¹⁰'])
    return (k===20?['Q ＞ Kₛₚ','Q = Kₛₚ','Q ＜ Kₛₚ']:['c₊ = c₋ = 10⁻⁴ mol/L','Q = 10⁻⁴ × 10⁻⁴','数量级示意'])[i]
  }
  if(k>=88&&k<=90||k===111){
    const sat=k===88,drop=k===90,other=k===111
    const label=sat?['100 g 水','饱和溶液','100 g 溶液']:drop?['80 g','降温中','低温平衡']:other?['1 L','1 050 g','5.85%']:['140 g','水蒸发','平衡']
    const data=sat?[1,.25,['水','盐','100','25']]:drop?[1,[.6,.6,.2][i],['水','盐','50 g',i>1?'?':'30 g']]:other?[1,.0585,['溶液','盐','100%','5.85%']]:[i?.75:1,i===2?.3:.4,['水','盐',i?'75 g':'100 g',i===2?'?':'40 g']]
    floor()
    const a=beaker(g,-1.489,0,0,1.193,3.024,sat?[.622,.754,.609][i]:drop?.681:other?.761:i?.568:.728,clear,'',12)
    tag(label[i],-1.496,1.069,1.272,1.72)
    bar(1.524,...data)
    if(i===2&&!sat&&!other)granules(a,49,.884,.393,.142,0xb3c3d9,'cube')
    if(k===89&&i===1)for(let s of [-1,0,1])to([-1.493+s*.449,2.101,0],[-1.493+s*.449,3.558,0],sky)
    if(drop)therm(a,-.473,1.276,-.124,i===0?'高温':i===2?'低温':'↓',1.238)
    return (sat?['25 g 盐 / 100 g 水','溶液总质量 125 g','按质量比例换算']:drop?['60 g / 100 g 水','水量保持不变','20 g / 100 g 水']:other?['1 L = 1 000 mL','ρ = 1.05 g/mL','M = 58.5 g/mol']:['40 g / 100 g 水','水减少 25 g','比较原有盐量和可溶量'])[i]
  }
  if([91,94,113,137].includes(k)){
    const data={
      91:[['50 g','150 g','200 g'],['10%','20%','混合后'],['50 g × 10%','150 g × 20%','总盐量 ÷ 总质量']],
      94:[['36.5 g','40 g','76.5 g'],['10% HCl','10% NaOH','混合'],['HCl · 3.65 g','NaOH · 4.0 g','比较溶质质量比']],
      113:[['V','V','2V'],['NaCl','CaCl₂','混合'],['0.1 mol/L','0.1 mol/L','Cl⁻ 总量 ÷ 2V']],
      137:[['V','V','2V'],['HCl','NaOH','混合'],['0.03 mol/L','0.01 mol/L','等体积混合']]
    }[k]
    floor()
    for(let j=0;j<3;j++){
      const x=(j-1)*2.122,chosen=i===j||i===2
      const jar=beaker(g,x,0,0,.912,2.852,j===2&&i!==2?0:(k===91?[.208,.624,.832]:k===94?[.387,.424,.811]:[.416,.416,.832])[j],clear,'',9)
      tag(data[0][j],x,3.287,0,1.575,j===i?warm:hi)
      tag(data[1][j],x,.855,.947,1.524)
      if(i===j)hoop(.978,.041,orange,x,.046,0,false,g)
    }
    return data[2][i]
  }
  if(k===92||k===97){
    const acid=k===97
    const scale=electronic(g,0,0,0,acid?['110.0 g','…','? g'][i]:['20°C','…','15°C'][i],acid,1.378)
    const jar=beaker(g,0,.027,0,1.213,2.539,.593,clear,'',10)
    if(i!==2)granules(jar,i?15:38,.896,i?.188:.424,.106,0xb6b2a9)
    if(acid&&i===1)bubbles(jar,31,.927,3.191)
    if(!acid)therm(jar,-.327,.731,0,['20°C','…','15°C'][i],1.514)
    return (acid?['10 g + 100 g','CO₂ · 4.4 g','无其他损失']:['20 ℃','固体逐渐溶解','15 ℃'])[i]
  }
  if(k===112||k===135){
    const weak=k===135
    floor(.897)
    const a=beaker(g,0,.015,0,1.369,3.563,weak?i?.899:.386:.786,clear,'',0)
    if(weak){
      const symbols=Array(i===2?4:5).fill('+~−').concat(i===2?['+','−','+','−']:['+','−'])
      ionsIn(d,a,symbols.length,symbols,4,i?2.463:.903,.247,1.841)
    }else ionsIn(d,a,9,['Na⁺','SO₄²⁻','Na⁺'],3,2.363,.211,1.682)
    return (weak?['部分电离 · 示意','体积增大','电离比例增大']:['Na₂SO₄','2Na⁺ + SO₄²⁻','0.20 mol/L × 2'])[i]
  }
 })
}

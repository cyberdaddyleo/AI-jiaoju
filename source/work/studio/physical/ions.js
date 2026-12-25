import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

import {organicPlate} from './organic.js'
export const ionCases=[13,14,46,50,51,53,54,56,57,81,83,84,85,95,104,108,117,119,120,121,138,139,140,181,183]
const guide={
 13:'亚铁离子 跟踪同一个铁原子，比较化合价升降。|铜离子 铜离子变成金属铜，电荷发生什么变化？|氯离子 形成沉淀时，氯元素的化合价改变了吗？',
 14:'锌片 生成锌离子时，电子进入了哪一侧？|铜离子 观察铜离子得到电子后的变化。|硫酸根 对照反应前后，哪种离子始终没有变化？',
 46:'两个氧 一个碳原子分别与两个氧原子成键。|一个氧 比较两种物质中氧和碳的原子个数比。|碳酸钙 在碳酸根中寻找碳原子。',
 50:'硫酸 观察电离后出现的阳离子。|氢氧化钙 观察电离后出现的阴离子。|碳酸钠 按物质组成分类，避免只看溶液酸碱性。',
 51:'尿素 找出结构中两个相同的含氮基团。|硫酸钾 区分肥料中所含元素与肥料三要素。|磷酸二氢钙 找出含磷的阴离子。',
 53:'纯碱 比较阳离子和碳酸根的个数比。|小苏打 找出碳酸氢根中多出的元素。|氧化钠 看组成中是否含有碳。',
 54:'氯化亚铁 用两个氯原子的负价总和推算。|氧化铁 先求三个氧的化合价总和，再均分到两个铁。|铁粉 单质中各原子的化合价如何规定？',
 56:'氨 氢显正一价，考虑三个氢的总和。|二氧化氮 两个氧原子的化合价共为负四。|硫酸 注意氢、氧各自的化合价和个数。',
 57:'氯气 两个相同的原子形成单质。|氯化钠 根据钠的正一价推算氯的化合价。|次氯酸钠 先确定钠和氧的化合价，再求氯。',
 81:'看括号 找出一个硫酸根中的氧原子数。|看角码 数出一个化学式单位包含的硫酸根。|看系数 最后考虑两个化学式单位。',
 83:'看质量 把铁和氧的质量比写成对应的两份。|除相对质量 用每份质量除以相应的相对原子质量。|化简 比值的分子分母同乘一个数。',
 84:'无水部分 先读出一份硫酸铜的式量。|结晶水 注意水分子前面的系数。|总质量 结晶水占整个晶体质量的几分之几？',
 85:'分解前 数清钙、碳、氧的原子个数。|减去氧化钙 从起始元素清单中扣除一个钙和一个氧。|剩余 成分必须同时满足每种元素的原子守恒。',
 95:'元素组成 观察钠、碳和氧三种元素。|电离 注意电离生成的两类离子。|水解 区分盐的组成和水溶液的酸碱性。',
 104:'尿素 查看尿素中两个含氮的基团。|求比例 先求每 60 份质量中氮的质量。|按比例算 将质量分数乘样品的 30 千克。',
 108:'臭氧 观察每个臭氧分子由几个原子组成。|多个分子 分子数与原子数的比值保持不变。|物质的量 将相同的倍数关系用于摩尔数。',
 117:'铁和氧 先算出四个氧的化合价总和。|三个铁 假设三个铁都是正二价，比较总和。|配平 每把一个铁从正二价换成正三价，总和增加一。',
 119:'氮气 氮气中的氮以单质形式存在。|过程甲 比较氮气和氨中氮元素的存在形式。|过程乙 比较铵态氮和硝态氮中氮的化合价。',
 120:'二氧化硫 由氧的化合价与个数推算硫的化合价。|硫酸根 硫酸根离子中各化合价的和是负二。|比较 判断硫的化合价升高还是降低。',
 121:'单质 先确定氯气中氯的化合价。|升高 比较一个氯原子的失电子数。|降低 再与一个氯原子的得电子数对照。',
 138:'一价阴离子 每个碳酸氢根带一个单位负电荷。|二价阴离子 比较一个碳酸根所带的电荷。|合计电荷 电荷守恒需把物质的量乘以电荷数。',
 139:'溶解 观察钠离子和醋酸根的初始数量比。|部分水解 追踪转化为醋酸分子的部分。|物料守恒 把仍存在的醋酸根和已生成的醋酸相加。',
 140:'化学式 一个化学式单位含几个 B？|溶解 一份盐分成一份阳离子和两份阴离子。|代入 浓度的指数来自离子方程式的系数。',
 181:'铁离子 比较一个亚铁离子变化前后的正电荷。|受电子方 一个氧化剂粒子需要得到两个电子。|守恒 总得电子数和总失电子数必须相等。',
 183:'两个单体 连接两个单体需要形成一个新的酯键。|四个单体 比较单体数和中间的连接点数。|推广 把直链规律推广到一百个单体，两端不相连。'
}
const tables={
 50:[['H₂SO₄','H⁺ H⁺ SO₄²⁻'],['Ca(OH)₂','Ca²⁺ OH⁻ OH⁻'],['Na₂CO₃','Na⁺ Na⁺ CO₃²⁻']],
 51:[['CO(NH₂)₂','N N'],['K₂SO₄','K⁺ K⁺ SO₄²⁻'],['Ca(H₂PO₄)₂','Ca²⁺ H₂PO₄⁻ H₂PO₄⁻']],
 53:[['纯碱','Na⁺ Na⁺ CO₃²⁻'],['小苏打','Na⁺ HCO₃⁻'],['氧化钠','Na⁺ Na⁺ O²⁻']],
 54:[['FeCl₂','Fe Cl⁻ Cl⁻'],['Fe₂O₃','Fe Fe O²⁻ O²⁻ O²⁻'],['Fe','Fe Fe Fe']],
 56:[['NH₃','N H H H'],['NO₂','N O O'],['H₂SO₄','H H S O O O O']],
 57:[['Cl₂','Cl Cl'],['NaCl','Na⁺ Cl'],['NaClO','Na⁺ Cl O']],
 95:[['Na₂CO₃','Na Na C O O O'],['Na₂CO₃','Na⁺ Na⁺ CO₃²⁻'],['碳酸根水解','CO₃²⁻ H₂O → HCO₃⁻ OH⁻']],
 117:[['Fe₃O₄','Fe Fe Fe O²⁻ O²⁻ O²⁻ O²⁻'],['假设 · 验算','Fe²⁺ Fe²⁺ Fe²⁺'],['总正价需为 +8','Fe²⁺ Fe³⁺ Fe³⁺']],
 138:[['一价负离子','Na⁺ HCO₃⁻'],['二价负离子','Na⁺ Na⁺ CO₃²⁻'],['电荷配比','1 1 → 2']],
 139:[['溶解后 · 计数示意','Na⁺ Na⁺ Na⁺ Ac⁻ Ac⁻ Ac⁻'],['一部分水解','Ac⁻ H₂O → HAc OH⁻'],['Ac⁻ 代表醋酸根','Na⁺ Na⁺ Na⁺ Ac⁻ Ac⁻ HAc']],
 140:[['AB₂','A B B'],['溶解 · 计量比','A²⁺ B⁻ B⁻'],['Kₛₚ = [A²⁺] · [B⁻]²','s 2s 2s']]
}
export function token(d,g,s,x,y,z,r=.548,color){
 const a=d.rig(x,y,z,1,0,g)
 const atom=s.match(/^[A-Z][a-z]?/)?.[0]
 const col=color??(s.includes('⁺')?0xc74930:s.includes('⁻')?0x1575bb:elementColors[atom]||mint)
 if(s==='→'){d.vector([-.461,0,0],[.461,0,0],brass,a,.048);return a}
 const pale=col===elementColors.H||col===alloy||col===amber
 const lump=d.disk(r,.293,col,0,0,0,a,true)
 d.hoop(r*.937,.045,alloy,0,0,.132,true,a)
 d.hoop(r*.839,.013,white,0,0,.153,true,a,d.ghost(.37))
 d.fixed(s,0,0,.167,r*1.642,r*(s.length>4?.661:.877),pale?textInk:'#fff',a)
 return a
}
export async function ions(c,k){
 const d=await desk(c,'hardware wetlab atomworks analyst')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return station(d,guide[k],(g,i,L)=>{
  const {beaker,dish,granules}=L
  const P=(id,x=0,y=0,z=0,size=1,u=0)=>piece(id,x,y,z,size,u,g)
  const B=(name,x,y,r=.553,col)=>token(d,g,name,x,y,0,r,col)
  const small=(id,x=0,y=0,z=0,size=.812,highlight)=>molecule(d,id,g,{xyz:[x,y,z],size,highlight,selectable:false})
  const to=(x=-.869,y=.111,X=.869,Y=y,col=orange)=>vector([x,y,.156],[X,Y,.156],col,g,.042)
  const name=(s,x,y,z=.223,w=1.772,fg=textInk)=>fixed(s,x,y,z,w,.48,fg,g,'#f6fbff')
  const pad=(x,y,w)=>{brick(w,.208,.91,steel,x,y,0,.053,g);brick(w-.051,.081,.887,alloy,x,y+.107,0,.03,g)}
  if(k===13||k===14||k===181||k===121){
    const [a,z,e,word]=({13:[['Fe²⁺','Fe³⁺',1,'铁的价态'],['Cu²⁺','Cu',-2,'铜的价态'],['Cl⁻','AgCl',0,'氯的价态']],14:[['Zn','Zn²⁺',2,'锌失电子'],['Cu²⁺','Cu',-2,'铜离子得电子'],['SO₄²⁻','SO₄²⁻',0,'反应前后']],181:[['Fe²⁺','Fe³⁺',1,'一个铁离子'],['氧化剂','还原产物',-2,'得到两个电子'],['2Fe²⁺','2Fe³⁺',2,'配平电子数']],121:[['Cl₂','Cl₂',0,'氯气'],['Cl','Cl(+1)',1,'升高一价'],['Cl','Cl(−1)',-1,'降低一价']]})[k][i]
    B(a,-2.053,0,.884,navy);B(z,2.053,0,.884,mint)
    pad(-2.053,-1.053,2.148);pad(2.053,-1.053,2.148)
    to(-.979,0,.978)
    if(e){
      const s=e>0?1:-1
      tube([[-1.929*s,.846,0],[-1.491*s,1.399,0],[0,1.575,0],[1.202*s,1.672,0]],.026,steel,g)
      to(1.199*s,1.67,1.994*s,1.787,blue)
      for(let j=0;j<abs(e);j++)P('electron',.641*(j-(abs(e)-1)/2),1.602,.032,.246)
      name(e>0?'失电子':'得电子',0,.722,.022,1.699,hi)
    }else name('无电子转移',0,1.139,.069,2.347,wet)
    return word
  }
  if(k===46||k===119||k===120||k===104||k===108||k===51&&i===0){
    if(k===46){
      if(i===2)organicPlate(d,g,'calcite')
      else small(i?'monoxide':'carbon')
      return {title:['CO₂','CO','CaCO₃ · 组成示意'][i],legend:legend(i===2?['Ca','O','C']:['C','O'])}
    }
    if(k===119||k===120){
     const pair=(k===119?[['nitrogen'],['nitrogen','ammonia'],['ammonium','nitrate']]:[['dioxide'],['sulfate'],['dioxide','sulfate']])[i]
     pair.forEach((id,j)=>{
       const x=pair.length===1?0:(j-.5)*4.426
       small(id,x,0,0,.952)
       name(formula(id),x,-1.974,.246,1.806,hi)
     })
     if(pair.length>1)to(-.629,-.068,.682,-.068)
     return k===119?['氮气','过程甲 · 元素去向','过程乙 · 元素去向'][i]:['二氧化硫','硫酸根离子','硫的价态变化'][i]
    }
    if(k===108){
      const n=[1,3,2][i]
      for(let j=0;j<n;j++)small('ozone',(j-.5*(n-1))*3.2,0,0,.863)
      return ['O₃','每个分子的构成相同','0.5 mol × 3'][i]
    }
    small('urea',i===0?0:-1.469,0,0,1.076,[0,3])
    if(i>0){B('N',1.836,.463,.497);B('N',2.973,.463,.497);name('2 × 14',2.419,-.654)}
    return {title:k===51?'CO(NH₂)₂':['尿素','式量 60','30 kg × 28 / 60'][i],legend:legend(['C','H','N','O'])}
  }


  if(k===81||k===84||k===85){
    if(k===81){
     const n=i===0?1:3,rows=i===2?2:1
     for(let u=0;u<rows;u++){
        const y=-u*3.179
        if(i)for(let j of [-1,1])B('Al',-4.21,y+.595*j,.523,0x207fac)
        for(let j=0;j<n;j++)small('sulfate',2.424*(j-(n-1)/2),y,0,.594,[0,2,3,4])
        pad(i?-.491:0,y-1.32,i?9.07:3.572)
     }
     return {title:['一个 SO₄²⁻','Al₂(SO₄)₃','2Al₂(SO₄)₃'][i],legend:legend(['S','O'])}
    }
    if(k===84){
      if(i!==1){B('Cu²⁺',-2.103,1.027,.686);B('SO₄²⁻',-2.103,-.403,.689);name('160',-2.103,-1.683)}
      if(i)for(let j=0;j<5;j++){
        small('water',.22+(j%3)*1.409,.85-floor(j/3)*1.411,0,.549)
      }
      if(i)name('5 × 18',1.645,-1.683,.215,2.431)
      return ['CuSO₄','5H₂O','CuSO₄·5H₂O'][i]
    }
    const el=['Ca','C','O','O','O']
    if(!i)organicPlate(d,g,'calcite')
    else if(i===1){
     B('Ca',-2.593,0,.551);B('O',-1.351,0,.551)
     pad(-1.971,-.761,2.406);name('CaO',-1.987,-1.248)
     for(let j=0;j<3;j++)B(el[1+j],.279+1.299*j,0)
     pad(1.562,-.761,3.743)
    }else small('carbon')
    return {title:['CaCO₃ · 组成示意','按元素扣除','剩余的原子组成'][i],legend:legend(el.slice(i===2?1:0))}
  }
  if(k===83){
    const n=i===2?5:2
    for(let j=0;j<n;j++){
      const x=(j-(n-1)/2)*(n===2?3.116:1.364)
      const fe=j<(i===2?2:1)
      B(fe?'Fe':'O',x,.479,.625)
      if(i<2)name(i?fe?'7 ÷ 56':'3 ÷ 16':fe?'质量 7':'质量 3',x,-.779,.1,2.144)
    }
    return ['质量比 7 : 3','物质的量之比','原子个数比'][i]
  }
  if(k===183){
    const n=[2,4,9][i]
    for(let u=0;u<n;u++){
      const x=(u-(n-1)/2)*1.549
      brick(1.12,.849,.613,mint,x,0,0,.201,g)
      fixed(u===4?'…':u===8?'100':u>4?u+92:u+1,x,0,.337,.821,.464,'#fff',g)
      if(u){
        rod([x-1.13,0,0],[x-.411,0,0],.123,amber,g)
        small('water',x-.779,1.008,0,.398)
      }
    }
    return ['两个单体','四个单体','直链 · 中间部分省略'][i]
  }
  const [title,atoms]=tables[k][i],list=atoms.split(' '),wrap=list.length>5,cols=wrap?(list.length===7?4:3):list.length

  for(let u=0;u<list.length;u++){
    const s=list[u],n=wrap?u<cols?cols:list.length-cols:cols
    const x=(u%cols-(n-1)/2)*1.446,y=-floor(u/cols)*1.637
    B(s,x,y,.607)
    if(u%cols===0)pad(0,y-.812,n*1.437)
  }
  if(k===139&&i===2)return '只追踪 Na 与醋酸根 · 省略 OH⁻'
  return title+' · '+([54,56,57,117].includes(k)?'计数示意':'组成示意')
 },{pitch:.134,yaw:-.107})
}

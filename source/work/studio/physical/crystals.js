import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {showcase,fitIn} from '../src/discovery.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'
import {organicPlate} from './organic.js'
import {cluster} from './nuclei.js'
export const crystalCases=[0,1,2,3,4,5,6,7,45,78,79,82,115,147,148,149,150,158,159,160]
function bondnet(d,g,positions,spacing,r=.063){
 positions.forEach((p,i)=>{
  for(const q of positions.slice(i+1))if(abs(hypot(...p.map((x,j)=>x-q[j]))-spacing)<.032)stick(d,g,p,q,steel,r)
 })
}
export function lattice(d,g,type,size=3,drift=true){
 const {rig,rod,box,ball,vector}=d
 const grid=rig(0,0,0,1,0,g)
 grid.rotation.set(.314,-.459,.062)
 const points=[]
 if(type==='fullerene'){
   const phi=(1+sqrt(5))/2,vertices=[]
   for(let r=0;r<3;r++)for(let i of [-1,1])for(let j of [-1,1]){
     const p=[0,i,phi*j];vertices.push(p.slice(r).concat(p.slice(0,r)))
   }
   // Truncation at each end of the 30 edges gives 60 three-connected carbons.
   for(const p of vertices)for(const q of vertices){
     if(abs(hypot(...p.map((x,i)=>x-q[i]))-2)>.001)continue
     const center=between(p,q,1/3)
     bead(d,'C',center,grid,.168);points.push(center)
   }
   if(points.length!==60)throw Error('C60 构型')
   bondnet(d,grid,points,2/3,.059)
   return
 }
 if(type==='diamond'){
   // Complete the first two coordination shells instead of cutting through
   // a unit-cell corner and displaying apparently isolated atoms.
   points.push([0,0,0])
   const dirs=[[1,1,1],[-1,-1,1],[1,-1,-1],[-1,1,-1]]
   for(const a of dirs){
      points.push(a)
      for(const b of dirs)if(a!==b)points.push(a.map((x,j)=>x-b[j]))
   }
   for(const p of points)bead(d,'C',p,grid,.423)
   bondnet(d,grid,points,sqrt(3),.113)
   grid.rotation.set(.247,-.573,.221)
   return
 }
 if(type==='fcc'||type==='corners'||type==='faces'||type==='count'){
   const outer=type==='corners',faces=type==='faces'
   const half=1.785
   for(let i of [-1,1])for(let j of [-1,1])for(let k of [-1,1]){
     const p=[i*half,j*half,k*half]
     points.push(p)
     bead(d,'Cu',p,grid,.513)
     for(let u=0;u<3;u++)if(p[u]>0){
        const q=p.slice();q[u]=-half
        rod(p,q,.028,steel,grid)
     }
   }
   for(let u=0;u<3;u++)for(let s of [-1,1]){
      const p=[0,0,0];p[u]=s*half
      if(!outer){
        points.push(p)
        const node=bead(d,'Cu',p,grid,.513)
        if(faces)ball(.627,blue,...p,grid,d.ghost(.35))
      }
      if(outer)continue
      const b=box(2*half,2*half,.022,sky,...p,grid,d.ghost(.147));if(!u)b.rotation.y=PI/2;else if(u===1)b.rotation.x=PI/2
   }
   if(type==='count'){
      const v=vector([-half,-half-.527,half],[half,-half-.527,half],orange,grid,.047)
   }
   return
 }
 if(type==='graphite'||type==='graphene'){
   grid.rotation.x=-.89;grid.rotation.y=.12;grid.rotation.z=.11
   for(let j=0;j<(type==='graphite'?3:1);j++){
     const cells=[]
     for(let p=-1;p<=1;p++)for(let q=-1;q<=1;q++){
       if(abs(p+q)>1)continue
       for(let i=0;i<6;i++){
          const x=1.5*p+cos(i*PI/3)+j%2*.55,y=sqrt(3)*(q+p*.5)+sin(i*PI/3)
          if(!cells.some(([a,b])=>hypot(a-x,b-y)<.01)){
             const pt=[x,y,j*1.651];cells.push(pt)
             bead(d,'C',pt,grid,.257)
          }
       }
     }
     bondnet(d,grid,cells,1)
   }
   if(type==='graphene')grid.rotation.x=-.39
   return
 }
 if(type==='ice'){
   for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let k=0;k<2;k++){
     molecule(d,'carbon',grid,{xyz:[(i-.5)*3.552,(j-.5)*3.338,(k-.5)*3.972],rotation:[.257,(k-i)*.451,j*.573+.426]})
   }
   return
 }
 for(let j=0;j<size;j++)for(let v=0;v<size;v++)for(let u=0;u<size;u++){
   const liquid=type==='melt'
   const plus=(j+v+u)%2
   const p=[j,v,u].map((x,i)=>(x-(size-1)/2)*1.31+(liquid?.337*sin(j*3.868+u*1.842+v*.935+i*.716):0))
   const id=plus?'Na':'Cl'
   bead(d,id,p,grid,plus?.383:.554)
   if(liquid&&drift&&size===4&&u===size-1)vector(p,[p[0]+(plus?.775:-.775),p[1]+.283,p[2]+.356],plus?red:blue,grid,.032)
 }
}
function clusterShell(d,g,count,Z,focus=-1){
 const {piece,rig,hoop,ball,ghost}=d
 const core=rig(0,0,0,1,0,g)
 cluster(d,({8:16,11:23,12:24,17:35})[Z]||Z*2,Z,.152,core,.407)
 const r=.815
 for(let i=0;i<count.length;i++){
    const sector=rig(0,0,0,1,0,g),n=count[i],R=r+.612*i
    hoop(R,.022,focus===i?amber:[blue,mint,violet][i],0,0,0,true,sector)
    for(let j=0;j<n;j++){
       const u=PI*2*j/n+(i+1)*.597
       piece('electron',R*cos(u),R*sin(u),0,.113,0,sector)
    }
 }
 g.rotation.set(.193,-.169,0)
}
function compounds(d,k,base,i){
 const {ball,rod,hoop,rig,ghost,piece,vector,broken}=d
 const group=rig(0,0,0,1,0,base)
 const motif=(name,els)=>({title:name,legend:legend(els||[])})
 const salt=type=>{lattice(d,group,type,4,i!==1);return motif(type==='melt'?'熔融 · 离子可移动':'NaCl · 局部晶格',['Na','Cl'])}
 if(k===0&&i===0||k===7&&i===0){
   const a=molecule(d,'water',group,{highlight:k===7?[0,1]:[]})
   return motif('H₂O',['O','H'])
 }
 if(k===0&&i===1){bead(d,'He',[0,0,0],group,.748);return motif('单个原子',['He'])}
 if(k===0||k===5&&i===0||k===6&&i===1||k===160)return salt(k===160&&i>0?'melt':'salt')
 if(k===1){
    if(!i){for(let s of [-1,1])bead(d,'H',[.674*s,0,0],group,.331);return motif('2H · 数字在前',['H'])}
    if(i===1){molecule(d,'hydrogen',group);return motif('H₂ · 右下角',['H'])}
    clusterShell(d,group,[2,8],12);return motif('Mg²⁺ · 右上角')
 }
 if(k===2||k===82){
    const sizes=k===82?[[2,8,2],[2,8],[2,8]]:[[2,8,1],[2,6],[2,8,7]],a=sizes[i],Z=k===82?12:a.reduce((s,x)=>s+x,0)
    clusterShell(d,group,a,Z,a.length-1)
    return motif(k===82?['中性原子 · 12 个电子','失去 2 个电子','12 个质子 · 10 个电子'][i]:a.join('、')+'　·　电子层排布')
 }
 if(k===5){
   const s=i===1?'hydrogen':'hcl'
   if(i===1)molecule(d,s,group)
   else organicPlate(d,group,'hpolar')
   return motif(formula(s),i===1?['H']:['Cl','H'])
 }
 if(k===6||k===45){
    const style=(k===6?['ice','salt','diamond']:['diamond','graphite','fullerene'])[i]
    lattice(d,group,style)
    return motif(({diamond:'金刚石 · 四面体网络',graphite:'石墨 · 层状结构',fullerene:'C₆₀ · 笼状分子',ice:'干冰 · 分子排列示意'})[style],style==='ice'?['O','C']:['C'])
 }
 if(k===7){
   if(i===1){
     for(let j of [0,1]){
       const x=j*3.134-1.567,s=j?-1:1
       const p=[x,0,0]
       bead(d,'O',p,group)
       const hh=j?[[x+.681,.763,.091],[x+.518,-.899,-.172]]:[[x+.962,0,0],[x-.247,.929,.115]]
       for(const pt of hh){bead(d,'H',pt,group);stick(d,group,p,pt)}
     }
     broken([-.352,0,0],[1.158,0,0],blue,group,.299,.034)
     group.rotation.z=.277
   }else{
     for(let i of [-1,1])bead(d,'Ar',[.85*i,0,0],group,.657)
     broken([-.197,0,0],[.207,0,0],steel,group,.102,.016)
   }
   return motif(i===1?'O—H ··· O':'Ar ··· Ar',i===1?['O','H']:['Ar'])
 }
 if(k===78){
    const a=i!==1,b=i!==0
    if(a)molecule(d,'oxygen',group,{xyz:[b?-1.756:0,0,0]})
    if(b)molecule(d,'ozone',group,{xyz:[a?1.381:0,0,0]})
    return motif(['氧气 · O₂','臭氧 · O₃','两种微粒共存'][i],['O'])
 }
 if(k===79){
    if(i!==1){const u=rig(i===2?-1.906:0,0,0,.772,0,group);organicPlate(d,u,'calcite')}
    if(i)molecule(d,'carbon',group,{xyz:[i===2?1.962:0,0,0]})
    return motif(['碳酸钙 · 组成示意','二氧化碳','CaCO₃ 和 CO₂'][i],i===1?['C','O']:['Ca','C','O'])
 }
 if(k===115){
    for(let s of [-1,1])bead(d,'Na',[s*2.203,0,0],group,.471)
    if(i===0)bead(d,'O',[0,0,0],group)
    else{
     for(let s of [-1,1])bead(d,'O',[s*.677,0,0],group)
     stick(d,group,[-.677,0,0],[.677,0,0],steel)
     if(i===2)ball(.769,sky,0,0,0,group,ghost(.163)).scale.x=1.263
    }
    return motif(['Na₂O · 组成示意','Na₂O₂ · 组成示意','过氧根 O₂²⁻'][i],['O','Na'])
 }
 if(k===158||k===159){
   lattice(d,group,(k===158?['corners','faces','fcc']:['fcc','count','fcc'])[i])
   return motif((k===158?['8 个顶点','6 个面心','面心立方晶胞']:['晶胞 · 4 个原子','边长 a cm','单胞质量 · 4M/Nₐ'])[i])
 }
 throw Error('Unassigned lattice '+k)
}


function quantum(d,k,g,i){
 const {rod,vector,box,hoop,rig,ball,brick,ghost}=d
 const full=k===4||k===147
 const L=k===4?i:k===147?1:k===148?[0,1,1][i]:1
 const orbitals=[1,3,5][L],capacity=orbitals*2
 const n=full?k===147?[0,3,6][i]:capacity:k===148?[2,3,3][i]:[3,4,3][i]
 for(let j=0;j<orbitals;j++){
   const u=rig(1.776*(j-(orbitals-1)/2),.44,0,1,0,g)
   const ob=rig(0,0,0,1,0,u)
   ob.rotation.set(.317,.451,0)
   if(L===0)ball(.837,sky,0,0,0,u,ghost(.516))
   else if(L===1){
      if(j===1)ob.rotation.z=PI/2
      if(j===2)ob.rotation.x=1.279
      for(let q of [-1,1]){
        const l=ball(.353,q===1?blue:orange,0,q*.506,0,ob,ghost(.745))
        l.scale.y=.581
      }
   }else if(j===4){
     hoop(.463,.149,orange,0,0,0,false,ob,ghost(.779))
     for(let q of [-1,1])ball(.277,blue,0,q*.49,0,ob,ghost(.741)).scale.y=.497
   }else{
     if(j===0)ob.rotation.y=-.729
     if(j===1)ob.rotation.z=.893
     if(j===2)ob.rotation.x=1.285
     if(j===3)ob.rotation.y=.834
     for(let s=0;s<4;s++){
       const paired=rig(0,0,0,1,0,ob);paired.rotation.z=(s+.5)*PI/2
       ball(.241,s%2===0?orange:blue,0,.514,0,paired,ghost(.716)).scale.y=.456
     }
   }
   ball(.091,navy,0,0,.027,u)
   brick(1.322,1.052,.156,navy,0,-1.79,0,.064,u)
   brick(1.234,.958,.063,white,0,-1.79,.089,.038,u)
   if(n>j)vector([-.201,-2.146,.192],[-.201,-1.431,.192],blue,u,.048)
   if(n-orbitals>j)vector([.201,-1.431,.192],[.201,-2.146,.192],red,u,.048)
 }
 return {title:(k===4?['s 能级','p 能级','d 能级']:k===147?['3p · 轨道','每轨道先放 1 个','反向配对']:k===148?['2s²','2p³','氮 · 半充满']:['N · 2p³','O · 2p⁴','比较半充满结构'])[i]}
}
function radii(d,k){
 const {steps,piece,brick,rod,ball,ghost,fixed,plaque,rig}=d
 const rows=k===3?[[['Na',.781],['Mg',.657],['Al',.553]],[['F',.396],['Cl',.664],['Br',.805]],[['O²⁻',.821],['F⁻',.755],['Na⁺',.566]]]:[[['Na⁺',.765],['Mg²⁺',.536]],[['Na⁺',.765],['Mg²⁺',.536]],[['Na⁺',.765],['Mg²⁺',.536]]]
 const trays=[]
 for(const [j,row]of rows.entries()){
  const g=rig()
  for(let i=0;i<row.length;i++){
    const [s,r]=row[i],x=(i-(row.length-1)*.5)*(k===3?2.066:2.643)
    const color=elementColors[s.replace(/[^a-zA-Z]/g,'')]
    const core=ball(r,color,x,0,0,g,ghost(.398))
    ball(.209,red,x,0,0,g)
    if(k===149&&j>0){
     for(let u=0;u<10;u++){
       const a=u*PI/5
       ball(.058,blue,x+r*cos(a),r*sin(a),.006,g)
     }
    }
    brick(1.865,.492,.695,navy,x,-1.34,.12,.063,g)
    fixed(s,x,-1.341,.492,1.439,.431,'#f7ffff',g)
    if(k===149&&j===2)fixed('+'+(i?12:11),x,.024,.848,.523,.367,'#fff',g,'#ab3424')
  }
  trays.push(g)
 }
 piece('footplate',0,-1.701,0,[1.628,.862,.892])
 const title=plaque('',[0,1.783,0],hi)
 return steps(k===3?'同周期 电子层数相同，观察从左到右的变化。|同主族 比较电子层数增加后半径的变化。|等电子体 核外电子数相同，比较核电荷数。':'看半径 两个离子的电子数都为 10。|看电子 两个离子具有相同的电子层结构。|看核电荷 核电荷越大，对同样电子层的吸引越强。',n=>{
   trays.forEach((g,j)=>g.visible=j===n)
   title.set((k===3?['同周期 · 示意','同主族 · 示意','等电子体 · 示意']:['离子半径 · 示意','相同的电子数','核电荷数'])[n])
 },{indexed:k===3,view:[.147,.21,1],extent:[[0,2.381,0]]})
}
const script={
 0:'水 用一个独立的水分子观察氧与氢的结合。|氦气 稀有气体中的氦原子独立存在。|氯化钠 观察晶格内交替排列的两种离子。',
 1:'化学式前 改变化学式前的数字，看微粒个数。|右下角 找出一个分子内氢原子的数目。|右上角 符号与数字合起来表示离子所带的电荷。',
 2:'第一组 最外层有 1 个电子，共有几层电子？|第二组 两层电子时，最外层有几个电子？|第三组 对照周期表，按层数和价电子判断。',
 4:'s 轨道 一个轨道可容纳两个自旋相反的电子。|p 轨道 比较三个轨道的空间取向。|d 轨道 观察轨道数，再计算最多可容纳的电子数。',
 5:'氯化钠 注意正负离子之间的作用。|氢气 两个相同原子平等地共用一对电子。|氯化氢 共用电子对偏向电负性更大的原子。',
 6:'干冰 观察各自独立的二氧化碳分子。|食盐 在晶格内找到相邻的阴、阳离子。|金刚石 观察中心碳与周围的四个碳原子。',
 7:'分子内部 氧与氢在一个分子内以共价键相连。|分子之间 虚线示意分子之间的作用。|氩气 观察不成键原子之间的较弱吸引。',
 45:'金刚石 空间网状结构使金刚石具有较大硬度。|石墨 层与层之间作用较弱，可以相对滑动。|碳笼 旋转模型，观察五元环和六元环构成的球面。',
 78:'氧气 一个分子含两个氧原子。|臭氧 一个分子含三个氧原子。|放在一起 注意区分元素的种类和物质的种类。',
 79:'碳酸钙 数一数式中含有几种元素。|二氧化碳 找出与氧相连的另一种元素。|对照 氧化物只含两种元素，其中一种为氧。',
 82:'中性原子 正电荷数和负电荷数相等。|失电子 失去最外层两个电子，质子数保持不变。|求净电荷 按元电荷计算正负电荷的总和。',
 115:'氧化钠 先看常见氧化物中氧和钠的比例。|过氧化钠 观察加入第二个氧原子后的比例。|过氧根 两个氧的化合价之和为负二。',
 147:'看取向 p 轨道有相互垂直的三种取向。|填入电子 每个轨道先放入一个电子。|配对 每个轨道最多容纳几个电子？',
 148:'2s 电子 这一对自旋相反的电子占据同一轨道。|2p 电子 先分别填入三个同能量轨道。|数单电子 数一数只有一支箭头的轨道。',
 150:'氮 看 2p 电子在三个轨道里的分布。|氧 氧的一个轨道中出现成对电子。|稳定性 比较半充满状态与电子成对时的排斥。',
 158:'看顶点 一个顶点被八个相邻晶胞共用。|面心 一个面心被两个相邻晶胞共用。|均摊 分别算出顶点与面心的贡献，再求和。',
 159:'数原子 晶胞所含原子按均摊结果计数。|求体积 立方体的体积等于边长的三次方。|求质量 利用摩尔质量计算单胞质量，再除以体积。',
 160:'固态 阴阳离子在晶格中有相对固定的位置。|熔融 观察失去规则排列后的离子。|电场作用 阴阳离子在电场下的移动方向相反。'
}
export async function crystals(c,k){
 const d=await desk(c,'hardware atomworks')
 if(k===3||k===149)return radii(d,k)
 return showcase(d,script[k],(g,i)=>[4,147,148,150].includes(k)?quantum(d,k,g,i):compounds(d,k,g,i))
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {molecule,catalogForm} from '../physical/species.js'
import {linePlot} from '../physical/motion.js'
const purple='#6a3fbb'
export function chain(d,g,pts,colors=[amber,blue,red,lime],r=.173,width=1.0){
  const a=d.rig(0,0,0,width,0,g)
  pts.forEach((p,j)=>{
   if(j)d.rod(pts[j-1],p,r*.319,steel,a)
   d.ball(r,colors[j%colors.length],...p,a)
  })
  return a
}
function rosary(d,g,n,s=.51){
 const o=d.rig(0,0,0,s,0,g)
 for(let j=0;j<n;j++){
  const x=.315*j
  if(j>0)d.rod([x-.315,0,0],[x,0,0],.044,tan,o)
  d.ball(.132,amber,x,0,0,o)
 }
 return o
}
function unit(d,g,x,y,r,col,sides=6,start=0){
 return d.poly(range(sides,n=>[r*cos(2*PI*n/sides+start),r*sin(2*PI*n/sides+start)]),.23,col,x,y,0,g)
}
export function nucleotide(d,g,type='RNA',letter='A',phosphates=1){
 const a=d.rig(0,0,0,1,0,g)
 const ribose=type==='RNA',purine=letter==='A'||letter==='G'
 unit(d,a,-.241,0,.502,ribose?mint:blue,5,PI*.5)
 if(purine)unit(d,a,.664,.011,.347,violet,5,-PI/2)
 const x=purine?1.287:.978
 unit(d,a,x,.011,.429,purine?violet:orange,6,PI/6)
 d.fixed(letter,x,.011,.138,.576,.533,'#fff',a)
 d.rod([.084,.028,0],[x,.016,0],.064,steel,a)
 d.rod([-.519,.072,0],[-1.071,.093,0],.055,steel,a)
 for(let j=0;j<phosphates;j++){
  const t=-1.123-.684*j
  if(j)d.rod([t,.081,0],[t+.686,.081,0],.046,steel,a)
  d.ball(.271,amber,t,.081,0,a)
  d.fixed('P',t,.081,.282,.351,.416,'#623413',a)
 }
 return a
}
export async function metabolism(c,k){
 const d=await desk(c,'botany histology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const view=(script,draw,opts)=>showcase(d,script,draw,opts)
 if(k===3)return view('单体 一个葡萄糖分子的球棍模型。|两种单体 蔗糖水解后得到葡萄糖与果糖。|重复单元 淀粉中有许多葡萄糖残基。',(g,i)=>{
   if(!i)catalogForm(d,g,'glucose')
   else if(i===1){
     rod([-1,0,0],[1,0,0],.113,steel,g)
     for(let s of [-1,1]){
       unit(d,g,1.156*s,0,.819,s<0?blue:orange,s<0?6:5)
       flag(d,g,s===-1?'葡萄糖':'果糖',1.156*s,-1.248,0,1.693)
     }
     flag(d,g,'氧桥',0,.525,0,.979)
   }else{
     for(let n=0;n<20;n++){
       const p=n*PI/3
       unit(d,g,(n-9.5)*.272,.821*cos(p),.294,0xf3a12a).position.z=.821*sin(p)
       if(n)rod([(n-10.5)*.272,.821*cos(p-PI/3),.821*sin(p-PI/3)],[(n-9.5)*.272,.821*cos(p),.821*sin(p)],.047,navy,g)
     }
   }
   return {title:['葡萄糖 · C₆H₁₂O₆','蔗糖 · 两个单元示意','直链淀粉 · 螺旋片段'][i]}
 })
 if(k===4)return view('储存能量 一分子甘油连接三条脂肪酸链。|形成膜 磷脂的头与尾对水的亲和性不同。|信号分子 许多类固醇信号分子具有四个相连的环。',(g,i)=>{
   if(i===0){
    const id=rig(0,0,0,1,-.031,g)
    brick(.558,3.03,.597,mint,-1.986,0,0,.167,id)
    for(let t=-1;t<=1;t++){
     const p=rig(-1.669,t*1.024,0,1,0,id)
     const pts=range(12,j=>[.369*j,.086*(j%2?.95:-1)+.057*sin(t*3+j*.47),.083*sin(j*2.97)])
     chain(d,p,pts,[tan,amber])
     ball(.233,orange,-.108,0,0,p)
    }
    flag(d,g,'甘油',-1.982,-1.926,.061,1.337);flag(d,g,'三条脂肪酸链',.756,-1.926,.061,2.521,warm)
   }
   if(i===1){
    for(let t=-3;t<=3;t++)piece('lipid',t*.267,0,0,.997,.112*t,g)
    flag(d,g,'亲水头部',0,.706,0,1.234,hi,'#ffffff',.222)
    flag(d,g,'疏水尾部',0,-.166,0,1.234,warm,'#ffffff',.222)
   }
   if(i===2){
    const rows=[[-1.547,-.348],[-.156,-.348],[.54,.857],[1.788,.857]]
    for(let [j,[x,y]]of rows.entries()){
      const n=j===3?5:6,col=j===3?orange:mint
      const v=range(n,l=>[x+(n===6?.803:.683)*cos(l*2*PI/n+(n===6?PI/6:0)),y+(n===6?.803:.683)*sin(l*2*PI/n+(n===6?PI/6:0)),0])
      wire([...v,v[0]],.08,col,g);for(const p of v)ball(.131,col,...p,g)
    }
   }
   return {title:['甘油三酯 · 结构示意','磷脂分子 · 局部排列','甾体母核 · 三个六元环与一个五元环'][i]}
 },{pitch:.163,yaw:.117})
 if(k===5||k===136||k===135)return proteins(d,k)
 if(k===8)return view('催化剂 形状互补是特异性的一个条件。|直接供能 ATP 水解可为细胞做功提供能量。|储存糖 糖原由葡萄糖残基连接成分支结构。',(g,i)=>{
   if(!i){piece('folded',0,0,0,1,0,g);piece('substrate',0,1.21,0,1,0,g)}
   if(i===1)nucleotide(d,g,'RNA','A',3)
   if(i===2){
    rosary(d,g,17,.963)
    for(let l of [3,7,11,14]){
     const s=l===3||l===11?1:-1
     let b=rosary(d,g,6,.923);b.position.x=l*.307;b.rotation.z=.911*s
    }
   }
   return {title:['酶与底物 · 示意','腺苷三磷酸 · ATP','糖原 · 分支片段'][i]}
 },{pitch:.192})
 if(k===133)return view('干种子 观察吸水前储藏组织的状态。|吸水 增多的自由水可参与物质运输。|结合水 有的水与蛋白质等结构结合得很紧。',(g,i)=>{
  if(!i)piece('dormant',0,0,0,1,.44,g)
  else{
   const h=rig(0,0,0,1,.214,g)
   chain(d,h,range(14,j=>[1.03*sin(2.411*j),.894*cos(2.411*j),.513*sin(j*.576)]))
   for(let j=0;j<10;j++){
    const t=j*PI/5,x=(i===1?2.047:1.336)*cos(t),y=(i===1?1.59:1.212)*sin(t)
    const o=molecule(d,'water',g,{size:.225,xyz:[x,y,.043],selectable:false}).g
    o.rotation.z=t
    if(i===1)vector([x,y,.141],[x+.442*sin(t),y-.438*cos(t),.138],blue,g,.018)
    else broken([x,y,.065],[x*.614,y*.615,.032],sky,g,.11,.015)
   }
  }
  return {title:['种子 · 休眠状态','自由水 · 可移动','结合水 · 与细胞成分结合'][i]}
 })
 if(k===134){
  return view('叶绿素 围绕中心离子观察四个氮原子。|血红素 在相似的环状结构中找中心离子。|对照 对照两种大环的中心元素。',(g,i)=>{
   for(let t=0;t<2;t++){
    if(i!==2&&i!==t)continue
    const a=rig(i<2?0:t*3.483-1.741,0,0,.896,0,g),color=t===0?mint:0xc74828
    for(let j=0;j<4;j++){
     const v=rig(0,0,0,1,0,a);v.rotation.z=j*PI/2
     wire([[0,.804,0],[.393,.985,0],[.305,1.444,0],[-.303,1.444,0],[-.393,.985,0],[0,.804,0]],.056,steel,v)
     wire([[.393,.985,0],[.788,.795,0],[.985,.393,0]],.055,steel,v)
     ball(.163,blue,0,.804,0,v);rod([0,.286,0],[0,.804,0],.034,color,v)
    }
    ball(.441,color,0,0,0,a);fixed(t===0?'Mg':'Fe',0,0,.461,.672,.375,'#fff',a)
    flag(d,a,t===0?'叶绿素':'血红素',0,-1.941,0,1.8)
   }
   return {title:'大环中心 · 简化模型',legend:[['氮',blue]]}
  },{pitch:.168})
 }
 if(k===137)return view('DNA 腺嘌呤、脱氧核糖与磷酸组成。|RNA 腺嘌呤、核糖与磷酸组成。|比较 碱基相同，再比较五碳糖。',(g,i)=>{
   for(let t=0;t<2;t++){
    if(i<2&&i!==t)continue
    const y=i<2?0:.879*(1-2*t)
    const a=nucleotide(d,g,t?'RNA':'DNA')
    a.position.y=y
    flag(d,g,t?'核糖':'脱氧核糖',-2.437,y,.081,1.531,t?wet:hi)
   }
   return {title:'腺嘌呤核苷酸 · 组成',legend:[['磷酸',amber],['腺嘌呤',violet]]}
 })
 return metabolismLab(d,k)
}

function proteins(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===136)return showcase(d,'短链 数一数首尾之间有几个连接。|三条链 每多形成一条独立直链，连接数就少一个。|算总数 将三条链各自的连接数相加。',(g,i)=>{
    if(!i){
      rosary(d,g,5,1.75).position.x=-1.102
      for(let t=0;t<4;t++)vector([-.826+t*.551,.628,0],[-.826+t*.551,.107,0],orange,g,.024)
      flag(d,g,'5 − 1 = 4',0,-.642,0,1.772)
    }else{
     for(let t=0;t<3;t++){
      const v=1.013-t*1.013
      if(i===1){
       rosary(d,g,5+t*2,1.247).position.set(-1.927,v,0)
       flag(d,g,`${5+t*2} − 1`,2.095,v,0,1.03)
      }else{
       for(let j=0;j<4;j++)rod([j*1.041-2.065,v,0],[j*1.041-1.023,v,0],.047,steel,g)
       for(let j=0;j<40;j++)ball(.05,[mint,amber,blue][t],(j-19.5)*.106,v,0,g)
      }
     }
     if(i===2)flag(d,g,'120 − 3 = 117',0,-1.701,0,2.796)
    }
    return {title:['五个氨基酸 · 直链示例','每条链分别计数','三条直链 · 以等长为例'][i]}
 })
 const fold=(g,mode)=>{
  let q=[0,0,0]
  const pts=range(26,j=>{
    const t=.79*j
    return mode===0?[.189*j,.225*sin(t),.246*cos(t)]:mode===1?[.69*sin(t),.89*cos(t),j*.126]:[sin(t)*(.4+.96*cos(t*.173)),.36*cos(t)+.34*sin(t*.271),.3*cos(j*.33)+j*.086]
  })
  chain(d,g,pts,[orange,blue,mint,pink,violet],.128)
  tube(pts,.094,steel,g);g.rotation.y=mode?1.12:.136
 }
 if(k===5)return showcase(d,'基本单位 观察甘氨酸的氨基和羧基。|连接 黄色光圈标出相邻残基之间的肽键区域。|形状 比较序列相同、折叠不同的链。',(g,i)=>{
    if(i===2)for(const s of [-1,1])fold(rig(s*1.77,0,0,1,0,g),s<0?1:2)
    else catalogForm(d,g,i?'glycyl':'glycine',{highlight:i?[2,3,4]:[0,2,3,4]})
    return {title:['甘氨酸 · 氨基酸示例','甘氨酰甘氨酸 · —CO—NH—','空间结构影响功能'][i]}
 })
 return showcase(d,'观察 比较参照样与样品的显色记录。|结构 紫色反应与多个肽键的存在有关。|证据 仅凭呈紫色不能确定是哪一种蛋白质。',(g,i)=>{
   if(i===1){catalogForm(d,g,'glycyl',{highlight:[2,3,4]});return {title:'放大观察 · 一个肽键的构成'}}
   for(let t=0;t<2;t++){
    const x=t===0?-1.145:1.145
    vial(x,-1.48,0,.586,2.963,.59,t===1?violet:blue,g,10)
    flag(d,g,t===0?'参照样':'食物样品',x,-1.931,0,1.72)
   }
   if(i===2){const a=rig(.311,2,0,.577,0,g);fold(a,1)}
   return {title:i===2?'与蛋白质相关的证据':'双缩脲反应 · 记录对比'}
 },{pitch:.169,yaw:.112})
}
function metabolismLab(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===143||k===144){
   const E=k===143
   const xy=linePlot(d,0,0,0,6.09,3.694),{g,X,Y,sheet}=xy
   sheet(E?[]:[[.124,'低温'],[.487,'中间'],[.859,'高温']],E?[]:[[0,'0'],[.273,'30'],[.545,'60'],[.818,'90']],E?'进程':'温度',E?'能量':'活性')
   const curves=E?[.88,.513]:[.568,.463]
   function v(t,j){
    if(E)return .31-.152*t+curves[j]*.826*sin(PI*t)**2
    const poly=(a,b,y,z)=>{const x=clamp((t-a)/(b-a));return (y+(z-y)*(.5-.5*cos(x*PI)))/110}
    const m=curves[j]
    return t<.487?(!j?poly(.124,.487,30,90):t<m?poly(.124,m,30,92):poly(m,.487,92,90)):!j?(t<m?poly(.487,m,90,94):poly(m,.859,94,60)):poly(.487,.859,90,60)
   }
   const lines=range(2,j=>{
     const a=rig(0,0,0,1,0,g)
     const p=range(71,l=>{let t=E?l/70:.124+.735*l/70;return [X(t),Y(v(t,j)),.048]})
     tube(p,.033,j?mint:blue,a,{},76)
     if(E)flag(d,a,j?'甲':'乙',X(.501),Y(v(.502,j))+.196,.109,.403,j?wet:hi,'#fcffff',.317)
     else ball(.081,j?mint:blue,X(curves[j]),Y(v(curves[j],j)),.097,a)
     return a
   })
   if(!E)for(let [x,v] of [[.124,30],[.487,90],[.859,60]])ball(.092,orange,X(x),Y(v/110),.113,g)
   const barrier=vector([X(.5),Y(.27),.103],[X(.5),Y(.802),.103],orange,g,.024)
   return steps(E?'两条路径 两条曲线起点和终点均相同。|途径甲 从起点测量到较低峰值的高度差。|途径乙 比较峰高，哪条途径活化能较低？':'观测值 三个橙色点来自实际记录。|拟合一条曲线 最高点也可能在中间点右侧。|另一种可能 通过相同点的曲线可以有不同峰值。',i=>{
    lines.forEach((a,j)=>a.visible=E?i===0||i===2-j:i===j+1)
    barrier.visible=!!(E&&i)
    if(barrier.visible)barrier.set([X(.44),Y(.31),.138],[X(.44),Y(v(.44,2-i)),.138])
   },{view:[.031,.112,1]})
 }
 if(k===145)return showcase(d,'水解 ATP 消耗，形成 ADP 等产物。|合成 ADP 与磷酸在能量输入下形成 ATP。|平衡 合成和水解都在进行，含量可保持相对稳定。',(g,i)=>{
   for(let s of [-1,1]){
    const a=nucleotide(d,g,'RNA','A',s===1?3:2)
    a.position.y=1.21*s
    flag(d,g,s===1?'ATP':'ADP',2.472,1.229*s,0,1.217)
   }
   if(i!==1)vector([-.761,.702,0],[-.761,-.701,0],orange,g,.058)
   if(i!==0)vector([.353,-.701,0],[.353,.702,0],mint,g,.058)
   return {title:['消耗 ATP','补充 ATP','ATP 与 ADP 持续转化'][i]}
 })
 if(k===146||k===147){
   const ox=k===146
   return showcase(d,ox?'反应物 一个葡萄糖分子彻底氧化需要六个氧分子。|气体计量 氧气和二氧化碳的化学计量数相等。|放大两倍 消耗 12 mol 氧气时，比较二氧化碳的量。':'起点 从葡萄糖的六个碳原子开始。|分配 两个乳酸分子各含三个碳。|碳守恒 六个碳全部保留在两个乳酸分子中。',(g,i)=>{
     if(!i){catalogForm(d,g,'glucose');return {title:ox?'C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O':'葡萄糖 · 六个碳原子'}}
     if(ox){
      for(let s of [-1,1]){
       const n=i===1?6:12
       for(let q=0;q<n;q++){
         const o=molecule(d,s===-1?'oxygen':'carbon',g,{size:.215,selectable:false,xyz:[1.806*s+(q%3-1)*.852,.829-.548*floor(q/3),0]}).g
         o.rotation.x=.314
       }
       flag(d,g,`${n} mol ${s===-1?'O₂':'CO₂'}`,1.801*s,-1.357,0,1.965)
      }
      vector([-.408,0,0],[.416,0,0],mint,g,.04)
     }else for(let s of [-1,1])catalogForm(d,g,'lactic',{at:[s*1.58,0,0],width:2.867,height:2.542,highlight:i===2?[0,1,3]:[]})
     return {title:ox?'气体计量关系 · 一组代表 1 mol':'2 × C₃H₆O₃ · 两个乳酸分子'}
   })
 }
 if(k===65)return showcase(d,'晶体 观察规则的晶面。|增大 晶体体积变大也可能来自表面物质增加。|幼苗 观察种子的发育和结构变化。',(g,i)=>{
   if(i===2)piece('sprouted',0,0,0,1,0,g)
   else{
    for(let j=0;j<(i?9:1);j++){
     const a=j*2.417
     const ob=mesh(new T.OctahedronGeometry(1),j%2?0x55b6c9:0x348cd2,.571*cos(a),-.092+.221*cos(j),.697*sin(a),g,{flatShading:true})
     ob.scale.set(.613,.948+.372*sin(j),.584);ob.rotation.set(.451*cos(a),a,.476*sin(a))
    }
   }
   return {title:['晶体 · 初始状态','晶体 · 增长示意','幼苗 · 生长发育'][i]}
 },{pitch:.177})
 return showcase(d,'原料奶 选择比较的基准。|酸奶 比较乳糖、乳酸含量的变化方向。|酸味 哪种成分增加更直接影响酸味？',(g,i)=>{
  for(let t=0;t<2;t++){
   const x=t===0?-1.337:1.337,y=t>0&&i?.739:t===0&&i?.419:t>0?.169:.868
   const hue=t>0?orange:mint
   disk(.827,.157,steel,x,0,0,g);disk(.712,2.524*y,hue,x,y*1.262,0,g)
   hoop(.712,.022,white,x,2.524*y,0,false,g)
   flag(d,g,t>0?'乳酸':'乳糖',x,-.619,0,1.688)
   if(i)flag(d,g,t>0?'增多 ↑':'减少 ↓',x,2.524*y+.317,0,1.253,t>0?warm:wet)
   if(i===2&&t>0)hoop(.914,.049,amber,x,.126,0,false,g)
  }
  return {title:(i?'酸奶':'原料奶')+' · 仅示意变化方向'}
 },{pitch:.277,yaw:.113})
}

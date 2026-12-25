import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {flatPart} from './slide.js'
import {chain} from './metabolism.js'
export function coilChain(d,g,{n=18,key=-1,band=-1,double=true,twist=1,colors=[blue,mint],s=1,x=0,y=0,z=0}={}){
 const a=d.rig(x,y,z,s,0,g)
 const p=(t,w)=>[.257*(t-(n-1)*.5),w*.612*cos(.459*t*twist),w*.612*sin(.459*t*twist)]
 for(let i=0;i<(double?2:1);i++){
   const sign=i===0?1:-1
   d.tube(range(n,j=>p(j,sign)),.063,colors[i],a)
   for(let j=0;j<n;j++){
    const col=key===j||band>0&&abs(band-j)<2.5?orange:[0xad5bd2,0x65ac35,0xea8d3a,0xf9b838][j%4^i]
    d.ball(.09,colors[i],...p(j,sign),a)
    d.rod(p(j,sign*.915),p(j,.101*sign),.068,col,a)
   }
 }
 return a
}
export function chromatid(d,g,x,y,r,tint,double=true){
 const b=d.rig(x,y,0,r,0,g)
 for(const s of double?[-1,1]:[1]){
  const path=[[-.446,.996,0],[-.264,.412,.014],[0,.096,0],[.302,-.591,.036],[.511,-1.31,.1]].map(([x,y,z])=>[x*s*(double?1:.31),y,z])
  d.tube(path,.178,tint,b)
  for(const i of [0,4])d.ball(.181,tint,...path[i],b)
 }
 d.ball(.247,0xf2bc51,0,.086,.044,b)
 return b
}
function ribosome(d,g,x=0,y=0){
 const a=d.rig(x,y,0,1,0,g)
 flatPart(d,'ribosome',a,0,0,0,1,0,.934)
 coilChain(d,a,{double:false,twist:0,n:12,y:-.891,z:.353,colors:[mint],s:.872})
 chain(d,a,range(9,i=>[i*.216,.59+.381*sin(i*.784)+i*.089,.196*cos(i*.872)]),[amber,orange,violet,lime],.134)
 return a
}
export async function genome(c,k){
 if([28,168,169,170,171,172].includes(k))return countDNA(c,k)
 const d=await desk(c,'organelle organs sensory')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const show=(script,draw,opts)=>showcase(d,script,draw,opts)
 if(k===26)return show('染色体 分裂时出现高度凝缩的结构。|DNA 双螺旋由两条互补的链组成。|基因 橙色标出一个有遗传效应的片段。',(g,i)=>{
  if(!i)chromatid(d,g,0,0,1.333,violet)
  else coilChain(d,g,{band:i===2?8:-1})
  if(i===2){
   for(let s of [-1,1])vector([s*.534-.137,1.301,.051],[s*.534-.137,.696,.172],orange,g,.027)
   flag(d,g,'有遗传效应的片段',-.12,-1.182,.039,3.032)
  }
  return {title:['复制后的染色体','DNA 双螺旋','DNA 的局部 · 示意'][i]}
 },{pitch:.144,yaw:.253})
 if(k===29||k===213)return show(k===29?'复制 一份 DNA 的信息传到新的 DNA。|转录 一条链的信息传递给 RNA。|翻译 观察核糖体与新生多肽的位置。':'有基因 能确认信息存在。|表达 观察是否有进一步的表达证据。|功能 仅靠基因存在不能判断蛋白质功能正常。',(g,i)=>{
   if(i===0&&k===213)coilChain(d,g,{band:9})
   else if(i===2)ribosome(d,g)
   else{
     coilChain(d,g,{n:13,y:1.319,s:.769})
     for(let s of i===0?[-1,1]:[0]){
      coilChain(d,g,{s:.679,x:s*1.504,y:-.876,n:14,twist:i===0?1:.337,double:!i})
      vector([s*.461,.649,0],[s*1.243,-.301,0],orange,g,.031)
     }
   }
   return {title:(k===213?['遗传信息','转录产物','蛋白质与功能证据']:['DNA → DNA','DNA → RNA','信息与蛋白质合成'])[i]}
 },{pitch:.133})
 if(k===30)return show('模板 观察单链上相邻的三联单位。|转运 转运 RNA 对应一端可连接氨基酸。|构成核糖体 核糖体 RNA 与蛋白质共同构成核糖体。',(g,i)=>{
   if(i===0){
    const a=coilChain(d,g,{twist:.075,double:false,y:-.478,n:18})
    for(let j=0;j<6;j++){
      const x=(j-2.5)*.771
      wire([[x-.289,-.397,0],[x-.289,-.626,0],[x+.289,-.626,0],[x+.289,-.397,0]],.016,mint,g)
    }
   }else if(i===1){
    const p=[[-.148,1.388],[-.151,.739],[-.614,.444],[-1.046,.67],[-1.221,.261],[-.832,.032],[-.597,.123],[-.196,-.219],[-.242,-.73],[0,-.959],[.242,-.73],[.196,-.219],[.551,.117],[.928,.037],[1.201,.362],[1.006,.643],[.614,.431],[.149,.744],[.165,1.378]]
    tube(p.map(a=>[...a,.016]),.071,mint,g)
    ball(.234,orange,0,1.524,.041,g)
    for(let j=-1;j<=1;j++)rod([j*.139,-.832,.031],[j*.169,-1.189,.044],.057,blue,g)
    flag(d,g,'反密码子',0,-1.521,0,1.896)
   }else flatPart(d,'ribosome',g,0,0,0,1,.192,1.063)
   return {title:['mRNA · 三联单位','tRNA · 结构示意','rRNA · 核糖体成分'][i]}
 })
 if(k===31)return show('局部改变 看同一位置的一对碱基。|重新组合 比较已有片段的组合方式。|数目变化 先比较同一种染色体的数量。',(g,i)=>{
   if(i===0){
    for(let s of [-1,1])coilChain(d,g,{n:14,y:s*.987,twist:0,key:s===-1?6:-1})
    for(let s of [-1,1])hoop(.371,.033,orange,-.129,.941*s,.169,true,g).scale.y=1.863
   }else if(i===1){
    for(let t=-1;t<=1;t+=2)for(let j=0;j<2;j++)for(let n=0;n<2;n++){
      const c=(j^(t===-1&&n===1))?blue:orange
      brick(.96,.647,.216,c,(j-.5)*2.992+n*.998-.477,t*.774,0,.141,g)
     }
    vector([0,.329,0],[0,-.341,0],navy,g,.038)
   }else{
    chromatid(d,g,-2.364,0,.647,blue)
    chromatid(d,g,-1.464,0,.647,orange)
    vector([-.833,0,0],[-.16,0,0],navy,g,.027)
    for(let j=0;j<3;j++)chromatid(d,g,.437+.86*j,0,.624,[blue,orange,blue][j])
   }
   return {title:['碱基对替换 · 位置示意','同源染色体间的片段组合','一类染色体数目增加'][i]}
 },{pitch:.146})
 if(k===155)return show('相同信息 比较肌细胞与神经元的核遗传信息。|不同表达 选择表达的基因存在差异。|不同形态 多种蛋白质组合与细胞功能有关。',(g,i)=>{
   for(let s of [-1,1]){
    if(!i)coilChain(d,g,{n:10,s:.938,x:1.632*s})
    if(i===1)for(let j=0;j<5;j++)brick(.448,.712,.258,[blue,amber,lime,orange,violet][j],1.631*s+(j-2)*.508,0,.056,.129,g,{transparent:true,opacity:s>0&&j>1||s<0&&j<=1?1:.239})
    if(i===2){
     if(s===1)piece('neuron',1.642,0,0,1,.224,g)
     else for(let j=-1;j<=1;j++)piece('redFibre',-1.741+j*.623,0,0,.866,.159,g)
    }
    flag(d,g,s===1?'神经元':'肌细胞',s*1.698,-1.629,0,1.849)
   }
   return {title:['核基因组成相近','不同部分参与表达 · 示意','不同功能的细胞'][i]}
 })
 if(k===167)return show('复制一次 追踪最初的两条橙色母链。|复制两次 含原始链的分子数不再随总数增加。|复制三次 八个双链分子中有几个含原始母链？',(g,i)=>{
   const n=2**(i+1)
   for(let j=0;j<n;j++){
    const count=n===8?4:n===4?2:1
    const x=2.656*((j%2)-.5),y=1.195*((count-1)*.5-floor(j/2))
    coilChain(d,g,{n:11,x,y,s:.781,twist:1,colors:j<2?(j===0?[orange,blue]:[mint,orange]):[blue,mint]})
   }
   return {title:['2 个分子','4 个分子','8 个分子'][i],legend:[['最初的母链',orange]]}
 })
 return show('核来源 题设中甲提供细胞核。|细胞质 观察细胞核外的线粒体所在位置。|遗传物质 区分核 DNA 和线粒体 DNA 的来源。',(g,i)=>{
   oval(d,g,0,0,0,2.151,1.579,.664,sky,ghost(.305))
   ball(.751,violet,-.411,.152,.182,g)
   for(let j=0;j<6;j++){
    const t=j*PI/3
    flatPart(d,'mitoFold',g,1.542*cos(t),1.063*sin(t),.326,.268,t+1.416,.194)
   }
   const x=i===0?-.411:1.552
   hoop(i===0?.823:.587,.041,amber,x,i===0?.156:0,.924,true,g)
   return {title:['细胞核','细胞质中的线粒体','两类 DNA · 不同来源'][i],legend:[['甲',violet],['乙',sky]]}
 },{pitch:.146})
}

async function countDNA(c,k){
 const d=await desk(c)
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===28||k===168){
  const count=k===168,s=count?'两类配对 共 100 对，40 对为 G 与 C，其余为 A 与 T。|分别数 每一对 A 与 T 有两个氢键，G 与 C 有三个。|合计 两类碱基对的氢键数相加。':'看配对 A 和 T 一一对应，所占比例相同。|剩余部分 G 和 C 平分剩下的百分之四十。|两类配对 每个碱基对中各有一个嘌呤和一个嘧啶。'
  return showcase(d,s,(g,i)=>{
    const labels=['A','T','G','C'],cols=[mint,blue,orange,violet]
    for(let j=0;j<10;j++){
     const x=(j-4.5)*.611,n=j<6?0:2
     for(let m=0;m<2;m++){
      const id=n+m,y=m?-.739:.739,clr=count?cols[id]:i===0?n?alloy:cols[id]:i===1?!n?alloy:cols[id]:m?alloy:cols[id]
      brick(.528,.652,.224,clr,x,y,0,.068,g)
      fixed(labels[id],x,y,.142,.412,.422,'#fff',g)
      if(j)rod([x-.486,y,0],[x-.231,y,0],.047,steel,g)
     }
     const N=n?3:2
     for(let q=0;q<N;q++){
       const a=x+(q-(N-1)/2)*.115
       broken([a,-.429,0],[a,.44,0],0x7192ae,g,.227,.016)
     }
    }
    flag(d,g,count?['60 对 A–T','60 × 2','120 + 120 = 240'][i]:['A = T = 30%','G = C = 20%','A + G = 50%'][i],count&&i<2?-1.207:0,-1.627,0,3.021)
    if(count&&i<2)flag(d,g,i?'40 × 3':'40 对 G–C',1.891,-1.627,0,2.131,warm)
    return {title:count?'每列代表 10 个碱基对':'20 个碱基 · 配对比例示意'}
  },{pitch:.11})
 }
 if(k===169||k===170)return showcase(d,k===169?'三个一组 303 个核苷酸每三个分成一组。|终止信号 最后一组是终止信号。|氨基酸数 第一组参与编码，终止密码子不计入。':'两个密码子 观察两组符号中不同的位置。|相同含义 题目给定两者编码同一种氨基酸。|比较产物 观察肽链相应位置是否改变。',(g,i)=>{
   if(k===169){
    for(let j=0;j<=100;j++){
     const x=(j%17-8)*.346,y=1.179-floor(j/17)*.483
     if(i===2&&j!==100)ball(.126,mint,x,y,0,g)
     else if(i!==2)for(let m=-1;m<=1;m++)brick(.081,.263,.162,i&&j===100?red:[blue,mint,sky][m+1],x+.093*m,y,0,.02,g)
    }
    flag(d,g,['303 ÷ 3','101 组，含一个终止密码子','101 − 1 = 100'][i],0,-1.896,0,4.089)
   }else{
    for(let s of [-1,1]){
     const x=s*1.473
     if(i!==2)for(let j=-1;j<=1;j++)brick(.467,.631,.261,j===1&&s===1?violet:[blue,mint,orange][j+1],x+.559*j,.725,0,.079,g)
     if(i===1){vector([x,.257,0],[x,-.377,0],steel,g,.037);ball(.371,lime,x,-.844,0,g)}
     if(i===2)chain(d,g,range(5,j=>[x+(j-2)*.457,.219*sin(j*1.54),.227*sin(j*2.44)]),[amber,mint,lime,sky,pink])
     flag(d,g,s===-1?'甲':'乙',x,i===1?-1.627:-.763,0,1.013)
    }
    }
    return {title:k===169?['每三格为一组','红色为终止信号','每球代表一个氨基酸'][i]:['三联单位 · 符号示意','相同的氨基酸','肽链 · 相应位置不变'][i]}
  },{pitch:.155})
 if(k===171)return showcase(d,'序列相同 两组排列顺序相同。|标记不同 示意两种不同的甲基化状态。|表达差异 表达量可以不同，但碱基顺序没有改变。',(g,i)=>{
   for(let j=0;j<2;j++){
    const y=1.093-2.182*j
    coilChain(d,g,{twist:0,y,n:13,s:.843})
    if(i)range(j?2:6,n=>ball(.116,orange,(n-3)*.436,y+.616,0,g))
    if(i===2)for(let m=0;m<(j?6:2);m++)brick(1.061,.111,.097,mint,2.479,y+.147*m,0,.026,g)
    flag(d,g,j?'乙':'甲',-2.273,y,0,.812)
   }
   return {title:'甲基化标记与表达量 · 示意',legend:[['标记',orange],['表达量',mint]]}
 })
 return showcase(d,'原顺序 找到 C、D、E 相邻的区段。|局部变化 中间三个片段的顺序发生翻转。|核对 每个片段仍然只有一份。',(g,i)=>{
   for(let j=0;j<=(i?1:0);j++){
    const y=i?.817-1.637*j:0
    for(let n=0;n<7;n++){
     const id=j&&n>=2&&n<=4?6-n:n,x=(n-3)*.796
     brick(.761,.968,.332,[mint,blue,amber,orange,red,violet,steel][id],x,y,0,.088,g)
     fixed('ABCDEFG'[id],x,y,.186,.682,.621,'#fff',g)
    }
   }
   if(i<2)wire([[-1.183,-.587,0],[-1.183,.546,0],[1.183,.546,0],[1.183,-.587,0]].map(([x,y,z])=>[x,y+(i?.811:0),.222]),.021,navy,g)
   return {title:['原片段顺序','对比改变前后','核对片段数量和次序'][i]}
 },{pitch:.156,yaw:.069})
}

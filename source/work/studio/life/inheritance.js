import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {chromatid} from './genome.js'
import {flatPart} from './slide.js'
const ink='#18405e'
function pairing(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const modes={
  122:['亲本 一对等位基因有两个来源。|找矮茎 显性亲本产生矮茎子代要满足哪些条件？|反推 两边各能提供一个 d。','Dd','Dd','dd','高茎自交 · Dd 假设'],
  161:['测交 杂合高茎与隐性纯合子杂交。|高茎 计算两类性状各自的预期比例。|观察值 49∶51 与哪种比例最接近？','Dd','dd','Dd','高茎与矮茎 · 测交'],
  162:['全部组合 统计 Aa 自交后所有等可能组合。|只看显性 排除 aa，注意分母的变化。|显性中的杂合子 三个显性组合中有两个 Aa。','Aa','Aa','Aa','仅从显性子代中抽取'],
  163:['独立分配 两个亲本各能产生四种等可能的配子。|先看 bb 筛出两侧都给出 b 的组合。|再看 A 从以上组合中留下含 A 的组合。','AaBb','AaBb','bb','两对基因 · 独立遗传'],
  165:['写配子 Xᴬ 表示正常，Xᵃ 携带隐性基因。|只看儿子 排除所有 XX 组合。|隐性性状 两种儿子组合中有一种为 XᵃY。','Xᴬ Xᵃ','Xᴬ Y','XᵃY','伴 X 隐性 · 条件概率'],
  166:['不表现的亲本 假设双亲都携带隐性基因。|子代 观察两个 a 相遇的位置。|判断 比较双亲和子代的表现。','Aa','Aa','aa','常染色体遗传 · 模型验证']
 }
 const [script,m,f,query,title]=modes[k]
 const gametes=s=>s.includes(' ')?s.split(' '):s.length===2?[...s]:['AB','Ab','aB','ab']
 const a=gametes(m),b=gametes(f),N=a.length,D=N===4?.846:1.187,S=N===4?1.37:1.992
 const cross=(u,v)=>k===165?u+v:[...u].map((x,i)=>[x,v[i]].sort().join('')).join('')
 const P=(j,t)=>[(j-(N-1)/2)*S+.51,((N-1)/2-t)*D-.273,.043]
 const boxes=[]
 const clicks=[]
 for(let t=0;t<N;t++){
  const [x,y]=P(t,t)
  flag(d,root,a[t],x,(N-1)/2*D+.404,.053,S-.081,hi)
  flag(d,root,b[t],P(0,0)[0]-S*.5-.446,y,.044,.872,wet)
  for(let j=0;j<N;j++){
    const value=cross(a[j],b[t]),[xx,yy]=P(j,t)
    const square=brick(S-.054,D-.054,.178,0xb1ccdd,xx,yy,-.066,.079)
    const selected=brick(S-.126,D-.126,.085,0xf5fcff,xx,yy,.011,.047)
    const word=fixed(value,xx,yy,.067,S-.187,.491,textInk)
    const match=k===163?value.includes('A')&&value.endsWith('bb'):value===query
    const half=k===163?value.endsWith('bb'):k===162?value!=='aa':k===165?value.endsWith('Y'):match
    boxes.push({square,selected,word,match,half,value})
    clicks.push(square)
  }
 }
 const counter=flag(d,root,title,0,-((N-1)*D*.5+D*.5+.628),0,6.263,hi,'#f8fcff',.528)
 return steps(script,i=>{
   let h=0,both=0
   for(const row of boxes){
    const hit=i===1?row.half:i===2&&row.match
    const keep=i===2&&k===162&&row.half||i===2&&k===165&&row.half
    row.selected.material.color.setHex(hit?0x089288:keep?0xbceddc:i?0xdcE7ef:0xf2fbff)
    row.square.material.color.setHex(hit?0x0b7367:0x8eacc3)
    row.word.set(row.value,hit?'#ffffff':keep?wet:i?'#5c7183':textInk)
    if(row.match)both++;if(row.half)h++
   }
   counter.set(i===0?title:i===1?`高亮 ${h} / ${N*N} 格`:k===161?'预期 1∶1　观测 49∶51':k===122?'两个亲本都能给出 d':k===166?'aa · 隐性性状出现':`符合条件　${both} / ${[162,165].includes(k)?h:N*N}`)
 },{view:[.061,.099,1]})
}
export async function inheritance(c,k){
 if([122,161,162,163,165,166].includes(k))return pairing(await desk(c),k)
 if([32,123,164,174].includes(k))return distributions(c,k)
 if([73,153,154,156,157,158,173].includes(k))return cellCycle(c,k)
 const d=await desk(c,'botany tissues histology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===121)return showcase(d,'形状 圆粒和皱粒属于同一性状的不同表现。|颜色 黄色和绿色都描述子叶颜色。|混合 比较圆粒与黄粒时是否在谈同一种性状？',(g,i)=>{
   for(let s of [-1,1]){
    const x=s*1.328
    if(i===0&&s===1){
      const geo=new T.SphereGeometry(.803,48,28),pos=geo.attributes.position
      for(let j=0;j<pos.count;j++){
       const x=pos.getX(j),y=pos.getY(j),z=pos.getZ(j)
       const scale=.872+.124*sin(x*12+sin(y*4))*cos(z*6)+.061*sin(y*14+z)
       pos.setXYZ(j,x*scale,y*scale,z*scale)
      }
      geo.computeVertexNormals()
      mesh(geo,amber,x,0,0,g)
    }else ball(.796,i===1&&s===1?lime:amber,x,0,0,g)
    flag(d,g,[['圆粒','皱粒'],['黄粒','绿粒'],['圆粒','黄粒']][i][s>0?1:0],x,-1.211,0,1.498)
   }
   return {title:['种子的形状','子叶的颜色','同一性状吗？'][i]}
 },{pitch:.198})
 const story=k===27?'光照 同一来源的植株也可能出现叶色差别。|遗传 同样环境下观察稳定的不同花色。|两项变化 环境和品种都变化时，能否单独归因？':'起点 两个扦插苗来自同一植株。|光照不同 比较两组的叶色。|相同环境 比较后来长出的新叶。'
 return showcase(d,story,(g,i)=>{
   const bloom=k===27&&i===1
   const diff=k===27?i!==1:i===1
   for(let s of [-1,1]){
    const x=1.371*s
    disk(.746,.62,0xd5773a,x,-1.027,0,g);disk(.748,.047,0x815038,x,-.694,0,g)
    if(bloom){
     const f=piece('floret',x,-.687,0,1,.17,g)
     const b=rig(x,.676,0,1,0,g)
     for(let a=0;a<9;a++)oval(d,b,.496*cos(a*PI*2/9),.213,.536*sin(a*PI*2/9),.31,.159,.344,s<0?violet:0xfffff3)
    }else{
      const a=piece('seedBud',x,-.675,0,k===27&&i===2&&s>0?.836:1.262,-.193,g)
      if(s>0&&diff){a.material.vertexColors=false;a.material.color.setHex(0xa6bf35)}
    }
    const sun=piece('sun',x,1.683,-.611,.487,.016,g)
    if(s>0&&diff)sun.material.color.setScalar(.292)
    flag(d,g,s<0?'甲':'乙',x,-1.666,0,1.285)
   }
   return {title:(k===27?['遗传背景相近 · 光照不同','环境相同 · 品系不同','环境与品种同时变化']:['同株扦插苗','不同环境','新叶颜色趋同'])[i]}
 },{pitch:.293,yaw:.081})
}
async function distributions(c,k){
 const d=await desk(c)
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===32||k===123)return showcase(d,k===32?'儿子的X 沿蓝色连线追踪这条 X。|父亲的X 追踪橙色 X 到达哪个组合。|父亲的Y 追踪父亲提供的另一种性染色体。':'母方 常规模型中卵细胞提供 X。|父方 精子可携带 X 或 Y。|XY 组合 追踪使组合成为 XY 的 Y 来自哪一侧。'.replace('XY 组合','XY组合'),(g,i)=>{
  const draw=(x,y,color,Y=false)=>{
   const a=rig(x,y,0,.378,0,g)
   for(let s of [-1,1])rod([s*.671,1.028,0],[0,0,0],.219,color,a)
   for(let s of Y?[0]:[-1,1])rod([0,0,0],[s*.641,-1.081,0],.219,color,a)
  }
  for(let t=0;t<4;t++){
   const x=[-1.874,-.942,.942,1.874][t]
   draw(x,1.156,t<2?blue:orange,t===3)
   const p=t%2===0?-1.463:1.463,y=t<2?-.309:.309
   draw(p+y,-1.334,t<2?blue:orange,t===3)
   const strong=i===0&&t===1||i===1&&t===2||i===2&&t===3
   vector([x,.643,strong?.361:0],[p+y,-.741,strong?.361:0],strong?t<2?blue:orange:alloy,g,strong?.043:.021)
  }
  for(let s of [-1,1]){
    flag(d,g,s<0?'母方 · XX':'父方 · XY',s*1.412,2.046,0,2.452,s<0?hi:warm)
    flag(d,g,s<0?'XX':'XY',s*1.422,-2.124,0,1.338)
  }
  return {title:'性染色体来源 · 两种可能'}
 })
 const recombine=k===164
 return showcase(d,recombine?'观察数值 亲本型 420 和 400，重组型各 90。|合并重组型 两类重组型共有 180 个。|算比例 重组型数除以全部观察个体数。':'统计个体 在 100 个个体中分清三种基因型。|数A 每个 AA 贡献两个 A，Aa 贡献一个。|计算频率 以全部 200 个等位基因为分母。',(g,i)=>{
   const a=recombine?[420,400,90,90]:[36,48,16]
   const names=recombine?['亲本Ⅰ','亲本Ⅱ','重组Ⅰ','重组Ⅱ']:['AA','Aa','aa']
   for(let j=0;j<a.length;j++){
    const x=(j-(a.length-1)/2)*1.541
    const v=!recombine&&i>0?a[j]*(2-j):a[j],h=2.338*v/(recombine?420:i?72:48)
    if(h>0)brick(.916,h,.712,recombine?j<2?blue:orange:[mint,blue,alloy][j],x,h*.5,0,.091,g)
    flag(d,g,names[j],x,-.441,.142,1.414)
    flag(d,g,v+'',x,h+.327,0,1.117)
   }
   if(i===2)flag(d,g,recombine?'180 / 1 000 = 18%':'120 / 200 = 60%',0,-1.124,0,4.117,warm)
   return {title:recombine?'测交 · 四种后代':i?'A 的数量':'三种基因型的个体数',legend:recombine?[['亲本型',blue],['重组型',orange]]:[]}
 },{pitch:.216,yaw:.098})
}

async function cellCycle(c,k){
 const d=await desk(c,'organelle')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script={
 73:'分裂前 数一数 16 条染色体。|分裂时 两组相同的染色体分别移向两极。|分裂后 观察每个子细胞中的染色体数。',
 153:'观察数 整个样本有 500 个细胞。|分裂期 分裂期的 50 个细胞占十分之一。|相对时长 总周期 20 小时，按这一比例估算。',
 154:'中期 按着丝粒计算，复制后仍有 8 条。|后期 姐妹染色单体分离，着丝粒数加倍。|分裂结束 区分一个细胞和两个细胞。',
 156:'早期 指间组织仍然连接。|发育中 指间部分细胞按程序消失。|完成 比较发育前后的指间结构。',
 157:'增殖 细胞数量受到调节。|信号增强 促进增殖的信号持续增强。|抑制失效 失去正常约束后，细胞数量可能异常增加。',
 158:'十二条 观察复制后的 12 条染色体。|成对联会 每对同源染色体含四条染色单体。|四分体数量 数一数形成的配对结构。',
 173:'母体 图示用同种颜色代表一个染色体组。|配子 配子中有两个染色体组。|来源判断 由未受精配子发育，依据来源判断。'
 }[k]
 return showcase(d,script,(g,i)=>{
   if(k===153){
    for(let j=0;j<50;j++){
     const x=(j%10-4.5)*.544,y=(floor(j/10)-2)*.568
     ball(.222,i&&j<5?orange:mint,x,y,0,g)
    }
    flag(d,g,['每球代表 10 个细胞','50 / 500 = 10%','20 × 10% = 2 小时'][i],0,-1.931,0,4.382)
    return {title:'各时期在样本中的占比'}
   }
   if(k===156){
    for(let j=0;j<5;j++){
     const x=(j-2)*.873
     const h=1.607+.829*sin(.84*j)
     for(let n=0;n<7;n++)oval(d,g,x,h*n/7,0,.234,.251,.216,0xe58d57)
     if(j!==4){
      const m=[5,3,0][i]
      for(let a=0;a<m;a++)ball(.204,0xf8b884,x+.436,.314*a,0,g)
     }
    }
    brick(3.941,1.471,.383,0xffb18b,0,-.672,0,.181,g)
    return {title:'指间组织 · 细胞凋亡示意'}
   }
   if(k===157){
    const n=[5,13,30][i]
    for(let j=0;j<n;j++){
     let q=j*2.4,r=.488*sqrt(j)
     flatPart(d,'skinTile',g,r*cos(q),.814*r*sin(q),sin(j*2.398)*.24,.871,j,0)
    }
    return {title:['细胞增殖 · 示意','持续的促进信号','异常增殖风险上升'][i]}
   }
   if(k===158){
    for(let j=0;j<6;j++){
      let x=(j%3-1)*1.841,y=(.5-floor(j/3))*1.773
      for(let s of [-1,1])chromatid(d,g,x+s*(i?.289:.486),y,.381,s<0?blue:orange)
      if(i!==0){
       hoop(.733,.028,mint,x,y,0,true,g)
       if(i===2)flag(d,g,String(j+1),x+.531,y+.54,.14,.421,wet)
      }
    }
    return {title:['12 条染色体','每两条同源染色体配对','六个四分体'][i]}
   }
   if(k===173){
    const n=i===0?4:2
    for(let j=0;j<n;j++){
      const x=(j-(n-1)*.5)*1.377,col=[blue,orange,mint,violet][j]
      chromatid(d,g,x-.21,0,.626,col,false);chromatid(d,g,x+.228,.085,.426,col,false)
      brick(1.096,.082,.17,col,x,-1.028,0,.04,g)
    }
    return {title:['亲本 · 四个染色体组','未受精配子 · 两个组','植株 · 保留两个组'][i]}
   }
   const n=k===73?16:8
   for(let s of i===0?[0]:[-1,1]){
     const x=s*1.551,r=i===0?1.638:1.516
     if(i!==1)oval(d,g,x,0,-.099,r,1.547,.763,sky,ghost(.236))
     for(let j=0;j<n;j++)chromatid(d,g,x+(j%4-1.5)*.544,(j>=8?-1:1)*0+((n/4-1)*.5-floor(j/4))*.603,.185,j%2?blue:red,!i)
   }
   if(i===1)oval(d,g,0,0,-.154,3.186,1.704,.681,sky,ghost(.226))
   return {title:[`一个细胞 · ${n} 条`,`尚未分成两个细胞 · ${n*2} 条`,`每个子细胞 · ${n} 条`][i]}
 },{pitch:.15,yaw:.093})
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {linePlot} from '../physical/motion.js'
export async function statistics(c,k){
 if([66,67,68].includes(k))return microscope(c,k)
 if([42,197].includes(k))return trajectory(c,k)
 if([70,195,196].includes(k))return quadrats(c,k)
 const d=await desk(c,k===39?'habitat':'')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===39)return showcase(d,'出生与死亡 本地出生 20 只、死亡 8 只。|迁入与迁出 迁入 5 只、迁出 9 只。|综合变化 将出生和迁入相加，减去死亡和迁出。',(g,i)=>{
    const plus=[20,5,10][i],minus=[8,9,10][i]
    piece('meadowBank',0,0,0,.736,.242,g)
    piece('stag',-.476,.036,.263,.623,.45,g)
    piece('doe',.644,.032,.064,.608,.341,g)
    vector([-3.446,.414,.057],[-1.435,.414,.057],mint,g,.049)
    vector([1.473,.414,.057],[3.536,.414,.057],orange,g,.052)
    flag(d,g,'＋'+plus,-2.716,1.068,.184,1.229)
    flag(d,g,'−'+minus,2.686,1.044,.176,1.235,warm)
    return {title:'净变化  '+(plus-minus>0?'+':'')+(plus-minus)+' 只 · 个体仅作示意'}
 },{pitch:.276})
 if(k===63)return showcase(d,'平均值 三天总数除以天数。|极差 用最大日数减最小日数。|趋势 比较第 1、2 天和第 2、3 天。',(g,i)=>{
   for(let [j,v]of [4,8,6].entries()){
    const x=(j-1)*1.693,y=v*.329
    brick(.846,y,.589,i===1&&j===1?orange:j%2?blue:mint,x,y*.5,0,.069,g)
    flag(d,g,v+' 只',x,y+.298,0,1.343)
    flag(d,g,'第 '+(j+1)+' 天',x,-.426,0,1.482)
    if(i===2&&j)vector([x-1.482,(j===1?4:8)*.329+.15,.549],[x-.276,y+.194,.539],orange,g,.039)
   }
   if(i===0)broken([-2.581,1.974,.397],[2.49,1.974,.397],amber,g,.154,.027)
   if(i===1)vector([-2.487,1.316,.387],[-2.487,2.632,.387],orange,g,.044)
   return {title:['日均 6 只','极差 4 只','先增后减'][i]}
 },{pitch:.147})
 const rows={
  202:['摄入 摄入的食物能量包括未被吸收的部分。|同化 从摄入量中扣除粪便带走的能量。|再分配 呼吸消耗来自已经同化的能量。','kJ',[['摄入量',100],['粪便量',25],['同化量',75],['呼吸消耗',45],['生长繁殖',30]],[[0],[1,2],[2,3,4]]],
  203:['上一级 上一营养级同化 8 000 kJ。|下一级 下一营养级同化 1 200 kJ。|传递效率 用下一营养级同化量除以上一级同化量。','kJ',[['上一级',8000],['下一级',1200]],[[0],[0,1],[0,1]],'1 200 ÷ 8 000 = 15%'],
  204:['总生产量 植物光合作用固定碳。|自身消耗 植物呼吸也消耗一部分。|净生产量 总生产量减去呼吸消耗。','g C/m²',[['总生产量',1000],['呼吸消耗',400],['净生产量',600]],[[0],[0,1],[0,1,2]]],
  206:['生态足迹 表示所需的生物生产性面积。|生态承载力 对照同一折算标准下的可用面积。|生态赤字 比较需求与承载力的差额。','公顷',[['足迹',2.4],['承载力',1.8],['赤字',.6]],[[0],[0,1],[0,1,2]]],
  209:['产品质量 甲乙两批质量不同。|质量分数 质量分数较高就一定总量较大吗？|实际含量 各自的总质量乘以对应质量分数。','kg',[['甲批',100],['乙批',60],['甲批',4],['乙批',6],['甲批',4],['乙批',3.6]],[[0,1],[2,3],[4,5]]]
 }[k]
 const [s,unit,amounts,groups,note]=rows
 return showcase(d,s,(g,i)=>{
  const current=groups[i],total=k===209?max(...current.map(j=>amounts[j][1])):amounts[0][1]
  if(k===202)for(let j=0;j<3;j++){
    const seq=j===0?[0]:j===1?[1,2]:[1,3,4]
    const y=1.16-j*1.044
    let start=-2.85
    seq.forEach(t=>{
      const [label,q]=amounts[t],w=q*.057
      brick(w-.04,.719,.334,[steel,tan,mint,orange,lime][t],start+w*.5,y,0,.061,g,{transparent:j>i,opacity:j>i?.166:1})
      if(j<=i)fixed(label+q,start+w*.5,y,.178,w-.092,.391,'white',g)
      start+=w
    })
  }
  else for(const [j,t]of current.entries()){
    const [name,value]=amounts[t],x=(j-(current.length-1)*.5)*1.948,h=2.828*value/total
    brick(1.094,h,.682,[blue,orange,mint][j],x,h*.5,0,.104,g)
    flag(d,g,name,x,-.584,0,1.646)
    flag(d,g,value+'',x,h+.373,.087,1.624)
  }
  return {title:i===2&&note?note:k===209&&i===1?'质量分数 · %':'计量单位  '+unit}
 },{pitch:.176,yaw:.112})
}
async function microscope(c,k){
 const d=await desk(c)
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const cell=(g,x,y,s=1)=>{
   const a=rig(x,y,.22,s,0,g)
   for(const [w,h,z,col] of [[1.96,1.06,0,0x428762],[1.91,1.01,.028,0xa4d969],[1.633,.756,.071,0xc0e7dc]])brick(w,h,.064,col,0,0,z,.035,a)
   oval(d,a,.418,.171,.13,.164,.176,.079,0x6576b0)
   for(let j=0;j<15;j++){
    const a0=2*PI*j/15
    oval(d,a,.817*cos(a0),.439*sin(a0),.112,.098,.049,.056,0x438532).rotation.z=atan2(.439*cos(a0),-.817*sin(a0))
   }
   return a
 }
 if(k===66){
   const obj=await c.load('scope.glb')
   obj.rotation.y=-.271;root.add(obj);fitIn(d,obj,3.085,4.091,3.242,[-1.571,0,0])
   const labels=['物镜  40×','目镜  10×','总倍率  400×']
   const tags=labels.map((v,j)=>flag(d,root,v,1.713,-1.361,0,2.673))
   const r=rig(1.682,.414,0)
   disk(1.357,.079,0xd3e9df,0,0,0,r,true)
   hoop(1.362,.077,navy,0,0,0,true,r)
   hoop(1.336,.023,alloy,0,0,.089,true,r)
   const a=cell(r,0,0,1.041)
   return steps('物镜 先形成放大的像。|目镜 在物镜基础上再放大 10 倍。|总倍率 两个放大倍数相乘，指线性倍率。',i=>{
     tags.forEach((o,j)=>o.visible=j===i)
   },{view:[0,0,1],ms:.611,tween(i,f,u){a.scale.setScalar(.107+.953*(u*min(i,1)+(1-u)*min(f,1)))}})
 }
 if(k===67){
   const a=rig(-1.519,0,0)
   disk(1.622,.084,0xd6f0eb,0,0,0,a,true)
   hoop(1.619,.091,navy,0,0,0,true,a);hoop(1.562,.019,alloy,0,0,.092,true,a)
   for(let s of [-1,1])for(let j=0;j<2;j++)rod(j?[s*1.526,0,.081]:[0,s*1.526,.081],j?[s*.611,0,.081]:[0,s*.611,.081],.022,steel,a)
   const target=cell(a,-.607,.589,.684)
   const desk=rig(1.871,0,0)
   brick(2.61,1.898,.214,navy,0,0,0,.142,desk)
   disk(.51,.049,0xe9f9ed,0,0,.149,desk,true)
   const glass=rig(0,0,.28,1,0,desk)
   brick(2.286,.854,.099,sky,0,0,0,.044,glass,ghost(.537))
   brick(.513,.513,.052,white,0,0,.073,.036,glass,ghost(.643))
   oval(d,glass,0,0,.12,.129,.09,.052,lime)
   const arrow=vector([.428,-.432,.673],[-.639,.611,.673],orange,desk,.048)
   const drift=vector([-.637,.606,.514],[.006,-.01,.514],orange,a,.037)
   flag(d,root,'倒像视野',-1.514,-2.02,.056,2.076);flag(d,root,'装片',1.765,-2.013,.068,1.237)
   return steps('找位置 标本的像偏在视野左上方。|移动装片 装片向左上方移动，像向右下方移动。|对准中心 观察像和装片的相对位移方向。',i=>{arrow.visible=drift.visible=i===1},{view:[0,0,1],ms:.806,tween(i,f,u){
     const a=(i*u+f*(1-u))*.5
     target.position.set(-.607*(1-a),.589*(1-a),.22);glass.position.set(-.54*a,.539*a,.276)
   }})
 }
 return showcase(d,'读比例尺 图中 1 厘米代表实际 20 微米。|量长度 细胞的长度相当于 3 段比例尺。|换算 3 × 20 微米就是实际长度。',(g,i)=>{
   brick(6.864,4.056,.118,0xe4f5f4,0,0,0,.119,g)
   cell(g,0,.683,2.969).scale.y=2.273
   for(let j=0;j<(i?3:1);j++){
     const x=(j-1)*1.94
     const color=j===1?blue:orange
     rod([x-.97,-.812,.09],[x+.97,-.812,.09],.046,color,g)
     for(const t of [-1,1])rod([x+t*.97,-1,.09],[x+t*.97,-.651,.09],.031,color,g)
     flag(d,g,j===0||i===2?'20 μm':'1 cm',x,-1.447,.139,1.624)
   }
   return {title:['长度比例尺','照片长度 3 cm','实际长度 60 μm'][i]}
 })
}
async function trajectory(c,k){
 const d=await desk(c)
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const number=k===197
 return showcase(d,number?'第一个间隔 从 100 增至 150。|第二个间隔 从 150 增至 225。|比率 比较增量与各自起始数量之比。':'抵抗力 比较两条线偏离原水平的幅度。|恢复力 下降幅度相同时，比较恢复所需时间。|仅有初值 只有胁迫前的数据，能看出后续变化吗？',(g,i)=>{
  const chart=linePlot(d,0,0,0,6.21,3.793)
  const {X,Y,sheet,trace}=chart
  g.add(chart.g)
  if(number){
    sheet([[0,'第一年'],[.5,'第二年'],[1,'第三年']],range(6,j=>[j*.2,50*j]),'年','只')
    const v=[.4,.6,.9]
    for(let j=0;j<3;j++){
      disk(.088,.093,mint,X(j/2),Y(v[j]),.104,chart.g,true)
      if(j===2)continue
      const focus=i===j||i===2
      trace([[j/2,v[j]],[(j+1)/2,v[j+1]]],focus?orange:alloy,.038)
      if(focus)flag(d,g,i===2?'50%':j===0?'+ 50':'+ 75',X(.25+.5*j),Y(v[j])-.395,.117,1.04,warm)
    }
    return {title:['50 ÷ 100','75 ÷ 150','两年增幅相同'][i]}
  }
  sheet([[0,'初始'],[.245,'干旱'],[.452,'解除'],[.87,'恢复期']],[[0,'0'],[.416,'50'],[.833,'100']],'时','%')
  trace([[0,.833],[.21,.833]],steel,.033)
  if(i===2){
   flag(d,g,'？',.793,-.17,.248,1.042,hi,'#e4f0fc',1.01)
   return {title:'生产力 · 仅有干旱前的记录'}
  }
  trace([[.21,.833],[.45,i?.416:.661],[i?.964:.888,.833]],mint)
  trace([[.21,.833],[.45,.416],[i?.723:.891,.833],[.984,.833]],orange)
  return {title:'相对生产力 · 模拟',legend:[['甲',mint],['乙',orange]]}
 })
}
async function quadrats(c,k){
 const d=await desk(c,k===196?'':'tissues')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===196)return showcase(d,'原有标志 封闭种群中有 40 只带标志。|随机记录 100 只中有 10 只带标志。|比例估计 假设样本中的标志比例代表整个种群。',(g,i)=>{
   const a=rig(0,0,0,1,0,g)
   a.rotation.x=.064
   const visible=i?100:40
   for(let j=0;j<visible;j++){
     const marked=!i||j*13%100<10,x=(j%10-4.5)*.528,y=(floor(j/10)-(i?4.5:1.5))*.399
     oval(d,a,x,y,0,.199,.145,.119,marked?orange:0x72b3cd)
     if(marked)disk(.055,.018,white,x,y,.124,a,true)
   }
   return {title:['已知标志数 40','样本 100 只','样本中标志比例 10%'][i],legend:i?[['有标志',orange],['无标志',0x72b3cd]]:[]}
 })
 const seeds=k===70
 return showcase(d,seeds?'甲组 18 粒发芽，另有 2 粒没有发芽。|乙组 40 粒发芽，另有 10 粒没有发芽。|并排比较 各组发芽粒数除以本组总粒数。':'第一块 先记录一个样方的株数和面积。|全部样方 其余三块依次为 8、10、16 株。|合并面积 株数之和要除以 4 块样方的总面积。',(g,i)=>{
    const n=seeds?i===2?2:1:i?4:1
    for(let j=0;j<n;j++){
     const h=n===1?i:j
     const x=seeds?n===1?0:(j*2-1)*2.391:(j-(n-1)*.5)*1.823,z=0
     const count=seeds?h?50:20:[6,8,10,16][j]
     const sprouted=seeds?h?40:18:count,step=seeds?.423:.376,cols=seeds?10:4
     const w=seeds?4.482:1.678,len=seeds?2.619:1.866
     brick(w,.26,len,seeds?0xb16931:0x8ea54b,x,-.119,0,.047,g)
     for(let s of [-1,1]){
       box(w,.071,.046,white,x,.002,s*len*.5,g)
       box(.046,.071,len,white,x+w*.5*s,.002,0,g)
     }
     const sprig=d.series('seedBud',sprouted,g)
     for(let m=0;m<count;m++){
       const xx=x+((m%cols)-(cols-1)*.5)*step,zz=(floor(m/cols)-(ceil(count/cols)-1)*.5)*step
       if(seeds)oval(d,g,xx,.041,zz,.154,.091,.112,0xf4bf61)
       if(m<sprouted)sprig.addPart(xx,seeds?.101:.02,zz,.328,.16+.431*sin(m))
     }
     sprig.build()
     const word=seeds?(h?'乙  40 / 50':'甲  18 / 20'):count+' 株'
     const label=flag(d,g,word,x,-.269,len*.5+.492,seeds?2.768:1.486,wet,'#ecfbf6',.515)
     label.rotation.x=-.524
    }
    return {title:seeds?['甲组 · 总数 20','乙组 · 总数 50','实测发芽率'][i]:['每块 2 m²','四块随机样方','共 40 株 · 总面积 8 m²'][i]}
 },{pitch:seeds?.722:.806})
}

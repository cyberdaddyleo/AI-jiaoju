import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

export const wareCases=[43,59,60,63,64,65,66,67,68,72,75,76,80,175,176,177,178]
const guide={
43:'过滤 找到滤纸截留的不溶颗粒。|蒸馏 水变成水蒸气后冷凝，盐主要留在原处。|水分子 一个水分子有一个氧原子和两个氢原子。',
59:'质量 观察称量盘与克数显示窗。|体积 平视量筒内凹液面的最低处。|温度 探头浸入水中，读数以摄氏度表示。',
60:'过滤 观察滤纸和滤液的区别。|蒸发 水分减少，食盐晶体逐渐留下来。|吸附 比较活性炭吸附前后的颜色。',
63:'分液 看清两种液体之间的界面。|蒸馏 分离的依据是各组分挥发性不同。|萃取 观察色素在两种液体中的分配。',
64:'多读 以酸的浓度和耗用体积计算用量。|少读 分析少记的体积如何影响计算结果。|加水 锥形瓶内的水改变了碱的物质的量吗？',
65:'平视 视线与凹液面最低处在同一高度。|俯视 沿视线看它与近侧刻度线的交点。|比较 对照正确示数，注意刻度增大的方向。',
66:'砝码在左 确认样品和砝码的实际位置。|游码 检查游码折合的质量。|平衡 左盘质量等于右盘质量加上游码示值。',
67:'空容器 数字是空容器的质量。|加盐水 电子秤显示容器与盐水的总质量。|蒸发后 留下的盐和空容器一起称量。',
68:'原液 水中混有泥沙和已经溶解的盐。|过滤 不溶性泥沙留在滤纸上。|澄清滤液 让滤液中的水蒸发，看看剩下什么。',
72:'初始量 体积是在相同温度、相同压强下比较的。|除去氧气 读取剩余气体的体积。|体积差 用减少量除以原空气的体积。',
75:'分解 对比相同条件下两管收集的气体。|气体体积 注意氢气和氧气的体积比。|换算质量 需要同时考虑两种分子的相对分子质量。',
76:'盐水 食盐溶解在水中，滤纸不能除去。|汽化 注意离开烧瓶的主要成分。|冷凝 观察接收端的冷凝水。',
80:'压缩前 观察密闭容器内的微粒。|推动活塞 注意活塞右端的位置变化。|压缩后 比较微粒间距、大小与总数。',
175:'平视 视线与刻度线及凹液面最低处相平。|仰视 从低处看，实际液面高于刻度线。|浓度 溶质的量不变，判断实际体积的变化。',
176:'起始 先确认刻度自上而下增大。|终点 读出终点凹液面的最低处。|耗用体积 比较两次读数的差值。',
177:'两相 两种液体互不相溶。|分配 色素在甲中更易溶解。|分层 比较分层后两相中颜色的深浅。',
178:'起点 所有距离都从同一条基线量起。|斑点中心 从起点量至有色斑点的中心。|溶剂前沿 比移值等于斑点距离除以前沿距离。'
}
export function separation(d,g,L,style,i=0){
 const {rig,rod,brick,disk,vector,piece,mesh,hoop,ball,fixed,ghost,tube,T}=d
 const {beaker,bulb,candle,drop,glass,liquid,granules,level,flame}=L
 const P=(id,x,y,z,size=1,a=0)=>piece(id,x,y,z,size,a,g)
 const tx=(tag,x,y,z,w=1.644)=>fixed(tag,x,y,z,w,.355,textInk,g,'#f8fcff')
 const floor=P('island',0,0,0,[style==='filter'?.791:1,1,1])
 if(style==='filter'){
  P('retortPost',-1.183,0,0)
  P('ringClamp',-1.186,2.739,0)
  const cup=beaker(g,.393,0,0,.843,1.781,.51,clear,'滤液',6)
  const funnel=rig(.395,3.012,0,1,0,g)
  glass(joinShape(d,[[-1.911,.057],[-.949,.082],[.178,1.028]]),funnel,0,0,0)
  hoop(1.024,.029,steel,0,.184,0,false,funnel)
  mesh(joinShape(d,[[-.819,.053],[.124,.896]]),0xe4e9df,0,0,0,funnel,{side:T.DoubleSide})
  const sediment=rig(0,-.17,0,1,0,funnel)
  granules(sediment,33,.643,.169,.014,0x97552e)
  rod([.073,3.049,0],[1.177,4.358,.073],.051,0x71bad6,g,ghost(.677))
  tx('滤纸',1.715,3.142,1.112,1.064)
  return
 }
 if(style==='distill'){
  // Schematic cooling sleeve with two independent taps.
  P('warmBath',-2.069,.011,0,.955)
  const dist=bulb(g,-2.069,.647,0,.924,2.909,.331,clear,'盐水')
  P('sampleStopper',-2.069,3.207,0)
  const condenser=rig(.324,2.729,0,1,0,g);condenser.rotation.z=-.29
  const a=rod([-1.552,0,0],[1.552,0,0],.283,sky,condenser,ghost(.43));a.renderOrder=2
  for(let s of [-1,1]){
    rod([s*1.519,0,0],[s*1.604,0,0],.297,steel,condenser)
    rod([s*1.169,-s*.224,0],[s*1.169,-s*.559,0],.078,mint,condenser)
  }
  rod([-1.963,0,0],[1.978,0,0],.082,alloy,condenser)
  tube([[-2.072,3.439,0],[-1.766,3.367,0],[-1.381,3.24,0]],.082,alloy,g)
  tube([[2.012,2.219,0],[2.363,2.096,0],[2.421,1.771,0]],.079,alloy,g)
  beaker(g,2.383,.015,0,.696,1.578,.329,clear,'冷凝水')
  for(let h of [1.277,1.577,.99])ball(.049,blue,2.402,h,0,g).scale.y=.075
  tx('冷凝管',.123,3.601,.23)
  if(i)vector([-1.034,2.748,.354],[1.702,1.946,.355],orange,g,.035)
  return
 }
 if(style==='evaporate'){
   P('warmBath',0,.018,0,1.379);P('crucible',0,.942,0,1.294)
   const crystal=rig(0,1.207,0,1,0,g)
   granules(crystal,71,.766,.446,.137,chalk,'cube')
   for(let j=-1;j<=1;j++)
    tube(Array.from({length:20},(_,q)=>[j*.62+.087*cos(q*.474),1.768+q*.079,0]),.027,sky,g,ghost(.472))
   return
 }
 if(style==='separate'){
    const pigment=i===0?0xebe6c7:i===1?0xf6863a:purple
    P('retortPost',-1.781,0,0)
    P('ringClamp',-1.781,2.751,0,[1.132,1,1.084])
    const rows=[[-1.33,.044],[-.801,.052],[-.643,.194],[-.118,.782],[.248,.893],[.533,.773],[.736,.512],[.839,.191],[1.029,.191]]
    const grp=rig(.028,3.007,0,1,0,g)
    glass(joinShape(d,rows),grp,0,0,0)
    liquid(joinShape(d,[[-.738,.001],[-.703,.151],[-.111,.743],[.081,.798],[.081,0]]),grp,0,0,0,.978,1,i?0xa5c1ed:0x32aadd,.631)
    liquid(joinShape(d,[[.087,0],[.087,.804],[.247,.854],[.515,.755],[.54,.72],[.54,0]]),grp,0,0,0,.975,1,pigment,.764)
    hoop(.793,.018,steel,0,.081,0,false,grp)
    P('valve',.021,1.862,0)
    P('sampleStopper',.024,3.676,0,1.166)
    beaker(g,.004,0,0,.742,1.341,i===2?.449:.058,clear)
    tx('甲层',1.529,3.448,.086,1.187)
    tx('乙层',1.532,2.796,.086,1.187)
    return
 }
 if(style==='pipette'){
    const x=-.296
    P('retortPost',-1.862,0,0,[1,1.313,1])
    P('clipArm',-1.862,3.198,0,1)
    P('clipArm',-1.862,4.742,0,1)
    P('valve',x,2.481,0)
    glass(new T.CylinderGeometry(.142,.142,2.744,24,1,true),g,x,4.029,0)
    hoop(.15,.017,steel,x,5.41,0,false,g)
    const h=i===0?.871:i===1?1.386:1.189
    liquid(new T.CylinderGeometry(.114,.114,h,32),g,x,2.638+h*.5,0,1,1,sky,.707)
    for(let j=0;j<31;j++)brick(j%5===0?.263:.145,.011,.014,black,x+.081,5.237-j*.081,.152,.004,g)
    bulb(g,x,0,0,.906,1.827,i===2?.561:.306,i===2?pink:clear)
    tx(['耗量记大','耗量记小','加入蒸馏水'][i],1.285,3.669,.071,2.304)
    return
 }
}


function meniscus(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const L=chemistryDesk(d),volume=k===175,burette=k===176
 if(burette){
   const cylinders=[]
   for(let j=0;j<2;j++){
     const x=j?1.691:-1.691,grp=rig(x,0,0)
     cylinders.push(grp)
     L.glass(new T.CylinderGeometry(.775,.775,4.118,48,1,true),grp,0,0,0)
     const top=j?21:1
     const at=q=>1.671-q*.319
     const actualY=at(j?6:2.5)
     const l=joinShape(d,[[-2.043,0],[-2.043,.741],[actualY+.116,.747],[actualY+.037,.694],[actualY+.004,.506],[actualY,0]])
     mesh(l,0x61b8e9,0,0,0,grp,ghost(.638))
     for(let p=0;p<=10;p++){
      const Y=at(p)
      rod([-.607,Y,.818],[p%5?-.248:.167,Y,.818],.017,navy,grp)
      if(p%5===0)fixed((top+p*.1).toFixed(1),.426,Y,.822,.582,.285,hi,grp)
     }
     const arrow=vector([-1.546,actualY,.813],[-.099,actualY,.813],orange,grp,.032)
     broken([-.69,actualY,.857],[.641,actualY,.857],orange,grp,.166,.014)
     fixed(j?'终点':'起点',0,2.367,.141,1.113,.365,textInk,grp)
   }
   const tag=plaque('',[0,-2.521,0],hi)
   return steps(guide[k],j=>{
     cylinders.forEach((g,i)=>{g.visible=i===j||j===2;g.position.x=j===2?i?1.691:-1.691:.212})
     tag.set(['1.25 mL','21.60 mL','21.60 − 1.25 mL'][j])
   },{view:[0,.017,1],center:[0,0,0],extent:[[-3.347,0,0],[3.345,0,0],[0,2.749,0],[0,-3.031,0]]})
 }
 const base=rig(-1.483,0,0)
 piece('pedestal',0,-2.176,0,[1.472,1.084,1.472],0,base)
 const r=.867
 L.glass(new T.CylinderGeometry(r,r,4.118,48,1,true),base,0,.099,0)
 hoop(r,.031,steel,0,2.154,0,false,base)
 const tags=[]
 for(let q=0;q<(volume?1:21);q++){
  const y=volume?0:(q-10)*.178
  if(volume)hoop(r,.032,navy,0,0,0,false,base)
  else{
    const x=r+.071,len=q%5?.235:.447
    rod([x-len,y,.753],[x,y,.753],q%5?.013:.019,navy,base)
    if(q%5===0)tags.push(fixed(20+q,-.34,y,.927,.364,.295,hi,base))
  }
 }
 const water=rig(0,0,0,1,0,base)
 const liquid=joinShape(d,[[-1.95,0],[-1.95,.844],[.128,.845],[.009,.719],[0,.486],[0,0]])
 const fill=mesh(liquid,sky,0,0,0,base,ghost(.528))
 const view=rig(2.617,0,.031)
 ball(.441,white,0,0,0,view)
 ball(.301,blue,-.271,0,.131,view)
 ball(.181,black,-.421,0,.219,view)
 ball(.05,white,-.519,.081,.347,view)
 const reference=broken([-2.571,0,1.113],[2.765,0,1.113],steel)
 const ray=rod([2.193,0,1.044],[-1.483,0,1.044],.029,orange)
 const reading=ball(.063,orange,-.61,0,1.045)
 const instruction=plaque('',[1.661,volume?1.26:-1.229,.184],hi)
 if(volume){
   const ref=L.bulb(root,1.433,-2.284,0,.728,1.901,.985)
   hoop(.166,.032,orange,0,1.599,0,false,ref)
   broken([1.436,-.684,.12],[-.515,.071,.086],steel,root,.16)
   const ring=hoop(.244,.017,orange,1.433,-.685,.226,true)
   fixed('瓶颈放大',2.741,-1.981,.124,1.313,.377)
 }
 const levelAt=j=>volume&&j?.294:0
 const eyeAt=j=>j?(volume?-.951:1.495):0
 return steps(guide[k],n=>{
    reference.visible=n===2;instruction.set((volume?['正确液面','视线偏低','实际液面高于标线']:['正确视线','视线偏高','比较两个交点'])[n])
 },{view:[.019,.036,1],center:[-.063,0,0],extent:[[-3.13,-2.31,0],[3.317,2.473,0]],tween(i,f,t){
   const H=eyeAt(i)*t+eyeAt(f)*(1-t),Y=levelAt(i)*t+levelAt(f)*(1-t)
   view.position.y=H;fill.scale.y=(1.949+Y)/1.949;fill.position.y=Y
   segment(ray,[2.193,H,1.041],[-1.483,Y,1.041])
   reading.position.y=Y+(H-Y)*r/(2.193+1.483)
 }})
}
export async function ware(c,k){
 const d=await desk(c,'hardware wetlab analyst metrology')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if([65,175,176].includes(k))return meniscus(d,k)
 if(k===66){
   piece('benchBalance')
   piece('massGram',-1.988,.768,0,1.247)
   const load=brick(1.141,.781,.959,sky,1.996,1.117,0,.073)
   const slider=piece('sliderMass',-1.75+.7*2.4,.012,.348,1)
   fixed('20 g',-1.988,1.091,.543,.699,.276,textInk,root,'#fcf6e5')
   fixed('物品',1.972,1.092,.568,.823,.351,hi)
   for(let j=0;j<6;j++)fixed(j,-1.75+.7*j,-.218,.307,.244,.191)
   const marker=vector([-.07,.522,.489],[-.07,-.007,.489],orange,root,.031)
   const out=plaque('',[0,2.17,0],hi)
   return steps(guide[k],j=>{marker.visible=!!j;out.set(['砝码在左盘','游码 2.4 g','20 g = m + 2.4 g'][j])},{view:[.151,.295,1],extent:[[0,2.643,0]]})
 }
 if(k===80||k===72){
   const air=k===72
   const L=chemistryDesk(d)
   const g=rig();g.rotation.z=-PI/2
   const tube=L.glass(new T.CylinderGeometry(1.066,1.066,5.539,48,1,true),g,0,0,0)
   const z=-2.523
   for(let x of [-2.717,2.663]){const o=hoop(1.066,.047,steel,x,0,0,true);o.rotation.y=PI/2}
   const tip=rod([-3.481,0,0],[-2.7,0,0],.134,steel)
   rod([-3.438,0,0],[-3.266,0,0],.283,orange)
   rod([-2.777,0,0],[-2.666,0,0],1.069,alloy)
   const plunger=rig(2.446,0,0)
   rod([0,0,0],[.212,0,0],1.027,navy,plunger)
   rod([.065,0,0],[1.57,0,0],.232,steel,plunger)
   rod([1.493,0,0],[1.642,0,0],.863,blue,plunger)
   const stick=rig(0,-1.677,0)
   for(let j=0;j<=25;j++){
    const x=z+j*.198
    const h=j%5?.122:.263
    box(.021,h,.089,navy,x,h/2,0,stick)
    if(air&&j%5===0)fixed(j*10,x,-.157,.035,.721,.292,textInk,stick)
   }
   rod([z,-1.677,0],[z+4.951,-1.677,0],.023,navy)
   const beads=[]
   for(let j=0;j<24;j++){
    const b=ball(.135,air&&j%5===0?red:blue,z+.293+.61*(j%8),(floor(j/8)-1)*.62,.421*sin(j*4))
    beads.push([b,b.position.x])
   }
   const Y=plaque('',[.082,1.925,0],hi)
   const read=(i)=>air?i?198:250:[250,194,128][i]
   return steps(guide[k],i=>{
    Y.set((air?['250 mL','198 mL','250 − 198 mL']:['密闭气体','压缩','粒子总数不变'])[i])
    if(air)beads.forEach(([o],j)=>o.visible=i===0||j%5!==0)
   },{view:[.107,.164,1],extent:[[0,2.366,0]],ms:.802,tween(i,f,t){
    const p=(read(i)*t+read(f)*(1-t))/250
    plunger.position.x=z+4.95*p
    for(const [obj,x]of beads)obj.position.x=z+(x-z)*p
   }})
 }
 if(k===178){
   piece('island',0,-.029,0,[.91,.889,1])
   brick(3.041,4.345,.113,navy,0,2.236,-.113,.076)
   const plate=brick(2.847,4.158,.052,0xfff5da,0,2.246,.023,.025)
   const B=.517,F=B+.421*8,H=B+.421*3.2
   rod([-1.344,B,.077],[1.334,B,.077],.018,navy)
   broken([-1.344,F,.078],[1.334,F,.078],blue)
   const ellipse=ball(.182,violet,0,H,.083);ellipse.scale.set(.471,.184,.032)
   ball(.052,white,0,H,.125)
   const ruler=rig(1.951,0,.973)
   brick(.514,3.975,.123,brass,0,2.151,0,.016,ruler)
   for(let j=0;j<=40;j++){
    rod([-.249,B+j*.421/5,.081],[j%5?-.146:-.063,B+j*.421/5,.081],.009,navy,ruler)
    if(j%5===0)fixed(j/5,.112,B+j*.421/5,.069,.216,.239,textInk,ruler)
   }
   const guides=[[.721,H,'3.2 cm'],[-.832,F,'8 cm']].map(([x,y,label])=>{
     const cap=rig()
     vector([x,B,.162],[x,y,.162],orange,cap)
     fixed(label,x+(x<0?-.586:.211),(B+y)*.5,.183,1.248,.328,warm,cap,'#fffdf3')
     return cap
   })
   const mark=plaque('层析纸',[0,4.966,0],hi)
   return steps(guide[k],n=>{guides.forEach((q,j)=>q.visible=n>j);mark.set(['同一起点','斑点中心','Rf = d / D'][n])},{extent:[[0,5.437,0]],view:[.09,.145,1]})
 }
 return station(d,guide[k],(g,i,L)=>{
   const {beaker,bulb,granules,dish,therm,electronic,glass,level,bubbles}=L
   const P=(id,x,y,z,size=1)=>piece(id,x,y,z,size,0,g)
   if(k===67){
     const tag=['32.5 g','82.5 g','40.0 g'][i]
     electronic(g,0,0,0,tag,true,1.278)
     const target=beaker(g,0,0,0,1.034,2.233,i===1?.573:0)
     if(i===2)granules(target,56,.78,.267,.098,0xe8eff9,'cube')
     return tag
   }
   if(k===75){
     P('island',0,0,0)
     for(let j=0;j<2;j++){
       const x=(j-.5)*2.413
       const tube=beaker(g,x,0,0,.672,3.493,j?.693:.386,clear,'',12)
       disk(.683,.101,steel,0,3.521,0,tube)
       fixed(j?'O₂':'H₂',0,2.902,.749,.916,.387,j?oxide:hi,tube,'#eff9ff')
       fixed(j?'＋':'−',0,.354,.742,.572,.44,'#fff',tube,j?'#be4138':'#104d8e')
       bubbles(tube,8,.287,j?2.29:1.187,.149)
     }
     return ['水的分解','V(H₂) : V(O₂) = 2 : 1','相对分子质量 · 2 和 32'][i]
   }
   if(k===59){
    if(!i){
       electronic(g,0,0,0,'12.5 g')
       const pan=dish(g,0,.183,0,.912)
       granules(pan,49,.824,.331,.1,chalk,'cube')
    }else if(i===1){
       P('pedestal',0,0,0)
       const jar=beaker(g,0,.213,0,.532,3.235,.594,clear,'',27)
       fixed('mL',0,2.952,.596,.666,.313,textInk,jar)
    }else{
       beaker(g,0,0,0,.987,2.221,.667)
       therm(g,0,.606,0,'38°C',1.619)
    }
    return ['电子天平','量筒','温度计'][i]
   }
   if(k===43&&i===2){
     molecule(d,'water',g)
     return {title:'H₂O',legend:legend(['H','O'])}
   }
   if(k===60&&i===2){
     P('island',0,0,0)
     for(let s of [-1,1]){
       const a=beaker(g,s*1.595,0,0,1.101,2.674,.661,s<0?purple:0xdccbf4,s<0?'吸附前':'吸附后')
       if(s===1)granules(a,26,.878,.34,.087,black)
     }
     return '活性炭吸附'
   }
   if(k===68&&!i||k===76&&!i){
     P('sampleTray',0,0,0,1.135)
     const a=beaker(g,0,.019,0,1.016,2.214,.731,k===68?0xb78252:clear,k===68?'泥沙与盐水':'盐水')
     if(k===68){granules(a,41,.898,.297,.122,iron);bubbles(a,19,.897,1.32,.121,tan,true)}
     return k===68?'浑浊混合物':'食盐已溶解'
   }
   const kind=k===76?'distill':k===177?'separate':k===64?'pipette':k===63?i===1?'distill':'separate':k===68?i===1?'filter':'evaporate':i===0?'filter':k===43?'distill':'evaporate'
   separation(d,g,L,kind,i)
   return (k===76?['盐水','水蒸气通过冷凝管','收集冷凝水']:k===177?['两种溶剂','色素富集','分层后观察']:k===64?['耗酸体积偏大','耗酸体积偏小','仅加蒸馏水']:k===68?['原液','去除泥沙','蒸发滤液']:k===43?['漏斗与滤液','蒸馏模型','水分子']:k===63?['分液漏斗','蒸馏','溶剂萃取']:['过滤','蒸发结晶','吸附'])[i]
 },{pitch:.218,yaw:-.143})
}

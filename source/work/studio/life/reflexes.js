import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {flatPart} from './slide.js'
import {linePlot} from '../physical/motion.js'
export async function reflexes(c,k){if([22,23,24,53,54,58,115,179,180,181].includes(k))return signal(c,k)
 return response(c,k)}

function brain(d,g){
 return ['cerebrum','cerebellum','stem'].map((name,i)=>d.piece(name,0,0,0,1,0,g))
}
function switchFocus(d,s,parts,marks,labels,opts={}){
 const {steps,plaque,root}=d
 const links=parts.map(a=>[a].flat())
 const ref=plaque(labels[0],marks[0],oxide,opts.frame||root)
 ref.userData.offset=[-.177,-.158]
 const pin=d.ball(opts.size??.079,amber,...marks[0],opts.frame||root,{emissive:0xffb321,emissiveIntensity:.279})
 const {size,frame,glow,change,...rest}=opts
 return steps(s,i=>{
   links.forEach((a,t)=>a.forEach(o=>o.traverse(m=>{
    if(m.isMesh&&m.material.emissive)m.material.emissive.setHex(i===t?0x65250c:0)
   })))
   pin.position.fromArray(marks[i])
   ref.userData.offset=opts.offsets?.[i]??[marks[i][0]>0?.144:-.14,marks[i][1]>.11?-.112:.131]
   ref.set(labels[i],marks[i]);change?.(i)
 },{indexed:!!d.c.m.unit,links,...rest})
}
async function signal(c,k){
 const d=await desk(c,'sensory organs'+(k===22?' vision':''))
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===53){
    const a=brain(d,root)
    return switchFocus(d,'语言加工 阅读理解涉及大脑皮层的多个区域。|协调运动 运动时需要不断协调骨骼肌的活动。|基本节律 脑干中有调节呼吸等活动的中枢。',a,[[-.699,.716,.992],[1.174,-.478,.734],[.392,-1.097,.246]],['大脑','小脑','脑干'],{view:[-.23,.104,1],extent:[[0,1.931,0],[0,-1.943,0]]})
 }
 if(k===23){
   const ear=piece('pinna'),canal=piece('canal'),drum=piece('eardrum'),ossicles=piece('ossicles'),snail=piece('cochlea')
   const hits=range(3,j=>hoop(.139+j*.046,.021,blue,-1.588+.312*j,.017,.096,true).rotation.y=1.439)
   return switchFocus(d,'鼓膜 声波沿外耳道到达鼓膜，引起振动。|听小骨 锤骨、砧骨、镫骨依次传递振动。|耳蜗 机械刺激在这里转换为神经信号。',[drum,ossicles,snail],[[-.53,.087,.161],[.071,.471,.132],[1.303,-.189,.376]],['鼓膜','听小骨','耳蜗'],{view:[-.116,.161,1],size:.061,extent:[[0,1.791,0],[0,-1.798,0]],tween(i,f,t){
      drum.position.x=(i===0?.033:.014)*sin(42*t)*(1-t);ossicles.rotation.z=(i===1?.048:.013)*sin(37*t)*(1-t)
   }})
 }
 if(k===22){
   const o=rig(-2.057,0,0)
   const retina=piece('retina',0,0,0,1,0,o);retina.material.side=T.DoubleSide
   const lens=piece('crystal',0,0,0,1,0,o)
   for(let n of ['cornea','ciliary','opticNerve'])piece(n,0,0,0,1,0,o)
   const b=rig(2.287,.24,0,.705),parts=brain(d,b)
   for(let s of [-1,1])rod([-2.797,s*.439,0],[-2.07,s*.414,.204],.018,amber)
   for(let s of [-1,1])rod([-2.07,s*.414,.196],[.025,.017,.067],.018,amber)
   const route=tube([[1.069,-.862,0],[1.217,-.892,0],[1.769,-.254,.343],[2.763,-.073,.391],[3.163,.218,.386]],.042,orange)
   return switchFocus(d,'调节 晶状体的曲度能够改变。|感光 视网膜感受光刺激。|形成视觉 神经信号到达大脑皮层相关区域。',[lens,retina,parts],[[-2.067,0,.526],[.027,.133,.367],[3.178,.316,.483]],['晶状体','视网膜','大脑皮层'],{view:[.124,.159,1],extent:[[0,1.855,0],[0,-1.819,0]],tween(i,f,t){
     lens.scale.x=1+(i===0?.416:0)*sin(t*PI);route.material.emissive.setHex(i===2?0x983f05:0)
   }})
 }
 if(k===24||k===115){
   const top=piece('upper')
   const fore=rig();piece('forearm',0,0,0,1,0,fore)
   const elbow=ball(.303,0x88bec4,0,0,0,root,ghost(.51))
   const muscle=oval(d,root,.474,1.506,.111,.217,.724,.278,0xcf4640)
   const u=rod([0,2,0],[0,1,0],.038,0xbc603d)
   const l=rod([0,0,0],[0,1,0],.049,0xc77658)
   const opposite=oval(d,root,-.226,1.267,0,.183,1.003,.204,0xb8433a)
   const title=plaque('前臂',[1.425,0,.209])
   title.userData.offset=[-.103,.137]
   const labels=k===24?['前臂骨','肘关节','肱二头肌']:['关节面','滑液','屈伸运动']
   const positions=[[1.639,0,.165],[-.161,.076,.228],[.32,1.226,.238]]
   const change=(t,i)=>{
     const a=t*degree
     fore.rotation.z=a
     const lower=[.618*cos(a),.618*sin(a),.179],upper=[.233,2.336,.168]
     const start=between(lower,upper,.22),end=between(lower,upper,.864)
     const dx=end[0]-start[0],dy=end[1]-start[1]
     muscle.position.fromArray(between(start,end))
     muscle.rotation.z=-atan2(dx,dy);muscle.scale.set(.198+.074*sin(a),hypot(dx,dy)*.56,.217+.057*cos(a))
     segment(u,upper,end);segment(l,lower,start)
     const p=k===24?i===0?[1.54*cos(a),1.54*sin(a),.104]:positions[i]:i===2?[1.081*cos(a),1.081*sin(a),0]:[-.061,.132,.285]
     title.set(labels[i],p)
   }
   const angles=k===24?[1,18,51]:[19,32,-31]
   return steps(k===24?'前臂骨 骨在运动中起杠杆作用。|肘关节 看前臂绕什么位置转动。|屈肘 观察屈肘时肱二头肌的形态变化。':'关节面 关节软骨覆盖相对运动的骨面。|关节腔 腔内少量滑液有润滑作用。|活动 屈伸运动时，观察两骨相对位置。',i=>{
    elbow.material.opacity=(i===1?.865:.365)
   },{indexed:k===24,view:[-.192,.213,1],extent:[[-.77,k===24?-.569:-1.657,0],[2.992,2.644,.32]],links:k===24?[fore,elbow,muscle]:[top,elbow,fore],ms:.8,tween(i,f,t){change(angles[f]*(1-t)+angles[i]*t,i)}})
 }
 if(k===58)return showcase(d,'信号起点 下丘脑的渗透压感受器感受变化。|信号释放 激素由垂体后叶释放入血。|作用部位 水分在肾小管和集合管的重吸收增加。',(g,i)=>{
   if(i===2){
    piece('nephron',-1.425,.434,0,.761,.13,g)
    tube([[-.841,.156,0],[-.424,.712,0],[-.071,.617,0],[.033,-1.168,0],[.551,-1.108,0],[.738,.727,0],[1.323,.527,0],[1.878,.947,0]],.102,amber,g)
    rod([1.813,1.194,0],[1.79,-1.381,0],.153,amber,g)
    rod([2.622,1.142,0],[2.606,-1.416,0],.137,red,g)
    for(let j=-1;j<=1;j++)vector([1.817,j*.616,.189],[2.46,j*.616,.163],blue,g,.029)
   }else{
    const b=rig();g.add(b)
    const a=brain(d,b);a[0].material.transparent=true;a[0].material.opacity=.297
    const gland=piece('pituitary',0,0,0,1,0,g)
    hoop(i?.249:.349,.036,orange,-.337,i?-.771:-.311,.682,true,g)
    flag(d,g,i?'垂体后叶':'下丘脑',-1.347,-1.184,.441,1.656)
   }
   return {title:['感受渗透压变化','抗利尿激素释放','促进水重吸收 · 局部示意'][i]}
 },{pitch:.061})
 return axon(d,k)
}
function axon(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const impulse=k===179
 if(impulse){
   const plot=linePlot(d,0,0,0,6.049,3.899,.021,.705)
   const {g,X,Y,sheet}=plot
   const values=[[0,-70],[.156,-70],[.298,-52],[.412,30],[.48,6],[.632,-78],[.831,-70],[1,-70]]
   const v=a=>(a+92)/130
   sheet([],[-70,0,30].map(t=>[v(t),t]),'时间','mV')
   tube(values.map(([x,a])=>[X(x),Y(v(a)),.079]),.033,blue,g,{},73)
   const point=ball(.092,orange,0,0,.124,g),read=flag(d,g,'',0,0,.164,1.716)
   const points=[1,2,3]
   return steps('静息 膜外为零，记录膜内的相对电位。|快速上升 这一阶段钠离子主要向膜内移动。|峰值 电位从负值变为正值，发生反极化。',j=>{
    const [x,a]=values[points[j]]
    point.position.set(X(x),Y(v(a)),.112)
    read.set(dig(a)+' mV');read.position.set(X(x)+1.12,Y(v(a))+(j===2?-.147:.346),.174)
   },{view:[0,.126,1]})
 }
 const syn=k===181,velocity=k===180
 const script=syn?'观察甲 甲侧可见内含递质的突触小泡。|跨越间隙 递质释放后到达突触后膜。|观察乙 乙侧的特定受体可以识别相应递质。':velocity?'测距 两处相距 6 cm，换成米。|计时 同一冲动先后通过两处，时间差 2 ms。|求速度 把 0.06 m 除以 0.002 s。':'接收 观察胞体周围较短的突起。|传导 沿较长突起将信号传至末梢。|交接 观察相邻神经元之间的狭小间隙。'
 return showcase(d,script,(g,i)=>{
   if(syn||!velocity&&i===2){
    piece('synapse',0,0,0,1,.163,g)
    flag(d,g,'甲',-1.31,.632,0,.631,oxide);flag(d,g,'乙',-1.31,-.543,0,.637,hi)
    const y=sy=>[.513,.037,-.085][sy]
    if(syn)range(14,j=>ball(.039,amber,.646*cos(j*2.39),y(i)+.061*sin(j),.751,g))
    vector([1.037,.48,.214],[1.037,-.563,.173],mint,g,.036)
    flag(d,g,'突触间隙',1.776,.015,.75,1.487)
   }else{
    if(!velocity)piece('neuron',-1.867,0,0,1,0,g)
    const start=velocity?-2.766:-1.632
    rod([start,.012,0],[2.191,.012,0],.078,orange,g)
    const n=velocity?9:7
    for(let j=0;j<n;j++)rod([start+.242+.522*j,0,0],[start+.664+.522*j,0,0],.157,0xffca70,g)
    for(let a=0;a<7;a++)tube([[2.012,.02,0],[2.452,.177*(a-3),.165*cos(a)],[2.884,.301*(a-3),.066*sin(a)]],.033,0xcb7d34,g)
    if(!velocity){
     if(i===0)hoop(1.362,.031,amber,-1.856,0,.163,true,g)
     else vector([-.986,.479,.164],[1.816,.479,.141],orange,g,.042)
    }else{
     broken([-2.13,.843,0],[1.831,.843,0],navy,g,.143,.022)
     for(let s of [-1,1]){
      const x=s===-1?-2.13:1.831
      rod([x,-.171,.131],[x,.996,.111],.047,s<0?blue:orange,g)
      flag(d,g,(s<0?'甲':'乙')+(i?s<0?' 0 ms':' 2 ms':''),x,-.688,0,1.372)
     }
     flag(d,g,'6 cm',-.161,1.264,0,1.532)
     if(i===2)flag(d,g,'30 m/s',-.168,-1.261,0,1.824,warm)
    }
   }
   return {title:(syn?['突触前膜','信号传递','突触后膜']:velocity?['传导距离','时间差','距离 ÷ 时间']:['树突与胞体','轴突与末梢','化学突触'])[i]}
 },{pitch:.169,yaw:.051})
}

async function response(c,k){
 const d=await desk(c,'organs organelle thorax sensory')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===113)return showcase(d,'直接刺激 进食时酸味可引起唾液分泌。|建立联系 在反复经历中，视觉信号与酸味联系。|新的信号 后来仅看到照片也出现分泌反应。',(g,i)=>{
   const plum=(o,x,y,s)=>{
    ball(s,0xa83134,x,y,0,o)
    rod([x,y+s*.831,0],[x+s*.238,y+s*1.392,0],s*.047,tan,o)
    oval(d,o,x+s*.431,y+s*1.249,0,.369*s,.161*s,.148*s,lime).rotation.z=.338
   }
   if(i===0||i===1)plum(g,-1.623,.136,.759)
   if(i!==0){
    const a=rig(i===1?.519:-1.561,.273,0,1,.241,g)
    brick(1.711,2.167,.122,white,0,0,-.11,.136,a)
    brick(1.573,1.764,.064,0xbcddeb,0,.138,0,.127,a)
    const p=rig(0,0,.115,1,0,a);p.scale.z=.097;plum(p,0,.029,.62)
   }
   if(i!==1){
    vector([-.617,.064,0],[.316,.064,0],orange,g,.041)
    for(let j=0;j<3;j++)oval(d,g,1.16+.379*j,.366*sin(j*2.41),0,.152,.228,.139,sky)
   }
   return {title:['酸味 · 唾液分泌','经验与记忆','照片引起的反应'][i]}
 },{pitch:.117})
 if(k===57)return showcase(d,'寒冷 多束骨骼肌活动会增加产热。|炎热 汗液蒸发带走热量。|体温稳定 观察产热和散热的动态关系。',(g,i)=>{
  if(i===0){
   for(let j=-2;j<=2;j++)piece('redFibre',.716*j,.091*cos(j*2.41),0,1,.294,g)
   for(let s of [-1,1])vector([2.488*s,-.961,0],[2.488*s,.981,.017],orange,g,.034)
  }
  if(i===1){
   brick(4.277,.684,1.244,0xf08e65,0,-.414,0,.174,g)
   range(14,j=>flatPart(d,'skinTile',g,(j-6.5)*.306,0,.317,.337))
   for(let j=-2;j<=2;j++){
     oval(d,g,j*.767,.223,.277,.206,.132,.187,sky)
     vector([j*.772,.497,.289],[j*.717,1.432,.211],blue,g,.027)
   }
  }
  if(i===2){
   disk(.774,.134,navy,0,-1.612,0,g);disk(.084,3.14,steel,0,0,0,g)
   rod([-2.056,.941,0],[2.076,.941,0],.069,brass,g)
   for(let s of [-1,1]){
    const x=1.814*s
    disk(.827,.126,brass,x,-.63,0,g)
    for(let sign of [-1,1])rod([x,.937,0],[x+sign*.757,-.572,0],.021,steel,g)
    ball(.421,s<0?orange:blue,x,-.142,0,g)
    flag(d,g,s<0?'产热':'散热',x,-1.138,0,1.476)
   }
  }
  return {title:['寒冷 · 骨骼肌颤抖','炎热 · 汗液蒸发','同一时段 · 热量收支'][i]}
 },{pitch:.193,yaw:.149})
 if(k===185)return showcase(d,'送达 观察相同信号分子到达两种细胞。|受体 比较两种细胞表面的受体。|响应 受体与相应激素结合后，靶细胞发生反应。',(g,i)=>{
   for(let s of [-1,1]){
    const x=1.394*s
    flatPart(d,'skinTile',g,x,-.349,0,2.116,.116)
    const col=i===2&&s<0?orange:mint
    if(s<0)wire([[x-.269,.873,.334],[x,.546,.338],[x+.268,.866,.337]],.088,col,g)
    const y=s===1?1.434:[1.474,1.294,.933][i]
    poly([[-.211,0],[0,-.23],[.21,0],[.22,.191],[-.211,.191]],.242,amber,x,y,.32,g)
    flag(d,g,s<0?'甲':'乙',x,-1.591,0,.847)
    if(i===2&&s===-1)hoop(.629,.036,orange,x,-.318,.817,true,g)
   }
   return {title:['激素随血液运输','识别相应受体','靶细胞反应'][i]}
 },{pitch:.162})
 if(k===182){
   const heart=await c.load('heart.glb')
   return showcase(d,'安静时 观察维持节律的心脏。|运动开始 交感神经活动增强，可使心率增加。|恢复期 观察心跳节律逐渐恢复。',(g,i)=>{
    illustrate(d,g,o=>o.add(heart.clone()),0,.356,0,3.661,2.733)
    const n=[3,6,4][i]
    const points=[]
    for(let j=0;j<n;j++)for(let [t,v]of [[0,0],[.164,.119],[.221,0],[.347,-.08],[.404,.474],[.512,-.184],[.548,.021],[.751,.101],[.869,.073],[.941,0]]){
      points.push([((j+t)/n-.5)*5.646,-1.601+v,.006])
    }
    wire(points,.017,red,g)
    return {title:['安静 · 脉冲间隔示意','短跑 · 单位时间搏动增多','恢复 · 节律变缓'][i]}
   })
 }
 const sugar=k===56
 return showcase(d,sugar?'进食后 胰岛素促进组织细胞摄取和利用葡萄糖。|两餐之间 胰高血糖素促进肝糖原分解。|负反馈 血糖回落，原来刺激分泌的信号减弱。':'调节轴 垂体分泌促甲状腺激素。|激素上升 甲状腺激素水平升高，反馈信号增强。|垂体反应 垂体的促甲状腺激素分泌量减少。',(g,i)=>{
   if(sugar){
    for(let n=0;n<[27,8,16][i];n++)ball(.061,amber,((n*.732)%1-.5)*5.034,-.932+.294*sin(n*2.414),.342,g)
    rod([-2.713,-.947,0],[2.777,-.947,0],.46,coral,g,ghost(.373))
    piece('pancreas',-1.428,.911,0,.774,.036,g)
    if(i===1)piece('liver',1.379,.147,0,1.172,.19,g)
    else range(3,j=>flatPart(d,'skinTile',g,1.06+.52*cos(j*2.13),.915+.471*sin(j*2.13),0,1.16))
    const a=i===1?-1:1
    vector([1.176,-.874*a,.411],[1.176,.672*a,.451],i===1?orange:mint,g,.044)

    if(i===2)vector([-.951,-.855,.713],[-1.118,.427,.523],mint,g,.022)
   }else{
    piece('pituitary',-1.231,.697,0,1.731,0,g)
    piece('thyroid',1.574,0,0,1.114,.169,g)
    flag(d,g,'垂体',-1.809,-1.317,0,1.197)
    flag(d,g,'甲状腺',1.568,-1.317,0,1.521)
    vector([-1.04,.331,.008],[.642,.331,.011],mint,g,i===2?.015:.051)
    if(i>0)vector([.671,-.419,.221],[-1.208,-.419,.231],red,g,.067)
    if(i===2)flag(d,g,'分泌减少',-.196,.924,.133,1.847,oxide)
   }
   return {title:(sugar?['餐后 · 血糖较高','空腹 · 血糖较低','维持相对稳定']:['促甲状腺激素','负反馈','垂体分泌变化'])[i]}
 },{pitch:.102,yaw:.169})
}
const coral=0xde726a

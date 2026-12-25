import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {flatPart} from './slide.js'
import {linePlot} from '../physical/motion.js'
// Conceptual diagrams only. Shapes represent signals, not organisms to scale.
export function antibody(d,g,x,y,z,s=1,c=blue,turn=0){
 const a=d.rig(x,y,z,s,0,g);a.rotation.z=turn
 d.rod([0,-.304,0],[0,.027,0],.074,c,a)
 for(let t of [-1,1]){
  d.rod([0,0,0],[.256*t,.267,0],.067,c,a)
  d.rod([.077*t,-.04,0],[.309*t,.205,0],.032,sky,a)
  d.rod([.203*t,.221,0],[.311*t,.328,0],.069,amber,a)
 }
 return a
}
function spore(d,g,x,y,z,s=1){
 const a=d.rig(x,y,z,s,0,g)
 d.ball(.536,amber,0,0,0,a)
 for(let j=0;j<44;j++){
   const t=j*2.398,f=(j-21.5)/22,r=sqrt(1-f*f)
   d.ball(.079,orange,.532*r*cos(t),.535*f,.532*r*sin(t),a)
 }
 return a
}
function lymph(d,g,x,y,z,s=1,col=0xb787d9){
 const a=d.rig(x,y,z,s,0,g)
 d.ball(.743,0x9bd5f7,0,0,0,a)
 oval(d,a,.079,.059,.352,.55,.54,.427,col)
 for(let j=0;j<16;j++){
   const t=j*2.398
   d.ball(.051,sky,.647*cos(t),.646*sin(t),.289,a)
 }
 return a
}
const script={
 59:'屏障 体表能把机体内外分开。|清除衰老细胞 识别体内不再正常工作的细胞。|免疫监视 观察异常细胞与周围细胞的差异。',
 60:'浆细胞 大量分泌抗体。|细胞毒性 T 细胞 与特定靶细胞接触。|记忆细胞 再次遇到同一抗原时更快地应答。',
 118:'甲 资料中的患病者能够排出病原体。|乙 病原体本身与携带它的个体不同。|对比 区分传染源与病原体这两个概念。',
 119:'完整皮肤 多种外来物质都受阻挡。|抗体结合 观察抗体识别的特定位置。|对比 判断反应是否针对特定抗原。',
 187:'分泌抗体 观察浆细胞周围的 Y 形分子。|结合抗原 抗体能特异性结合相应抗原。|区分 观察可溶性抗体和细胞直接接触的区别。',
 189:'自身组织 观察免疫系统反应的对象。|外来花粉 另一份资料中，反应对象来自外界。|比较 区分反应对象和反应强度。',
 212:'识别位置 观察抗原表面的不同决定簇。|一种抗体 多个相同抗体识别相同结构。|其他位置 比较未被这种抗体识别的决定簇。'
}
export async function defense(c,k){
 const d=await desk(c,'organelle')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===188){
   const {X,Y,sheet,g}=linePlot(d,0,0,0,6.556,3.711)
   const f=(x,i)=>x<=i?.648:0
   const y=(x,i)=>{
     const w=max(0,(x-(i?.538:.1))/(i?.085:.136))
     return (i?.824:.296)*w*w*exp(2*(1-w))
   }
   sheet([[.067,'初次'],[.52,'再次']],[],'时间','抗体')
   const curves=range(2,j=>tube(range(91,l=>{const x=(j?.519:.071)+l*.0049;return [X(x),Y(.038+y(x,j)),.055]}),.033,j?mint:blue,g,{},90))
   for(let x of [.067,.52])vector([X(x),Y(.304),0],[X(x),Y(.038),.073],orange,g,.029)
   const mark=ball(.091,amber,0,0,.094,g)
   return steps('初次接触 先观察第一次应答的峰值与出现时间。|再次接触 第二次应答来得更快，峰值也更高。|比较 记忆细胞参与再次应答，曲线只表示趋势。',i=>{
     curves[1].visible=i>0;mark.visible=i!==2
     mark.position.set(X(i?.623:.236),Y(.038+(i?.824:.296)),.094)
   },{view:[.049,.087,1]})
 }
 const skin=o=>{
   brick(4.832,.379,.892,0xe88364,0,-.618,0,.088,o)
   for(let n=0;n<8;n++)flatPart(d,'skinTile',o,(n-3.5)*.604,-.134,.024,.633)
   for(let j=0;j<4;j++){
    let x=(j-1.5)*1.116
    if(j%2)ball(.169,violet,x,1.195,0,o)
    else spore(d,o,x,1.173,0,.311)
    vector([x,.946,0],[x,.452,0],steel,o,.024)
   }
 }
 const antibodyScene=(o,mode=1)=>{
    const core=ball(.922,0xe99572,0,0,0,o)
    for(let j=0;j<9;j++){
     const a=j*2*PI/9,g0=rig(0,0,0,1,0,o)
     g0.rotation.z=a
     if(j%3===0){
       ball(.167,amber,0,.941,0,g0)
       if(mode)antibody(d,g0,.241,1.424,0,1.029,blue,PI)
     }else if(j%3===1)brick(.264,.291,.274,mint,0,.966,0,.032,g0)
     else mesh(new T.OctahedronGeometry(.213),violet,0,.978,0,g0)
     if(mode===2&&j%3!==0)hoop(.264,.025,0x6770cb,0,.989,0,true,g0)
    }
 }
 const secretion=o=>{
   lymph(d,o,-1.593,0,0,1.255)
   for(let l=0;l<7;l++)antibody(d,o,.064+.308*l,1.037*sin(2.39*l),.247*sin(.719*l),.817+.173*sin(l),blue,.661*sin(l*2.817))
 }
 const contact=o=>{
   lymph(d,o,-.898,.116,0,1,0x774dbc)
   const tgt=flatPart(d,'skinTile',o,.542,0,0,1.841,.121)
   for(let l=0;l<5;l++)ball(.056,orange,-.126,.49*sin(l*2.4),.293,o)
 }
 const stand=o=>{
   ball(.407,0xd8976d,0,.944,0,o)
   const g=brick(1.149,1.279,.624,0x3288cc,0,-.197,0,.203,o)
   for(let s of [-1,1]){
    rod([s*.591,.284,0],[s*.739,-.65,.048],.138,0xe6b081,o)
    brick(.407,.997,.471,navy,s*.26,-1.234,0,.127,o)
   }
 }
 const shapes=o=>{range(6,l=>mesh(new T.IcosahedronGeometry(.241,0),orange,.732*cos(2.4*l),.586*sin(2.4*l),.27*cos(4.1*l),o,{flatShading:true}))}
 if(k===118)return museum(d,script[k],[['甲 · 患病者',[stand]],['乙 · 病原体符号',[shapes]],['教材概念对照',[stand,'甲'],[shapes,'乙']]],{bed:false})
 if(k===119)return museum(d,script[k],[['体表屏障',[skin]],['针对特定抗原',[o=>antibodyScene(o)]],['识别范围对照',[skin,'皮肤'],[o=>antibodyScene(o),'抗体结合']]],{bed:false})
 if(k===189)return museum(d,script[k],[['甲 · 自身组织',[contact]],['乙 · 外来花粉',[o=>spore(d,o,0,0,0,1.33)]],['反应对象',[contact,'自体细胞'],[o=>spore(d,o,0,0,0,1.33),'花粉']]],{bed:false})
 if(k===187)return museum(d,script[k],[['浆细胞 · 抗体分泌',[secretion]],['抗原与抗体结合',[o=>antibodyScene(o)]],['比较主要结果',[secretion,'分泌抗体'],[contact,'接触靶细胞']]],{bed:false})
 return showcase(d,script[k].replace('细胞毒性 T 细胞','细胞毒性T细胞'),(g,i)=>{
   if(k===212){
    antibodyScene(g,i)
    return {title:['抗原表面','同一类决定簇','比较其他结构'][i],legend:[['识别部位',amber],['抗体',blue]]}
   }
   if(k===60){
    if(i===0)secretion(g)
    if(i===1)contact(g)
    if(i===2){
     lymph(d,g,-1.623,.164,0,1.11)
     for(let a=-1;a<=1;a++)lymph(d,g,1.192+.488*cos(a*2.4),.969*a,0,.601)
     vector([-.644,.123,0],[.526,.113,0],mint,g,.046)
    }
    return {title:['体液免疫','细胞免疫','再次应答'][i]}
   }
   if(i===0)skin(g)
   else{
    piece('phagocyte',-1.451,.109,0,1.155,.081,g)
    for(let j=0;j<3;j++){
      const ob=flatPart(d,'skinTile',g,1.021+.754*cos(j*2.094),.791*sin(j*2.094),0,1.214)
      if(j===1)ob.material.color.setHex(i===1?0x9e8a93:0x8d75cc)
    }
    hoop(.721,.039,i===1?steel:orange,.638,.694,.342,true,g)
   }
   return {title:['免疫防御','免疫自稳','免疫监视'][i]}
 },{pitch:.162,yaw:.114})
}

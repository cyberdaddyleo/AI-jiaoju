import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
const pages={
 17:'入春 雨季之前，季节性积雪消融。|盛夏 高山冰川和积雪融水补给增加。|雨季 强降水后，河流流量较快增加。',
 18:'蒸发强 水分减少但盐分留下，盐度上升。|河口 大量淡水汇入，表层盐度降低。|结冰 海冰排出部分盐分，邻近海水盐度升高。',
 19:'大西洋 来自较低纬度的暖流输送热量。|秘鲁外海 上升流把深层营养盐带到表层。|北海道 冷暖海水交汇，饵料较丰富。',
 20:'沿纬度 从低纬向高纬，热量条件不同。|沿海往内陆 观察水分变化与植被差异。|山麓往山顶 随海拔上升，温度和水分条件变化。',
 125:'看水位 河流水面高于两岸潜水面。|看河床 这里假设河床可以透水。|判断方向 水从高水位侧流向低水位侧。',
 126:'入湖 流量代表单位时间流过的水量。|出湖 出湖流量暂时较小。|蓄水 入湖大于出湖，湖中储水增加。',
 127:'冬季 山地以积雪形式暂时贮水。|春季 气温回升，积雪消融。|春汛 降水很少时仍可能有融雪补给。',
 128:'同温同压 取相同体积的两份海水。|盐度差异 乙中溶解的盐分较多。|密度 相同体积，质量较大者密度较大。',
 129:'表层 离岸输送使近岸表层水减少。|深层 深处的海水上升补充表层。|渔场 营养盐促进浮游植物生长，饵料增加。',
 130:'常态 暖水较集中在赤道西太平洋。|异常增暖 赤道中东太平洋出现正海温异常。|范围与时间 这里强调大范围和持续性，不能只看一点。',
 132:'降水 雨水从土壤表层下渗。|迁移 易溶物质随水向下移动。|淋溶 在通气排水良好的坡地，上层出现物质损失。',
 133:'山麓 海拔较低，森林分布。|中部 观察森林上界和草甸带。|山顶 气温更低，出现冰雪带。',
 134:'覆被良好 植被及枯枝落叶拦截部分雨水。|植被减少 降雨条件相同，裸地径流增多。|泥沙 暴雨冲刷使泥沙更易进入河道。'
}
export async function waters(c,k){
 const d=await desk(c,'expedition husbandry harbour district instrument')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=pages[k]
 if(k===17||k===127||k===134)return stream(d,k,script)
 if(k===20||k===133)return timber(d,k,script)
 if(k===18||k===128||k===129||k===19||k===130)return sea(d,k,script)
 if(k===126)return showcase(d,script,(g,i)=>{
   const lake=relief(d,g,(x,z)=>.227-.659*hill(x,z,1.154,1.411)-.422*hill(0,z-.21*sin(2*x),1,.419),{water:i===2?.129:-.041,bed:-.915})
   for(let j=0;j<14;j++){
     const x=(j%7-3)*.723,z=j%2?1.224:-1.276
     place(d,g,lake,'larch',x,z,.325+.152*cos(j))
   }
   for(let s of [-1,1]){
     if(s===1&&!i)continue
     const x=s*1.885
     vector([x-.906,.317,0],[x+.907,.317,0],s===1?blue:mint,g,s===1?.046:.081)
     flag(d,g,s===1?'出  60':'入  100',x,.949,0,1.63)
   }
   if(i===2)vector([0,.239,0],[0,1.144,0],orange,g,.046)
   return {title:['流量示例 · m³/s','入湖流量 > 出湖流量','蓄水量增速 40 m³/s'][i]}
 },{pitch:.577})
 if(k===132)return showcase(d,script,(g,i)=>{
    const H=x=>1.216-.201*x
    section(d,g,H,{depth:2.343,base:-1.166,levels:[0xdda167,0xd88544,0xb97231,0x84522f]})
    for(let j=0;j<10;j++){
      const x=2.602*cos(2.441*j)
      piece('bushes',x,H(x),-.76+.348*(j%4),.367,0,g)
    }
    showers(d,g,.028,2.871,0,1.202,18)
    for(let j=0;j<6;j++){
     const x=(j-2.5)*.932,y=H(x)
     vector([x,y+.126,1.241],[x+.07,y-.646-.237*i,1.241],blue,g,.037)
     for(let l=0;l<4;l++)ball(.062,amber,x+.162+.136*cos(j+l),y-.203-.171*l-.458*i,1.259,g)
    }
    return {title:'土壤剖面 · 物质迁移',legend:[['水',blue],['易溶物',amber]]}
 },{pitch:.266,yaw:.167})
 return showcase(d,script,(g,i)=>{
   const H=x=>1.216-1.589*ridge(x,.82,.23)
   section(d,g,H,{depth:2.312,base:-1.057,levels:[0x927354,0xb27f51,0xc39763,0xd3ad7b]})
   brick(1.448,.809,2.269,0x50b7db,0,.168,0,.067,g,ghost(.765))
   for(let s of [-1,1]){
    const a=rig(0,0,0,1,0,g)
    const t=range(35,j=>[s*(.332+j/34*2.629),-.034-.314*j/34,1.195])
    poly([...t.map(([x,y])=>[x,y]),[2.961*s,-1.016],[.332*s,-1.016]],.017,blue,0,0,1.183,a,ghost(.637))
    tube(t,.027,0x2563b8,a)
    piece('larch',s*2.319,1.213,-.524,1.043,.052,g)
    if(i)for(let j=0;j<10;j++)ball(.066,tan,s*(.266+.093*j),H(.266+.093*j)-.067,1.192,g)
    if(i===2)vector([s*.221,.29,1.297],[s*1.981,-.544,1.297],white,g,.049)
    flag(d,g,'潜水面',s*2.265,.056,1.277,1.323)
   }
   flag(d,g,'河水',0,.998,1.216,1.171)
   return {title:'透水河床 · 两侧剖面示意'}
 },{pitch:.263})
}
function stream(d,k,script){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,script,(g,i)=>{
   const lost=k===134&&i,melting=k===127,ice=k===17&&i===1,rain=k===134||k===17&&i===2
   const high=ice?2.511:k===134?1.53:2.033
   const riverWidth=melting?[.048,.092,.162][i]:lost?.178:.097
   const bank=z=>.267*cos(z*1.984)
   const H=(x,z)=>.119+(high-.246*hill(x,0,2))*(1.79-z)/3.754+.39*sin(1.215*x)**2-.384*hill(x-bank(z),0,.487)+rough(x,z)
   const snow=rain?7:melting?[.548,1.236,1.654][i]:ice?1.476:1.313
   const rel=relief(d,g,H,{tone:(x,z,y)=>y>snow?white:y>1.636?granite:lost?0xb88846:meadow})
   if(ice)for(let j=0;j<12;j++){
      const z=-1.777+.063*j
      brick(.692-.026*j,.221,.276,0xb5def1,bank(z),H(bank(z),z)+.043,z,.064,g)
   }
   if(!lost)for(let j=0;j<(melting?12:20);j++){
     const x=cos(2.39*j)*1.116+(j%2?-1.641:1.656),z=1.49*sin(j*1.47)
     if(H(x,z)>snow)continue
     place(d,g,rel,'larch',x,z,.36+.205*cos(j*1.073),j)
   }
   const silt=lost&&i===2
   rel.plot(t=>{const z=rel.Y(t);return [bank(z),z]},riverWidth,silt?0xbd7d26:river,67,.111)
   if(silt)for(let j=0;j<34;j++){
     const z=rel.Y(j/35)
     ball(.039,sand,bank(z)+.143*cos(j),H(bank(z),z)+.289,z,g)
   }
   if(rain)showers(d,g,-.096,2.864,-.091,1.447,25)
   else if(!(melting&&i===0))solar(d,g,1.631,high+1.062,-1.172,.388)
   if(k===134)for(let s of [-1,1]){
     vector([s*1.376,1.631,.034],[s*.301,.554,1.277],silt?orange:blue,g,lost?.057:.027)
   }
   return {title:({17:['积雪融水','高山冰雪融水','雨水补给'],127:['季节性积雪','融雪','春季流量增大'],134:['完整林地','地表径流增强','含沙量上升']})[k][i]}
 },{pitch:.412,yaw:-.303})
}
function timber(d,k,script){
 return showcase(d,script,(g,i)=>{
   if(k===20&&i<2){
     for(let j=0;j<3;j++){
      const a=d.rig((j-1)*2.187,0,0,1,0,g)
      bed(d,a,2.104,2.911,i&&j===2?sand:!i&&j===2?white:meadow)
      if(!(i&&j===2))for(let b=0;b<7;b++){
         const x=.634*sin(b*2.399),z=1.177*cos(b*2.399)
         const kind=j===1&&i?'bushes':!j?(i?'greenTree':'palmTree'):j===1?'greenTree':'larch'
         if(i&&j===1){spray(d,a,x,0,z,.696,0x649331);spray(d,a,x*.751,0,.615*z,.592,0x398b29)}else d.piece(kind,x,0,z,.628+.195*cos(b*1.641),.361,a)
      }
      flag(d,a,(i?['森林','草原','荒漠']:['热带','温带','寒带'])[j],0,-.341,1.846,1.687).rotation.x=-.484
     }
     return {title:i?'沿海 → 内陆':'低纬度 → 高纬度'}
   }
   const f=relief(d,g,(x,z)=>.072+2.598*exp(-.612*hypot(x*.96,z*.717)**1.646)+rough(x,z)*.724,{h:4.186,tone:(x,z,y)=>y>1.982?white:y>1.591?granite:y>.88?0x9ab855:0x80a63c})
   for(let j=0;j<64;j++){
     const x=2.683*cos(j*2.401),z=1.941*sin(j*1.122)
     if(f.L(x,z)>.946)continue
     place(d,g,f,'larch',x,z,.337+.102*sin(j))
   }
   const j=k===20?2:i,x=[2.126,1.152,.467][j],p=f.at(x,0,.072)
   d.vector([x+.639,p[1]+.608,0],p,orange,g,.061)
   return {title:k===20?'高山垂直带谱':['山麓森林','山地草甸','高山冰雪'][j]}
 },{pitch:.446,yaw:-.167})
}
async function sea(d,k,script){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const {globe,mark,latCircle}=k===19||k===130?await sphere(d):{}
 return showcase(d,script,(g,i)=>{
   if(k===130||k===19&&i!==1){
     const eastAsia=i===2&&k===19
     const a=globe(g,k===130?-156:eastAsia?147:-27,k===130?0:eastAsia?41:48,1.799,0,0,0,null,true)
     if(k===130){
       latCircle(a,0,white)
       const x=i===0?152:-156
       for(let j=0;j<6;j++){
        const s=i===0?34:66
        const pts=range(42,n=>ll(x-s*.356+n*s/41+.21*j,(j-2.5)*(i===2?2.589:1.727)*sin(PI*n/41)+.254*sin(n*.819+j),1.575))
        tube(pts,.041,0xff6b19,a,ghost(.573,{emissive:0xff4607,emissiveIntensity:.896}))
       }
       return {title:['赤道西太平洋暖池 · 示意','中东部异常增暖','海温距平持续为正 · 示意'][i]}
     }
     const flow=(p,color)=>{
       const pts=p.map(q=>ll(...q,1.604));tube(pts.slice(0,-1),.031,color,a);vector(pts.at(-2),pts.at(-1),color,a,.043)
     }
     if(eastAsia){
       flow([[125,25],[134,32],[141,35],[144,40]],orange)
       flow([[164,52],[157,49],[151,45],[146,41]],0x5cdcf7)
       mark(a,145,41,amber)
     }else flow([[-67,36],[-54,41],[-36,46],[-24,52],[-12,57],[-2,64]],orange)
     return {title:eastAsia?'北海道附近 · 寒暖流交汇':'北大西洋暖流 · 流向示意'}
   }
   if(k===128){
     for(let j=0;j<2;j++){
       const x=(j-.5)*2.847
       vial(x,0,0,1.031,2.75,.814,sky,g,10)
       for(let n=0;n<(j&&i?26:12);n++)ball(.082,amber,x+.78*sin(2.39*n),.192+1.91*(n*7%23)/23,.644*cos(n*2.39),g)
       flag(d,g,['甲','乙'][j]+(i?'  '+(j?'较咸':'较淡'):''),x,-.495,.61,2.142)
     }
     return {title:'同温、同压、等体积 · 小球表示盐分'}
   }
   if(k===18){
     const w=5.412
     brick(w,1.686,2.882,0x3295c6,0,-.853,0,.122,g,ghost(.51))
     for(let j=0;j<48;j++)ball(.043,white,2.465*cos(j*2.49),-.167-1.332*(j*13%48)/48,1.314*sin(j*2.49),g)
     if(!i){
       solar(d,g,1.753,1.582,.082)
       for(let t=-2;t<=2;t++)vector([t*.816,-.071,0],[t*.816,.92,0],orange,g,.048)
     }
     if(i===1){
       for(let s of [-1,1])brick(2.154,.674,2.711,meadow,1.672*s,.059,-.021,.133,g)
       brick(1.178,.096,2.851,0x51d2dc,0,.194,0,.042,g)
       vector([0,.28,-1.302],[0,.28,1.312],blue,g,.053)
       flag(d,g,'淡水',0,.888,0,1.44)
     }
     if(i===2)for(let j=0;j<6;j++){
       brick(.793,.353,1.324,white,(j-2.5)*.853,.037,.44*cos(j),.108,g).rotation.y=.147*sin(j)
       vector([(j-2.5)*.853,-.166,.48],[(j-2.5)*.853,-1.156,.48],orange,g,.042)
     }
     return {title:['水汽逸出 · 盐分留下','河口 · 淡水注入','海冰形成 · 排出部分盐分'][i]}
   }
   const phase=k===19?2:i
   section(d,g,x=>x>2.496?.689:x>1.173?-1.918+(x-1.173)*1.969:-1.918,{depth:2.516,base:-2.414,shade:sand})
   flood(d,g,6.214,2.612,.317,-2.291)
   vector([1.696,.521,.518],[-2.571,.521,.518],white,g,.064)
   if(phase){
     const p=[[-1.938,-1.561,1.36],[.292,-1.583,1.36],[1.142,-1.022,1.36],[1.232,-.277,1.36]]
     tube(p,.053,0xffb536,g)
     vector(p.at(-1),[1.147,.234,1.36],amber,g,.061)
     for(let l=0;l<18;l++)ball(.059,amber,.821+.21*sin(l*2.4),-1.565+1.683*l/18,1.382,g)
   }
   if(phase===2)for(let j=0;j<4;j++)piece('coastFish',-1.782+j%2*1.121,-.568-.596*floor(j/2),1.385,.734-.061*j,-.148,g)
   return {title:['表层离岸流','深层海水上升','营养盐上涌 · 沿岸渔场'][phase]}
 },{pitch:k===18?.412:k===19||k===130?0:.248,yaw:k===18?.246:0})
}

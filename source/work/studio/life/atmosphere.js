import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {linePlot} from '../physical/motion.js'
import {sphere,ll} from './sphere.js'
import {sun} from './observatory.js'
const scripts={
 12:'午后 记录今天短时间内的天气现象。|多年资料 三十年的记录反映长期特点。|日较差 最高气温减去最低气温。',
 13:'南北对照 两个沿海站海拔接近，比较纬度。|沿海与内陆 同纬度同海拔，比较海陆热力差异。|山麓与山顶 海拔相差千米，常见气温差约 6 ℃。',
 14:'近地层 主要的天气现象出现在对流层。|向上 平流层中臭氧能吸收部分紫外线。|更高处 高层大气中的电离层影响无线电波。',
 15:'白天 云层反射一部分太阳短波辐射。|地表 地表受热后释放长波辐射。|夜晚 大气向地面的长波辐射影响地表降温。',
 16:'近赤道 信风汇聚，上升气流带来对流雨。|副热带 气流下沉，增温，云雨少。|中纬度西岸 盛行西风从海洋带来水汽。',
 70:'最低 负温度位于零刻度之下。|最高 标出同一天内两端读数。|求差 29 − (−2) 等于多少？',
 71:'同纬度 先比较一月陆地与海面的气温。|同温度 向赤道方向移动才达到相同温度。|等温线 北半球一月，陆地等温线向低纬弯曲。',
 73:'甲地 各月降水量都较大。|乙地 降水有明显季节变化。|比较 气温都高，主要区别是降水的安排。',
 74:'海边 海水升温降温较慢，气温年变化较小。|内陆 陆地升温降温较快，气温年变化较大。|年较差 比较最暖月和最冷月的均温之差。',
 75:'定方位 在水平面上认清北方与东方。|看飘向 风向袋向东南方伸展。|看来向 风向记的是空气吹来的方向。',
 116:'晴夜 比较地面向外与大气向下的长波辐射。|多云夜 大气向下的长波辐射通常更强。|对照 其他条件相同，哪种夜晚地面降温较快？',
 117:'相同气压差 同一幅图，相邻等压线差为 4 hPa。|距离 对照两边相邻等压线的间距。|单位距离 距离越小，同一压差对应的梯度越大。',
 118:'气压差 水平气压梯度力从高压指向低压。|地转偏向力 北半球向运动方向的右侧偏转。|稳定地转风 两力平衡，风向与平直等压线平行。',
 119:'谷底 靠近地面的气温是 3 ℃。|上方 高处空气更暖，呈现逆温。|扩散 暖空气在上，垂直对流不易发展。',
 121:'冬季 西风带向低纬移动。|夏季 气压带整体向北移。|大陆西岸 副热带高压控制，下沉气流不利于降水。',
 122:'南半球 先看由东南向西北吹的信风。|过赤道 跨越赤道后进入北半球。|南亚夏季 气流逐渐向右偏，转为西南风。',
 123:'地面 夜间城区通常比外围更暖。|空气上升 城区近地面暖空气上升。|补充气流 在理想条件下，近地面气流由郊区流向城区。',
 124:'白天 坡面比谷地同高度空气升温快。|沿坡气流 近地面的暖空气沿山坡上升。|夜间对照 坡面降温较快，近地面气流沿坡下滑。'
}
export function showers(d,g,x,y,z,r=.874,rain=0){
 const a=d.rig(x,y,z,r,0,g)
 d.piece('raincloud',0,0,0,1,0,a)
 for(let j=0;j<rain;j++){
   const x=.714*cos(2.4*j),z=.332*sin(2.4*j),y=-.36-1.088*(j*13%rain)/rain
   d.rod([x,y,z],[x-.051,y-.177,z],.02,blue,a)
 }
 return a
}
export const solar=(d,g,x,y,z,r=.417)=>{
 const s=sun(d.c,d,r,g);s.position.set(x,y,z);return s
}
function thermo(d,g,x,v){
 const {rig,rod,brick,disk,ball,fixed}=d
 const y=t=>.073*(t-14)
 brick(.917,3.61,.203,navy,x,0,0,.118,g)
 brick(.792,3.481,.135,0xf2faef,x,0,.057,.113,g)
 for(let j=-5;j<=35;j++){
   const r=j%5?.116:.197
   rod([x+.014,y(j),.148],[x+r,y(j),.148],.009,navy,g)
   if(j%10===0)fixed(String(j),x+.297,y(j),.16,.215,.195,textInk,g)
 }
 rod([x-.115,-1.416,.183],[x-.115,1.602,.183],.062,alloy,g)
 rod([x-.115,-1.416,.234],[x-.115,y(v),.234],.046,red,g)
 ball(.127,red,x-.115,-1.453,.215,g)
}
export async function atmosphere(c,k){
 const d=await desk(c,'instrument weatherkit expedition district orrery')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=scripts[k]
 const earth=[13,16,121,122].includes(k)?await sphere(d):{}
 const {globe,latCircle,mark,meridian}=earth
 if([70,12,13,73,74].includes(k))return showcase(d,script,(g,i)=>{
   if(k===12&&i<2){
    if(i===0){
     bed(d,g,5.59,2.426);piece('weatherStation',.606,.048,0,1.148,0,g);piece('windSock',1.547,.046,.477,.796,.37,g)
     piece('rainMeter',-.939,.017,.036,1.156,0,g);showers(d,g,-.985,2.211,0,1.096,18)
    }else piece('riviera',0,0,0,1,0,g)
    g.rotation.x=.371
    return {title:i?'三十年记录 · 夏季炎热少雨':'午后阵雨'}
   }
   if(k===13&&i!==1){
    if(!i){
      const a=globe(g,-5,32,1.794,0,0,0,null,true)
      for(let h of [12,56]){latCircle(a,h,amber,.023);mark(a,-7,h,red)}
      return {title:'低纬与高纬 · 沿海站示意'}
    }
    const f=relief(d,g,(x,z)=>.019+1.873*hill(x+.146,z,1.337,1.827),{tone:(x,z,y)=>y>1.465?0xdfdfcc:meadow})
    place(d,g,f,'weatherStation',-.141,0,.828)
    place(d,g,f,'weatherStation',2.189,.096,.83)
    vector([1.791,.183,-.13],[1.791,1.898,-.13],orange,g,.052)
    flag(d,g,'1 000 m',2.115,2.319,.051,1.796)
    g.rotation.x=.193
    return {title:'同一山坡 · 海拔差'}
   }
   if(k===70||k===12){
     const a=k===70?-2:19,b=k===70?29:31
     thermo(d,g,-.934,a)
     flag(d,g,a+' ℃',-2.192,.073*(a-14),.175,1.219,hi)
     if(i){
       thermo(d,g,.934,b);flag(d,g,b+' ℃',2.203,.073*(b-14),.175,1.217,warm)
     }
     if(i===2){
       for(let t of [a,b])broken([-.914,.073*(t-14),.302],[.914,.073*(t-14),.302],t===a?blue:orange,g,.121)
       vector([0,.073*(a-14)+.005,.377],[0,.073*(b-14)-.015,.377],mint,g,.042)
     }
     return {title:k===12?'同日最高与最低温':['最低温 −2 ℃','最高温 29 ℃','同一天 · 两个读数'][i]}
   }
   const rain=k===73,pair=k===13||i===2
   const data=rain?[[245,205,226,224,195,188,189,194,218,249,227,233],[12,21,56,103,152,167,213,162,147,49,26,16]]:[[9,8,11,14,17,20,23,24,22,18,14,10],[-8,-4,5,12,19,24,29,27,21,10,2,-5]]
   const plot=linePlot(d,0,0,0,6.361,3.568)
   const {X,Y,sheet,trace}=plot;g.add(plot.g)
   sheet(range(12,j=>[j/11,j+1]),range(5,j=>[j/4,rain?j*75:10*j-10]),'月',rain?'mm':'℃')
   for(let a=0;a<2;a++){
     if(!pair&&i!==a)continue
     const color=a?orange:blue
     if(rain){
       const width=pair?.176:.299
       data[a].forEach((v,j)=>{
         const h=Y(v/300)-Y(0)
         brick(width,h,.119,color,X(j/11)+(pair?(a-.5)*.199:0),Y(0)+h*.5,.106,.019,g)
       })
     }else{
       const coords=data[a].map((v,j)=>[j/11,(v+10)/40])
       trace(coords,color,.033)
       for(let [x,y]of coords)ball(.059,color,X(x),Y(y),.081,g)
     }
   }
   return {title:rain?'月降水量示例':'月均温示例',legend:[...[ [rain?'甲':'沿海',blue],[rain?'乙':'内陆',orange] ].filter((_,j)=>pair||j===i)]}
 })
 if(k===71||k===117||k===118||k===75)return winds(d,k,script)
 if(k===15||k===116||k===14)return energy(d,k,script)
 if(k===123||k===124||k===119)return valley(d,k,script)
 return showcase(d,script,(g,i)=>{
   const m=k===122,u=k===16,z=m?80:k===121?-2:6,a=globe(g,z,m?4:22,1.844,0,0,0,null,true)
   latCircle(a,0,white,.013)
   const arrow=(pts,c=orange)=>{
     const v=pts.map(([x,y])=>ll(x,y,1.637)),b=v.at(-2)
     tube(v.slice(0,-1),.02,c,a,{},38)
     vector(b,v.at(-1),c,a,.038)
   }
   if(m){
    for(let j=0;j<3;j++){
      const b=57+j*9
      arrow([[b+8,-24],[b+2,-11],[b,-3],[b,0],[b,3],[b+3,8],[b+10,13],[b+18,18]].slice(0,[4,6,8][i]),j===1?orange:0xffdb63)
    }
    return {title:['东南信风','越过赤道','夏季西南季风'][i]}
   }
   const phi=u?[0,30,49][i]:i?35:26
   latCircle(a,phi,amber,.031)
   if(u){
     if(!i){
       for(let s of [-1,1])for(let j of [-4,9,22])arrow([[j+9,23*s],[j+4,15*s],[j,9*s],[j-5,1*s]],0xffbb21)
       showers(d,a,-.43,0,1.822,.298)
     }
     if(i===1)for(let x of [-14,-2,10])vector(ll(x,30,2.106),ll(x,30,1.614),orange,a,.034)
   }
   if(u&&i===2||!u&&!i){
     for(let j of [37,44,51])arrow([[-43,j-7],[-28,j-2],[-17,j],[1,j+5]],amber)
   }
   if(!u&&i){
     mark(a,-7,35,red)
     for(let x of [-29,-17,2])vector(ll(x,34,2.129),ll(x,34,1.602),orange,a,.038)
   }
   return {title:(u?['赤道低气压带','副热带高气压带','中纬度盛行西风']:['北半球冬季 · 风带示意','北半球夏季 · 高压带北移','约 35°N · 副热带高压影响'])[i]}
 })
}
function winds(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
  const tilted=rig(0,0,0,1,0,g)
  if(k===75){
    bed(d,tilted,5.442,4.159,0xc8d694)
    piece('windSock',-.266,.061,-.08,1.521,-PI/4,tilted)
    for(let j=0;j<8;j++){
      const a=j*PI*.25
      const x=2.19*sin(a),z=-1.744*cos(a)
      rod([x*.891,.064,z*.89],[x,.064,z],.021,navy,tilted)
      fixed(['北','东北','东','东南','南','西南','西','西北'][j],x*1.091,.066,z*1.094,.752,.341,textInk,tilted,'#fffee9').rotation.x=-PI*.5
    }
    if(i)vector(i===2?[-1.276,.169,-1.224]:[-.122,.14,0],[1.298,.14,1.347],orange,tilted,.044)
    if(i===2)flag(d,tilted,'来向',-1.673,.351,-1.283,1.002,hi).rotation.x=-.996
    tilted.rotation.x=.931
    return {title:['定方向','向东南飘','西北风'][i]}
  }
  if(k===71){
   bed(d,tilted,6.416,4,0x83cdec)
   poly([[-1.142,1.998],[1.414,1.994],[1.696,1.313],[1.386,.334],[1.435,-.624],[.696,-1.486],[-.417,-1.244],[-1.054,-.765],[-1.358,.339],[-1.766,1.038]],.104,meadow,0,.056,0,tilted).rotation.x=-PI*.5
   for(let j=-1;j<=1;j++){
      const path=range(63,n=>{const x=(n/62-.5)*6.362;return [x,.168,j*.969-.346+.813*hill(x,0,1.331)]})
      if(i||!j){
       tube(path,.029,[blue,navy,orange][j+1],tilted)
       flag(d,tilted,(j*5+5)+' ℃',-2.566,.24,j*.969-.358,1.033).rotation.x=-1.384
      }
   }
   if(i!==1)broken([-3.04,.177,.087],[3.098,.177,.087],white,tilted,.186,.022)
   if(i)vector([0,.253,-.416],[0,.253,.442],orange,tilted,.039)
   north(d,tilted,2.483,.073,.284,0,1.117)
   tilted.rotation.x=1.311
   return {title:['北半球 · 一月','内陆同温线偏南','同纬度 · 内陆温度更低'][i]}
  }
  const parallel=k===118
  brick(6.186,3.881,.193,0xe1f1f7,0,0,-.073,.11,g)
  if(parallel){
    for(let l=0;l<4;l++){
     const y=1.469-l*1.001
     rod([-2.694,y,.084],[2.769,y,.084],.024,l<2?blue:orange,g)
     flag(d,g,String(1000+4*l),-2.225,y,.138,1.034)
    }
    const origin=[-.137,-.016,.129]
    ball(.102,navy,...origin,g)
    vector(origin,[-.137,1.46,.139],orange,g,.047)
    if(i)vector(origin,[-.137,-1.531,.139],blue,g,.047)
    if(i===2)vector(origin,[2.524,-.016,.132],mint,g,.062)
    flag(d,g,'低压侧',1.937,1.461,.142,1.586)
    flag(d,g,'高压侧',1.937,-1.537,.139,1.586)
    return {title:'北半球 · hPa',legend:[['梯度力',orange],['偏向力',blue],['风',mint]].slice(0,i+1)}
  }
  for(let j=0;j<5;j++){
    const X=(j-2)*1.13
    const x=t=>X*(.672-.364*t)
    tube(range(39,n=>[x(n/19-1),n/38*3.547-1.762,.063]),.026,blue,g)
    fixed(String(1004+4*j),x(-.146),-.193,.136,.786,.351,hi,g,'#fffdf5')
  }
  if(i)for(let t of [-1,1]){
    const y=.994*t
    if(i===1)rod([xpos(-1,t),y,.126],[xpos(0,t),y,.126],.052,orange,g)
    else vector([.146,y,.126],[-(t===1?1.342:.566),y,.126],orange,g,.047)
  }
  function xpos(n,t){return n*1.13*(.672-.364*t*.564)}
  return {title:'相邻等压线相差 4 hPa · 上方较密'}
 })
}
function energy(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
   if(k===14){
     const A=rig(0,0,0,1,0,g)
     const labels=['对流层','平流层','高层大气']
     for(let j=0;j<3;j++){
       brick(5.634,1.065,1.941,[0x83cdf0,0x67a7ed,0x215698][j],0,.673+j*1.173,0,.102,A,ghost(i===j?.819:.285))
       flag(d,A,labels[j],1.661,.733+j*1.177,1.098,1.674,i===j?warm:hi)
     }
     bed(d,A,5.636,1.984);piece('farmstead',-.992,.034,.566,.302,0,A)
     showers(d,A,-.178,1.002,1.176,.421,5)
     piece('jetliner',-.841,1.655,.655,.396,.177,A)
     if(i===1)for(let j=0;j<3;j++)vector([-1.817+j*.693,3.753,1.149],[-1.213+j*.693,2.281,1.142],amber,A,.034)
     if(i===2)wire([[-2.122,.436,1.433],[-.486,3.469,1.442],[.993,.212,1.436]],.042,amber,A)
     return {title:'大气垂直分层 · 厚度示意'}
   }
   const sunlight=k===15&&i<2
   const double=k===116&&i===2
   for(let j=0;j<(double?2:1);j++){
     const cloud=k===15?i!==1:double?j===1:i===1
     const a=rig(double?(2*j-1)*2.431:0,0,0,1,0,g)
     bed(d,a,4.551,2.871,0x91b652)
     piece('farmstead',1.278,.027,.216,.615,.373,a)
     piece('larch',-1.656,.027,-.346,.707,0,a)
     if(cloud)showers(d,a,-.07,2.697,0,1.224)
     if(sunlight){
       solar(d,a,-1.721,3.967,0,.469)
       vector([-1.339,3.686,0],[i===1?-.713:-.531,i===1?.143:2.769,.091],amber,a,.043)
       if(i===0)vector([-.352,2.838,.488],[.867,3.956,.183],amber,a,.046)
     }
     if(!sunlight||i===1)for(let b=0;b<3;b++)
      vector([-.996+b*.287,.182,.56],[-.996+b*.287,2.422,.56],orange,a,.036)
     if(!sunlight){
       for(let b=0;b<(cloud?3:1);b++)vector([-.044+b*.251,2.29,.586],[-.044+b*.251,.234,.586],pink,a,.047)
       flag(d,a,cloud?'多云夜':'晴夜',1.543,1.697,.56,1.261)
     }
   }
   return {title:k===15?['云层反射','地面长波辐射','大气逆辐射'][i]:'地表与大气 · 长波示意',legend:!sunlight?[['向上',orange],['向下',pink]]:[]}
 },{pitch:.303,yaw:k===14?.119:0})
}
function valley(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
    const urban=k===123,warmth=k===119
    if(urban){
      bed(d,g,6.504,2.901)
      brick(2.379,.087,2.757,alloy,0,.046,0,.05,g)
      piece('metropolis',0,.09,0,.789,-.023,g)
      for(let a of [-1,1])piece('farmstead',a*2.378,.045,-.061,.582,.336*a,g)
      if(i)for(let a of [-1,1])vector([.465*a,1.621,.45],[.465*a,3.149,.45],orange,g,.062)
      if(i===2)for(let a of [-1,1])vector([2.579*a,.528,1.363],[.596*a,.528,1.363],blue,g,.057)
      if(!i)for(let j of [-1,0,1])flag(d,g,j?'较凉':'较暖',j*2.304,j?1.477:2.484,0,1.413,j?hi:warm)
    }else{
      const H=x=>1.928-1.826*ridge(x,1.859,.366)
      section(d,g,H,{depth:2.253,base:-.363,shade:meadow})
      if(warmth){
       if(i>0)brick(5.899,.369,2.154,orange,0,2.291,0,.071,g,ghost(.318))
       piece('camp',-.29,.155,0,.918,.186,g)
       flag(d,g,'3 ℃',.947,.673,.893,1.132,hi)
       if(i)flag(d,g,'7 ℃  ·  +200 m',.615,2.339,1.161,2.603,warm)
       if(i===2){
         vector([-.816,.435,1.052],[-.816,2.043,1.052],steel,g,.038)
         rod([-1.294,2.075,1.042],[-.308,2.075,1.042],.055,red,g)
         for(let j=0;j<37;j++)ball(.052,steel,.673*sin(j*2.4)-.589,.921+.456*cos(j),.778+.218*cos(j*2.4),g,ghost(.667))
       }
      }else{
       if(i!==2)solar(d,g,.142,2.438,0,.467)
       if(i)for(let s of [-1,1]){
        const start=[s*.844,.601,.114],end=[2.696*s,2.235,.114]
        vector(i===1?start:end,i===1?end:start,i===1?orange:blue,g,.066)
       }
       for(let s of [-1,1])piece('larch',2.615*s,H(2.615),-.738,.438,0,g)
      }
    }
    return {title:urban?['夜间城市热岛','城区暖空气上升','郊区 → 城区'][i]:warmth?['近地面低温','上暖下冷','垂直混合受限'][i]:['坡面受热','白昼 · 谷风','夜间 · 山风'][i]}
 },{pitch:.231,yaw:urbanView(k)})
}
const urbanView=k=>k===123?.115:.016

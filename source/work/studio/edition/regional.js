import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function regional(ctx){
 const {id,parts,T,params,refresh}=ctx,r=rig(ctx),actions=[]
 const {V,front,move,linear,extend,go,up,right,turn,active,show,bind,spin}=r
 const pi=Math.PI,rad=pi/180,clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(x,y,f)=>x+f*(y-x)
 const visit=(i,fn,kind)=>parts[i].pivot.children.filter(n=>n.isMesh&&(!kind||n.material.userData.kind===kind)).forEach(fn)
 function thin(i,a,kind='ice',solid=false){
  visit(i,o=>{
   o.castShadow=false
   o.userData.pickLayer=1
   const mat=o.material
   Object.assign(mat,{transparent:true,opacity:a,side:solid?T.FrontSide:T.DoubleSide,roughness:.26,depthWrite:false})
   mat.forceSinglePass=true
  },kind)
 }
 function glow(i,tone,a,kind){
  visit(i,o=>{o.material.emissive.set(tone);o.material.emissiveIntensity=a;o.castShadow=false},kind)
 }
 function next(key,n){params({[key]:(active()[key]+1)%n})}
 function action(name,run){actions.push({name,run})}
 // A material may contain hundreds of independent beads in one draw call.
 // Translate each connected island without stretching its spherical surface.
 function islandAxes(g){
  const a=g.attributes.position,n=a.count,roots=Int32Array.from({length:n},(_,i)=>i)
  const find=i=>{while(roots[i]!==i)i=roots[i]=roots[roots[i]];return i}
  const merge=(i,j)=>{roots[find(j)]=find(i)}
  const list=g.index?.array
  if(list)for(let i=0;i<list.length;i+=3){merge(list[i],list[i+1]);merge(list[i],list[i+2])}
  const low=new Float32Array(n).fill(Infinity),high=new Float32Array(n).fill(-Infinity)
  for(let i=0;i<n;i++){
   const id=find(i),v=a.getY(i)
   low[id]=Math.min(low[id],v);high[id]=Math.max(high[id],v)
  }
  return Float32Array.from({length:n},(_,i)=>.5*(low[find(i)]+high[find(i)]))
 }
 const sample=(track,t)=>{
   const k=clamp(t)*(track.length-1),i=Math.min(track.length-2,Math.floor(k)),q=track[i],z=track[i+1],a=k-i
   return V(mix(q[0],z[0],a),mix(q[1],z[1],a),mix(q[2],z[2],a))
 }
 let pose=()=>{},select=null,pulse=null,running=null,release=null
 if(ctx.data.journey){
  const {pin,track,names,focus,key='miles',partName='进度',continuous=false}=ctx.data.journey
  const origin=V(...track[0]),target=parts[pin],held=target.pivot
  const travel=()=>go(key,100,7.82,0,'linear')
  const stations=names.map((n,i)=>n[0])
  const points=track.map(([x,y,z])=>V(x,y,z))
  const projected=active=>active[key]*.01
  const pick=(k,state)=>{
   const found=focus.indexOf(k)
   if(k===pin){travel();return {}}
   return found===-1?{}:{[key]:stations[found]}
  }
  select=pick
  // The nearest sample is evaluated on the real XY relief, not screen pixels.
  bind([pin],(a,i,p)=>{
   const anchor=sample(track,projected(p))
   const pt=new T.Vector3()
   return b=>{
    pt.copy(b).sub(a).add(anchor)
    let index=0,val=Infinity
    for(let j=0;j<points.length;j++){
     const q=points[j]
     const d=(pt.x-q.x)**2+(pt.z-q.z)**2
     if(d<val){index=j;val=d}
    }
    params({[key]:index*100/(points.length-1)})
   }
  },up)
  pose=(p,solo)=>{
   const f=projected(p),now=sample(track,f)
   if(continuous){
    const delta=sample(track,f+.006).sub(sample(track,f-.006))
    turn(pin,Math.atan2(-delta.z,delta.x),origin,up,now)
   }else held.position.copy(now).sub(origin)
  }
  action('沿线演示',travel)
  action('下一站',()=>{
   let j=stations.findIndex(t=>t>active()[key]+1)
   if(j<0)j=0
   params({[key]:stations[j],part:focus[j]})
  })
 }
 if(id==='solarWeather'){
  const play=()=>go('solarWind',100,4.772,0,'linear')
  linear([4],'solarWind',127,'x')
  thin(5,.631);thin(6,.749)
  pose=(p,solo)=>{
   const f=solo?0:p.solarWind*.01
   move(4,f*.841,0,0)
   for(const i of [1,2,6])show(i,solo||p.spaceStorm)
   show(5,solo||p.magnetic)
   glow(0,'#ed5207',.413,'wax')
   glow(0,'#fb4e07',.455,'resin')
   glow(2,'#fb4909',.59)
   glow(6,'#13eb83',.404+.346*f)
  }
  select=(i,p)=>i===0||i===1?{spaceStorm:+!p.spaceStorm,part:0}:{}
  action('切换活动',()=>next('spaceStorm',2));action('太阳风演示',play)
 }
 if(id==='polarBench'){
  const project=(t,k)=>{
   const a=t*.954*k,s=1.326*t
   return V(s*Math.sin(a),s*Math.cos(a),.17*(1-(s/1.424)**2))
  }
  const play=()=>go('travelPolar',100,5.33,0,'linear')
  const watch=(i,p)=>{if([1,3,5,7].includes(i))play();return {}}
  for(const [i,k]of [[3,1],[7,-1]]){
   bind([i],(a,i,p)=>b=>params({travelPolar:p.travelPolar+62*(k*(b.x-a.x)-(b.z-a.z))}),up)
  }
  select=watch
  pose=(p,solo)=>{
   for(const [i,k]of [[3,1],[7,-1]]){
    const f=p.travelPolar*.01
    parts[i].pivot.position.copy(project(f,k)).sub(project(.608,k))
    show(i-1,solo||p.polarGuide)
    glow(i-1,'#c65704',.258)
    glow(i+1,'#00a686',.348)
   }
  }
  action('同步发射',play);action('显隐轨迹',()=>next('polarGuide',2))
 }
 if(id==='surveyOrbit'){
  thin(1,.148)
  const levels=[['ice','print'],['wax','enamel'],['pearl','resin']]
  for(const [k]of levels)thin(5,.173,k,true)
  const pass=()=>go('overpass',100,5.756,0,'linear')
  const layers=()=>go('gisApart',active().gisApart>55?0:100,1.843)
  linear([0,1],'overpass',100/1.518,'x');linear([5],'gisApart',95)
  select=(i,p)=>{if(i===5)layers();if(i===0||i===1)pass();return {}}
  pose=(p,solo)=>{
    for(const i of [0,1])move(i,(p.overpass-71)*.01518)
    show(5,solo||p.gisView)
    for(const [j,[a,b]]of levels.entries()){
     const d=(j-1)*(solo?0:(p.gisApart-67)*.004444)
     for(const kind of [a,b])visit(5,o=>o.position.y=d,kind)
    }
    glow(4,'#f15018',.358,'resin')
  }
  action('模拟过境',pass);action('图层拆合',layers)
 }
 if(id==='backRadiation'){
  thin(7,.101,'ice',true)
  const day=()=>next('isNight',2),clouds=()=>next('isCloud',2)
  select=(i,p)=>[0,6,1].includes(i)?{isNight:+!p.isNight,part:0}:i===3||i===4||i===5?{isCloud:+!p.isCloud,part:3}:{}
  pose=(p,solo)=>{
   const dusk=p.isNight
   show(1,solo||!dusk);show(6,solo||dusk)
   show(4,solo||p.isCloud);show(5,solo||p.isCloud&&p.isNight)
   visit(0,o=>o.material.color.set(dusk&&!solo?'#717aa8':'#ffffff'))
   glow(1,'#ff9d0c',.405)
   glow(2,'#e44e08',.254)
   glow(3,'#7e2def',.174);glow(5,'#7e2def',.174)
  }
  action('切换昼夜',day);action('比较有无云',clouds)
 }
 if(id==='coldPool'){
  const signs=[.112,1.141].map(z=>lcd(ctx,5,1.018,-2.475,z,1.108,.446,294))
  for(const i of [1,2])thin(i,.168,'ice',true)
  linear([1,2],'layerAir',141)
  const dust=[]
  visit(4,o=>{
    const g=o.geometry,pos=g.attributes.position,base=pos.array.slice(),centers=islandAxes(g)
    dust.push(mix=>{
     for(let j=0;j<pos.count;j++){
      const b=base[3*j+1]
      const t=Math.max(0,Math.min(1,(centers[j]+.011)*1.995))
      pos.setY(j,b+mix*1.873*t*t)
     }
     pos.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
    })
  })
  let last
  select=(i,p)=>[3,4,5].includes(i)?{poolTime:+!p.poolTime,part:4}:{}
  pose=(p,solo)=>{
   const day=p.poolTime
   parts[4].pin.position.y=day?1.306:.333
   show(3,solo||!day)
   for(const i of [1,2]){
    show(i,solo||!day&&p.layerAir)
    visit(i,o=>o.material.opacity=solo?.498:p.layerAir*.00677,'ice')
   }
   if(day!==last){
    for(const fn of dust)fn(+day)
    for(let i=0;i<2;i++)signs[i]((g,w,h)=>{
     const {rect,label}=face(g,w,h)
     rect(0,0,w,h,day===i?'#075d7c':'#924421')
     label((day?[14,10]:[2,7])[i]+' °C',w/2,h*.556,h*.654,'#fff')
    })
    last=day
   }
  }
  action('切换时段',()=>next('poolTime',2))
 }
 if(id==='riverSources'){
  const curves=ctx.data.waters,initial=V(...curves[1][26])
  const run=()=>go('runoff',100,4.917,0,'linear')
  linear([4],'runoff',-46)
  select=(i,p)=>{if(i>=1&&i<=3){run();return {feed:i-1}}return {}}
  pose=(p,solo)=>{
   parts[4].pivot.position.copy(sample(curves[p.feed],p.runoff*.01)).sub(initial)
   glow(4,'#ff7c04',.45,'porcelain')
  }
  action('追踪来水',run);action('下一支流',()=>{const v=(active().feed+1)%3;params({feed:v,part:v+1})})
 }
 if(id==='lakeBalance'){
  const six=()=>go('hours',6,5.34,0,'linear')
  linear([1,5],'qin',24,'x');linear([3,6],'qout',24,'x');linear([2,7],'hours',6)
  select=i=>{if(i===2||i===4)six();return {}}
  pose=(p,solo)=>{
   const h=(p.qin-p.qout)*p.hours*.0036
   move(2,0,0,.497*h)
   for(const [i,v,z,y] of [[5,p.qin,1.215,-.381],[6,p.qout,.479,-.101]]){
    const w=solo?1:.424+.024*v
    extend(i,w,'y',z);extend(i,w,'z',-y)
   }
  }
  action('演示六小时',six);action('调换流量',()=>params({qin:active().qout,qout:active().qin}))
 }
 if(id==='habitatBands'){
  linear([3],'transectX',17.25,'x')
  const run=()=>go('transectX',100,6.137,0,'linear')
  select=(i,p)=>{if(i===3)run();return {}}
  pose=(p,solo)=>{
   for(let i=0;i<3;i++)move(i,0,(1-i)*(p.spreadBelts?.046:-.174),0)
   move(3,.636+(p.transectX-50)*.058)
   extend(3,p.spreadBelts?1.029:.936,'z',0)
  }
  action('比较三带',run);action('调整间距',()=>next('spreadBelts',2))
 }
 if(id==='floodExposure'){
  linear([1,5],'stageFlood',100);linear([2],'villageN',1.379,'x')
  const rise=()=>go('stageFlood',56,5.397,-36,'linear')
  select=(i,p)=>i===2?{villageN:p.villageN%8+1}:i===4?{warnFlood:+!p.warnFlood}:{}
  thin(1,.725,'ice',true)
  pose=(p,solo)=>{
   const y=.057+.01*p.stageFlood
   extend(1,(y+.733)/.814,'y',-.733)
   visit(2,o=>{const n=+o.name.match(/_v([0-9]+)$/)[1];o.visible=solo||n<p.villageN})
   parts[2].pin.position.x=-2.576+.724*Math.min(2,p.villageN-1)
   const lit=p.warnFlood&&p.stageFlood>=0
   glow(4,lit?'#e83208':'#262928',lit?.95:.056,'resin')
   visit(4,o=>o.visible=!!lit||solo,'gold')
  }
  action('模拟涨水',rise);action('改变低滩密度',()=>params({villageN:active().villageN>4?3:8}))
 }
 if(id==='loessCourt'){
  linear([0,1],'liftSoil',66)
  const peel=()=>go('liftSoil',active().liftSoil>51?0:100,1.38)
  select=(i,p)=>{if(i===1||i===0)peel();return {}}
  const wash=[]
  for(const i of [0,1])visit(i,o=>wash.push([i,o]))
  pose=(p,solo)=>{
   const f=solo?0:p.liftSoil*.01
   for(const i of [0,1]){move(i,0,f*.428,.811*f);show(i,f<1)}
   for(const [i,o]of wash){
    const a=1-clamp((f-.649)/.351)
    o.castShadow=a>.75;o.material.opacity=a
    if(o.material.transparent!==(a<1)){
     o.material.transparent=a<1;o.material.depthWrite=a>=1
     o.material.forceSinglePass=true;o.material.needsUpdate=true
    }
    o.userData.pickLayer=a<.62?1:0
   }
   show(2,solo||!p.sectionCourt)
   parts[3].cfg.minor=f<.62
   parts[0].dim=f>.68;parts[1].dim=f>.68
  }
  action('揭开 / 复原',peel);action('显隐门窗',()=>next('sectionCourt',2))
 }
 if(id==='landCover'){
  linear([2],'growing',4.096);linear([3],'cattleN',5.1,'x')
  select=(i,p)=>i===3?{cattleN:p.cattleN%8+1}:{}
  pose=(p,solo)=>{
   const strain=clamp((p.cattleN-p.growing)*.238)
   visit(3,o=>{const n=+o.name.match(/_v([0-9]+)$/)[1];o.visible=solo||n<p.cattleN})
   visit(2,o=>{if(['print','wax'].includes(o.material.userData.kind))o.material.color.setRGB(1+.061*strain,1-.48*strain,1-.414*strain)})
   visit(2,o=>o.visible=solo||strain<.865,'wax')
  }
  action('增加一头',()=>params({cattleN:Math.min(8,active().cattleN+1)}));action('草畜平衡',()=>params({cattleN:active().growing}))
 }
 if(id==='plateauYaks'){
  const tr=ctx.data.animalTrack,origin=V(...tr[0])
  linear([4],'herdX',-43.248,'x')
  const walk=()=>go('herdX',100,5.527,0,'linear')
  select=i=>{if(i===4)walk();return {}}
  pose=(p,solo)=>{
   const f=p.herdX*.01,now=sample(tr,f)
   const a=sample(tr,f+.01).sub(sample(tr,f-.01))
   const heading=Math.atan2(-a.z,a.x)+2.975
   const tilt=Math.min(.14,Math.max(-.14,a.y/(Math.hypot(a.z,a.x)+.001)))
   const obj=parts[4].pivot
   obj.quaternion.setFromAxisAngle(up,heading).premultiply(new T.Quaternion().setFromAxisAngle(front,-tilt))
   obj.position.copy(origin).applyQuaternion(obj.quaternion).negate().add(now)
  }
  action('走向湿地',walk)
 }
 if(id==='northFarms'){
  const mill=()=>go('wings',active().wings+360,4.47,active().wings,'linear',360)
  spin([1],'wings',V(-1.161,.549,1.231))
  select=(i,p)=>{
   if(i===1)mill()
   if(i===3||i===4||i===5)return {winterF:+!p.winterF,part:3}
   return {}
  }
  pose=(p,solo)=>{
   turn(1,p.wings*rad,V(-1.161,.549,1.231))
   show(4,solo||p.winterF);show(5,solo||!p.winterF)
   visit(0,o=>o.material.color.set(p.winterF&&!solo?'#f1eee1':'#ffffff'),'rock')
  }
  action('切换冷暖季',()=>next('winterF',2));action('启动风车',mill)
 }
 if(id==='dryCoast'){
  linear([6,4],'freshYield',77);linear([7,5],'freshYield',-77)
  select=(i,p)=>i===4||i===6?{freshYield:p.freshYield===60?25:p.freshYield+5}:i===5||i===7?{freshYield:p.freshYield===20?53:p.freshYield-5}:{}
  for(const i of [6,7])parts[i].pin.position.y=.818
  pose=(p,solo)=>{
   for(const i of [6,7]){
    const v=(i===6?p.freshYield:100-p.freshYield)*.01,k=1.309*v
    extend(i,k,'y',.037)
    move(i,0,0,.103+.037*(1-k))
   }
   glow(4,'#129d9b',.168);glow(5,'#e45610',.171)
  }
  action('对比回收率',()=>go('freshYield',active().freshYield>39?20:60,2.17))
 }
 if(id==='savannaRains'){
  const trek=()=>go('trekF',100,5.5,0,'linear')
  linear([2],'pondF',116)
  bind([3],(a,i,p)=>b=>params({trekF:p.trekF+(b.x-a.x)*57+(b.z-a.z)*132}),up)
  select=(i,p)=>{if(i===3)trek();return i===1||i===2?{rainF:+!p.rainF}:{}}
  pose=(p,solo)=>{
   show(4,solo||p.rainF)
   move(2,0,0,solo?0:(p.pondF-52)*.00316)
   const amt=solo?0:(p.trekF-79)*.01
   move(3,.217*amt,-.62*amt,-.043*amt)
   visit(1,o=>{const k=o.material.userData.kind;if(k==='print'||k==='wax')o.material.color.setRGB(p.rainF?1:1.314,p.rainF?1:.643,p.rainF?1:.487)})
   if(!p.rainF&&p.pondF<15)visit(2,o=>o.visible=solo,'resin')
   else visit(2,o=>o.visible=true,'resin')
  }
  action('切换干湿季',()=>next('rainF',2));action('走向水边',trek)
 }
 if(id==='gardenGate'){
  linear([0,1,2],'irrigate',94);linear([3,4,5,6],'perRow',18)
  const fill=()=>go('irrigate',100,5.008,0,'linear')
  select=(i,p)=>{if(i===1)fill();if(i>=3&&i<=6)return {irrigate:Math.min(100,(i-2)*p.perRow)};return {}}
  pose=(p,solo)=>{
   const n=Math.min(4,p.irrigate/p.perRow)
   move(1,0,0,p.irrigate*.00343)
   visit(2,o=>{if(o.material.userData.kind==='resin')o.visible=solo||!!n})
   for(let j=0;j<4;j++){
    const f=clamp(n-j)
    visit(j+3,o=>o.material.color.set(f>=1||solo?'#ffffff':'#f08b5b'),'print')
    visit(j+3,o=>{o.visible=solo||f>.003;o.scale.z=solo?1:Math.max(f,.002);o.position.z=1.277*(1-o.scale.z)},'ice')
   }
  }
  action('闸门放水',fill);action('满足三行',()=>params({irrigate:3*active().perRow,part:5}))
 }
 if(id==='freightModes'){
  const play=()=>go('tripHours',24,14.45,0,'linear')
  for(const [i,t]of [[2,1],[3,10],[4,24]]){
   bind([i],(a,i,p)=>b=>params({tripHours:Math.min(p.tripHours,t)+(b.x-a.x)*t/4.184}))
  }
  select=i=>{if(i>=2&&i<=4)play();return {}}
  pose=(p,solo)=>{
   for(const [i,d]of [[2,1],[3,10],[4,24]])move(i,solo?0:4.184*(Math.min(1,p.tripHours/d)-.5))
  }
  action('同时出发',play);action('下一站到达',()=>{const t=[1,10,24].find(t=>t>active().tripHours)||0;params({tripHours:t,part:t===24?4:t===10?3:2})})
 }
 if(id==='supplyLinks'){
  const tr=ctx.data.arc
  linear([1,2,3,5,6,7],'trailG',21.642,'x')
  const flow=()=>go('trailG',100,5.62,0,'linear')
  select=(i,p)=>{
   if(i>=1&&i<=3)return {streamG:p.streamG===i?0:i}
   if(i>=5)flow()
   return {}
  }
  pose=(p,solo)=>{
   for(let k=0;k<3;k++){
    const yes=solo||!p.streamG||p.streamG===k+1
    show(k+1,yes);show(k+5,yes)
    parts[k+5].pivot.position.copy(sample(tr[k],p.trailG/100)).sub(V(...tr[k][0]))
    glow(k+5,['#fa9909','#f7420f','#04b1f3'][k],.61,'porcelain')
   }
  }
  action('输送演示',flow);action('全部通道',()=>params({streamG:0,part:4}))
 }
 if(id==='shoalMesh'){
  linear([3,4,5,6],'passF',23.4,'x')
  const swim=()=>go('passF',100,5.03,0,'linear')
  select=(i,p)=>{if(i>=3)swim();return i===2?{meshF:(p.meshF+1)%3}:{}}
  pose=(p,solo)=>{
   visit(2,o=>{const n=+o.name.match(/_v([0-9]+)$/)[1];o.visible=n===p.meshF})
   parts[2].pin.position.y=-.116+.5*[.261,.464,.756][p.meshF]
   for(let j=0;j<4;j++){
    const d=[.226,.364,.542,.684][j]
    const can=d<[.26,.46,.75][p.meshF]
    const x=-2.138+.04491*p.passF+(j%2===1?.137:-.21)*Math.max(0,1-p.passF/45)
    const q=can?x:Math.min(.129-d*.946,x)
    move(j+3,solo?0:1.24+q)
   }
  }
  action('鱼群通过',swim);action('切换网目',()=>next('meshF',3))
 }
 if(id==='routeCost'){
  const drive=()=>go('routeD',89,6.719,11,'linear')
  linear([4,5],'routeD',17.786,'x')
  linear([1],'bridgeC',2.37)
  select=i=>{if(i>=4)drive();return {}}
  pose=(p,solo)=>{
   for(let j=0;j<2;j++){
    const a=ctx.data.routes[j].path,f=p.routeD*.01
    const t=sample(a,f),d=sample(a,f+.01).sub(sample(a,f-.01))
    turn(4+j,Math.atan2(-d.z,d.x),V(...a[0]),up,t)
   }
  }
  action('车辆对照',drive);action('改变造价',()=>go('bridgeC',active().bridgeC>1.63?1:3.2,2.46))
 }
 return {actions,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

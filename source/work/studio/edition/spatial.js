import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function spatial(ctx){
 const {id,parts,T,params,refresh}=ctx,r=rig(ctx),actions=[]
 const {V,front,move,linear,extend,go,up,right,turn,active,show,bind,spin}=r
 const pi=Math.PI,rad=pi/180,clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(x,y,f)=>x+f*(y-x)
 const visit=(i,fn,kind)=>parts[i].pivot.children.filter(n=>n.isMesh&&(!kind||n.material.userData.kind===kind)).forEach(fn)
 function thin(i,a=.221,kind='ice',solid=false){
  visit(i,o=>{
   o.castShadow=false
   if(a<.465)o.userData.pickLayer=1
   const mat=o.material
   Object.assign(mat,{transparent:true,opacity:a,side:solid?T.FrontSide:T.DoubleSide,roughness:.244,depthWrite:false})
   mat.forceSinglePass=true
  },kind)
 }
 function warp(i,fn,kind,updateNormals=true){
  const todo=[]
  visit(i,o=>{
    const geo=o.geometry,a=geo.attributes.position
    const all=Array.from({length:a.count},(_,index)=>fn(new T.Vector3().fromBufferAttribute(a,index),o.material.userData.kind))
    todo.push(p=>{
     for(let j=0;j<all.length;j++){
      const v=all[j](p)
      a.setXYZ(j,v.x,v.y,v.z)
     }
     a.needsUpdate=true
     if(updateNormals)geo.computeVertexNormals()
     geo.computeBoundingBox();geo.computeBoundingSphere()
    })
  },kind)
  return p=>todo.forEach(f=>f(p))
 }
 function beam(i,a,b,len=1){
   const obj=parts[i].pivot,d=b.clone().sub(a)
   obj.visible=true
   obj.position.copy(a)
   const k=d.length()
   obj.scale.x=Math.max(.0001,k/len)
   obj.quaternion.setFromUnitVectors(right,k>.0001?d.multiplyScalar(1/k):right)
 }
 function align(i,origin,from,to,dest=origin){
   const obj=parts[i].pivot
   obj.quaternion.setFromUnitVectors(from.clone().normalize(),to.clone().normalize())
   obj.position.copy(origin).applyQuaternion(obj.quaternion).negate().add(dest)
 }
 function glow(i,tone,a,kind){
  visit(i,o=>{o.material.emissive.set(tone);o.material.emissiveIntensity=a;o.castShadow=false},kind)
 }
 function next(key,n){params({[key]:(active()[key]+1)%n})}
 function action(name,run){actions.push({name,run})}
 function fade(i,yes,kind){visit(i,o=>o.visible=yes,kind)}
 let pose=()=>{},select=null,pulse=null,running=null,release=null,extent
 if(id==='cylinderRoute'){
  const h=3.209,R=h*.75/pi,L=h*.5
  extent=[V(-2.482,0,0).toArray(),V(2.482,0,0).toArray()]
  const xyz=(a,y,t,d=0,z=new T.Vector3())=>{
   const b=a*t,s=Math.sin(b),c=Math.cos(b)
   return z.set(R*(t>.00001?s/t:a)+d*s,y,R*t-R*(t>.00001?(1-c)/t:0)+d*c)
  }
  const near=warp(0,v=>{
   const a=Math.atan2(v.x,v.z),d=Math.hypot(v.x,v.z)-R
   return q=>xyz(a,v.y,q.t,d,v)
  })
  const both=[3,4].map(i=>warp(i,v=>{
   const a=Math.atan2(v.x,v.z),d=Math.hypot(v.x,v.z)-R
   const off=i===3?a-v.y*pi/h:0
   return q=>xyz((a-off)*q.k+off,v.y,q.t,d,v)
  }))
  const start=[1,2,5,6].map(i=>parts[i].pin.position.clone())
  thin(0,.322)
  linear([0],'unrollP',31,'x')
  linear([3,6],'walkP',100/h)
  linear([1],'arcP',-79,'x');linear([2,5],'arcP',79,'x')
  const unfold=()=>go('unrollP',active().unrollP>66?0:100,2.86)
  select=i=>{if(i===0)unfold();if(i===6)go('walkP',100,3.52,0,'linear');return {}}
  pose=(p,solo)=>{
   const t=1-p.unrollP*.01,k=p.arcP/180,angle=k*pi*.5
   const q={t,k}
   near(q);for(const fn of both)fn(q)
   xyz(-1.011,.721,t,0,parts[0].pin.position)
   xyz(.12*k,.122,t,.037,parts[3].pin.position)
   xyz(-.385*k,-L,t,.051,parts[4].pin.position)
   for(const [j,i] of [1,2].entries()){
    const s=j===0?-1:1
    parts[i].pivot.position.copy(xyz(s*angle,s*L,t)).sub(start[j])
   }
   turn(5,angle*t-pi/2,start[2],up,xyz(angle,.39,t,.039))
   const u=p.walkP*.01-.5
   parts[6].pivot.position.copy(xyz(u*k*pi,h*u,t,.048)).sub(start[3])
  }
  action('展开 / 卷起',unfold);action('沿线行进',()=>go('walkP',100,4.885,0,'linear'))
 }
 if(id==='coneSheet'){
  const L=3.18,S=.4,Q=Math.sqrt(1-S*S),H=1.884,theta=Math.asin(S)
  const pivot=V(0,-L*S,H-L*Q),top=V(0,0,H)
  extent=[V(0,-1.61,-3.158).toArray(),V(-3.079,0,.44).toArray(),V(3.079,0,.44).toArray()]
  thin(0,.805,'ice')
  const transform=(v,edge=false)=>{
   const dz=H-v.y,d=Math.hypot(v.x,v.z)
   const r=d*S+dz*Q,extra=d*Q-dz*S
   const a=edge&&d<.137?Math.sign(v.x)*(pi-.051):Math.atan2(v.x,v.z)
   const w=v.clone()
   return q=>{
    const theta=a*q.scale,span=r*q.sin+extra*q.cos
    return w.set(span*Math.sin(theta),-r*q.cos+extra*q.sin,span*Math.cos(theta)).applyQuaternion(q.turn).add(q.head)
   }
  }
  const dims=[0,2,3].map(i=>[warp(i,v=>transform(v,i===2)),transform(parts[i].pin.position),parts[i].pin])
  const run=()=>go('cutCone',active().cutCone>61?0:100,3.66)
  select=i=>{if([1,2,3].includes(i))run();return {}}
  linear([0,2,3],'cutCone',42,'x');linear([1],'cutCone',-42)
  pose=(p,solo)=>{
   const f=p.cutCone*.01,t=theta+(pi/2-theta)*f
   const lift=V(0,f*1.019,.944*f)
   const q={sin:Math.sin(t),cos:Math.cos(t),scale:S/Math.sin(t),turn:new T.Quaternion().setFromAxisAngle(right,t-theta),head:top.clone().add(lift)}
   for(const [fn,pin,obj]of dims){fn(q);obj.position.copy(pin(q))}
   move(4,lift.x,-lift.z,lift.y)
   show(1,solo||p.showFoot)
   turn(1,-(pi/2+theta)*Math.min(1,f*1.377),pivot,right,pivot.clone().add(lift))
  }
  action('展开 / 复原',run);action('显隐底面',()=>next('showFoot',2))
 }
 if(id==='projectionBox'){
  const opening=()=>go('fanOut',active().fanOut>59?0:90,2.38)
  const bump=n=>{
   const p=active(),i=p.part>2?p.part:7
   const k='pile'+(i-3)
   params({part:i,[k]:clamp(p[k]+n,0,4),maskPile:0})
  }
  for(let i=0;i<9;i++){
   const key='pile'+i
   bind([i+3],(a,j,s)=>b=>params({[key]:s[key]+1.684*(b.y-a.y),part:i+3,maskPile:0}))
  }
  select=(i,p)=>{
   if(i===0||i===1)opening()
   return {}
  }
  const ix=o=>+o.name.match(/_v([0-9]+)$/)[1]
  pose=(p,solo)=>{
   const a=p.fanOut*rad
   const h=Array.from({length:9},(_,j)=>p['pile'+j])
   for(let i=0;i<9;i++){
    const part=parts[i+3],k=h[i],n=p.maskPile&&!solo?0:k
    part.pin.position.y=.055+n*.714
    visit(i+3,o=>{
     const v=o.material.userData.kind
     if(v==='print'){o.visible=k>0&&!n;return}
     if(v==='porcelain')o.visible=true
     else o.visible=ix(o)<n
    })
    move(i+3)
   }
   for(let m=0;m<2;m++)visit(m,o=>{
    if(!o.name.match(/_v[0-9]+$/))return
    const a=ix(o),x=a%3,j=Math.floor(a/3)
    o.visible=[0,1,2].some(t=>h[m===0?x+t*3:(2-x)*3+t]>j)
   })
   turn(0,-a,V(0,1.289,.103),right)
   turn(1,-a,V(1.289,0,.103),front)
   move(2)
   const f=solo?0:Math.sin(a)
   for(const part of parts){
    const t=part.pivot
    t.scale.setScalar(1-.268*f)
    t.position.multiplyScalar(t.scale.x).add(V(-.841*f,-.824*f,(p.maskPile?1.113:.496)*f))
   }
  }
  action('选列 +1',()=>bump(1));action('选列 −1',()=>bump(-1));action('展开投影',opening);action('显隐积木',()=>next('maskPile',2))
 }
 if(id==='beamPlane'){
  thin(0,.274)
  const level=()=>go('tiltP',active().tiltP?0:47,1.77)
  linear([0,3,4],'riseP',1)
  bind([1,2],(a,i,p)=>{
    const sign=a.x<0?-1:1
    return b=>params({tiltP:p.tiltP+sign*31.87*(b.y-a.y)})
  })
  select=i=>{if(i===3)level();return {}}
  extent=[V(-2.734,0,-2.363).toArray(),V(2.734,0,2.397).toArray()]
  pose=(p,solo)=>{
   const a=p.tiltP*rad,h=p.riseP
   const x=a?-h/Math.tan(a):0
   const center=V(0,0,h),pivot=parts[1].pivot
   turn(1,a,V(0,0,0),front,center)
   const k=Math.min(1,(2.391-Math.abs(h))/Math.max(.01,Math.abs(2.87*Math.sin(a))))
   pivot.scale.x=k
   move(3,0,0,h)
   show(2,solo||!!a&&Math.abs(x)<=2.488&&Math.abs(x)<=k*2.85*Math.cos(a))
   move(2,solo?0:x,0,.049)
  }
  action('放平 / 倾斜',level);action('移至原点',()=>params({riseP:0,part:3}))
 }
 if(id==='footVector'){
  thin(0,.264)
  const k=.572,N=V(-.6,0,.8)
  parts[2].pin.position.setScalar(0);parts[3].pin.position.setScalar(0)
  bind([2],(a,i,p)=>b=>params({coordVX:p.coordVX+(b.x-a.x)/k,coordVZ:p.coordVZ+(b.y-a.y)/k}))
  linear([4,6],'coordVZ',1/k)
  const sweep=()=>go('coordVZ',3,5.061,-2.5,'linear')
  pose=(p,solo)=>{
   const P=V(p.coordVX,-1,p.coordVZ).multiplyScalar(k),s=P.dot(N),H=P.clone().addScaledVector(N,-s)
   const O=V(0,0,0)
   parts[2].pivot.position.copy(P)
   parts[3].dim=Math.abs(s)<.109
   parts[3].pivot.position.copy(H)
   parts[3].pivot.quaternion.setFromAxisAngle(V(.8,0,.6),s<0?pi:0)
   const ok=Math.abs(s)>.005
   show(4,solo||ok)
   beam(4,H,ok?P:H.clone().add(N))
   beam(6,O,P);beam(7,O,H)
   glow(2,'#e6550e',.123)
  }
  action('穿过斜面',sweep);action('落在面上',()=>params({coordVX:2,coordVZ:1.5,part:2}))
 }
 if(id==='projectionAngle'){
  const O=V(-1.718,0,0),L=3.306
  const sector=warp(6,v=>{
   const a=Math.atan2(v.y,v.x-O.x),w=Math.hypot(v.y,v.x-O.x)
   return f=>v.set(O.x+w*Math.cos(f*a),w*Math.sin(f*a),v.z)
  })
  const sweep=()=>go('inclineV',active().inclineV>51?19:78,2.793)
  bind([1,2,6],(a,i,p)=>{
   const az=b=>Math.atan2(b.y,b.x-O.x)
   return b=>params({inclineV:p.inclineV+(az(b)-az(a))/rad})
  })
  bind([3,5],(a,i,p)=>b=>params({inclineV:Math.acos(clamp(Math.cos(p.inclineV*rad)+(b.x-a.x)/L))/rad}))
  linear([4],'inclineV',24)
  select=i=>{if(i===1)sweep();return {}}
  pose=(p,solo)=>{
   const phi=p.inclineV*rad,c=Math.cos(phi),s=Math.sin(phi)
   turn(2,phi,O)
   show(3,solo||p.inclineV<90);show(4,solo||!!p.inclineV);show(6,solo||!!p.inclineV)
   extend(3,c>.001?c:1,'x',O.x)
   extend(4,s>.001?s:1,'y',0)
   parts[4].pivot.position.x=L*c
   move(5,c*L)
   fade(5,p.inclineV>3&&p.inclineV<87,'enamel')
   sector(Math.max(.001,p.inclineV/90))
   parts[6].pin.position.set(O.x+.673*Math.cos(phi/2),.673*Math.sin(phi/2),.074)
  }
  action('量角演示',sweep);action('斜杆竖直',()=>params({inclineV:90,part:2}))
 }
 if(id==='normalCompass'){
  const O=V(0,0,0),tilt=()=>go('offN',active().offN?0:38,1.649)
  linear([3,5],'offN',-32,'x')
  select=i=>i===2||i===1?{pairN:+!active().pairN}:{}
  pose=(p,solo)=>{
   turn(2,p.pairN?pi/2:0,O,up,V(0,p.pairN?.782:0,0))
   turn(3,p.offN*rad,O,right)
   show(4,solo||(!p.offN&&!p.pairN))
  }
  action('改变面内两线',()=>next('pairN',2));action('倾斜 / 竖直',tilt)
 }
 if(id==='dihedralDial'){
  thin(0,.533);thin(1,.486)
  const sector=warp(6,v=>{
   const a=Math.atan2(v.y,v.z),d=Math.hypot(v.z,v.y)
   return f=>v.set(v.x,d*Math.sin(a*f),d*Math.cos(a*f))
  })
  const open=()=>go('foldA',active().foldA>90?48:152,3.12)
  bind([1,5],(a,i,p)=>{
   const q=parts[1].pivot.position.clone()
   const t=v=>Math.atan2(v.y-q.y,v.z-q.z)
   return b=>params({foldA:p.foldA+(t(b)-t(a))/rad})
  },right)
  linear([3,4,6],'cutAlong',1.05,'x')
  select=i=>{if(i===2)open();return {}}
  pose=(p,solo)=>{
   const phi=p.foldA*rad,t=p.cutAlong,k=solo?1:1-.153*Math.max(0,-Math.cos(phi))
   const v=solo?V(0,0,0):V(0,-Math.max(0,-1.22*Math.cos(phi)),.485-1.152*Math.sin(phi))
   const O=V(0,0,0)
   for(const [i,d]of parts.entries()){
    const z=i===1||i===5?-phi:0
    turn(i,z,O,right,V(i>=3?t*k:0,0,0).add(v))
    d.pivot.scale.setScalar(k)
   }
   sector(p.foldA/180)
   parts[6].pin.position.set(.025,.74*Math.sin(phi/2),.74*Math.cos(phi/2))
  }
  action('开合铰链',open);action('移动取点',()=>go('cutAlong',1.08,3.7,-1.08));action('直二面角',()=>params({foldA:90}))
 }
 if(id==='parallelLift'){
  thin(1,.318)
  const play=()=>go('levelB',active().levelB?0:21,1.86)
  const O=V(0,0,0)
  linear([1,4,7],'elevB',1)
  bind([3,5,6],(a,i,p)=>{
   const sign=a.x<0?-1:1
   return b=>params({levelB:p.levelB+sign*31.3*(b.y-a.y)})
  })
  select=i=>{if(i===2||i===4)play();return {}}
  extent=[V(-1.84,0,2.93).toArray(),V(1.84,0,2.93).toArray()]
  pose=(p,solo)=>{
   const phi=p.levelB*rad,h=p.elevB,center=V(0,0,h)
   for(const i of [1,2,3,7])turn(i,i===7?0:phi,O,front,center)
   for(const [i,k]of [[5,-1],[6,1]]){
    const delta=1.742*k*Math.cos(phi)-.069*Math.sin(phi)
    move(i,delta)
    extend(i,h+1.742*k*Math.sin(phi)+.069*Math.cos(phi),'y',0)
    parts[i].pin.position.x=0
   }
  }
  action('调平 / 倾斜',play);action('升降上板',()=>go('elevB',active().elevB>1.6?1:2.13,2.54))
 }
 if(id==='skewStick'){
  thin(0,.16)
  const sector=warp(4,v=>{
    const a=Math.atan2(-v.z,v.x),w=Math.hypot(v.z,v.x)
    return q=>v.set(q.s*w*Math.cos(q.k*a),v.y,-w*Math.sin(q.k*a))
  })
  const lower=()=>go('lowerV',active().lowerV>95?0:100,2.83)
  linear([3,5],'lowerV',-100/2.238)
  bind([2],(a,i,p)=>{
   const az=v=>Math.atan2(-v.z,v.x)
   let v=az(a),t=p.yawV
   return b=>{const now=az(b);t+=Math.atan2(Math.sin(now-v),Math.cos(now-v))/rad;v=now;params({yawV:clamp(t,12,168)})}
  },up)
  select=i=>{if(i===1||i===4)lower();return {}}
  pose=(p,solo)=>{
   const O=V(0,0,0),a=p.yawV*rad,k=Math.min(p.yawV,180-p.yawV)/90
   turn(2,a,O,up);turn(3,a,O,up,V(0,0,-2.238*p.lowerV*.01))
   const s=p.yawV>90?-1:1
   parts[4].cfg.minor=p.lowerV<92
   show(4,solo||p.lowerV>=98)
   sector({s,k})
   parts[4].pin.position.set(s*.563*Math.cos(k*pi/4),.052,-.563*Math.sin(k*pi/4))
   parts[3].dim=p.lowerV<5
  }
  action('平移副本',lower);action('直角情形',()=>params({lowerV:100,yawV:90,part:4}))
 }
 if(id==='tetraBase'){
  thin(1,.621,'resin');thin(2,.573,'resin');thin(5,.179)
  const flip=()=>go('baseTurn',active().baseTurn<45?90:0,2.611)
  const place=V(0,-1.262,0)
  linear([1,4],'baseTurn',38)
  linear([2,3],'baseTurn',-38)
  select=i=>{if(i===1||i===2)flip();return {}}
  extent=[V(-1.893,-1.261,2.55).toArray()]
  pose=(p,solo)=>{
    const a=p.baseTurn*rad
    const to=V(0,-1.262*Math.cos(a)+.9465*Math.sin(a),0)
    for(let i=0;i<6;i++)turn(i,a,place,right,to)
    parts[3].dim=p.baseTurn>56
    parts[4].dim=p.baseTurn<34
  }
  action('换底演示',flip);action('比较两底',()=>params({baseTurn:45,part:5}))
 }
 if(id==='boxSphere'){
  thin(0,.093,'ice',true)
  thin(1,.133,'ice',true)
  const arrange=warp(2,v=>{
    const base=new T.Vector3(Math.sign(v.x),Math.sign(v.y),Math.sign(v.z)),delta=v.clone().sub(base)
    return q=>v.copy(base).multiply(q).add(delta)
  },undefined,false)
  bind([1,2,3],(a,i,p)=>b=>{
    const dx=b.x-a.x,dy=b.y-a.y
    params(Math.abs(dx)>Math.abs(dy)?{edgeX:p.edgeX+4*dx}:{edgeZ:p.edgeZ+4*dy})
  })
  linear([5],'edgeY',4,'x')
  select=(i,p)=>i===4||i===0?{globeOn:+!p.globeOn,part:4}:{}
  pose=(p,solo)=>{
    const D=Math.hypot(p.edgeX,p.edgeY,p.edgeZ),R=1.989*(.718+.282*D/Math.sqrt(432))
    const q=new T.Vector3(p.edgeX,p.edgeZ,p.edgeY).multiplyScalar(R/D)
    parts[0].pivot.scale.setScalar(R/1.989)
    show(0,solo||p.globeOn)
    for(const i of [1,3,5])parts[i].pivot.scale.copy(q)
    arrange(q);parts[2].pin.position.copy(q)
  }
  action('显隐球面',()=>next('globeOn',2));action('调节高度',()=>go('edgeZ',12,4.378,2,'linear'))
 }
 if(id==='prismMorph'){
  const H=2.68,RR=1.876
  const rigging=[2,3].map(i=>warp(i,v=>{
   const x=v.x,z=v.z,f=clamp(v.y/H)
   return k=>v.set(x*(1-f+f*k),v.y,z*(1-f+f*k))
  }))
  thin(0,.703,'resin');thin(1,.699,'resin');thin(3,.283)
  linear([1,2,3],'scaleU',44.3,'x')
  const nice=()=>go('scaleU',active().scaleU>66?0:100,3.673)
  select=(i,p)=>i===0?{sidesU:(p.sidesU+1)%3}:{}
  pose=(p,solo)=>{
    const k=p.scaleU*.01,n=[3,4,6][p.sidesU]
    for(let i=0;i<4;i++)visit(i,o=>{
      const m=/_v(\d+)$/.exec(o.name)
      if(!m)return
      o.visible=+m[1]===n&&(i!==1||k>0)
      if(i===1)o.scale.set(Math.max(k,.001),1,Math.max(k,.001))
    })
    for(const fn of rigging)fn(k)
    const u=Math.sin(pi/n)*RR,d=Math.cos(pi/n)*RR
    parts[1].pin.position.set(u*k*.676,H,d*k*.716)
    parts[2].pin.position.set(u*(.443+.557*k),.557*H,d*(.443+.557*k))
    parts[3].pin.position.set(-.23,.447*H,d*(.553+.447*k))
  }
  action('收放上底',nice);action('切换边数',()=>next('sidesU',3))
 }
 if(id==='coneRatio'){
  thin(0,.127,'ice',true)
  thin(1,.766,'resin',true)
  linear([0,1,2,3,4],'sliceK',-100/3.446);linear([5],'sliceK',34)
  const sweep=()=>go('sliceK',100,5.761,10,'linear')
  select=i=>{if(i===5)sweep();return {}}
  parts[4].pin.position.y=0
  pose=(p,solo)=>{
   const k=p.sliceK*.01
   const top=parts[1].pivot
   top.scale.set(k*1.003,k,k*1.003);move(1,0,0,3.446*(1-k))
   parts[2].pivot.scale.set(k,1,k)
   for(const i of [2,4])move(i,0,0,3.446*(1-k))
   visit(5,o=>{
    const n=+o.name.match(/_v([0-9]+)$/)[1],h=k**(1+n)
    o.scale.y=h;o.position.y=(1-h)*.161
   },'resin')
   parts[5].pin.position.set(-2.907,.163+2.339*k*k,.185)
  }
  action('截面演示',sweep);action('高度减半',()=>params({sliceK:50,part:2}))
 }
 return {actions,extent,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

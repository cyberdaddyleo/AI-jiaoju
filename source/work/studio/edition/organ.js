import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function organ(ctx){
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
    const all=Array.from({length:a.count},(_,index)=>fn(new T.Vector3().fromBufferAttribute(a,index),o.material.userData.kind,o))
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
 if(id==='brainLayers'){
  linear([0,1,4],'openB',54)
  action('分开 / 合拢',()=>go('openB',active().openB>26?0:87,1.425))
  action('观察间脑',()=>params({part:4,openB:85}))
  select=(i,p)=>i===4?{openB:Math.max(68,p.openB)}:null
  pose=(p,solo)=>{
   const f=p.openB*.01
   for(const s of [-1,1]){
    const i=s<0?0:1
    turn(i,s*f*.422,V(0,0,.926),front,V(3.828*s*f,.238*s*f,.926+.738*f))
    parts[i].pivot.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(up,f*(s>0?.205:3.051)))
   }
  }
 }
 if(id==='visualRelay'){
  const tracks=ctx.data.wiring.map(points=>new T.CatmullRomCurve3(points.map(v=>new T.Vector3(...v))))
  linear([1,2,3,4,5,6],'relayE',18,'x')
  action('追踪 / 暂停',()=>go('relayE',100,5.856,0,'linear'))
  action('鼻侧 / 颞侧',()=>next('crossE',2))
  action('换一只眼',()=>next('eyeE',2))
  select=(i,p)=>i===0?{eyeE:1-p.eyeE}:i===3?{crossE:1-p.crossE}:null
  pose=p=>{
   const target=tracks[p.eyeE*2+p.crossE].getPointAt(p.relayE*.01)
   parts[6].pivot.position.copy(target);parts[6].pin.position.set(0,0,0)
  }
 }
 if(id==='hearingCells'){
  const sweep=warp(4,v=>{
   const x=v.x,h=Math.max(0,v.y-.682),z=v.z
   return s=>v.set(x+h*Math.sin(s),.682+h*Math.cos(s),z)
  },undefined,false)
  thin(5,.287)
  linear([4,2,3,0],'cycleH',174,'x')
  linear([5],'coverH',78)
  action('振动慢放',()=>go('cycleH',360,3.615,0,'linear'))
  action('抬起 / 放下',()=>go('coverH',active().coverH>40?0:96,1.299))
  pose=p=>{
    const q=Math.sin(rad*p.cycleH)
    for(let j=0;j<=6;j++)move(j,j===5?.136*q:0,0,j===5?p.coverH*.0076:.072*q)
    sweep(q*.41)
  }
 }
 if(id==='pelvicSection'){
  const trace=new T.CatmullRomCurve3(ctx.data.tubePath.map(a=>new T.Vector3(...a)))
  linear([4,5,6,7],'alongU',-28,'x')
  action('沿管道观察',()=>go('alongU',100,5.761,0,'linear'))
  action('切换侧别',()=>next('sideU',2))
  pose=p=>{
   const q=trace.getPointAt(p.alongU*.01)
   if(p.sideU)q.x=-q.x
   parts[7].pivot.position.copy(q);parts[7].pin.position.set(0,0,0)
  }
 }
 if(id==='waterSignal'){
  const lane=new T.CatmullRomCurve3(ctx.data.trace.map(a=>new T.Vector3(...a)))
  action('观察调节',()=>go('endocV',100,5.137,0,'linear'))
  action('换渗透压',()=>next('waterV',3))
  linear([2,3,6],'endocV',27,'x')
  linear([4,5],'waterV',2)
  select=(i,p)=>i===0||i===1||i===5?{waterV:(p.waterV+1)%3}:null
  pose=(p,solo)=>{
   const n=[1,4,7][p.waterV],s=p.endocV*.01
   visit(5,o=>{
    const j=+o.name.split('_v').pop()
    o.visible=j<n
    o.position.y=solo?0:.166*Math.sin(5*pi*s+.37*j)
   })
   parts[5].pin.position.y=-1.844+(solo?0:.166*Math.sin(5*pi*s))
   parts[6].pivot.position.copy(lane.getPointAt(s));parts[6].pin.position.set(0,0,0)
  }
 }
 if(id==='heartRooms'){
  const pairs=[4,5].map((i,k)=>warp(i,(v,kind,obj)=>{
   const x=v.x,y=v.y,z=v.z,s=k?1:-1,dx=x-.857*s,m=obj.name.endsWith('_v0')?-1:1,w=Math.max(0,.531-dx*m)
   const k0=/_v[01]$/.test(obj.name)?clamp((y+.743)/1.044)*clamp((.236-Math.abs(z-.277))/.102):0
   return a=>v.set(x+k0*m*w*(1-Math.cos(a)),y-k0*w*Math.sin(a),z)
  }))
  linear([4,5,0,1,2,3],'valveR',-84)
  select=(i,p)=>[4,5].includes(i)?{valveR:p.valveR>44?0:100}:null
  action('打开 / 闭合',()=>go('valveR',active().valveR>39?0:100,1.397))
  action('追踪两条路径',()=>go('layer',active().layer>34?0:85))
  pose=p=>pairs.forEach(t=>t(p.valveR*.0109))
 }
 if(id==='chestCage'){
  const span=warp(4,v=>{
   const x=v.x,y=v.y,z=v.z,w=clamp((y+2.402)/.826)
   return f=>v.set(x*(1+.049*f),y-f*w*.493,z*(1+.091*f))
  })
  const ribs=[5,6].map(i=>warp(i,v=>{
   const x=v.x,y=v.y,z=v.z,w=clamp((z+1.304)/2.787)
   return f=>v.set(x*(1+.053*f),y+w*f*.293,z+f*w*.113)
  }))
  action('吸气 / 呼气',()=>go('breathD',active().breathD>=50?0:100,2.296))
  action('换观察层次',()=>next('ribView',3))
  linear([2,3,4],'breathD',-92)
  linear([5,6],'breathD',125)
  select=(i,p)=>i===5||i===6?{ribView:p.ribView===1?0:1}:null
  pose=(p,solo)=>{
   const a=p.breathD*.01
   span(a);ribs.forEach(f=>f(a))
   parts[4].pin.position.y=-1.831-.379*a
   visit(5,o=>o.visible=solo||!o.name.endsWith('_v1')||p.ribView===1)
   show(6,p.ribView===1||solo)
   for(const i of [2,3]){
    show(i,p.ribView!==2||solo)
    extend(i,1+.089*a,'y',1.936)
    extend(i,1+a*.045,'x',0)
    extend(i,1+a*.11,'z',0)
   }
  }
 }
 if(id==='handBones'){
  const points=ctx.data.joints.map(a=>a.map(j=>new T.Vector3(...j)))
  const offsets=parts.map(j=>j.pin.position.clone())
  bind([2,3,4,5,6],(a,i,p)=>b=>params({jointF:p.jointF?i-1:0,bendF:p.bendF+(a.y-b.y)*46}))
  linear([1,0],'bendF',-59)
  select=(i,p)=>i>=2?{jointF:p.jointF===i-1?0:i-1}:null
  action('屈曲 / 张开',()=>go('bendF',active().bendF>45?0:93,1.935))
  action('五指联动',()=>params({jointF:0}))
  pose=p=>{
   points.forEach((line,j)=>{
    const a=(p.jointF===0||j===p.jointF-1)?p.bendF*.01:0
    const rot=new T.Quaternion(),loc=new T.Vector3(),idx=j+2
    const axis=right.clone().applyAxisAngle(front, [.623,.146,.012,-.133,-.316][j])
    for(let h=0;h<line.length-1;h++){
     const base=line[h].clone().applyQuaternion(rot).add(loc)
     rot.multiply(new T.Quaternion().setFromAxisAngle(axis,a*(j?[.963,1.431,1.043]:[.689,1.037])[h]))
     loc.copy(line[h]).applyQuaternion(rot).negate().add(base)
     visit(idx,o=>{
      if(o.name.endsWith('_v'+h)){o.position.copy(loc);o.quaternion.copy(rot)}
     })
    }
    parts[idx].pin.position.copy(offsets[idx]).applyQuaternion(rot).add(loc)
   })
  }
 }
 if(id==='elbowPair'){
  const E=V(-.948,0,-1.197),a=V(-.356,-.234,-1.079),b=V(-1.245,.08,-1.248)
  function motion(i,base,top,sign){
   const s=base.y
   const shape=warp(i,v=>{
    const x=v.x,y=v.y,z=v.z,h=clamp((top.y-y)/(top.y-s)),bell=Math.sin(pi*h),t=h*h
    const dx=x-mix(top.x,base.x,h)-.219*sign*bell
    const dz=z-mix(top.z,base.z,h)-.179*bell
    return q=>v.set(x+t*q.delta.x+.137*q.amp*bell+.315*q.amp*dx*sign,y+t*q.delta.y+bell*.059*sign*q.amp,z+t*q.delta.z+q.amp*.368*sign*dz)
   })
   const pin=parts[i].pin.position.clone()
   return angle=>{
    const delta=base.clone().sub(E).applyAxisAngle(front,angle).add(E).sub(base)
    const amp=angle*1.06
    shape({delta,amp})
    parts[i].pin.position.copy(pin).addScaledVector(delta,.245);parts[i].pin.position.x+=.136*amp
   }
  }
  const frontM=motion(3,a,V(-.667,-.187,2.157),1),rearM=motion(4,b,V(-1.379,.124,1.978),-1)
  linear([1,2,5,3,4],'armA',42)
  select=i=>i===3?{armA:122}:i===4?{armA:30}:null
  action('演示屈肘',()=>go('armA',129,2.264,26))
  action('演示伸肘',()=>go('armA',26,2.264,129))
  pose=p=>{
    const a=(p.armA-90)*rad
    for(const j of [1,2])turn(j,a,E)
    frontM(a);rearM(a)
  }
 }
 if(id==='spineColumn'){
  linear([0,1,2,3,4,5,7],'vertebraGap',74)
  linear([6],'vertebraGap',-74)
  action('展开 / 拼合',()=>go('vertebraGap',active().vertebraGap>49?0:97))
  select=(i,p)=>i===5?{vertebraGap:p.vertebraGap>53?0:94}:null
  pose=p=>{
   move(4,0,0,p.vertebraGap*.0094)
   move(6,0,0,-p.vertebraGap*.0094)
  }
 }
 return {actions,extent,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function ecology(ctx){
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
 if(id==='gardenSnail'){
  const wink=[4,5].map(i=>warp(i,v=>{
    const x=v.x,y=v.y,z=v.z,f=i===4?clamp((y-.009)/1.058):clamp((-2.519-x)/.552)
    return k=>v.set(x-(x+(i===4?2.334:2.519))*(1-k)*.872,y-(y+(i===4?-.01:.211))*(1-k),z-(z-.214*Math.sign(z))*(1-k)*.785*f)
  }))
  const wave=warp(2,v=>{
   const x=v.x,y=v.y,z=v.z,h=clamp((-y-.72)/.355)
   return a=>v.set(x+.037*h*Math.cos(a-5*x),y+.049*h*Math.sin(a-5*x),z)
  })
  linear([4,5,3],'feelS',64)
  linear([2],'slideS',98,'x')
  linear([0,1],'layer',82)
  select=(i,p)=>i===0?{layer:p.layer>60?0:96}:null
  action('伸缩触角',()=>go('feelS',active().feelS>52?0:98,1.482))
  action('足部慢动作',()=>go('slideS',360,2.586,0,'linear'))
  pose=p=>{
   const a=.214+p.feelS*.00786
   for(let j=0;j<2;j++){
    wink[j](a)
    const x=j?-2.519:-2.334,z=j?-.211:.01
    const pin=parts[j+4].pin.position,v=parts[j+4].cfg.pin
    pin.set(v[0]-(v[0]-x)*(1-a)*.872,z+(v[1]-z)*a,.214+(v[2]-.214)*(.215+a*.785))
   }
   wave(p.slideS*rad)
  }
 }
 if(id==='earthwormBody'){
  const body=[0,1].map(i=>warp(i,v=>{
   const x=v.x,y=v.y,z=v.z,t=(x+3.27)/6.54,center=-1.884+.217*Math.sin(t*1.93*2*pi+.94)+.289*Math.exp(-t*15)
   return p=>{
    const a=t*5*pi-rad*p.pulseE,k=p.waveE*.01
    return v.set(x+.109*k*Math.sin(a),y-(y-center)*.156*k*Math.cos(a),z)
   }
  }))
  linear([0,1],'pulseE',121,'x')
  linear([2,3,4,5,6],'layer',76)
  select=(i,p)=>i===2||i===3?{layer:p.layer>=54?0:96}:null
  action('蠕动慢放',()=>go('pulseE',360,3.06,0,'linear'))
  action('观察体壁',()=>params({layer:88,part:3}))
  pose=p=>body.forEach(f=>f(p))
 }
 if(id==='windSeeds'){
  linear([0,1,2],'floatS',43,'x')
  linear([3,4,5],'hookS',94,'x')
  action('风中姿态',()=>go('floatS',100,4.656,0,'linear'))
  action('钩住 / 松开',()=>go('hookS',active().hookS>50?0:100))
  select=(i,p)=>i===3||i===4?{hookS:p.hookS>59?0:100}:null
  pose=p=>{
   const a=p.floatS*.01
   turn(1,.35*Math.sin(pi*a),V(-1.491,-.774,.411),front,V(-1.361+.588*a,-.774-.498*a,.411-1.873*a+.096*Math.sin(6*a)))
   turn(2,a*2*pi,V(.196,0,.136),up,V(.316+.104*a,.012,.136-.395*a))
   move(4,-.41+.0061*p.hookS,0,0)
  }
 }
 if(id==='newShoots'){
  linear([0,2,3],'runnerV',77)
  linear([4],'leafV',66,'x')
  action('观察子株',()=>go('runnerV',124,2.27,24))
  action('叶缘对照',()=>params({leafV:active().leafV>2?-32:22,part:4}))
  pose=p=>{
   const a=p.runnerV*.01
   parts[3].pivot.scale.setScalar(a);parts[3].pivot.position.copy(V(.057,-.114,-.602)).multiplyScalar(1-a)
   turn(4,p.leafV*rad,V(1.881,.121,-.582),up)
  }
 }
 if(id==='conePea'){
  linear([0,1,2],'coneG',79)
  linear([3,4,5],'podG',74,'x')
  action('开合荚果',()=>go('podG',active().podG>48?0:95,1.827))
  action('分离松籽',()=>go('coneG',active().coneG>48?0:86,1.745))
  select=(i,p)=>i===4?{podG:95}:i===5?{podG:p.podG>49?0:95}:i===2?{coneG:p.coneG>51?0:89}:null
  pose=p=>{
   parts[4].dim=p.podG<12
   const f=p.podG*.01
   turn(5,2.863*f,V(2.592,-.046,0),up,V(2.592+.376*f,-.046-.312*f,0))
   move(2,p.coneG*.0025,-p.coneG*.0061,p.coneG*.009)
  }
 }
 if(id==='forestLayers'){
  const colors=[]
  visit(1,o=>{
   const a=o.geometry.getAttribute('color'),v=o.geometry.attributes.position
   const source=new Float32Array(6*a.count)
   for(let i=0;i<a.count;i++){
    const f=.5+.5*Math.sin(v.getX(i)*2.234+v.getY(i)*1.832+v.getZ(i)*3.311)
    const x=a.getX(i),y=a.getY(i),z=a.getZ(i)
    source.set([x,y,z,Math.min(1,y*(1.84+f*.855)),(.148+.423*f)*y,.22*z],6*i)
   }
   colors.push(t=>{
    for(let i=0,j=0;i<a.count;i++,j+=6)a.setXYZ(i,mix(source[j],source[j+3],t),mix(source[j+1],source[j+4],t),mix(source[j+2],source[j+5],t))
    a.needsUpdate=true
   })
  },'wax')
  linear([1],'liftF',52)
  linear([2,3,4,0],'fallF',54,'x')
  select=(i,p)=>i===0?{viewF:(p.viewF+1)%3}:null
  action('夏色 / 秋色',()=>go('fallF',active().fallF>50?0:100,2.26))
  action('切换层次',()=>next('viewF',3))
  let last
  pose=(p,solo)=>{
   if(p.fallF!==last){colors.forEach(fn=>fn(.01*p.fallF));last=p.fallF}
   show(1,p.viewF===0||solo);show(2,p.viewF!==2||solo)
   move(1,0,p.liftF*.005,p.liftF*.0186);move(2,0,0,p.liftF*.0051)
  }
 }
 if(id==='pondRoles'){
  thin(6,.252,'ice',true)
  const lean=warp(3,v=>{
   const x=v.x,y=v.y,z=v.z
   const a=.59*clamp((y-1.462)*1.8)*clamp((1.59-x)*1.6),s=Math.sin(a),c=Math.cos(a)
   return bent=>bent?v.set(1.014+(x-1.014)*c-(y-1.574)*s,1.574+(x-1.014)*s+(y-1.574)*c,z+.282*a):v.set(x,y,z)
  })
  linear([2,0],'swimP',37,'x')
  select=(i,p)=>i===3?{lookP:1-p.lookP}:i===6?{seeP:(p.seeP+1)%3}:null
  action('鱼游过池塘',()=>go('swimP',active().swimP>61?4:98,3.32))
  action('苍鹭俯身',()=>next('lookP',2))
  let prior
  pose=(p,solo)=>{
    if(prior!==p.lookP){lean(p.lookP);prior=p.lookP}
    move(2,.0324*(p.swimP-45),0,.089*Math.sin(.069*p.swimP))
    show(6,p.seeP!==2||solo)
    visit(6,h=>{h.material.opacity=solo?.53:p.seeP===1?.449:.182},'ice')
  }
 }
 if(id==='islandStrait'){
  linear([0,1,2],'seaI',64)
  linear([3,4],'sizeI',63)
  select=(i,p)=>i===2?{seaI:-46}:i===1?{seaI:p.seaI<0?38:-41}:null
  action('涨水 / 退水',()=>go('seaI',active().seaI>0?-46:42,3.91))
  action('查看陆桥',()=>params({part:2,seaI:-46}))
  pose=(p,solo)=>{
   extend(1,1+.0081*p.seaI/1.149,'y',-1.142)
   show(2,p.seaI<=0||solo)
   for(let i=3;i<=4;i++){
    const b=parts[i].pivot,pt=parts[i].cfg.pin
    b.scale.setScalar(p.sizeI*.01)
    b.position.copy(new T.Vector3(pt[0],pt[1]-.455,pt[2]-.098)).multiplyScalar(1-p.sizeI*.01)
   }
  }
 }
 return {actions,extent,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

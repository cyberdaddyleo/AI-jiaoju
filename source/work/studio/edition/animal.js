import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function animal(ctx){
 const {id,parts,T,params,refresh}=ctx,r=rig(ctx),actions=[]
 const {V,front,move,linear,extend,go,up,right,turn,active,show,bind,spin}=r
 const pi=Math.PI,tau=pi*2,rad=pi/180,clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(x,y,f)=>x+f*(y-x)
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
 if(id==='medusaBell'){
  thin(0,.475,'ice');thin(4,.224,'ice')
  const tend=warp(3,v=>{
    const x=v.x,y=v.y,z=v.z,l=Math.max(0,.5-y)
    return a=>v.set(x*a.r+l*.126*a.z,y+a.up,z*a.r-l*.099*a.z)
  })
  linear([0,1,2,3],'beatJ',132)
  linear([4],'cutJ',68,'x')
  action('搏动慢放',()=>go('beatJ',360,3.174,0,'linear'))
  action('对称面',()=>next('planeJ',2))
  action('转动参考面',()=>{params({planeJ:1,part:4});go('cutJ',180,4.1,0,'linear')})
  select=(i,p)=>i===1?{planeJ:1-p.planeJ}:null
  pose=(p,solo)=>{
   const a=(1-Math.cos(p.beatJ*rad))*.5,z=Math.sin(p.beatJ*rad)
   for(const i of [0,1]){
    const d=parts[i].pivot
    d.scale.set(1-.199*a,1+.164*a,1-.199*a)
    d.position.y=.171*a
   }
   move(2,.117*z,0,.149*a)
   tend({r:1-.199*a,up:.253*a,z})
   parts[3].pin.position.set(1.363*(1-.199*a)+.136*z,-.579+.253*a,1.327*(1-.199*a)-.103*z)
   turn(4,p.cutJ*rad,V(0,0,0),up)
   show(4,p.planeJ||solo)
  }
 }
 if(id==='tidalVertebrates'){
  const centers=ctx.data.originA.map(c=>new T.Vector3(...c))
  linear([0,1,2],'angleV',71,'x')
  select=(i,p)=>({animalView:p.animalView===i+1?0:i+1,angleV:0})
  action('三者对照',()=>params({animalView:0,angleV:0}))
  action('下一个动物',()=>{const i=(active().part+1)%3;params({part:i,animalView:i+1,angleV:0})})
  pose=(p,solo)=>{
    for(let i=0;i<3;i++){
     const obj=parts[i].pivot
     show(i,!p.animalView||i+1===p.animalView||solo)
     obj.quaternion.setFromAxisAngle(up,p.angleV*rad*((p.part===i||p.animalView)?1:0))
     obj.scale.setScalar(p.animalView&&!solo?[1.338,1.767,1.616][i]:1)
     obj.position.copy(centers[i]).multiplyScalar(-obj.scale.x).applyQuaternion(obj.quaternion)
     if(!p.animalView||solo)obj.position.add(centers[i])
    }
  }
 }
 if(id==='reefPartners'){
  const sway=warp(1,v=>{
   const x=v.x,y=v.y,z=v.z,f=clamp((y+.521)*.636),a=x+.53*z
   return t=>v.set(x+f*.19*Math.sin(a+t),y+f*.059*Math.cos(a+t),z+f*.197*Math.cos(a*.618+t))
  })
  linear([0,4],'clownD',-37,'x')
  linear([1,2],'anemoneD',139)
  action('游近 / 游出',()=>go('clownD',active().clownD>53?0:98,3.11))
  action('触手摆动',()=>go('anemoneD',360,3.467,0,'linear'))
  pose=p=>{
   const t=p.clownD*.01,h=Math.sin(t*pi)
   turn(0,.05*h,V(1.26,-.286,1.249),front,V(1.26-1.909*t,-.286-.828*t,1.249-.86*t+.053*Math.sin(t*tau*2)))
   turn(4,-h*.073,V(-1.488,.483,1.189),front,V(-1.488+.519*t,.483-.076*h,1.189+.237*t))
   sway(p.anemoneD*rad)
  }
 }
 if(id==='queenColony'){
  for(let i=0;i<3;i++)thin(i,.604,'ice')
  linear([0,1,3],'forageB',67)
  linear([2],'droneB',83)
  action('工蜂离巢 / 回巢',()=>go('forageB',active().forageB>59?0:100,2.674))
  action('看雄蜂',()=>params({part:2,droneB:81}))
  pose=p=>{
   const k=p.forageB*.01,h=p.droneB*.01
   turn(1,-k*.633,V(-1.712,-.724,1.034),front,V(-1.712-.331*k,-.724-1.523*k,1.034+.782*k))
   turn(2,h*.652,V(1.925,-.815,-.956),front,V(1.925+.215*h,-.815-.663*h,-.956+2.06*h))
  }
 }
 if(id==='walkPairs'){
  linear([0,1,2,4],'lidX',47)
  const hinge=V(-1.864,-.641,.636)
  action('只看足 / 全身',()=>next('legsOnly',2))
  action('打开鞘翅',()=>{params({legsOnly:0,part:2});go('lidX',active().lidX>34?0:56)})
  select=(i,p)=>(i===3||i===7)?{legsOnly:1-p.legsOnly}:i===4?{lidX:49}:null
  pose=(p,solo)=>{
   for(let i=0;i<8;i++)show(i,!p.legsOnly||i===3||i===7||solo)
   visit(2,o=>{
    const sign=o.name.endsWith('_v0')?-1:1
    o.quaternion.setFromAxisAngle(up,-sign*p.lidX*rad*.62)
    o.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(right,p.lidX*rad*.521))
    o.position.copy(hinge).applyQuaternion(o.quaternion).negate().add(hinge)
    if(sign>0)parts[2].pin.position.set(...parts[2].cfg.pin).applyQuaternion(o.quaternion).add(o.position)
   })
  }
 }
 if(id==='monarchCycle'){
  linear([3],'butterTwist',41,'x')
  linear([0,1,2],'butterStep',1.657,'x')
  action('分步展示',()=>{const next=active().butterStep%4+1;params({butterStep:next,part:next-1})})
  action('完整生活史',()=>params({butterStep:4,part:3}))
  pose=(p,solo)=>{
    for(let i=0;i<4;i++)show(i,i<p.butterStep||solo)
    const s=solo?4:p.butterStep
    for(const [j,X,Z] of [[0,-2.32,1.034],[1,-2.046,-1.121],[2,0,-.899]]){
      const k=s===1?2.326:s===2?1.232:s===3?1.032:1
      const x=s<=2?0:s===3?(j===2?1.629:-1.143):X
      const z=s===1?0:s===2?1.147*(j?-1:1):s===3&&j===2?0:Z
      parts[j].pivot.scale.setScalar(k)
      move(j,x-k*X,0,z-k*Z)
    }
    turn(3,p.butterTwist*rad,V(1.594,.097,.368),up,V(1.712,.097,.46))
  }
 }
 if(id==='iceSwimmers'){
  linear([0,1,2],'iceP',36)
  linear([3,4,5],'iceS',38)
  const hinges=ctx.data.flipper.map(a=>new T.Vector3(...a))
  action('企鹅展翅',()=>go('iceP',active().iceP>30?0:53))
  action('海豹抬肢',()=>go('iceS',active().iceS>26?0:54))
  pose=p=>{
   for(let i of [2,5])visit(i,o=>{
    const k=o.name.endsWith('_v0')?0:1,s=k?1:-1
    const a=hinges[(i===2?0:2)+k]
    o.quaternion.setFromAxisAngle(i===2?front:right,(i===2?p.iceP:p.iceS)*rad*s)
    o.position.copy(a).applyQuaternion(o.quaternion).negate().add(a)
    if(!k)parts[i].pin.position.set(...parts[i].cfg.pin).applyQuaternion(o.quaternion).add(o.position)
   })
  }
 }
 if(id==='wingOrigin'){
  linear([0,1,2,3,4,5],'skinWing',-59)
  select=(i,p)=>i===2||i===4?{bonesWing:1-p.bonesWing}:null
  action('只看骨骼 / 复原',()=>next('bonesWing',2))
  action('分层对照',()=>{params({bonesWing:0});go('skinWing',active().skinWing>37?0:97)})
  pose=(p,solo)=>{
   const a=p.bonesWing?0:p.skinWing*.01
   for(let i=0;i<6;i++){
    const skin=i===3||i===5;show(i,!skin||!p.bonesWing||solo)
    move(i,0,(skin?.374:-.417)*a,(skin?-1.811:1.84)*a)
   }
  }
 }
 if(id==='birdBreath'){
  const stages=ctx.data.breaths.map(q=>new T.CatmullRomCurve3(q.map(v=>new T.Vector3(...v))))
  action('两次呼吸慢放',()=>go('airQ',100,8.577,0,'linear'))
  action('下个阶段',()=>{const n=(Math.floor(active().airQ/25)+1)%5;params({airQ:n*25,part:[2,3,4,5,6][n]})})
  linear([2,3,4,5,6],'airQ',37,'x')
  linear([1],'liftW',31)
  const pivot=V(-.666,.419,.195)
  select=i=>i>=3&&i<6?{airQ:(i-2)*25}:null
  pose=p=>{
   const f=p.airQ*.04,period=Math.min(3,Math.floor(f))
   const target=stages[period].getPointAt(f-period)
   parts[6].pivot.position.copy(target);parts[6].pin.position.set(0,0,0)
   visit(1,o=>{
    if(!o.name.endsWith('_v1'))return
    o.quaternion.setFromAxisAngle(right,p.liftW*rad)
    o.position.copy(pivot).applyQuaternion(o.quaternion).negate().add(pivot)
    parts[1].pin.position.set(...parts[1].cfg.pin).applyQuaternion(o.quaternion).add(o.position)
   })
   for(const i of [3,5]){
    const k=1-.126*Math.cos(f*pi)
    extend(i,k,'y',-.74);extend(i,k,'z',0)
    extend(i,1-.066*Math.cos(f*pi),'x',i===3?.396:-1.12)
   }
  }
 }
 if(id==='bigCats'){
  const anchor=ctx.data.snouts.map(v=>new T.Vector3(...v))
  linear([0,1,2],'turnCat',47,'x')
  action('切换分类等级',()=>next('rankCat',3))
  action('找出同属',()=>params({part:4,rankCat:1}))
  pose=(p,solo)=>{
   for(let i=0;i<3;i++)turn(i,p.turnCat*rad,anchor[i],up)
   show(4,p.rankCat>=1||solo);show(3,p.rankCat===2||solo)
  }
 }
 return {actions,extent,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

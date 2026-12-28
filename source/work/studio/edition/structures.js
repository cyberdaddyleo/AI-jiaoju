import {burette,graduated,face} from './glassface.js'
import {rig} from './drive.js'
import {lcd,titratable,plotTitration} from './meters.js'
export function structures(ctx){
 const {id,parts,T,params}=ctx,r=rig(ctx)
 const {V,turn,spin,linear,move,extend,go,active,front,up,right}=r,actions=[]
 const rad=Math.PI/180,pi=Math.PI
 let pose=()=>{},select=null,release=()=>{},pulse=null,animating=null
 const visit=(i,fn,kind)=>parts[i].pivot.children.filter(n=>n.isMesh&&(!kind||n.material.userData.kind===kind)).forEach(fn)
 function glass(i,opacity=.189,kind='ice',solid=false){
  visit(i,o=>{
    o.castShadow=false
    o.userData.pickLayer=1
    const mat=o.material
    Object.assign(mat,{transparent:true,opacity,side:solid?T.FrontSide:T.DoubleSide,roughness:.196,depthWrite:false})
    mat.forceSinglePass=true
  },kind)
 }
 function waterline(i,z,bottom){
  return y=>{
   visit(i,o=>{
    if(o.material.userData.kind==='resin'){
     o.scale.y=(y-bottom)/(z-bottom)
     o.position.y=(1-o.scale.y)*bottom
    }else o.position.y=y-z
   })
   parts[i].pin.position.y=y
  }
 }
 function variant(j){
  for(const {i,pin} of parts){
   const at=ctx.data.variants[j].pins[i]
   pin.position.fromArray(at)
   visit(i,o=>{o.visible=!/_v[0-9]+$/.test(o.name)||o.name.endsWith('_v'+j)})
  }
 }
 function layer(i,v,k){
  visit(i,o=>{o.visible=v},k)
 }
 function displace(ids,mapper){
  const entries=[]
  for(const i of ids){
   const pin=parts[i].pin.position,org=pin.clone(),delta=mapper(org,i)
   entries.push(k=>pin.copy(org).addScaledVector(delta,k))
   visit(i,o=>{
    const g=o.geometry,a=g.attributes.position,base=[],movement=[],v=new T.Vector3()
    for(let j=0;j<a.count;j++){
     const u=new T.Vector3().fromBufferAttribute(a,j)
     base.push(u);movement.push(mapper(u,i))
    }
    entries.push(k=>{
     for(let j=0;j<a.count;j++){
      v.copy(base[j]).addScaledVector(movement[j],k)
      a.setXYZ(j,v.x,v.y,v.z)
     }
     a.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
    })
   })
  }
  return amount=>entries.forEach(fn=>fn(amount))
 }
 // Horizontal slices of a glass vessel. Radius is piecewise linear in height.
 function vessel(profile){
   const planes=[{z:profile[0][1],r:profile[0][0],v:0}]
   for(const [r,z] of profile.slice(1)){
    const a=planes.at(-1)
    planes.push({r,z,v:a.v+(z-a.z)*(a.r*a.r+a.r*r+r*r)/3})
   }
   function here(z){
    const b=planes.findIndex(q=>q.z>=z)
    if(b<1)return b===0?planes[0]:planes.at(-1)
    const a=planes[b-1],q=planes[b],r=a.r+(q.r-a.r)*(z-a.z)/(q.z-a.z)
    return {r,z,v:a.v+(z-a.z)*(a.r*a.r+a.r*r+r*r)/3}
   }
   function level(v){
    let lo=planes[0].z,hi=planes.at(-1).z
    for(let n=0;n<21;n++){
     const z=(lo+hi)/2
     if(here(z).v<v)lo=z
     else hi=z
    }
    return here((lo+hi)*.5)
   }
   function adapt(i,x,a,b){
    const pin=parts[i].pin.position.clone(),tasks=[]
    visit(i,o=>{
     if(o.material.userData.kind==='porcelain'){
      tasks.push((lo,hi)=>{
       const k=hi.r/here(b).r
       o.scale.set(k,1,k);o.position.set(x*(1-k),hi.z-b,0)
      })
      return
     }
     const geom=o.geometry,attr=geom.attributes.position,base=attr.array.slice()
     const slice=[]
     for(let j=0;j<attr.count;j++)slice.push(Math.max(0,Math.min(42,Math.round((base[j*3+1]-a)*42/(b-a)))))
     const radii=Array.from({length:43},(_,j)=>here(a+(b-a)*j/42).r)
     tasks.push((lo,hi)=>{
       const row=radii.map((r,j)=>{
        const z=lo.z+(hi.z-lo.z)*j/42
        return [z,here(z).r/r]
       })
       for(let j=0;j<attr.count;j++){
        const [z,k]=row[slice[j]]
        attr.setXYZ(j,x+(base[j*3]-x)*k,z,base[j*3+2]*k)
       }
       attr.needsUpdate=true
       geom.computeVertexNormals();geom.computeBoundingSphere();geom.computeBoundingBox()
     })
    })
    const f=(pin.y-a)/(b-a)
    return (lo,hi)=>{
     const z=lo.z+(hi.z-lo.z)*f,k=here(z).r/here(pin.y).r
     parts[i].pin.position.set(x+(pin.x-x)*k,z,pin.z*k)
     for(const run of tasks)run(lo,hi)
    }
   }
   return {here,level,adapt}
 }
 if(ctx.data.organic){
  const rows=ctx.data.variants
  const sizes=rows.map(()=>[])
  for(let i=0;i<3;i++)visit(i,o=>{
    const j=Number(o.name.split('_v').at(-1))
    const centers=rows[j].balls[i].map(v=>new T.Vector3(...v))
    const geom=o.geometry,pos=geom.attributes.position,rest=pos.array.slice(),origin=new Float32Array(rest.length)
    const v=new T.Vector3()
    for(let k=0;k<pos.count;k++){
      v.fromBufferAttribute(pos,k)
      const c=centers.reduce((u,w)=>v.distanceToSquared(u)<v.distanceToSquared(w)?u:w)
      c.toArray(origin,k*3)
    }
    let last=1
    sizes[j].push(k=>{
      if(k===last)return
      last=k
      for(let z=0;z<rest.length;z++)pos.array[z]=origin[z]+k*(rest[z]-origin[z])
      pos.needsUpdate=true;geom.computeBoundingBox();geom.computeBoundingSphere()
    })
  },'porcelain')
  linear([0,1,2],'radius',79)
  pose=(p,solo)=>{
   variant(p.compound)
   sizes[p.compound].forEach(fn=>fn(p.radius/100))
  }
  actions.push({name:'切换分子',run:()=>params({compound:(active().compound+1)%rows.length})})
 }
 if(id==='saltCell'){
  const separate=displace([1,2,3],v=>v.clone().divideScalar(1.365).round().multiplyScalar(1.365))
  glass(6,.164,'ice')
  pose=(p,solo)=>{
   const k=p.spacing/100
   separate(k-1)
   for(const i of [2,3,5])r.show(i,solo||p.level===0||p.level===3)
   for(const i of [4,5,6])parts[i].pivot.scale.setScalar(k)
   r.show(4,solo||p.level!==3);r.show(6,solo||p.level===2)
  }
  actions.push({name:'配位 / 完整',run:()=>params(active().level===2?{level:0,part:0}:{level:2,part:6})})
 }
 if(id==='diamondWeb'){
  glass(4,.212,'ice')
  pose=(p,solo)=>{
   r.show(4,solo||p.frame===1)
   r.show(3,solo||p.shells>0)
   if(!solo&&p.shells===1)for(const k of ['porcelain','wax'])layer(3,false,k)
   for(const {pivot} of parts)pivot.scale.setScalar(solo?1:[1.921,1.199,1][p.shells])
  }
  actions.push({name:'就近观察',run:()=>params(active().shells?{shells:0,frame:1,part:2}:{shells:2,frame:0,part:1})})
 }
 if(id==='graphiteStack'){
  pose=(p,solo)=>{
   for(const i of [0,4])move(i,solo?0:p.glide*.01645)
   r.show(1,p.count>=1||solo);r.show(2,p.count>=2||solo)
   r.show(3,solo||p.glide===0&&p.count===2)
   parts[3].pivot.scale.y=solo?1:1+.956/1.074*p.layer*.01
  }
  actions.push({name:'滑移 / 复位',run:()=>go('glide',active().glide>70?0:100,2.17)})
 }
 if(id==='molecularShape'){
  glass(4,.32,'ice',true)
  pose=(p,solo)=>{
   variant(p.form)
   parts[4].away=!solo&&!p.cloud
   if(parts[4].away)layer(4,false)
  }
  actions.push({name:'下一种分子',run:()=>params({form:(active().form+1)%4})})
 }
 if(id==='isomerPair'){
  const [center,direction]=ctx.data.axis.map(a=>new T.Vector3(...a))
  direction.normalize()
  linear([0],'twist',142)
  pose=(p,solo)=>{
   turn(0,p.twist*rad,center,direction)
   r.show(5,p.rack===1||solo)
  }
  actions.push({name:'绕单键转动',run:()=>go('twist',360,4.12,0,'linear')})
 }
 if(id==='benzeneRing'){
  glass(3,.481,'ice',true);glass(4,.563,'ice',true);glass(5,.133,'ice',true)
  pose=(p,solo)=>{
   r.show(3,p.orbitals===2||solo);r.show(4,p.orbitals===1||solo);r.show(5,!!p.plane||solo)
  }
  actions.push({name:'切换成键示意',run:()=>{
   const v=(active().orbitals+1)%3
   params({orbitals:v,part:[2,4,3][v]})
  }})
 }
 if(id==='hydrationShell'){
  pose=(p,solo)=>{
    variant(p.ion)
    parts[4].away=!solo&&!p.lines
    if(parts[4].away)layer(4,false)
  }
  actions.push({name:'切换离子',run:()=>params({ion:1-active().ion,part:2-active().ion})})
 }
 if(id==='distillation'){
  glass(0,.196,'ice',true);glass(1,.796,'resin',true);glass(2,.269,'ice',true)
  glass(3,.236,'ice',true);glass(4,.279,'ice',true);glass(5,.269,'ice',true)
  glass(6,.164,'ice',true)
  linear([1],'progress',-235);linear([7],'progress',144)
  const left=-2.143,rightX=2.417,low=-1.619
  const center=V(left,0,-.135),radius=.839,high=radius*(1+Math.sin(.148))
  const bubble=parts[3].pivot.children.find(o=>o.isMesh&&o.material.userData.kind==='gold')
  const drops=[]
  for(let j=0;j<5;j++){
   const current=j===0?bubble:bubble.clone()
   if(j>0)parts[3].pivot.add(current)
   drops.push(current)
  }
  const stream=parts[7].pivot.children.find(o=>o.isMesh&&o.material.userData.kind==='pearl')
  const water=parts[7].pivot.children.find(o=>o.isMesh&&o.material.userData.kind==='resin')
  const draws=[]
  visit(1,o=>{
   const g=o.geometry,a=g.attributes.position,base=[]
   for(let n=0;n<a.count;n++)base.push(new T.Vector3().fromBufferAttribute(a,n))
   draws.push((k,w)=>{
    for(let i=0;i<a.count;i++){
     const v=base[i],z=v.y-center.y,t=(radius+z)*k-radius
     const s=Math.sqrt(Math.max(0,(radius*radius-t*t)/Math.max(.0001,radius*radius-z*z)))
     const f=o.material.userData.kind==='wax'?.974*s:s
     a.setXYZ(i,left+(v.x-left)*f,center.y+t+(o.material.userData.kind==='wax'?.033*Math.sin(w*211+5*v.x):0),v.z*f)
    }
    a.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
   })
  })
  const volume=h=>h*h*(3*radius-h)
  pose=(p,solo)=>{
   const u=p.progress/100,v=Math.max(0,(u-.28)/.72)
   const target=volume(high)*(1-v*.382)
   let l=0,h=high
   for(let i=0;i<14;i++){
    const mid=(h+l)/2
    if(volume(mid)>target)h=mid
    else l=mid
   }
   for(const f of draws)f(h/high,u)
   for(let j=0;j<drops.length;j++){
    const drop=drops[j],q=(u*4.3+j*.218)%1
    drop.visible=(u>.08&&q<Math.min(1,(u-.08)/.2))||solo
    drop.position.set(q*3.961,-.239*q*3.961,0)
   }
   const t=solo?.834:v
   parts[7].away=t<=0
   water.visible=t>0
   water.scale.y=Math.max(.001,t);water.position.y=low*(1-t)
   stream.visible=t>.001&&t<.991
   stream.position.y=-(1.222-.52*t)*((u*11.098)%1)
   parts[7].pin.position.y=low+.253*t
  }
  actions.push({name:'演示 / 暂停',run:()=>go('progress',100,10,0,'linear')})
 }
 if(id==='daniellCell'){
  for(const i of [2,3,4])glass(i,.196,'ice',true)
  glass(3,.348,'resin',true);glass(4,.599,'resin',true)
  select=(i,p)=>i===8?{circuit:1-p.circuit}:null
  const needle=parts[6].pivot.children.find(o=>o.material?.userData.kind==='wax')
  const origin=V(0,-.092,1.277)
  const paths=[ctx.data.route.slice(0,6),ctx.data.route.slice(6)].map(rows=>new T.CatmullRomCurve3(rows.map(q=>new T.Vector3(...q))))
  const es=parts[7].pivot,components=es.children.filter(o=>o.isMesh)
  const stream=paths.flatMap(path=>[0,.5].map(t=>{
   const g=new T.Group()
   es.add(g)
   for(const o of components)g.add(t===0&&path===paths[0]?o:o.clone())
   return {path,t,g}
  }))
  const tints=[]
  visit(4,o=>tints.push([o.material,o.material.color.clone()]),'resin')
  const alter=[]
  for(const i of [0,1])visit(i,o=>{
    const g=o.geometry,a=g.attributes.position,base=a.array.slice()
    alter.push(u=>{
      for(let j=0;j<a.count;j++){
       const y=base[3*j+1],z=base[3*j+2],depth=Math.max(0,Math.min(1,(-.16-y)*13))
       a.setZ(j,z+(i?.029:-.032)*depth*u*(z-.113)/.057)
      }
      a.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
    })
  },'steel')
  pose=(p,solo)=>{
    const k=p.discharge/100
    for(const [m,c] of tints){m.color.copy(c).lerp(new T.Color(2,3,3),k*.61);m.opacity=.599-.292*k}
    for(const f of alter)f(k)
    needle.quaternion.setFromAxisAngle(front,p.circuit?-.524+.266*k:.849)
    needle.position.copy(origin).applyQuaternion(needle.quaternion).negate().add(origin)
    visit(8,o=>{o.position.y=p.circuit?-.078:.003},'rubber')
    parts[8].pin.position.y=p.circuit?2.071:2.149
    layer(5,solo||!!p.circuit,'gold')
    parts[7].away=!solo&&!p.circuit
    for(const {path,t,g} of stream){
     const q=(t+2.97*k)%1
     g.visible=solo||!!p.circuit
     g.position.copy(path.getPointAt(q))
    }
    parts[7].pin.position.copy(stream[0].g.position)
  }
  actions.push({name:'接通 / 断开',run:()=>params({circuit:1-active().circuit,part:6})},{name:'演示放电',run:()=>{params({circuit:1});go('discharge',100,10.8,0,'linear')}})
 }
 if(id==='paperBands'){
  glass(6,.127,'ice',true);glass(6,.548,'resin',true)
  linear([2],'front',1/.24)
  const ratios=[.25,.5,.81]
  for(let i=0;i<3;i++)linear([3+i],'front',1/(.24*ratios[i]))
  pose=(p,solo)=>{
    const val=solo?10:p.front
    const base=-1.036
    extend(2,Math.max(.001,val*.1),'y',base)
    for(let j=0;j<3;j++){
      const h=.24*ratios[j]*val
      move(3+j,0,0,h)
      parts[3+j].pin.position.y=base
    }
  }
  actions.push({name:'演示展开',run:()=>go('front',10,7.29,0,'linear')})
 }
 if(id==='sandFilter'){
  for(const i of [1,3,6])glass(i,i===3?.44:.158,'ice',true)
  glass(5,.461,'resin',true);glass(7,.724,'resin',true)
  linear([7],'passage',188)
  const drop=parts[7].pivot.children.find(o=>o.material?.userData.kind==='pearl')
  const water=parts[7].pivot.children.find(o=>o.material?.userData.kind==='resin')
  pose=(p,solo)=>{
    const u=solo?.74:p.passage/100
    const k=solo?1:Math.max(.001,Math.cbrt(1-u))
    parts[5].pivot.scale.setScalar(k);move(5,0,0,-.156*(1-k))
    r.show(5,solo||u<1)
    water.scale.y=Math.max(.001,u);water.position.y=-1.671*(1-u)
    parts[7].pin.position.y=-1.671+.361*u
    parts[7].away=u<=.001
    water.visible=u>.001
    drop.visible=!solo&&!p.layer&&u>0&&u<1
    drop.position.y=-.058-(u*14%1)*(.999-.511*u)
  }
  actions.push({name:'演示过滤',run:()=>{params({layer:0});go('passage',100,8.33,0,'linear')}})
 }
 if(id==='phaseTap'){
  glass(0,.171,'ice',true);glass(1,.866,'resin',true);glass(2,.785,'resin',true);glass(3,.262,'ice',true)
  glass(4,.213,'ice',true);glass(5,.698,'resin',true)
  const {here,level,adapt}=vessel(ctx.data.profile)
  const x=.239,a=here(.142),b=here(1.233),d=here(1.942)
  const top=adapt(1,x,1.233,1.942),low=adapt(2,x,.142,1.233)
  linear([1,2],'drained',-216)
  linear([5],'drained',100*.683**2/b.v)
  const knob=V(x,-.521,.033)
  const animate=()=>{
    go('drained',100,Math.max(1.83,active().drained===100?7.93:(100-active().drained)*.088),active().drained===100?0:active().drained,'linear')
    params({part:3})
  }
  select=i=>{if(i===3){animate();return {part:3}}}
  pose=(p,solo)=>{
    const t=solo?.471:p.drained*.01,mid=level(b.v*(1-t))
    low(a,mid);top(mid,level(d.v-b.v*t))
    r.show(2,t<1);r.show(5,t>0)
    const up=r.running()&&!solo
    visit(3,o=>{
      o.quaternion.setFromAxisAngle(front,up?pi*.5:0)
      o.position.copy(knob).applyQuaternion(o.quaternion).negate().add(knob)
    },'enamel')
    const h=t*b.v/.683**2,k=h/.712
    visit(5,o=>{o.scale.y=Math.max(.001,k);o.position.y=-1.857*(1-k)},'resin')
    visit(5,o=>{o.visible=up&&t<1;o.position.y=-(1.1-h)*(t*16%1)},'pearl')
    layer(5,t<1,'enamel')
    parts[5].pin.position.y=-1.857+.594*h
  }
  actions.push({name:'开关活塞',run:animate})
 }
 if(id==='lightPath'){
  for(const i of [1,2]){
   glass(i,.135,'ice',true);glass(i,i===1?.179:.31,'resin',true)
  }
  glass(3,.258,'ice',true)
  select=(i,p)=>i===5?{lit:1-p.lit,part:p.lit?5:3}:null
  pose=(p,solo)=>{
   const lit=solo||!!p.lit,k=p.light/100
   r.show(3,lit)
   layer(4,lit,'gold')
   visit(5,o=>{o.position.y=p.lit?-.038:0},'rubber')
   for(const i of [3,4])visit(i,o=>{
    const m=o.material
    m.emissive.set(0xff6816);m.emissiveIntensity=1.83*k;m.color.setScalar(.086+k*.528)
   },'gold')
   visit(3,o=>{o.material.opacity=.31*k;o.material.emissive.set(0xffa923);o.material.emissiveIntensity=k},'ice')
  }
  actions.push({name:'打开 / 关闭',run:()=>params({lit:1-active().lit,part:active().lit?1:3})})
 }
 if(id==='buckminster'){
  for(const i of [3,4]){glass(i,.7,'ice');glass(i,.551,'pearl')}
  pose=(p,solo)=>{
   for(const i of [3,4]){
    const all=solo||p.faces===4||p.faces===i-1
    const present=all||p.faces===1
    parts[i].away=!present
    for(const kind of ['pearl','enamel'])layer(i,present,kind)
    layer(i,all,'ice')
   }
  }
  actions.push({name:'下一种着色',run:()=>params({faces:(active().faces+1)%5})})
 }
 if(id==='leftRight'){
  glass(5,.136,'ice',true)
  const nodes=[],span=1.829
  for(let i=0;i<5;i++){
   const pin=parts[i].pin,orig=pin.position.clone()
   const side=i===4?1:-1
   nodes.push([pin,orig,side,i,''])
   visit(i,o=>nodes.push([o,null,o.name.endsWith('_v1')?1:-1,i,o.material.userData.kind]))
  }
  const center=new T.Vector3(),q=new T.Quaternion()
  const point=(a,sign,k)=>a.sub(center.set(span*sign,0,0)).applyQuaternion(q).add(center.multiplyScalar(1-k))
  r.bind([0,1,2,3,4],(a,i,state)=>b=>params({merge:state.merge+(a.x>0?-1:1)*(b.x-a.x)*100/span}))
  pose=(p,solo)=>{
   r.show(5,solo||!!p.mirror&&p.merge===0)
   const k=solo?.17:p.merge*.01
   for(const [o,pin,s,i,kind] of nodes){
    q.setFromAxisAngle(up,s<0?0:p.rotate*rad)
    if(pin)point(o.position.copy(pin),s,k)
    else{
      o.quaternion.copy(q)
      point(o.position.set(0,0,0),s,k)
      const wire=s>0&&k>=.892
      o.visible=!wire||kind==='wax'||(kind==='enamel'&&i>1&&p.rotate%360!==0)
      if(s>0&&kind==='wax')o.visible=wire
    }
   }
  }
  actions.push({name:'合拢 / 分开',run:()=>go('merge',active().merge>49?0:100,2.46)})
 }
 if(id==='alkenePair'){
  glass(6,.173,'ice',true)
  linear([0,3,6],'elev',73)
  pose=(p,solo)=>{
   r.show(6,solo||!!p.flat)
   for(const {pivot} of parts)pivot.quaternion.setFromAxisAngle(right,p.elev*rad)
  }
  actions.push({name:'对照平面',run:()=>params({flat:1-active().flat})})
 }
 if(id==='iceHex'){
  glass(5,.253,'ice',true)
  pose=(p,solo)=>{
   for(const i of [1,3,6])r.show(i,solo||p.extent>0)
   r.show(4,solo||p.extent>1)
   r.show(5,solo||p.hollow===1)
   for(const {pivot} of parts)pivot.scale.setScalar(solo?1:[1.69,1.478,1][p.extent])
   for(const {pivot} of parts)pivot.position.y=!solo&&!p.extent?-1.051:0
  }
  actions.push({name:'扩大 / 缩小范围',run:()=>params({extent:(active().extent+1)%3,part:0})})
 }
 if(id==='atomicOrbitals'){
  glass(2,.839,'resin',true);glass(3,.854,'resin',true);glass(4,.198,'ice',true)
  pose=(p,solo)=>{
   variant(p.orb)
   r.show(1,solo||!!p.axes)
   parts[3].away=p.orb===0
   parts[4].away=p.orb===0||!solo&&!p.node
   if(parts[4].away)layer(4,false)
   visit(2,o=>{o.material.opacity=p.orb?.883:.424},'resin')
  }
  actions.push({name:'下一个轨道',run:()=>params({orb:(active().orb+1)%9,part:2})})
 }
 if(id==='cubicCell'){
  const L=1.125
  const spots=parts.map(q=>q.pin.position.clone())
  const groups=[]
  for(let i=1;i<=3;i++)visit(i,o=>{
   const g=o.geometry,attr=g.attributes.position,v=Number(o.name.split('_v').at(-1))
   // Every disconnected sphere has its own centre. The faces on the
   // symmetry planes stay rigid when the cell is opened for counting.
   const c=new T.Vector3(),base=attr.array.slice(),arr=[],idx=g.index?.array
   const parent=Array.from({length:attr.count},(_,i)=>i)
   const root=i=>parent[i]===i?i:parent[i]=root(parent[i])
   const link=(i,j)=>{i=root(i);j=root(j);if(i!==j)parent[j]=i}
   if(idx)for(let k=0;k<idx.length;k+=3){link(idx[k],idx[k+1]);link(idx[k],idx[k+2])}
   const cluster=new Map()
   for(let j=0;j<attr.count;j++){
    const n=root(j)
    if(!cluster.has(n))cluster.set(n,new T.Vector3())
    cluster.get(n).add(c.fromBufferAttribute(attr,j))
   }
   for(const v of cluster.values()){
    const max=Math.max(Math.abs(v.x),Math.abs(v.y),Math.abs(v.z))
    for(const key of ['x','y','z'])v[key]=i===2?0:i===1||Math.abs(v[key])>=.92*max?Math.sign(v[key])*L:0
   }
   for(let j=0;j<attr.count;j++)arr.push(cluster.get(root(j)))
   groups.push((p,solo)=>{
    const id=p.section<2?0:p.lattice+1
    o.visible=id===v&&(i===1||i===2&&p.lattice===1||i===3&&p.lattice===2)
    if(!o.visible)return
    const k=p.section===1?[L,L*.8660254,L*.70710678][p.lattice]/.411:1
    const gap=p.section===3?.364:0
    for(let j=0;j<attr.count;j++){
      const a=arr[j],x=base[3*j],y=base[3*j+1],z=base[3*j+2]
      attr.setXYZ(j,k*x+a.x*(1+gap-k),k*y+a.y*(1+gap-k),k*z+a.z*(1+gap-k))
    }
    attr.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
   })
  })
  pose=(p,solo)=>{
    parts[2].away=p.lattice!==1
    parts[3].away=p.lattice!==2
    for(const fn of groups)fn(p,solo)
    const scale=solo?1:[1.078,.781,1.343,1.02][p.section]
    for(const {i,pin,pivot} of parts){
     pivot.scale.setScalar(scale)
     pin.position.copy(spots[i]).multiplyScalar(i>0&&p.section===3?1.364:1)
    }
  }
  actions.push({name:'剖切 / 摊开',run:()=>params({section:active().section===2?3:2})})
 }
 if(id==='crystalSeed'){
  glass(0,.192,'ice',true);glass(0,.353,'resin',true)
  const center=V(-1.385,0,-.275)
  linear([2],'grow',113)
  pose=(p,solo)=>{
   const k=solo?1:.176+.824*p.grow/100
   parts[2].pivot.scale.setScalar(k);parts[2].pivot.position.copy(center).multiplyScalar(1-k)
   visit(0,o=>{o.material.opacity=.496-.172*k},'resin')
  }
  actions.push({name:'观察生长',run:()=>go('grow',100,5.64,0)})
 }
 if(id==='acidCurve'){
  glass(0,.18,'ice',true);glass(1,.324,'ice',true);glass(2,.252,'ice',true);glass(3,.731,'resin',true)
  const draw=lcd(ctx,4,1.037,-.146,.011,3.163,2.682)
  const x=-1.671,axis=V(x,-.343,-.091)
  const {here,level,adapt}=vessel(ctx.data.profile)
  const lo=here(-1.838),cap=here(-1.041).v,fill=adapt(3,x,-1.838,-1.041)
  let last=''
  linear([0],'v',-20);linear([2,3],'v',118);linear([4],'v',730/3.163/15.37,'x')
  select=(i,p)=>i===1?{v:10*(1+p.ca)}:i===5||i===6?{v:p.v+(i===5?.1:-.1)}:null
  pose=(p,solo,show)=>{
    const k=(2.139-.05*p.v)/2.139
    visit(0,o=>{o.scale.y=k;o.position.y=.135*(1-k)},'resin')
    visit(1,o=>{
     o.quaternion.setFromAxisAngle(front,p.v>0&&p.v<40?.499:0)
     o.position.copy(axis).applyQuaternion(o.quaternion).negate().add(axis)
    },'enamel')
    visit(1,o=>{o.visible=solo||p.v>0&&p.v<40},'pearl')
    const ph=titratable(p)
    visit(3,o=>o.material.color.set(ph<6.96?0xf98573:ph>7.04?0x3297e4:0x2fd7b1))
    fill(lo,level(cap*(20+p.v)/60))
    const key=p.ca+'.'+p.v+'!'+show
    if(last!==key){draw((g,w,h)=>plotTitration(g,w,h,p,show));last=key}
  }
  actions.push({name:'滴至计量点',run:()=>go('v',10*(1+active().ca),3.55,0)})
 }
 if(id==='steelDrop'){
  glass(1,.242,'ice')
  linear([5],'rust',122,'x')
  const particles=[]
  visit(4,o=>{
    const g=o.geometry,a=g.attributes.position,raw=a.array.slice()
    particles.push(k=>{
     for(let i=0;i<a.count;i++)a.setX(i,raw[3*i]+Math.sign(raw[3*i])*k)
     a.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
    })
  },'porcelain')
  pose=(p,solo)=>{
   const k=p.rust*.01
   r.show(1,solo||p.cover===1)
   const z=solo?1:.061+Math.max(0,(k-.25)/.75)*1.948
   r.show(5,solo||k>.15)
   extend(5,z,'y',-.314)
   parts[5].pin.position.y=-.201
   for(const run of particles)run(1.518*(k*4.2%1))
   move(2,0,0,-.144+.174*(k*3.41%1))
  }
  actions.push({name:'演示腐蚀',run:()=>go('rust',100,9.25,0,'linear')})
 }
 if(id==='bondGallery'){
  glass(5,.133,'ice',true)
  const cycle=()=>params({densityView:(active().densityView+1)%3})
  select=(i,p)=>i===0||i===1?{latticeCore:1-p.latticeCore}:i===4?{densityView:2}:i===5?{densityView:1}:{}
  pose=(p,solo)=>{
    r.show(4,solo||p.densityView!==1);r.show(5,solo||p.densityView!==0)
    visit(0,o=>{
      o.castShadow=!p.latticeCore
      const faded=p.latticeCore&&!solo
      if(!!o.material.transparent!==!!faded)o.material.needsUpdate=true
      Object.assign(o.material,{opacity:faded?.218:1,depthWrite:!faded,transparent:!!faded,side:T.FrontSide})
      o.userData.pickLayer=faded?1:0
    })
  }
  actions.push({name:'电子表示',run:cycle},{name:'透视晶格',run:()=>params({latticeCore:1-active().latticeCore})})
 }
 if(id==='waterBridge'){
  glass(6,.105,'ice',true)
  linear([0,1],'apart',-112,'x')
  linear([3,5],'apart',112,'x')
  const pull=()=>go('apart',active().apart>47?0:100,2.74)
  select=i=>{if(i===4)pull();return {}}
  visit(4,o=>Object.assign(o.material,{transparent:true,opacity:1,side:T.FrontSide}))
  pose=(p,solo)=>{
   r.show(5,solo||p.pairs===1);r.show(6,solo||p.envelope===1)
   const f=solo?0:.01*p.apart,d=f*.576
   for(const i of [0,1,2])move(i,-d)
   for(const i of [3,5])move(i,d)
   visit(6,o=>o.position.x=o.name.endsWith('_v0')?-d:d)
   parts[6].pin.position.x=-2.322-d
   extend(4,1+d*1.48,'x',.397)
   for(const mat of parts[4].mats)mat.opacity=Math.max(.09,1-f)
   r.show(4,solo||p.apart<88)
  }
  actions.push({name:'拉开 / 靠近',run:pull},{name:'外形开关',run:()=>params({envelope:1-active().envelope})})
 }
 if(id==='dispersionPair'){
  for(const i of [2,3])glass(i,.118,'ice',true)
  linear([2,3],'phaseD',165,'x')
  linear([0],'clearance',-141,'x');linear([1],'clearance',141,'x')
  const reverse=()=>go('phaseD',active().phaseD>0?-98:98,1.883)
  select=i=>{if(i===4)reverse();return {}}
  pose=(p,solo)=>{
   const f=solo?0:p.clearance*.01
   move(0,-.332*f);move(1,.332*f)
   move(2,-.332*f+p.phaseD*.00184);move(3,.332*f+p.phaseD*.00184/(1+f)**2)
   extend(4,1+f*.385,'x',0)
   for(const m of parts[4].mats)Object.assign(m,{transparent:true,side:T.FrontSide,opacity:solo?1:Math.max(.19,Math.abs(p.phaseD)*.01/(1+f)**1.81)})
  }
  actions.push({name:'另一瞬间',run:reverse})
 }
 if(id==='alloyRack'){
  for(const [i,x] of [-2.449,0,2.678].entries()){
   lcd(ctx,4,x,-1.104,-1.292,1.734,.361,281)((g,w,h)=>{
    g.fillStyle='#0f293b';g.fillRect(0,0,w,h)
    g.fillStyle=['#ffe4a1','#c9ebff','#ffbd91'][i]
    g.font='bold '+Math.round(h*.583)+'px system-ui';g.textAlign='center';g.textBaseline='middle'
    g.fillText(['Cu + Zn','Fe + C','Cu'][i],w/2,h*.47)
   })
  }
  spin([0],'rimDeg',V(-2.449,0,.078))
  linear([3,2],'stripBack',-98)
  const open=()=>go('stripBack',active().stripBack>58?0:100,1.6)
  pose=(p,solo)=>{
   turn(0,p.rimDeg*rad,V(-2.449,0,.078))
   extend(3,solo?1:1-p.stripBack*.00609,'y',-1.061)
  }
  actions.push({name:'显露铜芯',run:open})
 }
 if(id==='waferDie'){
  glass(5,.143,'ice',true)
  const wire=displace([4],v=>{
   const d=Math.max(Math.abs(v.x-2.141),Math.abs(v.z))
   const t=Math.max(0,Math.min(1,(d-.692)/.35))
   return V(0,0,.691-1.364*t)
  })
  const pickup=()=>go('takeDie',active().takeDie>61?0:100,1.352)
  linear([3,5],'layer',68)
  linear([1],'takeDie',78)
  select=i=>{if(i===1||i===0)pickup();return {}}
  pose=(p,solo)=>{
   const f=solo?0:p.takeDie*.01
   move(1,.29*f,-.311*f,.841*f)
   wire(solo?0:p.layer*.01)
  }
  actions.push({name:'提取裸片',run:pickup})
 }
 if(id==='fiberCable'){
  glass(0,.179,'ice',true)
  const pts=ctx.data.lightTrace.map(a=>new T.Vector3().fromArray(a)),loc=V(0,0,.325)
  const play=()=>go('signal',100,5.894,0,'linear')
  linear([4],'layer',-85,'x');linear([5,6],'signal',100/4.495,'x')
  select=i=>{if(i===0||i===5||i===6)play();return {}}
  pose=p=>{
   const x=-1.011+4.495*p.signal*.01
   let k=1;while(k<pts.length-1&&pts[k].x<x)k++
   const a=pts[k-1],b=pts[k],q=a.clone().lerp(b,(x-a.x)/(b.x-a.x))
   turn(5,Math.atan2(b.y-a.y,b.x-a.x),loc,front,q)
   for(const mat of parts[5].mats){mat.emissive.set(mat.userData.kind==='resin'?'#ff3912':'#ffdd86');mat.emissiveIntensity=.818}
   for(const mat of parts[6].mats){mat.emissive.set('#ff8c24');mat.emissiveIntensity=.544}
  }
  actions.push({name:'脉冲 / 暂停',run:play})
 }
 if(id==='glassCloth'){
  glass(2,.154,'ice',true);glass(4,.165,'ice',true)
  linear([0,1],'layer',84)
  linear([3,4],'layer',-95)
  const see=()=>params({matrix:active().matrix>30?11:76})
  select=(i,p)=>i===2||i===4?{matrix:p.matrix>30?11:76}:{}
  pose=(p,solo)=>{
    for(const i of [2,4]){
     visit(i,o=>o.material.opacity=solo?.549:.0068*p.matrix,'ice')
     r.show(i,solo||i===4||p.matrix>0)
     if(p.matrix===0&&!solo&&i===4)visit(4,o=>o.visible=false,'ice')
    }
  }
  actions.push({name:'树脂透明度',run:see})
 }
 if(id==='hexoseBridge'||id==='cyclicHexoses'){
  const next=()=>params({compound:(active().compound+1)%ctx.data.variants.length})
  select=(i,p)=>i===0?{sugarView:(p.sugarView+1)%3}:{}
  pose=(p,solo)=>{
   parts[4].away=parts[3].away=false
   variant(p.compound)
   if(p.sugarView<2&&!solo)r.show(4,false)
   if(p.sugarView===0&&!solo)r.show(3,false)
  }
  actions.push({name:'换一种糖',run:next},{name:'逐层显示',run:()=>params({sugarView:(active().sugarView+1)%3})})
 }
 if(id==='sulfurValence'){
  select=(i,p)=>i===5?{revealValence:0,part:2}:i===0||i===2?{revealValence:1}:i===1||i===3?{guideShape:+!p.guideShape}:{}
  actions.push({name:'核对价态',run:()=>params({revealValence:+!active().revealValence})})
  pose=(p,solo)=>{
   r.show(4,solo||p.guideShape);r.show(5,solo||p.revealValence)
   visit(4,o=>o.visible=solo||!!p.guideShape&&p.layer<3)
   parts[4].away=!p.guideShape||p.layer>=3
  }
 }
 if(id==='emberPair'){
  const fronts=[-1.435,1.435].map(x=>lcd(ctx,6,x,-1.19,-1.51,1.446,.453,251))
  let mode,discrete=true,life=0
  const reduced=matchMedia('(prefers-reduced-motion:reduce)').matches
  function nameplates(gas){
    fronts.forEach((display,j)=>display((g,w,h)=>{
      const rich=gas&&j
      g.fillStyle=rich?'#a13616':'#07505c';g.fillRect(0,0,w,h)
      g.fillStyle='#faffed';g.textAlign='center';g.textBaseline='middle';g.font='bold '+h*.606+'px sans-serif'
      g.fillText(rich?'氧气':'空气',w*.5,h*.544)
    }))
  }
  const tongues=[]
  for(const i of [2,3]){
    visit(i,o=>{
     const k=o.material.userData.kind,f=k==='ice'?1:k==='resin'?.56:.325
     const x=i===2?-1.435:1.435
     const m=o.material
     m.transparent=true;m.depthWrite=false;m.roughness=1;m.userData.separateShade=true
     m.opacity=f===1?.493:f===.56?.889:1
     m.side=T.DoubleSide;m.forceSinglePass=true;m.emissive.set(f===1?'#ed4606':f===.56?'#ff9a14':'#fff7ac')
     o.castShadow=false;o.renderOrder=f===1?3:f===.56?2:1
     const g=o.geometry,a=g.attributes.position,base=a.array.slice()
     tongues.push((t,p)=>{
      const power=!p.atmos||i===2?.489:1
      const b=power*(1+.034*Math.sin(t*11.2+f)+.026*Math.cos(t*7.64*f+.14))
      const wide=.423+power*.564
      const dx=.093*Math.sin(t*4.916+3.5*f)*wide
      m.emissiveIntensity=(f===1?.99:f===.56?1.24:2.65)+Math.cos(t*5.61+1.32*f)*.061
      for(let j=0;j<a.count;j++){
        const u=j*3,y=base[u+1]+.159
        a.setXYZ(j,(base[u]-x)*wide+x+dx*y*y+.021*y*Math.cos(10*y-9.71*t+f),y*b-.14,wide*base[u+2]+.03*y*Math.cos(6*y-5.39*t))
      }
      a.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
     })
    })
  }
  const now=(t,p)=>tongues.forEach(fn=>fn(t,p))
  animating=()=>!discrete
  pulse=(t,dt)=>{if(!discrete){life+=dt;now(life,active())}}
  for(const i of [4,5])glass(i,.19,'ice',true)
  linear([4,5],'clarity',-64,'x')
  select=(i,p)=>i===1?{freezeFlame:+!p.freezeFlame}:i===4||i===5?{clarity:p.clarity>50?11:96}:i===0?{}:{atmos:+!p.atmos}
  pose=(p,solo)=>{
   discrete=reduced||solo||!!p.freezeFlame
   if(mode!==p.atmos){mode=p.atmos;nameplates(mode)}
   now(life,p)
   for(const i of [4,5])visit(i,o=>o.material.opacity=solo?.396:.00298*p.clarity,'ice')
   parts[2].pin.position.y=.154;parts[3].pin.position.y=p.atmos?.519:.154
  }
  actions.push({name:'更换气体',run:()=>params({atmos:+!active().atmos})},{name:'定格 / 继续',run:()=>params({freezeFlame:+!active().freezeFlame})})
 }
 if(id==='cylinderEye'){
  glass(0,.168,'ice',true);glass(2,.756,'resin',true)
  const s=lcd(ctx,4,1.14,-.248,.179,3.597,2.774,241)
  const wet=waterline(2,-1.509+.061*28.6,-1.509)
  const see=()=>params({tiltEye:0})
  linear([0,1,2],'fillMl',1/.061)
  linear([3],'tiltEye',1/.078)
  linear([4],'tiltEye',1/.24)
  select=(i,p)=>i===3?{tiltEye:p.tiltEye===0?2.1:p.tiltEye>0?-2.1:0}:i===4?{tiltEye:0}:{}
  let prev
  pose=p=>{
   const v=p.fillMl,key=[v,p.tiltEye,p.checkMl].join('/')
   if(prev===key)return
   wet(-1.509+.061*v)
   move(3,0,0,(v-28.6+p.tiltEye)*.061)
   s((g,w,h)=>graduated(g,w,h,p))
   prev=key
  }
  actions.push({name:'回到平视',run:see},{name:'遮住读数',run:()=>params({checkMl:+!active().checkMl})})
 }
 if(id==='buretteScale'){
  for(const i of [0,5,6])glass(i,.191,'ice',true)
  glass(1,.812,'resin',true);glass(6,.726,'resin',true)
  const boards=[.48,2.671].map((x,j)=>lcd(ctx,3+j,x,-.195,.412,1.901,2.557,295)),sum=lcd(ctx,7,1.578,-.171,-1.431,3.668,.673,247)
  const wet=waterline(1,2.194-.1211*17.54,-1.102)
  const play=()=>{const f=active().endMl;go('endMl',Math.min(25,f+3.32),2.54,f,'linear')}
  linear([0,1],'endMl',-1/.1211)
  linear([2],'startMl',-1/.1211)
  linear([3],'startMl',-1/.145);linear([4],'endMl',-1/.145)
  select=(i,p)=>{
   if(i===5)play()
   return i===7?{checkMl:+!p.checkMl}:{}
  }
  let prev
  pose=p=>{
   const key=[p.startMl,p.endMl,p.checkMl].join('/')
   if(prev===key)return
   const delta=p.endMl-p.startMl
   wet(2.194-.1211*p.endMl)
   move(2,0,0,(1.68-p.startMl)*.1211)
   visit(6,o=>{o.scale.y=(.014+.0217*delta)/.391;o.position.y=(1-o.scale.y)*-2.35},'resin')
   boards.forEach((s,i)=>s((g,w,h)=>burette(g,w,h,i?p.endMl:p.startMl,i,p.checkMl)))
   sum((g,w,h)=>{
    const {rect,label}=face(g,w,h)
    rect(0,0,w,h,'#133446')
    label(p.checkMl?p.endMl.toFixed(2)+' − '+p.startMl.toFixed(2)+' = '+delta.toFixed(2)+' mL':'放出体积  =  终读数 − 初读数',w*.5,h*.52,h*.339,'#c2fff0')
   })
   prev=key
  }
  actions.push({name:'放液 / 暂停',run:play},{name:'回到起点',run:()=>params({startMl:4,endMl:4})})
 }
 if(id==='saltLamp'){
  glass(0,.153,'ice',true);glass(1,.147,'resin',true);glass(7,.295,'ice',true)
  const img=lcd(ctx,8,1.651,-.746,-.867,.944,.773,379)
  const wire=displace([3],v=>V(0,0,1.35*Math.min(1,Math.max(0,(.739-v.x)/1.523))))
  let last
  linear([2,3],'heightProbe',100/1.35)
  const toggle=()=>go('heightProbe',active().heightProbe<70?100:0,1.46)
  const next=()=>params({fluidChoice:(active().fluidChoice+1)%3,part:1})
  select=(i,p)=>{
   if(i===2||i===7){toggle();return {}}
   return i===8||i<=1?{fluidChoice:(p.fluidChoice+1)%3}:{}
  }
  pose=(p,solo)=>{
   const flow=p.heightProbe<86,lit=flow&&p.fluidChoice===2
   move(2,0,0,p.heightProbe*.0135)
   wire(p.heightProbe*.01)
   r.show(4,solo||p.particles&&p.fluidChoice===2)
   r.show(5,solo||p.particles&&p.fluidChoice===2)
   r.show(6,solo||p.particles&&p.fluidChoice===1)
   visit(7,o=>{
    const m=o.material,k=m.userData.kind
    if(k==='gold')o.visible=lit
    if(['wax','gold','ice'].includes(k)){
      m.emissive.set(k==='wax'?'#ffe47a':'#ff9508')
      m.emissiveIntensity=lit?(k==='wax'?3:k==='gold'?.873:.719):0
      if(k==='ice')m.opacity=lit?.687:.232
    }
   })
   const key=[flow,lit,p.fluidChoice].join('/')
   if(key!==last){
    img((g,w,h)=>{
     const {rect,label}=face(g,w,h)
     rect(0,0,w,h,'#102d3a')
     label(['蒸馏水','蔗糖水','食盐水'][p.fluidChoice],w*.5,h*.283,h*.291,'#f0fbff')
     label(flow?lit?'灯亮':'无明显光':'已提起',w*.5,h*.731,h*.218,lit?'#ffe672':'#96ded5')
    })
    last=key
   }
  }
  actions.push({name:'切换溶液',run:next},{name:'提起 / 浸入',run:toggle})
 }
 if(id==='silicaCorner'){
  for(const i of [2,3,4,5,6])glass(i,i===2?.308:.242,'ice',true)
  const step=()=>params({part:1,neighbors:(active().neighbors+1)%5})
  linear([1],'neighbors',2,'x')
  select=(i,p)=>i===0?{neighbors:0}:i===1?{neighbors:(p.neighbors+1)%5}:i===2?{facesSi:0,part:0}:{}
  pose=(p,solo)=>{
   for(const q of parts)q.pivot.scale.setScalar(!solo&&!p.neighbors?1.784:1)
   r.show(2,p.facesSi||solo)
   for(let i=3;i<7;i++){
    const visible=p.neighbors>=i-2
    r.show(i,solo||visible)
    for(const key of ['enamel','ice'])visit(i,o=>o.visible=solo||visible&&!!p.facesSi,key)
   }
  }
  actions.push({name:'连接下一个',run:step},{name:'显隐辅助面',run:()=>params({facesSi:+!active().facesSi})})
 }
 if(id==='alloyCell'){
  const nodes=[-1.965,1.965].map(x=>{
   const dots=[]
   for(let i=-2;i<=2;i++)for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++)if((i+j+k)%2===0)dots.push(V(x+i*.674,j*.674,k*.674))
   return dots
  })
  const shrink=displace([0,1,2,3,4,6,7],(v,i)=>{
   let best,small=1e10
   for(const pt of nodes[i>3?1:0]){
    const len=pt.distanceToSquared(v)
    if(len<small){small=len;best=pt}
   }
   return best.clone().sub(v)
  })
  linear([0,1,4],'layer',100/.923);linear([3,7],'layer',-100/.923)
  linear([2,6],'metalSize',53,'x')
  const pin=()=>params({metalSize:active().metalSize>60?41:100})
  select=(i,p)=>i===5?{connectSix:1,metalSize:47}:i===8?{connectSix:0,part:5}:{}
  pose=(p,solo)=>{
   shrink(solo?0:1-p.metalSize/100)
   r.show(8,solo||p.connectSix)
   extend(8,solo?1:1+.00923*p.layer/.674,'y',0)
  }
  actions.push({name:'改变球径',run:pin})
 }
 if(id==='micelleCut'){
  const close=()=>go('cutMicelle',active().cutMicelle>50?0:100,1.124)
  linear([3],'cutMicelle',55,'x')
  select=(i,p)=>{
   if(i===3||i===0){close();return i===3?{part:0}:{}}
   return i===1?{cutMicelle:100}:i===2?{part:1,cargoMicelle:0}:{}
  }
  glass(3,1,'resin',true);glass(3,1,'porcelain',true);glass(3,1,'enamel',true)
  pose=(p,solo)=>{
   r.show(2,solo||p.cargoMicelle);r.show(4,solo||p.waterMicelle)
   const f=solo?0:p.cutMicelle*.01
   move(3,2.036*f,-1.329*f,.471*f)
   r.show(3,solo||p.cutMicelle<100)
   for(const mat of parts[3].mats){
    mat.opacity=1-Math.max(0,f-.561)/.439
    mat.depthWrite=f<.571
    mat.transparent=f>.561
   }
   parts[2].dim=parts[1].dim=f<.54
  }
  actions.push({name:'开合剖面',run:close})
 }
 if(id==='rubberNetwork'){
  const L=2.046,w=2*pi*5.43/(2*L),a=.242
  const deform=displace([0,1,2,3],v=>V(0,a*Math.sin(w*v.x),a*Math.cos(w*v.x)))
  const toggle=()=>go('strainR',active().strainR>48?0:75,1.691)
  linear([4],'strainR',-100/L,'x');linear([5],'strainR',100/L,'x')
  select=(i,p)=>{if(i!==3)toggle();return {}}
  pose=(p,solo)=>{
   const scale=solo?1:1+.01*p.strainR
   r.show(3,solo||p.linkR)
   deform(Math.sqrt(1+(1-scale**2)/(a*w)**2)-1)
   for(let i=0;i<4;i++)extend(i,scale,'x',0)
   for(let i=4;i<=5;i++)move(i,(i===4?-1:1)*(scale-1)*L)
  }
  actions.push({name:'拉伸 / 复原',run:toggle})
 }
 if(id==='poreAdsorb'){
  glass(0,.162,'ice',true)
  glass(0,.64,'resin',true)
  const points=ctx.data.trails.map(([a,b])=>[new T.Vector3(...a),new T.Vector3(...b)])
  const loc=new T.Vector3()
  const play=()=>{const a=active().loadedCarbon;go('loadedCarbon',100,5.29,a>=81?0:a,'linear')}
  linear([0,2],'loadedCarbon',24.2,'x')
  select=(i,p)=>{
   if(i===2||i===0)play()
   if(i===3)return {showPore:0,part:1}
   if(i===1)return {showPore:+!p.showPore}
   return {}
  }
  pose=(p,solo)=>{
   const f=p.loadedCarbon*.3
   visit(0,o=>{o.material.opacity=.746-f*.022},'resin')
   visit(2,o=>{
    const i=+o.name.match(/_v([0-9]+)$/)[1],[a,b]=points[i]
    const t=solo?1:Math.max(0,Math.min(1,(f*1.105-i)/4.149))
    loc.lerpVectors(a,b,t)
    loc.y+=Math.sin(pi*t)*(.539+.035*(i%7));loc.z+=Math.sin(pi*t)*.858
    o.position.copy(loc).sub(b)
    if(i===Math.max(0,Math.min(29,Math.floor(f*1.105-1.96))))parts[2].pin.position.copy(loc)
   })
   r.show(3,solo||p.showPore)
  }
  actions.push({name:'演示 / 暂停',run:play},{name:'返回起点',run:()=>params({loadedCarbon:0})})
 }
 if(id==='isotopeArc'){
  const lcdBoard=lcd(ctx,9,.519,-.416,-1.454,4.751,.931,209)
  const play=()=>go('progressIon',100,4.378,0,'linear')
  const b=-2.391,z=-.45
  const pt=(t,r,i)=>V(b+r*(1-Math.cos(pi*t)),-.013-.018*i,z+r*Math.sin(pi*t))
  linear([2,3,5,6],'progressIon',20,'x')
  linear([4,7,8],'fieldMag',-36,'x')
  let prev
  select=(i,p)=>{
   if(i===0||i===1||i===3||i===6)play()
   if(i===9)return {guideArc:+!p.guideArc}
   return {}
  }
  pose=(p,solo)=>{
   const factor=100/p.fieldMag
   const key=String(p.fieldMag)
   for(let i=0;i<2;i++){
    const j=i*3+2,r0=i?2.3793:2.163
    const f=solo?1:factor
    const r1=r0*f
    const t=Math.min(1,p.progressIon*.01*(i?1:1.1))
    r.show(j,solo||p.guideArc)
    extend(j,f,'x',b);extend(j,f,'y',z)
    parts[j+1].pivot.position.copy(pt(t,r1,i)).sub(pt(.49,r0,i))
    move(j+2,(r1-r0)*2,0,0)
    for(const m of parts[j+2].mats){
     m.emissive.set(i?'#f9a234':'#32eaef')
     m.emissiveIntensity=t===1?.684:.052
    }
    visit(j,o=>{o.material.emissive.set(i?'#f9a234':'#32eaef');o.material.emissiveIntensity=.437;o.castShadow=false})
   }
   if(prev!==key){
    lcdBoard((g,w,h)=>{
     const {rect,label}=face(g,w,h)
     rect(0,0,w,h,'#0c3448')
     label('相对半径',w*.177,h*.449,h*.267,'#d2f7ff')
     label('²⁰Ne⁺   '+(20*factor).toFixed(1),w*.483,h*.467,h*.282,'#6ef2da')
     label('²²Ne⁺   '+(22*factor).toFixed(1),w*.822,h*.467,h*.282,'#ffcc77')
     rect(w*.042,h*.815,w*.907,h*.018,'#4e7088')
    })
    prev=key
   }
  }
  actions.push({name:'重放 / 暂停',run:play},{name:'落点对照',run:()=>params({progressIon:100})})
 }
 return {actions,select,update(p,t,show,solo){r.update(p,solo);pose(p,solo,show)},tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!animating?.(),dispose:()=>{r.dispose();release()}}
}

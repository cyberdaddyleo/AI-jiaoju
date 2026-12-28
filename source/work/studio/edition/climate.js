import {rig} from './drive.js'
export function climate(ctx){
 const {id,parts,T,params,refresh}=ctx,r=rig(ctx),actions=[]
 const {V,front,move,linear,extend,go,up,right,turn,active,show}=r
 let pose=()=>{},select=null
 if(id==='loessGully'){
  linear([4],'deposits',122)
  pose=(p,solo)=>{if(solo){extend(4,1,'y',-.41);return}extend(4,.459+.00972*p.deposits,'y',-.41)}
  actions.push({name:'泥沙淤积',run:()=>go('deposits',100,3.99,0)})
 }
 if(id==='raisedBed'){
  linear([3],'deposit',116);linear([4],'depth',188)
  pose=(p,solo)=>{
   const d=(p.deposit-34)*.008+.022
   extend(3,solo?1:1+d/.529,'y',-.632)
   extend(4,solo?1:.49+.00865*p.depth,'y',-.122)
   if(!solo)parts[4].pivot.position.y+=d
   parts[3].pin.position.y=-.119
  }
  actions.push({name:'冲淤演变',run:()=>go('deposit',100,4.84,0)})
 }
 if(id==='riceSteps'){
  linear([4],'crop',135)
  let last=-1
  const shoots=parts[4].pivot.children.filter(o=>o.isMesh).map(o=>{
   const g=o.geometry,a=g.attributes.position,s=new Float32Array(a.count),h=new Float32Array(a.count)
   for(let i=0;i<a.count;i++){
    const y=a.getY(i);s[i]=-.466+.184*Math.floor((y+.474)/.184)
    h[i]=y-s[i]
   }
   return {s,h,g,a,o}
  })
  pose=(p,solo)=>{
    const q=p.crop
    if(last===q)return
    last=q
    const factor=.19+.01147*q,grain=Math.max(0,Math.min(1,(q-61)/31))
    for(const m of parts[3].mats)m.color.setRGB(1+3*q/100+2*grain,1-.13*q/100,1-.0088*q)
    for(const {a,g,s,h,o} of shoots){
     for(let i=0;i<a.count;i++)a.setY(i,s[i]+h[i]*factor)
     a.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
     const t=Math.max(0,(q-56)/44)
     if(o.material.userData.kind==='pearl'){
      o.visible=q>=62
      o.material.color.setRGB(.64+1.05*grain,1.18-.33*grain,.59-.351*grain)
     }else o.material.color.setRGB(.51+2.24*t,1.14-.254*t,.569-.321*t)
    }
    parts[4].pin.position.y=-.098+.066*factor
  }
  actions.push({name:'生长演示',run:()=>go('crop',100,6.4,0)})
 }
 if(id==='atoll'){
  linear([0],'sink',-54)
  const liquids=[]
  for(const i of [3,4]){
   for(const o of parts[i].pivot.children)if(o.isMesh&&o.material.userData.kind==='ice'){
    o.castShadow=false;liquids.push(o);o.material.transparent=true
   }
  }
  pose=(p,solo)=>{
   let k=solo?1:1-.00696*p.sink
   extend(0,k,'y',-.687)
   parts[0].away=!solo&&p.sink>=82&&!p.under
   parts[3].away=!solo&&p.sink<38&&!p.under
   for(const o of liquids){
    o.material.opacity=p.under&&!solo?.178:1;o.material.depthWrite=solo||!p.under
    o.userData.pickLayer=p.under&&!solo?2:0
   }
  }
  actions.push({name:'岛礁演化',run:()=>go('sink',100,7.9,0,'linear')},{name:'水下透视',run:()=>params({under:1-active().under})})
 }
 if(id==='lunarClock'){
  const center=V(-.894,0,.18),zAxis=V(0,0,1),k=Math.PI/180
  const dot=(j,a)=>Math.atan2(a.z-center.z,center.x-a.x)/k
  r.bind([2,3],(start,i,p)=>{
   let last=dot(0,start),value=p.phase
   return b=>{
    let a=dot(0,b)
    value+=((a-last+540)%360)-180
    last=a;params({phase:(value%360+360)%360})
   }
  },zAxis)
  linear([4],'phase',106,'x')
  const Moon=parts[4].pivot.children.find(o=>o.isMesh&&o.material.userData.kind==='print')
  const dark=new T.Color('#27364b')
  for(const idx of [2,4]){
   const ball=idx===4?Moon:parts[2].pivot.children.find(o=>o.isMesh&&o.material.userData.kind==='print')
   const objectCenter=idx===4?V(2.346,0,.351):V(-2.32,0,.179)
   const g=ball.geometry,C=g.attributes.color,A=g.attributes.position
   const pt=new T.Vector3(),b=new T.Color(),src=new T.Color(),count=C.count
   const base=C.clone(),h=new Float32Array(count),d=new Float32Array(count)
   for(let i=0;i<count;i++){
    pt.fromBufferAttribute(A,i).sub(objectCenter).normalize()
    h[i]=pt.x;d[i]=pt.z*.8660254+pt.y*.5
   }
   const old=ball.material
   old.dispose()
   ball.material=new T.MeshBasicMaterial({vertexColors:true,toneMapped:false})
   const phase=th=>{
    const sx=Math.sin(th),sz=-Math.cos(th)
    for(let i=0;i<count;i++){
     const light=idx===2?-h[i]:h[i]*sx+d[i]*sz
     const glow=Math.min(1,Math.max(0,(light+.018)*32))
     src.fromBufferAttribute(base,i)
     b.copy(dark).multiplyScalar(.87+src.g*.39).lerp(src,glow)
     b.multiplyScalar(glow?1.02+.14*Math.max(0,light):1)
     C.setXYZ(i,Math.min(1,b.r),Math.min(1,b.g),Math.min(1,b.b))
    }
    C.needsUpdate=true
   }
   if(idx===2)phase(0);else Moon.userData.renderFace=phase
  }
  let last=null
  pose=(p,solo)=>{
   const th=p.phase*k
   move(2,1.426*(1-Math.cos(th)),-1.426*Math.sin(th),0)
   if(p.phase!==last){Moon.userData.renderFace(th);last=p.phase}
  }
  actions.push({name:'演示一周',run:()=>go('phase',360,17.66,0,'linear')},
   {name:'下一月相',run:()=>params({phase:(Math.floor(active().phase/45)*45+45)%360})})
 }
 if(id==='mangroveTide'){
  linear([4],'surge',147)
  for(const o of parts[4].pivot.children)if(o.isMesh){
   o.castShadow=false;o.material.transparent=true;o.material.depthWrite=false;o.material.side=T.FrontSide
   o.material.opacity=.647
  }
  pose=(p,solo)=>{
   const h=solo?0:-.411+.00707*p.surge
   extend(4,1+h/1.118,'y',-1.133)
   for(const o of parts[4].pivot.children)if(o.isMesh)o.material.opacity=solo?.971:p.part===5||p.part===3?.231:.663
  }
  actions.push({name:'涨潮 / 退潮',run:()=>go('surge',active().surge>=56?0:100,4.399)})
 }
 if(id==='mountainRail'){
  linear([5],'journey',28,'x')
  pose=(p,solo)=>{move(5,solo?0:(p.journey-50)*.0356);parts[5].pin.position.x=solo?0:p.journey<32?.81:p.journey>68?-.81:0}
  actions.push({name:'通过峡谷',run:()=>go('journey',100,5.216,0,'linear')})
 }
 if(id==='oceanFloor'){
  linear([7,8],'survey',20,'x')
  const origin=ctx.data.track
  for(const o of parts[8].pivot.children)if(o.isMesh){
   o.renderOrder=7;o.castShadow=false;o.material.depthTest=false;o.material.depthWrite=false;o.material.transparent=true;o.material.opacity=.943
  }
  for(const o of parts[6].pivot.children)if(o.isMesh){
   o.material.transparent=true;o.material.depthWrite=false;o.material.side=T.FrontSide;o.castShadow=false;o.userData.pickLayer=2
  }
  pose=(p,solo)=>{
    const [x,z]=origin[p.survey],delta=x-.91
    move(7,delta)
    move(8,delta)
    extend(8,(1.067-z)/(1.067-ctx.data.trackBase),'y',1.067)
    for(const m of parts[6].mats)m.opacity=solo?.784:p.opacity/100
  }
  actions.push({name:'起航测深',run:()=>go('survey',100,10.826,0,'linear')})
 }
 return {actions,select:(i,p)=>select?.(i,p),tick:r.tick,running:r.running,dispose:r.dispose,
  update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

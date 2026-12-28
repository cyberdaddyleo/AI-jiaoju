/** Bernoulli trials in a Galton display. The same eight bits determine the
 * contacts, the final numbered bin and the reading. The parabolic segments
 * illustrate the outcomes and are not a stochastic rigid-body simulation. */
export function pins(ctx,r){
 const {T,data,parts,params,refresh}=ctx
 const source=parts[3].pivot.children.find(x=>x.isMesh)
 const replicas=new T.InstancedMesh(source.geometry,source.material,65)
 replicas.frustumCulled=false;replicas.castShadow=true
 replicas.instanceMatrix.setUsage(T.DynamicDrawUsage)
 parts[3].pivot.add(replicas)
 const matrix=new T.Matrix4(),colors=[0x087fbc,0xe48322,0x109a91,0xe44e23].map(c=>new T.Color(c))
 const interval=.236,flight=2.44
 let task=null,rows=[],p,alone=false,stamp='',amount=0,last=0
 function route(sample){
  const bins=new Uint8Array(9)
  rows=data.runs[sample.right][sample.batch].map(raw=>{
   const path=[0]
   let k=0
   for(let bit=0;bit<8;bit++){k+=raw>>bit&1;path.push((k-bit*.5-.5)*.646)}
   const n=bins[k]++,row=Math.floor(n/4),offset=[1,2,0,3][n%4]
   return {path,x:path[8]+(offset-1.5)*.14,y:-2.317+.133*row,k}
  })
 }
 function at(i,t){
  const {x,y,path}=rows[i]
  if(t>=flight)return [x,y]
  if(t<=.358)return [0,2.441-.575*(t/.358)**2]
  const step=(t-.358)/.212
  if(step<8){
   const j=Math.max(0,Math.floor(step)),u=step-j
   return [path[j]+(path[j+1]-path[j])*u,1.866-.367*j+.142*u-.509*u*u]
  }
  const q=(t-.358-8*.212)/(flight-.358-8*.212)
  return [path[8]+(x-path[8])*q,-1.07+(y+1.07)*q*q]
 }
 function draw(){
  if(alone)return
  let n=0
  for(let i=0;i<rows.length;i++){
   if(i>=amount&&(!task||i>=task.to))break
   const t=i<amount?flight:task.t-(i-task.from)*interval
   if(t<0)break
   const [x,y]=at(i,t)
   replicas.setMatrixAt(n,matrix.makeTranslation(x,y-2.442,.081))
   replicas.setColorAt(n,t<flight?colors[3]:colors[rows[i].k===4?1:rows[i].k<4?0:2]);n++
  }
  replicas.count=n;replicas.instanceMatrix.needsUpdate=true
  if(replicas.instanceColor)replicas.instanceColor.needsUpdate=true
  replicas.boundingSphere=null;replicas.boundingBox=null
 }
 function update(q,solo){
  const key=q.right+'/'+q.batch
  if(key!==stamp){stamp=key;task=null;route(q)}
  if(q.balls!==last||solo)task=null
  alone=solo;p=q;amount=last=q.balls
  replicas.visible=!solo;source.visible=true
  if(!solo)draw()
 }
 function launch(n){
  if(!p||alone)return
  if(task){task.paused=!task.paused;refresh();return}
  if(amount>=64)params({balls:0})
  task={from:amount,to:Math.min(amount+n,64),t:0,paused:false}
  refresh()
 }
 function tick(t,dt){
  if(!task||task.paused||alone)return
  task.t+=dt
  const newCount=Math.max(amount,Math.min(task.to,task.from+1+Math.floor((task.t-flight)/interval)))
  if(newCount!==amount){
   if(newCount>=task.to)task=null
   last=newCount;params({balls:newCount})
  }
  draw()
 }
 return {update,tick,select(i){if(i===0)launch(1)},running:()=>!!task&&!task.paused,dispose(){task=null;replicas.dispose()},
   actions:[{name:'落一颗',run:()=>launch(1)},{name:'连放 / 暂停',run:()=>launch(64)},
            {name:'清空',run:()=>{task=null;params({balls:0})}}]}
}


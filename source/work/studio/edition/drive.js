/** Common kinematic joints. A mesh, its click target and its pin always share the
 * same pivot. Distances are specified in authoring metres and converted once. */
export function rig({T,parts,assembly,params,refresh,m}){
 const V=(x,y,z)=>new T.Vector3(x,z,-y),front=V(0,-1,0),up=V(0,0,1),right=V(1,0,0)
 let p,solo=false,task=null,tweening=false,previous
 const show=(i,v)=>{parts[i].away=!v;for(const node of parts[i].pivot.children)if(node.isMesh)node.visible=!!v}
 const move=(i,x=0,y=0,z=0)=>parts[i].pivot.position.set(x,z,-y)
 const turn=(i,a,origin,axis=front,destination=origin)=>{
  const item=parts[i].pivot
  item.quaternion.setFromAxisAngle(axis,a)
  item.position.copy(origin).applyQuaternion(item.quaternion).negate().add(destination)
 }
 const extend=(i,k,axis,pt)=>{
  const item=parts[i].pivot
  item.scale[axis]=k
  item.position[axis]=(1-k)*pt
 }
 const bind=(ids,fn,normal=front)=>{
  for(const i of ids){
   const holder=parts[i].pivot
   holder.userData.draggable=true
   holder.userData.drag=(ray,hit)=>{
    if(solo)return
    task=null
    const plane=new T.Plane().setFromNormalAndCoplanarPoint(normal,hit.point)
    const point=new T.Vector3()
    const take=r=>r.intersectPlane(plane,point)
    const start=take(ray)?.clone()
    if(!start)return
    const go=fn(start,i,{...p})
    if(go)return ray=>{const b=take(ray);if(b)go(b)}
   }
  }
 }
 const linear=(ids,key,slope,axis='y')=>{
  bind(ids,(a,i,state)=>b=>params({[key]:state[key]+(b[axis]-a[axis])*slope}))
 }
 const spin=(ids,key,center,mult=1,period=360)=>{
  bind(ids,(a,i,state)=>{
   const c=typeof center==='function'?center(i):center
   if(Math.hypot(a.x-c.x,a.y-c.y)<.048)return
   const az=b=>Math.atan2(b.y-c.y,b.x-c.x)
   let angle=az(a),total=state[key]
   return b=>{
    const next=az(b),k=next-angle
    total+=Math.atan2(Math.sin(k),Math.cos(k))*180/Math.PI*mult
    angle=next
    if(period){
     if(total<0)total+=period*Math.ceil(-total/period)
     if(total>period)total-=period*Math.floor(total/period)
    }
    params({[key]:total})
   }
  })
 }
 const go=(key,to,seconds=1.39,from=p[key],mode='soft',wrap=0)=>{
  if(task){task=null;return}
  if(solo)return
  if(from===to)return
  previous=p[key]
  task={key,from,to,seconds,mode,wrap,t:0}
  refresh()
 }
 const tick=(t,dt)=>{
  if(!task)return
  const a=task
  a.t+=dt
  const u=Math.min(1,a.t/a.seconds),s=a.mode==='linear'?u:u*u*(3-2*u)
  if(u===1)task=null
  tweening=true
  const value=a.from+(a.to-a.from)*s
  try{params({[a.key]:a.wrap&&value>a.wrap?value%a.wrap:value})}finally{tweening=false}
 }
 return {update(q,alone){
   if(!tweening&&task&&(alone||previous!==q[task.key]))task=null
   solo=alone;p=q;previous=task?p[task.key]:undefined
  },V,front,up,right,show,move,turn,extend,bind,linear,spin,go,tick,
  running:()=>!!task,cancel(){task=null},dispose(){task=null},active:()=>p,alone:()=>solo}
}


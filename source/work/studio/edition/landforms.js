import {regional} from './regional.js'
import {climate} from './climate.js'
import {rig} from './drive.js'
/** Terrain coordinates are in Blender metres before the projection is fitted. */
export function landforms(ctx){
 const {id,parts,T,params,refresh}=ctx
 if(id==='waterTable'){
  const r=rig(ctx)
  r.linear([3],'head',124)
  return {update(q,t,labels,solo){
   r.update(q,solo)
   const h=solo?0:q.head*.007
   r.extend(3,1+h/.644,'y',-.536)
   for(const i of [4,5]){
    const side=i===4?-1:1
    const z=Math.atan2(h,1.18)
    r.show(i,solo||q.head!==0)
    r.turn(i,-side*z+(h>0?Math.PI:0),r.V(side*1.065,-1.971,-.215))
    parts[i].pivot.position.y+=h*.5
   }
  },actions:[{name:'丰水 / 枯水',run:()=>params({head:r.active().head<0?56:-34,part:3})}]}
 }
 if(id==='portLink'){
  const r=rig(ctx),trolley=2.41
  const f=x=>Math.max(0,Math.min(1,x))
  r.bind([4,5,6],(a,i,p)=>b=>params({transfer:p.transfer+(b.y-a.y)*26-(b.x-a.x)*33}))
  return {update(p,t,vis,solo){
   r.update(p,solo)
   const x=solo?0:p.transfer,y=trolley*f((x-25)/50)
   const h=.809*f(x/25)-.761*f((x-75)/25)
   r.move(4,0,y,h);r.move(6,0,y,0)
   r.move(5,0,y,0);r.extend(5,1-h/(2.083-1.039),'y',2.083)
  },tick:r.tick,running:r.running,dispose:r.dispose,
   actions:[{name:'播放 / 暂停',run(){
    const z=r.active().transfer
    r.go('transfer',z===100?0:100,4.96*Math.max(.14,z===100?1:1-z/100),z,'linear')
   }}]}
 }
 const move=(i,h)=>{parts[i].pivot.position.y=h}
 if(id==='weatherDeck'){
   let p,solo,angle=0
   const origin=new T.Vector3(.285,0,-.632),pivot=(i,turn)=>{
     const q=parts[i].pivot
     q.rotation.y=turn
     q.position.copy(origin).applyQuaternion(q.quaternion).negate().add(origin)
   }
   const active=()=>!!p?.speed&&(!solo||p.part===2)
   return {update(q,t,vis,s){
    p=q;solo=s
    pivot(3,solo?0:-q.wind*Math.PI/4)
    pivot(2,angle)
   },running:active,tick(time,dt){
    if(!active())return
    angle=(angle-.478*dt*p.speed)%(2*Math.PI)
    pivot(2,angle)
   },actions:[{name:'换向',run:()=>params({part:3,wind:(p.wind+1)%8,speed:p.speed||4})},{name:'起风 / 静风',run:()=>params({part:2,speed:p.speed?0:4})}]}
 }
 if(id==='riverStair'){
  let p
  return {update(q,t,show,solo){
   p=q
   move(4,solo?0:q.stage*.00438)
  },actions:[{name:'涨水 / 退水',run:()=>params({stage:p.stage>49?0:94})}]}
 }
 if(id==='deltaMouth'){
  let p
  return {update(q,t,show,solo){
   p=q
   for(const i of [1,2,3])move(i,solo?0:q.sea*.01)
  },actions:[{name:'涨水 / 退水',run:()=>params({sea:p.sea>=12?0:Math.min(14,p.sea+6)})}]}
 }
 if(id==='riftValley'){
  let p
  return {update(q,t,show,solo){
   p=q
   const d=solo?0:q.throw*.0094
   move(0,-d)
   for(const i of [1,2,3,4])parts[i].pivot.position.x=(i%2?-1:1)*d*.317
  },actions:[{name:'拉张 / 还原',run:()=>params({throw:p.throw>=50?0:100})}]}
 }
 if(id==='crescentDune'){
  let p
  return {update(q,t,show,solo){
   p=q
   for(let i=1;i<=4;i++)parts[i].pivot.position.x=solo?0:q.drift*.008
  },actions:[{name:'向前迁移',run:()=>params({drift:p.drift>=100?0:Math.min(100,p.drift+25)})}]}
 }
 if(ctx.data.atlasLand)return regional(ctx)
 return climate(ctx)
}

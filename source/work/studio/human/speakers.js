// Both actors are Blender hierarchies. Neck, eyelids and raised arm live
// in the actor's local axes. Animation samples the media clock, not wall
// time, so a seek or a change of speed does not cause accumulated drift.
const joints=['head','eyes','arm','hand','voice','smile']
const pulse=(x,t,width)=>Math.exp(-(((x-t)/width)**2))
const ramp=x=>{const a=Math.max(0,Math.min(x,1));return a*a*(3-2*a)}
function bindActor(T,obj,id,name){
 const rig={}
 for(const part of joints){
  const joint=obj.getObjectByName(id+'_'+name+'_'+part)
  if(!joint)return null
  rig[part]=joint
 }
 const {head,eyes,arm,hand,voice,smile}=rig
 const neck=head.quaternion.clone(),shoulder=arm.quaternion.clone()
 const tilt=new T.Euler(0,0,0,'YXZ'),change=new T.Quaternion()
 const side=Math.sign(hand.position.x)||1
 function pose(lip,nod,yaw,roll,blink,lift,gesture){
  head.quaternion.copy(neck).multiply(change.setFromEuler(tilt.set(nod,yaw,roll)))
  eyes.scale.y=1-blink*.91
  arm.quaternion.copy(shoulder).multiply(change.setFromEuler(tilt.set(-lift*.19,side*lift*.08,side*lift*.072)))
  hand.rotation.x=-gesture*.33
  hand.rotation.y=side*gesture*.114
  voice.visible=lip>.054
  smile.visible=!voice.visible
  voice.scale.set(1.08-.28*lip,.99,.22+lip*.815)
 }
 pose(0,0,0,0,0,0,0)
 return pose
}
export function speak(T,obj,area,m){
 if(m.id==='shadowPlay'){
  const silk=obj.getObjectByName('shadowPlay_cue1_scrim')
  if(silk?.isMesh){
   const g=silk.geometry,a=g.attributes.position,uv=[]
   for(let i=0;i<a.count;i++)uv.push((a.getX(i)+3.08)/6.16,(a.getY(i)-1.278)/2.948)
   g.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
   const el=document.createElement('canvas');el.width=936;el.height=452
   const ctx=el.getContext('2d'),lamp=ctx.createRadialGradient(420,234,14,466,234,537)
   for(const [s,c]of [[0,'#fff7c9'],[.64,'#ffe4a0'],[.897,'#e4a759'],[1,'#b26b33']])lamp.addColorStop(s,c)
   ctx.fillStyle=lamp;ctx.fillRect(0,0,936,452)
   ctx.fillStyle='rgba(115,62,12,.068)'
   for(let k=1;k<936;k+=3)ctx.fillRect(k,0,1,452)
   for(let k=2;k<452;k+=3)ctx.fillRect(0,k,936,1)
   const tex=new T.CanvasTexture(el);tex.colorSpace=T.SRGBColorSpace
   silk.material=new T.MeshBasicMaterial({map:tex,toneMapped:false})
  }
 }
 const actors=['host','guest'].map(name=>bindActor(T,obj,m.id,name))
 // Props return to their rest poses when playback ends or a new line is selected.
 const tracks=[]
 function track(name,animate){
   const target=obj.getObjectByName(m.id+'_'+name)
   if(!target)return
   const a=target.position.clone(),r=target.quaternion.clone()
   tracks.push((i,t,u,f)=>{target.position.copy(a);target.quaternion.copy(r);if(f)animate(target,i,t,u,f)})
 }
 if(m.id==='harbor')for(const [no,phase] of [[1,1.3],[3,0]])track('cue'+no+'_ferry',(o,i,t,u,f)=>{
    o.position.y+=.028*f*Math.sin(t*2.71+phase);o.rotation.z+=.012*f*Math.sin(2.816*t+phase)
 })
 if(m.id==='bikeShop')track('cue0_front',(o,i,t,u,f)=>{if(i<=3)o.rotation.z-=2*Math.PI*ramp(u)})
 if(m.id==='pottery')track('cue0_throw',(o,i,t,u)=>{if(i<4)o.rotation.y+=2*Math.PI*(i===2?3:1)*ramp(u)})
 if(m.id==='rescue')track('cue0_turtle',(o,i,t,u,f)=>{
   o.position.x+=.287*f*Math.sin(2*Math.PI*u);o.position.y+=.053*f*Math.cos(1.918*t)
   o.rotation.y+=.211*f*Math.cos(Math.PI*2*u)
 })
 if(m.id==='cableCar')track('cue2_cabin',(o,i,t,u,f)=>{
    if(i>1){const d=.632*Math.sin(u*Math.PI)**2*(i<4?1:-1);o.position.x+=d;o.position.y+=d*.11369}
 })
 if(m.id==='fairWheel'){
  // Pendulum pivots stay plumb relative to gravity, not to the wheel.
  const cars=Array.from({length:12},(_,j)=>obj.getObjectByName('fairWheel_cue5_car'+j))
  const rim=obj.getObjectByName('fairWheel_cue0_rim')
  if(rim&&cars.every(Boolean)){
   let done=0,start=0,last=-1
   tracks.push((i,t,u,f)=>{
    if(i<0){last=-1;return}
    if(last!==i){last=i;start=done}
    done=start-ramp(u)*Math.PI/6
    rim.rotation.z=done
    for(const q of cars)q.rotation.z=-done
   })
  }
 }
 if(m.id==='tailorShop')track('cue5_drive',(o,i,t,u)=>{if(i!==3)o.rotation.x+=Math.PI*4*ramp(u)})
 if(m.id==='dragonCrew'){
  const beat=(i,u)=>Math.cos(2*Math.PI*(i<3?4:2)*u)-1
  track('cue4_mallet',(o,i,t,u,f)=>o.rotation.z-=beat(i,u)*.193*f)
  for(let j=0;j<4;j++)track('cue3_oar'+j,(o,i,t,u,f)=>o.rotation.z+=beat(i,Math.min(1,u+(i===0&&j===3?.113:0)))*.232*f)
 }
 if(m.id==='filmSet')track('cue2_rocket',(o,i,t,u,f)=>{
    if(i<=3){const count=i<2?4:10,x=Math.floor(u*count)/count;o.position.y+=.654*x*f;o.position.x-=.374*x*f;o.rotation.z+=.295*x*f}
 })
 if(m.id==='hillTram')track('cue0_tram',(o,i,t,u,f)=>{o.position.x-=.874*Math.sin(Math.PI*u)**2})
 if(m.id==='balloonTrip'){
   track('cue0_airship',(o,i,t,u,f)=>{o.position.y+=.245*Math.sin(Math.PI*u)**2;o.rotation.z=.046*Math.sin(t*2.62)*f})
   track('cue1_wind',(o,i,t,u,f)=>{o.rotation.y=.215*Math.sin(3.81*t)*f;o.rotation.z=.115*Math.sin(t*5)*f})
 }
 if(m.id==='chessCafe')track('cue2_pawn',(o,i,t,u)=>{if(i===2||i===5){o.position.x+=.566*ramp(1.64*u);o.position.y+=.161*Math.sin(Math.min(1,u*1.64)*Math.PI)**2}})
 if(m.id==='shadowPlay')track('cue2_rabbit',(o,i,t,u,f)=>{
   const move=i===5?ramp((u-.51)/.46):ramp(u)
   if(i>2){
    o.position.x+=2.23*Math.sin(move*Math.PI)**2
    o.position.y+=.568*Math.sin(move*Math.PI)**2
    o.rotation.z+=.233*f*Math.sin(2*move*Math.PI)
   }
 })
 if(m.id==='weatherClub')track('cue1_cups',(o,i,t,u)=>{o.rotation.y+=Math.PI*4*ramp(u)})
 const effects=(i,t,u,f)=>{for(const fn of tracks)fn(i,t,u,f)}
 const meter=m.dialog.voice.map(t=>t.level?atob(t.level):'')
 const main=area.closest('main'),calm=matchMedia('(prefers-reduced-motion:reduce)')
 let waiting=false
 const clock=()=>calm.matches?null:main?.reader?.playhead?.()
 function tick(){
  const now=clock()
  if(!now){
   if(waiting)effects(-1,0,0,0)
   if(waiting)for(const pose of actors)pose?.(0,0,0,0,0,0,0)
   waiting=false;return
  }
  const [i,t]=now,role=i%2,a=m.dialog.voice[i],sequence=meter[i]
  if(!a||!sequence)return
  waiting=true
  const seconds=a.ms/1000,at=Math.max(0,t*a.rate-.5),n=Math.floor(at),part=at-n
  const sample=j=>(sequence.charCodeAt(j)||0)/255
  const lip=sample(n)*(1-part)+sample(n+1)*part
  const fade=ramp(t/.22)*ramp((seconds-t)/.29)
  if(tracks.length)effects(i,t,Math.min(1,t/seconds),fade)
  const peak=Math.min(a.words?.[Math.min(2,a.words.length-1)]/1000||.47,seconds*.58)
  const accent=pulse(t,peak+.055,.21),point=pulse(t,peak,.374)
  const trailing=pulse(t,seconds-.512,.26)
  const direction=i%3===1?-1:1
  const blink=(who)=>Math.min(1,pulse(t,1.312+who*.822+(i%3)*.239,.063)+pulse(t,4.54+who*.545,.071))
  actors[role]?.(lip,fade*(.09*accent-.035*trailing+.024*Math.sin(4*t)),fade*direction*(.063*point-.023),fade*Math.sin(2*t)*.036,blink(role)*fade,fade*(.72*point+.414*trailing),fade*(.93*point+.282*trailing))
  // The listening character makes a small acknowledgement near the end.
  actors[1-role]?.(0,fade*(.085*trailing+.009*Math.sin(3*t)),.035*direction*fade,.021*fade,blink(1-role)*fade,0,0)
 }
 return {tick,running:()=>!!clock(),interval:.032}
}

// Names and times can be clues to a listening question. Keep contextual
// signs on the model while hiding the clues, including on printed handouts.
const practiceSigns={
 fairWheel:[null,'WAIT TIME'],
 appleFarm:['APPLES',null],
 hillTram:['TRAM',null,'STATION'],
 weatherClub:[null,'RAINFALL'],
 chessCafe:[null,'TABLE'],
 balloonTrip:['MEET HERE'],
 harbor:['FERRY','FERRY','FERRY','TICKETS','DOCK'],
 bikeShop:[null,'OPEN'],
 climb:[null,'TIMES'],
 cableCar:[null,'OPEN'], 
 teaOrder:['DRINKS','MENU'],
 train:['DEPARTURES'],
 airport:['GATES','FLIGHT INFORMATION'],
 market:[null,'FRESH'],
 hotel:[null,'↑  LIFT'],
 bus:['CITY BUS',null],
 shoes:[null,'SIZE'],
 cinema:[null,'SEATS'],
 aquarium:['AQUARIUM'],
 beach:['WELCOME'],
 recycle:[null,'A','B']
}
export function practiceSign(id,index){
 return practiceSigns[id]?.[index]
}

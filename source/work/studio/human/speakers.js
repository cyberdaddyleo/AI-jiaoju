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
 const actors=['host','guest'].map(name=>bindActor(T,obj,m.id,name))
 const meter=m.dialog.voice.map(t=>t.level?atob(t.level):'')
 const main=area.closest('main'),calm=matchMedia('(prefers-reduced-motion:reduce)')
 let waiting=false
 const clock=()=>calm.matches?null:main?.reader?.playhead?.()
 function tick(){
  const now=clock()
  if(!now){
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

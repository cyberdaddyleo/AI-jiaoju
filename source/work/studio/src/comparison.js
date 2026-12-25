import {plan,clamp} from './discovery.js'
// Exercises and the main lesson share one calibrated model. Give the experiment
// a private parameter set so dragging a trolley never counts as a student vote.
export async function compare(c,create,id,script,frames,opts={}){
 const m=library().find(it=>it.id===id)
 if(!m)throw Error('未找到配套演示 '+id)
 const presets=m.presets
 const def=presets[0][1]
 let state={...def},phase=0,last=-1,which=0,lesson=0,started=false,impl,readout
 const note=(patch)=>{
   if(!patch)return
   const part=Object.keys(patch).map(k=>{
     const t=m.params.find(d=>d.key===k)
     if(!t||t.hidden)return ''
     const v=t.options?.find(x=>x[0]===patch[k])
     return (t.label||k)+' '+(v?v[1]:patch[k]+(t.unit||''))
   }).filter(Boolean).slice(0,2)
   if(!part.length)return
   if(!readout){readout=document.createElement('output');readout.className='caseReadout';c.area.append(readout)}
   readout.hidden=false;readout.textContent=part.join(' · ')
 }
 const paint=()=>{
   if(!impl)return
   const span=m.duration?.(state)??1
   impl.update?.(state,span*phase,true)
   c.refresh()
 }
 const local={...c,id,m,p:state,
   params:patch=>{Object.assign(state,patch);note(patch);paint()},
   base:{...c.base,id,name:m.name,params:state},cue:i=>{state.line=i;paint()},
   seek:t=>{phase=clamp(t);paint()}}
 const scene=await create(local)
 if(!scene)throw Error('三维实验无法载入 '+id)
 impl=scene
 const select=i=>{
   which=i
   const x=typeof frames==='function'?frames(i,lesson):frames[i]
   const patch=typeof x==='number'?{$:x}:x||{}
   const {$=0,t=opts.at??0,...params}=patch
   state={...def,...(presets[$]?.[1]||{}),...params};phase=t
   if(readout)readout.hidden=true
   paint()
   if(started&&opts.follow!==false&&!opts.orbit)c.reframe()
   started=true
 }
 select(0)
 const spots=plan(script)
 function update(q,t,show,{qnum}){
   if(lesson===qnum)return
   lesson=qnum;select(which)
 }
 return {indexed:opts.indexed??false,view:opts.view||impl.view,fit:opts.fit||Math.max(.988,Math.min(1.048,impl.fit||1)),extent:opts.extent||impl.extent,
   center:impl.center,spots,select,update,dragAnchors:impl.dragAnchors,handleRadius:impl.handleRadius,dispose(){impl.dispose?.();readout?.remove()}}
}

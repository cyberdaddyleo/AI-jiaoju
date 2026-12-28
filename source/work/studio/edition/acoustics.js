// Single, user-triggered laboratory sounds. Oscillators and nodes are
// disposed on lesson change and their output is bounded regardless of count.
export function audition(ctx){
 let ac,dead=false,rung=[],generation=0,sum
 function stop(){
  for(const o of rung)try{o.stop()}catch{}
  rung=[]
 }
 function close(){
   dead=true;generation++;stop();ac?.close().catch(()=>{});ac=null
 }
 function level(x){
   if(!ac||!sum)return
   sum.gain.setTargetAtTime(.071*Math.min(1,Math.max(0,x)),ac.currentTime,.021)
 }
 async function open(){
  const A=window.AudioContext||window.webkitAudioContext
  if(!A||dead){if(!dead)ctx.explain('试听','设备暂不支持浏览器合成实验声音。');return false}
  const token=++generation
  try{
   if(!ac){ac=new A();sum=ac.createGain();sum.gain.value=.069;sum.connect(ac.destination)}
   if(ac.state==='suspended')await ac.resume()
   if(dead||!ac||token!==generation)return false
   stop()
   return true
  }catch{if(!dead)ctx.explain('试听','浏览器暂未开启音频，可以点按按钮重试。');return false}
 }
 function mode(frequency,gain,length,decay,at=0){
  if(!ac||dead)return
  const t=ac.currentTime+at,o=ac.createOscillator(),v=ac.createGain()
  o.frequency.value=frequency
  v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(gain,t+.009)
  v.gain.setTargetAtTime(0,t+.024,decay)
  v.gain.setValueAtTime(0,t+length)
  o.connect(v);v.connect(sum)
  o.onended=()=>{o.disconnect();v.disconnect();rung=rung.filter(u=>u!==o)}
  rung.push(o);o.start(t);o.stop(t+length+.02)
 }
 return {open,close,mode,stop,level}
}
export function bellSound(ctx,r){
 const a=audition(ctx)
 const striking=r.V(-1.697,-.216,-1.033)
 let signal=-1,beating=0,dead=false,flash=0
 function tick(now,dt){
  r.tick(now,dt)
  beating=Math.max(0,beating-dt)
  if(signal>0)signal+=dt
  if(signal>=.761){signal=.001;strike()}
  if(signal>0&&!r.running())signal=-1
  const fraction=Math.max(0,1-beating/.48)
  const k=fraction<.237?Math.sin(fraction/.237*Math.PI*.5):Math.exp(-5*(fraction-.237))*Math.cos((fraction-.237)*8)
  if(beating>0||flash>0){
   r.turn(1,(beating>0?-.193*k:0),striking)
   for(const v of ctx.parts[0].mats)v.emissiveIntensity=.075+(beating>0?.086*Math.abs(k):0)
   flash=beating;ctx.refresh()
  }
 }
 function strike(){
   if(dead||r.alone())return
   beating=.48
   const air=r.active().air
   a.level(Math.pow(air/100,.817))
   // Inharmonic free decay of an ideal metal bell.
   if(air>0)for(const [f,g,d]of [[832,.586,.274],[1754,.207,.192],[2651,.108,.115],[3869,.049,.041]])a.mode(f,g,1.573,d,.078)
   ctx.refresh()
 }
 async function ring(){
   await a.open()
   if(!dead)strike()
 }
 async function pump(){
   if(dead||r.alone())return
   if(r.running()){r.go('air',0);signal=-1;a.stop();return}
   await a.open()
   if(dead||r.alone())return
   signal=.001
   strike()
   r.go('air',r.active().air>0?0:100,4.55,undefined,'linear')
 }
 return {ring,pump,tick,active:()=>r.running()||beating>0||signal>0,level:x=>a.level((x/100)**.817),close(){dead=true;a.close()}}
}

// A slowed, coupled-mode envelope. The tuning mass slides on the two prongs.
// The sound itself is an isolated test tone, not a slowed audio signal.
export function forks(ctx,r){
 const sound=audition(ctx),bars=[]
 let life=-1,dead=false
 for(let j=0;j<2;j++){
  const X=j===0?-1.417:1.047
  for(const node of ctx.parts[j].pivot.children)if(node.isMesh){
    const p=node.geometry.getAttribute('position')
    const rest=Float32Array.from({length:p.count},(_,i)=>p.getX(i))
    const gain=Float32Array.from({length:p.count},(_,i)=>Math.sign(rest[i]-X)*(Math.max(0,p.getY(i))/1.804)**2)
    bars.push({j,p,rest,gain})
  }
 }
 const sliders=[]
 for(const node of ctx.parts[2].pivot.children)if(node.isMesh){
  const p=node.geometry.getAttribute('position')
  const rest=Float32Array.from({length:p.count},(_,i)=>p.getX(i))
  sliders.push({p,rest})
 }
 const anchor=r.V(1.635,0,2.173),handle=r.V(-2.179-.861,-.121,1.331-1.874)
 function approach(f){
  const p=r.active(),amp=p.strike*.01
  const t=Math.max(0,f-.188),peak=Math.exp(-.61*t),w=2*Math.PI*2.73
  const receiver=amp*(1-Math.exp(-Math.max(0,t-.18)*4.6))*Math.exp(-.59*Math.max(0,t-.18))/Math.hypot(1,(p.freq-440)/5.66)
  const delta=[.142*amp*peak*Math.sin(t*w),.128*receiver*Math.sin((t-.18)*w-1.36)]
  if(f<0)delta.fill(0)
  r.turn(4,f>=0?.039*amp*Math.exp(-((f-.157)**2)*99):0,handle)
  for(const {j,p:a,rest,gain}of bars){
   for(let i=0;i<a.count;i++)a.setX(i,rest[i]+delta[j]*gain[i])
   a.needsUpdate=true
  }
  const lift=0.023*(440-p.freq)
  r.move(2,0,0,lift)
  const adjust=delta[1]*((.626+lift)/1.804)**2
  for(const {p,rest}of sliders){
   for(let i=0;i<p.count;i++)p.setX(i,rest[i]+Math.sign(rest[i]-1.047)*adjust)
   p.needsUpdate=true
  }
  ctx.parts[2].pin.position.x=.651-adjust
  ctx.parts[1].pin.position.x=1.047+.396+delta[1]*.036
  ctx.parts[0].pin.position.x=-1.417+.396+delta[0]*.524
  const a=receiver*1.017*Math.abs(Math.sin(Math.min(Math.PI,Math.max(0,t-.234)*4.32)))+receiver*.243*Math.abs(Math.sin(4.36*t))
  r.turn(3,f>=0?Math.min(.723,a):0,anchor)
 }
 async function play(){
   if(dead||r.alone())return
   life=0;ctx.refresh()
   if(await sound.open()){
    sound.level(Math.min(1,r.active().strike*.01))
    sound.mode(440,.77,2.5,.63,.163)
   }
 }
 function tick(t,dt){
  if(life<0)return
  life+=dt
  if(life>4.274||r.alone())life=-1
  approach(life);ctx.refresh()
 }
 return {play,tick,active:()=>life>=0,pose:()=>approach(life),close(){dead=true;sound.close()}}
}


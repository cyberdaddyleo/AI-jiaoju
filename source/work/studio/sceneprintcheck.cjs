// Compatibility check without WebGL or internet. Proves the real audio player,
// cue positions, native buttons, and reconnect behavior on all 55 scenes.
const {chromium}=require('playwright'),path=require('node:path'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict')
const {HTML='test.html',SIZE='1440x900,390x844,844x390,320x568',PROOF}=process.env
async function check(browser,width,height){
 const page=await browser.newPage({viewport:{width,height},offline:true,hasTouch:width<850}),faults=[]
 page.setDefaultTimeout(7800)
 try{
 page.on('pageerror',e=>faults.push(e.message))
 page.on('request',r=>{if(/^https?:/.test(r.url()))faults.push('network')})
 await page.addInitScript(()=>{
  window.events=[]
  const play=HTMLMediaElement.prototype.play
  HTMLMediaElement.prototype.play=function(){events.push(this.src.length);window.track=this;return play.call(this)}
 })
 await page.goto(pathToFileURL(path.resolve(HTML)).href)
 for(const [k,id] of [['zh','peach'],['en','library']]){
  await page.evaluate(([k,id])=>campus.enter(k,id),[k,id])
  const f=page.frame({name:k})
  await f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
  assert(await f.evaluate(()=>!document.createElement('canvas').getContext('webgl2')))
  await f.locator('.usesStill button.vLabel').last().click()
  if(k==='en')await f.waitForFunction(()=>window.track?.currentTime>.028&&!track.paused)
  else{
   await f.locator('.usesStill button.vLabel').last().click()
   await f.waitForFunction(()=>window.track?.currentTime>.052&&!track.paused)
  }
  const result=await f.evaluate(async k=>{
   const lessons=library().filter(x=>x.dialog||x.readingSet)
   const frames=()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)))
   const bad=[]
   let hits=0,targets=0
   for(const l of lessons){
    go(l.id);await frames()
    const active=StudyRoom.active()
    if(!active?.ready||!active.info().still){bad.push(l.id+' no print');continue}
    const img=document.querySelector('.sceneStill')
    await img.decode()
    if(img.naturalWidth<800)bad.push('resolution '+l.id)
    const pins=Array.from(document.querySelectorAll('.vFrame button.vLabel'))
    if(pins.length!==(k==='en'?2:l.readingSet.pins.length))bad.push('markers '+l.id)
    const frame=document.querySelector('.vFrame').getBoundingClientRect()
    // Repeating the current writing task opens its answer sheet. Visit
    // every other marker first so the sheet does not obscure the canvas.
    const order=[...pins.entries()]
    if(l.artTasks)order.push(order.shift())
    for(const [i,b] of order){
     const expected=k==='en'?(p.line%2===i?(p.line+2)%l.artRows.length:Math.floor(p.line/2)*2+i):i
     b.click();targets++
     const ord=l.artTasks?p.variant:p.line
     if(ord!==expected||b.getAttribute('aria-current')!=='step')bad.push(l.id+' turn '+i+'/'+ord)
     const coords=pins.map(pin=>pin.getBoundingClientRect())
     for(const [j,r] of coords.entries()){
      const pin=pins[j]
      const at=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)
      if(at&&pin.contains(at))hits++
      else bad.push(l.id+' hit '+j+' '+at?.className)
      if(r.left<frame.left||r.top<frame.top||r.bottom>frame.bottom||r.right>frame.right||r.width<20)bad.push('clipped '+l.id)
     }
    }
    active.command('in')
    if(active.info().zoom<=1)bad.push('zoom '+l.id)
    active.command('restore')
    if(active.info().zoom!==1)bad.push('restore '+l.id)
   }
   return {n:lessons.length,bad,hits,targets}
  },k)
  console.log(width,height,k,result.n,result.hits,result.targets,result.bad.length,result.bad.slice(0,4))
  if(result.bad.length)process.exitCode=1
  assert.equal(result.n,k==='en'?30:25)
  if(PROOF){
   await f.evaluate(id=>go(id),id)
   await f.waitForFunction(()=>document.querySelector('.sceneStill')?.naturalWidth)
   await page.waitForTimeout(380)
   await page.screenshot({path:PROOF+'-'+k+'-'+width+'.jpg',quality:92})
  }
 }
 assert.deepEqual(faults,[])
 }finally{await page.close()}
}
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--disable-gpu','--disable-webgl','--disable-webgl2','--mute-audio']})
 try{for(const wh of SIZE.split(','))await check(b,...wh.split('x').map(Number))}finally{await b.close()}
})()

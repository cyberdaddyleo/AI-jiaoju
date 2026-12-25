/** Probe real label bounds in the offline app. A label cannot count as a
 * working target just because its Three.js group happens to be selectable. */
const {chromium}=require('playwright'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url'),path=require('node:path')
const {HTML='test.html',W=1440,H=900,TOUCH=''}=process.env
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{
  const page=await browser.newPage({offline:true,viewport:{width:+W,height:+H},hasTouch:!!TOUCH,reducedMotion:'reduce'})
  const errors=[],mismatch=[]
  page.on('pageerror',e=>errors.push(e.message.slice(0,94)))
  page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())})
  page.setDefaultTimeout(5700)
  await page.goto(pathToFileURL(path.resolve(HTML)).href)
  for(const k of process.argv.length>2?process.argv.slice(2):['bio','geo','phy','chem','math','en','zh']){
   await page.evaluate(k=>campus.enter(k),k)
   const f=page.frame({name:k})
   await f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   const ids=await f.evaluate(()=>library().filter(a=>!a.reason&&!a.unit).map(a=>a.id))
   let labels=0,parameter=0,covered=0,sent=0,all=0
   for(const id of ids){
    const initial=await f.evaluate(async id=>{
     go(id)
     for(let n=0;!StudyRoom.active()?.ready;n++){
      if(n>340)throw Error('model timeout '+id)
      await new Promise(r=>setTimeout(r,16))
     }
     await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
     const pins=[...document.querySelectorAll('.vFrame .vLabel')].filter(o=>!o.hidden)
     return {pins:pins.map(el=>{
      const r=el.getBoundingClientRect(),x=r.left+r.width*.5,y=r.top+r.height*.5
      const front=r.width&&r.height?document.elementFromPoint(x,y):null
      return [el.textContent.slice(0,24),el.dataset.direct==='true'&&el.getAttribute('role')==='button'&&el.tabIndex===0,el.contains(front),x,y,front?.className?.toString()?.slice(0,27)||'CSS suppression']
     }),state:JSON.stringify(p)}
    },id)
    // A compact screen used to silently drop the last active basin label.
    // Test for its presence as well as checking every tag that was rendered.
    if(k==='geo'&&['waterBalance','rainBudget'].includes(id)&&!initial.pins.some(([text])=>text.startsWith('蒸散发')))mismatch.push([k,id,'missing 蒸散发'])
    labels+=initial.pins.length
    all++
    for(const [name,active,onTop,x,y,front] of initial.pins){
     if(!active||!onTop){mismatch.push([k,id,name,!active?'inert':'covered by '+front]);if(!onTop)covered++;continue}
     if(!['phy','chem'].includes(k))continue
     // Physics and chemistry readouts edit their own inputs. Opening a
     // measurement must never actuate machinery hidden underneath it.
     if(TOUCH)await page.touchscreen.tap(x,y);else await page.mouse.click(x,y)
     sent++
     const q=await f.evaluate(()=>{
      const pane=document.querySelector('section.vTune')
      const fields=[...document.querySelectorAll('.vTune [data-tune]')].map(el=>el.dataset.tune)
      const matches=fields.length&&fields.every(a=>m.params.some(p=>p.key===a))
      const result=[JSON.stringify(p),pane?.querySelector('strong')?.textContent,fields,matches]
      pane?.querySelector('button[aria-label=关闭调节]')?.click()
      return result
     })
     if(q[0]!==initial.state||!q[1]||!q[3])mismatch.push([k,id,name,'wrong readout',q])
     else parameter++
    }
   }
   console.log(k,{all,labels,sent,parameter,covered})
  }
  console.log('mismatches',mismatch.length,JSON.stringify(mismatch).slice(0,2200),'errors',JSON.stringify(errors).slice(0,350))
  assert.equal(mismatch.length,0);assert.equal(errors.length,0)
 }finally{await browser.close()}
})()

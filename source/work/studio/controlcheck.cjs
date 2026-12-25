/** Offline integration sweep for the inspector and the segmented controls. */
const {chromium}=require('playwright'),path=require('node:path'),url=require('node:url'),assert=require('node:assert/strict')
const file=url.pathToFileURL(path.resolve(process.env.HTML||'test.html')).href
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader','--mute-audio']})
 try{
  const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900}}),errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('unexpected request')})
  await p.goto(file)
  const totals={lessons:0,pairs:0,presses:0,presets:0,charts:0}
  for(const k of ['bio','geo','phy','chem','en','zh','math']){
   await p.evaluate(k=>campus.enter(k),k)
   const f=p.frame({name:k})
   await f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   const r=await f.evaluate(async()=>{
    const failures=[],count={lessons:0,pairs:0,presses:0,presets:0,charts:0}
    for(const item of library().filter(a=>!a.unit&&!a.reason)){
     go(item.id)
     for(let i=0;!StudyRoom.active()?.ready;i++){
      if(i>190)throw Error(item.id+' cannot load')
      await new Promise(r=>setTimeout(r,14))
     }
     count.lessons++
     const issue=msg=>failures.push(item.id+' '+msg)
     const sel=document.querySelectorAll('.controls .atlasNative select[data-param]')
     const pairs=document.querySelectorAll('.controls .atlasPair')
     if(sel.length!==pairs.length)issue('unmatched pairs')
     const checkChart=()=>{
      const chart=document.querySelector('.atlasChart')
      if(!chart)return
      if(/(undefined|NaN|Infinity)/.test(chart.innerHTML))issue('invalid axis or series')
      if(!chart.querySelector('.condition').getAttribute('d'))issue('empty series')
     }
     if(m.atlasAxis){
      count.charts++
      if(!document.querySelector('.atlasChart'))issue('missing graph')
      checkChart()
     }
     const inspector=item.dialog?'.voiceView':item.readingSet?'.inkStudy':'.atlasSide'
     if(!document.querySelector(inspector))issue('missing inspector '+inspector)
     const checkControls=()=>{
      for(const [i,s] of [...sel].entries()){
       const v=+s.value
       if(p[s.dataset.param]!==v)issue(s.dataset.param+' state mismatch')
       const bs=[...pairs[i].children]
       const active=bs.findIndex(el=>el.getAttribute('aria-pressed')==='true')
       if(s.selectedIndex!==active)issue(s.dataset.param+' pressed state mismatch')
      }
     }
     checkControls()
     for(const [i,s] of [...sel].entries()){
      count.pairs++
      const keys=[1-s.selectedIndex,s.selectedIndex]
      for(const j of keys){
       pairs[i].children[j].click()
       if(s.selectedIndex!==j)issue(s.dataset.param+' selection ignored')
       checkControls();count.presses++
      }
     }
     for(const [,preset] of item.presets){
       change({...preset})
       checkControls();checkChart()
       if(!document.querySelector(inspector)||/NaN|undefined|Infinity/.test(document.querySelector(inspector).innerText))issue('invalid text')
       count.presets++
     }
    }
    return {failures,count}
   })
   for(let key in totals)totals[key]+=r.count[key]
   console.log(k,JSON.stringify(r.count))
   if(r.failures.length)errors.push(...r.failures.slice(0,12))
  }
  console.log('TOTAL',JSON.stringify(totals),'errors',errors.length)
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})()

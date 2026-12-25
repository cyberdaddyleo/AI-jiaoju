// Run after python3 make.py --single. Exercises all turns without network,
// a microphone, an API key or an external speech engine.
const {chromium}=require('playwright'),path=require('node:path'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url')
const {HTML='qa/en.html',SIZE='1440x900,390x844,1024x768,844x390,320x568'}=process.env
async function check(browser,width,height){
 const page=await browser.newPage({offline:true,viewport:{width,height},hasTouch:width<920})
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('network')})
 page.setDefaultTimeout(6500)
 await page.addInitScript(()=>{
  const play=HTMLMediaElement.prototype.play
  HTMLMediaElement.prototype.play=function(){
   window.track=this;window.heard=(window.heard||0)+1
   return play.call(this)
  }
 })
 try{
  await page.goto(pathToFileURL(path.resolve(HTML)).href)
  const campus=await page.evaluate(()=>!!window.campus)
  if(campus)await page.evaluate(()=>campus.enter('en','library'))
  const f=campus?page.frame({name:'en'}):page.mainFrame()
  await f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
  const click=async sel=>{
    const el=f.locator(sel).first()
    await el.waitFor({state:'visible'})
    const r=await el.boundingBox()
    const point=[r.x+r.width/2,r.y+r.height/2]
    if(width<920)await page.touchscreen.tap(...point)
    else await page.mouse.click(...point)
  }
  await click('[data-say=lab]')
  await f.waitForFunction(()=>window.track?.currentTime>.11&&!track.paused)
  await click('[data-ear=sound]')
  await f.waitForFunction(()=>track.paused)
  await click('[data-ear=rate]');await click('[data-ear=sound]')
  await f.waitForFunction(()=>!track.paused&&track.playbackRate===1.25)
  await page.keyboard.press('2')
  await f.waitForFunction(()=>document.querySelector('.earText mark'))
  await click('[data-ear=advance]')
  await f.waitForFunction(()=>p.line===1&&!track.paused)
  await page.keyboard.press('Escape')
  await f.waitForFunction(()=>!document.querySelector('.earOpen')&&track.paused)
  const data=await f.evaluate(async()=>{
   const ids=library().map(x=>x.id),errors=[],clipped=[]
   const see=s=>document.querySelector(s),hit=op=>see('[data-ear="'+op+'"]').click(),tap=op=>see('[data-say="'+op+'"]').click()
   const check=(ok,msg)=>{if(!ok)errors.push([m.id,p.line,msg])}
   let tested=0,redone=0
   function size(index){
    for(const sel of ['.voicePlayer','.voiceTransport','.voiceTrack','.listenLab','.earTop','.earOptions','.earText','.earDone','.earOptions button','.earOptions button span']){
     for(const el of document.querySelectorAll(sel)){
      if(el.clientWidth===0)continue
      const r=el.getBoundingClientRect(),d=see('.voicePlayer').getBoundingClientRect()
      if((sel!=='.voiceTrack'&&el.scrollWidth>el.clientWidth+2)||el.scrollHeight>el.clientHeight+2||r.x<0||r.right>innerWidth+1||r.top<d.top-1||r.bottom>d.bottom+1||r.right>d.right+1||r.bottom>innerHeight+1)clipped.push([m.id,index,sel,el.clientWidth,el.scrollWidth,el.clientHeight,el.scrollHeight,Math.round(r.bottom-d.bottom)])
      if(sel==='.voiceTrack'&&r.width<38)clipped.push([m.id,'track too narrow',r.width])
     }
    }
   }
   for(const id of ids){
    go(id)
    let n=0
    while(!StudyRoom.active()?.ready&&n++<250)await new Promise(r=>setTimeout(r,20))
    check(!!StudyRoom.active()?.ready,'not ready')
    tap('mode2');tap('next');tap('next')
    const saved=[p.line,p.variant,p.open,show].join()
    size('transport')
    tap('lab')
    check(see('.earOpen')&&p.line===0,'not open')
    check(![...document.querySelectorAll('.voiceList button')].some((b,i)=>!b.textContent.includes('_____')||!b.title.includes('_____')),'unmasked answers')
    function choose(i,correct){
     const ans=m.artRows[i][0].split('|')[1]
     check(p.line===i&&track.src===m.dialog.voice[i].src,'wrong line')
     const opts=[...document.querySelectorAll('.earOptions button span')].map(x=>x.textContent)
     check(opts.includes(ans)&&new Set(opts).size===3,'options')
     check(see('.earBlank')&&!see('.earText mark'),'prompt')
     size(i)
     hit('pick'+opts.findIndex(s=>(s===ans)===correct))
     check(see('.listenLab').dataset.result===(correct?'ok':'miss'),'verdict')
     check(see('.earText mark')?.textContent===ans&&see('.earText p').textContent===m.artRows[i][2],'feedback')
     check(see('.earOptions button[data-mark=ok] span')?.textContent===ans,'key')
     size(i+'a')
     hit('advance')
    }
    for(let i=0;i<6;i++){choose(i,i!==1&&i!==4);tested++}
    check(see('.earText').textContent.includes('4 / 6'),'score');size('score')
    hit('wrong')
    for(const j of [1,4]){choose(j,true);redone++}
    check(see('.earText').textContent.includes('2 / 2')&&see('[data-ear=wrong]').hidden,'retry')
    hit('again')
    see('main').reader.cue(4)
    check(p.line===4&&track.src===m.dialog.voice[4].src&&!!see('.earBlank'),'scene hotspot')
    hit('exit')
    check([p.line,p.variant,p.open,show].join()===saved&&track.paused,'restore')
    check(![...document.querySelectorAll('.voiceList button')].some(b=>b.disabled),'cue disabled')
   }
   return {scenes:ids.length,tested,redone,heard,errors:errors.slice(0,7),bad:clipped.length,clipped:clipped.slice(0,6)}
  })
  console.log(width,height,JSON.stringify(data))
  assert.deepEqual(errors,[]);assert.deepEqual(data.errors,[])
  assert.equal(data.tested,180);assert.equal(data.redone,60)
  if(data.bad)process.exitCode=1
 }catch(err){
  await page.screenshot({path:'qa/ear-error-'+width+'.png'})
  throw err
 }finally{await page.close()}
}
;(async()=>{
 const browser=await chromium.launch({headless:true,channel:'chrome',args:[...(process.env.NO_GL?['--disable-gpu','--disable-webgl']:['--enable-unsafe-swiftshader']),'--mute-audio','--disable-background-timer-throttling']})
 try{for(const wh of SIZE.split(','))await check(browser,...wh.split('x').map(Number))}finally{await browser.close()}
})()

// The test runs with the browser's synthetic sound source only. No microphone,
// live speech service, API credentials, storage or network access required.
const {chromium}=require('playwright'),{pathToFileURL}=require('node:url'),path=require('node:path'),assert=require('node:assert/strict')
const {W=1440,H=900,HTML='test.html'}=process.env
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--disable-background-timer-throttling','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream',...(process.env.NO_GL?['--disable-gpu','--disable-webgl']:['--enable-unsafe-swiftshader'])]})
 try{
 const page=await b.newPage({offline:true,viewport:{width:+W,height:+H}}),fail=[]
 page.on('request',r=>{if(/^https?:/.test(r.url()))fail.push(r.url().slice(0,73))})
 page.on('pageerror',e=>fail.push(e.message))
 page.setDefaultTimeout(6650)
 await page.addInitScript(()=>{
  window.sequence=[];window.tracks=[]
  const orig=HTMLMediaElement.prototype.play
  HTMLMediaElement.prototype.play=function(){
   window.sound=this
   window.sequence.push({type:this.src.slice(0,15),speed:this.playbackRate})
   return orig.call(this)
  }
  const media=navigator.mediaDevices
  if(media?.getUserMedia){
   const raw=media.getUserMedia.bind(media)
   media.getUserMedia=async data=>{
    const stream=await raw(data);tracks.push(...stream.getTracks())
    return stream
   }
  }
 })
 await page.goto(pathToFileURL(path.resolve(HTML)).href)
 const enter=async(k,id)=>{
  await page.evaluate(([k,id])=>campus.enter(k,id),[k,id])
  const f=page.frame({name:k})
  if(process.env.NO_GL&&k==='geo')await f.locator('main.legacy').waitFor({state:'visible'})
  else{
   await f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   assert.equal(await f.evaluate(()=>!!StudyRoom.active().info().still),!!process.env.NO_GL)
  }
  return f
 }
 const f=await enter('en','train')
 const say=op=>f.evaluate(op=>document.querySelector('[data-say="'+op+'"]').click(),op)
 const check=async cb=>assert(await f.evaluate(cb))
 const heard=()=>f.waitForFunction(()=>window.sound?.currentTime>.068&&!sound.paused)
 await check(()=>tracks.length===0)
 await say('play');await heard()
 await check(()=>sound.src===m.dialog.voice[p.line].src)
 const cn=await enter('zh','peach')
 await check(()=>sound.paused)
 await cn.evaluate(()=>document.querySelector('[data-read=play]').click())
 await cn.waitForFunction(()=>window.sound?.currentTime>.074&&!sound.paused)
 await enter('en','train')
 assert(await cn.evaluate(()=>sound.paused))
 await say('mic')
 await f.waitForFunction(()=>document.querySelector('.voiceStatus').textContent.includes('录音中'))
 await page.waitForTimeout(655)
 await say('stop')
 await f.waitForFunction(()=>!document.querySelector('[data-say=mine]').hidden)
 await check(()=>tracks.length===1&&tracks[0].readyState==='ended')
 await say('mine');await heard()
 await check(()=>sound.src.startsWith('blob:'))
 await say('next')
 await check(()=>sound.paused&&document.querySelector('.voicePractice').hidden)
 await say('mic')
 await f.waitForFunction(()=>tracks.length===2)
 await page.evaluate(()=>campus.home())
 await f.waitForFunction(()=>tracks.every(t=>t.readyState==='ended'))
 await check(()=>document.querySelector('.voicePractice').hidden)
 await enter('en','bus')
 await say('lab');await heard()
 await enter('geo','waterBalance')
 await check(()=>sound.paused)
 await enter('en','bus')
 await check(()=>!tracks.some(t=>t.readyState==='live'))
 await check(()=>aiCheck(AI_DIAGRAM).diagram.params[0].id==='a')
 console.log(W,H,'synthetic track, local replay, navigation, suspension, audio interlock and editable template OK')
 assert.deepEqual(fail,[])
 }finally{await b.close()}
})()

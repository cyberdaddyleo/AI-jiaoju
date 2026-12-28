// Tap scene landmarks and characters, check the exact clip and decoder progress.
// Browser audio is muted. No microphone or remote voice service is used.
const {chromium}=require('playwright'),{pathToFileURL}=require('node:url'),path=require('node:path'),fs=require('node:fs')
const {STU=process.cwd(),PROOF=STU+'/qa',TEST=STU+'/qa',TAG='speaking',PICK='',MOB,W,H}=process.env
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 const played=[],errors=[]
 let id,k,i
 const add=(reason)=>{const row={k,id,i,reason:String(reason).slice(0,295)};errors.push(row);if(errors.length<10)console.log('ERROR',JSON.stringify(row))}
 const record=()=>fs.writeFileSync(path.join(TEST,TAG+'-lines.json'),JSON.stringify({played,errors},null,1))
 try{
  const ctx=await b.newContext({offline:true,viewport:{width:+W||(MOB?390:1440),height:+H||(MOB?844:900)},isMobile:!!MOB,hasTouch:!!MOB})
  await ctx.addInitScript(()=>{
   let count=0
   const original=HTMLMediaElement.prototype.play
   HTMLMediaElement.prototype.play=function(){
     window.track={el:this,index:++count}
     return original.call(this)
   }
  })
  for(k of ['en','zh']){
   const p=await ctx.newPage()
   p.setDefaultTimeout(5500)
   p.on('pageerror',e=>add(e.message||String(e)))
   p.on('request',r=>{if(/^https?:/.test(r.url()))add('unexpected remote request')})
   await p.goto(pathToFileURL(path.join(STU,'qa',k+'.html')).href)
   const all=await p.evaluate(()=>library().map(m=>m.id))
   const tap=async loc=>{
    if(MOB)await loc.tap()
    else await loc.click()
   }
   for(id of all){
    if(PICK&&!PICK.split(' ').includes(id))continue
    const start=errors.length
    try{
     await p.evaluate(id=>{if(id!==m.id)go(id)},id)
     await p.waitForFunction(id=>m.id===id&&StudyRoom.active().ready,id)
     const n=await p.evaluate(()=>m.artRows.length)
     const order=k==='en'?[2,4,0,1,3,5]:Array.from({length:n},(_,j)=>(j+1)%n)
     for(i of order){
      const a=await p.evaluate(()=>window.track?.index||0)
      const pin=k==='en'?p.locator('.speakerTag[data-who='+(i%2?'B':'A')+']'):p.locator('.inkPin[data-part="'+i+'"]')
      await tap(pin)
      const line=await p.evaluate(()=>p.line)
      if(line!==i){add('Wrong selection '+line);break}
      if(k==='zh')await tap(pin)
      const result=await p.evaluate(async([i,a])=>{
       const at=performance.now(),clip=(m.readingSet||m.dialog).voice[i]
       let el
       while(performance.now()-at<913){
        if(window.track?.index>a){
         el=track.el
         if(el.error)return 'decoder '+el.error.code
         if(el.currentTime>.009&&el.readyState>=2){
           if(el.src!==clip.src||!el.src.startsWith('data:audio/mpeg'))return 'wrong clip'
           return [Math.round(el.duration*1000),Math.round(el.currentTime*1000)]
         }
        }
        await new Promise(r=>setTimeout(r,11))
       }
       return 'timeout '+(window.track?.index-a)+' / '+el?.readyState+' / '+el?.currentTime
      },[i,a])
      if(typeof result==='string')add(result)
      else played.push([k,id,i,...result])
     }
    }catch(e){add(e.stack||e.message)}
    if(errors.length>start&&errors.length<=9)await p.screenshot({path:path.join(PROOF,TAG+'-'+id+'.jpg'),quality:90})
    if((all.indexOf(id)+1)%10===0){console.log(k,all.indexOf(id)+1,'played',played.length,'errors',errors.length);record()}
    if(errors.length>7)break
   }
   await p.close()
  }
 }catch(e){add(e.message)}finally{record();await b.close();console.log('TOTAL',played.length,'errors',errors.length);if(errors.length)process.exitCode=1}
})()

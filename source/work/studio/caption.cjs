// Measure the actual words and translation box at each spoken cue.
const {chromium,webkit}=require('playwright'),{pathToFileURL}=require('node:url'),path=require('node:path'),fs=require('node:fs')
const {STU=process.cwd(),PROOF=STU+'/qa',TEST=STU+'/qa',TAG='captions',PICK='',BROWSER='chromium',WALL='',REAL=''}=process.env
;(async()=>{
 const browser=await(BROWSER==='webkit'?webkit.launch({headless:true}):chromium.launch({headless:true,channel:'chrome',args:['--mute-audio',!REAL?'--disable-webgl':'--enable-unsafe-swiftshader']}))
 let rows=[],errors=[]
 const record=()=>fs.writeFileSync(path.join(TEST,TAG+'-caption.json'),JSON.stringify({rows,errors},null,1))
 try{
  const p=await browser.newPage({offline:BROWSER==='chromium'})
  p.on('pageerror',e=>errors.push(e.message.slice(0,160)))
  await p.route(/^https?:/,r=>r.abort())
  for(const k of ['zh','en']){
   await p.goto(pathToFileURL(path.join(STU,'qa',k+'.html')).href)
   for(const size of process.argv.slice(2)){
    const [width,height]=size.split('x').map(Number)
    await p.setViewportSize({width,height})
    const stats=await p.evaluate(async([k,size,search,fresh])=>{
     const next=()=>new Promise(r=>requestAnimationFrame(r)),results=[]
     const isZh=k==='zh'
     const sel=isZh?'.inkQuote':'.voiceLines',scope=isZh?'.inkBar':'.voiceCaption'
     const rect=e=>e.getBoundingClientRect()
     for(const lesson of library()){
      if(search&&!search.split(' ').includes(lesson.id))continue
      if(lesson.id!==m.id)go(lesson.id)
      const start=performance.now()
      while((!document.querySelector(sel)||fresh&&!StudyRoom.active()?.ready)&&performance.now()-start<5100)await next()
      const host=document.querySelector(sel),bar=document.querySelector(scope)
      if(!host||!bar)throw Error('Missing caption '+m.id+' '+document.querySelector('main').className)
      for(let i=0;i<m.artRows.length;i++){
       change({line:i})
       await next()
       const words=host.firstElementChild,sub=host.lastElementChild
       const wr=rect(words),br=rect(bar),hr=rect(host),sr=rect(sub)
       const w=Math.max(host.scrollWidth-host.clientWidth,hr.right-br.right,wr.right-hr.right,sr.right-hr.right)
       const h=Math.max(host.scrollHeight-host.clientHeight,hr.bottom-br.bottom,Math.max(wr.bottom,sr.bottom)-hr.bottom,hr.top-wr.top)
       const style=getComputedStyle(words)
       const font=+parseFloat(style.fontSize).toFixed(2)
       const lines=Math.round(wr.height/parseFloat(style.lineHeight))
       const caption=words.textContent,annotation=sub.textContent
       const z={k,size,id:m.id,i,font,lines,caption,annotation,w:Math.round(w),h:Math.round(h),area:[host.clientWidth,host.clientHeight],textH:Math.round(wr.height)}
       if(!caption.length||hr.width<10||wr.height<1||p.line!==i)z.blank=true
       results.push(z)
      }
     }
     return results
    },[k,size,PICK,REAL])
    rows.push(...stats)
    const bad=stats.filter(r=>r.w>1||r.h>1||r.blank)
    console.log(k,size,stats.length,'bad',bad.length,'worst',Math.max(...stats.map(v=>v.h)),bad.slice(0,4).map(v=>v.id+'.'+v.i+' '+v.w+'x'+v.h).join(' '))
    record()
   }
  }
 }catch(e){console.log('ERROR',e.stack.slice(0,413));errors.push(e.message)}finally{await browser.close();record();if(errors.length)process.exitCode=1}
})()

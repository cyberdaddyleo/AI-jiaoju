/** Exercise every Chinese story pin and both English speaker controls with real pointers. */
const fs=require('fs'),{chromium}=require('playwright'),path=require('path'),{pathToFileURL}=require('url'),assert=require('node:assert/strict')
const {STU=process.cwd(),TEST=STU+'/qa',PROOF=STU+'/qa',FROM='',MOB,W='',H='',TAG='languages',PICK=''}=process.env
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 let state={zh:{lessons:0,picks:0},en:{lessons:0,picks:0},issues:[],notes:[]},id
 try{
  for(const k of ['zh','en']){
   const p=await b.newPage({offline:true,viewport:{width:+W||(MOB?360:1440),height:+H||(MOB?780:900)},isMobile:!!MOB,hasTouch:!!MOB})
   const add=(...e)=>{state.issues.push([k,id,...e]);if(state.issues.length<12)console.log('ERROR',k,id,JSON.stringify(e).slice(0,160))}
   p.on('pageerror',e=>add(e.message.slice(0,155)))
   await p.route(/^https?:/i,r=>{add('net');return r.abort()})
   p.setDefaultTimeout(12500)
   await p.goto(pathToFileURL(FROM?path.join(FROM,'分科版',k==='zh'?'语文':'英语','index.html'):STU+'/qa/'+k+'.html').href)
   const names=await p.evaluate(()=>library().map(m=>m.id))
   for(id of names){
    if(PICK&&!PICK.split(' ').includes(id))continue
    const before=state.issues.length
    await p.evaluate(id=>{if(m.id!==id)go(id)},id)
    await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready,id)
    const btns=await p.evaluate(async()=>{
     await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
     const sel=m.dialog?'.speakerTag':'.inkPin'
     const elements=[...document.querySelectorAll('.vFrame .vLabel'+sel+':not([hidden])')].filter(o=>o.offsetWidth)
     return {keys:elements.map(o=>o.dataset.who||o.dataset.part),expected:m.dialog?2:m.readingSet.pins.length,task:!!m.artTasks}
    })
    if(!btns.keys.length)add('no clickable scene tags')
    if(btns.keys.length!==btns.expected)state.notes.push([k,id,btns.keys.length,btns.expected])
    for(const key of btns.keys.reverse()){
     const point=await p.evaluate(key=>{
      const role=m.dialog?Number(key==='B'):null
      const sel=m.dialog?'[data-who="'+key+'"]':'[data-part="'+key+'"]'
      const el=document.querySelector('.vFrame .vLabel'+sel+':not([hidden])')
      if(!el||!el.offsetWidth)return null
      const r=el.getBoundingClientRect(),x=r.left+.5*r.width,y=r.top+.5*r.height
      const node=document.elementFromPoint(x,y)
      return {x,y,ok:el.contains(node),cover:node?.className?.baseVal||node?.className,
       target:role===null?Number(key):p.line%2===role?(p.line+2)%m.artRows.length:Math.floor(p.line/2)*2+role,old:m.artTasks?p.variant:p.line}
     },key)
     if(!point){add('disappeared',key);continue}
     if(!point.ok){add('covered',key,point.cover);continue}
     if(MOB)await p.touchscreen.tap(point.x,point.y)
     else await p.mouse.click(point.x,point.y)
     const value=await p.evaluate(async()=>{
      await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
      return m.artTasks?p.variant:p.line
     })
     state[k].picks++
     if(value!==point.target)add('different cue',key,point.old,point.target,value)
    }
    if(state.issues.length!==before&&state.issues.length<30)await p.screenshot({path:PROOF+'/'+TAG+'-question-'+k+'-'+id+'.jpg',quality:92})
    state[k].lessons++
   }
   await p.close();console.log('DONE',k,JSON.stringify(state[k]),state.issues.length,state.notes.length)
  }
  assert.equal(state.issues.length,0)
  if(!PICK)assert.equal(state.zh.lessons+state.en.lessons,100)
 }finally{
  await b.close()
  fs.writeFileSync(path.join(TEST,TAG+'-cues.json'),JSON.stringify(state,null,1))
 }
})().catch(e=>{console.error(e.stack.slice(0,532));process.exitCode=1})

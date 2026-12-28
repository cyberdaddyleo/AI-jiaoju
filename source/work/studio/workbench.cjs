// Offline integration. Pass a path to an existing workbench, in a fresh browser context per pack.
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),pw=require('playwright'),assert=require('node:assert/strict')
const {STU=process.cwd(),PROOF=STU+'/qa',TEST=STU+'/qa',TAG='bench',BENCH,PACK}=process.env
const url=f=>pathToFileURL(path.resolve(f)).href
;(async()=>{
 const b=await pw.chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader','--mute-audio']})
 let p=null,stage='',f
 const err=[],log=(...v)=>console.log(...v)
 const dest=n=>path.join(PROOF,TAG+'-'+n+'.jpg')
 try{
 const args=process.argv.slice(2)
 const work=path.resolve(BENCH)
 for(const arg of args){
  const [k,lessons]=arg.split(':'),ids=lessons.split(','),label=k+'-'+ids[0]
  stage=label
  const ctx=await b.newContext({offline:true,acceptDownloads:true,viewport:{width:1600,height:900}})
  try{
   await ctx.route(/^https?:/i,r=>{err.push(['unexpected request',r.request().url().slice(0,94)]);return r.abort()})
   await ctx.addInitScript(()=>{
    const play=HTMLMediaElement.prototype.play
    HTMLMediaElement.prototype.play=function(){
     window.vocal=this
     return play.call(this)
    }
   })
   p=await ctx.newPage()
   p.on('pageerror',e=>{err.push([stage,e.message.substring(0,180)]);log('ERROR',e.stack?.slice(0,282))})
   p.on('console',m=>{if(m.type()==='error'){err.push([stage,m.text().slice(0,185)]);log('ERROR MESSAGE',m.text().slice(0,125))}})
   p.setDefaultTimeout(11000)
   const shot=async n=>{await p.waitForTimeout(140);await p.screenshot({path:dest(label+'-'+n),quality:92})}
   let pack
   if(!PACK){
    await p.goto(url(STU+'/qa/'+k+'.html'),{timeout:30000})
    pack=await p.evaluate(ids=>asPack({title:'互动 '+ids.join(' '),scenes:ids.map(i=>defaultScene(i))}),ids)
   }else pack=JSON.parse(fs.readFileSync(PACK))
   const input=PACK||path.join(TEST,TAG+'-'+label+'.课件包.json')
   const deck=pack.cw
   if(!PACK)fs.writeFileSync(input,JSON.stringify(pack))
   log('SIZE',label,fs.statSync(input).size,pack.cw.scenes.length)
   const run=async(rootSel,kind)=>{
    const root=p.locator(rootSel)
    for(let i=0;i<ids.length;i++){
     if(i)await root.locator('[data-a=next]').click()
     const id=ids[i]
     const frame=root.frameLocator('iframe.cw-custom')
     await frame.locator('.vWorld canvas:visible').first().waitFor()
     const stageFrame=await (await root.locator('iframe.cw-custom').elementHandle()).contentFrame()
     assert(stageFrame)
     await stageFrame.waitForFunction(id=>m?.id===id&&window.StudyRoom?.active()?.ready,id)
     // Workbench scales the whole 1600 x 824 iframe as a projection.
     // Chromium CDP reports unscaled child-frame coordinates. Account for the
     // actual transform in the parent; use physical clicks, not dispatchEvent.
     const tap=async button=>{
      const [view,point]=await Promise.all([root.locator('iframe.cw-custom').boundingBox(),button.evaluate(e=>{const r=e.getBoundingClientRect();return [(r.left+r.width/2)/innerWidth,(r.top+r.height/2)/innerHeight]})])
      await p.mouse.click(view.x+point[0]*view.width,view.y+point[1]*view.height)
     }
     const state=await stageFrame.evaluate(()=>[m.id,view,StudyRoom.active()?.info()?.triangles,document.documentElement.scrollWidth-innerWidth,document.body.innerText.length])
     assert.equal(state[0],id)
     assert.equal(state[1],'play')
     assert(state[2]>70,JSON.stringify(state))
     assert.equal(state[3],0)
     if(id==='library'||id==='peach'){
      const attr=id==='library'?'say':'read'
      await tap(frame.locator('[data-'+attr+'=play]:visible').first())
      await stageFrame.waitForFunction(()=>window.vocal?.currentTime>.1&&!vocal.paused)
      await tap(frame.locator('[data-'+attr+'=next]:visible').first())
      await stageFrame.waitForFunction(()=>p.line===1)
     }else if(id==='cellMap'){
      await tap(frame.locator('.vLabel:visible').filter({hasText:'细胞核'}).first())
      await stageFrame.waitForFunction(()=>p.focus===0)
     }else{
      const ctrl=frame.locator('input[type="range"]:visible:not(:disabled)').first()
      if(await ctrl.count()){
       const before=await ctrl.inputValue()
       await ctrl.press(+before>=+(await ctrl.getAttribute('max')||100)?'ArrowLeft':'ArrowRight')
       assert.notEqual(await ctrl.inputValue(),before,'slider value')
      }else{
       const pin=frame.locator('.vLabel:visible').first()
       if(await pin.count())await tap(pin)
      }
     }
     if(!i)await shot(kind)
     log('PLAY',kind,...state)
    }
   }
   await p.goto(url(work))
   await p.locator('#wSub').fill(deck.sub)
   await p.locator('[data-act="w-go"]').click()
   await p.locator('#welcome').waitFor({state:'detached'})
   await p.locator('a[data-page="cw"]').click()
   await p.locator('input[data-chg="ck-import"]').setInputFiles(input)
   const card=p.locator('.ck-card').filter({has:p.getByText(deck.title,{exact:true})}).first()
   await card.waitFor()
   await p.waitForTimeout(380)
   const saved=await p.evaluate(title=>{
    const s=JSON.parse(localStorage.getItem('bzr-workbench-v2'))
    return [Boolean(s&&s.cw&&s.cw.some(c=>c.title===title)),localStorage.getItem('bzr-workbench-v2').length]
   },deck.title)
   log('SAVED',label,...saved)
   if(saved[0]){await p.reload();await card.waitFor()}
   else err.push([stage,'oversize or memory-only'])
   await card.locator('[data-act="ck-edit"]').click()
   await p.locator('#ckBox iframe.cw-custom').waitFor()
   assert.equal(await p.locator('[data-act="ck-go"]').count(),ids.length)
   await p.locator('#ckBox').frameLocator('iframe.cw-custom').locator('.vWorld canvas:visible').first().waitFor()
   await p.locator('[data-act="ck-back"]').click()
   await card.locator('button[data-act="ck-play"]').click()
   await run('#ckPlay','workbench')
   await p.locator('#ckPlay [data-a="exit"]').click()
   await card.locator('button[data-act="ck-more"]').click()
   const dl=p.waitForEvent('download',{timeout:30000})
   await p.locator('button[data-act="ck-export"]').click()
   const result=path.join(TEST,TAG+'-'+label+'.html')
   await (await dl).saveAs(result)
   await p.goto(url(result))
   await run('#cw','export')
  }catch(e){
   log('FAIL',stage,e.stack?.slice(0,530))
   await p.screenshot({path:dest('error-'+stage),quality:90}).catch(()=>{})
   err.push([stage,e.message.slice(0,170)])
  }finally{await ctx.close()}
 }
 log('FINISH',args.length,'cases',err.length,'issues',JSON.stringify(err).slice(0,756))
 assert.equal(err.length,0)
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

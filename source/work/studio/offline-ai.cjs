/** Offline authoring and restricted projection. No requests or credentials. */
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{chromium}=require('playwright'),assert=require('node:assert/strict')
const {STU=process.cwd(),TEST=STU+'/qa',PROOF=STU+'/qa',TAG='custom'}=process.env
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 const problems=[]
 try{
  const ctx=await b.newContext({offline:true,viewport:{width:1440,height:900}})
  await ctx.route(/^https?:/i,r=>{problems.push('network');return r.abort()})
  const p=await ctx.newPage(),a=await ctx.newPage()
  for(const pg of [p,a]){
   pg.on('pageerror',e=>{problems.push(e.message.slice(0,128));console.log('PAGEERROR',e.stack.slice(0,196))})
   pg.on('console',m=>{if(m.type()==='error')problems.push(m.text().slice(0,131))})
   pg.setDefaultTimeout(11500)
  }
  for(const k of ['zh','en','bio','math','geo','phy','chem']){
   await p.goto(pathToFileURL(path.join(STU,'qa',k+'.html')).href)
   await p.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   const ui=await p.evaluate(()=>[typeof AI_EXAMPLE,typeof AI_DIAGRAM,typeof aiScene,typeof samples==='function'?samples().map(d=>d.scenes.length):[],typeof aiWriter])
   console.log(k,JSON.stringify(ui))
   await p.locator('[data-act=aiCreate]:visible').first().click()
   assert.equal(await p.locator('#aiKey').inputValue(),'')
   const canary='notanapikey-'+k+'-teacher-local'
   if(!await p.locator('#aiKey').isVisible())await p.locator('#aiConnect summary').click()
   await p.locator('#aiKey').fill(canary)
   await p.keyboard.press('Escape')
   await p.waitForTimeout(120)
   const fn=path.join(TEST,TAG+'-sample.html')
   for(const kind of ['lite','pack']){
    const obj=await p.evaluate(async kind=>{
     const scene=aiScene(AI_DIAGRAM),id=order[0]
     const data={title:'我的一节课',scenes:[scene]}
     if(kind==='lite')data.scenes.push(defaultScene(id),aiScene(AI_EXAMPLE))
     const html=kind==='lite'?standalone(data,false,true):(await asPack(data)).cw.scenes[0].p.html
     return {id,html,head:scene.title}
    },kind)
    assert(!obj.html.includes(canary),'session key present')
    fs.writeFileSync(fn,obj.html)
    await a.goto(pathToFileURL(fn).href)
    await a.locator('.aiPage:visible').waitFor()
    assert.equal(await a.evaluate(()=>m.id),'customAI')
    assert((await a.locator('.aiTitle').innerText()).includes(obj.head))
    if(k==='math'&&kind==='lite')await a.screenshot({path:path.join(PROOF,TAG+'-sample.jpg')})
    const ctrl=a.locator('.aiPage input[type=range]:visible').first()
    if(await ctrl.count()){
     const n=await ctrl.inputValue()
     await ctrl.press(+n>=+(await ctrl.getAttribute('max')||100)?'ArrowLeft':'ArrowRight')
     assert.notEqual(n,await ctrl.inputValue())
    }
    if(kind==='lite'){
     await a.locator('[data-act=next]:visible').first().click()
     await a.waitForFunction(id=>m.id===id&&window.StudyRoom?.active()?.ready,obj.id)
     await a.locator('[data-act=next]:visible').first().click()
     await a.locator('.aiPage:visible').waitFor()
     assert.equal(await a.evaluate(()=>m.id),'customAI')
    }
   }
   fs.unlinkSync(fn)
   console.log('PASS',k,'offline authoring and projection')
  }
  assert.deepEqual(problems,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e.stack.slice(0,666));process.exitCode=1})


/** Verify note targets on live models and ensure the parameter button is
 * reachable without scrolling a card in compact portrait mode. */
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path'),{pathToFileURL}=require('node:url')
const {HTML='test.html',W=1440,H=900,TOUCH=''}=process.env
const cases={
 bio:{
  stoma:'保卫细胞 气孔',flowerFruit:'柱头 子房',seedling:'胚根 子叶',
  digestion:'口腔 食管 胃 小肠 大肠 小肠绒毛',breath:'肺 膈肌 气管',
  retinalFocus:'角膜与晶状体 视网膜',nephronRoutes:'肾小球 肾小管 集合管 肾脏剖面 血管',
  bloodLoop:'右心房 右心室 右心室 左心室 主动脉 肺部毛细血管 组织毛细血管',
  reflex:'感受器 传入神经 神经中枢 传出神经 效应器'
 },
 geo:{waterBalance:'蒸发 水汽输送 地表径流 地下径流',rainSlope:'迎风坡 背风坡',rainBudget:'蒸发 水汽输送 降水 年径流 地下径流 蒸散发'}
}
const alias={蒸发:'海面蒸发',血管:'肾小管周围的血管'}
const inspectable=new Set(['stoma','flowerFruit','breath','retinalFocus','waterBalance','rainSlope','rainBudget'])
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 let step='home',n=0,m=0
 const page=await b.newPage({viewport:{width:+W,height:+H},hasTouch:!!TOUCH,offline:true,reducedMotion:'reduce'})
 const errors=[]
 page.setDefaultTimeout(5000)
 page.on('pageerror',e=>errors.push(e.message))
 page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url().slice(0,123))})
 const click=loc=>TOUCH?loc.tap():loc.click()
 try{
  await page.goto(pathToFileURL(path.resolve(HTML)).href)
  for(const [key,batch] of Object.entries(cases)){
   for(const [id,captions] of Object.entries(batch)){
    await page.evaluate(([k,id])=>campus.enter(k,id),[key,id])
    const f=page.frame({name:key})
    await f.waitForFunction(id=>window.StudyRoom?.active()?.ready&&m.id===id,id)
    const snapshot=()=>f.evaluate(()=>JSON.stringify(p))
    for(const name of captions.split(' ')){
     step=id+' / '+name
     const pin=f.locator('.vLabel:visible').filter({hasText:new RegExp('^(?:[0-9]\\s+)?'+name+'(?:\\s+\\d+ mm)?$')}).first()
     const before=await snapshot()
     await click(pin)
     const label=alias[name]||name
     const title=await f.locator('.pickNote strong').textContent()
     assert.equal(title,label,step)
     assert((await f.locator('.pickNote p').textContent()).length>7)
     if(inspectable.has(id))assert.equal(await snapshot(),before)
     assert.equal(await f.locator('section.vTune').count(),0)
     n++
     const adjust=f.locator('.pickNote .pickAdjust')
     const targets=f.locator('.pickNote button')
     for(const btn of await targets.all()){
       const reachable=await btn.evaluate(el=>{
         const r=el.getBoundingClientRect()
         return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))
       })
       assert(reachable,step+' obscured: '+await btn.textContent())
     }
     if(await adjust.count()){
       const selected=await snapshot()
       await click(adjust)
       assert.equal(await f.locator('.vTune strong').textContent(),title)
       assert((await f.locator('.vTune [data-tune]').count())>0)
       assert.equal(await snapshot(),selected)
       await click(f.locator('button[aria-label=关闭调节]'))
       m++
     }else await click(f.locator('.pickClose'))
     assert.equal(await f.locator('.pickNote,.vTune,.vLabel.pickActive,.pickSpot').count(),0)
    }
   }
  }
  assert.deepEqual(errors,[])
  console.log('PASS',+W,+H,n,'explanations',m,'control buttons')
 }catch(e){console.log('FAILED',step,n,m,errors.slice(0,4));await page.screenshot({path:'qa/points-check-'+W+'.jpg'});throw e}
 finally{await b.close()}
})()

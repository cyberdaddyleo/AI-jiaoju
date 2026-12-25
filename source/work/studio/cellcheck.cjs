// Real screen-space input against the offline distribution. The coordinates
// are interior pixels of the rendered organelles, not simulated state changes.
const {chromium}=require('playwright'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url'),path=require('node:path')
const {HTML='test.html',SINGLES='',TOUCH=''}=process.env
const plant='细胞核 细胞膜 线粒体 细胞质 细胞壁 中央液泡 叶绿体 内质网 高尔基体 核糖体'.split(' ')
const animal=plant.slice(0,4).concat(plant.slice(7))
const points={
 desktop:{
  waterCell:[[801,335],[1038,321],[888,496],[904,315],[464,636],[593,423],[531,559],[788,428],[775,524],[868,555]],
  cellMap:[[794,327],[1038,321],[895,485],[905,316],[464,636],[593,449],[955,383],[788,428],[774,515],[868,555]],
  animal:[[665,368],[847,605],[898,359],[818,331],[718,494],[796,503],[860,420]]
 },
 touch:{
  waterCell:[[241,293],[357,289],[290,367],[294,286],[261,439],[145,350],[318,314],[238,340],[232,381],[276,400]],
  cellMap:[[241,292],[357,289],[290,367],[294,286],[261,439],[146,350],[318,317],[238,340],[232,381],[276,400]],
  animal:[[180,311],[258,430],[206,403],[252,294],[205,371],[242,375],[273,336]]
 }
}
async function run(browser,touch){
 const v=touch?'touch':'desktop',xy=points[v]
 const page=await browser.newPage({hasTouch:touch,offline:true,viewport:touch?{width:390,height:844}:{width:1440,height:900}})
 page.setDefaultTimeout(6600)
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url().slice(0,84))})
 let f,step='open'
 const at=sel=>f.locator(sel).first()
 const send=(x,y)=>touch?page.touchscreen.tap(x,y):page.mouse.click(x,y)
 const open=async()=>{if(!await at('aside.controls').isVisible())await at('.uKnob').click()}
 const fold=async()=>{if(touch&&await at('aside.controls').isVisible())await at('.controlName').click()}
 const pause=()=>f.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))))
 const cd=touch?await page.context().newCDPSession(page):null
 const finger=(type,pts)=>cd.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map(([x,y],i)=>({x,y,id:i}))})
 async function lesson(id){
  step=id
  if(SINGLES){f=page.mainFrame();await f.evaluate(id=>go(id),id)}
  else{await page.evaluate(id=>campus.enter('bio',id),id);f=page.frame({name:'bio'})}
  await f.waitForFunction(id=>window.StudyRoom?.active()?.ready&&m.id===id,id)
  await fold();await pause()
 }
 const state=()=>f.evaluate(()=>({...p,show}))
 const camera=()=>f.evaluate(()=>StudyRoom.active().info())
 const pick=async(which,idx)=>{
  step=which+' '+idx
  const name=(which==='animal'?animal:plant)[idx],before=await state()
  await send(...xy[which][idx]);await pause()
  const after=await state()
  assert.deepEqual(after,{...before,focus:idx},step+' experiment changed')
  assert.equal(await at('.atlasName').textContent(),name)
  assert.equal(await at('select[data-param=focus] option:checked').textContent(),name)
  assert(await at('.atlasDescription').textContent().then(s=>s.length>7))
  assert.equal(await at('.vTune,.inspectBack').count(),0)
  assert.equal(await at('.vLabel.isPin:visible').textContent(),name)
 }
 try{
  await page.goto(pathToFileURL(path.resolve(SINGLES||HTML)).href)
  await lesson('waterCell')
  for(let i=0;i<plant.length;i++)await pick('waterCell',i)
  step='tap twice and return'
  const [x,y]=xy.waterCell[0]
  const prev=await camera()
  await send(x,y);await send(x,y)
  await at('.inspectBack').waitFor()
  assert.match(await at('.inspectBack').textContent(),/细胞核/)
  await f.waitForFunction(()=>StudyRoom.active().info().calls===1)
  await at('[data-ui=in]').click()
  await at('.vFrame canvas').focus();await page.keyboard.press('ArrowRight')
  assert(Math.abs((await camera()).azimuth-prev.azimuth)>.02)
  const back=at('.inspectBack')
  if(touch)await back.tap()
  else{
   // A pressed style must not replace the horizontal centering transform.
   // Some engines reevaluate the hit target at release.
   const box=await back.boundingBox()
   await page.mouse.move(box.x+box.width*.31,box.y+box.height*.5)
   await page.mouse.down()
   const pressed=await back.boundingBox()
   assert(Math.abs(pressed.x-box.x)<1)
   await page.mouse.up()
  }
  assert(Math.abs((await camera()).azimuth-prev.azimuth)<.0001)
  assert.equal((await camera()).zoom,prev.zoom)
  assert.equal((await state()).focus,0)
  step='water preset and live observation'
  await open()
  await at('select[data-param=focus]').selectOption('7')
  await at('#preset').selectOption('2')
  assert.deepEqual(await state(),{outer:2,step:100,focus:7,show:true})
  await at('#toggle').click()
  await fold()
  assert.equal(await at('.atlasName').textContent(),'内质网')
  assert.equal(await at('.vLabel.isPin:visible').textContent(),'内质网')
  await at('.atlasFigure:visible,.partZoom:visible').click()
  await at('.inspectBack').waitFor()
  await page.keyboard.press('Escape')
  assert.equal((await state()).outer,2)
  await open();await at('[data-ui=reset]').click();await fold();await pause()
  step='jitter'
  if(touch){
   await finger('touchStart',[[x,y]])
   await finger('touchMove',[[x+5,y+2]])
   await finger('touchEnd',[])
  }else{
   await page.mouse.move(x,y);await page.mouse.down()
   await page.mouse.move(x+3,y+1);await page.mouse.up()
  }
  assert.equal((await state()).focus,0)
  assert(Math.abs((await camera()).azimuth-prev.azimuth)<.0001)
  step='drag and cancel'
  const [mx,my]=xy.waterCell[5]
  if(touch){
   await finger('touchStart',[[mx,my]]);await finger('touchCancel',[])
   assert.equal((await state()).focus,0)
   await finger('touchStart',[[mx,my]])
   for(let i=1;i<=4;i++)await finger('touchMove',[[mx+i*14,my+2]])
   await finger('touchEnd',[])
  }else{
   await page.mouse.move(mx,my);await page.mouse.down()
   await page.mouse.move(mx+100,my+10,{steps:4});await page.mouse.up()
  }
  assert.equal((await state()).focus,0)
  assert(Math.abs((await camera()).azimuth-prev.azimuth)>.02)
  await at('[data-ui=restore]').click();await pause()
  await lesson('cellMap')
  for(let i=0;i<plant.length;i++)await pick('cellMap',i)
  step='focus mode with no observation sidebar'
  await at('[data-ui=focus]').click();await pause()
  const mito=at('.vLabel:visible:text-is("线粒体")')
  if(touch)await mito.tap();else await mito.click()
  await at('.vInfo:visible').waitFor()
  assert.equal(await at('.vInfo b').textContent(),'线粒体')
  assert(await at('.vInfo').evaluate(el=>{
    const r=el.getBoundingClientRect()
    return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))
  }))
  await at('.vInfo [data-ui=note]').click()
  await at('[data-ui=focus]').click();await pause()
  step='keyboard label'
  const label=at('.vLabel:visible:text-is("细胞核")')
  await label.focus();await page.keyboard.press('Enter')
  assert.equal((await state()).focus,0)
  await open()
  await at('select[data-param=focus]').selectOption('9')
  await f.locator('.atlasPair button').last().click()
  assert.equal((await state()).focus,6)
  assert.equal(await at('.atlasName').textContent(),'核糖体')
  await fold();await pause()
  for(let i=0;i<animal.length;i++)await pick('animal',i)
  step='no name disclosure'
  await open();await at('#toggle').click();await fold();await pause()
  await send(...xy.animal[0]);await pause()
  assert.equal((await state()).focus,0)
  assert.equal(await f.locator('.atlasName,.vLabel:visible,.vInfo:visible,.inspectBack,.partZoom:visible,.pickTip:visible').count(),0)
  assert.equal(await at('select[data-param=focus] option:checked').textContent(),'结构 1')
  assert.deepEqual(errors,[])
  console.log('PASS',v,plant.length,'osmosis +',plant.length,'plant +',animal.length,'animal, observation, double tap, return, conditions, jitter, drag, keyboard, names')
 }catch(e){console.error(v,step,errors.slice(0,4));await page.screenshot({path:'qa/cell-error-'+v+'.jpg'});throw e}
 finally{await page.close()}
}
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{for(const t of TOUCH?[TOUCH==='1']:[false,true])await run(browser,t)}finally{await browser.close()}
})()

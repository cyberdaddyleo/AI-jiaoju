/** Check the new visual controls against the lesson state, not against a static screenshot.
 * Run from work/studio after make.py --single. No API service is used. */
const {chromium}=require('playwright'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url'),path=require('node:path')
const {HTML='test.html',W='1586',H='992'}=process.env
const narrow=+W<960
async function check(browser){
 const p=await browser.newPage({offline:true,viewport:{width:+W,height:+H},hasTouch:narrow})
 p.setDefaultTimeout(5800)
 const errors=[],network=[],log=[]
 p.on('pageerror',e=>errors.push(e.message))
 p.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url().slice(0,90))})
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,132))})
 let f,stage='home'
 const on=sel=>f.locator(sel).first()
 const click=async a=>on('[data-ui="'+a+'"]:visible').click()
 const state=()=>f.evaluate(()=>({...p,show}))
 const ready=()=>f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
 const select=async(k,name)=>{
   stage=k+' '+name;await p.evaluate(([k,id])=>campus.enter(k,id),[k,name])
   f=p.frame({name:k});await ready()
   assert.equal(await f.evaluate(()=>m.id),name)
   assert((await on('.uBrand img').evaluate(b=>b.decode().then(()=>b.naturalWidth)))>10)
 }
 const open=async()=>{
   if(!await on('aside.controls').isVisible())await on('.uKnob').click()
 }
 const close=async()=>{
   if(narrow&&await on('.controls').isVisible())await on('.controlName').click()
 }
 const delta=(a,b)=>Math.abs(a-b)<.00006
 try{
  await p.goto(pathToFileURL(path.resolve(HTML)).href)
  await select('bio','cellMap')
  stage='shelf'
  if(narrow)await on('header [data-ui=library]').click()
  await on('.atlasSection').click()
  assert.equal(await on('.atlasSection').getAttribute('aria-expanded'),'true')
  await on('.domain [data-act=category][data-val="人体"]').click()
  assert.match(await on('.atlasSection').innerText(),/人体/)
  await on('.atlasSection').click();await on('.domain .atlasAll').click()
  assert.match(await on('.atlasSection').innerText(),/全部分类/)
  await on('[data-act=lessonType][data-val="演示"]').click()
  assert.equal(await f.locator('#modelList .atlasMini img').count(),38)
  await on('#search').fill('叶绿体')
  await on('#modelList [data-val=cellMap]').click();await ready()
  assert.equal(await f.evaluate(()=>m.id),'cellMap')
  if(narrow&&await f.evaluate(()=>document.body.classList.contains('drawer')))await click('library')
  log.push('筛选与检索')
  stage='direct pin and section'
  await close()
  const pin=on('.vLabel:visible:text-is("细胞核")')
  await pin.click()
  assert.equal((await state()).focus,0)
  assert.match(await f.locator('.atlasName').textContent(),/细胞核/)
  await click('extra-0');await p.waitForTimeout(520)
  await click('extra-0')
  await open()
  await f.locator('.atlasPair button').last().click()
  assert.equal((await state()).type,1)
  await on('select[data-param=focus]').selectOption('6')
  assert.equal(await on('.atlasName').textContent(),'核糖体')
  assert.equal(await on('.atlasPair button[aria-pressed=true]').textContent(),'动物细胞')
  log.push('细胞分层与切换')
  for(let t=0;t<2;t++)for(let j=0;j<(t?7:10);j++){
    stage='inspection '+t+':'+j
    await open()
    await f.locator('.atlasPair button').nth(t).click()
    await on('select[data-param=focus]').selectOption(''+j)
    await close()
    const name=await on('.atlasName').textContent()
    assert.equal(await on('select[data-param=focus] option:checked').textContent(),name)
    assert(await on('.atlasFigure img').evaluate(i=>i.decode().then(()=>i.naturalWidth>64)))
    await click('in')
    const prev=await f.evaluate(()=>StudyRoom.active().info())
    await on('.atlasFigure:visible,.partZoom:visible').click()
    await on('.inspectBack').waitFor()
    await f.waitForFunction(()=>!document.querySelector('.vLabel:not([hidden])'))
    assert((await on('.inspectBack').innerText()).includes(name))
    await f.waitForFunction(()=>StudyRoom.active().info().calls===1)
    const renderer=on('.vFrame canvas')
    await renderer.focus();await p.keyboard.press('ArrowRight')
    await click('in')
    const isolated=await f.evaluate(()=>StudyRoom.active().info())
    assert(isolated.triangles>5);assert(!delta(isolated.azimuth,prev.azimuth))
    if(j%2)await on('.inspectBack').click();else await p.keyboard.press('Escape')
    assert.equal(await on('.inspectBack').count(),0)
    const restored=await f.evaluate(()=>StudyRoom.active().info())
    assert(delta(restored.azimuth,prev.azimuth)&&delta(restored.zoom,prev.zoom))
    await click('restore')
  }
  log.push('17 个独立观察、旋转与返回')
  stage='hidden labels'
  await open();await on('#toggle').click();await close()
  await f.waitForFunction(()=>document.querySelectorAll('.vLabel:not([hidden]),.vGuide:not([hidden])').length===0)
  assert.equal(await on('.atlasFigure:visible,.partZoom:visible,.vInfo:visible').count(),0)
  assert.match(await on('select[data-param=focus] option:checked').textContent(),/结构/)
  await open();await on('#toggle').click();await close()
  await f.waitForFunction(()=>document.querySelectorAll('.vLabel:not([hidden])').length>=3)
  await on('.atlasFigure:visible,.partZoom:visible').click();await open();await on('#toggle').click();await close()
  assert.equal(await on('.inspectBack').count(),0)
  assert.equal(await on('.atlasName').count(),0)
  await open();await click('reset');await close()
  assert((await state()).show)
  log.push('隐藏名称与恢复')
  await select('geo','waterBalance')
  assert.equal(await on('.atlasBalance').textContent(),'储水变化　0 mm')
  await on('.basinTag:visible:has-text("降水")').click()
  assert.equal((await state()).rain,1000)
  assert((await on('.atlasBalance').textContent()).includes('+100 mm'))
  await on('.vActions button:text-is("暂停动效")').click()
  await on('.vActions button:text-is("播放动效")').click()
  await open();await on('#toggle').click();await close()
  assert.equal((await state()).show,false)
  await on('.basinTag:has-text("地下径流")').waitFor({state:'hidden'})
  await open();await click('reset');await close()
  assert.equal((await state()).rain,900)
  log.push('水量平衡与暂停')
  await select('phy','lever')
  await open();await on('.controls [data-act=plus][data-val=l]').click()
  assert.equal(await on('.atlasFlow b').textContent(),'0.90 N·m')
  await close();await click('extra-0')
  const q=await state();assert.equal(q.l*q.a,q.r*q.b)
  await click('tool1')
  assert.equal(await f.locator('#learn .learnClose').count(),1)
  await click('collapse');await click('tool1')
  assert.equal(await f.locator('#learn .learnClose').count(),1)
  await click('collapse')
  log.push('力矩与实验记录')
  await select('chem','electron')
  const first=await on('.atlasElement strong').textContent()
  await f.evaluate(()=>change({[m.params[0].key]:6}))
  assert.notEqual(first,await on('.atlasElement strong').textContent())
  await select('bio','heartVolume')
  const before=await on('.atlasChart svg').getAttribute('aria-label')
  await f.evaluate(()=>change({a:95}))
  assert.notEqual(before,await on('.atlasChart svg').getAttribute('aria-label'))
  await open();await on('#toggle').click();await close()
  assert.equal(await on('.atlasChart .baseline').evaluate(x=>x.style.visibility),'hidden')
  log.push('元素卡和基准图')
  for(const k of ['zh','math','en','phy','chem','bio','geo']){
   stage='miniatures '+k
   await p.evaluate(k=>campus.enter(k),k);f=p.frame({name:k});await ready()
   const stats=await f.evaluate(async()=>{
    const data=JSON.parse(document.getElementById('thumbAtlas').textContent)
    const lessons=library()
    const broken=lessons.filter(a=>!data[a.id]).map(a=>a.id)
    // Avoid one round trip through the frame scheduler for every item,
    // while keeping the decoded thumbnail working set small on laptops.
    const tiles=Object.entries(data)
    for(let n=0;n<tiles.length;n+=10){
     await Promise.all(tiles.slice(n,n+10).map(async([key,v])=>{
      const i=new Image();i.src=v;await i.decode()
      if(!i.naturalWidth||!i.naturalHeight)broken.push(key)
     }))
    }
    return [lessons.length,broken]
   })
   assert.deepEqual(stats[1],[])
  }
  log.push('所有缩略图')
  assert.deepEqual(errors,[]);assert.deepEqual(network,[])
  console.log(W+'×'+H,'通过',log.join('，'))
 }catch(e){
  console.log('FAILED',stage,errors,network)
  await p.screenshot({path:'qa/failed-atlas-'+W+'.jpg'})
  throw e
 }finally{await p.close()}
}
;(async()=>{const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']});try{await check(b)}finally{await b.close()}})()

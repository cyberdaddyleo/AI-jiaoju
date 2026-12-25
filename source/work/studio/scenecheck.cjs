// Offline click-through of classroom examples. Run after make.py --single.
const {chromium}=require('playwright')
const assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const path=require('node:path')

async function examples(browser) {
 const page=await browser.newPage({offline:true,viewport:{width:1586,height:992}})
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url().slice(0,85))})
 page.setDefaultTimeout(6000)
 await page.goto(pathToFileURL(path.resolve(process.env.HTML||'test.html')).href)
 let frame
 const open=async(key,id)=>{
  await page.evaluate(([k,i])=>campus.enter(k,i),[key,id])
  frame=page.frame({name:key})
  await frame.waitForFunction(i=>window.StudyRoom?.active()?.ready&&m.id===i,id)
  await frame.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))))
 }
 const label=text=>frame.locator('.vLabel:visible').filter({hasText:text}).first().click()
 const act=id=>frame.locator('[data-ui=extra-'+id+']:visible').first().click()
 const state=()=>frame.evaluate(()=>({...p,show,rows:m.read(p,t).map(v=>v[1])}))
 const drag=async(x,y,dx,dy)=>{
  await page.mouse.move(x,y);await page.mouse.down()
  await page.mouse.move(x+dx,y+dy,{steps:7});await page.mouse.up()
 }
 await open('bio','web')
 const species=['草','蝗虫','蛙','蛇','兔','鹰']
 for(const [i,name] of species.entries()){
  await label(name)
  assert.equal((await state()).id,i)
 }
 for(const view of [1,2,0]){
  await frame.evaluate(view=>change({view}),view)
  assert.deepEqual((await state()).rows,['鹰',3,0])
 }
 console.log('Food web, six species and three views')
 for(const [id,n] of [['pea',2],['independent',4]]){
  await open('bio',id)
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){
   const index=j*n+i
   const [x,y,width,height]=n===2?[671,350,497,332]:[509,281,579,379]
   await page.mouse.click(x+width*(i+.5)/n,y+height*(j+.5)/n)
   assert.equal((await state()).focus,index,id+' grid cell '+index)
  }
  await act(0)
  assert.equal((await state()).focus,0)
  await frame.locator('#toggle').click()
  assert.equal((await state()).show,false)
  if(n===4)assert(!(await frame.locator('.atlasSide').innerText()).includes('选中基因型'))
  await frame.locator('#toggle').click()
  assert.equal((await state()).show,true)
  console.log(id,n*n,'cells, cycle and reveal')
 }
 await open('geo','discharge')
 const initial=await state()
 await drag(765,469,0,-52)
 let river=await state()
 assert(river.depth>initial.depth,'dragging the water should raise its surface')
 await label('河底宽')
 await label('m/s')
 await label('水深')
 river=await state()
 assert.notEqual(river.bottom,initial.bottom)
 assert.notEqual(river.v,initial.v)
 const area=river.depth*(river.bottom+2*river.depth)
 assert.equal(+river.rows[0],river.bottom+4*river.depth)
 assert.equal(+river.rows[1],area)
 assert(Math.abs(+river.rows[2]-area*river.v)<.051)
 console.log('Channel area and discharge',river.rows)
 await open('geo','seaBreeze')
 await label('海面');await label('陆地')
 const coast=await state()
 assert.equal(coast.rows[1],'海向陆')
 await label('高压')
 assert.equal((await state()).rows[1],'陆向海')
 await open('geo','front')
 const first=await state()
 await label('冷气团')
 assert.notEqual((await state()).mode,first.mode)
 await label(/^测站/)
 assert.notEqual((await state()).x,first.x)
 console.log('Pressure, wind, fronts and weather station')
 for(const [key,id] of [['zh','humble'],['en','train']]){
  await open(key,id)
  const send=v=>frame.locator('['+(key==='zh'?'data-read':'data-say')+'="'+v+'"]:visible').first().click()
  const line=()=>frame.evaluate(()=>({line:p.line,open:p.open,variant:p.variant}))
  for(let i=1;i<=3;i++){await send('next');assert.equal((await line()).line,i)}
  await send('prev');assert.equal((await line()).line,2)
  await send('mode1')
  const hidden=await line()
  assert.equal(hidden.variant,1)
  assert.equal(hidden.open,0)
  await send(key==='zh'?'expose':'demo')
  const revealed=await line()
  assert.equal(revealed.open,1<<revealed.line)
  await send(key==='zh'?'expose':'mode1')
  assert.deepEqual(await line(),hidden)
  console.log(key,'forward/back and mask/reveal')
 }
 // The projected focal point is smaller than its surrounding grab target.
 await page.setViewportSize({width:1440,height:900})
 await open('phy','lens')
 const lens=await state()
 await drag(641,405,-56,0)
 assert((await state()).f>lens.f)
 await frame.evaluate(()=>change({f:10,u:30}))
 await page.waitForTimeout(160)
 await drag(534,388,48,0)
 assert((await state()).u<lens.u)
 console.log('Optics, focal point and object drag')
 assert.deepEqual(errors,[])
 await page.close()
}

;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{await examples(b)}finally{await b.close()}
})()

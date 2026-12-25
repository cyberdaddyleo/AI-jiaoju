// Old waterCell slides have no focus value. Animal indices 4–6 differ
// from the plant indices and must keep their meaning on record and export.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url'),path=require('node:path'),assert=require('node:assert/strict'),fs=require('node:fs')
const url=file=>pathToFileURL(path.resolve(file)).href
const input=process.env.SINGLES||'qa/bio.html'
const ready=(pg,id)=>pg.waitForFunction(id=>window.StudyRoom?.active()?.ready&&m.id===id,id)
const state=pg=>pg.evaluate(()=>({...p,name:StudyRoom.active().specimen().name}))
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 const output=path.resolve('qa/cellrecords-'+process.pid+'.html'),errors=[]
 async function open(file){
  const p=await browser.newPage({offline:true,viewport:{width:1440,height:900}})
  p.setDefaultTimeout(7200)
  p.on('pageerror',e=>errors.push(e.message))
  p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url().slice(0,100))})
  await p.goto(file)
  return p
 }
 try{
  const p=await open(url(input)+'#cellMap')
  await ready(p,'cellMap')
  for(const [index,name] of ['内质网','高尔基体','核糖体'].entries()){
   const result=await p.evaluate(i=>{
    change({type:1,focus:4+i})
    const desc=textVal(m.params.find(q=>q.key==='focus'),p.focus)
    action('record')
    return [desc,records.at(-1).data]
   },index)
   assert.equal(result[0],name)
   assert.equal(Object.fromEntries(result[1])['当前结构'],name)
   assert.equal(result[1].filter(([,v])=>v===name).length,1)
  }
  await p.evaluate(()=>{change({type:0,focus:5});action('restoreRow','0')})
  assert.deepEqual(await state(p),{type:1,focus:4,name:'内质网'})
  const animal=await p.evaluate(()=>capture())
  await p.evaluate(()=>go('waterCell'))
  await ready(p,'waterCell')
  const modern=await p.evaluate(()=>{
    change({outer:2,step:55,focus:8});action('record')
    change({outer:1,step:25,focus:0});action('restoreRow','0')
    return capture()
  })
  assert.deepEqual(modern.params,{outer:2,step:55,focus:8})
  const legacy={...modern,params:{outer:2,step:20}}
  const html=await p.evaluate(scenes=>standalone({title:'细胞结构对照',scenes}),[legacy,animal,modern])
  fs.writeFileSync(output,html)
  await p.close()
  const q=await open(url(output))
  await ready(q,'waterCell')
  await q.waitForSelector('.player')
  assert.deepEqual(await state(q),{outer:2,step:20,focus:5,name:'中央液泡'})
  await q.locator('.vLabel:visible:text-is("中央液泡")').click()
  assert.deepEqual(await state(q),{outer:2,step:20,focus:5,name:'中央液泡'})
  await q.locator('[data-act=next]').click()
  await ready(q,'cellMap')
  assert.deepEqual(await state(q),{type:1,focus:4,name:'内质网'})
  await q.locator('[data-act=next]').click()
  await ready(q,'waterCell')
  assert.deepEqual(await state(q),{outer:2,step:55,focus:8,name:'高尔基体'})
  await q.locator('.partZoom:visible').click()
  assert.match(await q.locator('.inspectBack').innerText(),/高尔基体/)
  await q.locator('.inspectBack').click()
  assert.deepEqual(await state(q),{outer:2,step:55,focus:8,name:'高尔基体'})
  assert.deepEqual(errors,[])
  console.log('PASS old and current scenes, observation rows, teacher export + presenter, inspection, no network')
 }finally{
  await browser.close()
  fs.rmSync(output,{force:true})
 }
})()

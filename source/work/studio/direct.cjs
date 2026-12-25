const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({hasTouch:!!process.env.TOUCH,offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

p.on('pageerror',e=>errors.push(e.message))
const open=async(k,id)=>{
 await p.evaluate(([k,id])=>campus.enter(k,id),[k,id])
 const f=p.frame({name:k});await f.waitForSelector('.vWorld[data-ready=true] canvas');await p.waitForTimeout(150);return f
}
const mobile=!!process.env.TOUCH
const f=await open('phy','lever')
const read=()=>f.evaluate(()=>({...p,...StudyRoom.active().info()}))
const tap=async(x,y)=>{if(mobile)await p.touchscreen.tap(x,y);else await p.mouse.click(x,y);await p.waitForTimeout(115)}
const trigger=async l=>{if(mobile)await l.tap();else await l.click()}
const snap=async tag=>p.screenshot({path:'qa/'+(mobile?'touch-':'click-')+tag+'.png'})
const assertVisible=async()=>assert(await f.isVisible('section.vTune'))
const c=await p.context().newCDPSession(p)
const touch=(type,pts)=>c.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map(([x,y],i)=>({x,y,id:i}))})
try{
 let r=await f.locator('canvas').first().boundingBox()
 r=await f.locator('.vFrame canvas').boundingBox()
 let s=r.width*.00868,mid=r.x+r.width*.5,cy=r.y+r.height*.5
 const bpos=async()=>f.locator('.vLabel').first().boundingBox()
 await tap(mid-30*s,cy-1.15*s)
 await assertVisible();await snap('hook')
 console.log('hook popup',await f.innerText('.vTune'))
 await trigger(f.locator('.vTune button[aria-label="增加重力"]'))
 assert.equal((await read()).l,3)
 assert((await f.innerText('#out-l')).includes('3'))
 await trigger(f.locator('.vTune button[aria-label="减少重力"]'))
 assert.equal((await read()).l,2)
 await f.locator('[data-tune=a]').fill('37');await f.locator('[data-tune=a]').press('Enter');assert.equal((await read()).a,37)
 await trigger(f.locator('.vTune button[aria-label=关闭调节]'))
 let lb=await bpos();await tap(lb.x+lb.width/2,lb.y+lb.height/2);await assertVisible()
 assert.equal(await f.locator('.vTune input').first().getAttribute('data-tune'),'a')
 await trigger(f.locator('.vTune button[aria-label=增加力臂]'));assert.equal((await read()).a,38)
 await snap('length');await p.keyboard.press('Escape');assert(!await f.isVisible('.vTune'))
 await tap(mid+20*s,cy-2.6*s);await assertVisible();assert(await f.isVisible('[data-tune=r]'))
 await trigger(f.locator('.vTune button[aria-label=增加重力]'));assert.equal((await read()).r,4)
 await p.keyboard.press('Escape')
 // The engraved ruler and the labels use the same centimetre scale.
 // Account for the current tilt and the 0.765-unit offset of the label.
 const anchor=await bpos()
 s=(mid-anchor.x-anchor.width/2)*2/38
 const beamY=anchor.y+anchor.height*.5+(.765/.078*.991+19*.073)*s
 await tap(mid-42*s,beamY-42*s*.073);console.log('scale',await read());assert(Math.abs((await read()).a-42)<=1)
 await snap('scale')
 if(mobile){
  const start=mid-42*s,y=beamY+8.67*s
  await touch('touchStart',[[start,y]])
  for(let i=1;i<=7;i++)await touch('touchMove',[[start+2*s*i,y]])
  await touch('touchEnd',[]);await p.waitForTimeout(160)
  console.log('touchdrag',await read());assert(Math.abs((await read()).a-28)<=1)
  const aa=(await read()).a
  await touch('touchStart',[[mid-28*s,y],[mid+60,y]])
  await touch('touchMove',[[mid-30*s,y],[mid+80,y]])
  await touch('touchMove',[[mid-32*s,y],[mid+90,y]])
  await touch('touchEnd',[]);await p.waitForTimeout(160)
  assert.equal((await read()).a,aa);assert((await read()).zoom>1)
 }
 assert.equal((await read()).azimuth,0)
 const b1=await open('bio','cellMap')
 const tag=b1.locator('.vLabel:visible').filter({hasText:'细胞核'}).first()
 assert(await tag.isVisible())
 const rect=await tag.boundingBox();await tap(rect.x+rect.width/2,rect.y+rect.height/2)
 const visible=b1.locator('.atlasSide[data-face=part]:visible .atlasContent,.vInfo:visible')
 assert.equal(await visible.count(),1,'one visible explanation')
 const note=await visible.innerText()
 console.log('nucleus',note)
 assert(note.includes('细胞核')&&note.includes('遗传物质'))
 assert.equal(await b1.evaluate(()=>p.focus),0)
 await snap('cell')
 assert.deepEqual(errors,[])
 console.log('PASS direct interactions',mobile?'touch':'mouse')
}catch(e){await snap('oops');throw e}
}finally{await b.close()}})()


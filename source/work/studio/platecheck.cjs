const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const touch=+process.env.W<960, p=await b.newPage({offline:true,hasTouch:touch,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(6800);await p.goto(file(process.env.HTML||'test.html'))

for(const [k,id]of [['bio','cellMap'],['geo','rainSlope']]){
 await p.evaluate(([k,id])=>campus.enter(k,id),[k,id])
 const f=p.frame({name:k});await f.locator('.vActions [data-ui=plate]').click()
 await f.locator('.plateArt img').evaluate(img=>img.decode())
 const expected=k==='bio'?['细胞核','叶绿体','中央液泡','线粒体','细胞壁','内质网','细胞膜','细胞质']:['水汽来源','迎风坡','云和降水','背风坡','雨影区']
 const masks=k==='bio'?[[316,64,3],[68,205,3],[231,282,1],[107,260,1],[96,110,0],[378,152,2],[183,320,4],[133,179,5],[380,303,6],[155,274,7]]:[[52,162,0],[194,182,1],[151,62,2],[311,129,3],[452,163,4]]
 assert.equal(await f.locator('[data-pin]').count(),expected.length)
 await p.waitForTimeout(225)
 const rect=await f.locator('.plateArt').boundingBox()
 for(const [x,y,i] of masks){
   const pos=[rect.x+rect.width*x/530,rect.y+rect.height*y/354]
   if(touch)await p.touchscreen.tap(...pos);else await p.mouse.click(...pos)
   assert.equal(await f.locator('.plateText strong').textContent(),expected[i],k+' '+x+' '+y)
   assert.equal(await f.locator('[data-pin][aria-pressed=true]').getAttribute('data-pin'),String(i))
 }
 for(const [i,name] of expected.entries()){
   await f.click('[data-pin="'+i+'"]');assert.equal(await f.locator('.plateText strong').textContent(),name)
   assert((await f.innerText('.plateText')).length>12)
 }
 await f.click('#plateHints')
 await p.screenshot({path:'qa/'+k+(touch?'-m':'')+'-plate.png'})
 if(k==='bio'){
   await f.click('[data-pin="0"]')
   await f.click('#plateLocate')
   await f.waitForFunction(()=>!document.querySelector('dialog.platePopup')&&p.focus===0)
   assert.equal(await f.locator('.atlasName').textContent(),'细胞核')
 }else await f.click('#endPlate')
 console.log('OK',k,masks.length,'plate regions,',expected.length,'numbered points')
 if(touch)continue
 await f.evaluate(()=>go(library().find(x=>x.unit).id));await f.waitForSelector('.vWorld[data-ready=true]')
 await p.waitForTimeout(150)
 await p.screenshot({path:'qa/'+k+'-unit.png'})
 const options=f.locator('.casePanel .caseOptions button')
 assert(await options.count()>=2)
 await options.first().click()
 await f.waitForFunction(()=>[p.r0,p.r1,p.r2].some(Boolean))
 await f.click('[data-ui=extra-0]')
 await p.waitForTimeout(500)
 await f.click('[data-ui=activity]')
 await f.waitForSelector('.uActivity[open] .unitPage')
 assert(await f.evaluate(()=>[p.r0,p.r1,p.r2].some(Boolean)))
 await f.selectOption('#preset','2')
 await f.click('.uActivity [data-hit=option0]')
 await f.waitForSelector('.uActivity .stBoard')
 await p.screenshot({path:'qa/'+k+'-practice.png'})
 await f.click('.activityHead [data-ui=collapse]')
 assert(!await f.isVisible('.uActivity'))
 console.log('OK',k,'plate, model, pair, switches')
}
assert.deepEqual(errors,[])
}finally{await b.close()}})()

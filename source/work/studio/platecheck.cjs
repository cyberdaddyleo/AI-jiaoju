const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

for(const [k,id]of [['bio','cellMap'],['geo','rainSlope']]){
 await p.evaluate(([k,id])=>campus.enter(k,id),[k,id])
 const f=p.frame({name:k});await f.locator('.vActions [data-ui=plate]').click()
 await f.locator('.plateArt img').evaluate(img=>img.decode())
 await p.waitForTimeout(400);for(let j=0;j<5;j++){console.log(k,j);await f.click('[data-pin="'+j+'"]');assert((await f.innerText('.plateText')).length>12)}
 await f.click('#plateHints')
 await p.screenshot({path:'qa/'+k+'-plate.png'})
 await f.click('#endPlate')
 await f.evaluate(()=>go(library().find(x=>x.unit).id));await f.waitForSelector('.vWorld[data-ready=true]')
 await p.waitForTimeout(150)
 await p.screenshot({path:'qa/'+k+'-unit.png'})
 const b0=await f.locator('.vFrame canvas').boundingBox()
 await p.mouse.click(b0.x+b0.width*.48,b0.y+.57*b0.height)
 await p.waitForTimeout(110)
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
 console.log('OK',k,'plate, book, pair, switches')
}
}finally{await b.close()}})()

const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

let err=[]
p.on('pageerror',e=>err.push(e.message))
p.on('request',r=>{if(/^http/.test(r.url()))err.push('network '+r.url())})
const snap=async n=>{await p.waitForTimeout(160);await p.screenshot({path:'qa/'+(process.env.P||'f-')+n+'.png'})}
const ready=async k=>{await p.waitForFunction(k=>campus.active===k&&!document.querySelector('iframe[name='+k+']')?.hidden&&document.querySelector('iframe[name='+k+']')?.contentWindow?.StudyRoom?.active()?.ready,k);return p.frame({name:k})}
let f,stage='home'
const ui=a=>f.locator('[data-ui="'+a+'"]:visible').first().click(),act=a=>f.locator('[data-act="'+a+'"]:visible').first().click(),qx=a=>f.locator('[data-qx="'+a+'"]:visible').first().click()
try{
await snap('home');await p.click('.fav[data-set="bio"]');await p.reload();f=await ready('bio')
assert.equal(await p.evaluate(()=>campus.userDefault()),'bio')
await snap('bio')
stage='rotation'
let c=f.locator('.vFrame canvas'),rect=await c.boundingBox(),init=await f.evaluate(()=>StudyRoom.active().info().azimuth)
await p.mouse.move(rect.x+rect.width*.4,rect.y+rect.height*.4);await p.mouse.down();await p.mouse.move(rect.x+rect.width*.7,rect.y+rect.height*.45,{steps:8});await p.mouse.up()
assert(Math.abs((await f.evaluate(()=>StudyRoom.active().info().azimuth))-init)>.15)
await ui('in');assert(await f.evaluate(()=>StudyRoom.active().info().zoom>1))
await ui('restore');assert(await f.evaluate(()=>StudyRoom.active().info().zoom===1))
await ui('focus');assert(!await f.isVisible('.uDock'))
await p.keyboard.press('Escape');await ui('extra-1');await snap('animal')
assert.equal(await f.locator('.uModes,[data-ui=normal],[data-ui=model3]').count(),0)
assert(await f.isVisible('[data-ui=spin]'))
assert.equal(await f.isVisible('.rail'),p.viewportSize().width>=960)
stage='quiz';await ui('tool2');await snap('quiz')
await f.click('[data-st=choose0]');await f.click('[data-st=next]');await f.click('[data-st=choose1]');await f.click('[data-st=submit]')
assert(await f.isVisible('.qxWhy'))
await qx('create');assert(await f.isDisabled('[data-qx=generate]'));await qx('setup');assert.equal(await f.inputValue('#qxKey'),'');await qx('close');await ui('collapse')
stage='records';await ui('data');await snap('data')
await act('record');assert(await f.evaluate(()=>records.length===1))
await snap('records');await ui('collapse')
stage='switch';await ui('subjects');await snap('switch');await ui('enter-phy');f=await ready('phy')
await ui('subjects');await ui('star');await p.reload();f=await ready('phy')
assert.equal(await p.evaluate(()=>campus.userDefault()),'phy')
stage='lever';if(await f.isVisible('.uKnob'))await ui('fold')
await act('plus');await ui('extra-0').catch(()=>{});await snap('phy')
if(await f.evaluate(()=>innerWidth<960)&&await f.isVisible('.controlName'))await f.click('.controlName')
assert(!await f.isVisible('[data-ui=spin]'))
assert.equal(await f.locator('.uModes,[data-ui=normal],[data-ui=model3]').count(),0)
assert(!await f.isVisible('#paper'))
const fixed=await f.evaluate(()=>StudyRoom.active().info().azimuth)
rect=await f.locator('.vFrame canvas').boundingBox()
await p.mouse.move(rect.x+rect.width*.6,rect.y+rect.height*.24);await p.mouse.down();await p.mouse.move(rect.x+rect.width*.71,rect.y+rect.height*.46,{steps:6});await p.mouse.up()
await f.locator('.vFrame canvas').press('ArrowRight')
assert.equal(await f.evaluate(()=>StudyRoom.active().info().azimuth),fixed)
await ui('focus');assert(!await f.isVisible('.rail'));await p.keyboard.press('Escape')
assert.equal(await f.isVisible('.rail'),p.viewportSize().width>=960)
stage='library';if(p.viewportSize().width<960)await ui('library');await snap('library')
await f.fill('#search','光的反射定律');await f.locator('[data-act="model"][data-val="reflection"]').click()
await ready('phy');await snap('mirror')
stage='reason';await f.evaluate(()=>go(library().find(x=>x.reason).id));await ready('phy');await snap('card')
await ui('extra-0');await p.waitForTimeout(510);await snap('answer')
await ui('activity');await f.click('[data-reason=pick0]');await f.click('[data-reason=show]');await snap('discuss');await f.click('.activityHead [data-ui=collapse]')
await ui('tool2');await f.waitForSelector('[data-st=choose0]:visible');await snap('reasonquiz')
await ui('tool2')
stage='present';await act('present');await f.waitForSelector('.player');await snap('present');await act('leave')
stage='home';await f.waitForSelector('.uBrand');await f.click('.uBrand');await p.waitForSelector('#hall:visible');await p.click('#pref');await p.click('#choices [data-set=""]')
await p.reload();assert(await p.isVisible('#cards'))
stage='AI';await p.click('[data-go=zh]');f=await ready('zh');await act('aiCreate');await f.waitForSelector('.aiStudio[open]');await p.keyboard.press('Escape')
stage='decks';await act('mine');await snap('mine');await ui('library');await f.waitForSelector('#search:visible')
assert.deepEqual(err,[])
console.log('pass all navigation, default storage, buttons, fixed physics and orbit biology, discussion, quiz, presenter, data, AI, deck')
}catch(e){console.log('FAIL',stage,e.stack.slice(0,630));await snap('failed');process.exitCode=1}
}finally{await b.close()}})()


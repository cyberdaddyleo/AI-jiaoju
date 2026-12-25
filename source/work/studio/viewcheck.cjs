const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

p.on('pageerror',e=>errors.push(e.message))
const open=async(k,id)=>{
 await p.evaluate(([k,id])=>campus.enter(k,id),[k,id])
 const f=p.frame({name:k});await f.waitForSelector('.vWorld[data-ready=true] canvas');await p.waitForTimeout(150);return f
}
const f=await open('phy','lever')
async function drag(x,y,dx,dy=0){
 await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+dx,y+dy,{steps:7});await p.mouse.up();await p.waitForTimeout(145)
}
let read=()=>f.evaluate(()=>({...p,...StudyRoom.active().info()}))
let initial=await read()
let r=await f.locator('.vFrame canvas').boundingBox(),s=r.width*.00868
let hook=(n,x=0)=>r.x+r.width*.5+n*s+x
let y=r.y+r.height*.5-1.15*s
await drag(hook(-30),y,-9*s)
let vals=await read()
console.log('left change',initial.a,vals.a);assert.equal(vals.a,39)
assert.equal(await f.inputValue('[data-param=a]'),'39')
await drag(hook(20),y-1.5*s,-2*s)
vals=await read()
console.log('right change',initial.b,vals.b);assert.equal(vals.b,18)
assert.equal(await f.inputValue('[data-param=b]'),'18')
assert.equal(vals.azimuth,initial.azimuth);assert.equal(vals.polar,initial.polar)
await p.mouse.move(1,1);await p.screenshot({path:'qa/balance-test.png'})
await f.click('[data-ui=extra-0]')
vals=await read();assert.equal(vals.l*vals.a,vals.r*vals.b)
await f.click('[data-ui=reset]');assert.equal((await read()).a,initial.a)
await f.click('.atlasSection:visible');await f.click('[data-act=category][data-val=光学]')
await f.click('[data-act=model][data-val=reflection]');await f.waitForSelector('.vWorld[data-ready=true]')
assert.equal(await f.locator('.vTools [data-ui=spin]').count(),0)
await f.click('[data-ui=fold]');assert(!await f.isVisible('.controls'));await f.click('.uKnob')
assert(await f.isVisible('.controls'))
for(const [k,id,orbit] of [['geo','globe',true],['geo','age',false],['chem','molecule',true],['bio','cellMap',true],['math','quadratic',false]]){
 const frame=await open(k,id)
 const before=await frame.evaluate(()=>StudyRoom.active().info())
 let box=await frame.locator('.vFrame canvas').boundingBox()
 await drag(box.x+box.width*.35,box.y+box.height*.43,62)
 if(id==='molecule'){
  assert(await frame.evaluate(()=>p.y!==0))
  assert.equal(await frame.evaluate(()=>StudyRoom.active().info().azimuth),before.azimuth)
  await drag(box.x+box.width*.07,box.y+box.height*.14,62)
  console.log('chemical molecule: object drag changes its angle, empty space orbits')
 }
 const after=await frame.evaluate(()=>StudyRoom.active().info())
 assert.equal(Math.abs(after.azimuth-before.azimuth)>.02,orbit)
 if(orbit){
  await frame.click('[data-ui=spin]');await p.waitForTimeout(250)
  assert(await frame.evaluate(x=>Math.abs(StudyRoom.active().info().azimuth-x)>.002,after.azimuth))
  await frame.click('[data-ui=restore]');assert.equal(await frame.getAttribute('[data-ui=spin]','aria-pressed'),'false')
 }
 if(k==='math'){
  await frame.click('.mathExpression:visible')
  assert((await frame.innerText('.vInfo')).length>12)
  await frame.click('[data-ui=note]')
 }
 console.log(k,id,orbit?'orbit':'fixed','OK')
}
assert.deepEqual(errors,[])
console.log('passed')
}finally{await b.close()}})()


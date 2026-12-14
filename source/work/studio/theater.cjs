const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

await p.click('[data-go=phy]');await p.waitForSelector('iframe[name=phy]');let f=p.frame({name:'phy'})
await f.locator('.vFrame canvas').waitFor()
console.log('fullscreen',await f.evaluate(()=>document.fullscreenEnabled))
await f.click('[data-act=present]')
await f.waitForFunction(()=>!!document.fullscreenElement)
console.log('entered',await p.evaluate(()=>document.fullscreenElement?.name))
await f.click('[data-act=leave]')
await p.waitForFunction(()=>!document.fullscreenElement)
console.log('left')
}finally{await b.close()}})()

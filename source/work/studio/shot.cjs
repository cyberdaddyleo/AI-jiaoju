const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))
await p.waitForTimeout(300);let prefix=process.env.P||''
const snap=async n=>{await p.waitForTimeout(230);await p.screenshot({path:'qa/'+prefix+n+'.png'})}
await snap('home')
for(let k of process.argv.slice(2)){
 await p.evaluate(k=>window.campus.enter(k),k)
 let f=p.frames().find(f=>{return f!==p&&f.name()===k})||p.frames().at(-1)
 await f.waitForSelector('.vWorld[data-ready=true]',{state:'attached'}).catch(()=>{})
 console.log(k,await f.evaluate(()=>[document.title,document.documentElement.dataset.course,typeof m!=='undefined'?m?.id:'-',document.querySelector('.vWorld')?.dataset.ready,window.StudyRoom?.active()?.info?.(),document.documentElement.scrollWidth]))
 await snap(k)
}
}finally{await b.close()}})()

const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:1440,height:900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

p.on('pageerror',e=>errors.push(e.message))
const open=async(k,id)=>{
 await p.evaluate(([k,id])=>campus.enter(k,id),[k,id])
 const f=p.frame({name:k});await f.waitForSelector('.vWorld[data-ready=true] canvas');await p.waitForTimeout(80);return f
}
const scenarios=JSON.parse(fs.readFileSync('gestures.json','utf8'))
// Probing a visible structure should display its explanation without
// advancing an experimental variable. Other gestures still drive the model.
const observe={
 bio:{stoma:'气孔',flowerFruit:'子房',breath:'肺',retinalFocus:'视网膜',scopeArea:'目镜',ventilation:'细支气管',mitosis:'赤道板',strandRatio:'双链骨架'},
 chem:{electron:'电子 · 第 2 层',nuclide:'质子',ion:'电子 · 第 2 层',carbonRail:'碳原子 · 第 1 个'}
}
const checked=[]
for(const k of (process.argv.length>2?process.argv.slice(2):Object.keys(scenarios))){
 const f=await open(k)
 const list=scenarios[k],failed=[]
 const inspect=()=>f.evaluate(()=>JSON.stringify(p))
 const visible=await f.evaluate(()=>library().filter(x=>!x.unit&&!x.reason).map(x=>x.id))
 assert.deepEqual(visible.sort(),list.map(x=>x[0]).sort())
 for(const [id,gesture,x,y,x2,y2] of list){
  await f.evaluate(id=>go(id),id)
  await f.waitForFunction(()=>StudyRoom.active()?.ready)
  let before=await f.evaluate(async()=>{await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return JSON.stringify(p)})
  if(k==='chem'&&id==='molecule'){
   await p.mouse.click(x,y)
   assert.equal(await f.locator('.pickNote strong').innerText(),'氧原子')
   assert.equal(await inspect(),before)
  }
  if(gesture==='drag'){
   await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x2,y2);await p.mouse.up()
  }else await p.mouse.click(x,y)
  const after=await inspect()
  const expected=observe[k]?.[id]
  if(expected){
   const note=await f.evaluate(()=>[document.querySelector('.pickNote strong')?.innerText,document.querySelector('.pickNote p')?.innerText?.length,!!document.querySelector('.pickSpot:not([hidden])')])
   if(before!==after||note[0]!==expected||!note[1]||!note[2])failed.push({id,expected,note,before,after})
   else checked.push(k+' '+id)
  }
  else if(before===after)failed.push(id)
  else checked.push(k+' '+id)
 }
 console.log(k,list.length-failed.length,'/',list.length,'verified. Missing:',failed)
 if(failed.length)process.exitCode=1
}
console.log('verified gestures:',checked.length,'page errors:',errors.length)
assert.deepEqual(errors,[])
}finally{await b.close()}})()


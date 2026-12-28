const {chromium}=require('playwright'),{pathToFileURL}=require('node:url'),path=require('node:path'),fs=require('node:fs')
const {STU=process.cwd(),PROOF=STU+'/qa',TEST=STU+'/qa',HTML=STU+'/test.html',TAG='review',MOB,SCALE,W,H}=process.env
const url=pathToFileURL(path.resolve(HTML)).href,items=process.argv.slice(2)
;(async()=>{
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 const errors=[]
 try{
  const p=await b.newPage({offline:true,viewport:{width:+W||(MOB?390:1664),height:+H||(MOB?844:1040)},isMobile:!!MOB,hasTouch:!!MOB,deviceScaleFactor:+SCALE||1})
  p.on('pageerror',e=>errors.push(e.message.slice(0,100)))
  p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('unexpected remote request')})
  await p.goto(url,{waitUntil:'domcontentloaded',timeout:53000})
  const shot=async id=>{await p.waitForTimeout(430);await p.screenshot({path:path.join(PROOF,TAG+'-'+id+'.jpg'),quality:96})}
  await p.waitForSelector('#cards button[data-go=zh]');await shot('hall')
  for(const item of items){
   const [k,id,pin,view]=item.split(':')
   await p.goto(url+'#'+k+'/'+id,{timeout:18000,waitUntil:'commit'})
   await p.waitForFunction(k=>campus.active===k&&document.querySelector('iframe[name='+k+']')?.contentWindow?.StudyRoom,k)
   const f=p.frame({name:k})
   await f.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready&&document.querySelector('.vFrame canvas')?.width>32,id,{timeout:10000})
   await p.waitForTimeout(330)
   if(pin)await f.locator('.vLabel:visible').filter({hasText:pin}).first().click({timeout:4500})
   if(view==='close')await f.locator('[data-ui=inspect]:visible').first().click()
   if(view==='open')await f.locator('[data-ui=extra-0]').first().click()
   await p.mouse.move(2,5)
   await shot(k+'-'+id+(view?'-'+view:''))
   const state=await f.evaluate(()=>[m.id,StudyRoom.active()?.info?.().triangles,document.querySelector('.atlasName')?.textContent])
   console.log(state)
  }
 }finally{console.log('errors',errors.slice(0,10));await b.close();if(errors.length)process.exitCode=1}
})()

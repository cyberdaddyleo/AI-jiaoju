// Run against the offline suite. Real pointer coordinates include SVG
// letterboxing and the iframe offset. Changes must reach the original slider.
const assert=require('node:assert/strict'),{chromium}=require('playwright'),{pathToFileURL}=require('node:url'),path=require('node:path')
const {HTML='test.html',W='1440',H='900'}=process.env
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 const size={width:+W,height:+H},narrow=+W<960
 try{
  const page=await b.newPage({offline:true,hasTouch:narrow,viewport:size}),errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('network')})
  await page.goto(pathToFileURL(path.resolve(HTML)).href)
  let count=0
  for(const k of ['bio','geo','phy','chem','math']){
   await page.evaluate(k=>campus.enter(k),k);const f=page.frame({name:k})
   const ready=()=>f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   await ready()
   const ids=await f.evaluate(()=>library().map(x=>x.id).filter(key=>!!models[key].atlasAxis))
   for(const id of ids){
    await f.evaluate(id=>go(id),id)
    await ready()
    const graph=f.locator('.atlasChart svg')
    const point=async frac=>f.evaluate(frac=>{
     const el=document.querySelector('.atlasChart svg')
     el.scrollIntoView({block:'nearest'})
     const pos=new DOMPoint(36+207*frac,52).matrixTransform(el.getScreenCTM())
     const target=document.elementFromPoint(pos.x,pos.y)
     return [pos.x,pos.y,!!target?.closest('.atlasChart'),target?.className?.toString()?.slice(0,68)]
    },frac)
    const verify=async frac=>{
      const info=await f.evaluate(async()=>{
       await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
       const a=m.params[0],svg=document.querySelector('.atlasChart svg')
       return [p.a,+svg.getAttribute('aria-valuenow'),a.min,a.max,a.step,svg.getAttribute('aria-valuetext'),+document.querySelector('input[type=range][data-param=a]')?.value]
      })
      const [actual,shown,min,max,step,description,control]=info
      const wanted=min+frac*(max-min)
      assert.equal(shown,actual,id+' graph sync')
      if(Number.isFinite(control))assert.equal(control,actual,id+' range sync')
      assert(description&&!description.includes('NaN'),id+' accessible reading')
      assert(Math.abs(actual-wanted)<=step*.51+.012*(max-min)+1e-6,id+' '+actual+' vs '+wanted)
    }
    const a=await point(.16),z=await point(.81)
    assert(a[2]&&z[2],id+' obstructed '+JSON.stringify([a,z]))
    if(narrow)await page.touchscreen.tap(a[0],a[1])
    else{await page.mouse.move(a[0],a[1]);await page.mouse.down()}
    await verify(.16)
    if(narrow)await page.touchscreen.tap(z[0],z[1])
    else{await page.mouse.move(z[0],z[1],{steps:3});await page.mouse.up()}
    await verify(.81)
    await page.keyboard.press('Home');await verify(0)
    await page.keyboard.press('End');await verify(1)
    count++
   }
   console.log(k,ids.length)
  }
  assert.equal(count,48);assert.deepEqual(errors,[])
  console.log(size,count,'charts OK')
 }finally{await b.close()}
})()

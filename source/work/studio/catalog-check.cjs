const {chromium,webkit}=require('playwright'),{pathToFileURL}=require('url'),path=require('path'),fs=require('fs'),assert=require('node:assert/strict')
const {STU=process.cwd(),BOOK=path.resolve(STU,'../../outputs'),PROOF=STU+'/qa',TAG='lib',BROWSER='chromium',FAST=''}=process.env
const file=v=>pathToFileURL(v).href,home=path.join(BOOK,'教具总目录.html'),main='赛博老爸AI教具·七科3D课堂.html',data=JSON.parse(fs.readFileSync(path.join(STU,'qa','catalog.json')))
;(async()=>{
const browser=await(BROWSER==='chromium'?chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']}):webkit.launch({headless:true}))
const err=[]
try{
 const p=await browser.newPage({offline:BROWSER==='chromium',viewport:{width:1440,height:900}})
 p.setDefaultTimeout(12000)
 p.on('pageerror',e=>{err.push(e.message.substring(0,140));console.log('ERROR',e.message.substring(0,140))})
 p.on('request',r=>{if(/^https?:/.test(r.url()))err.push('external')})
 await p.route(/^https?:/i,r=>r.abort())
 const shot=async n=>{await p.waitForTimeout(270);await p.screenshot({path:PROOF+'/'+TAG+'-'+n+'.jpg',quality:92})}
 const rect=async(name)=>{
  const out=await p.evaluate(()=>[document.body.scrollWidth-innerWidth,...[...document.querySelectorAll('#grid a')].filter(x=>x.scrollWidth>x.clientWidth+2).map(a=>a.dataset.id)])
  if(out.length>1||out[0]>0)err.push([name,out.slice(0,4)])
 }
 const verify=async k=>{
  const cards=await p.evaluate(async()=>{
   const links=[...document.querySelectorAll('#grid a')],imgs=links.map(a=>a.querySelector('img'))
   for(const img of imgs)img.loading='eager'
   await Promise.all(imgs.map(e=>e.decode()))
   return links.map(a=>[a.dataset.id,a.innerText.split('\n')[0],a.getAttribute('href')])
  })
  const expected=k?[k]:Object.keys(data)
  for(const key of expected){
   const models=data[key].models
   assert.equal(cards.filter(c=>c[0].startsWith(key+'/')).length,models.length)
   const by=new Map(cards.map(s=>[s[0],s]))
   for(const m of models){
    const c=by.get(key+'/'+m.id)
    assert(c,'missing '+m.id)
    assert.equal(c[2],'./'+(k?'index.html#':main+'#'+key+'/')+m.id)
   }
  }
  console.log('images and jump destinations',k||'combined',cards.length)
 }
 await p.goto(file(home))
 await p.waitForSelector('.piece')
 await shot('hall');await rect('hall')
 if(!FAST)await verify('')
 await p.fill('#q','桃花源记');assert.equal(await p.locator('.piece').first().getAttribute('data-id'),'zh/peach')
 await p.fill('#q','细胞核');await shot('search')
 console.log('细胞核',await p.locator('.piece').count())
 assert(await p.locator('.piece[data-id="bio/cellMap"]').count())
 await p.click('#clear')
 await p.click('[data-subject=math]');await p.click('[data-level=初中]');await p.selectOption('#group','math/立体几何')
 const filter=await p.locator('.piece').count()
 assert.equal(filter,data.math.models.filter(x=>x.level==='初中'&&x.group==='立体几何').length)
 await shot('math')
 await p.click('[data-view=list]');await shot('list')
 await p.click('[data-view=art]');await p.click('#clear')
 await p.fill('#q','zphvgnot-a-real-name')
 assert(await p.isVisible('#empty'))
 await p.click('#reset');await p.setViewportSize({width:390,height:844})
 await shot('phone');await rect('phone')
 await p.click('[data-subject=en]');await p.fill('#q','library');await shot('phone-en')
 await p.setViewportSize({width:360,height:740});await rect('phone-filter')
 await p.setViewportSize({width:1440,height:900})
 await p.click('#clear');await p.click('[data-subject=bio]')
 await p.click('.piece[data-id="bio/heartRooms"]')
 await p.waitForFunction(()=>window.campus?.active==='bio'&&document.querySelector('iframe[name=bio]')?.contentWindow.StudyRoom?.active()?.ready,{timeout:14500})
 const f=p.frame({name:'bio'})
 await f.waitForFunction(()=>m.id==='heartRooms'&&StudyRoom.active().ready)
 await shot('link')
 await p.goBack();await p.waitForSelector('.piece')
 assert.equal(await p.locator('.piece').count(),100)
 if(!FAST)for(const [k,q] of Object.entries(data)){
  await p.goto(file(path.join(BOOK,'分科版',q.subject,'教具目录.html')))
  await verify(k)
  const target=q.models.at(-1).id
  await p.locator('.piece').last().click()
  await p.waitForFunction(id=>window.StudyRoom?.active()?.ready&&m.id===id,target)
  assert(await p.evaluate(()=>StudyRoom.active().info().triangles>0))
  const alt=q.models[2].id
  await p.evaluate(id=>location.hash=id,alt)
  await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready,alt)
  console.log('linked',k,target,alt)
 }
 assert.deepEqual(err,[]);console.log('PASS',BROWSER)
}catch(e){console.log('FAIL',e.stack?.slice(0,1701),err.slice(0,5));process.exitCode=1}finally{await browser.close()}
})()

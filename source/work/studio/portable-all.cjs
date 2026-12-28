/* Exercises isolated v6 pages and multi-page compact HTML offline. */
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),pw=require('playwright'),assert=require('node:assert/strict')
const {STU=process.cwd(),PROOF=STU+'/qa',TEST=STU+'/qa',TAG='portable',GROUP='',ONLY='',MODE='pack',STEP='10'}=process.env
const url=f=>pathToFileURL(path.resolve(f)).href
const dir=path.join(STU,'qa'),catalog=JSON.parse(fs.readFileSync(STU+'/edition/catalog.json','utf8'))
const items=GROUP?GROUP.split(' '):Object.keys(catalog)
;(async()=>{
 const b=await pw.chromium.launch({headless:true,channel:'chrome',args:['--enable-unsafe-swiftshader','--mute-audio']})
 let p,stage='',current='',f,rows=[],started=Date.now()
 const err=[],log=(...v)=>console.log(...v),times=()=>((Date.now()-started)*.001).toFixed(1)
 try{
 const ctx=await b.newContext({offline:true,acceptDownloads:true,viewport:{width:1600,height:824}})
 await ctx.route(/^https?:/i,r=>{err.push(['network',r.request().url().slice(0,86)]);return r.abort()})
 p=await ctx.newPage()
 const a=await ctx.newPage()
 for(const page of [p,a]){
  page.on('pageerror',e=>{err.push([stage,current,e.message.slice(0,180)]);log('PAGEERROR',stage,current,e.stack?.slice(0,286))})
  page.on('console',m=>{if(m.type()==='error'){err.push([stage,current,m.text().slice(0,160)]);log('ERR',stage,current,m.text().slice(0,161))}})
  page.setDefaultTimeout(5300)
 }
 const read=async(f,id)=>{
  await f.waitForFunction(id=>window.StudyRoom?.active()?.ready&&m?.id===id,id)
  const state=await f.evaluate(()=>[m.id,view,StudyRoom.active()?.info()?.triangles,document.documentElement.scrollWidth-innerWidth,document.body.innerText.length,document.querySelectorAll('.vFrame canvas').length])
  assert.equal(state[0],id)
  assert.equal(state[1],'play')
  assert(state[2]>0&&state[5]>0,JSON.stringify(state))
  assert(state[3]<3&&state[4]>3,JSON.stringify(state))
  return state
 }
 const record=()=>fs.writeFileSync(path.join(TEST,TAG+'-result.json'),JSON.stringify({rows,err}))
 for(const k of items){
  stage=k
  await p.goto(url(dir+'/'+k+'.html'),{timeout:36000})
  const ids=catalog[k].models.map(o=>o.id).filter(n=>!ONLY||ONLY.split(' ').includes(n))
  if(MODE==='pack'){
   for(const id of ids){
    current=id
    try{
     const size=await p.evaluate(async id=>{
      const pack=await asPack({title:'课堂 '+id,scenes:[defaultScene(id)]})
      const el=document.createElement('iframe')
      el.id='transfer';el.setAttribute('sandbox','allow-scripts');el.setAttribute('referrerpolicy','no-referrer')
      el.style.cssText='position:fixed;top:0;left:0;background:white;z-index:99999;width:1600px;height:824px;border:0'
      el.srcdoc=pack.cw.scenes[0].p.html
      document.body.append(el)
      return JSON.stringify(pack).length
     },id)
     await p.frameLocator('#transfer').locator('.vFrame canvas:visible').first().waitFor()
     f=await (await p.locator('#transfer').elementHandle()).contentFrame()
     const state=await read(f,id)
     rows.push([k,id,size,state[2],state[4]])
    }catch(e){log('FAIL',k,id,e.message.slice(0,201));err.push([k,id,e.message.slice(0,157)])}
    finally{await p.evaluate(()=>document.getElementById('transfer')?.remove())}
    if(rows.length%25===0){record();log('PROGRESS',k,id,rows.length,times(),err.length)}
   }
  }else{
   for(let n=0;n<ids.length;n+=+STEP){
    const group=ids.slice(n,n+Number(STEP))
    const file=path.join(TEST,TAG+'-lite-test.html')
    const html=await p.evaluate(ids=>standalone({title:'轻量课堂',scenes:ids.map(id=>defaultScene(id))},false,true),group)
    fs.writeFileSync(file,html)
    await a.goto(url(file),{timeout:30000})
    for(const [index,id]of group.entries()){
     current=id
     try{
      if(index>0)await a.locator('button[data-act=next]:visible').first().click()
      const state=await read(a,id)
      rows.push([k,id,html.length,state[2],state[4]])
     }catch(e){log('FAIL',k,id,e.message.slice(0,201));err.push([k,id,e.message.slice(0,157)])}
    }
    fs.unlinkSync(file)
   }
  }
  record()
  const here=rows.filter(v=>v[0]===k)
  log(k,here.length,'max',Math.max(...here.map(v=>v[2])),'elapsed',times(),'issues',err.length)
 }
 const big=MODE==='pack'?rows.filter(v=>v[2]>4800000).map(row=>row.slice(0,3)):[]
 log('FINISH',rows.length,times(),'errors',err.length,...(MODE==='pack'?['packs over 4.8M chars',big.length,JSON.stringify(big.slice(0,7))]:['mode','light HTML']))
 assert.equal(err.length,0)
 if(!ONLY&&!GROUP)assert.equal(rows.length,550)
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

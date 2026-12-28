const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),pw=require('playwright')
const {STU=process.cwd(),PROOF=STU+'/qa',MOB,TEST=STU+'/qa',HTML,BROWSER='chromium',TAG='all',GROUP='',SAMPLES='',NOGL='',W,H,PICK=''}=process.env
const file=HTML||STU+'/test.html',viewport={width:W?+W:MOB?390:1440,height:H?+H:MOB?844:900}
;(async()=>{
 const b=await pw[BROWSER].launch({headless:true,...(BROWSER==='chromium'?{channel:'chrome',args:[NOGL?'--disable-webgl':'--enable-unsafe-swiftshader','--mute-audio']}: {})})
 const err=[],all=[],warnings=[],meta={},net=[],start=Date.now();let k='',id=''
 const report=()=>fs.writeFileSync(path.join(TEST,TAG+'-coverage.json'),JSON.stringify({err,all,warnings,meta,net,viewport},null,1))
 try{
 const ctx=await b.newContext({viewport,offline:BROWSER==='chromium',isMobile:!!MOB,hasTouch:!!MOB})
 const pg=await ctx.newPage()
 await pg.route(/^https?:/i,r=>{net.push([k,id,r.request().url().slice(0,113)]);return r.abort()})
 const addErr=msg=>{err.push([k,id,msg]);if(err.length<16)console.log('ERROR',k,id,msg.slice(0,285))}
 pg.on('pageerror',e=>addErr(String(e.stack||e.message).slice(0,493)))
 pg.on('console',m=>{if(m.type()==='error'&&!(NOGL&&/webgl|context/i.test(m.text())))addErr(m.text().slice(0,231))})
 pg.setDefaultTimeout(24800)
 await pg.goto(pathToFileURL(file).href,{waitUntil:'domcontentloaded',timeout:61000})
 for(k of (GROUP?GROUP.trim().split(' '):['zh','en','math','phy','chem','geo','bio'])){
  id='start'
  await pg.locator('#cards button[data-go='+k+']').click()
  await pg.waitForFunction(k=>{const win=document.querySelector('iframe[name='+k+']')?.contentWindow;return window.campus.active===k&&win?.StudyRoom&&win?.document.querySelector('#modelList .chosen')},k,{timeout:20813})
  const f=pg.frame({name:k})
  meta[k]=await f.evaluate(()=>{
   const a=library(),issues=[],first=m.id
   const ids=a.map(z=>z.id), sels=[...document.querySelectorAll('#modelList [data-act=model]')], rows=sels.map(e=>e.dataset.val)
   const names=a.map(z=>z.name), pictures=new Set()
   const thumbs=JSON.parse(document.querySelector('#thumbAtlas').textContent)
   for(const [i,item] of a.entries()){
    const id=item.id
    const chk=(v,r)=>{if(!v)issues.push([id,r])}
    chk(!item.reason&&!item.unit&&!item.tour,'worksheet')
    chk(rows.includes(id)&&rows.indexOf(id)===rows.lastIndexOf(id),'shelf')
    chk(ids.indexOf(id)===i&&names.indexOf(item.name)===i,'duplicate name or id')
    chk(domains.includes(item.group)&&families[item.group].split(' ').includes(id),'group')
    chk(item.name&&item.level&&item.group,'identity')
    chk(!pictures.has(thumbs[id])&&/data:image/.test(thumbs[id]),'thumbnail')
    pictures.add(thumbs[id])
    chk(item.question&&item.steps?.length>=2,'guidance')
    chk(item.quiz?.[1]?.length>=2&&item.quiz[1][item.quiz[2]]&&item.quiz[3],'quiz')
    for(const [title,params] of item.presets||[])for(const [n,v] of Object.entries(params)){
     const q=item.params.find(e=>e.key===n)
     if(!q){issues.push([id,'missing param',n]);continue}
     if(q.min>v+.0001||q.max<v-.0001||(q.values&&v>=q.values.length))issues.push([id,title,n,v,q.min,q.max])
    }
   }
   if(ids.length!==rows.length||rows.length!==order.length||new Set(rows).size!==ids.length)issues.push(['all','count',ids.length,rows.length,order.length])
   return {first,ids,issues}
  })
  console.log(k,'catalog',meta[k].ids.length,'issues',meta[k].issues.length,JSON.stringify(meta[k].issues.slice(0,4)))
  const list=PICK?meta[k].ids.filter(n=>PICK.split(' ').includes(n)):SAMPLES?[...new Set([...meta[k].ids.slice(0,+SAMPLES),meta[k].ids.at(-1)])]:meta[k].ids
  for(id of list){
   const item=await f.evaluate(async ([id,fallback])=>{
    const now=performance.now(),$=s=>document.querySelector(s)
    const delay=n=>new Promise(r=>setTimeout(r,n)),frame=()=>new Promise(r=>requestAnimationFrame(r))
    try{
     if(m.id!==id)go(id)
     const on=()=>m.id===id&&(StudyRoom.active()?.ready||fallback&&($('main.legacy')||$('.vWorld[data-ready=true]')))
     while(!on()&&performance.now()-now<6100)await delay(20)
     if(!on())return {error:'not ready '+m.id+' '+$('main')?.className+' '+$('.vWorld')?.dataset.lesson}
     await frame();await frame()
     const box=$('.vFrame'),state=StudyRoom.active()?.info?.(),areas={},labels=[],seen=[]
     const result={ms:Math.round(performance.now()-now),id:m.id,name:m.name,triangles:state?.triangles||0,kind:$('.vWorld')?.dataset.kind,dyn:StudyRoom.active()?.dynamic,count:0,over:[],issues:[],areas}
     const vfail=s=>result.issues.push(s)
     if(m.id!==id)vfail('wrong model')
     if(!fallback){
      if(result.triangles<=0||result.kind!=='model'||!box?.querySelector('canvas')||box.offsetHeight<85||box.offsetWidth<140)vfail('geometry')
      if($('.vWorld')?.dataset.lesson!==id)vfail('stale')
     }
     if(document.documentElement.scrollWidth>innerWidth+1)vfail('body overflow')
     if($('.rail #modelList .chosen')?.dataset?.val!==id)vfail('choice')
     if(!fallback&&$('main.legacy'))vfail('fallback')
     const info=$('.atlasName')
     if(info?.clientHeight)result.focus=info.textContent
     for(const p of document.querySelectorAll('.vLabel:not([hidden])')){
      if(!p.offsetWidth||!p.offsetHeight||getComputedStyle(p).visibility==='hidden')continue
      const a=p.getBoundingClientRect(),n=p.textContent.slice(0,30)
      labels.push(n)
      for(const [b,m] of seen){
       const w=Math.min(a.right,b.right)-Math.max(a.left,b.left)
       const h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)
       if(w>3&&h>3&&w*h>60)result.over.push([n,m,Math.round(w),Math.round(h)])
      }
      if(a.left<-1||a.top<-1||a.right>innerWidth+1||a.bottom>innerHeight+1)result.over.push([n,'out'])
      seen.push([a,n])
     }
     result.count=labels.length
     for(const sel of ['.atlasSide','.atlasDescription','.uHead h1','.ivMeter','.atlasName','.vActions','.uDock','.atlasRow','.vFrame','.vPlayer']){
      const e=$(sel)
      if(e&&e.clientWidth){
       const {top,right,bottom}=e.getBoundingClientRect()
       const w=e.scrollWidth-e.clientWidth,h=e.scrollHeight-e.clientHeight
       if(w>1||h>1||bottom>innerHeight+1||right>innerWidth+1||top< -2)
        areas[sel]=[w,h,Math.round(top),Math.round(bottom-innerHeight)]
      }
     }
     return result
    }catch(e){return {error:String(e.stack||e).slice(0,350)}}
   },[id,NOGL])
   all.push({k,id,...item})
   if(item.error||item.issues.length)addErr(item.error||item.issues.join(' '))
   if(item.over?.length||Object.keys(item.areas||{}).length)warnings.push({k,id,over:item.over,areas:item.areas})
   if(item.error||all.length%100===0)report()
   if(item.error&&err.length>5)throw Error(item.error)
  }
  report()
  console.log(k,all.length,'elapsed',Math.round((Date.now()-start)/1000),'s','errors',err.length,'warnings',warnings.length)
  await f.locator('[data-ui=hall]').first().click({timeout:10350})
  await pg.waitForSelector('#hall:visible')
 }
 }catch(e){console.log('FAIL',k,id,String(e).slice(0,1531));process.exitCode=1}finally{await b.close();report();console.log('DONE',all.length,'ERR',err.length,'NET',net.length,'TIME',Math.round((Date.now()-start)/1000))}
})()


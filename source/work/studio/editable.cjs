/** Exercise every preset through the teacher's editable lesson export and import. */
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url'),{chromium}=require('playwright')
const {STU=process.cwd(),FROM='',GROUP='zh math en phy chem bio geo'}=process.env
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 const ctx=await b.newContext({acceptDownloads:true,offline:true,viewport:{width:1440,height:900}})
 const err=[],names={zh:'语文',math:'数学',en:'英语',geo:'地理',bio:'生物',chem:'化学',phy:'物理'}
 let total=0,count=0
 try{
  await ctx.route(/^https?:/i,r=>{err.push('network');return r.abort()})
  for(const k of GROUP.split(' ')){
   const p=await ctx.newPage()
   p.on('pageerror',e=>err.push([k,e.message.slice(0,175)]))
   p.on('console',e=>{if(e.type()==='error')err.push([k,e.text().slice(0,144)])})
   const filename=FROM?path.join(FROM,'分科版',names[k],'index.html'):path.join(STU,'qa',k+'.html')
   p.setDefaultTimeout(18200)
   await p.goto(pathToFileURL(filename).href)
   await p.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   const previous=await p.evaluate(()=>{
    const scenes=order.flatMap(id=>models[id].presets.map((a,i)=>defaultScene(id,i)))
    const errors=[]
    for(const scene of scenes){
     const model=models[scene.id]
     for(const [k,x] of Object.entries(model.presets[0][1])){
      const q=model.params.find(q=>q.key===k),v=scene.params[k]??x
      if(!Number.isFinite(v)||(q?.options?!q.options.some(([a])=>a===v):q?(v<q.min||v>q.max||Math.abs((v-q.min)/q.step-Math.round((v-q.min)/q.step))>.0001):![0,1].includes(v)))errors.push([scene.id,k,v,q?.min,q?.max,q?.step])
     }
     if(model.quiz[1].length!==3||new Set(model.quiz[1]).size!==3||!model.quiz[1][model.quiz[2]])errors.push([scene.id,'choices'])
    }
    scenes[0].show=false
    scenes[0].title='第一节课 · 课前预测'
    scenes[0].ask='先遮住文字，猜一猜会出现什么变化？'
    scenes[0].steps=['先预测','再演示']
    scenes[0].conclusion='说明你的依据。'
    scenes[0].quiz=['哪一步在先？',['预测','演示','记录'],0,'先保留自己的猜想。']
    editDeck({title:'课堂备课 · 预设检查',scenes},0,false)
    return {entries:order.length,count:scenes.length,errors}
   })
   const waiting=p.waitForEvent('download')
   await p.evaluate(()=>doExport('json'))
   const d=await waiting
   const text=fs.readFileSync(await d.path(),'utf8'),original=JSON.parse(text)
   assert(original.app===(k==='phy'?'physics-lab':'laoba-'+k))
   assert.equal(original.scenes.length,previous.count)
   assert(d.suggestedFilename().endsWith(names[k]+'备课.json'))
   await p.reload()
   await p.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   const summary=await p.evaluate(async text=>{
    const raw=JSON.parse(text)
    const file=new File([text],'备课.json',{type:'application/json'})
    await importFile(file)
    if(!draft||draft.title!==raw.title||draft.scenes.length!==raw.scenes.length||!dialog.open)return ['import rejected',document.querySelector('#toast')?.textContent||'']
    const missing=[]
    for(const [i,s]of raw.scenes.entries()){
     const a=draft.scenes[i]
     for(const prop of ['id','params','ask','show','title','steps','quiz','conclusion']){
      if(prop==='params'){
       for(const [key,x] of Object.entries(s.params))if(a.params[key]!==x)missing.push([s.id,key,x,a.params[key]])
      }else if(JSON.stringify(s[prop])!==JSON.stringify(a[prop]))missing.push([s.id,prop])
     }
    }
    return missing
   },text)
   console.log(k,previous.entries,'lessons',previous.count,'presets',previous.errors.length,'constraints',summary.length,'differences')
   if(previous.errors.length||summary.length)err.push([k,previous.errors.slice(0,7),summary.slice(0,7)])
   total+=previous.count;count+=previous.entries
   await p.close()
  }
  console.log('TOTAL',count,total,'errors',err.length,JSON.stringify(err).slice(0,1420))
  assert.equal(err.length,0)
  if(GROUP.split(' ').length===7)assert.equal(count,550)
 }finally{await b.close()}
})().catch(e=>{console.error(String(e.stack).slice(0,426));process.exitCode=1})

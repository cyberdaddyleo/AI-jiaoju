/** Read the shipping registry itself. Do not infer lessons from the names of mesh files. */
const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict')
;(async()=>{
 const all={},errors=[]
 const browser=await chromium.launch({headless:true,channel:process.env.PW_CHANNEL||'chrome',args:['--mute-audio','--disable-webgl']})
 try{
  for(const k of ['zh','math','en','phy','chem','bio','geo']){
   const page=await browser.newPage({offline:true,viewport:{width:1440,height:900}})
   page.on('pageerror',e=>errors.push(k+' '+e.message.substring(0,180)))
   page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(k+' unexpected HTTP request')})
   await page.goto(pathToFileURL(path.join(__dirname,'qa',k+'.html')).href)
   const result=await page.evaluate(()=>{
    const entries=library()
    const byId=new Map(entries.map(t=>[t.id,t]))
    const cards=[...document.querySelectorAll('#modelList [data-act=model]')]
    const keys=cards.map(x=>x.dataset.val)
    if(keys.length!==entries.length||new Set(keys).size!==entries.length||kindList.length>1)throw Error('目录条目不一致')
    const subject=AI_SUB
    const models=keys.map(id=>{
     const z=byId.get(id)
     if(z.reason||z.unit||z.tour||id==='customAI')throw Error(id+' 非教具')
     const names=z.gallery?.parts.map(p=>p.title)||[]
     const terms=[z.tags,z.author,z.dialog?.en,z.readingSet?.title,z.readingSet?.by,z.src,z.gallery?.variants?.map(q=>q.name),z.gallery?.variants?.map(q=>q.formula),names,z.presets.map(p=>p[0]),z.params.filter(p=>!p.hidden).map(q=>[q.label,...(q.options||[]).map(o=>o[1])]),z.question]
     if(z.dialog||z.readingSet)terms.push((z.artRows||[]).map(a=>a[0]?.replaceAll('|','')))
     const tracks=z.dialog?.voice||z.readingSet?.voice||[]
     if(z.dialog&&tracks.length!==6||z.readingSet&&!tracks.length)throw Error(id+' 缺少录音')
     return {id,name:z.name,level:z.level,group:z.group,terms:terms.flat(Infinity).filter(t=>typeof t==='string'&&t).join(' '),count:names.length,first:names[0],sound:tracks.length,dialog:!!z.dialog,tag:z.dialog?.en||z.readingSet?.by||'',kind:z.kind}
    })
    return {subject,groups:domains,models}
   })
   all[k]=result
   assert(result.models.every(row=>row.id&&row.level&&row.name&&result.groups.includes(row.group)))
   console.log(k,result.models.length,'tracks',result.models.reduce((n,x)=>n+x.sound,0))
   await page.close()
  }
  assert.deepEqual(errors,[])
  fs.writeFileSync(path.join(__dirname,'qa','catalog.json'),JSON.stringify(all,null,1))
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1})

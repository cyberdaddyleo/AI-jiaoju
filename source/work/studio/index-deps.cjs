/** Measure lesson dependencies with a fresh loader identity per lesson.
 * The production cache stays enabled. Saved decks only embed the assets they use.
 * Run after make.py --single, then repeat the build to use the updated map.
 */
const fs=require('node:fs'),path=require('node:path'),url=require('node:url'),run=require('node:child_process').execFileSync
const {chromium}=require('playwright'),assert=require('node:assert/strict')
process.chdir(__dirname)
const text=f=>fs.readFileSync(f,'utf8')
const files='edition/library-map.json'
const entries=fs.existsSync(files)?JSON.parse(text(files)):{}
async function measure(k,browser){
 const family={math:'human',zh:'human',en:'human',geo:'life',bio:'life',phy:'physical',chem:'physical'}[k]
 const src=text('src/engine.js').replaceAll('__GROUP__',family).replaceAll("from './","from '../src/")
  .replace('load:asset,','load:file=>{(window._used[mod.id]??=[]).push(file);return asset(file)},')
 if(!src.includes('window._used'))throw Error('Check the loader hook.')
 fs.writeFileSync('qa/measured.engine.js',src)
 fs.writeFileSync('qa/measured.source.js',"window._used=Object.create(null)\n"+text('src/studio.js').replaceAll("from './","from '../src/").replace('../src/engine.js','./measured.engine.js'))
 const js=run(process.env.ESBUILD||'./node_modules/.bin/esbuild',['qa/measured.source.js','--bundle','--format=iife','--target=es2020','--minify','--log-level=error'],{maxBuffer:6000000}).toString()
 const html=text('qa/'+k+'.html').replace(/<script data-studio id="stage3">[\s\S]*?<\/script>/,()=>'<script data-studio id="stage3">'+js+'</script>')
 fs.writeFileSync('qa/measured.html',html)
 const p=await browser.newPage({offline:true,viewport:{width:960,height:700},reducedMotion:'reduce'})
 p.setDefaultTimeout(20000)
 p.on('pageerror',e=>console.log('PAGE',String(e).slice(0,221)))
 await p.goto(url.pathToFileURL(path.resolve('qa/measured.html')).href)
 const ids=await p.evaluate(()=>library().map(o=>o.id))
 for(const id of ids){
  await p.evaluate(id=>{if(m.id!==id)go(id)},id)
  await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready,id)
 }
 const record=await p.evaluate(()=>({used:window._used,all:Object.keys(JSON.parse(document.getElementById('library3').textContent))}))
 const out=Object.fromEntries(ids.map(id=>[id,[...new Set(record.used[id]||[])].sort()]))
 const used=new Set(Object.values(out).flat())
 const missing=record.all.filter(a=>!used.has(a))
 assert([...used].every(file=>record.all.includes(file)))
 console.log('CHECK',k,ids.length,'identified',used.size,'assets, no mesh',ids.filter(id=>!out[id].length).join(' '),'other',missing.join(' '))
 for(const id of ids)if(out[id].length>15)throw Error('Unusual dependency list for '+id)
 await p.close()
 entries[k]=out
 fs.writeFileSync('qa/collected.json',JSON.stringify(entries,null,1))
}
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{
  for(const k of ['zh','en','math','phy','chem','bio','geo'])await measure(k,b)
  assert.equal(Object.values(entries).reduce((n,obj)=>n+Object.keys(obj).length,0),550)
  fs.writeFileSync(files,JSON.stringify(entries,null,1))
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})


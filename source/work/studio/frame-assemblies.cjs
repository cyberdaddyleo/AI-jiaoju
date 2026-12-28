/** Capture the TRUE initial pose of the web teaching mechanisms for the optional
 * Blender source archive. No probe hook or duplicate geometry enters a lesson. */
const fs=require('node:fs'),path=require('node:path'),url=require('node:url'),z=require('node:zlib')
const run=require('node:child_process').execFileSync,{chromium}=require('playwright')
process.chdir(__dirname)
const text=f=>fs.readFileSync(f,'utf8'),out=path.resolve(process.env.VIEW_DATA||'qa/poses')
const head=`
 const initialFrames=new Map(named.map(o=>[o,o.geometry.attributes.position.array.slice()]))
`
const capture=`
 globalThis.exportLessonPose=()=>{
  if(m.id!==ctx.id||!latest)throw Error(ctx.id)
  const id='v4_'+(data.asset||m.id),frame={id,objects:{},overlays:[],name:m.name}
  const baseline=new T.Matrix4()
  root.updateMatrixWorld(true)
  const inverse=root.matrixWorld.clone().invert()
  const bin=x=>{
   const a=new Uint8Array(x.buffer,x.byteOffset,x.byteLength)
   let s=''
   for(let j=0;j<a.length;j+=12288)s+=String.fromCharCode(...a.subarray(j,j+12288))
   return btoa(s)
  }
  const valid=o=>{
   for(let t=o;t;t=t.parent){
    if(!t.visible)return false
    if(t===root)return true
   }
   return false
  }
  const round=a=>a.map(x=>Math.round(1e7*x)/1e7)
  function base(o){
    const mat=o.material
    if(!valid(o)||!mat.visible||mat.transparent&&mat.opacity<=.0001)return {hide:true}
    const item={},m4=inverse.clone().multiply(o.matrixWorld)
    if(Math.abs(m4.determinant())<1e-10)return {hide:true}
    if(!m4.equals(baseline))item.matrix=round(m4.elements)
    if(mat.transparent&&mat.opacity<.9999){item.opacity=mat.opacity;if(mat.side===T.FrontSide)item.front=true}
    if(mat.color&&!mat.color.equals(new T.Color(1,1,1)))item.tint=round(mat.color.toArray())
    if(mat.emissive&&mat.emissiveIntensity>.09&&mat.emissive.getHex()>0)item.glow=round(mat.emissive.clone().multiplyScalar(mat.emissiveIntensity).toArray())
    return item
  }
  for(const o of named){
    const x=base(o),src=initialFrames.get(o),cur=o.geometry.attributes.position.array
    if(!x.hide&&src.length===cur.length){
      let diff=false;for(let j=0;j<src.length;j++)if(Math.abs(src[j]-cur[j])>.00005){diff=true;break}
      if(diff)x.warp=[bin(src),bin(cur)]
    }
    if(!o.name.startsWith(id+'_')||frame.objects[o.name])throw Error('Unmatched part '+o.name+' of '+id)
    frame.objects[o.name]=x
  }
  root.traverseVisible(o=>{
   if(!o.isMesh||initialFrames.has(o)||!valid(o))return
   const g=o.geometry,im=o.material.map?.image
   const x=base(o)
   if(x.hide||o.isInstancedMesh&&o.count===0)return
   x.name=o.name;x.type=g.type
   if(im?.tagName==='CANVAS'){
     x.pixels=im.toDataURL('image/png').split(',')[1]
     x.uv=Array.from(g.attributes.uv.array)
     x.pos=Array.from(g.attributes.position.array)
     x.idx=Array.from(g.index.array)
   }else if(o.isInstancedMesh){
    const source=named.find(t=>t.geometry===g)
    x.orig=source?.name||''
    x.copies=o.count
    if(!source&&g.type==='SphereGeometry'){
      x.shape={pos:Array.from(g.attributes.position.array),idx:Array.from(g.index.array)}
      if(o.instanceColor)x.paint=Array.from(o.instanceColor.array.slice(0,o.count*3))
    }
    if(source||x.shape)x.items=Array.from({length:o.count},(_,j)=>{
      const pose=new T.Matrix4()
      o.getMatrixAt(j,pose)
      return round(inverse.clone().multiply(o.matrixWorld).multiply(pose).elements)
    })
   }
   frame.overlays.push(x)
  })
  return frame
 }
`
async function extract(k,browser){
 const family={math:'human',geo:'life',bio:'life',phy:'physical',chem:'physical'}[k]
 const src=text('edition/gallery.js').replaceAll("from './","from '../edition/").replace(' const strategy=',head+' const strategy=').replace(' const info=()=>',capture+' const info=()=>')
 if(!src.includes('exportLessonPose')||!src.includes(head))throw Error('Update capture markers.')
 fs.writeFileSync('qa/capture.logic.js',src)
 fs.writeFileSync('qa/capture.engine.js',text('src/engine.js').replaceAll('__GROUP__',family).replaceAll("from './","from '../src/").replace('../edition/gallery.js','./capture.logic.js'))
 fs.writeFileSync('qa/capture.source.js',text('src/studio.js').replaceAll("from './","from '../src/").replace('../src/engine.js','./capture.engine.js'))
 const js=run(process.env.ESBUILD||'./node_modules/.bin/esbuild',['qa/capture.source.js','--bundle','--format=iife','--target=es2020','--minify','--log-level=error'],{maxBuffer:7000000}).toString()
 const html=text('qa/'+k+'.html').replace(/<script data-studio id="stage3">[\s\S]*?<\/script>/,()=>'<script data-studio id="stage3">'+js+'</script>')
 fs.writeFileSync('qa/capture.html',html)
 const p=await browser.newPage({offline:true,viewport:{width:1450,height:930},reducedMotion:'reduce'})
 p.setDefaultTimeout(9800)
 p.on('pageerror',e=>console.error(String(e).slice(0,245)))
 await p.goto(url.pathToFileURL(path.resolve('qa/capture.html')).href)
 const ids=await p.evaluate(()=>library().filter(m=>m.gallery).map(m=>m.id))
 let n=0
 for(const id of ids){
  if(process.env.PICK&&!process.env.PICK.split(' ').includes(id))continue
  await p.evaluate(id=>{if(m.id!==id)go(id)},id)
  await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready&&window.exportLessonPose,id)
  const result=await p.evaluate(()=>window.exportLessonPose())
  const dst=path.join(out,result.id+'.json.gz')
  fs.writeFileSync(dst,z.gzipSync(JSON.stringify(result),{level:7}))
  n++
 }
 await p.close()
 console.log(k,n)
}
;(async()=>{
 fs.mkdirSync(out,{recursive:true})
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{for(const k of (process.argv.length>2?process.argv.slice(2):['math','phy','chem','geo','bio']))await extract(k,b)}
 finally{await b.close()}
})().catch(e=>{console.log('ERROR',e);process.exitCode=1})

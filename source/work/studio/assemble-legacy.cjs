/**
 * Rebuild the complete, editable default assembly of every modular exhibit.
 * Captures only the geometry of our own scene and its local instrument faces,
 * in a temporary offline browser. Never shipped in the lesson bundles.
 */
const fs=require('node:fs'),path=require('node:path'),url=require('node:url'),z=require('node:zlib')
const run=require('node:child_process').execFileSync,{chromium}=require('playwright')
process.chdir(__dirname)
const text=f=>fs.readFileSync(f,'utf8'),out=path.resolve(process.env.COMPONENTS||'qa/assembled')
function capture(T,sub,mod,root,camera){
 root.updateWorldMatrix(true,true);camera.updateMatrixWorld()
 const bin=x=>{
  const a=new Uint8Array(x.buffer,x.byteOffset,x.byteLength)
  let s=''
  for(let j=0;j<a.length;j+=12288)s+=String.fromCharCode(...a.subarray(j,j+12288))
  return btoa(s)
 }
 function samples(a,size){
  if(a.array instanceof Float32Array&&!a.isInterleavedBufferAttribute&&!a.normalized&&a.itemSize===size)return bin(a.array)
  const vec=new Float32Array(size*a.count)
  for(let i=0;i<a.count;i++){
   vec[i*size]=a.getX(i);vec[i*size+1]=a.getY(i)
   if(size>2)vec[i*size+2]=a.getZ(i)
  }
  return bin(vec)
 }
 const memo=new Map(),brush=new Map(),lookup=new Map(),textures=[],paint=[],geometry=[],items=[],warnings=[]
 function packed(map){
  const im=map?.image
  if(!im||!im.width||!im.height)return null
  if(lookup.has(im))return lookup.get(im)
  const c=document.createElement('canvas')
  const f=Math.min(1,2400/Math.max(im.width,im.height))
  c.width=Math.ceil(f*im.width);c.height=Math.ceil(f*im.height)
  c.getContext('2d').drawImage(im,0,0,c.width,c.height)
  const i=textures.push(c.toDataURL('image/png').split(',')[1])-1
  lookup.set(im,i);return i
 }
 function pigment(m,instance){
  let tint=m.color?.clone()||new T.Color(1,1,1),glow=m.emissive?.clone().multiplyScalar(m.emissiveIntensity)
  let unlit=m.isSpriteMaterial||m.isMeshBasicMaterial||m.isLineBasicMaterial||false
  let alpha=m.transparent?m.opacity:1,map=m.map,style='',special=null
  if(m.isShaderMaterial){
   const fs=m.fragmentShader,u=m.uniforms
   if(u.surface){
    style='地表';map=u.surface.value
    special={solar:u.solar.value.toArray(),shade:u.shade.value,grid:u.grid.value}
   }else if('storm'in u){style='云团';const a=u.storm.value;tint.setRGB(.84-.45*a,.9-.46*a,.98-.38*a)}
   else if('tone'in u){style='气团';tint.copy(u.tone.value);alpha=.39}
   else if('tide'in u||'elapsed'in u){style='水面';tint.setRGB(.013,.318,.568)}
   else if('sunward'in u){style='月面';tint.setRGB(.56,.54,.44);special={axis:u.sunward.value.toArray()}}
   else if(fs.includes('band'))style='岩层'
   else if(fs.includes('grain')&&fs.includes('edge')){
    style='细胞膜';tint.setRGB(.15,.73,.85);alpha=fs.includes('.062+')?.089:.231
   }else if(fs.includes('gl_FragColor')&&sub==='geo'){
    style='太阳';tint.setRGB(.98,.43,.032);glow=new T.Color(1.2,.24,.001)
   }else warnings.push('shader '+fs.slice(0,80))
  }
  if(instance)tint.multiply(instance)
  const t=packed(map)
  if(alpha<=.004)return -1
  const opts={tint:tint.toArray(),glow:glow?.getHex()>0?glow.toArray():null,alpha,texture:t,flip:!!map?.flipY,rough:m.roughness??.425,metal:m.metalness??0,vertex:!!m.vertexColors||style==='岩层',basic:!!unlit,front:m.side===T.FrontSide,style,special,label:m.name||''}
  const token=JSON.stringify(opts)
  if(!brush.has(token))brush.set(token,paint.push(opts)-1)
  return brush.get(token)
 }
 function model(o,part,mtl){
  const g=o.geometry,a=g.attributes,pos=a.position
  if(!pos||!pos.count)return -1
  const line=o.isLineSegments?'segments':o.isLineLoop?'loop':o.isLine?'strip':o.isPoints?'points':'mesh'
  const cap=g.index?g.index.count:pos.count
  const first=Math.max(g.drawRange.start,part?.start||0)
  const last=Math.min(cap,g.drawRange.start+g.drawRange.count,part?part.start+part.count:Infinity)
  if(last-first<(line==='mesh'?3:line==='points'?1:2))return -1
  const key=[g.id,line,first,last,!!mtl.vertex,mtl.texture!==null].join('_')
  if(memo.has(key))return memo.get(key)
  const color=mtl.vertex&&(a.color||a.col)
  const data={line,points:samples(pos,3),color:color?samples(color,3):null,normals:a.normal&&line==='mesh'?samples(a.normal,3):null,uv:a.uv&&mtl.texture!==null?samples(a.uv,2):null}
  data.faces=bin(g.index?new Uint32Array(g.index.array.subarray(first,last)):Uint32Array.from({length:last-first},(_,j)=>first+j))
  data.label=g.name||g.type
  const idx=geometry.push(data)-1
  memo.set(key,idx)
  return idx
 }
 root.traverseVisible(o=>{
  if(!(o.isMesh||o.isLine||o.isSprite||o.isPoints)||o.material?.visible===false)return
  if(o.userData.noFit&&!o.isLine&&o.material?.transparent&&o.material.opacity<.41)return
  const g=o.geometry,groups=Array.isArray(o.material)?g.groups:[null]
  let n=o
  const names=[]
  while(n&&n!==root){
   const tag=n.userData?.['名称']||n.userData?.label||n.name
   if(typeof tag==='string'&&tag.length&&tag.length<85)names.push(tag)
   n=n.parent
  }
  for(const range of groups){
   const mat=range?o.material[range.materialIndex]:o.material
   if(!mat||!mat.visible)continue
   const repeat=o.isInstancedMesh?o.count:1
   for(let i=0;i<repeat;i++){
    let world=o.matrixWorld.clone(),tone
    if(o.isSprite){
     const center=new T.Vector3(),scale=new T.Vector3()
     world.decompose(center,new T.Quaternion(),scale)
     world.compose(center,camera.quaternion,scale)
    }else if(o.isInstancedMesh){
     const local=new T.Matrix4()
     o.getMatrixAt(i,local);world.multiply(local)
     if(o.instanceColor){tone=new T.Color();o.getColorAt(i,tone)}
    }
    if(Math.abs(world.determinant())<1e-14)continue
    const m=pigment(mat,tone)
    if(m<0)continue
    const k=model(o,range,paint[m])
    if(k<0)continue
    items.push({g:k,m,label:names[0]||'',set:names[1]||'',matrix:world.elements})
   }
  }
 })
 return {subject:sub,id:mod.id,title:mod.name,group:mod.group,level:mod.level,view:camera.getWorldDirection(new T.Vector3()).negate().toArray(),up:new T.Vector3(0,1,0).applyQuaternion(camera.quaternion).toArray(),textures,paint,geometry,items,warnings}
}
async function extract(k,browser){
 const family={math:'human',geo:'life',bio:'life',phy:'physical',chem:'physical'}[k]
 const marker='  for(const o of labels)armTag(o)'
 const src=text('src/engine.js').replaceAll('__GROUP__',family).replaceAll("from './","from '../src/").replace(marker,marker+'\n  window.captureAssembly=()=>('+capture.toString()+')(T,sub,mod,root,camera)')
 if(!src.includes('captureAssembly'))throw Error('Check the engine hook.')
 fs.writeFileSync('qa/assemble.engine.js',src)
 fs.writeFileSync('qa/assemble.source.js',text('src/studio.js').replaceAll("from './","from '../src/").replace('../src/engine.js','./assemble.engine.js'))
 const js=run(process.env.ESBUILD||'./node_modules/.bin/esbuild',['qa/assemble.source.js','--bundle','--format=iife','--target=es2020','--minify','--log-level=error'],{maxBuffer:7000000}).toString()
 const html=text('qa/'+k+'.html').replace(/<script data-studio id="stage3">[\s\S]*?<\/script>/,()=>'<script data-studio id="stage3">'+js+'</script>')
 fs.writeFileSync('qa/assemble.html',html)
 const p=await browser.newPage({offline:true,viewport:{width:1450,height:930},reducedMotion:'reduce'})
 p.setDefaultTimeout(22200)
 p.on('pageerror',e=>console.error(String(e).slice(0,245)))
 await p.goto(url.pathToFileURL(path.resolve('qa/assemble.html')).href)
 const ids=await p.evaluate(()=>library().filter(m=>!m.gallery).map(m=>m.id))
 fs.mkdirSync(path.join(out,k),{recursive:true})
 fs.writeFileSync(path.join(out,k,'index.json'),JSON.stringify(ids))
 let n=0
 for(const id of ids){
  if(process.env.PICK&&!process.env.PICK.split(' ').includes(id))continue
  const dst=path.join(out,k,id+'.json.gz')
  if(process.env.RESUME&&fs.existsSync(dst))continue
  await p.evaluate(id=>{if(m.id!==id)go(id)},id)
  await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready&&window.captureAssembly,id)
  const summary=await p.evaluate(async()=>{
   const result=window.captureAssembly()
   const buf=new Blob([JSON.stringify(result)]).stream().pipeThrough(new CompressionStream('gzip'))
   const a=await new Response(buf).arrayBuffer()
   window.assemblyOutput=new Uint8Array(a)
   return [result.id,result.items.length,result.geometry.length,result.paint.length,result.textures.length,a.byteLength,result.warnings.slice(0,1)]
  })
  if(summary[0]!==id||!summary[1])throw Error('Empty or stale assembly '+id)
  const parts=[]
  for(let i=0;i<summary[5];i+=3000000){
   const raw=await p.evaluate(offset=>{
    const a=window.assemblyOutput.subarray(offset,offset+3000000)
    let s=''
    for(let j=0;j<a.length;j+=12288)s+=String.fromCharCode(...a.subarray(j,j+12288))
    return btoa(s)
   },i)
   parts.push(Buffer.from(raw,'base64'))
  }
  const buffer=Buffer.concat(parts)
  if(buffer.length!==summary[5])throw Error('Truncated '+id)
  fs.writeFileSync(dst,buffer)
  console.log(k,...summary)
  n++
 }
 await p.close()
 console.log('TOTAL',k,n)
}
;(async()=>{
 fs.mkdirSync(out,{recursive:true})
 const b=await chromium.launch({headless:true,channel:process.env.PW_CHANNEL||'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{for(const k of (process.argv.length>2?process.argv.slice(2):['math','phy','chem','geo','bio']))await extract(k,b)}
 finally{await b.close()}
})().catch(e=>{console.log('ERROR',e);process.exitCode=1})


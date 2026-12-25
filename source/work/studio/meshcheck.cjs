// Compare every packed browser model byte-for-byte with its original GLB.
const fs=require('node:fs'),assert=require('node:assert/strict'),zlib=require('node:zlib')
;(async()=>{
 const {restoreGLB}=await import('data:text/javascript;base64,'+fs.readFileSync('src/meshpack.js').toString('base64'))
 const html=fs.readFileSync('test.html','utf8')
 const tag='<script id="data" type="application/json">'
 const {models}=JSON.parse(html.slice(html.indexOf(tag)+tag.length,html.indexOf('</script>',html.indexOf(tag))))
 let count=0,qty=0,filtered=0,packed=0,ms=0,worst=0
 for(const [group,assets]of Object.entries(models)){
  for(const [file,b64]of Object.entries(assets)){
   const orig=fs.readFileSync((group==='shared'?'models':group)+'/'+file)
   const raw=zlib.gunzipSync(Buffer.from(b64,'base64'))
   const a=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength)
   if(raw[0]===67)filtered++
   const t=performance.now(),back=Buffer.from(restoreGLB(a)),dt=performance.now()-t
   assert(orig.equals(back),file+' 解包后逐字节比对失败')
   assert(Buffer.from(restoreGLB(a)).equals(back),file+' 重复调用不稳定')
   ms+=dt;worst=Math.max(worst,dt);count++;qty+=orig.length;packed+=b64.length
  }
 }
 console.log({count,filtered,qty,packed,ms,worst})
})().catch(e=>{console.error(e);process.exitCode=1})

// Check every embedded GLB against its editable counterpart. Topology and
// original cell models must be byte-exact. CDM4 attributes have strict bounds.
const bounds={POSITION:0,NORMAL:0,COLOR_0:0}
const srgb=Float64Array.from({length:65536},(_,i)=>{
 const l=i/65535
 return 255*(l<=.0031308?12.92*l:1.055*l**(1/2.4)-.055)
})
function measure(orig,test,file){
 const size=orig.readUInt32LE(12),base=28+size
 const {accessors,meshes,bufferViews}=JSON.parse(orig.subarray(20,20+size).toString())
 const restored=Buffer.from(test),kinds=[]
 for(const mesh of meshes)for(const p of mesh.primitives)for(const [key,i] of Object.entries(p.attributes))kinds[i]=key
 for(const [i,a] of accessors.entries()){
  const kind=kinds[i]
  if(!(kind in bounds))continue
  const v=bufferViews[a.bufferView],offset=base+(v.byteOffset||0),last=offset+v.byteLength
  let hi=0
  if(kind==='COLOR_0'){
   for(let j=offset;j<last;j+=2){
    if((j-offset)%8===6){
     if(orig.readUInt16LE(j)!==test.readUInt16LE(j))throw new Error(file+' alpha')
    }else hi=Math.max(hi,Math.abs(srgb[orig.readUInt16LE(j)]-srgb[test.readUInt16LE(j)]))
   }
  }else{
   for(let j=offset;j<last;j+=4)hi=Math.max(hi,Math.abs(orig.readFloatLE(j)-test.readFloatLE(j)))
  }
  bounds[kind]=Math.max(bounds[kind],hi)
  orig.copy(restored,offset,offset,last)
 }
 assert(orig.equals(restored),file+' 索引、元数据或 UV 改变')
}
const fs=require('node:fs'),assert=require('node:assert/strict'),zlib=require('node:zlib')
;(async()=>{
 const {restoreGLB}=await import('data:text/javascript;base64,'+fs.readFileSync('src/meshpack.js').toString('base64'))
 const html=fs.readFileSync('test.html','utf8')
 const tag='<script id="data" type="application/json">'
 const {models}=JSON.parse(html.slice(html.indexOf(tag)+tag.length,html.indexOf('</script>',html.indexOf(tag))))
 let offset=0,count=0,qty=0,filtered=0,packed=0,ms=0,worst=0
 for(const [group,assets]of Object.entries(models)){
  for(const [file,code]of Object.entries(assets)){
   const tag='<script type="application/octet-stream" id="'+code+'">'
   const a0=html.indexOf(tag,offset)
   assert(a0!==-1,'缺少 '+code)
   offset=html.indexOf('</script>',a0)
   assert(offset>0)
   const b64=html.slice(a0+tag.length,offset)
   const orig=fs.readFileSync((group==='shared'?'models':group)+'/'+file)
   const raw=zlib.gunzipSync(Buffer.from(b64,'base64'))
   const a=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength)
   if(raw[0]===67)filtered++
   const t=performance.now(),back=Buffer.from(restoreGLB(a)),dt=performance.now()-t
   if(raw[3]===52&&file!=='plant.glb'&&file!=='animal.glb')measure(orig,back,file);else assert(orig.equals(back),file+' 解包后逐字节比对失败')
   assert(Buffer.from(restoreGLB(a)).equals(back),file+' 重复调用不稳定')
   ms+=dt;worst=Math.max(worst,dt);count++;qty+=orig.length;packed+=b64.length
  }
 }
 assert(bounds.POSITION<=.0000255&&bounds.NORMAL<=.000123&&bounds.COLOR_0<=.54,JSON.stringify(bounds))
 console.log({bounds,count,filtered,qty,packed,ms,worst})
})().catch(e=>{console.error(e);process.exitCode=1})

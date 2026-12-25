// Decode meshpack.py in-place. Keep compatibility with ordinary GLBs and
// avoid allocating a second copy of a large atlas in the teaching browser.
export function restoreGLB(buffer) {
 const bytes=new Uint8Array(buffer),head=new DataView(buffer)
 if(bytes[0]!==67||bytes[1]!==68||bytes[2]!==77||bytes[3]!==51)return buffer
 const size=head.getUint32(12,true),base=size+28
 const {accessors,bufferViews}=JSON.parse(new TextDecoder().decode(bytes.subarray(20,20+size)))
 const tmp=new Uint8Array(bufferViews.reduce((n,v)=>Math.max(v.byteLength,n),0))
 for(const a of accessors){
   const view=bufferViews[a.bufferView],n=view.byteLength,start=base+(view.byteOffset||0)
   const stride=n/a.count,word=a.componentType===5123?2:4
   tmp.set(bytes.subarray(start,start+n))
   for(let offset=0,plane=0;offset<stride;offset+=word,plane+=a.count*word){
     let bits=0
     const p=plane+a.count,q=p+a.count,r=q+a.count
     if(word===4){
       for(let j=0,pos=start+offset;j<a.count;j++,pos+=stride){
         bits=(bits+(tmp[plane+j]|tmp[p+j]<<8|tmp[q+j]<<16|tmp[r+j]<<24))>>>0
         head.setUint32(pos,bits,true)
       }
     }else{
       for(let j=0,pos=start+offset;j<a.count;j++,pos+=stride){
         bits=(bits+(tmp[plane+j]|tmp[p+j]<<8))&65535
         head.setUint16(pos,bits,true)
       }
     }
   }
 }
 bytes.set([103,108,84,70])
 return buffer
}

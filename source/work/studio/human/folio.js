// Typography and paper finish for the two real, clickable planes on the easel.
export function folio(pen,side,english,step,total){
 const {c,box}=pen,right=side===1
 const x=right?0:850,w=right?850:0
 const paper=c.createLinearGradient(x,0,w,0)
 paper.addColorStop(0,'#ddd0ae');paper.addColorStop(.039,'#f3e7ce')
 paper.addColorStop(.157,'#fff9ea');paper.addColorStop(.65,'#fffdf5');paper.addColorStop(.976,'#fffaed');paper.addColorStop(1,'#efe3c8')
 c.fillStyle=paper;c.fillRect(0,0,850,1080)
 // A bound leaf has a narrow gutter, pressed rule and a pagination mark.
 box(64,179,708,3,1.5,'#e4d7bd')
 box(64,179,Math.max(52,708*(step+1)/Math.max(1,total)),4,2,right?'#368880':'#b24633')
 box(64,938,708,2,1,'#e9ddc9')
 if(english)for(let j=0;j<9;j++)box(68,293+j*72,694,1,0,'#c7dada67')
 else{
  // Faint laid-paper threads. They stay beneath ink and selection bands.
  for(let j=0;j<47;j++)box(20+j*17.56,45,1,989,0,'#dcc8a020')
 }
}
// The poem and its translation share the same colour rhythm with the speaker
// badge. The live surface keeps the original point and line hit targets.
export function caption({c,box,flow,write},talk,text,i,count,source){
 const accent=talk?(i%2?'#b7581a':'#147367'):'#ad3925'
 const font=talk?'-apple-system,Arial,"PingFang SC",sans-serif':'"Songti SC",STSong,"Noto Serif CJK SC",serif'
 c.shadowColor='#102d4a33';c.shadowBlur=11;c.shadowOffsetY=6
 box(8,2,1364,207,52,'#fff')
 c.shadowColor='transparent';c.shadowBlur=0;c.shadowOffsetY=0
 box(10,4,1360,203,50,talk?'#fffdf8':'#fffdf5')
 box(39,27,151,151,37,accent)
 write(talk?(i%2?'B':'A'):String(i+1).padStart(2,'0'),115,102,77,'white',660,'center')
 const a=225,b=1297
 box(a,181,b-a,5,2.5,'#e5e9e5')
 box(a,181,(b-a)*(i+1)/count,5,2.5,accent)
 flow(text,a,91,b-a,159,talk?71:93,'#112d43',font,true,700,source,talk)
}
export function inkBoard(c,box,blue){
 const bg=c.createLinearGradient(0,152,0,1168)
 bg.addColorStop(0,'#fff');bg.addColorStop(1,'#f7fbff')
 c.fillStyle=bg;c.fillRect(0,0,1664,1168)
 const strip=c.createLinearGradient(0,0,1664,0)
 strip.addColorStop(0,'#e6f1ff');strip.addColorStop(.79,'#f2f7fe');strip.addColorStop(1,'#eaf3ff')
 c.fillStyle=strip;c.fillRect(0,0,1664,152)
 box(0,148,1664,3,1,'#d5e3f3')
 box(48,41,16,70,8,blue)
}

// Mark the author's actual spans, even if one crosses a line break. The
// annotations have no separate DOM layer, so a covered line can never be read
// through a floating label or through the back of a page.
export function markInk(c,box,lines,source,x,y,w,size,center,english){
 if(!source?.includes('|'))return
 const spans=[]
 let bars=0,from=0
 for(const mark of source.matchAll(/\|([^|]+)\|/gu)){
  spans.push([mark.index-bars,mark.index-bars+mark[1].length])
  bars+=2
 }
 const text=source.replace(/\|/g,'')
 for(const [j,line] of lines.entries()){
  const i=text.indexOf(line,from)
  if(i<0)continue
  from=i+line.length
  const len=c.measureText(line).width,ratio=Math.min(1,w/Math.max(1,len))
  const left=x+(center?(w-len*ratio)/2:0)
  const yy=y+(j-(lines.length-1)/2)*size*1.41
  for(const [a,b] of spans){
   if(a>=from||b<=i)continue
   const start=left+c.measureText(line.slice(0,Math.max(0,a-i))).width*ratio
   const end=left+c.measureText(line.slice(0,b-i)).width*ratio
   box(start-size*.02,yy+size*.04,end-start+size*.04,size*.43,size*.075,english?'#aee7d9ce':'#ffd995c9')
   box(start,yy+size*.5,end-start,size*.048,size*.024,english?'#13756e':'#b14328')
  }
 }
}

// A cylindrical paper strip hinged at the sewn edge. Reuse the two live page
// canvases for the inner face. Snapshot the old spread only on navigation.
// The original, planar hit surfaces stay in place while the leaf is moving.
export function leaf(T,root,left,right){
 const count=32,motion=matchMedia('(prefers-reduced-motion: reduce)')
 let front,back,geometry,snap,flap,under,started=0,reverse=false,previous=-1,mode
 function setup(){
  snap=document.createElement('canvas');snap.width=850;snap.height=1080
  const paper=new T.CanvasTexture(snap)
  paper.colorSpace=T.SRGBColorSpace;paper.anisotropy=4
  const inner=new T.CanvasTexture(left.material.map.image)
  inner.colorSpace=T.SRGBColorSpace;inner.anisotropy=4
  inner.repeat.x=-1;inner.offset.x=1;inner.needsUpdate=true
  geometry=new T.PlaneGeometry(3.319,4.229,count,1)
  geometry.setAttribute('color',new T.BufferAttribute(new Float32Array((count+1)*6),3))
  geometry.attributes.position.setUsage(T.DynamicDrawUsage)
  geometry.attributes.color.setUsage(T.DynamicDrawUsage)
  flap=new T.Group();root.add(flap)
  flap.position.y=2.823
  const copy=document.createElement('canvas')
  copy.width=850;copy.height=1080
  const map=new T.CanvasTexture(copy);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
  under=new T.Mesh(left.geometry,new T.MeshBasicMaterial({map,toneMapped:false}))
  under.raycast=()=>{};under.userData.noFit=true;root.add(under)
  const face=(side,map)=>{
   const mat=new T.MeshBasicMaterial({side,map,vertexColors:true,toneMapped:false})
   const mesh=new T.Mesh(geometry,mat)
   mesh.raycast=()=>{};mesh.frustumCulled=false;mesh.userData.noFit=true
   flap.add(mesh);return mat
  }
  front=face(T.FrontSide,paper);back=face(T.BackSide,inner)
 }
 function before(index,total,presentation){
  const prev=previous,change=presentation!==mode
  previous=index;mode=presentation
  if(flap)flap.visible=under.visible=false
  started=0
  if(prev<0||change||prev===index||motion.matches||document.hidden)return
  reverse=total>2&&Math.abs(index-prev)===total-1?index>prev:index<prev
  if(!flap)setup()
  const inward=reverse?right:left
  under.material.map.image.getContext('2d').drawImage(inward.material.map.image,0,0)
  under.material.map.needsUpdate=true
  under.position.copy(inward.position);under.position.z+=.009
  under.quaternion.copy(inward.quaternion)
  const outward=reverse?left:right,canvas=outward.material.map.image
  const pen=snap.getContext('2d')
  pen.save()
  if(reverse){pen.translate(850,0);pen.scale(-1,1)}
  pen.drawImage(canvas,0,0);pen.restore()
  // On a backward turn the back face reads from the saved, mirrored left
  // page. On a forward turn the new left page is read from its live canvas.
  front.map.image=reverse?right.material.map.image:snap
  back.map.image=reverse?snap:left.material.map.image
  back.map.repeat.x=reverse?1:-1;back.map.offset.x=reverse?0:1
  front.map.needsUpdate=back.map.needsUpdate=true
  flap.visible=under.visible=true;started=performance.now()
 }
 function tick(){
  if(!started)return
  const t=Math.min(1,(performance.now()-started)/350)
  if(t>=1||motion.matches){flap.visible=under.visible=false;started=0;return}
  const s=t*t*(3-2*t),q=reverse?1-s:s,curve=Math.sin(q*Math.PI)
  const {position,color}=geometry.attributes
  let x=.033*(1-q*2),z=.394
  for(let j=0;j<=count;j++){
   const u=j/count,theta=.117+(Math.PI-.234)*q+curve*.66*(.48-u)
   if(j){x+=3.319/count*Math.cos(theta);z+=3.319/count*Math.sin(theta)}
   const light=1-curve*(.26+.16*Math.cos(Math.PI*u))+.077*curve*Math.cos(6*u-3*q)
   for(let r=0;r<2;r++){
    const v=r*(count+1)+j
    position.setXYZ(v,x,(.5-r)*4.229,z)
    color.setXYZ(v,light,light,light*.988)
   }
  }
  position.needsUpdate=color.needsUpdate=true
 }
 return {before,tick,running:()=>!!started}
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {sheet} from './field.js'
import {north} from './relief.js'
let tiles
function samples(key){
 tiles??=JSON.parse(document.getElementById('terrainData').textContent)
 const [lon0,lat0,w,h,nx,ny,packed,rivers]=tiles[key]
 const codes=Uint8Array.fromBase64?Uint8Array.fromBase64(packed):Uint8Array.from(atob(packed),x=>x.charCodeAt(0))
 for(let i=1;i<codes.length;i++)codes[i]+=codes[i-1]
 return {lon0,lat0,w,h,nx,ny,codes,rivers}
}
export function terrain(d,parent,key,opts={}){
 const {T,c,rig,brick,tube,rod,fixed,box,ball,hoop,vector}=d
 const {lon0,lat0,w,h,nx,ny,codes,rivers}=samples(key)
 const W=6.197,D=W*ny/nx,px=W/nx,zoom=opts.zoom||1
 const f=rig(0,0,0,1,0,parent)
 const east=x=>W*(.5+(((x-lon0+540)%360)-180)/w)-W/2
 const south=y=>D*(lat0-y)/h
 const tone=[]
 const scale=[[0,0x1264a4],[26,0x1b8fb8],[39,0x66c8d4],[40,0x2098b9],[41,0x329cca],[42,0x67a765],[69,0x8ab34f],[96,0xc0bc59],[124,0xcaa059],[162,0x94683d],[192,0xad9681],[209,0xe5e5d7],[255,0xfffdf8]]
 for(let v=0;v<=255;v++){
  let n=scale.findIndex(t=>t[0]>=v)
  const [a,r]=scale[n], [b,s]=scale[max(0,n-1)]
  tone.push(new T.Color(s).lerp(new T.Color(r),(v-b)/(a-b||1)))
 }
 const H=new Float32Array(codes.length)
 for(let j=0;j<codes.length;j++){
   const v=codes[j]
   H[j]=v>41?.063+zoom*.00333*(v-42):v===40?.058:.019
 }
 for(let j=0;j<codes.length;j++)if(codes[j]===40){
   const y=round((j-j%(nx+1))/(nx+1)),x=j%(nx+1),p=[]
   for(let q of [j-nx-1,j-1,j+1,j+nx+1])if(codes[q]>41)p.push(H[q])
   if(p.length)H[j]=min(...p)
 }
 function height(x,z){
   const u=clamp((x+W/2)/px,0,nx-.0001),v=clamp((z+D/2)/px,0,ny-.0001)
   const a=floor(u),b=floor(v)
   const interp=y=>{const p=a+y*(nx+1);return H[p]+(H[p+1]-H[p])*(u-a)}
   return interp(b)*(1-v+b)+interp(b+1)*(v-b)
 }
 const ground=sheet(c,d,nx,ny,f,{roughness:.891})
 ground.rebuild((u,v,x,y)=>{
    const j=x+(nx+1)*y
    const spot={value:codes[j],x:lon0+(u-.5)*w,y:lat0+(.5-v)*h,u,v}
    const shade=opts.tint?.(spot)
    return [(u-.5)*W,H[j],(v-.5)*D,shade??tone[codes[j]],codes[j]>41?.936:.921]
 })
 const coord=(x,y,k=.023)=>[x,height(x,y)+k,y]
 const world=(lon,lat,k=.023)=>coord(east(lon),south(lat),k)
 const linear=(a,b,r=Math.ceil(hypot(b[0]-a[0],b[1]-a[1])/px))=>range(max(1,r),i=>between(a,b,i/max(1,r)))
 const smooth=arr=>arr.slice(1).flatMap((b,j)=>linear(arr[j],b)).concat([arr.at(-1)])
 const kind=(pts,mat,r=.024,offset=.041)=>{
   const raw=smooth(pts)
   return tube(raw.map(([x,y])=>coord(x,y,offset)),r,mat,f,{},max(8,raw.length))
 }
 const course=(points,col=orange,r=.033,offset=.064)=>kind(points.map(([a,b])=>[east(a),south(b)]),col,r,offset)
 const trace=(points,col=orange,r=.036,offset=.103)=>{
   const chain=points.map(([a,b])=>[east(a),south(b)])
   const line=smooth(chain),tip=line.at(-1)
   const n=max(0,line.length-1-ceil(8*r/px))
   if(n>1)kind(line.slice(0,n+1),col,r,offset)
   const q=coord(...line[n],offset),t=coord(...tip,offset)
   const head=vector(q,t,col,f,r*1.32)
   return head
 }
 // Clipped Natural Earth river paths follow the same surface as the pins.
 const lines=[]
 for(let track of rivers){
   const a=smooth(track.map(([x,y])=>[x*px-W/2,y*px-D/2]))
   for(let i=1;i<a.length;i++)lines.push(...coord(...a[i-1],.017),...coord(...a[i],.017))
 }
 const paths=new T.BufferGeometry()
 paths.setAttribute('position',new T.Float32BufferAttribute(lines,3))
 const watercourses=new T.LineSegments(paths,new T.LineBasicMaterial({color:0x287eac,transparent:true,opacity:opts.rivers===false?0:.651}))
 f.add(watercourses)
 brick(W+.151,.231,D+.148,0x284f68,0,-.167,0,.069,f)
 brick(W+.081,.049,D+.088,0xbcdce1,0,-.047,0,.024,f)
 // Vertical edge sections around the tray.
 for(let j=0;j<4;j++){
   const e=j%2,wall=sheet(c,d,e?ny:nx,1,f)
   wall.rebuild((u,v)=>{
     const x=e?(j===1?1:-1)*W/2:W*(u-.5),z=e?D*(u-.5):(j===0?-1:1)*D/2
     return [x,-.052+v*(height(x,z)+.052),z,height(x,z)>.046?0xb08c58:0x2f90b4]
   })
 }
 const pitch=opts.pitch??1.115
 f.rotation.x=pitch
 const pin=(point,txt='',dx=0,dz=0,col=orange,width=null)=>{
   const [x,y,z]=world(...point,.029)
   const level=max(.737,y+.091,height(x+dx,z+dz)+.09)
   const dot=ball(.078,col,x,y+.037,z,f,{emissive:col,emissiveIntensity:.36})
   hoop(.113,.023,white,x,y+.047,z,false,f)
   if(txt){
     const line=rod([x,y+.024,z],[x+dx,level,z+dz],.018,navy,f)
     flag(d,f,txt,x+dx,level+.029,z+dz,width||max(.924,.491+txt.length*.271),textInk,'#faffffff',.401).rotation.x=-pitch
   }
   return dot
 }
 const tint=(a,b,col=white,r=.018,h=.036)=>course([a,b],col,r,h)
 const N=opts.north||[2.716,-.882]
 if(!opts.hideN)north(d,f,N[0],N[1],height(...N)+.244,0,.707,navy)
 return {f,world,east,south,height,course,trace,pin,tint,W,D}
}

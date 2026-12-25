import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {sheet} from './field.js'
// Each terrain, its cliff faces and its contours use a common height function.
// The local map convention is west → east along x, north → south along z.
export const geoInk=0x385a6d,cove=0x31bbcc,river=0x379ada,granite=0x998676,meadow=0xa7c550,sand=0xe0ac65,loam=0xb87940
export const hill=(x,z,rx=1,rz=rx)=>exp(-((x/rx)**2+(z/rz)**2))
export const ridge=(x,w,t=.035)=>1/(1+exp((abs(x)-w)/t))
export const rough=(x,z)=>.033*sin(6*x+3*z)+.051*sin(x*4-4*z)+.012*sin(17*x-9*z)+.007*cos(x*42+z*21)
export function relief(d,g,H,style={}){
 const {T,c,brick,imageSurface,tube,rod,ball}=d
 const {w=5.861,h=3.719,bed=-.492,nx=68,ny=46,tone=(x,z,y)=>y>1.724?white:y>.961?0x8e9b62:y>.483?0x7aaa46:meadow,base=loam,texture=true,layers,water}=style
 const geo=sheet(c,d,nx,ny,g)
 const x0=-w*.5,z0=-h*.5
 const X=i=>x0+i*w,Y=j=>z0+j*h
 const L=(x,z)=>max(bed+.044,H(x,z))
 const cloth=(x,z)=>texture?.984+.467*rough(x,z):1
 geo.rebuild((i,j)=>{
   const x=X(i),z=Y(j),h=L(x,z)
   return [x,h,z,typeof tone==='function'?tone(x,z,h):tone,cloth(x,z)]
 })
 brick(w-.012,.157,h-.012,0x6f4834,0,bed-.066,0,.018,g)
 for(let e=0;e<4;e++){
   const r=e%2!==0
   const rings=layers||[[0,base],[.181,0xa26b43],[.254,0xc98754],[.726,0xc98754],[.807,0x935b31],[.973,0x7f5537]]
   const flank=sheet(c,d,r?ny:nx,2*rings.length-1,g)
   flank.rebuild((q,b,s,t)=>{
     const x=r?e===1?-x0:x0:X(q),z=r?Y(q):e===2?-z0:z0
     const n=floor(t/2),j=t%2?1:0,u=rings[n+j]?.[0]??1
     return [x,bed+(L(x,z)-bed)*(j?u-.00012:u),z,rings[n][1],cloth(x,z)]
   })
 }
 if(water!=null)flood(d,g,w+.016,h+.012,water,bed)
 const plot=(f,r=.026,col=river,n=56,offset=.025)=>{
   const v=range(n+1,i=>{
    const [x,z]=f(i/n);return [x,L(x,z)+offset,z]
   })
   const m=tube(v,r,col,g,{},n+4)
   return m
 }
 return {geo,w,h,X,Y,L,plot,at:(x,z,dh=.021)=>[x,L(x,z)+dh,z]}
}
export function flood(d,g,w,h,y,bed,shade=cove,col=sky){
 const {brick,ghost,rod}=d
 brick(w,y-bed,h,col,0,(y+bed)*.5,0,.021,g,ghost(.327))
 brick(w,.035,h,shade,0,y+.007,0,.018,g,ghost(.783))
}
export function section(d,g,f,opts={}){
 const {w=6.25,depth=2.262,base=-.892,step=91,shade=meadow,left=-w/2,z=0,levels=[0xb17048,0xd39150,0xe3b672,0xa16646,0xd69a57],size=.075}=opts
 // A true cut, with the labelled end facing the viewer.
 const p=range(step+1,i=>left+w*i/step)
 const fn=x=>max(base+.041,f(x))
 const points=[[left,base],...p.map(x=>[x,fn(x)]),[left+w,base]]
 const ob=d.poly(points,depth,0x9f6947,0,0,z,g,{},0)
 const top=sheet(d.c,d,step,4,g)
 top.rebuild((t,u)=>{
   const x=left+w*t
   return [x,fn(x)+.015,z+depth*(u-.5),typeof shade==='function'?shade(x,fn(x)):shade]
 })
 const f0=opts.layers||((x,t)=>base+(fn(x)-base)*t)
 for(let j=0;j<levels.length;j++){
   const seam=sheet(d.c,d,step,1,g)
   seam.rebuild((t,u)=>{
    const x=left+w*t,a=f0(x,(u+j)/levels.length)
    return [x,min(fn(x),a),z+depth*.5+.007,levels[j]]
   })
 }
 d.tube(p.map(x=>[x,fn(x),z+depth/2+.018]),size*.5,typeof shade==='function'?0xb9c986:shade,g,{},step+3)
 return ob
}
export function north(d,g,x,z,y=0,rot=0,scale=1,color=geoInk){
 const a=d.rig(x,y,z,scale,rot,g)
 const head=d.poly([[-.165,0],[0,.597],[.165,0],[0,.138]],.073,color,0,.034,0,a)
 head.rotation.x=-PI*.5
 const text=d.fixed('N',0,.105,-.812,.424,.416,textInk,a)
 text.rotation.set(-PI*.5,0,-rot,'XYZ')
 return a
}
export function bed(d,g,w=5.836,h=3.47,col=meadow,y=0){
 const {brick}=d
 brick(w-.052,.267,h-.047,0x9c633d,0,y-.166,0,.105,g)
 brick(w,.095,h,col,0,y-.044,0,.047,g)
}
export function place(d,g,rel,name,x,z,scale=1,rot=0){return d.piece(name,...rel.at(x,z,-.013),scale,rot,g)}

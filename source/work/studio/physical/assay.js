import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {vessel,rolledLip,optics,flask,fillBottle,tear} from './glass.js'
import {fitIn,showcase} from '../src/discovery.js'
export const clear=0x62b9ed,cupric=0x0079ef,acid=0xfa7359,alkali=0x226dda,purple=0x7c26bc,lemon=0xe5af26,chalk=0xe8eef2,iron=0xad4721
const hue=[0xc62442,0xdd3032,0xec4638,0xf36731,0xf99616,0xf3c424,0xb8c632,0x50af36,0x06a66f,0x009a9e,0x207fc7,0x254ad1,0x5d31be,0x7520ad,0x550172]
export const joinShape=(d,pts)=>new d.T.LatheGeometry(pts.map(([h,r])=>new d.T.Vector2(r,h)),64)
export function chemistryDesk(d){
 const {piece,rig,rod,hoop,vial,brick,mesh,T,ball,fixed,box,vial:raw,disk,ghost,wire,broken,vector,tube}=d
 const glass=(geometry,g,x,y,z,r=1,height=1,col=0xa6d8f6)=>{
   const shape=mesh(geometry,col,x,y,z,g,ghost(.35,{side:T.DoubleSide,roughness:.084}))
   shape.scale.set(r,height,r)
   optics(shape.material,1);shape.renderOrder=4;return shape
 }
 function liquid(geometry,g,x,y,z,r,h,col=clear,density=.384){
   const fluid=mesh(geometry,col,x,y,z,g,ghost(density,{roughness:.235}))
   fluid.scale.set(r,h,r);optics(fluid.material,2);fluid.renderOrder=1
   return fluid
 }
 const cylinder=()=>new T.CylinderGeometry(1,1,1,64)
 function level(g,r,h,base=0,col=clear,density=.438){
   if(h<=0)return
   const l=liquid(cylinder(),g,0,base+h/2,0,r*.954,h,col,density)
   const surf=hoop(r*.952,.016,col===clear?0x5088b6:col,0,base+h+.005,0,false,g)
   return l
 }
 function beaker(g,x,y,z,r=1,h=2.44,p=.639,col=clear,tag='',ticks=10){
   const a=rig(x,y,z,1,0,g)
   const skin=glass(vessel(T),a,0,h*.5,0,r,h)
   const lip=mesh(rolledLip(T),0x7797aa,0,h,0,a,ghost(.794));lip.scale.setScalar(r);lip.rotation.x=-PI/2
   hoop(.958*r,.026,0x7791a4,0,.012,0,false,a)
   level(a,r,h*p,.035,col,col===clear?.461:.569)
   if(ticks){
     const b=rig(0,0,0,1,.549,a)
     for(let j=0;j<=ticks;j++)box((j%5===0?.284:.137)*r,.014,.016,navy,j%5?.047*r:0,h*(.128+j*.753/ticks),r+.014,b)
   }
   if(tag)fixed(tag,-r*.186,h*.436,r+.026,r*1.231,min(h*.247,r*.379),textInk,a,'#f5fcff')
   return a
 }
 function bulb(g,x,y,z,r=1,h=2.934,p=.5,col=clear,tag=''){
   const a=rig(x,y,z,1,0,g)
   glass(flask(T),a,0,h/2,0,r,h)
   hoop(r*.2,.026,steel,0,h,0,false,a);hoop(r*.932,.024,alloy,0,.026,0,false,a)
   if(p){
     const fill=fillBottle(T,null,p)
     liquid(fill.geometry,a,0,h/2,.003,r,h,col,.599)
     hoop(r*fill.R*.951,.014,col,0,h*fill.Y,.001,false,a)
   }
   if(tag)fixed(tag,0,h*.226,r+.027,r*1.517,r*.354,textInk,a,'#f6fbff')
   return a
 }
 function sample(g,x,y,z,r=.349,h=2.691,p=.539,col=clear,cap=false){
   const a=rig(x,y,z,1,0,g)
   const pts=Array.from({length:11},(_,i)=>[-.5+(1-cos(i*PI/20))*r/h,sin(i*PI/20)])
   glass(joinShape(d,[...pts,[.48,1],[.5,1.02]]),a,0,h*.5,0,r,h)
   hoop(1.014*r,.024,steel,0,h,0,false,a)
   if(p){
     const body=joinShape(d,[...pts,[p-.5,1],[p-.5,0]])
     liquid(body,a,0,h*.5,0,r*.952,h,col,.634)
     hoop(r*.941,.012,col,0,p*h,0,false,a)
   }
   if(cap)piece('sampleStopper',0,h-.363,0,[r*6.104,1.168,r*6.104],0,a)
   return a
 }
 function dish(g,x,y,z,k=1,tag=''){
    const a=rig(x,y,z,k,0,g);piece('sampleTray',0,0,0,1,0,a)
    if(tag)fixed(tag,0,.017,1.197,1.811,.374,wet,a,'#f5fbff')
    return a
 }
 function granules(g,n,r=.87,H=.286,y=.09,col=chalk,shape='chip',shift=0){
    const a=rig(0,y,0,1,0,g)
    for(let i=0;i<n;i++){
       const angle=i*2.406+shift,R=r*sqrt((i+.49)/n),s=max(.069,min(.227,r/sqrt(n)*1.13))*(.72+.27*cos(1.49*i))
       const x=R*cos(angle),z=R*sin(angle),h=H*(1-R/r)+.31*s
       let obj
       if(shape==='grain')obj=ball(s,col,x,h,z,a)
       else if(shape==='cube')obj=box(s*1.874,s*1.431,s*1.322,col,x,h,z,a)
       else obj=mesh(new T.DodecahedronGeometry(s,0),col,x,h,z,a,{flatShading:true})
       obj.rotation.set(i*.369,i*.925,i*.118)
    }
    return a
 }
 function bubbles(g,n=11,r=.663,height=1.592,y=.132,col=white,drops=false){
   const group=rig(0,y,0,1,0,g)
   for(let j=0;j<n;j++){
    const u=(j+.453)/n,x=r*sin(j*1.751),z=r*.541*cos(j*1.094)
    const a=ball(.071+.039*cos(j*4.793),col,x,height*u,z,group,drops?{}:ghost(.61,{roughness:.1}))
    if(!drops)hoop(a.scale.x*.935,.009,0x87bcd7,x,height*u,z,true,group)
   }
   return group
 }
 function therm(g,x,y,z,value,k=1){
   const a=rig(x,y,z,k,0,g)
   piece('probe',0,0,0,1.104,0,a)
   fixed(String(value),0,1.862,.234,.479,.218,'#84f2eb',a)
   return a
 }
 function electronic(g,x,y,z,title,weight=true,k=1){
   const a=rig(x,y,z,k,0,g)
   piece(weight?'scale':'stir',0,0,0,1,0,a)
   fixed(title,0,weight?-.316:-.411,weight?1.652:1.546,weight?1.526:1.019,weight?.287:.24,'#8cfff2',a)
   return a
 }
 function drop(g,x,y,z,col=blue,k=1){
   const a=rig(x,y,z,k,0,g)
   piece('drip',0,0,0,1,0,a)
   glass(joinShape(d,[[-.5,.531],[-.211,1],[.481,1]]),a,0,-.326,0,.061,.663)
   rod([0,-.626,0],[0,-.384,0],.028,col,a)
   mesh(tear(T),col,0,-.821,0,a).scale.set(.102,.119,.102)
   return a
 }
 function ph(g,x,y,z,value,k=1){
   const a=rig(x,y,z,k,0,g)
   brick(5.577,.817,.221,navy,0,0,0,.076,a)
   for(let i=0;i<15;i++){
     const px=(i-7)*.354
     brick(.353,.474,.076,hue[i],px,.079,.119,.033,a)
     fixed(i,px,-.241,.171,.337,.245,'#fff',a)
   }
   if(Number.isFinite(value)){
    const p=.354*(value-7)
    vector([p,.884,.14],[p,.331,.143],navy,a,.039)
   }
   return a
 }
 function candle(g,x,y,z,h=1.291,lit=true,k=1){
   const a=rig(x,y,z,k,0,g);piece('wax',0,0,0,1,0,a)
   if(h>.003){
     disk(.347,h,0xffeee3,0,.394+h/2,0,a)
     hoop(.336,.017,0xffd9b2,0,.396+h,0,false,a)
     rod([0,.299+h,0],[.024,.576+h,0],.022,black,a)
     if(lit)flame(a,0,.902+h,0)
   }
   return a
 }
 function flame(g,x,y,z,k=1){
    const a=rig(x,y,z,k,0,g)
    mesh(tear(T),0xff7e08,0,0,0,a,{emissive:0xff6207,emissiveIntensity:.527}).scale.set(.379,.493,.379)
    mesh(tear(T),0xffdf56,0,-.045,.14,a,{emissive:0xffb923,emissiveIntensity:.638}).scale.set(.237,.357,.233)
    return a
 }
 return {glass,liquid,level,cylinder,beaker,bulb,sample,dish,granules,bubbles,therm,electronic,drop,ph,candle,flame}
}
export function station(d,script,fn,options={}){
 const lab=chemistryDesk(d)
 return showcase(d,script,(g,i)=>{
  const env=d.rig(0,0,0,1,0,g)
  const out=fn(env,i,lab)
  return typeof out==='string'?{title:out}:out
 },{pitch:.249,yaw:-.167,h:3.889,...options})
}

// Coordinate convention for teaching models is +y up, +z towards the observer.
// A calibrated model can expose three meaningful states without resetting a
// learner's answer, poll or progress. Animations run only while changing states.
import {casework} from '../life/cabinet.js'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
export const blue=0x1268da,navy=0x21405a,sky=0x58bde8,mint=0x07897c,lime=0x58af37,amber=0xffb12e,
 orange=0xf47620,red=0xdc4645,violet=0x7355bc,white=0xf2f9ff,steel=0x6985a1,alloy=0xafc5d6,black=0x182635,
 tan=0xca8952,brass=0xefad45,pink=0xff8885
export const hi='#1554aa',warm='#b5410d',textInk='#1e405e',wet='#05776f',oxide='#ae3328'
export const {sin,cos,min,max,PI,sqrt,abs,round,floor,ceil,atan2,hypot,exp}=Math
export const degree=PI/180
export const clamp=(v,lo=0,hi=1)=>max(lo,min(hi,v))
export const between=(a,b,t=.5)=>a.map((v,i)=>v*(1-t)+b[i]*t)
export const dig=(x,n=2)=>Number(x.toFixed(n)).toString().replace('-','−')
export function plan(source){
 const words=Array.isArray(source)?source:source.split('|').map(s=>s.split(' '))
 return words.map(([name,...rest])=>[[],name,rest.join(' ')])
}
export async function desk(c,names=''){
 const {T,root}=c
 const lib=await casework(c,names)
 const {group,mesh,rod,ball,piece,vector,imageSurface,pin,add}=lib
 const rig=(x=0,y=0,z=0,k=1,angle=0,parent=root)=>{
   const g=group(x,y,z,parent);g.scale.setScalar(k);g.rotation.y=angle;return g
 }
 function brick(w,h,a,col,x,y,z,r=.05,g=root,opt={}){
   const obj=mesh(new RoundedBoxGeometry(w,h,a,2,min(w*.46,h*.46,a*.46,r)),col,x,y,z,g,opt)
   return obj
 }
 const disk=(r,h,col,x,y,z,g=root,front=false,options={})=>rod(front?[x,y,z-h/2]:[x,y-h/2,z],front?[x,y,z+h/2]:[x,y+h/2,z],r,col,g,options)
 function hoop(r,s,col,x,y,z,vert=false,g=root,opt={}){
   const m=mesh(new T.TorusGeometry(r,s,9,64),col,x,y,z,g,opt)
   if(!vert)m.rotation.x=PI*.5
   return m
 }
 function coil(a,z,r,col,loops=8,s=.032,g=root,phase=0){
   const R=lib.vec(...a),V=lib.vec(...z).sub(R),U=V.clone().normalize()
   const left=lib.vec(0,0,1)
   if(abs(U.z)>.93)left.set(1,0,0)
   const normal=left.cross(U).normalize(),e=U.clone().cross(normal).normalize()
   const N=max(6,ceil(loops*18)),pts=Array.from({length:N+1},(_,i)=>{
    const q=i/N,p=q*loops*2*PI+phase
    return R.clone().addScaledVector(V,q).addScaledVector(normal,cos(p)*r).addScaledVector(e,sin(p)*r)
   })
   return mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),N,s,7,false),col,0,0,0,g)
 }
 function wire(vertices,r,color,g=root){
   const o=group(0,0,0,g)
   for(let i=1;i<vertices.length;i++)rod(vertices[i-1],vertices[i],r,color,o)
   for(let i=1;i<vertices.length-1;i++)ball(r,color,...vertices[i],o)
   return o
 }
 function broken(a,z,col=steel,g=root,l=.191,s=.016){
   const line=group(0,0,0,g)
   const n=max(1,round(hypot(...a.map((v,i)=>v-z[i]))/l))
   for(let i=0;i<n;i++)rod(between(a,z,i/n),between(a,z,(i+.56)/n),s,col,line)
   return line
 }
 const fixed=(txt,x,y,z,width,height=.315,fg=textInk,g=root,fill='',weight=657)=>{
   const a=imageSurface(width,height,x,y,z,g,round(min(1050,max(176,width*149))))
   let last
   const set=(t,color=fg)=>{
     if(last===t+'|'+color)return
     last=t+'|'+color
     a.paint(p=>{if(fill)p.rect(0,0,width,height,min(.074,height*.203),fill);p.text(String(t),0,0,height*(fill?.609:.71),color,'center',weight,width*(fill?.926:.961))})
   }
   set(txt)
   return Object.assign(a.face,{set})
 }
 function plaque(txt,xyz,col=textInk,parent=root){
   const o=pin(txt,xyz,parent,col)
   o.set=(s,point)=>{lib.change(o,s,true,point);return o}
   return o
 }
 const map=(symbol,xyz,c=orange,size=.42,g=root)=>{
   const a=group(...xyz,g)
   disk(size*.48,.085,c,0,0,0,a,true)
   fixed(symbol,0,0,.048,size*.77,size,'#fff',a)
   return a
 }
 const ghost=(opacity=.24,more={})=>({transparent:true,opacity,depthWrite:false,roughness:.15,...more})
 function poly(pts,depth,col,x=0,y=0,z=0,g=root,opts={},b=.011){
   const curve=new T.Shape(pts.map(([x,y])=>new T.Vector2(x,y)))
   const geom=new T.ExtrudeGeometry(curve,{bevelEnabled:!!b,bevelSize:b,bevelThickness:b,bevelSegments:3,steps:1,depth})
   geom.translate(0,0,-depth/2)
   return mesh(geom,col,x,y,z,g,opts)
 }
 function vial(x,y,z,r,h,level=.56,tint=sky,parent=root,ticks=0){
   const g=group(x,y,z,parent)
   const cup=disk(r,h,0xaed9fa,0,h/2,0,g,false,ghost(.195,{side:T.DoubleSide}))
   cup.renderOrder=2
   hoop(r,.027,0x668dab,0,h,0,false,g);hoop(r,.03,0x7898ac,0,0,0,false,g)
   const liquid=disk(r*.966,1,tint,0,.5,0,g,false,ghost(.45))
   const surface=hoop(r*.946,.021,tint,0,0,0,false,g)
   if(ticks){
    const strip=imageSurface(r*1.351,h,r*.037,h/2,r+.027,g,350)
    strip.paint(p=>{for(let i=0;i<=ticks;i++){
     const y=h*(i/ticks*.83-.43)
     p.line([.17*r,y],[(i%5?.427:.56)*r,y],'#214b66',.019)
    }})
   }
   function set(amount){
    const y=h*max(.001,amount);liquid.scale.y=y;liquid.position.y=y/2+.007;surface.position.y=y+.005
    surface.visible=liquid.visible=amount>.0004
   }
   set(level)
   return {g,cup,surface,liquid,set}
 }
 function steps(source,onSwitch=()=>{},settings={}){
   const {view=[.143,.234,1],fit=.987,extent,tween,still,first=0,links=[],...extras}=settings
   const spots=plan(source)
   for(const [i,m]of links.entries())if(m)spots[i][0]=m
   const fade=matchMedia('(prefers-reduced-motion: reduce)').matches?0:settings.ms||.525
   let current=first,from=first,time=1,qnum=0
   const select=i=>{
    from=current;current=i;time=0
    onSwitch(i,qnum)
    if(tween){
      if(from===current||!fade){time=1;tween(i,i,1)}
      else tween(i,from,0)
    }
    c.refresh()
   }
   const update=(p,t,s,lesson)=>{if(qnum!==lesson.qnum){
    qnum=lesson.qnum;onSwitch(current,qnum);if(tween){time=1;tween(current,current,1)}
   }}
   const model={view,fit,extent,spots,select,update,...extras}
   if(tween&&!still){
    model.tick=(life,dt)=>{
     if(time>=1)return
     time=min(1,time+dt/fade)
     tween(current,from,time*time*(3-2*time))
    }
    model.running=()=>time<1
    model.interval=.024
   }
   select(first)
   return model
 }
 return {...lib,c,T,root,rig,brick,disk,hoop,coil,wire,broken,fixed,plaque,map,ghost,poly,vial,steps}
}


// Separate the display scale from numerical geometry. Every variant is built
// once, framed once, then swapped without reallocating WebGL buffers on tap.
export function fitIn(d,obj,width=6.52,height=4.33,depth=6.34,origin=[0,0,0]){
 const {T}=d,group=obj.parent||d.root
 const area=new T.Box3().setFromObject(obj,true)
 if(area.isEmpty())return obj
 const center=area.getCenter(new T.Vector3()),dim=area.getSize(new T.Vector3())
 const scale=min(width/max(.001,dim.x),height/max(.001,dim.y),depth/max(.001,dim.z))
 group.worldToLocal(center)
 obj.position.sub(center).multiplyScalar(scale).add(d.vec(...origin))
 obj.scale.multiplyScalar(scale)
 return obj
}
export function showcase(d,script,draw,opts={}){
 const {c,rig,steps}=d
 const n=plan(script).length
 const groups=[],keys=[],legends=[]
 const heading=document.createElement('div')
 heading.className='stageKey';heading.hidden=true
 c.area.append(heading)
 for(let j=0;j<n;j++){
   const scene=rig()
   const out=draw(scene,j)||{}
   if(opts.pitch)scene.rotation.x=opts.pitch
   if(opts.yaw)scene.rotation.y=opts.yaw
   const show=out.title||out.key
   if(!opts.absolute)fitIn(d,scene,opts.w||6.42,opts.h||(show?3.775:4.191),6.067,[0,show?-.33:0,0])
   groups.push(scene);keys.push(typeof out==='string'?out:show)
   legends.push(out.legend)
 }
 const view=opts.view||[0,0,1]
 const pad=opts.extent||[[-3.164,0,0],[3.164,0,0],[0,2.175,0],[0,-2.175,0]]
 const model=steps(script,j=>{
   groups.forEach((o,i)=>o.visible=j===i)
   const txt=keys[j]||''
   heading.hidden=!txt
   heading.replaceChildren()
   if(txt){const tag=document.createElement('strong');tag.textContent=txt;heading.append(tag)}
   for(const [key,color] of legends[j]||[]){
    const token=document.createElement('span')
    token.textContent=key;token.style.setProperty('--element','#'+color.toString(16).padStart(6,'0'));heading.append(token)
   }
   opts.change?.(j)
 },{indexed:opts.indexed??!!c.m.unit,view,center:[0,0,0],fit:opts.fit||.965,extent:pad,links:opts.links||[],ms:opts.ms||.267,tween:opts.still?null:(i,f,u)=>{groups[i].rotation.y=(opts.yaw||0)+(f===i?0:(1-u)*.15)}})
 model.dispose=()=>heading.remove()
 return model
}

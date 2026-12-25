// Scaled geometry for topic practice. Axes, graph samples and draggable pins use
// the very same transform. The surrounding enamel and brass are in drafting.glb.
import {casework} from '../life/cabinet.js'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
export const blue=0x146be8,sky=0x76c7ff,orange=0xff7825,teal=0x008d83,ink=0x193956,red=0xc84349,sand=0xffc34d,lilac=0x735ada
const {min,max,round,ceil,sin,cos,PI,abs,sqrt}=Math
export const rad=Math.PI/180
export const norm=(p,q=[0,0])=>Math.hypot(p[0]-q[0],p[1]-q[1])
export const between=(p,q,t=.5)=>p.map((a,i)=>a*(1-t)+q[i]*t)
export const color=col=>typeof col==='number'?'#'+col.toString(16).padStart(6,'0'):col
export const hue=col=>col===blue?'#1656ac':col===teal?'#05776f':col===orange?'#b2490c':color(col)
export const clamp=(x,a=0,b=1)=>min(max(x,a),b)
export const row=(a,b,f,n)=>Array.from({length:n+1},(_,i)=>f(a+(b-a)*i/n))
export const arc=(p,r,x=0,y=360,n=84)=>row(x*rad,y*rad,a=>[p[0]+r*cos(a),p[1]+r*sin(a)],n)
export function paintModel(c,b,parent){
 const {T}=c
 const brick=(w,h,d,col,x,y,z,r=.095,base=parent,options={})=>b.mesh(new RoundedBoxGeometry(w,h,d,2,Math.min(w*.43,d*.48,h*.43,r)),col,x,y,z,base,options)
 function tile(s,x,y,z,w=1,h=1,col=blue,size=.47,base=parent,raised=.243){
   const g=b.group(x,y,z,base)
   brick(w,h,raised,col,0,0,raised*.5,.092,g)
   const sig=b.imageSurface(w,h,0,0,raised+.012,g,Math.ceil(w*185));sig.paint(({text})=>text(s,0,0,size,'white','center',680,w*.91))
   return g
 }
 function disc(r,h,col,x,y,z,base=parent){
   const ob=b.rod([x,y,z],[x,y,z+h],r,col,base);return ob
 }
 function rivet(x,y,col=orange,r=.113,z=.167,base=parent){
   const g=b.group(x,y,z,base)
   disc(r*1.254,.043,0xe9f6ff,0,0,-.023,g)
   disc(r,.073,col,0,0,.01,g)
   b.ball(r*.35,0xfff9ef,0,0,.083,g).scale.z=r*.142
   return g
 }
 function line(a,z,col=blue,r=.035,H=.111,base=parent){
    return b.rod([a[0],a[1],H],[z[0],z[1],H],r,col,base)
 }
 function path(list,col=blue,r=.034,H=.117,base=parent){
   if(list.length<2)return null
   if(list.length===2)return line(...list,col,r,H,base)
   const g=new T.BufferGeometry()
   const holes=[],index=[],leg=8,closed=norm(list[0],list.at(-1))<1e-5,nn=list.length-(closed?1:0)
   for(let i=0;i<nn;i++){
    const [x,y]=list[i],p=list[i-1]||list[closed?nn-1:0],q=list[i+1]||list[i]
    const angle=Math.atan2(q[1]-p[1],q[0]-p[0])
    for(let j=0;j<leg;j++){
      const a=j*2*PI/leg,l=r*cos(a)
      holes.push(x-sin(angle)*l,y+cos(angle)*l,H+sin(a)*r)
      if(i<nn-1||closed){
       const A=i*leg+j,B=i*leg+(j+1)%leg,K=(i+1)%nn*leg
       index.push(A,B,K+j,B,K+(j+1)%leg,K+j)
      }
    }
   }
   g.setAttribute('position',new T.Float32BufferAttribute(holes,3));g.setIndex(index);g.computeVertexNormals()
   return b.mesh(g,col,0,0,0,base,{side:T.DoubleSide})
 }
 function region(pts,col=0xbbe9fa,z=.019,t=.038,base=parent,opacity=1){
   const shape=new T.Shape(pts.map(([x,y])=>new T.Vector2(x,y)))
   const g=new T.ExtrudeGeometry(shape,{bevelEnabled:false,depth:t,steps:1})
   return b.mesh(g,col,0,0,z,base,opacity===1?{}:{opacity,transparent:true,depthWrite:false})
 }
 function rim(ps,col=blue,r=.037,z=.11,base=parent){
   return ps.map((p,i)=>line(p,ps[(i+1)%ps.length],col,r,z,base))
 }
 return {brick,tile,rivet,path,region,rim,line,disc}
}
export async function easel(c,subject,configure){
 const {T,root}=c,b=await casework(c,'drafting'),axis=b.group(),sketches=[],traces=[[],[],[]]
 for(const name of ['support','porcelain','trim','rules']){
   const obj=b.piece(name,0,-3.174,0,1,0,axis)
   obj.material.color.multiplyScalar(name==='porcelain'?.822:.794)
   obj.material.metalness=name==='porcelain'?.015:.197
 }
 let visible=0,picked=0,nav,lastKey=''
 const output=document.createElement('output')
 output.className='caseReadout';output.hidden=true
 const report=s=>{output.hidden=!s;output.textContent=s||''}
 c.area.append(output)
 for(let j=0;j<(c.m.unit?3:1);j++){
  const surface=b.group(),layers=traces.map(list=>{const side=b.group(0,0,0,surface);list.push(side);return side})
  const g=paintModel(c,b,layers[0])
  const inkline=b.imageSurface(8.057,5.087,0,0,.011,surface,1180)
  // Grouped drawing commands keep the text vector-sharp without creating a
  // texture per number, tick or label. Coordinates are positive upward.
  const page=[],captions=[]
  let track=null,after=null,choose=null,banner='',baseHint
  const labels=b.imageSurface(8.057,5.087,0,0,.244,surface,1260)
  function script(fn,layer=0,paper=false){(paper?page:captions).push([fn,layer])}
  const txt=(s,x,y,col=ink,size=.328,slot=0,limit=5.3,weight=640,align='center')=>script(p=>p.text(String(s),x,y,size,hue(col),align,weight,limit),slot)
  const dash=(a,z,col=teal,w=.029,slot=1)=>script(p=>{p.ctx.setLineDash([.124,.077]);p.line(a,z,hue(col),w);p.ctx.setLineDash([])},slot,true)
  const print=(s,x,y,col=ink,width=2.71,slot=0,size=.318)=>script(p=>{p.rect(x,y,width,.565,.169,'#f0f6ffff');p.text(s,x,y,size,hue(col),'center',635,width-.144)},slot)
  const arrow=(p,q,col=blue,r=.034,slot=0)=>b.vector([...p,.113],[...q,.113],col,layers[slot],r)
  const grid=(step=.5,origin=[0,0],top=2.302,right=3.776)=>script(p=>{
   for(let i=-11;i<=11;i++){
    const x=origin[0]+i*step,y=origin[1]+i*step
    if(abs(x)<=right)p.line([x,-top],[x,top],'#cadbea',.013)
    if(abs(y)<=top)p.line([-right,y],[right,y],'#cadbea',.013)
   }
  },0,true)
  function apply(idx,flag){
   picked=idx
   for(const [n,item] of layers.entries())item.visible=n===0||n<=idx
   function write(s,cmds){s.paint(p=>{for(const [fn,n] of cmds)if(n===0||n<=idx)fn(p)})}
   write(inkline,page);write(labels,captions)
   choose?.(idx);after?.(idx,flag)
  }
  const style={...g,T,b,txt,print,script,dash,layers,surface,grid,arrow,ctx:c,
   caption:txt=>{banner=txt},touch:fn=>{track=fn},change:fn=>{choose=fn},reflect:fn=>{after=fn}}
  baseHint=configure(style,j,subject)
  nav=baseHint
  if(track){
    b.cursor(labels.face,point=>{const info=track(point.x,point.y);if(typeof info==='string')report(info);c.refresh()})
    labels.face.userData.tip='拖动图中的位置，观察变化'
  }
  surface.visible=j===0
  sketches.push({surface,apply,banner})
 }
 const spots=nav.map(([name,tip],i)=>[traces[i],name,tip])
 return {direct:false,view:[0,.124,1],fit:.955,spots,dispose(){output.remove()},select(index){report(sketches[visible].banner);sketches[visible].apply(index,true)},
   update(q,t,s,{qnum,back}){
    if(lastKey===qnum+'/'+back)return
    lastKey=qnum+'/'+back;visible=qnum
    for(const [i,s] of sketches.entries())s.surface.visible=i===visible
    report(sketches[visible].banner)
    sketches[visible].apply(picked,false)
   }
 }
}

// Labels live in CSS pixels. Normalize for a scaled presentation iframe and
// test both ends of a leader. Never enlarge the whole line into a rectangle:
// it often crosses several other anatomical structures.
export function labelAt(labels,x,y,touch=false){
 let nearest,dist=Infinity,stroke,away=Infinity
 for(let i=labels.length-1;i>=0;i--){
  const o=labels[i]
  if(!o.bounds||o.element.hidden||!o.element.offsetWidth)continue
  const [l,t,r,b]=o.bounds
  if(x>=l&&x<=r&&y>=t&&y<=b)return {exact:o}
  if(o.guide?.hidden===false&&o.arm&&o.element.dataset.direct==='true'){
   const [sx,sy]=o.screen,[dx,dy]=o.arm,px=x-sx,py=y-sy
   const dot=px*px+py*py
   if(dot<(touch?12:8)**2&&dot<dist){nearest=o;dist=dot}
   const progress=(px*dx+py*dy)/(dx*dx+dy*dy)
   if(progress>=0&&progress<=1){
    const err=(px-dx*progress)**2+(py-dy*progress)**2
    if(err<(touch?5:3)**2&&err<away){stroke=o;away=err}
   }
  }
 }
 return {exact:nearest,stroke}
}
// Prefer a specific child over its container. An ancestor drag may still
// belong to that child, e.g. an adjustable vertex on a movable math plot.
// A completely separate object behind it must never start dragging.
export function pathFor(hit){
 const items=[]
 for(let n=hit.object;n;n=n.parent){
  const data=n.userData
  if(data.pick||data.drag||data.adjust||data.lessonNote||data.observe)items.push({data,hit,node:n})
 }
 return items
}
export function directPath(items){
 return items.some(({data})=>!data.fallback&&data.pick||data.drag||data.adjust||data.observe)
}
export function pinTarget(o,T){
 const h={object:o,point:o.getWorldPosition(new T.Vector3())}
 return {hit:true,items:pathFor(h),tag:o}
}
export const tapSlop=e=>e.pointerType==='touch'?10:e.pointerType==='pen'?7:5
// Native button clicks are retained for AT and keyboard use. A press that
// leaves a tag by more than the gesture tolerance is a cancelled tap.
export function connectPin(o,stop,run){
 const el=o.element
 let start=null,moved=false
 el.dataset.direct='true';el.setAttribute('role','button');el.tabIndex=0
 el.onpointerdown=e=>{
  if(e.button!==0)return
  moved=!e.isPrimary||!!start;start=e
  stop()
 }
 el.onpointermove=e=>{
  if(start&&e.pointerId===start.pointerId&&Math.hypot(e.clientX-start.clientX,e.clientY-start.clientY)>=tapSlop(e))moved=true
 }
 el.onpointercancel=()=>{moved=true;start=null}
 el.onpointerleave=()=>{if(start){moved=true;start=null}}
 el.onpointerup=e=>{el.onpointermove(e);start=null}
 el.onclick=el.onkeydown=e=>{
  const key=e.type==='keydown'
  if(key&&e.key!==' '&&e.key!=='Enter')return
  e.preventDefault();e.stopPropagation()
  if(!key&&e.detail&&moved){moved=false;return}
  const r=el.getBoundingClientRect()
  run({clientX:r.left+r.width*.5,clientY:r.top+r.height*.5,pointerType:e.pointerType},key)
 }
}

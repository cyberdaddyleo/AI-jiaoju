// Observation belongs to the picked part, independently of the experiment.
// A teacher can compare two structures without resetting a running model.
const value=x=>typeof x==='function'?x():x
export function observer({box,area,mod,read,camera,T,visible,edit,refresh}){
 const world=box.closest('main')
 let current=null,indicator=null,tip=null,note=null,slot=null,watch=null
 function identify(list,name,detail,select,adjust){
  const targets=[list].flat(Infinity).filter(Boolean)
  const focus={name,detail,select,adjust,pins:targets.map(obj=>obj.element).filter(Boolean)}
  for(const obj of targets)obj.userData.observe=focus
 }
 function target(items){return items.find(item=>item.data.observe)}
 function hideTip(){if(tip)tip.hidden=true}
 function revealable(){
   return (typeof covered==='undefined'||!covered)&&(read()[2]||!/(名称|结构标|标注|物质名)/.test(mod.toggle||''))
 }
 function hint(items,event){
   const item=target(items),part=item?.data.observe
   const name=part?value(part.name):items[0]?.data.partName
   if(!name||!revealable()||item?.hit?.object.element||current?.part===part&&part){hideTip();return false}
   if(!tip){
    tip=document.createElement('span');tip.className='pickTip';tip.setAttribute('aria-hidden','true');area.append(tip)
   }
   if(tip.textContent!==name)tip.textContent=name
   tip.hidden=false
   const r=area.getBoundingClientRect(),x=(event.clientX-r.left)*area.clientWidth/r.width,y=(event.clientY-r.top)*area.clientHeight/r.height
   const w=tip.offsetWidth,h=tip.offsetHeight
   const u=Math.max(4,Math.min(area.clientWidth-w-4,x+14)),v=y-h>12?y-h-9:y+18
   tip.style.transform='translate3d('+Math.round(u)+'px,'+Math.round(v)+'px,0)'
   return true
 }
 function clear(){
   hideTip()
   if(!current)return false
   for(const tag of current.part.pins)tag.classList.remove('pickActive')
   current=null;watch?.disconnect();watch=null
   note?.remove();indicator?.remove();slot?.classList.remove('hasPick')
   note=indicator=slot=null
   return true
 }
 function locate(){
  if(!note)return
  // Keep the stage free for the next tap. The normal observation card is
  // reused when visible. A compact overlay serves short and full-screen views.
  const side=world?.querySelector('.atlasSide:not([hidden])')
  const used=side?.offsetWidth>0&&side.offsetHeight>0&&side.dataset.face!=='hidden'&&side.dataset.face!=='part'?side:null
  if(slot!==used||!note.isConnected){
   slot?.classList.remove('hasPick')
   slot=used;slot?.classList.add('hasPick')
   ;(slot||box).append(note)
   if(slot)slot.scrollTop=0
  }
 }
 function draw(){
  if(!current||!indicator)return
  const {anchor,point}=current
  if(!visible(anchor)||!anchor.parent){clear();return}
  const q=probe.copy(point).applyMatrix4(anchor.matrixWorld).project(camera)
  indicator.hidden=Math.abs(q.x)>1||Math.abs(q.y)>1||Math.abs(q.z)>1
  indicator.style.transform='translate3d('+((q.x+1)*area.clientWidth/2)+'px,'+((1-q.y)*area.clientHeight/2)+'px,0) translate(-50%,-50%)'
 }
 const probe=new T.Vector3()
 function picked(entry,e,report){
  clear()
  const {hit,data}=entry,part=data.observe,anchor=hit.object
  const point=anchor.worldToLocal(hit.point.clone())
  part.select?.(read()[0],hit)
  if(!revealable())return
  const label=value(part.name),copy=value(part.detail),adjust=part.adjust
  if(!label)return
  if(report){report(label,copy);refresh();return}
  current={part,anchor,point,label,state:JSON.stringify(read()[0])}
  for(const tag of part.pins)tag.classList.add('pickActive')
  note=document.createElement('section');note.className='pickNote'
  note.setAttribute('role','status');note.setAttribute('aria-live','polite')
  const heading=document.createElement('div'),title=document.createElement('strong'),close=document.createElement('button')
  title.textContent=label;close.type='button';close.className='pickClose';close.setAttribute('aria-label','关闭结构说明');close.title='关闭说明';close.textContent='×'
  close.onclick=clear;heading.append(title,close);note.append(heading)
  const text=document.createElement('p');text.textContent=copy;note.append(text)
  if(adjust&&edit.enabled){
   const btn=document.createElement('button');btn.type='button';btn.className='pickAdjust'
   btn.textContent=adjust[0]
   btn.onclick=()=>{clear();edit.show(e,adjust.slice(1),[label,copy])}
   heading.insertBefore(btn,close)
  }
  if(!anchor.element){
   indicator=document.createElement('span');indicator.className='pickSpot';indicator.setAttribute('aria-hidden','true');area.append(indicator)
  }
  locate()
  watch=new ResizeObserver(locate);watch.observe(area)
  const side=world?.querySelector('.atlasSide')
  if(side)watch.observe(side)
  refresh()
 }
 function sync(){
  if(current&&(!revealable()||current.label!==value(current.part.name)||current.state!==JSON.stringify(read()[0])))clear()
 }
 return {identify,target,hint,hideTip,clear,draw,picked,sync,dispose(){clear();tip?.remove()}}
}

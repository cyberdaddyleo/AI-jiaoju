import {setupTour} from '../edition/stops.js'
import {indicators} from './indicators.js'
// Visual presentation shared by the standalone lessons and the integrated classroom.
// The book, lesson tables, playback state and export formats remain authoritative.
let miniatures
const src=id=>(miniatures??=JSON.parse(document.getElementById('thumbAtlas')?.textContent||'{}'))[id]
const field=(s,name)=>s.querySelector(name)
const text=(el,v)=>{v=String(v??'');if(el&&el.textContent!==v)el.textContent=v}
const node=(parent,tag,cl,txt='')=>{const n=document.createElement(tag);n.className=cl;if(txt!=='')text(n,txt);parent.append(n);return n}
// Use the exact same offline miniature for a lesson across the shelf, directory and saved decks.
export function illustrateTiles(){
 for(const tile of document.querySelectorAll('#ixGrid [data-act=catalogPick],.mine .deckrow,.mine .favs [data-act=model]')){
  const url=src(tile.dataset.preview||tile.dataset.val)
  if(!url||tile.querySelector('img'))continue
  const thumb=document.createElement('img')
  thumb.className='atlasPreview';thumb.alt='';thumb.decoding='async';thumb.loading='lazy';thumb.src=url;thumb.draggable=false
  tile.querySelector(':scope > svg')?.remove();tile.prepend(thumb)
 }
}
export function shelf(rail){
 if(!rail||rail.dataset.atlas)return
 rail.dataset.atlas=1
 const list=rail.querySelector('#modelList')
 if(!list)return
 function enhance(){
  for(const b of list.querySelectorAll('[data-act=model]:not([data-album])')){
   const id=b.dataset.val,m=models[id],title=b.querySelector('span')
   if(!m||!title)continue
   const art=src(id)
   b.setAttribute('aria-label',m.name)
   b.dataset.album='object'
   if(!art)continue
   b.querySelector('svg')?.remove()
   const image=document.createElement('img')
   if(b!==list.querySelector('[data-act=model]')&&!b.classList.contains('chosen'))image.loading='lazy'
   image.src=art;image.alt='';image.decoding='async';image.draggable=false
   const frame=document.createElement('i');frame.className='atlasMini'
   frame.append(image);b.prepend(frame)
   const caption=title.textContent
   title.textContent=''
   node(title,'b','atlasCaption',caption)
   node(title,'small','atlasMeta',[m.level,m.reason?m.module:m.group].filter(Boolean).join(' · '))
   b.title=caption
  }
 }
 enhance();new MutationObserver(enhance).observe(list,{childList:true})
 if(typeof ResizeObserver==='function'){
   const ro=new ResizeObserver(()=>{if(!rail.isConnected){ro.disconnect();return}if(!filter)revealSelected(list)})
   ro.observe(list)
 }
 const trigger=rail.querySelector('.libraryName')
 if(trigger){
  const wrap=rail.querySelector('#switcher')
  const toggle=document.createElement('button');toggle.type='button';toggle.className='atlasSection'
  trigger.insertBefore(toggle,trigger.lastElementChild)
  toggle.title='展开或收起分类'
  const open=v=>{rail.classList.toggle('pickSection',v);toggle.setAttribute('aria-expanded',String(v))}
  wrap.addEventListener('click',e=>{
   if(e.target.closest('.atlasAll')){shelfAll=true;filter='';refreshMenu(true)}
  })
  const sync=()=>{
   toggle.innerHTML=esc(field(wrap,'.domain button.selected')?.textContent.trim()||'全部分类')+ico('ChevronDown',16)
   open(false)
  }
  sync()
  toggle.onclick=()=>open(!rail.classList.contains('pickSection'))
  new MutationObserver(sync).observe(wrap,{childList:true})
  rail.addEventListener('keydown',e=>{if(e.key==='Escape'&&rail.classList.contains('pickSection')){e.preventDefault();e.stopPropagation();open(false);toggle.focus()}})
  rail.addEventListener('focusout',e=>{if(e.relatedTarget&&!rail.contains(e.relatedTarget))open(false)})
  rail.addEventListener('pointerdown',e=>{if(!e.target.closest('.atlasSection,.domain'))open(false)})
 }
}
// Selected labels are purely a view on the existing input elements, including
// externally loaded saved scenes and settings from the inline model editor.
function segment(controls){
 const bindings=[]
 for(const sel of controls.querySelectorAll('select[data-param]')){
  const isCell=m.id==='cellMap'&&sel.dataset.param==='type'
  if(sel.options.length!==2||(!isCell&&[...sel.options].some(x=>[...x.textContent].length>4)))continue
  const outer=sel.parentNode
  const seg=node(outer.parentNode,'div','atlasPair');seg.setAttribute('role','group')
  seg.setAttribute('aria-label',sel.getAttribute('aria-label')||'选择')
  outer.hidden=true;outer.classList.add('atlasNative')
  const vals=[...sel.options].map(o=>{
   const b=node(seg,'button','',isCell?(o.value==='0'?'植物细胞':'动物细胞'):o.textContent)
   b.type='button';b.title=o.textContent
   b.onclick=()=>{
    if(sel.value===o.value)return
    sel.value=o.value
    // Lesson inputs listen for input. Deliver the same pair as a real select.
    sel.dispatchEvent(new Event('input',{bubbles:true}))
    sel.dispatchEvent(new Event('change',{bubbles:true}))
   }
   return [b,o.value]
  })
  bindings.push(()=>{for(const [b,v] of vals){const a=String(sel.value===v);if(b.getAttribute('aria-pressed')!==a)b.setAttribute('aria-pressed',a)}})
 }
 return ()=>bindings.forEach(f=>f())
}
function createCard(main,k){
 const card=node(main,'section','atlasSide')
 let specimen=!!m.gallery||k==='bio'&&['cellMap','waterCell'].includes(m.id)
 const header=node(card,'div','atlasHeading')
 header.innerHTML=ico(specimen?'aMicro':k==='geo'?'vOrbit':k==='phy'?'Table2':'vBook',21)
 node(header,'strong','',specimen?'结构观察':m.id==='waterBalance'?'流域收支':k==='zh'?'阅读提示':k==='en'?'表达提示':'观察要点')
 const detail=node(card,'div','atlasContent')
 if(specimen){detail.setAttribute('aria-live','polite');detail.setAttribute('aria-atomic','true')}
 const set=key=>card.dataset.face=key
 let key='',nodes=[],last='',line=null,updateFigure
 const prompt=base.ask||m.question||m.steps?.[0]||''
 function rebuild(kind){
  key=kind;set(key);detail.replaceChildren();nodes=[];last=''
  if(kind==='part'){
   const media=node(detail,'button','atlasFigure');nodes.push(node(media,'img',''),node(detail,'strong','atlasName'),node(detail,'p','atlasDescription'));nodes[0].alt=''
   media.type='button';media.dataset.ui='inspect'
   const tip=node(media,'span','inspectHint');tip.innerHTML=ico('aLoupe',17)
   node(tip,'span','','单独观察')
  }else if(kind==='hidden'){
   node(detail,'p','atlasQuestion',m.id==='cellMap'?'试着找出细胞核、细胞膜和线粒体，再打开名称核对。':prompt)
  }else{
   const metrics=node(detail,'div','atlasValues')
   line=node(detail,'p','atlasQuestion',prompt)
   if(!prompt)line.hidden=true
   if(kind==='budget')for(const [name,value,tone] of [['降水','rain','#1372ec'],['蒸散发','e','#ec8734'],['径流','q','#0ba2a5']]){
    const row=node(metrics,'div','atlasFlow');node(row,'span','',name)
    const mark=node(node(row,'div','atlasBar'),'i','');mark.style.background=tone
    nodes.push([value,mark,node(row,'b','')])
   }
   if(kind==='budget')nodes.push(node(metrics,'div','atlasBalance'))
   if(kind==='lever')for(const [name,col] of [['左侧力矩','#1b70ee'],['右侧力矩','#ef8228']]){
    const row=node(metrics,'div','atlasFlow');node(row,'span','',name)
    const mark=node(node(row,'div','atlasBar'),'i','');mark.style.background=col
    nodes.push([mark,node(row,'b','')])
   }
   if(kind==='read'){nodes.push(metrics);updateFigure=indicators(card,metrics)}
  }
 }
 function update(active){
  const part=active?.specimen?.()
  if(typeof covered!=='undefined'&&covered){if(key!=='hidden')rebuild('hidden');return}
  const kind=part?(part.show?'part':'hidden'):m.id==='waterBalance'?'budget':m.id==='lever'?'lever':'read'
  if(kind!==key)rebuild(kind)
  if(part){
   const select=field(main,'select[data-param=focus]')
   const code=part.key||(part.group?'a':'p')+'Part'+(part.group&&part.index>3?part.index-3:part.index)
   if(part.gallery){
    card.classList.add('ivDetail')
    const meter=field(detail,'.ivMeter')||node(detail,'div','ivMeter')
    const rows=part.reading
    if(meter.hidden!==(!part.show||!rows.length))meter.hidden=!part.show||!rows.length
    if(!meter.hidden){
     for(let i=0;i<rows.length;i++){
      const [label,x,unit]=rows[i],span=meter.children[i]||node(meter,'span','ivValue')
      if(!span.firstChild){node(span,'span','');node(span,'b','')}
      text(span.firstChild,label+' ');text(span.lastChild,x+(unit?' '+unit:''))
     }
     while(meter.childElementCount>rows.length)meter.lastElementChild.remove()
    }
   }
   const signature=code+'|'+part.name+'|'+Number(!!part.inspecting)+'|'+Number(!!part.show)
   if(last===signature)return
   if(select)for(const [i,opt] of [...select.options].entries()){
    opt.disabled=opt.hidden=i>=part.options.length
    text(opt,part.show&&part.options[i]?part.options[i]:'结构 '+(i+1))
   }
   last=signature
   if(kind==='part'){
    const [im,name,about]=nodes
    const art=src(code)||src(code.replace(/-v[0-9]+-p/,'-p'))||src(m.id)
    im.parentElement.hidden=!art
    if(art)im.src=art;else im.removeAttribute('src')
    im.alt=part.name
    text(name,part.name);text(about,part.note)
    if(part.inspectable){
     const btn=im.parentElement
     btn.title=part.inspecting?(m.gallery?'返回完整模型':'返回完整细胞'):'单独观察'+part.name
     btn.setAttribute('aria-label',btn.title)
     btn.setAttribute('aria-pressed',String(part.inspecting))
    }
    card.style.setProperty('--spec',part.tone)
   }
   return
  }
  if(kind==='budget'){
   for(const [name,bar,v] of nodes.slice(0,3)){
    bar.style.width=p[name]/15+'%';text(v,p[name]+' mm')
   }
   const d=p.rain-p.e-p.q
   text(nodes[3],'储水变化　'+(d>0?'+':'')+d+' mm')
   return
  }
  if(kind==='lever'){
   const a=p.l*p.a*.01,b=p.r*p.b*.01
   for(const [i,num] of [a,b].entries()){
    const [bar,v]=nodes[i];bar.style.width=100*num/Math.max(a,b,.01)+'%';text(v,num.toFixed(2)+' N·m')
   }
   return
  }
  updateFigure?.()
  const read=main.querySelectorAll('#read .value')
  const out=nodes[0];let i=0
  for(const el of read){
    if(i===3)break
    const value=el.querySelector('strong')?.textContent
    const label=el.querySelector('span')?.textContent
    if(!show&&m.id==='independent'&&label==='选中基因型')continue
    if(!value||!label||value.length>23||label.length>13||(!show&&value.length>10))continue
    let row=out.children[i]
    if(!row){row=node(out,'div','atlasRow');node(row,'span','');node(row,'b','')}
    text(row.children[0],label);text(row.children[1],value)
    i++
  }
  while(out.children.length>i)out.lastChild.remove()
  card.classList.toggle('noRead',!i)
 }
 return {card,update}
}
export function arrange(main,k,ico){
 const ctl=main.querySelector('.controls'),world=main.querySelector('.vWorld')
 if(!ctl||!world||m.unit||m.reason||m.id==='customAI')return
 const sync=segment(ctl)
 const {card,update}=m.tour?setupTour(main,ctl,world,{src,field,node,text}):createCard(main,k)
 let prevSize=''
 const layout=()=>{
  if(!main.isConnected)return
  const y=ctl.offsetTop+ctl.offsetHeight+parseFloat(getComputedStyle(main).getPropertyValue('--gutter')||'12')
  const room=world.clientHeight-y-14
  const font=parseFloat(getComputedStyle(card).fontSize)||14
  // Narrow projectors wrap long part names and readouts to additional lines.
  // Measure the fixed control column even while the detail panel is hidden.
  const width=ctl.clientWidth
  const sig=[y,room,font,width].join()
  if(prevSize===sig)return
  prevSize=sig
  card.style.top=y+'px';card.style.maxHeight=Math.max(0,room)+'px'
  const lines=room/font,narrow=width>0&&width<font*17.5
  card.classList.toggle('tiny',lines<12.65)
  card.classList.toggle('compact',lines<(m.gallery?(narrow?25.3:22.6):20.6))
  card.classList.toggle('short',lines<(m.gallery?(narrow?20.65:18.7):16))
  card.hidden=room<Math.min(120,8.6*font)
  card.style.setProperty('--free',Math.max(0,room)+'px')
 }
 const ro=new ResizeObserver(layout);ro.observe(ctl);ro.observe(world)
 const actions=main.querySelector('.vActions')
 const decorate=()=>{
  const names={'上一步':'ChevronLeft','下一步':'ChevronRight','下一部件':'ChevronRight','分层 / 复原':'vStack','切换细胞':'swapCell','细胞图解':'vBook','地形图解':'vBook','地形雨图解':'vBook','调平右侧':'vBalance','经纬网':'aGrid','昼夜明暗':'aDay','翻转题卡':'vReset','下一题':'ChevronRight'}
  for(const b of actions.children){
   const name=b.textContent
   if(!names[name]||b.dataset.caption)continue
   b.dataset.caption=name;b.title=name;b.setAttribute('aria-label',name)
   b.innerHTML=ico(names[name],18)+'<span>'+esc(name)+'</span>'
  }
 }
 decorate();const watch=new MutationObserver(decorate);watch.observe(actions,{childList:true})
 layout()
 return {update(active){sync();update(active)},dispose(){ro.disconnect();watch.disconnect()}}
}

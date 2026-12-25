// The controls on a model share the lesson's actual parameters, including ranges,
// rounding and interdependent values. No parameter state is saved in this panel.
export function makeEditor({box,area,mod,read,params,explain}){
 const options=(mod.params||[]).filter(q=>!q.hidden&&(q.options?.length||Number.isFinite(q.min)&&Number.isFinite(q.max)&&q.step>0))
 const enabled=!!options.length&&!mod.unit&&!mod.reason
 const byKey=k=>options.find(q=>q.key===k)
 const clamp=(v,a,b)=>Math.max(a,Math.min(v,b))
 let panel,rows=[],anchor=null,feedback,timer=0,ts=0,readTitle=null
 const element=(tag,cls,parent,txt='')=>{
  const x=document.createElement(tag);x.className=cls;x.textContent=txt;parent.append(x);return x
 }
 function button(parent,name,txt,fn){
  const x=element('button','',parent,txt);x.type='button';x.setAttribute('aria-label',name);x.title=name;x.onclick=fn;return x
 }
 function place(){
  if(!panel)return
  const r=area.getBoundingClientRect(),b=box.getBoundingClientRect()
  const w=panel.offsetWidth,h=panel.offsetHeight,top=r.top-b.top,left=r.left-b.left
  const x=left+r.width*anchor.x,y=top+r.height*anchor.y
  const beside=x+32+w<r.right-b.left?x+26:x-w-26
  const stack=r.width<w*1.65
  let a=stack?(r.width-w)/2:beside
  let t=stack?(anchor.y<.52?y+40:y-40-h):y-h*.43
  if(panel.classList.contains('vLeverEdit')){
   const compact=r.width<2.45*w
   a=compact?left+(r.width-w)/2:left+(anchor.x<.5?.184:.816)*r.width-w/2
   t=Math.min(top+r.height/2+Math.min(r.width*.134,r.height*.24),b.height-h-(compact?103:66))
   if(t<top+r.height*.46){
    a=anchor.x<.5?r.right-b.left-w-12:12
    t=top+r.height*.54-h/2
   }
  }
  panel.style.left=clamp(a,left+7,r.right-b.left-w-7)+'px'
  panel.style.top=clamp(t,Math.min(top,56),b.height-h-14)+'px'
 }
 function hide(){
  if(!panel)return
  panel.remove();panel=null;rows=[];anchor=null;readTitle=null
  document.removeEventListener('pointerdown',outside,true)
 }
 function outside(ev){if(!panel?.contains(ev.target))hide()}
 function silent(){clearTimeout(timer);feedback?.remove();feedback=null}
 function sync(){
  if(!panel)return
  readTitle?.()
  const q=read()[0]
  for(const row of rows){
   const {field:f,num,slide,less,more,sel,units}=row,v=q[f.key]
   if(sel){
    if(f.key==='focus'&&mod.id==='cellMap'){
      const parts=box.closest('main')?.querySelector('select[data-param=focus]')
      if(parts)for(const [i,opt] of [...sel.options].entries()){
        const choice=parts.options[i]
        if(!choice)continue
        if(opt.textContent!==choice.textContent)opt.textContent=choice.textContent
        opt.disabled=opt.hidden=choice.disabled
      }
    }
    sel.value=String(v);continue
   }
   if(num.value!==String(v))num.value=v
   if(units)units.textContent=f.unit||''
   if(slide){slide.value=v;slide.style.setProperty('--pct',(100*(v-f.min)/(f.max-f.min)||0)+'%')}
   less.disabled=v<=f.min;more.disabled=v>=f.max
  }
 }
 function adjust(field){
  const key=field.key,row={field},wrap=element('div','vTuneRow',panel)
  const line=element('div','vTuneLine',wrap)
  const title=field.label||key
  element('span','vTuneLabel',line,title)
  const put=v=>{params({[key]:v});sync()}
  if(field.options){
   const sel=row.sel=element('select','',line)
   for(const [id,name] of field.options)sel.add(new Option(name,id))
   sel.setAttribute('aria-label',title);sel.dataset.tune=key
   sel.onchange=()=>put(Number(sel.value))
  }else{
   const group=element('div','vTuneNum',line)
   const step=n=>()=>put(read()[0][key]+n*field.step)
   row.less=button(group,'减少'+title,'−',step(-1))
   const val=element('label','vTuneValue',group)
   const num=row.num=element('input','',val)
   num.type='number';num.min=field.min;num.max=field.max;num.step=field.step;num.value=read()[0][key]
   num.setAttribute('aria-label',title);num.dataset.tune=key
   num.onfocus=()=>num.select()
   num.onchange=()=>{if(num.value!==''&&Number.isFinite(+num.value))put(+num.value);sync()}
   num.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();num.blur()}}
   row.units=element('span','',val)
   row.more=button(group,'增加'+title,'+',step(1))
   if(field.type!=='stepper'){
    const slide=row.slide=element('input','vTuneRange',wrap)
    slide.type='range';slide.min=field.min;slide.max=field.max;slide.step=field.step
    slide.dataset.slide=key;slide.setAttribute('aria-label',title+'滑块')
    slide.oninput=()=>put(+slide.value)
   }
  }
  rows.push(row)
 }
 function show(e,keys,info){
  hide();silent()
  if(!enabled){if(info)explain(...info.map(a=>typeof a==='function'?a():a));return false}
  explain()
  let chosen=[keys].flat().map(byKey).filter(Boolean)
  if(!chosen.length)chosen=options
  const r=area.getBoundingClientRect()
  anchor={x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height}
  const readName=typeof info?.[0]==='function'?info[0]:null
  const fallback=chosen[0].section||mod.name
  const name=(readName?readName():info?.[0])||fallback
  panel=element('section','vTune',box)
  panel.setAttribute('role','group');panel.setAttribute('aria-label',name+' · 模型调节')
  panel.style.maxWidth=Math.max(164,r.width-18)+'px'
  panel.style.maxHeight=Math.max(112,box.clientHeight-80)+'px'
  const isHook=mod.id==='lever'&&chosen.length===2
  if(isHook)panel.classList.add('vLeverEdit')
  if(chosen[0].color==='orange')panel.classList.add('orange')
  const title=element('div','vTuneHead',panel)
  const heading=element('strong','',title,name)
  if(readName)readTitle=()=>{
   const text=readName()||fallback
   if(heading.textContent!==text){heading.textContent=text;panel.setAttribute('aria-label',text+' · 模型调节')}
  }
  if(isHook)element('small','',title,'每个钩码 1 N')
  button(title,'关闭调节','×',hide)
  for(const f of chosen)adjust(f)
  const copy=typeof info?.[1]==='function'?info[1]():info?.[1]
  if(!isHook&&copy)element('p','',panel,copy)
  sync();place()
  document.addEventListener('pointerdown',outside,true)
  return true
 }
 function flash(prev,e){
  if(!enabled||panel)return
  const state=read()[0],changed=options.filter(f=>state[f.key]!==prev[f.key])
  if(!changed.length)return
  const now=performance.now()
  if(!feedback){
   feedback=element('div','vDelta',box);feedback.setAttribute('role','status')
  }
  feedback.textContent=changed.slice(0,2).map(f=>paramName(f)+'  '+textVal(f,state[f.key])).join('　')
  if(now-ts>200||!feedback.style.left){
   const r=area.getBoundingClientRect(),b=box.getBoundingClientRect()
   feedback.style.maxWidth=r.width-16+'px'
   feedback.style.left=clamp(e.clientX-b.left-feedback.offsetWidth/2,8,r.right-b.left-feedback.offsetWidth-8)+'px'
   feedback.style.top=clamp(e.clientY-b.top-79,50,b.height-85)+'px'
  }
  ts=now;clearTimeout(timer);timer=setTimeout(silent,1150)
 }
 function dismiss(){const open=!!panel;hide();silent();return open}
 return {enabled,dismiss,show,flash,sync}
}


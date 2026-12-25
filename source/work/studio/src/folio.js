// A reconstruction and a question share the lesson's original state. Keep text
// live for the projector, touch controls and screen readers at any resolution.
const tag=(host,name,style,copy)=>{
 const n=document.createElement(name);n.className=style
 if(copy!==undefined)n.textContent=copy
 if(name==='button')n.type='button'
 host.appendChild(n);return n
}
const letter=i=>'ABCDEFG'[i]
const two=n=>String(n).padStart(2,'0')
function button(host,s,action,style=''){
 const n=tag(host,'button',style,s)
 if(typeof action==='string')n.dataset.ui=action
 else n.onclick=action
 return n
}
// A teaching model can supply named inspection zones or a working demonstration.
// The selected item is illuminated in place, without perturbing the scale of a
// diagram or moving a vertex away from its label.
function examine(c,model,world){
 const spots=model.spots||[],{T,root,refresh,area}=c
 const wrap=tag(world,'div','caseCaption'),notes=tag(wrap,'div','caseTopics')
 const line=tag(wrap,'div','caseHint')
 line.setAttribute('aria-live','polite')
 const prev=tag(line,'span','casePin');prev.innerHTML=ico('aLoupe',17)
 const desc=tag(line,'span','',model.hint||'')
 let current=-1,tween=0,clean=null
 const clear=()=>{cancelAnimationFrame(tween);clean?.();clean=null}
 const pulse=object=>{
   clear()
   const materials=new Set()
   for(const ob of [object].flat())ob?.traverseVisible(o=>{
     for(const mat of [o.material].flat())if(mat?.emissive)materials.add(mat)
   })
   const saved=[...materials].map(mat=>[mat,mat.emissive.clone(),mat.emissiveIntensity])
   const start=performance.now(),color=new T.Color(model.shine||'#ffb420')
   clean=()=>{for(const [mat,col,i] of saved){mat.emissive.copy(col);mat.emissiveIntensity=i}}
   function glow(now){
    const k=Math.max(0,1-(now-start)/1050)
    if(!k){clear();refresh();return}
    for(const [mat,col] of saved){
     mat.emissive.r=col.r+color.r*k*.38;mat.emissive.g=col.g+color.g*k*.38;mat.emissive.b=col.b+color.b*k*.38}
    refresh();tween=requestAnimationFrame(glow)
   }
   if(!matchMedia('(prefers-reduced-motion: reduce)').matches)tween=requestAnimationFrame(glow)
 }
 function report(name,note){
   if(!name)return
   desc.textContent=note&&!note.startsWith(name)?name+'　'+note:note||name
   wrap.hidden=false
 }
 function readPin(o){
   // A label may belong to a group, may itself describe the current
   // step, or may be one of several independently addressable structures.
   // Do not fall through to the root's "next" action on a caption tap.
   const name=o.element.textContent.trim()
   const candidates=spots.map(([,key,note],i)=>[key===name?3:key.length>=2&&name.startsWith(key)?2:name.length>=2&&note?.includes(name)?1:0,i])
   const best=candidates.sort((a,b)=>b[0]-a[0])
   if(best[0]?.[0]&&best[0][0]>best[1]?.[0]&&best[0][1]!==current)visit(best[0][1])
   report(name,spots[current]?.[2]||model.hint)
 }
 function visit(i,manual=true){
   if(i<0||i>=spots.length)return
   const [object,name,note,action]=spots[i]
   current=i
   desc.textContent=note||model.hint||name
   for(const [j,b] of [...notes.children].entries())b.setAttribute('aria-pressed',String(i===j))
   if(manual){
     if(typeof action==='function')action()
     model.select?.(i);pulse(object);refresh()
   }
 }
 spots.forEach(([objects,name,note],i)=>{
   const bt=button(notes,name,()=>visit(i));bt.title=note||name
   for(const o of [objects].flat()){
     if(model.direct===false||!o||o.userData.pick||o.userData.drag||o.userData.adjust)continue
     o.userData.tip='观察'+name;o.userData.pick=()=>visit(i)
   }
 })
 if(spots.length){
   visit(0,false)
   root.userData.pick=()=>visit((current+1)%spots.length)
   root.userData.tip='观察下一处'
 }else{notes.hidden=true;wrap.hidden=!model.hint}
 function key(e){
  if(e.target.tagName!=='CANVAS'||!spots.length)return
  if(e.key==='Enter'||e.key===' '){e.stopPropagation();e.preventDefault();visit((current+1)%spots.length)}
 }
 area.addEventListener('keydown',key,true)
 return {visit,readPin,report,dispose(){area.removeEventListener('keydown',key,true);wrap.remove();clear()}}
}
export async function folio(c,exhibit){
 const {m,base,area,params,refresh,subject}=c,world=area.parentElement
 const model=await exhibit(c)
 if(!model)return null
 const rows=m.reviewRows,state=()=>document.getElementById('reasonStage')?.state
 world.classList.add('folio');world.dataset.day=model.season||'bright'
 const tour=examine(c,model,world)
 const panel=tag(world,'section','casePanel'),top=tag(panel,'div','caseTop')
 const section=tag(top,'strong','caseType')
 const mark=tag(top,'span','caseProgress')
 const page=tag(panel,'div','casePage')
 const foot=tag(panel,'div','caseFoot')
 panel.setAttribute('aria-label',m.reason?'课堂辨析':'专题专练')
 const toggle=button(world.querySelector('.vTools'),'',()=>{
   const open=world.classList.toggle('onlyScene')
   toggle.setAttribute('aria-expanded',String(!open))
   toggle.title=open?'展开题目':'收起题目'
   toggle.lastChild.textContent=open?'答题':'看全景'
   toggle.setAttribute('aria-label',toggle.title)
   panel.inert=open
 },'uBtn caseToggle')
 toggle.innerHTML=ico('vBook',18)+'<span>看全景</span>'
 toggle.title='收起题目';toggle.setAttribute('aria-label',toggle.title);toggle.setAttribute('aria-expanded','true')
 let active={...c.p},order=[],qnum=0,choice=-1,back=false,old=null,shown=null,answer,question,choices=[],why
 const fit=new ResizeObserver(()=>{if(panel.offsetHeight>0)world.style.setProperty('--actual-h',panel.offsetHeight+'px')})
 fit.observe(panel)
 const flip=button(foot,'查看解析','extra-0','caseCheck')
 const next=rows?button(foot,'下一题','extra-1','caseNext'):null
 let tries=null
 const set=(i)=>{if(i!==qnum)params({line:i,reveal:0})}
 if(rows){
   for(let i=0;i<rows.length;i++){
     const b=button(mark,two(i+1),()=>set(i));b.title='第 '+(i+1)+' 题'
   }
 }else{
   tries=button(mark,'重新作答',()=>{back=false;state().choice=-1;state().open=false;state().key=false;lessonReason();update(active);refresh()},'caseAgain')
   tries.title='清除个人选择，保留课堂票数'
 }
 function pick(i){
   back=false
   if(rows){
    const v=order[i]+1,key='r'+qnum;params({[key]:active[key]===v?0:v,reveal:0})
   }else{
    document.querySelector('[data-reason="pick'+i+'"]')?.click()
    update(active)
   }
   refresh()
 }
 function render(){
   const v=active.variant===1
   section.textContent=back?'参考解析':m.reason?'课堂辨析':v?'反向推理':active.variant===2?'配对挑战':'情境配对'
   if(tries)tries.hidden=choice===-1&&!back
   if(rows)for(const [j,b] of [...mark.children].entries()){
     const filled=!!active['r'+j]
     b.setAttribute('aria-current',String(qnum===j));b.classList.toggle('filled',filled)
     b.setAttribute('aria-label','第 '+(j+1)+' 题'+(filled?'，已作答':''))
   }
   const signature=JSON.stringify([question,choices,answer,back,qnum])
   const correct=choice===answer,selected=choice>=0
   if(signature!==shown){
     const prior=page.scrollTop;shown=signature
     page.replaceChildren()
     page.classList.toggle('answer',back)
     page.classList.toggle('dense',question.length+choices.join('').length>102)
     if(back){
       const box=tag(page,'div','caseResult'+(selected&&!correct?' miss':''))
       box.setAttribute('role','status')
       tag(box,'small','',!selected?'参考答案':correct?'判断正确':'已选 '+letter(choice)+'，再看依据')
       tag(box,'strong','',letter(answer)+'　'+choices[answer])
       tag(page,'p','caseWhy',why||m.formula)
       if(m.transfer){tag(page,'b','caseExtend','换个角度');tag(page,'p','caseMore',m.transfer)}
     }else{
       const head=tag(page,'h2','caseQuestion',question)
       head.setAttribute('aria-live','polite')
       const opts=tag(page,'div','caseOptions')
       opts.setAttribute('role','group');opts.setAttribute('aria-label','选择答案')
       choices.forEach((label,i)=>{
         const b=button(opts,undefined,()=>pick(i))
         tag(b,'b','',letter(i));tag(b,'span','',label)
       })
     }
     if(prior)page.scrollTop=0
   }
   for(const [j,b] of [...page.querySelectorAll('.caseOptions button')].entries())b.setAttribute('aria-pressed',String(choice===j))
   const caption=back?'返回题目':selected?'核对答案':'查看解析'
   if(flip.textContent!==caption)flip.textContent=caption
   if(next)next.textContent=qnum+1===rows.length?'第一题':'下一题'
 }
 function turn(){
   back=!back
   if(rows)params({reveal:+back})
   else{state().open=back;lessonReason()}
   render();refresh()
 }
 function update(q,t,show){
   const prev=qnum
   if(rows){
    qnum=q.line;order=m.reviewOrder(q);const v=+(q.variant===1)
    question=rows[qnum][v];choices=order.map(i=>rows[i][1-v]);answer=order.indexOf(qnum);choice=order.indexOf(q['r'+qnum]-1);why=rows[qnum][2]
    back=!!q.reveal
   }else{
    const s=state()
    if(!s)return
    question=base.ask||m.question;choices=s.flip?[m.no,m.yes]:[m.yes,m.no];answer=+s.flip;why=m.why
    if(s!==old||choice!==s.choice||back!==s.open){if(back&&choice!==s.choice)shown=null;back=!!s.open}
    choice=s.choice;old=s
   }
   active={...q}
   if(prev!==qnum&&model.indexed)tour.visit(qnum%model.spots.length)
   render()
   model.update?.(q,t,show,{qnum,back,choice,answer})
 }
 return {...model,hint:'',readPin:tour.readPin,report:tour.report,update,dispose(){fit.disconnect();tour.dispose();toggle.remove();panel.remove();world.classList.remove('folio','onlyScene');model.dispose?.()},
   actions:[{name:'查看解析',inline:true,run:turn},...(rows?[{name:'下一题',inline:true,run:()=>set((qnum+1)%rows.length)}]:[])]}
}

import {fitCaption} from './caption.js'
import {glyph} from './voice.js'
const plain=s=>s.replace(/\|/g,'')
const counter=n=>String(n).padStart(2,'0')
const mask=(i,q)=>q.variant>0&&!(q.open&(1<<i))
const button=(k,label,g='',short=false)=>'<button type="button" data-read="'+k+'" aria-label="'+esc(label)+'" title="'+esc(label)+'">'+(g?glyph(g):'')+(short?'':'<span>'+esc(label)+'</span>')+'</button>'
function mark(row,i,q,show){
 const words=row[0].split('|')
 if(q.variant===2&&mask(i,q))return '<span class="inkEmpty">请复述第 '+(i+1)+' 句</span>'
 return words.map((part,j)=>{
  if(j%2===0)return esc(part)
  return mask(i,q)?'<em class="inkMiss">'+Array.from(part).map(()=>'□').join('')+'</em>':show?'<em>'+esc(part)+'</em>':esc(part)
 }).join('')
}
function orderOf(n,i){
 let a=Array.from({length:n},(_,i)=>i)
 if(n>=4)a=[...a.filter(v=>v%2===1),...a.filter(v=>v%2===0).reverse()];else a=[1,2,0]
 if(i===1)a.reverse();if(i===2)a.push(a.shift())
 if(a.every((v,j)=>v===j))a.push(a.shift())
 return a
}
export function readingPlayer(main,pict){
 const entry=m,book=entry.readingSet,rows=entry.artRows,tasks=entry.artTasks
 const custom=!!base.material,poem=entry.kind==='poem',arrange=entry.kind==='tiles'
 const n=(rows||tasks).length
 const voice=!custom&&book.voice?.length===n?book.voice:null
 const el=s=>main.querySelector(s)
 const find=k=>el('[data-read="'+k+'"]')
 const world=el('.vWorld'),aside=el('.controls')
 const at=()=>tasks?p.variant:p.line
 const description=tasks?'场景练习':poem?'诗句精读':'原文精读'
 main.classList.add('hasReading')
 if(tasks)main.classList.add('hasPuzzles')
 main.dataset.story=custom?'study':book.season
 const heading=entry.name.split(' · ')
 el('.uHead h1').textContent=custom||base.title&&entry.name!==base.title?base.title:book.title
 el('.uHead small').textContent=custom?base.material.by||'自选篇目':[book.by,heading.length>1&&!tasks&&heading[1]!==book.title?heading[1]:''].filter(Boolean).join('   ·   ')
 const cap=el('.controlName [data-ui=fold] span')
 if(cap)cap.textContent=description
 el('.controlName').title='展开或收起'+description
 const opener=el('.uKnob')
 if(opener){opener.querySelector('span').textContent=tasks?'作答':'原文';opener.title=description;opener.setAttribute('aria-label',description)}
 if(!custom){
  const toolbar=el('.vTools')
  toolbar.insertAdjacentHTML('afterbegin',button('icons','景物标记','reveal',true)+'<i></i>')
 }
 const variants=tasks?tasks.map((d,j)=>'第 '+(j+1)+' 题'):['精读','遮词',poem?'背诵':'复述']
 aside.insertAdjacentHTML('beforeend','<section class="inkStudy"><div class="inkStyles" role="group" aria-label="活动方式">'+variants.map((x,i)=>button('mode'+i,x)).join('')+'</div><div class="inkScroll">'+
  (tasks?'<div class="inkTask"></div>':'<div class="inkText">'+rows.map((v,i)=>'<button data-read="row'+i+'" type="button"><b>'+counter(i+1)+'</b><span></span></button>').join('')+'</div>')+
  '<div class="inkNote"></div></div><div class="inkFoot">'+(tasks?button('retry','重做','repeat')+button('check','核对','check'):
     button('hint','批注','book')+button('expose','揭晓','reveal')+button('rate','慢读','speak'))+'</div></section>')
 const tools='<div class="inkCommands">'+button('prev',tasks?'上一题':'上一句','prev',true)+(tasks?button('solve','开始作答','book'):button('play','连读','play'))+button('next',tasks?'下一题':'下一句','next',true)+'</div>'
 world.insertAdjacentHTML('beforeend','<section class="inkBar" aria-label="场景进度"><div class="inkIndicator"><b></b><small></small></div><button type="button" class="inkQuote" data-read="quote"><span></span><small></small></button>'+tools+'</section>')
 const note=el('.inkNote'),status=el('.inkIndicator'),quote=el('.inkQuote'),list=el('.inkScroll')
 const adjust=fitCaption(quote)
 const cueRows=[...main.querySelectorAll('.inkText button')]
 let index=-1,signature='',active=true,generation=0,seq=false,speed=1,playing=false,timer,usingSynth=false,hiddenPins=false
 const audio=new Audio();audio.preload='metadata';audio.setAttribute('playsinline','')
 function paintPlay(){
  if(tasks)return
  const text=playing?'暂停':seq?'继续':'连读'
  const b=find('play');if(!b)return;b.innerHTML=glyph(playing?'pause':'play')+'<span>'+text+'</span>'
  b.title=text==='连读'?'从当前句连续朗读':text;b.setAttribute('aria-label',b.title)
  main.classList.toggle('inkSpeaking',playing)
 }
 function stop(reset=true){
  clearTimeout(timer);generation++
  if(reset){seq=false;audio.removeAttribute('src')}
  audio.onended=audio.onerror=null;audio.pause();playing=false
  if(usingSynth){stopTone();usingSynth=false}
  paintPlay()
 }
 function jump(i){
  i=(i+n)%n
  if(tasks)change({...entry.presets[i][1]})
  else change({line:i})
 }
 function playLine(i,chain=false,resume=false){
  if(tasks||!active)return
  const saved=resume?audio.currentTime:0
  stop();if(p.line!==i)jump(i)
  const code=generation
  playing=true;seq=chain;paintPlay()
  const next=()=>{
   if(!active||code!==generation||m!==entry)return
   if(chain&&i<n-1)timer=setTimeout(()=>playLine(i+1,true),poem?473:380)
   else stop()
  }
  const failed=()=>{if(active&&generation===code){stop();toast('未能朗读，请重试或检查本机中文语音')}}
  if(voice){
   audio.src=voice[i].src;audio.playbackRate=speed
   if(saved)audio.currentTime=saved
   audio.onended=next;audio.onerror=failed
   audio.play().catch(failed)
  }else if(window.speechSynthesis){
   const v=new SpeechSynthesisUtterance(plain(rows[i][0]));v.lang='zh-CN';v.rate=.903*speed
   const available=speechSynthesis.getVoices().filter(v=>v.localService&&/^zh[-_]CN/i.test(v.lang))
   if(!available.length){stop();toast('自选篇目需要本机中文朗读音色');return}
   v.voice=available[0];v.onend=next;v.onerror=failed;usingSynth=true;speechSynthesis.speak(v)
  }else failed()
 }
 function taskBody(d){
  const chosen=p.entry?String(p.entry).split('').map(i=>+i-1):[]
  const line=arrange?'<div class="inkChosen">'+(chosen.length?chosen.map((v,i)=>button('undo'+i,d.options[v])).join(''):'依次点选下方语句，排好后核对。')+'</div>':''
  const order=arrange?orderOf(d.options.length,p.variant):d.options.map((_,j)=>j)
  const choices=order.map((j,i)=>{
   const picked=arrange?chosen.includes(j):p.entry===j+1
   return '<button type="button" data-read="opt'+j+'" aria-pressed="'+picked+'" '+(arrange&&picked?'disabled':'')+'><b>'+String.fromCharCode(65+i)+'</b><span>'+esc(d.options[j])+'</span></button>'
  }).join('')
  el('.inkTask').innerHTML='<strong>'+esc(d.prompt)+'</strong>'+line+'<div class="inkOptions">'+choices+'</div>'
  const good=arrange?chosen.length===d.options.length&&chosen.every((v,j)=>v===j):p.entry===d.correct+1
  note.dataset.ok=p.checked?String(good):'wait'
  note.innerHTML=p.checked?'<b>'+(good?'回答正确':'再想一想')+'</b><p>'+esc(show?d.why:'换个角度读一遍例句。')+'</p>':'<b>思考方向</b><p>'+esc(entry.formula)+'</p>'
  if(p.checked)list.scrollTop=list.scrollHeight
 }
 function paint(){
  if(!active||m!==entry)return
  const i=at(),sig=[i,p.variant,p.entry,p.checked,p.open,show,hiddenPins].join('/')
  if(sig===signature)return
  if(index!==i){stop();index=i}
  signature=sig
  for(let j=0;j<3;j++)find('mode'+j)?.setAttribute('aria-pressed',p.variant===j)
  if(!custom){find('icons').setAttribute('aria-pressed',!hiddenPins);main.classList.toggle('noInkPins',hiddenPins)}
  status.querySelector('b').textContent=counter(i+1);status.querySelector('small').textContent='/ '+counter(n)
  const txt=quote.querySelector('span'),tip=quote.querySelector('small')
  adjust.queue()
  if(tasks){
   const d=tasks[i];taskBody(d);txt.textContent=d.label;tip.textContent=d.prompt
   find('solve').querySelector('span').textContent=p.checked?'下一题':p.entry?'核对':'作答'
   quote.title='点此查看选项';return
  }
  cueRows.forEach((b,j)=>{b.setAttribute('aria-current',i===j?'step':'false');b.querySelector('span').innerHTML=mark(rows[j],j,p,show)})
  const [origin,word,desc]=rows[i];const hide=mask(i,p)
  txt.innerHTML=mark(rows[i],i,p,show);txt.classList.toggle('dense',plain(origin).length>18);txt.classList.toggle('long',plain(origin).length>31)
  quote.title=hide?'点击揭晓':'点读这一句'
  tip.textContent=hide?'点原句揭晓':!custom?(show?word+'   ·   点读':book.pins[i][0]+'   ·   点读'):'自选篇目'
  find('hint').setAttribute('aria-pressed',show)
  find('expose').hidden=!p.variant;find('expose').querySelector('span').textContent=hide?'揭晓':'遮挡'
  find('rate').setAttribute('aria-pressed',speed<1)
  note.hidden=!show||hide
  note.innerHTML='<b>'+esc(word)+'</b><p>'+esc(desc)+'</p>'
  const chosen=cueRows[i]
  if(chosen&&list.clientHeight&&(chosen.offsetTop<list.scrollTop||chosen.offsetTop+chosen.offsetHeight>list.scrollTop+list.clientHeight))
    list.scrollTop=chosen.offsetTop-list.clientHeight*.24
 }
 const solve=k=>{const update=entry.hit(k,p);if(update)change(update)}
 function openAnswer(){
  if(main.classList.contains('uFold'))main.classList.remove('uFold')
  if(document.body.classList.contains('uFocus'))el('[data-ui=focus]')?.click()
  list.scrollTop=0;el('.inkOptions button:not(:disabled)')?.focus({preventScroll:true})
 }
 function cue(i){
  stop()
  if(tasks){if(at()!==i)jump(i);else openAnswer();return}
  if(p.line===i){if(mask(i,p))change({open:p.open|(1<<i)});else playLine(i)}
  else jump(i)
 }
 function click(e){
  const b=e.target.closest('[data-read]');if(!b||m!==entry)return
  const key=b.dataset.read,i=at()
  if(key==='icons'){hiddenPins=!hiddenPins;paint();return}
  if(key==='play'){
   if(playing)stop(false)
   else playLine(seq?i:i===n-1?0:i,true,seq)
   return
  }
  if(key==='rate'){
   speed=speed===1?.772:1
   audio.playbackRate=speed;find('rate').setAttribute('aria-pressed',speed<1)
   if(!playing)playLine(i);return
  }
  if(key==='hint'){el('#toggle').click();return}
  if(key==='quote'){
   if(tasks)openAnswer()
   else if(mask(i,p))cue(i)
   else playLine(i)
   return
  }
  stop()
  if(key==='next'||key==='prev')jump(i+(key==='next'?1:-1))
  else if(key.startsWith('mode')){
   const j=+key.slice(4)
   if(tasks)jump(j);else change({variant:j,open:0})
   list.scrollTop=0
  }else if(key.startsWith('row'))cue(+key.slice(3))
  else if(key==='expose')change({open:p.open^(1<<i)})
  else if(key.startsWith('opt'))solve('t'+key.slice(3))
  else if(key.startsWith('undo'))solve('back'+key.slice(4))
  else if(key==='check')solve('check')
  else if(key==='retry'){solve('again');list.scrollTop=0}
  else if(key==='solve'){
   if(p.checked)jump(i+1)
   else if(!p.entry)openAnswer()
   else{solve('check');if(main.classList.contains('uFold'))main.classList.remove('uFold')}
  }
 }
 const leave=()=>{if(document.hidden)stop()}
 const nav=e=>{if(e.target.closest('[data-ui^=tool],[data-ui=subjects],[data-ui=more],[data-act=drawer],[data-act=aiCreate],[data-act=present],[data-act=new]'))stop()}
 main.addEventListener('click',click);document.addEventListener('visibilitychange',leave);document.addEventListener('click',nav,true)
 main.reader={cue,stop,update:paint,dispose(){
  active=false;adjust.dispose();stop();main.removeEventListener('click',click);document.removeEventListener('visibilitychange',leave);document.removeEventListener('click',nav,true)
  aside.querySelector('.inkStudy')?.remove();el('.inkBar')?.remove();main.classList.remove('hasReading','hasPuzzles');delete main.reader
 }}
 paint()
 return main.reader
}

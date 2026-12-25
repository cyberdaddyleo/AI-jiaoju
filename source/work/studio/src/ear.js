// A round is transient. It borrows the dialogue player's transport and speaker
// cues, never records the user's response or serialises it into a saved deck.
export function listenLab({main,deck,rows,choices,task,roles,glyph,play,reset,restore,rate,changeRate}){
 const lab=document.createElement('div')
 lab.className='listenLab';lab.hidden=true;deck.appendChild(lab)
 const button=(id,title,ic,txt)=>'<button type="button" data-ear="'+id+'" title="'+esc(title)+'" aria-label="'+esc(title)+'">'+(ic?glyph(ic):'')+(txt?'<span>'+txt+'</span>':'')+'</button>'
 lab.innerHTML='<div class="earTop">'+button('sound','重听这一句','play')+button('rate','播放速度',null,'1×')+
   '<div class="earCount"></div><div class="earRead" role="status"></div><div class="earFill"></div>'+
   button('advance','下一句','next','下一句')+button('exit','返回对话','close','返回对话')+'</div>'+
   '<div class="earText" aria-live="polite"><div lang="en"></div><p></p></div>'+
   '<div class="earOptions" role="group" aria-label="选出听到的表达"></div>'+
   '<div class="earDone" hidden>'+button('wrong','只练错句','listen','只练错句')+button('again','全部重练','repeat','全部重练')+button('finish','返回对话','book','返回对话')+'</div>'
 const node=cls=>lab.querySelector('.ear'+cls),btn=id=>lab.querySelector('[data-ear="'+id+'"]')
 const text=node('Text'),sentence=text.firstElementChild,tip=text.lastElementChild,read=node('Read'),opts=node('Options'),done=node('Done')
 const title=main.querySelector('.controlName [data-ui=fold] span'),oldTitle=title.textContent
 const compact=()=>{if(matchMedia('(max-width:959px)').matches)main.classList.add('uFold')}
 const fields=rows.map(([s])=>s.split('|'))
 const all=rows.map((_,i)=>i)
 let active=false,revision=0,saved=0,group=[],answers={},complete=false,source=-1,current=-1
 const missed=()=>group.filter(i=>answers[i]!==fields[i][1])
 const answered=i=>Object.hasOwn(answers,i)
 const score=()=>group.filter(i=>answers[i]===fields[i][1]).length
 const sequence=i=>group.indexOf(i)
 const result=i=>answered(i)?answers[i]===fields[i][1]?'ok':'miss':''
 function ui(playing){
  if(!active)return
  const b=btn('sound'),speed=btn('rate'),state=playing?'暂停':'重听这一句'
  if(b.title!==state||!b.dataset.seen){
   b.dataset.seen='1';b.title=state;b.setAttribute('aria-label',state)
   b.innerHTML=glyph(playing?'pause':'play')
  }
  speed.firstElementChild.textContent=rate()+'×';speed.title='播放速度 '+rate()+' 倍，点按切换';speed.setAttribute('aria-label',speed.title)
 }
 function moveFocus(el){el?.focus({preventScroll:true})}
 function paint(){
  const i=current,[head,phrase,tail]=fields[i],solved=answered(i),ok=result(i)==='ok'
  lab.dataset.result=complete?'done':result(i)
  const passed=score(),total=group.length,count=group.filter(answered).length
  node('Count').textContent=complete?'听辨完成':(total===all.length?'听辨':'错句')+' '+(sequence(i)+1)+' / '+total
  btn('sound').hidden=btn('rate').hidden=btn('exit').hidden=complete
  btn('advance').hidden=!solved||complete
  done.hidden=!complete;opts.hidden=complete
  read.textContent=complete?'':solved?(ok?'答对了':'听听标出的部分'):''
  if(complete){
   sentence.lang='zh';sentence.textContent='答对 '+passed+' / '+total+' 句'
   tip.textContent=passed===total?'换个情境接着说。'+task[0]:'再听听第 '+missed().map(n=>n+1).join('、')+' 句。'
   btn('wrong').hidden=passed===total
   return
  }
  const next=count===total?'看结果':'下一句'
  const adv=btn('advance');adv.lastElementChild.textContent=next;adv.title=next;adv.setAttribute('aria-label',next)
  sentence.lang='en'
  sentence.innerHTML=esc(head)+(solved?'<mark>'+esc(phrase)+'</mark>':'<span aria-label="blank" class="earBlank"></span>')+esc(tail)
  tip.textContent=solved?rows[i][2]:roles[i%2]+' · 选出你听到的表达'
  if(source!==i){
   source=i
   opts.innerHTML=choices[i].map((word,j)=>'<button type="button" data-ear="pick'+j+'"><b>'+'ABC'[j]+'</b><span lang="en">'+esc(word)+'</span></button>').join('')
  }
  ;[...opts.children].forEach((b,j)=>{
   const word=choices[i][j],state=solved?word===phrase?'ok':word===answers[i]?'miss':'':''
   b.dataset.mark=state;b.disabled=solved
   b.setAttribute('aria-label','ABC'[j]+' · '+word+(!state?'':state==='ok'?'，正确答案':'，我的选择，未答对'))
   b.firstElementChild.innerHTML=state?glyph(state==='ok'?'check':'close'):'ABC'[j]
  })
 }
 function sync(){revision++;paint();reset()}
 function go(i,focus=true){
  if(!active)return
  compact()
  if(complete||sequence(i)<0){
   if(complete&&sequence(i)>=0){complete=false}
   else{play(current);return}
  }
  current=i;revision++;paint();play(i)
  if(focus)moveFocus(btn('sound'))
 }
 function begin(grouping,start){
  if(!active){
   saved=p.line;reset();active=true;main.classList.add('earOpen')
   lab.hidden=false;title.textContent='听音辨词'
  }
  answers={};group=grouping;source=-1;complete=false
  go(start??group[0])
 }
 function close(){
  if(!active)return
  reset();active=false;main.classList.remove('earOpen')
  lab.hidden=true;title.textContent=oldTitle
  restore(saved);moveFocus(deck.querySelector('[data-say=lab]'))
 }
 function answer(j){
  if(complete||answered(current)||!choices[current]?.[j])return
  answers[current]=choices[current][j]
  revision++;paint();restore(current,true);moveFocus(btn('advance'))
 }
 function advance(){
  if(complete||!answered(current))return
  const at=sequence(current),next=group.slice(at+1).concat(group.slice(0,at)).find(i=>!answered(i))
  if(next!==undefined)go(next)
  else{
   complete=true;sync()
   if(!btn('wrong').hidden)moveFocus(btn('wrong'));else moveFocus(btn('finish'))
  }
 }
 lab.onclick=e=>{
  const b=e.target.closest('button[data-ear]');if(!active||!b||b.disabled)return
  const action=b.dataset.ear
  if(action==='exit'||action==='finish')close()
  else if(action==='sound')listen()
  else if(action==='rate')changeRate()
  else if(action==='advance')advance()
  else if(action==='again')begin(all)
  else if(action==='wrong')begin(missed())
  else if(action.startsWith('pick'))answer(+action.slice(4))
 }
 function listen(){if(!complete){if(btn('sound').title==='暂停')reset();else play(current)}}
 function side(b,i){
  b.dataset.result=result(i)
  b.disabled=active&&(complete||sequence(i)<0)
  if(!active){delete b.dataset.result;return ''}
  const [head,word,tail]=fields[i]
  return head+(answered(i)?word:'_____')+tail
 }
 function key(e){
  if(!active||e.repeat||e.isComposing||e.target.matches('input,select,textarea,[contenteditable=true]'))return false
  if(e.key==='Escape')close()
  else if(!complete&&/^[1-3]$/.test(e.key))answer(+e.key-1)
  else if(!complete&&e.code==='Space'&&!e.target.closest('button'))listen()
  else return false
  e.preventDefault();e.stopImmediatePropagation();return true
 }
 return {open:()=>begin(all),go,ui,key,side,close,get active(){return active},get revision(){return revision},dispose(){
  active=false;lab.onclick=null;main.classList.remove('earOpen')
 }}
}

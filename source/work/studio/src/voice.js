import {fitCaption} from './caption.js'
import {listenLab} from './ear.js'
// Classroom scene player. The lesson state (p.line, p.variant, p.open) remains
// authoritative for navigation, saved decks and teacher-controlled reveals.
const svg={
 play:'M7 4.8 19 12 7 19.2Z',pause:'M7.5 5h2.7v14H7.5zM14 5h2.7v14H14z',
 prev:'M6 5v14M18 5 9 12l9 7Z',next:'M18 5v14M6 5l9 7-9 7Z',
 loop:'m16 2 3.5 3.5L16 9M4 11V9a3.5 3.5 0 0 1 3.5-3.5H19M8 22l-3.5-3.5L8 15M20 13v2a3.5 3.5 0 0 1-3.5 3.5H5',
 repeat:'m1.8 3 1.4 6 5.9-1.2M3.5 8.5a9 9 0 1 1 .3 8.4',
 mic:'M9 6a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0zM5 10v2a7 7 0 0 0 14 0v-2M12 19v3',
 stop:'M6 6h12v12H6z',
 speak:'M11 4 5 9H2v6h3l6 5zM15 8q4 4 0 8m3-11q7 7 0 14',
 translate:'M2 5h12M8 2v3m4 0Q10 14 3 17M5 9q2 4 6 6M12 21l5-12 5 12m-8-4h6',
 listen:'M3 14v-2a9 9 0 0 1 18 0v2M3 13a2 2 0 0 1 2-2h2v9H5a2 2 0 0 1-2-2zm18 0a2 2 0 0 0-2-2h-2v9h2a2 2 0 0 0 2-2z',
 check:'M4 12l5 5L20 6',down:'m6 9 6 6 6-6',
 close:'M6 6l12 12M6 18 18 6',
 reveal:'M2 12q10-15 20 0-10 15-20 0ZM15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z',
 book:'M12 6C9 4 5 4 2 5v14q6-2 10 0 4-2 10 0V5c-3-1-7-1-10 1v13'
}
export const glyph=name=>'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="'+(['play','pause','stop'].includes(name)?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="'+svg[name]+'"/></svg>'
const btn=(op,name,txt='',ic=op)=>'<button type="button" data-say="'+op+'" aria-label="'+esc(name)+'" title="'+esc(name)+'">'+(ic?glyph(ic):'')+(txt?'<span>'+esc(txt)+'</span>':'')+'</button>'
const setLabel=(b,str)=>{b.title=str;b.setAttribute('aria-label',str)}
const pad=v=>String(v).padStart(2,'0')
const clock=s=>Math.floor(s/60)+':'+pad(Math.floor(s%60))
const strip=s=>s.replace(/\|/g,'')
const activeRole=i=>i%2?'B':'A'
const hidden=(i,q)=>q.variant&&i%2===q.variant-1&&!(q.open&(1<<i))
const localRates=[.75,1,1.25]
let speed=1
export function dialoguePlayer(main){
 const entry=m,rows=entry.artRows,n=rows.length,{voice,roles,en,choices,task}=entry.dialog
 const select=s=>main.querySelector(s),find=op=>select('[data-say="'+op+'"]')
 const world=select('.vWorld'),ctl=select('.controls')
 const hasVoice=voice.length===n
 const duration=voice.map(v=>v.ms/1000),offset=Array.from({length:n+1},(_,i)=>duration.slice(0,i).reduce((a,b)=>a+b,0))
 const lang=i=>roles[i%2]
 main.classList.add('hasDialog')
 select('.uHead small').textContent=en
 select('.controlName [data-ui=fold] span').textContent='对话台词'
 select('.controlName').title='展开或收起台词'
 const knob=select('.uKnob')
 if(knob){knob.querySelector('span').textContent='台词';setLabel(knob,'对话台词')}
 ctl.insertAdjacentHTML('beforeend',
  '<div class="voiceView"><div class="voiceRoles" role="group" aria-label="跟读角色">'+['听对话','我读 A','我读 B'].map((t,i)=>btn('mode'+i,t,t,i?null:'listen')).join('')+
  '</div><div class="voiceList">'+rows.map(([x],i)=>'<button type="button" data-say="cue'+i+'" data-who="'+activeRole(i)+'"><b>'+activeRole(i)+'</b><span lang="en"></span></button>').join('')+
  '</div><div class="voiceFoot">'+btn('translate','中文译文','译文')+btn('loop','单句循环','单句循环')+'</div></div>')
 world.insertAdjacentHTML('beforeend',
  '<section class="voicePlayer" aria-label="对话播放器"><div class="voiceCaption" aria-live="polite"><div class="voiceSpeaker"><b></b><span></span></div><div class="voiceLines"><strong lang="en"></strong><p></p></div>'+btn('demo','听本句示范','','speak')+'</div>'+
  '<div class="voiceTransport">'+btn('prev','上一句')+btn('play','播放对话')+btn('next','下一句')+
  '<span class="voiceIndex"></span><div class="voiceTrack"><div>'+rows.map((_,i)=>'<i style="flex:'+ (duration[i]||1)+'"><em></em></i>').join('')+
  '</div><input class="voiceScrub" type="range" min="0" max="'+Math.max(.01,offset[n])+'" step="0.01" value="0" aria-label="播放进度"></div><time></time>'+
  btn('rate','语速','1×',null)+btn('repeat','从头播放')+btn('mic','录音跟读')+btn('lab','听音辨词','听辨','listen')+'</div>'+
  '<div class="voicePractice" hidden><span class="voiceStatus" role="status"></span>'+btn('mine','回听录音','回听','play')+btn('stop','结束录音','完成')+btn('close','关闭录音栏')+'</div></section>')
 const deck=select('.voicePlayer'),scroll=select('.voiceList'),scrub=select('.voiceScrub'),caption=select('.voiceCaption')
 const chars=select('.voiceLines strong'),subtitle=select('.voiceLines p'),time=select('.voiceTransport time')
 const adjust=fitCaption(chars.parentElement)
 const cues=[...scroll.children],segments=[...deck.querySelectorAll('.voiceTrack i em')]
 const player=new Audio();player.preload='metadata';player.setAttribute('playsinline','')
 let live=true,token=0,source=-1,localT=0,playing=false,runningAll=false,repeat=false,finished=false,awaiting=false
 let delay=0,anim=0,index=-1,prior='',key='',words=[],highlight=-1,inside=false,keepPlaying=false
 let permission=0,stream=null,rec=null,recordTime=0,recordTimer=0,take=null,listen=null
 const practice=select('.voicePractice'),status=select('.voiceStatus')
 let ear
 const showMic=document.documentElement.dataset.projection!=='workbench'&&!!(navigator.mediaDevices?.getUserMedia&&window.MediaRecorder)
 find('mic').hidden=!showMic
 find('lab').hidden=!(hasVoice&&choices?.length===n)
 scrub.disabled=!hasVoice
 if(!hasVoice){scrub.hidden=true;time.hidden=true}
 const now=()=>!live||entry!==m||!main.isConnected
 function haltMic(clear=true){
  permission++
  clearInterval(recordTimer)
  if(rec&&rec.state!=='inactive')rec.stop()
  stream?.getTracks().forEach(track=>track.stop());stream=null;rec=null
  if(listen){listen.pause();listen=null}
  if(clear){if(take)URL.revokeObjectURL(take);take=null;practice.hidden=true}
 }
 function silent(){
  ++token;clearTimeout(delay);cancelAnimationFrame(anim);player.onended=player.onerror=player.onloadedmetadata=null;player.pause();playing=false
 }
 function progress(){
  const line=p.line,dt=Math.min(duration[line]||1,localT),cur=offset[line]+dt
  segments.forEach((el,i)=>{el.style.transform='scaleX('+(i<line?1:i===line?dt/(duration[i]||1):0)+')'})
  scrub.value=cur;scrub.setAttribute('aria-valuetext','第 '+(line+1)+' 句，'+clock(cur))
  const text=clock(cur)+' / '+clock(offset[n]);if(time.textContent!==text)time.textContent=text
  let at=-1
  if(!hidden(line,p)&&!awaiting&&localT>0&&localT<(duration[line]||0)-.04)for(const tick of voice[line]?.words||[]){if(tick>localT*1000+30)break;at++}
  if(at!==highlight){words[highlight]?.classList.remove('sayWord');words[at]?.classList.add('sayWord');highlight=at}
 }
 function ui(){
  const active=playing?'pause':awaiting?'next':finished?'repeat':'play'
  const b=find('play'),title=playing?'暂停':awaiting?'我已读完，继续':finished?'重新播放':localT?'继续播放':repeat?'循环播放本句':'播放对话'
  if(b.title!==title){setLabel(b,title);b.innerHTML=glyph(active)+(awaiting?'<span>接着听</span>':'')}
  deck.dataset.status=awaiting?'turn':playing?'playing':'ready'
  const wasSpeaking=main.classList.contains('voicing')
  main.classList.toggle('voicing',playing)
  if(wasSpeaking!==playing)window.StudyRoom?.active()?.refresh()
  find('rate').textContent=localRates[speed]+'×';setLabel(find('rate'),'播放速度 '+localRates[speed]+' 倍，点按切换')
  for(let i=0;i<3;i++)find('mode'+i).setAttribute('aria-pressed',p.variant===i)
  find('loop').setAttribute('aria-pressed',repeat)
  find('translate').setAttribute('aria-pressed',show)
  setLabel(find('demo'),hidden(p.line,p)?'显示并试听本句':'重听本句')
  ear?.ui(playing);progress()
 }
 function render(){
  const i=p.line,mute=hidden(i,p)
  const stamp=[i,p.variant,p.open,show,awaiting,ear?.revision,ear?.active].join('/')
  if(stamp!==key){
   key=stamp
   cues.forEach((b,j)=>{
    b.setAttribute('aria-current',j===i?'step':'false')
    const text=ear?.side(b,j)||(hidden(j,p)?'轮到你了 · '+lang(j):strip(rows[j][0]))
    b.querySelector('span').textContent=text
    setLabel(b,'第 '+(j+1)+' 句 · '+activeRole(j)+' · '+text)
   })
   const row=cues[i]
   if(scroll.clientHeight&&(row.offsetTop<scroll.scrollTop||row.offsetTop+row.offsetHeight>scroll.clientHeight+scroll.scrollTop))
    scroll.scrollTop=row.offsetTop-Math.max(0,(scroll.clientHeight-row.offsetHeight)/2)
   caption.dataset.who=activeRole(i)
   caption.querySelector('b').textContent=activeRole(i);caption.querySelector('.voiceSpeaker span').textContent=lang(i)
   const rowText=rows[i][0]
   if(mute)chars.textContent='Your turn!'
   else{
    let strong=false
    chars.innerHTML=rowText.split(' ').map(word=>{
     const hot=strong||word.includes('|')
     if(word.split('|').length%2===0)strong=!strong
     return '<span'+(hot?' class="keyWord"':'')+'>'+esc(strip(word))+'</span>'
    }).join(' ')
   }
   chars.classList.toggle('long',strip(rowText).length>58)
   subtitle.hidden=!show&&!mute
   subtitle.textContent=mute?(show?rows[i][2]+' · 说完点「接着听」':'轮到你接话，说完点「接着听」'):rows[i][2]
   words=Array.from(chars.children);highlight=-1;adjust.queue()
   select('.voiceIndex').textContent=pad(i+1)+' / '+pad(n)
  }
  ui()
 }
 function move(i,open=p.open,variant=p.variant){
  if(i!==p.line)haltMic()
  inside=true;try{change({line:i,open,variant})}finally{inside=false}
  index=i;prior=variant+'/'+open;render()
 }
 function fail(){
  if(now())return
  silent();localT=0;render();toast('暂时无法播放，请再次点击播放键')
 }
 function end(){
  const i=p.line
  silent();localT=duration[i]||0
  if(!ear?.active&&(repeat||runningAll&&i<n-1)){
   const guard=token;playing=true;ui()
   delay=setTimeout(()=>{if(token===guard&&!now())start(repeat?i:i+1,runningAll)},repeat?620:320)
  }else{finished=runningAll&&i===n-1;runningAll=false;render()}
 }
 function start(i,all=true,pos=0,demonstrate=false){
  if(now())return
  silent();if(rec||stream||listen||!practice.hidden&&!take)haltMic()
  const guard=token
  runningAll=all;awaiting=!ear?.active&&!!hidden(i,p)&&!demonstrate;localT=awaiting?0:pos;finished=false
  move(i,demonstrate?p.open|(1<<i):p.open)
  if(awaiting)return
  playing=true;render()
  const current=()=>token===guard&&!now()
  if(!hasVoice){fail();return}
  if(source!==i){player.src=voice[i].src;source=i}
  const cue=()=>{if(current()){try{player.currentTime=pos}catch{}player.playbackRate=localRates[speed]}}
  player.onloadedmetadata=cue;cue()
  player.onended=()=>{if(current())end()}
  player.onerror=()=>{if(current())fail()}
  const step=()=>{if(!current()||!playing)return;localT=player.currentTime;progress();anim=requestAnimationFrame(step)}
  player.play().then(()=>{if(current()){window.StudyRoom?.active()?.refresh();step()}}).catch(()=>{if(current())fail()})
 }
 function stop(reset=false){
  if(!live)return
  silent();haltMic();runningAll=false
  if(reset){finished=awaiting=false;localT=0}
  if(!now())render()
 }
 function jump(i,play=false){
  i=(i+n)%n
  if(play)start(i,false)
  else{silent();localT=0;finished=false;awaiting=!!hidden(i,p);move(i)}
 }
 function toggle(){
  if(playing){stop();return}
  if(awaiting){
   if(p.line+1<n)start(p.line+1,true)
   else{finished=true;awaiting=false;render()}
  }else start(finished?0:p.line,true,finished||localT>=(duration[p.line]||0)-.06?0:localT)
 }
 async function record(){
  if(!showMic)return
  stop();const mine=permission;practice.hidden=false
  status.textContent='仅在此页录音，不上传';find('mine').hidden=find('stop').hidden=true
  try{
   const input=await navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:true},video:false})
   if(now()||mine!==permission||document.hidden){input.getTracks().forEach(t=>t.stop());return}
   stream=input
   const parts=[];const r=rec=new MediaRecorder(stream)
   r.ondataavailable=e=>{if(e.data.size)parts.push(e.data)}
   r.onstop=()=>{
    input.getTracks().forEach(t=>t.stop())
    if(!live||mine!==permission)return
    clearInterval(recordTimer);stream=rec=null;find('stop').hidden=true
    if(!parts.length){status.textContent='未录到声音，请重新录制';return}
    take=URL.createObjectURL(new Blob(parts,{type:r.mimeType||parts[0].type}))
    status.textContent='录音仅保留在本句，可对照原声';find('mine').hidden=false
   }
   r.onerror=()=>{haltMic();toast('录音中断，请重试')}
   r.start();recordTime=performance.now();find('stop').hidden=false
   const tick=()=>{
    const seconds=Math.floor((performance.now()-recordTime)/1000)
    status.textContent='录音中  '+clock(seconds)+' / 0:20'
    if(seconds>=20)finishMic()
   }
   tick();recordTimer=setInterval(tick,300)
  }catch(e){if(mine===permission){haltMic();toast('未能使用麦克风，可以直接开口跟读')}}
 }
 function finishMic(){
  clearInterval(recordTimer);if(rec?.state==='recording')rec.stop()
  stream?.getTracks().forEach(t=>t.stop())
 }
 function playback(){
  if(!take)return
  silent();listen?.pause();listen=new Audio(take);listen.onended=()=>{listen=null;status.textContent='回听结束，可再听原声'};status.textContent='正在回听本句'
  listen.play().catch(()=>toast('录音播放失败，请重新录制'));render()
 }
 function cycleRate(){speed=(speed+1)%localRates.length;player.playbackRate=localRates[speed];ui()}
 if(!find('lab').hidden)ear=listenLab({
  main,deck,rows,choices,task,roles,glyph,play:i=>start(i,false),reset:()=>stop(true),
  restore:(i,refreshOnly)=>{if(refreshOnly)render();else jump(i)},rate:()=>localRates[speed],changeRate:cycleRate
 })
 function cue(i){if(ear?.active)ear.go(i);else jump(i,true)}
 function click(e){
  const b=e.target.closest('[data-say]');if(!b||now())return
  const op=b.dataset.say,i=p.line
  if(op==='lab'){ear?.open();return}
  if(ear?.active&&!op.startsWith('cue'))return
  if(op==='play')toggle()
  if(op==='prev'||op==='next'){
   const d=i+(op==='next'?1:-1)
   if(playing)start((d+n)%n,runningAll);else jump(d)
  }
  if(op==='demo')start(i,false,0,true)
  if(op==='repeat')start(0,true)
  if(op==='loop'){repeat=!repeat;ui()}
  if(op==='rate')cycleRate()
  if(op==='translate')select('#toggle').click()
  if(op.startsWith('cue')){cue(+op.slice(3));if(!matchMedia('(min-width:960px)').matches)main.classList.add('uFold')}
  if(op.startsWith('mode')){
   stop(true);repeat=false;const v=+op.slice(4)
   awaiting=v===1;move(0,0,v)
   if(!matchMedia('(min-width:960px)').matches)main.classList.add('uFold')
  }
  if(op==='mic')record()
  if(op==='mine')playback()
  if(op==='stop')finishMic()
  if(op==='close')haltMic()
 }
 function seek(finish){
  if(playing){keepPlaying=true;silent()}
  let sec=+scrub.value,i=offset.findIndex(t=>t>sec)-1;if(i<0)i=n-1
  awaiting=!!hidden(i,p);finished=false;localT=sec-offset[i]
  if(p.line!==i)move(i);else ui()
  if(finish&&keepPlaying){keepPlaying=false;start(i,true,localT)}
 }
 scrub.oninput=()=>seek(false);scrub.onchange=()=>seek(true)
 function blur(){if(document.hidden)stop()}
 function nav(e){if(e.target.closest('[data-ui^=tool],[data-ui=subjects],[data-act=drawer],[data-ui=data],[data-ui=more],[data-act=sheet],[data-act=aiCreate],[data-act=present],[data-act=new]'))stop()}
 function keyboard(e){
  if(now()||e.defaultPrevented||e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]')||main.matches('.toolOpen,.readingOpen'))return
  if(ear?.active){if(!main.querySelector('.uSwitch:not([hidden]),.uMore:not([hidden])')&&!document.body.classList.contains('drawer'))ear.key(e);return}
  if(!e.target.matches('body,.vFrame canvas,.voicePlayer'))return
  if(e.code==='Space'&&!e.repeat){e.preventDefault();toggle()}
 }
 main.addEventListener('click',click);document.addEventListener('click',nav,true);document.addEventListener('visibilitychange',blur);document.addEventListener('keydown',keyboard,true)
 main.reader={
  playhead:()=>playing&&!player.paused&&!player.ended?[p.line,player.currentTime]:null,
  cue,stop,update(){
   if(now())return
   if(!inside&&(index!==p.line||prior!==p.variant+'/'+p.open)){
    silent();haltMic();localT=0;index=p.line;prior=p.variant+'/'+p.open
    if(ear?.active){ear.close();return}
    awaiting=!!hidden(p.line,p);finished=false
   }
   render()
  },dispose(){
   live=false;adjust.dispose();ear?.dispose();silent();haltMic();player.removeAttribute('src');player.load()
   main.removeEventListener('click',click);document.removeEventListener('click',nav,true);document.removeEventListener('visibilitychange',blur);document.removeEventListener('keydown',keyboard,true)
   ctl.querySelector('.voiceView')?.remove();deck.remove();main.classList.remove('hasDialog','voicing');delete main.reader
  }
 }
 main.reader.update()
 return main.reader
}

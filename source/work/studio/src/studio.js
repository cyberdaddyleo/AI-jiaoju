import {readingPlayer} from './read-along.js'
import {dialoguePlayer} from './voice.js'
import {shelf,arrange,illustrateTiles} from './atlas.js'
import {illustrate} from './plates.js'
import {active3,present3,clear3,canOrbit,usePrint} from './engine.js'
const k=document.documentElement.dataset.course,subject=AI_SUB
const campus=(()=>{try{return window.parent.campus}catch{}})()
const $s=s=>document.querySelector(s)
let live=null,floating=false,atelier=null
const commercialLink='<a class="commercialLink" href="https://ziyueco.com/lab/" target="_blank" rel="noopener noreferrer" title="在新标签页打开商用版">商用版<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.1"><path d="M6 18 18 6M7 6h11v11"/></svg></a>'
const wide=matchMedia('(min-width:960px)')
wide.addEventListener('change',()=>{document.body.classList.remove('drawer');live?.classList.toggle('uFold',!wide.matches)})
const pict=(v,n=20)=>ico(v,n)
const sym={vFolder:'M3 7V5a2 2 0 0 1 2-2h5l3 3h6a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Zm0 2h18',vStar:'M12 2 15.1 8.4 22 9.4 17 14.35 18.18 21.3 12 18 5.82 21.3 7 14.35 2 9.4 8.9 8.4Z',vOrbit:'M4.5 17.4C-2 12.6 12-1 17.8 4.1S11.5 23 5.2 20.2C2.8 19.1 3 14.9 5.4 10.6M3 7c3-4.4 21 4.2 18.1 10.1-1.2 2.5-5.9 1.8-9.6-.2M11 12a1 1 0 1 0 2 0 1 1 0 0 0-2 0',vDots:'M5 12a1 1 0 1 0 .01 0M12 12a1 1 0 1 0 .01 0M19 12a1 1 0 1 0 .01 0',vExpand:'M8 3H3v5M16 3h5v5M3 16v5h5M21 16v5h-5',vMin:'M3 8h5V3M21 8h-5V3M8 21v-5H3M16 21v-5h5',vPrinciple:'M10.7 7 6.5 15m7-8 4 8M8 18h8M9 5a3 3 0 1 0 6 0 3 3 0 0 0-6 0M2 18a3 3 0 1 0 6 0 3 3 0 0 0-6 0M16 18a3 3 0 1 0 6 0 3 3 0 0 0-6 0',vPen:'M4 16 17 3q1-1 2 0l2 2q1 1 0 2L8 20l-5 1zM15 5l4 4',vBook:'M12 6Q7 3 2 5v15q5-2 10 1 5-3 10-1V5Q17 3 12 6v15',vBoard:'M8 5H5a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-3M8 3h8v4H8zM8 12h8M8 16h6',vStack:'M2 7 12 2l10 5-10 5ZM2 12l10 5 10-5M2 17l10 5 10-5',vBox:'M12 2 3 7v10l9 5 9-5V7ZM3 7l9 5 9-5M12 12v10',vPlus:'M4 12h16M12 4v16',vMinus:'M4 12h16',vReset:'M4 11a8.3 8.3 0 1 1 1 6M4 5v6h6',vBack:'M19 12H5M11 6l-6 6 6 6',vHome:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z'}
sym.swapCell='M3 7h16m-4-4 4 4-4 4M21 17H5m4-4-4 4 4 4'
sym.vBalance='M4 19h16M12 4v15M3 7h18M5 7l-3 7h6L5 7m14 0-3 7h6l-3-7'
sym.aDay='M12 2a10 10 0 1 0 0 20 10 10 0 1 0 0-20M12 2v20m0-17q8 7 0 14'
sym.aGrid='M12 2a10 10 0 1 0 0 20 10 10 0 1 0 0-20M2 12h20M12 2q-9 10 0 20 9-10 0-20'
sym.aMicro='M9 3h5v10H9zM7 13h9M11 3V1m2 0v2M6 17h9m-1-9a6 6 0 1 1 0 12H6M4 22h16'
sym.aSlider='M3 5h5m4 0h9M3 12h12m4 0h2M3 19h3m4 0h11M8 5a2 2 0 1 0 4 0 2 2 0 1 0-4 0M15 12a2 2 0 1 0 4 0 2 2 0 1 0-4 0M6 19a2 2 0 1 0 4 0 2 2 0 1 0-4 0'
sym.aLoupe='M21 21l-4.35-4.35M18 10.5A7.5 7.5 0 1 1 3 10.5a7.5 7.5 0 0 1 15 0ZM7.5 10.5h6M10.5 7.5v6'
sym.ChevronUp='m6 15 6-6 6 6';sym.vDots='M4 12h.4M11.8 12h.4M19.6 12h.4';for(const [name,path] of Object.entries(sym))icons[name]='<path d="'+path+'"/>'
function ui(a,icon,text='',tip=text,cls=''){return `<button type="button" data-ui="${a}" class="uBtn ${cls}" title="${esc(tip)}" aria-label="${esc(tip)}">${pict(icon)}${text?'<span>'+esc(text)+'</span>':''}</button>`}
const list=(id,cl=true)=>document.body.classList.toggle(id,cl)
function refreshDefault(){
 if(!campus)return
 const d=campus.userDefault(),x=$s('.uSwitch')
 if(!x)return
 x.innerHTML=ui('hall','vHome','全部学科')+`<div class="uSubList">${campus.all.map(([id,n])=>ui('enter-'+id,'',n,'切换到'+n,id===k?'on':'')).join('')}</div>`+ui('star','vStar',d===k?'取消默认学科':'设为默认学科',d===k?'取消默认学科':'将'+subject+'设为默认学科',d===k?'on':'')
}
window.schoolSync=refreshDefault
function classify(){
 for(const b of document.querySelectorAll('.rail .domain .btn'))b.toggleAttribute('data-long',b.dataset.val?.length>3)
}
function navigation(){
 classify()
 const rail=$s('#root>.rail')
 if(rail&&!rail.querySelector('.libraryName')){
  const switcher=rail.querySelector('#switcher')
  if(switcher)new MutationObserver(classify).observe(switcher,{childList:true})
  rail.setAttribute('aria-label','学科教具库')
  rail.insertAdjacentHTML('afterbegin',`<div class="libraryName">${pict('vStack')}<strong>教具库</strong>${commercialLink}${ui('library','X','','关闭教具库')}</div>`)
 }
 shelf(rail)
 if(view==='mine')illustrateTiles()
 const header=$s('#root>header');if(!header||header.classList.contains('player')||editing||header.dataset.modern)return
 header.dataset.modern=1
 const brand=header.querySelector('.brand')
 const img=brand?.querySelector('img')?.getAttribute('src')||BRAND_LOGO
 header.innerHTML=`<button type="button" class="uBrand" data-ui="${campus?'hall':'library'}" title="${campus?'返回学科大厅':'教具库'}"><img alt="" src="${img}"><strong>赛博老爸<i>AI</i>教具</strong></button><div class="uSelect">${campus?ui('subjects','',subject,'切换学科')+pict('ChevronDown',16):subject}<div class="uSwitch" hidden></div></div><div class="grow"></div>${commercialLink}${ui('library','vStack','教具库')}${btn('mine','vFolder','我的课件',view==='mine'?'plain current':'plain','我的课件')}${btn('aiCreate','Sparkles','AI 创作','plain aiEntry','AI 创作教具')}${btn('present','Play','课堂演示','primary topPlay','课堂演示')}`
 refreshDefault()
}
function closeMenus(){
 for(const el of document.querySelectorAll('.uSwitch,.uMore'))el.hidden=true
}
function choose(){
 closeMenus();hideTools()
 if(editing||view==='play')return
 if(view==='mine'){go(m.id)}
 if(wide.matches){$s('#search')?.focus({preventScroll:true});return}
 document.body.classList.toggle('drawer')
 if(document.body.classList.contains('drawer')&&innerWidth>700)$s('#search')?.focus({preventScroll:true})
}
function hideTools(){
 if(!live)return
 live.classList.remove('toolOpen','readingOpen')
 live.querySelector('dialog.uActivity[open]')?.close()
 let detail=live.querySelector('.qxReason');if(detail)detail.open=false
}
function showTools(i){
 if(!live)return
 if(live.classList.contains('toolOpen')&&(tab===i||m.reason)){hideTools();return}
 closeMenus();live.classList.remove('readingOpen');live.classList.add('toolOpen')
 if(m.reason){live.querySelector('.qxReason').open=true;LessonQuiz.mount();return}
 tab=i;learn()
 const el=$s('#learn');if(el)el.scrollTop=0
}
function prepareActivity(){
 if(!m.unit&&!m.reason)return
 const node=live.querySelector(m.unit?'.workspace':'#reasonStage')
 const popup=document.createElement('dialog'),title=m.unit?'配对专练':'讨论与投票'
 popup.className='uActivity'
 popup.setAttribute('aria-label',title)
 popup.innerHTML=`<div class="activityHead"><strong>${title}</strong>${ui('collapse','X','','关闭'+title)}</div>`
 live.append(popup);popup.append(node)
 popup.addEventListener('close',()=>{if(!floating)active3()?.pause(false)})
}
function presentLesson(){
 if(!live)return
 if(m.id==='customAI'){live.classList.add('legacy');return}
 const world=live.querySelector('.vWorld')
 live.classList.add('mode3')
 world.dataset.lesson=m.id
 world.dataset.ready='false';world.dataset.kind=m.reason||m.unit?'card':'model'
 const origin=live
 const failed=()=>{
  if(origin!==live||live.classList.contains('legacy'))return
  if(usePrint(world,m,base,()=>p)){
   atelier?.update(active3())
   return
  }
  atelier?.dispose();atelier=null;clear3()
  live.classList.remove('mode3');live.classList.add('legacy')
  const popup=live.querySelector('dialog.uActivity')
  if(popup){popup.close();popup.replaceWith(popup.lastElementChild);live.querySelector('[data-ui=activity]')?.remove()}
  world.remove()
  sceneCache=null;resizeScene()
  if(m.reason)lessonReason();else draw()
  toast('三维显示暂不可用，已使用兼容显示。请检查浏览器硬件加速。')
 }
 prepareActivity()
 present3(world,k,m,base,{params:vals=>change(vals),seek:phase=>{
  const time=origin.querySelector('#time')
  if(!time||origin!==live||!Number.isFinite(phase))return
  // Buttons that choose an exact event (e.g. an hour out of twelve) must
  // not snap that event to the nearest thousandth of the time slider.
  const step=time.step
  try{
    time.step='any';time.value=String(Math.max(0,Math.min(1,phase)))
    time.dispatchEvent(new Event('input',{bubbles:true}))
  }finally{time.step=step}
 },refresh:()=>[p,t,show],focus:titleBox,failed})
  .then(()=>{if(origin===live){active3()?.pause(floating||document.hidden);atelier?.update(active3())}})
  .catch(e=>{console.error(e);failed()})
}
function titleBox(name,description=''){
 const b=live?.querySelector('.vInfo')
 const sidebar=m?.tour&&live?.querySelector('.ivTourSide')
 if(sidebar?.showPart?.(name,description)){
   if(b)b.hidden=true
   return
 }
 if(!b)return
 b.hidden=!name
 if(name)b.innerHTML=`<div><b>${esc(name)}</b>${ui('note','','×','关闭说明')}</div>${esc(description)}`
}
function subTitle(){
 const category=m.reason?m.module:m.id==='customAI'?'AI 创作':m.group
 return (base.ai?.grade||m.level||'')+' · '+category
}
function mount(){
 atelier?.dispose();atelier=null;clear3();live=null;document.body.classList.remove('uFocus')
 navigation()
 const main=$s('#root>main:not(.mine)')
 if(!main||view==='mine')return
 live=main;main.className='uMain '+(m.reason?' isReason':m.unit?' isUnit':m.id==='customAI'?' isAI':'')
 const orbit=canOrbit(k,m)
 const title=base.title||m.name
 const other=view==='lab'&&!editing
 const hasControls=main.querySelector('.controls')
 let more=other?(favButton().replace('</button>','<span>收藏教具</span></button>')+btn('add','Plus','加入课件')+btn('sheet','NotebookPen','探究单')+btn('new','vFolder','新建课件')):''
 if(more&&['cellMap','waterCell','leafCarbon','lightBalance','rainSlope','snowLine','waterBalance','rainBudget','profile','contour'].includes(m.id))more+=ui('plate','vBook',k==='geo'?'地形雨图解':'叶肉细胞图解')
 main.querySelector('.top')?.remove()
 main.insertAdjacentHTML('afterbegin',`<div class="uHead"><div class="uText"><h1 title="${esc(title)}">${esc(title)}</h1><small>${esc(subTitle())}</small></div>${more?ui('more','vDots','','收藏、加入课件及探究单','uTrip')+'<div class="uMore" hidden>'+more+'</div>':''}</div>
 <div class="vWorld"><div class="vFrame"></div><div class="vInfo" hidden></div><div class="vActionWrap"><div class="vActions"></div><div class="vHint"></div></div>
 <div class="vTools">${['cellMap','waterCell'].includes(m.id)?ui('partView','aMicro','','单独观察','partZoom'):''}${orbit?ui('spin','vOrbit','','自动旋转')+'<i></i>':''}${ui('in','vPlus','','放大')+ui('out','vMinus','','缩小')}<i></i>${ui('restore','vReset','',orbit?'视角复位':'恢复大小')}<i></i>${ui('focus','vExpand','','专注展示')}</div></div>`)
 const ctl=main.querySelector('.controls')
 if(ctl){
  ctl.querySelector('.controlName').innerHTML=`${ui('fold','aSlider',m.tour?'观察步骤':m.unit?'专练设置':'调节参数')}${pict('ChevronUp',18)}`
  ctl.querySelector('.controlName').setAttribute('title','折叠或展开参数')
  ctl.insertAdjacentHTML('beforeend',`<div class="uReset">${ui('reset','vReset','恢复初始设置')}</div>`)
  main.insertAdjacentHTML('beforeend',ui('fold','SlidersHorizontal','参数','调节参数','uKnob'))
 }
 const type=main.querySelector('#learn')
 if(type||m.reason){
  const guide=m.reason?ui('activity','vBook','讨论与投票')+ui('tool2','vPen','随堂练习')+ui('nextReason','ChevronRight','下一题'):(m.unit?ui('activity','vStack','配对专练'):'')+ui('tool0','vBook','教学引导')+ui('tool1','vBoard',k==='phy'?'实验记录':'观察记录')+ui('tool2','vPen','随堂练习')+ui('tool3','vPrinciple','知识原理')
  main.insertAdjacentHTML('beforeend',`<div class="uDock">${guide}${type&&!m.unit?'<i></i>'+ui('data','Table2','读数'):''}<div class="grow"></div><small>Developed by @赛博老爸</small></div>${ui('collapse','X','','关闭面板','uClose')}`)
  if(type)learnTitle()
 }
 if(m.reason&&view!=='lab')main.querySelector('[data-ui=nextReason]')?.remove();
 if(m.id==='customAI')main.insertAdjacentHTML('beforeend',`<div class="uDock">${ui('aiQuiz','vPen','随堂练习')}<div class="grow"></div><small>Developed by @赛博老爸</small></div>`)
 if(m.duration&&$s('.timeline'))main.querySelector('.uDock .grow')?.before($s('.timeline'))
 if(hasControls&&!wide.matches&&!m.unit)main.classList.add('uFold')
 if(!ctl)main.classList.add('noCtl')
 if(m.id==='customAI')live.querySelector('.vWorld')?.remove()
 atelier=k==='en'&&m.dialog&&ctl?dialoguePlayer(main):k==='zh'&&m.readingSet&&ctl?readingPlayer(main,pict):arrange(main,k,pict)
 presentLesson()
}
function learnTitle(){
 if(!live)return
 const area=live.querySelector('#learn')
 if(!area)return
 if(!area.querySelector('.tabs .learnClose'))area.querySelector('.tabs')?.insertAdjacentHTML('beforeend',ui('collapse','X','','收起面板','learnClose'))
 for(const b of live.querySelectorAll('.uDock [data-ui^=tool]'))b.classList.toggle('current',b.dataset.ui==='tool'+tab&&live.classList.contains('toolOpen'))
}
function afterAction(a,v){
 if(!live)return
 if(['record','steps','reveal','tab','deleteRow','clearRecords'].includes(a)){
  live.classList.remove('readingOpen');live.classList.add('toolOpen');learnTitle()
 }
 if(a==='cover'){if(covered){titleBox();active3()?.dismiss()}atelier?.update(active3())}
 if(a==='restoreRow')hideTools()
 if(a==='fav'){
  const item=live.querySelector('.uMore .bookmark')
  if(item)item.insertAdjacentHTML('beforeend','<span>'+(db.fav.includes(m.id)?'取消收藏':'收藏教具')+'</span>')
 }
 if(a==='drawer')hideTools()
}
function handle(e){
 const el=e.target.closest('[data-ui]'),act=el?.dataset.ui
 if(!e.target.closest('.uSwitch,.uSelect,.uMore,.uHead'))closeMenus()
 if(e.target.closest('.controlName')&&!el){live?.classList.toggle('uFold');return}
 if(!e.target.closest('.atlasSection,.domain')){
  const rail=$s('.rail.pickSection')
  if(rail){rail.classList.remove('pickSection');rail.querySelector('.atlasSection')?.setAttribute('aria-expanded','false')}
 }
 if(!el)return
 if(act==='subjects'){const x=$s('.uSwitch');refreshDefault();x.hidden=!x.hidden;return}
 if(act==='hall'){closeMenus();campus?.home();return}
 if(act.startsWith('enter-')){closeMenus();campus?.enter(act.slice(6));return}
 if(act==='star'){
  const yes=campus.userDefault()!==k;campus.setDefault(yes?k:'');closeMenus();toast(yes?'下次打开将直接进入'+subject:'已取消默认学科');return
 }
 if(act==='library'){choose();return}
 if(!live)return
 if(act==='more'){const x=$s('.uMore');x.hidden=!x.hidden;return}
 if(act==='fold'){live.classList.toggle('uFold');return}
 if(act==='activity'){
  const popup=live.querySelector('.uActivity')
  if(!popup)return
  hideTools();closeMenus();popup.showModal();popup.scrollTop=0;active3()?.pause(true);resizeScene()
  return
 }
 if(act==='aiQuiz'){const bt=$s('[data-local=quiz]');if(bt?.getAttribute('aria-expanded')!=='true')bt?.click();return}
 if(act==='nextReason'){const next=$s('[data-reason=next]');if(next)next.click();else{let items=library().filter(x=>x.reason);go(items[(items.indexOf(m)+1)%items.length].id)}return}
 if(act==='plate'){closeMenus();illustrate(k,m);return}
 if(act==='note'){titleBox();return}
 if(act==='focus'){
  const on=document.body.classList.toggle('uFocus')
  el.innerHTML=pict(on?'vMin':'vExpand');el.title=on?'退出专注':'专注展示';el.setAttribute('aria-label',el.title)
  hideTools();return
 }
 if(act==='reset'){action('reset','');active3()?.command('restore');return}
 if(act==='data'){const on=!live.classList.contains('readingOpen');hideTools();live.classList.toggle('readingOpen',on);return}
 if(act.startsWith('tool')){showTools(+act.slice(-1));return}
 if(act==='collapse'){hideTools();return}
 active3()?.command(act);if(m.gallery)atelier?.update(active3())
}
function keys(e){
 if(e.key!=='Escape'||$s('dialog[open]'))return
 if(active3()?.dismiss()){e.stopImmediatePropagation();return}
 if($s('.uSwitch:not([hidden]),.uMore:not([hidden])')){closeMenus();e.stopImmediatePropagation();return}
 if(live?.matches('.toolOpen,.readingOpen')){hideTools();e.stopImmediatePropagation();return}
 if(active3()?.specimen()?.inspecting){active3().command('inspect');e.stopImmediatePropagation();return}
 if(document.body.classList.contains('uFocus')){live.querySelector('[data-ui=focus]').click();e.stopImmediatePropagation();return}
 if(!wide.matches)live?.classList.add('uFold')
}
function suspend(){
 floating=true;live?.reader?.stop();active3()?.pause(true);stop();stopTone();hideTools();closeMenus();list('drawer',false)
}
function resume(topic){
 floating=false;if(topic&&Object.prototype.hasOwnProperty.call(models,topic)&&topic!=='customAI')go(topic)
 active3()?.pause(!live?.classList.contains('mode3'))
 if(view!=='mine'&&!m.reason&&m.id!=='customAI')draw()
 refreshDefault()
}
document.addEventListener('visibilitychange',()=>{if(!floating)active3()?.pause(document.hidden||!live?.classList.contains('mode3'))})
document.addEventListener('click',handle)
document.addEventListener('keydown',keys,true)
document.addEventListener('click',e=>{if(e.target.closest('.uMore .btn'))closeMenus();if(e.target.closest('[data-reason]'))active3()?.update()})
window.schoolSuspend=suspend;window.schoolResume=resume
window.StudyRoom={illustrateTiles,mount,navigation,learnTitle,afterAction,redraw:()=>{if(live?.isConnected&&live.querySelector('.vWorld')){active3()?.update();atelier?.update(active3())}},leave:()=>{atelier?.dispose();atelier=null;clear3();live=null;navigation()},active:active3}
if(!host){
 mount();resume()
 addEventListener('hashchange',()=>{
  const id=location.hash.slice(1)
  if(view==='lab'&&!editing&&!document.querySelector('dialog[open]')&&order.includes(id)&&id!==m.id)go(id)
 })
}

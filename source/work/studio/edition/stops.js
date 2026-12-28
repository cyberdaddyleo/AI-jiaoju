export function setupTour(main,ctl,world,{src,field,node,text}){
 main.classList.add('ivTour')
 const g=m.tour
 const list=node(field(ctl,'.fields'),'div','ivStations')
 list.setAttribute('role','group');list.setAttribute('aria-label','观察步骤')
 const buttons=g.stops.map(([title,detail],i)=>{
  const button=node(list,'button','ivStation');button.type='button'
  const pic=src(m.id+'-s'+i)||(!i?src(m.id):'')
  const ix=node(button,'span','ivIndex',String(i+1))
  if(pic){
   const im=node(button,'img','');im.alt='';im.src=pic
  }
  node(button,'span','ivHead',title);button.title=title
  const mark=node(button,'span','ivArrow')
  mark.innerHTML=ico('ChevronRight',16)
  button.onclick=()=>change({station:i})
  return button
 })
 const card=node(main,'section','atlasSide ivTourSide')
 const h=node(card,'div','atlasHeading');h.innerHTML=ico('aLoupe',20)
 node(h,'strong','','观察要点')
 const pg=node(h,'div','ivPg')
 const box=node(card,'div','atlasContent')
 const caption=node(box,'strong','atlasName')
 const description=node(box,'p','atlasDescription')
 const question=node(box,'p','atlasQuestion',base.ask||m.question)
 const close=node(h,'button','ivReadBack','返回步骤')
 close.type='button';close.hidden=true
 const result=node(box,'div','ivMeter')
 let focus=null,display=''
 card.setAttribute('aria-live','polite')
 const sel=field(ctl,'select[data-param=station]'),heading=field(world,'.vHint')
 const update=()=>{
  const i=g.stops[p.station]?p.station:0
  const coveredNow=!show||(typeof covered!=='undefined'&&covered)
  for(const [j,b]of buttons.entries()){
   b.setAttribute('aria-pressed',String(i===j))
   if(sel)text(sel.options[j],g.stops[j][0])
  }
  const nextIndex=i+'/'+(p.version||0)
  if(display!==nextIndex||coveredNow)focus=null
  display=nextIndex
  const [part,note]=focus||g.stops[i]
  close.hidden=!focus;pg.hidden=!!focus
  h.querySelector('strong').textContent=focus?'结构讲解':'观察要点'
  question.hidden=!!focus
  const resultLine=!focus&&!coveredNow&&m.measure?m.measure(p):''
  result.hidden=!resultLine;text(result,resultLine||'')
  for(const node of world.querySelectorAll('.vLabel'))node.classList.toggle('ivCurrent',!!focus&&node.textContent.trim()===part)

  text(pg,(i+1)+' / '+buttons.length)
  text(caption,part);text(description,note)
  caption.hidden=description.hidden=coveredNow
  if(heading)text(heading,coveredNow?'点选模型切换步骤':part+' · '+note)
 }
 card.showPart=(name,body)=>{
    const inView=!card.hidden&&card.getBoundingClientRect().height>76&&card.getBoundingClientRect().bottom<=innerHeight+10&&innerWidth>=960&&!world.closest('.uFocus')&&!document.body.classList.contains('uFocus')
    if(!name||!inView){if(focus){focus=null;update()}return false}
    if(show&&!(typeof covered!=='undefined'&&covered)){focus=[name,body];update()}
    return true
 }
 close.onclick=()=>{focus=null;update()}
 return {update,card}
}


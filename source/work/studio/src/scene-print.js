import {scenePin,turnFor} from './pins.js'
let prints
// Each still is rendered from the same glTF with the same camera pose as
// the lesson. Store only projected cue points. The normal sound, script,
// exercises, input and recording all continue in the existing reader.
export function scenePrint(box,m,lesson,read){
 const library=document.getElementById('scenePrints'),main=box.closest('main')
 if(!library||!main?.reader||(!m.dialog&&!m.readingSet))return null
 prints??=JSON.parse(library.textContent)
 const item=prints[m.id]
 if(!item)return null
 const area=box.querySelector('.vFrame'),image=new Image(),english=!!m.dialog
 image.src=item.src;image.className='sceneStill'
 image.alt=m.name+' · 场景静帧'
 main.classList.add('usesStill')
 box.dataset.orbit='false';box.dataset.kind='still'
 const status=document.createElement('span')
 status.className='stillMode'
 status.textContent=' · 静帧互动'
 status.title='当前浏览器暂时无法显示实时三维，仍可点标记和播放。'
 status.setAttribute('role','status')
 main.querySelector('.uHead small')?.append(status)
 area.prepend(image)
 const pins=!english&&lesson.material?[]:item.pins.map((pt,i)=>{
  const b=document.createElement('button')
  b.type='button';b.className='vLabel'
  scenePin(b,m,i)
  b.onclick=()=>main.reader?.cue(english?turnFor(i,read().line,m.artRows.length):i)
  area.append(b)
  return b
 })
 let zoom=1,chosen=0
 const clamp=(n,a,b)=>Math.max(a,Math.min(n,b))
 function resize(){
  const w=area.clientWidth,h=area.clientHeight
  if(!w||!h)return
  const scale=Math.min((w-12)/item.w,(h-12)/item.h)*zoom
  const [x,y]=item.pins[chosen]||[.5,.5],sx=item.w*scale,sy=item.h*scale
  // Zoom toward the selected cue. Even an off-centre speaker stays visible.
  const l=(w-sx)/2+clamp(sx*(.5-x),-Math.max(0,(sx-w)/2),Math.max(0,(sx-w)/2))
  const t=(h-sy)/2+clamp(sy*(.5-y),-Math.max(0,(sy-h)/2),Math.max(0,(sy-h)/2))
  Object.assign(image.style,{width:sx+'px',height:sy+'px',left:l+'px',top:t+'px'})
  const used=[],sizes=pins.map(b=>[b.offsetWidth,b.offsetHeight])
  for(const [i,b] of pins.entries()){
   const [pw,ph]=sizes[i],a=clamp(l+item.pins[i][0]*sx-pw/2,5,w-5-pw)
   const cy=t+item.pins[i][1]*sy-ph/2
   let y=0
   for(let n=0;n<15;n++){
    y=clamp(cy+Math.ceil(n/2)*(ph+5)*(n%2?1:-1),5,h-5-ph)
    if(!used.some(([x0,y0,x1,y1])=>x0<a+pw+3&&x1>a-3&&y0<y+ph+3&&y1>y-3))break
   }
   b.style.transform=`translate3d(${Math.round(a)}px,${Math.round(y)}px,0)`
   used.push([a,y,a+pw,y+ph])
  }
 }
 function update(){
  const q=read()
  const i=english?q.line%2:m.artTasks?q.variant:q.line
  chosen=i
  pins.forEach((b,j)=>{
   b.classList.toggle(english?'on':'selected',i===j)
   b.setAttribute('aria-current',i===j?'step':'false')
  })
  resize()
 }
 function command(action){
  if(action==='restore')zoom=1
  if(action==='in'||action==='out')zoom=clamp(zoom*(action==='in'?1.2:1/1.2),.47,3)
  resize()
 }
 const observer=new ResizeObserver(resize)
 observer.observe(area);pins.forEach(b=>observer.observe(b))
 box.dataset.ready='true';update()
 return {update,command,resize,refresh:resize,ready:true,dynamic:false,
  pause(flag){if(!flag)resize()},
  info:()=>({rotatable:false,still:true,zoom,geometries:0,calls:0,triangles:0}),
  specimen:()=>null,dismiss:()=>false,
  dispose(){
   observer.disconnect();image.remove();status.remove();pins.forEach(b=>b.remove())
   main.classList.remove('usesStill')
  }}
}

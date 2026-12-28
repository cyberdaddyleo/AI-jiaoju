// Fit quoted text to its actual slot rather than the whole window. Only the
// current line is measured, on a cue or when the projector/sidebars change.
// Reserve the full hint or translation before sacrificing any letter size.
export function fitCaption(host){
 const words=host.firstElementChild,tip=host.lastElementChild
 const ink=host.classList.contains('inkQuote')
 const box=host.parentElement
 const fits=()=>host.scrollHeight<=host.clientHeight+1&&host.scrollWidth<=host.clientWidth+1
 let current='',raf=0
 function fit(){
  raf=0
  if(!host.isConnected||!host.clientWidth||!host.clientHeight)return
  const key=[box.clientWidth,box.clientHeight,host.clientWidth,words.textContent,tip.hidden,tip.textContent,words.className,innerWidth,innerHeight].join('|')
  if(key===current)return
  current=key
  host.scrollTop=0
  words.style.removeProperty('font-size')
  tip.style.removeProperty('font-size')
  const home=parseFloat(getComputedStyle(words).fontSize)
  const floor=Math.min(home,innerHeight<=530?13:innerWidth<430?15:16)
  let best=home
  if(ink){
   // On the borderline, keep the last ideogram and punctuation on the line.
   const whole=(host.clientWidth-2)/Math.max(1,Array.from(words.textContent).length)
   if(whole<home&&whole>=Math.max(floor,home*.863)){
    best=Math.floor(whole*4)/4
    words.style.fontSize=best+'px'
   }
  }
  if(fits())return
  const smaller=parseFloat(getComputedStyle(tip).fontSize)
  words.style.fontSize=floor+'px'
  if(!fits()&&smaller>12)tip.style.fontSize=Math.max(12,Math.floor(smaller*.88))+'px'
  if(!fits())return // Unusually long teacher-provided text remains scrollable.
  let low=Math.round(floor*2),high=Math.floor(best*2)
  while(low<high){
   const mid=Math.ceil((low+high)/2)
   words.style.fontSize=(mid/2)+'px'
   if(fits())low=mid
   else high=mid-1
  }
  words.style.fontSize=(low/2)+'px'
 }
 function queue(){if(!raf)raf=requestAnimationFrame(fit)}
 const ro=new ResizeObserver(queue)
 ro.observe(box)
 return {queue,dispose(){ro.disconnect();cancelAnimationFrame(raf)}}
}

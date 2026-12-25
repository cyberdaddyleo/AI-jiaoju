// Project existing lesson readings and the lesson's own baseline, in their original units.
// DOM nodes persist while a slider is dragged. No extra renderer or animation loop.
export function indicators(card,metrics){
 const id=m.id
 if(m.atlasAxis){
  const {xl,xu,yl,yu,discrete}=m.atlasAxis
  const [{min:x0,max:x1,step}]=m.params,[y0,y1]=m.bounds,k0=m.presets[0][1].k
  const graph=document.createElement('div');graph.className='atlasChart'
  metrics.before(graph)
  const x=v=>36+207*(v-x0)/(x1-x0),y=v=>94-83*(v-y0)/(y1-y0)
  const round=n=>Math.abs(n)<1e-10?'0':Math.abs(n)<.001||Math.abs(n)>99999?n.toExponential(1):String(+n.toFixed(3))
  const within=v=>Number.isFinite(v)&&v>=y0-1e-6&&v<=y1+1e-6
  const line=k=>{
    const n=discrete?Math.min(96,Math.round((x1-x0)/step)):96
    let d='',newSegment=true
    for(let i=0;i<=n;i++){
      const u=x0+(x1-x0)*i/n,v=m.calc(u,k)
      if(!within(v)){newSegment=true;continue}
      const xy=x(u).toFixed(2)+','+y(v).toFixed(2)
      d+=(discrete?'M'+xy+'h.01':(newSegment?'M':'L')+xy)
      newSegment=false
    }
    return d
  }
  const interval=yu?' '+yu:'',axis=xu?' '+xu:'',legend=yl+(yu?' / '+yu:'')
  graph.innerHTML=`<svg role="slider" tabindex="0" aria-orientation="horizontal" viewBox="0 0 252 119" xmlns="http://www.w3.org/2000/svg">
    <g stroke="#e3edf7" stroke-width="1"><path d="M36 11H243 M36 52.5H243 M36 94H243 M36 11V94 M139.5 11V94 M243 11V94"/></g>
    <g font-size="11" fill="#456080"><text x="36" y="112"></text><text x="243" y="112" text-anchor="end"></text>
     <g text-anchor="end"><text x="31" y="16"></text><text x="31" y="55"></text><text x="31" y="96"></text></g></g>
    <path d="M36 ${y(Math.max(y0,Math.min(y1,0)))}H243" stroke="#c7d7ea" fill="none"/>
    <path class="baseline" d="${line(k0)}" stroke-width="${discrete?6:1.9}" stroke="#99acc2" stroke-dasharray="${discrete?'none':'4 4'}" stroke-linecap="round" fill="none"/>
    <path class="condition" stroke="#1675e9" fill="none" stroke-width="${discrete?4:2.65}" stroke-linecap="round"/>
    <path class="measure" stroke="#c56000" stroke-dasharray="3 2" fill="none"/>
    <circle r="4.9" fill="#f78b24" stroke="white" stroke-width="2"/>
   </svg><div class="atlasLegend"><span></span><span></span></div>`
  const svg=graph.firstChild,base=graph.querySelector('.baseline'),condition=graph.querySelector('.condition')
  const label=graph.querySelector('.atlasLegend span+span'),measure=graph.querySelector('path.measure'),dot=graph.querySelector('circle')
  label.previousElementSibling.textContent=legend
  const labels=[round(x0)+axis,round(x1)+axis,round(y1),round((y0+y1)/2),round(y0)]
  graph.querySelectorAll('text').forEach((txt,i)=>{
   txt.textContent=labels[i]
   if(i>1&&labels[i].length>4){txt.setAttribute('textLength',29);txt.setAttribute('lengthAdjust','spacingAndGlyphs')}
  })
  graph.title=xl+'与'+yl
  svg.setAttribute('aria-valuemin',x0);svg.setAttribute('aria-valuemax',x1)
  svg.setAttribute('aria-description','沿横轴拖动，或用方向键调节'+xl)
  svg.setAttribute('aria-keyshortcuts','ArrowLeft ArrowRight ArrowUp ArrowDown Home End PageDown PageUp')
  const title=document.createElementNS(svg.namespaceURI,'title')
  title.textContent='左右拖动，调节'+xl;svg.prepend(title)
  // SVG meet alignment can leave margins on either axis. Convert pointer
  // coordinates using the actual viewBox transform, not the CSS box width.
  let drag=null
  function setX(e){
   const matrix=svg.getScreenCTM()
   if(!matrix||!matrix.a||!matrix.d)return
   const local=new DOMPoint(e.clientX,e.clientY).matrixTransform(matrix.inverse())
   const fraction=Math.max(0,Math.min(1,(local.x-36)/207))
   change({a:x0+fraction*(x1-x0)},true)
  }
  svg.addEventListener('pointerdown',e=>{
   if(e.button!==0||drag!==null||!e.isPrimary)return
   e.preventDefault();drag=e.pointerId;svg.setPointerCapture(drag)
   svg.focus({preventScroll:true});svg.classList.add('scrubbing');setX(e)
  })
  svg.addEventListener('pointermove',e=>{if(e.pointerId===drag)setX(e)})
  svg.addEventListener('pointerup',e=>{if(e.pointerId===drag)setX(e)})
  function release(e){
   if(e.pointerId===drag){drag=null;svg.classList.remove('scrubbing')}
  }
  svg.addEventListener('lostpointercapture',release)
  svg.addEventListener('pointercancel',release)
  svg.addEventListener('keydown',e=>{
   if(e.altKey||e.metaKey||e.ctrlKey)return
   const d=step*(e.shiftKey?10:1)
   const next={ArrowRight:p.a+d,ArrowUp:p.a+d,ArrowLeft:p.a-d,ArrowDown:p.a-d,Home:x0,End:x1,PageUp:p.a+10*step,PageDown:p.a-10*step}[e.key]
   if(!Number.isFinite(next))return
   e.preventDefault();e.stopPropagation();change({a:next},true)
  })
  let prev='',prevK
  return ()=>{
    const key=p.a+' '+p.k+' '+show
    if(key===prev)return
    prev=key
    const a=p.a,v=m.calc(a,p.k),ref=m.calc(a,k0),co=x(a),cy=y(v)
    if(prevK!==p.k){condition.setAttribute('d',line(p.k));prevK=p.k}
    measure.style.visibility=dot.style.visibility=within(v)?'visible':'hidden'
    if(within(v)){
     measure.setAttribute('d','M'+co+' 94V'+cy+'H36')
     dot.setAttribute('cx',co);dot.setAttribute('cy',cy)
    }
    base.style.visibility=show?'visible':'hidden'
    label.hidden=!show
    label.textContent='基准 '+round(ref)+interval
    svg.setAttribute('aria-label',graph.title+'，当前 '+round(v)+interval+(show?'，'+label.textContent:''))
    svg.setAttribute('aria-valuenow',a)
    svg.setAttribute('aria-valuetext',xl+' '+round(a)+axis+'，'+yl+' '+round(v)+interval)
  }
 }
 if(id==='balance'){
  // Show conservation for each element independently. Read both counts
  // from the original lesson, so any preset change also changes the tally.
  const panel=document.createElement('div');panel.className='atlasTally'
  panel.innerHTML='<div><span>原子</span><span>左侧</span><span></span><span>右侧</span></div>'
  metrics.before(panel)
  const slots=Array.from({length:2},()=>{
   const row=document.createElement('div');panel.append(row)
   row.innerHTML='<strong></strong><b></b><i></i><b></b>'
   return row
  })
  let last=''
  return ()=>{
   const sig=[p.eq,p.a,p.b,p.c,show].join(',')
   if(last===sig)return
   last=sig
   const values=m.read(p)
   const parts=values.slice(0,2).map(([label,value])=>[label.split(' ')[0],...String(value).split('/').map(Number)])
   const ok=show&&parts.length===2&&parts.every(([,a,b])=>Number.isFinite(a)&&Number.isFinite(b))
   panel.hidden=!ok;metrics.hidden=ok
   if(!ok)return
   for(const [i,row] of slots.entries()){
    const [symbol,a,b]=parts[i],el=row.children
    el[0].textContent=symbol;el[1].textContent=a;el[2].textContent=a===b?'=':a>b?'>':'<';el[3].textContent=b
    row.style.setProperty('--atom',({Fe:'#637e9e',O:'#e44e42',N:'#236ddd',H:'#98cee7',Mg:'#009c9e'})[symbol])
    row.dataset.equal=a===b?'yes':'no'
   }
  }
 }
 if(['electron','ion','nuclide'].includes(id)){
  const marks='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split(' ')
  const element='氢氦锂铍硼碳氮氧氟氖钠镁铝硅磷硫氯氩钾钙'
  const badge=document.createElement('div');badge.className='atlasElement'
  badge.innerHTML='<div><sup></sup><strong></strong><small></small></div><dl></dl>'
  const tile=badge.firstChild,list=badge.lastChild
  metrics.before(badge)
  const nuclear=id==='nuclide'
  const captions=nuclear?['质子','中子','质量数']:['质子','电子','电荷数']
  const outputs=captions.map((txt,i)=>{
   const row=document.createElement('div');list.append(row)
   row.innerHTML='<dt>'+txt+'</dt><dd></dd>';return row.lastChild
  })
  let prev=''
  return ()=>{
    const z=id==='ion'?[11,12,8,17][p.i]:p.z,n=p.n||0,g=p.gain||0
    const key=[z,n,g,show].join(',')
    if(key===prev)return
    prev=key;badge.hidden=!show;metrics.hidden=!!show
    if(!show)return
    const charge=g>0?'−'+g:g<0?'+'+(-g):'0'
    tile.firstChild.textContent=z
    tile.children[1].textContent=marks[z-1]
    tile.lastChild.textContent=element[z-1]
    const v=nuclear?[z,n,z+n]:[z,z+g,charge]
    outputs.forEach((el,i)=>el.textContent=v[i])
  }
 }
}

// For presentation-only exports, copy exactly the selected offline dependencies.
// Full lesson exports keep the library and editor. Workbench slides share
// the same WebGL player and speech tracks, even inside a sandboxed srcdoc.
function standalone(data,embed=false,compact=false,cache=new Map()){
 const payload=el=>{
  if(!cache.has(el.id))cache.set(el.id,JSON.parse(el.textContent))
  return cache.get(el.id)
 }
 const selected=embed||compact
 const deck=embed?{title:data.title,scenes:[data],projection:'workbench'}:
   compact?{title:data.title,scenes:data.scenes,projection:'deck'}:data
 const keep=new Set(deck.scenes.map(s=>s.id))
 const shapeMap=__ASSET_MAP__
 const required=new Set()
 let useAll=!selected
 for(const id of keep){
  if(id==='customAI')continue
  if(!Object.hasOwn(shapeMap,id)){useAll=true;break}
  for(const asset of shapeMap[id])required.add(asset)
 }
 const haveChart=[...keep].some(key=>['cellMap','waterCell','leafCarbon','lightBalance','rainSlope','snowLine','waterBalance','rainBudget','contour','profile'].includes(key))
 const temp=document.documentElement.cloneNode(false)
 const head=document.head.cloneNode(true),body=document.createElement('body')
 head.querySelector('link[rel=icon]')?.remove()
 temp.append(head,body)
 body.innerHTML='<div id="root"></div><dialog id="modal"></dialog><div id="toast" role="status"></div>'
 const clean=x=>JSON.stringify(x).replace(/</g,'\\u003c')
 const take=(map,set)=>Object.fromEntries([...set].filter(n=>Object.hasOwn(map,n)).map(n=>[n,map[n]]))
 const clone=script=>{
  const name=script.id
  if(selected&&script.dataset.model&&!script.dataset.model.split(' ').some(n=>n==='customAI'||keep.has(n)))return
  if(selected&&name==='plateImage'&&!haveChart)return
  if(selected&&(name==='shareCell'||name==='plateSmall'))return
  const copy=script.cloneNode(false)
  if(name==='initial')copy.textContent=clean(deck)
  else if(name==='plateImage'&&embed&&document.getElementById('plateSmall')){
   copy.dataset.format='webp'
   copy.textContent=document.getElementById('plateSmall').textContent
  }else if(name==='library3'){
   const ref=script.textContent
   if(ref.startsWith('{"$campus":')){
    const k=JSON.parse(ref).$campus,c=window.parent.campus
    if(useAll)copy.textContent=c.materialize(k)
    else copy.textContent=clean(Object.fromEntries([...required].map(n=>{
     const v=c.readAsset(k,n)
     if(!v)throw Error('未能载入模型 '+n)
     return[n,v]
    })))
   }else copy.textContent=useAll?ref:clean(take(payload(script),required))
   if(embed&&!useAll&&(required.has('animal.glb')||required.has('plant.glb'))&&document.getElementById('shareCell')){
    // Keep the high precision reference meshes in full and light HTML.
    // Workbench v6 saves full slides in a limited localStorage quota.
    const mini=payload(document.getElementById('shareCell'))
    copy.textContent=clean({...JSON.parse(copy.textContent),...take(mini,required)})
   }
  }else if(selected&&(name==='thumbAtlas'||name==='scenePrints')){
   copy.textContent=clean(take(payload(script),keep))
  }else copy.textContent=script.textContent
  return copy
 }
 for(const script of document.body.querySelectorAll('script')){
  const copy=clone(script)
  if(copy)body.appendChild(copy)
 }
 if(selected)temp.dataset.projection=deck.projection
 temp.querySelector('title').textContent=deck.title+' · 赛博老爸AI教具 · '+AI_SUB
 const result='<!doctype html>\n'+temp.outerHTML
 return result
}


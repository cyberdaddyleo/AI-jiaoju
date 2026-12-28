const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),pw=require('playwright')
const {STU=process.cwd(),TEST=STU+'/qa',PROOF=STU+'/qa',MOB,W='',H='',BROWSER='chromium',TAG='pin',GROUP='math phy geo chem bio',PICK=''}=process.env
;(async()=>{
const browser=await pw[BROWSER].launch({headless:true,...(BROWSER==='chromium'?{channel:'chrome',args:['--enable-unsafe-swiftshader','--mute-audio']}: {})})
const dot=process.env.DOT==='1',issues=[],notes=[],counter={}
let n=0,k,id,attempts=0
const record=()=>fs.writeFileSync(TEST+'/'+TAG+'-projection.json',JSON.stringify({n,counter,issues,notes},null,1))
try{
 for(k of GROUP.split(' ')){
 const p=await browser.newPage({offline:BROWSER==='chromium',viewport:MOB?{width:+W||390,height:+H||844}:{width:+W||1440,height:+H||900},hasTouch:!!MOB,isMobile:!!MOB})
 const add=s=>{issues.push([k,id,s]);if(issues.length<=12)console.log('issue',k,id,JSON.stringify(s).slice(0,201))}
 p.on('pageerror',e=>add(e.message.slice(0,182)))
 await p.route(/^https?:/i,r=>{add('net');return r.abort()})
 p.setDefaultTimeout(8000)
 await p.goto(pathToFileURL(path.join(STU,'qa',k+'.html')).href)
 const ids=await p.evaluate(()=>library().filter(x=>x.gallery).map(x=>x.id))
 let count=0,z=0
 for(id of ids){
  if(PICK&&!PICK.split(' ').includes(id))continue
  const before=issues.length
  await p.evaluate(id=>{if(m.id!==id)go(id)},id)
  await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready,id)
  const tags=await p.evaluate(async()=>{
   await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
   return [...document.querySelectorAll('.vLabel:not([hidden])')].filter(el=>el.offsetWidth>0).map(el=>el.textContent)
  })
  let used=0
  if(!tags.length)notes.push([k,id,'no visible tags'])
  for(const [j,name] of tags.entries()){
   const target=await p.evaluate(([name,j,dot])=>{
    const el=[...document.querySelectorAll('.vLabel:not([hidden])')].find(el=>el.textContent===name&&el.offsetWidth)
    if(!el)return null
    const r=el.getBoundingClientRect()
    let x=r.left+r.width*.49,y=r.top+r.height*.49
    if(dot){
     const marker=el.previousElementSibling
     if(!marker?.classList?.contains('vGuide')||marker.hidden||!marker.style.transform)return null
     const a=marker.offsetParent, rect=a.getBoundingClientRect()
     const transform=new DOMMatrix(marker.style.transform)
     x=rect.x+(transform.e+a.clientLeft)*rect.width/a.offsetWidth
     y=rect.y+(transform.f+a.clientTop)*rect.height/a.offsetHeight
    }
    const node=document.elementFromPoint(x,y)
    let idx=el.dataset.part===undefined?m.gallery.parts.findIndex(t=>t.title===name):Number(el.dataset.part)
    return {x,y,hit:el.contains(node)||dot&&node?.tagName==="CANVAS",cover:node?.className?.baseVal??node?.className,idx,kind:el.className}
   },[name,j,dot])
   if(!target){notes.push([k,id,name,'changed state']);continue}
   if(!target.hit){add([name,'occluded',target.cover,target.kind]);continue}
   if(target.idx<0){notes.push([k,id,name,'dynamic']);continue}
   if(MOB)await p.touchscreen.tap(target.x,target.y);else await p.mouse.click(target.x,target.y)
   const q=await p.evaluate(async()=>{
    await new Promise(r=>requestAnimationFrame(r))
    const s=StudyRoom.active().specimen()
    return [p.part,s?.index,s?.name,document.querySelector('.atlasName')?.textContent,!!s?.inspectable,!!s?.inspecting]
   })
   used++;count++;attempts++
   if(q[0]!==target.idx||q[1]!==target.idx||!q[2]||q[2]!==name||q[2]!==q[3]||!q[4]||q[5])add([name,target.idx,q])
  }
  if(tags.length&&!used)notes.push([k,id,'none selected'])
  if(before<issues.length&&issues.length<70)await p.screenshot({path:PROOF+'/'+TAG+'-pick-'+id+'.jpg',quality:92})
  n++;z++
  if(z%20===0)console.log('progress',k,z,count,issues.length,notes.length)
 }
 console.log('done',k,z,count,'issues',issues.length,'notes',notes.length);counter[k]={lessons:z,clicks:count};record()
 await p.close()
 }
}catch(e){console.log('FAIL',k,id,e.stack.slice(0,736));process.exitCode=1}finally{await browser.close();record();console.log('TOTAL',n,attempts,issues.length,notes.length)}
})()

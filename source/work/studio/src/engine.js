import {observer} from './observe.js'
import {labelAt,pathFor,directPath,pinTarget,tapSlop,connectPin} from './targets.js'
import {scenePrint} from './scene-print.js'
import {restoreGLB} from './meshpack.js'
import {studio} from './surfaces.js'
import {makeEditor} from './direct.js'
import * as T from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js'
import {create} from '../__GROUP__/scenes.js'
import {outline,layoutPins} from './callouts.js'
import {gallery} from '../edition/gallery.js'


// Orbit only when a second perspective reveals a physical structure.
const spatial = {
 zh:new Set('peachStone oilSkill typeCase loomSong whaleWind bookPond'.split(' ')),
 bio:new Set('cellMap waterCell cellRatio stoma flowerFruit seedling bloodLoop heartVolume breath digestion reflex nephronRoutes scopeArea strandRatio'.split(' ')),
 geo:new Set('globe coord localTime seasons datelineFlight sunIncline contour plates rainSlope snowLine waterBalance rainBudget'.split(' ')),
 chem:new Set('electron nuclide ion molecule carbonRail'.split(' '))
}
export const canOrbit=(sub,mod)=>mod.gallery?mod.gallery.orbit!==false:!!spatial[sub]?.has(mod.id)&&!mod.unit&&!mod.reason
let current=null,renderer,envMap,assets,serial=0
const asset=key=>loadScene(key)
const loadScene=async key=>{
 assets??=JSON.parse(document.getElementById('library3').textContent)
 let uri=assets.$campus?window.parent.campus.readAsset(assets.$campus,key):assets[key];if(!uri)throw Error('未找到模型 '+key)
 let raw
 if(Uint8Array.fromBase64)raw=Uint8Array.fromBase64(uri)
 else{const text=atob(uri);raw=new Uint8Array(text.length);for(let i=0;i<text.length;i++)raw[i]=text.charCodeAt(i)}
 const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 return (await new GLTFLoader().parseAsync(restoreGLB(buf),'')).scene
}
function makeRenderer(){
 if(renderer)return renderer.getContext().isContextLost()?null:renderer
 // Disabled web graphics are a supported configuration. Check on the same
 // canvas we render to, without allocating a second WebGL context.
 const canvas=document.createElement('canvas')
 const options={alpha:true,antialias:true,powerPreference:'low-power',preserveDrawingBuffer:false}
 const context=canvas.getContext('webgl2',options)
 if(!context)return null
 const w=new T.WebGLRenderer({...options,canvas,context})
 w.outputColorSpace=T.SRGBColorSpace
 w.setClearColor(0,0)
 w.setPixelRatio(Math.min(1.85,window.devicePixelRatio||1))
 w.domElement.tabIndex=0
 const room=new RoomEnvironment(),pmrem=new T.PMREMGenerator(w)
 envMap=pmrem.fromScene(room,.028);room.dispose();pmrem.dispose()
 w.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();current?.failed?.()})
 renderer=w;return w
}
function disposeGraph(group){
 const mats=new Set(),geos=new Set(),tex=new Set()
 group.traverse(g=>{if(g.userData.template)return;if(g.geometry)geos.add(g.geometry);if(g.material)[g.material].flat().forEach(i=>mats.add(i));if(g.isInstancedMesh)g.dispose()})
 geos.forEach(g=>g.dispose());for(const v of mats){for(const x of Object.values(v))if(x?.isTexture&&x!==envMap?.texture)tex.add(x);v.dispose()}
 tex.forEach(x=>{x.dispose();x.source?.data?.close?.()})
}
export function clear3(){
 serial++;current?.dispose();current=null
}
export function active3(){return current}
export function usePrint(box,mod,lesson,read){
 if(!mod.dialog&&!mod.readingSet)return false
 clear3()
 current=scenePrint(box,mod,lesson,read)
 return !!current
}
export async function present3(box,sub,mod,lesson,handlers,forceCard=false){
 clear3();const tag=serial,renderer=makeRenderer()
 if(!renderer){handlers.failed();return}
 const can=renderer.domElement
 const {params,refresh:read,focus:explain,failed}=handlers
 const scene=new T.Scene(),root=new T.Group(),camera=new T.OrthographicCamera(-1,1,1,-1,.001,2000)
 const rotatable=canOrbit(sub,mod)&&!forceCard
 const lever=sub==='phy'&&mod.id==='lever'
 box.dataset.orbit=String(rotatable)
 can.setAttribute('aria-label',mod.name+'。'+(rotatable?'拖动或使用方向键旋转，双指或滚轮缩放':lever?'点刻度移动钩码，拖动钩码改变力臂，点钩码调节重力':mod.unit||mod.reason?'点按模型或用回车键观察，选择答案后查看解析':'点按模型调节，双指或滚轮缩放'))
 const section=!!mod.gallery||['cellMap','waterCell'].includes(mod.id)
 const hasFlow=['waterBalance','rainBudget','snowLine','rainSlope'].includes(mod.id)
 const labModel=!!mod.gallery||['mitosis','meiosis'].includes(mod.id)||(sub==='chem'&&spatial.chem.has(mod.id))
 const reading=!!mod.readingSet&&!forceCard
 const mask=labModel||reading?outline():null
 let lead=labModel||section||(sub==='bio'&&['stoma','flowerFruit','breath','bloodLoop','strandRatio','reflex','nephronRoutes','seedling','leafCarbon','lightBalance','scopeArea','retinalFocus','digestion'].includes(mod.id))
 if(lead)box.classList.add('hasPointers')
 const labels=[],actions=box.querySelector('.vActions'),area=box.querySelector('.vFrame'),hint=box.querySelector('.vHint')
 let api=null,live=false,pending=0,dirty=true,paused=false,autoplay=false,stamp=0,life=0,scale=1,distance=10,down=null,drag=0,dead=false
 const hem=new T.HemisphereLight(0xfffbf8,0xd5e4ff,1.87),key=new T.DirectionalLight(0xfff8ee,1.96),rim=new T.DirectionalLight(0xe6f6ff,1.18)
 key.position.set(-4,7,4);rim.position.set(3,2,-3)
 scene.add(root,hem,key,rim);scene.environment=envMap.texture;scene.environmentIntensity=.42
 const rig=studio(T,renderer,scene,root,key,hem,rim,sub,mod.id,forceCard,false,!!mod.gallery)
 area.prepend(can)
 const ctl=new OrbitControls(camera,can);ctl.enableRotate=rotatable;ctl.enableDamping=false;ctl.enablePan=false;ctl.zoomSpeed=.85;ctl.minZoom=.32;ctl.maxZoom=4.2;ctl.minPolarAngle=.035;ctl.maxPolarAngle=Math.PI-.035;ctl.autoRotateSpeed=1.2
 const center=new T.Vector3(),home=new T.Vector3(),proj=new T.Vector3(),ray=new T.Raycaster(),mouse=new T.Vector2()
 let fixedPins=null
 const visible=x=>x.visible&&(!x.parent||visible(x.parent))
 function label(text,xyz,props={}){
  let o=new T.Object3D(),el=document.createElement('span');el.className='vLabel';el.textContent=text;el.style.color=props.color||'';o.element=el
  if(xyz?.isVector3)o.position.copy(xyz);else o.position.fromArray(xyz)
  if(lead||hasFlow||props.ink){
   const l=document.createElement('span');l.className='vGuide';l.hidden=true;o.guide=l;l.style.setProperty("--marker",props.color||"#2676e9")
   if(!dead)area.append(l)
  }
  labels.push(o);(props.parent||root).add(o);if(!dead)area.appendChild(el)
  if(live)queueMicrotask(()=>{if(!dead)armTag(o)})
  return o
 }
 function focus(o,name,desc){if(o)o.userData.lessonNote=[name,desc]}
 function refresh(){dirty=true;if(live&&!paused&&!pending&&!dead)pending=requestAnimationFrame(frame)}
 // Read dimensions together, then place pins in screen space in a single
 // write pass. Avoid the reflow per label that stalls dragging on projectors.
 function positionLabels(){
  const used=[],w=area.clientWidth,h=area.clientHeight
  for(const o of labels){
   const e=o.element
   if(!visible(o)||!o.parent||(o.userData.faceTest&&!o.userData.faceTest(camera))){
    if(!e.hidden)e.hidden=true
    if(o.guide&&!o.guide.hidden)o.guide.hidden=true
    continue
   }
   if(o.userData.aim){
    // Choose an exposed representative from a set of equivalent particles.
    // The associated text keeps its normal activation and edit behaviour.
    let score=-Infinity,best=null
    for(const mesh of o.userData.aim){
     if(!visible(mesh))continue
     proj.setFromMatrixPosition(mesh.matrixWorld).applyMatrix4(camera.matrixWorldInverse)
     const value=o.userData.nearest?proj.z:proj.z+(o.userData.side||1)*proj.x*1.14+proj.y*.32
     if(value>score){best=mesh;score=value}
    }
    if(best)proj.setFromMatrixPosition(best.matrixWorld).project(camera)
    else o.getWorldPosition(proj).project(camera)
   }else o.getWorldPosition(proj).project(camera)
   const x=(proj.x+1)*w/2,y=(1-proj.y)*h/2
   const hidden=x<0||x>w||y<0||y>h||Math.abs(proj.z)>1
   if(e.hidden!==hidden)e.hidden=hidden
   if(hidden&&o.guide&&!o.guide.hidden)o.guide.hidden=true
   if(!hidden)o.screen=[x,y]
  }
  const labelsAside=reading&&w>=316&&h>=188&&camera.zoom<=1.32
  if(reading&&area.classList.contains('inkSpots')!==labelsAside)area.classList.toggle('inkSpots',labelsAside)
  const shown=labels.filter(o=>!o.element.hidden&&o.element.offsetWidth)
  const rects=shown.map(o=>[o.element.offsetWidth,o.element.offsetHeight])
  const landscape=w>=474&&h>=125&&w>h*2.14
  const leader=labelsAside||((lead&&w>302&&(h>233||mod.gallery&&h>=170))||(landscape&&(lead||hasFlow)))&&camera.zoom<=1.28
  // Very short displays have ample space either side of the model. Keep the
  // labels outside its silhouette and sort each side by projected screen Y.
  const slots=new Map()
  if(leader&&landscape){
   const order=[...shown].sort((a,b)=>a.screen[0]-b.screen[0]),half=Math.ceil(order.length/2)
   for(const [j,side] of [order.slice(0,half),order.slice(half)].entries()){
    side.sort((a,b)=>a.screen[1]-b.screen[1])
    side.forEach((o,i)=>slots.set(o,{left:!j,y:h*(i+.5)/side.length}))
   }
  }
  // When only the selected swatch changes, keep exactly the same solution:
  // re-scoring crowded labels repeatedly can move them between a pair of taps.
  let placements=null
  if(leader&&mask&&shown.length){
   const memory=mod.gallery&&fixedPins
   if(memory&&memory.w===w&&memory.h===h&&memory.shown.length===shown.length&&shown.every((o,i)=>{
    const prev=memory.slots[i]
    return prev&&memory.shown[i]===o&&prev.x===o.screen[0]&&prev.y===o.screen[1]&&memory.rects[i][0]===rects[i][0]&&memory.rects[i][1]===rects[i][1]
   }))placements=memory.slots
   else placements=layoutPins(w,h,shown,rects,mask.cost(w,h,camera))
   if(mod.gallery)fixedPins={w,h,shown,slots:placements,rects}
  }else fixedPins=null
  const narrow=w<601
  for(const [idx,o] of shown.entries()){
   const e=o.element,[x,y]=o.screen,[ew,eh]=rects[idx]
   let a=clamp(x-ew*.5,5,w-ew-5),b=clamp(y-eh*.56,5,h-eh-5)
   // Pull just the active word clear of a miniature. Leave a small, exact
   // anchor on the prop while it moves and keep the other reading spots compact.
   const ink=!labelsAside&&e.classList.contains('inkPin')&&e.classList.contains('selected')&&w>264&&h>159
   const placement=placements?.[idx]
   const slot=slots.get(o),left=slot?slot.left:x<w*.49
   if(ink){
    const side=x<w*.5?-1:1
    const up=y<h*.58?-1:1
    const px=clamp(w*.058,16,51),py=clamp(h*.092,18,56)
    a=clamp(x+(side<0?-ew-px:px),6,w-ew-6)
    b=clamp(y+(up<0?-eh-py:py),6,h-eh-6)
    if(Math.abs(b+eh*.5-y)<eh&&Math.abs(a+ew*.5-x)<ew*.65)b=clamp(y+(up>0?-eh-py:py),5,h-eh-5)
   }else if(placement){a=placement.a;b=placement.b}
   else if(slot){
    const inset=Math.max(9,(w-h*1.97)/2-ew-14)
    a=left?Math.min(inset,x-ew-16):Math.max(w-inset-ew,x+16)
    a=clamp(a,5,w-ew-5)
    b=slot.y-eh*.5
   }else if(leader&&o.userData.offset){
    const [fx,fy]=o.userData.offset
    a=clamp(x-ew*.5+fx*w,5,w-ew-5);b=clamp(y-eh*.5+fy*h,6,h-eh-6)
   }else if(leader){
    const pad=narrow?.019:.058,span=narrow?29:66
    a=left?Math.max(7,Math.min(w*pad,x-ew-span)):Math.min(w-ew-7,Math.max(w*(1-pad)-ew,x+span))
    const shift=narrow?Math.min(h*.2,w*.175):0
    b=clamp(b+(y<h*.48?-(shift||44):y<h*.51&&!narrow?-17:shift||38),6,h-eh-6)
   }
   // Find the closest unoccupied vertical slot, trying both directions.
   const top=b,sign=y<h*.5?1:-1
   for(let attempt=0;!placement&&attempt<12;attempt++){
    const offset=Math.ceil(attempt/2)*(eh+4)*(attempt%2===0?-1:1)*sign
    b=clamp(top+offset,4,h-eh-4)
    if(!used.some(([l,t,r,s])=>l<a+ew+3&&r>a-3&&t<b+eh+2&&s>b-2))break
   }
   const pointed=ink||leader
   if(o.guide&&o.guide.hidden===pointed)o.guide.hidden=!pointed
   if(pointed){
    const dx=(ink?clamp(x,a+eh*.42,a+ew-eh*.42):placement?placement.ex:o.userData.offset&&!slot?clamp(x,a+3,a+ew-3):a+(left?ew-2:2))-x,dy=(placement?placement.ey:b+eh/2)-y
    o.arm=[dx,dy]
    let ruler=o.guide;ruler.style.width=Math.hypot(dx,dy)+'px'
    ruler.style.transform='translate3d('+x+'px,'+y+'px,0) rotate('+Math.atan2(dy,dx)+'rad)'
   }
   o.bounds=[a,b,a+ew,b+eh];used.push(o.bounds)
   e.style.transform=`translate3d(${Math.round(a)}px,${Math.round(b)}px,0)`
  }
 }
 // For flat sections and deep specimens, rotating can change the projected
 // height by a factor of two. Keep a few silhouette samples within the stage
 // without changing the user's zoom factor or the current orbit centre.
 const adaptive=rotatable||reading||labModel||section||hasFlow||mod.id==='lens'
 const clamp=(x,l,h)=>Math.min(h,Math.max(l,x))
 const probe=new T.Vector3(),mm=new T.Matrix4()
 let aspect=1,half=1,dimensions=''
 function fitProjection(){
  const w=area.clientWidth,h=area.clientHeight
  if(!w||!h)return
  aspect=w/h
  let hh=half
  if(adaptive){
   mask?.reset()
   camera.updateMatrixWorld();root.updateWorldMatrix(true,true)
   root.traverseVisible(o=>{
    if(!o.isMesh||o.isInstancedMesh||o.userData.noFit)return
    const a=o.geometry.attributes.position
    if(!a)return
    mm.multiplyMatrices(camera.matrixWorldInverse,o.matrixWorld)
    const stride=Math.max(1,Math.floor(a.count/648))
    for(let i=0;i<a.count;i+=stride){
     probe.fromBufferAttribute(a,i).applyMatrix4(mm)
     if(mask)mask.vertex(probe.x,probe.y)
     hh=Math.max(hh,1.043*Math.abs(probe.x)/aspect,1.043*Math.abs(probe.y))
    }
   })
  }
  if(mod.id==='lens'){
   // Include the image-tip label extent in the fit on short projection
   // screens. Keep the user's manual camera zoom as a separate multiplier.
   const yPad=Math.max(.57,1-Math.min(80,Math.max(34,h*.12))/h)
   for(const label of labels){
    if(!visible(label))continue
    label.getWorldPosition(probe).applyMatrix4(camera.matrixWorldInverse)
    hh=Math.max(hh,Math.abs(probe.y)/yPad,1.044*Math.abs(probe.x)/aspect)
   }
  }
  const sig=hh+'/'+aspect
  if(sig===dimensions)return
  dimensions=sig
  camera.left=-hh*aspect;camera.right=hh*aspect;camera.top=hh;camera.bottom=-hh;camera.updateProjectionMatrix()
 }
 function frame(now){
  pending=0;if(dead||!live||paused||!area.isConnected)return
  const dt=stamp?Math.min(.08,Math.max(0,(now-stamp)/1e3)):0
  if((dirty||dt>(api.interval||.03))&&area.clientWidth>0){
   try{
    if(autoplay)ctl.update(dt)
    if(api.tick){life+=dt;api.tick(life,dt)}
    if(adaptive&&(dirty||autoplay))fitProjection()
    renderer.render(scene,camera);inspector.draw()
    if(dirty||autoplay||!adaptive||api.activePins)positionLabels()
    dirty=false;stamp=now
   }catch(e){console.error('三维场景更新失败',e);paused=true;failed();return}
  }
  if(!pending&&!paused&&!document.hidden&&(autoplay||(api.tick&&api.running?.()!==false)))pending=requestAnimationFrame(frame)
 }
 function resize(){
  if(dead||!live)return
  edit.dismiss()
  const w=area.clientWidth,h=area.clientHeight;if(w<4||h<4)return
  half=Math.max(hFit,wFit/(w/h))/2*scale
  fitProjection()
  // Ground the display shadow under the fitted object, including tall mobile canvases.
  if(!lever)area.style.setProperty('--contact',Math.max(0,50-50*lowest/half-(section?8.5:6.4)).toFixed(2)+'%')
  area.classList.toggle('wideFrame',w>h*2.14)
  area.style.setProperty('--floor-size',Math.min(w*.88,h*wFit/half*.56).toFixed(1)+'px')
  renderer.setSize(w,h,false);refresh()
 }
 const ro=new ResizeObserver(resize)
 let wFit=1,hFit=1,lowest=.45
 function findFit(){
  api.beforeFit?.()
  root.updateWorldMatrix(true,true)
  const b=new T.Box3(),q=new T.Vector3(),mat=new T.Matrix4(),vol=new T.Box3()
  const pieces=[]
  root.traverseVisible(x=>{
   if(!(x.isMesh||x.isLine||x.isPoints)||x.userData.noFit||x.material?.visible===false)return
   const g=x.isInstancedMesh?x:x.geometry
   if(!g.boundingBox)g.computeBoundingBox()
   if(!g.boundingBox||g.boundingBox.isEmpty())return
   pieces.push([g,x]);b.union(vol.copy(g.boundingBox).applyMatrix4(x.matrixWorld))
  })
  // The largest teaching state defines the frame for moving fronts and
  // transects. A hidden cloud or a dry river bed must not change framing.
  const bounds=api.extent?.map(p=>new T.Vector3(...p))
  if(bounds)for(const point of bounds)b.expandByPoint(point)
  if(b.isEmpty()||!Number.isFinite(b.max.x))throw Error('三维场景未就绪')
  b.getCenter(center)
  if(api.center)center.fromArray(api.center)
  let size=b.getSize(q).length()
  distance=Math.max(size*2.6,1)
  camera.far=distance*5;home.fromArray(api.view||[.35,.24,1]).normalize().multiplyScalar(distance).add(center)
  camera.position.copy(home);ctl.target.copy(center);camera.lookAt(center);camera.updateMatrixWorld(true)
  let xMax=0,yMax=0,bx=new T.Box3()
  for(const [g,x] of pieces){
   mat.multiplyMatrices(camera.matrixWorldInverse,x.matrixWorld)
   let a=g.attributes?.position
   if(a&&!x.isInstancedMesh&&a.count<190000){
    for(let j=0;j<a.count;j+=Math.max(1,Math.floor(a.count/30000)))bx.expandByPoint(q.fromBufferAttribute(a,j).applyMatrix4(mat))
   }else bx.union(vol.copy(g.boundingBox).applyMatrix4(mat))
  }
  if(bounds)for(const point of bounds)bx.expandByPoint(q.copy(point).applyMatrix4(camera.matrixWorldInverse))
  xMax=Math.max(Math.abs(bx.max.x),Math.abs(bx.min.x));yMax=Math.max(Math.abs(bx.max.y),Math.abs(bx.min.y))
  lowest=Math.abs(bx.min.y)
  wFit=Math.max(.01,xMax*2.22);hFit=Math.max(.01,yMax*2.22)
  if(api.fit&&Number.isFinite(api.fit))scale=api.fit
  ctl.update();resize()
 }
 const edit=makeEditor({box,area,mod,read,params,explain})
 const inspector=observer({box,area,mod,read,camera,T,visible,edit,refresh})
 let focusPrevious=null,inspection=null
 function syncInspection(){
  if(!api?.inspect)return
  const part=api.specimen()
  if(!part?.inspectable)return
  const info=box.querySelector('.vInfo')
  if(!part.show||typeof covered!=='undefined'&&covered)explain()
  else if(info&&!info.hidden&&part.name!==info.querySelector('b')?.textContent)explain(part.name,part.note)
  const requested=part.inspecting
  const quick=box.querySelector('.partZoom')
  if(quick){
   quick.hidden=!part.show||requested
   quick.title=part.show?'单独观察'+part.name:'单独观察'
   quick.setAttribute('aria-label',quick.title)
  }
  if(requested){
   if(!focusPrevious){
    rotate(false)
    focusPrevious={pos:camera.position.clone(),zoom:camera.zoom}
    camera.zoom=1;camera.position.copy(home);camera.lookAt(center)
    ctl.update();camera.updateProjectionMatrix()
    inspection=document.createElement('button')
    inspection.type='button';inspection.className='inspectBack';inspection.dataset.ui='inspect'
    area.append(inspection)
    box.classList.add('inspecting')
    box.querySelector('.vInfo').hidden=true
    const layers=box.querySelector('[data-ui="extra-0"]')
    if(layers)layers.hidden=true
   }
   const caption=part.name+'　·　'+(part.gallery?'返回完整模型':'返回完整细胞')
   if(inspection.textContent!==caption)inspection.textContent=caption
  }else if(focusPrevious){
   rotate(false)
   camera.zoom=focusPrevious.zoom;camera.position.copy(focusPrevious.pos)
   camera.lookAt(center);ctl.update();camera.updateProjectionMatrix()
   inspection.remove();focusPrevious=inspection=null
   box.classList.remove('inspecting')
   const layers=box.querySelector('[data-ui="extra-0"]')
   if(layers)layers.hidden=false
  }
  const thumb=box.parentElement?.querySelector('.atlasFigure[data-ui=inspect]')
  if(thumb){
   thumb.setAttribute('aria-pressed',String(requested))
   thumb.setAttribute('aria-label',requested?'返回完整模型':'单独观察'+part.name)
   thumb.title=thumb.getAttribute('aria-label')
  }
 }
 function update(){if(!live||dead)return;api.update?.(...read());syncInspection();edit.sync();inspector.sync();refresh()}
 let swipe=5,moving=null,roll=null,hoverFrame=0,lastHover=0,press=null
 const genericTip=lever?'点刻度移动钩码，点钩码或读数调节':'点按模型调节参数'
 function aim(e){
  const r=can.getBoundingClientRect()
  mouse.set((e.clientX-r.left)*2/r.width-1,1-(e.clientY-r.top)*2/r.height)
  ray.setFromCamera(mouse,camera)
  ray.params.Line.threshold=(camera.right-camera.left)*4/(camera.zoom*r.width)
  ray.params.Points.threshold=ray.params.Line.threshold*1.5
  return r
 }
 function hits(e){
  const r=aim(e)
  const x=(e.clientX-r.left)*area.clientWidth/r.width,y=(e.clientY-r.top)*area.clientHeight/r.height
  const {exact,stroke}=labelAt(labels,x,y,e.pointerType==='touch')
  if(exact&&visible(exact))return pinTarget(exact,T)
  let items=[],hit=false,soft=0
  // Transparent glass and passive frames can surround an active object.
  // Keep the nearest explanatory note only until a real control is found.
  for(const h of ray.intersectObject(root,true)){
   const obj=h.object
   if(!visible(obj)||obj.material?.visible===false||obj.userData.ignorePointer)continue
   hit=true
   const path=pathFor(h)
   if(directPath(path)){
    if(obj.userData.pickLayer){
     if(obj.userData.pickLayer>soft){soft=obj.userData.pickLayer;items=path}
     continue
    }
    items=path;break
   }
   if(!items.length&&path.length)items=path
  }
  // A narrow white leader can also be selected. Prefer the actual visible
  // part at a crossing, especially on a phone where the paths are short.
  if(stroke&&visible(stroke)&&(!directPath(items)||stroke.userData.pick&&items[0]?.data.pick===stroke.userData.pick))return pinTarget(stroke,T)
  // Give tiny controls a stable screen-space target, including on a phone.
  // A direct hit wins. Anchor the drag on the pointer ray to avoid a jump.
  if(api.dragAnchors&&(!directPath(items)||api.handleRadius&&!items.some(i=>i.data.drag))){
   let best=(api.handleRadius||17)+(e.pointerType==='mouse'?0:7),near=null
   const probe=new T.Vector3()
   for(const o of api.dragAnchors){
    if(!o.userData.drag||!visible(o))continue
    o.getWorldPosition(probe).project(camera)
    const gap=Math.hypot((probe.x-mouse.x)*r.width,(probe.y-mouse.y)*r.height)/2
    if(gap<best&&Math.abs(probe.z)<=1){best=gap;near=o}
   }
   if(near){
    hit=true
    items=pathFor({object:near,point:ray.ray.closestPointToPoint(near.getWorldPosition(probe),new T.Vector3())})
   }
  }
  return {items,hit}
 }
 function hover(e){
  if(!live||paused||down||dead||e.pointerType!=='mouse')return
  roll=e
  if(hoverFrame)return
  hoverFrame=requestAnimationFrame(now=>{
   hoverFrame=0
   if(down||dead||paused||!roll)return
   if(now-lastHover<28){hover(roll);return}
   lastHover=now
   const {items,hit}=hits(roll),obj=items.find(a=>a.data.pick||a.data.drag||a.data.adjust||a.data.observe)?.data
   can.style.cursor=obj?.cursor||(obj?.drag?'grab':obj||hit&&edit.enabled||items.length?'pointer':'')
   const tip=inspector.hint(items,roll)?'':obj?.tip||(obj?.drag?'拖动调节，点按查看':obj?.pick?'点按操作':hit&&edit.enabled?genericTip:'')
   if(can.title!==tip)can.title=tip
  })
 }
 function pointerStart(e){
  if(!live||dead||paused)return
  if(down||!e.isPrimary){drag=100;moving=null;press=null;return}
  if(e.button!==0)return
  edit.dismiss();inspector.hideTip();rotate(false)
  down=e;drag=0;roll=null;swipe=tapSlop(e)
  press=hits(e)
  if(press.tag&&!mod.gallery&&!press.tag.userData.drag)return
  for(const {hit,data} of press.items){
   if(!data.drag)continue
   moving=data.drag(ray.ray,hit)
   if(typeof moving==='function'){
    ctl.enableRotate=false
    can.style.cursor=data.cursor||'grabbing'
    break
   }
   moving=null
  }
 }
 function act(e,fn){
  const snapshot=edit.enabled?{...read()[0]}:null
  const result=fn()
  if(snapshot&&!section&&!mod.gallery)edit.flash(snapshot,e)
  refresh();return result
 }
 function pointerMove(e){
  if(!down){hover(e);return}
  if(e.pointerId!==down.pointerId)return
  const old=drag
  drag=Math.max(drag,Math.hypot(e.clientX-down.clientX,e.clientY-down.clientY))
  if(drag<swipe){
   if(e.type==='pointermove')e.stopImmediatePropagation()
   return
  }
  if(old<swipe){explain();inspector.clear()}
  if(moving){aim(e);act(e,()=>moving(ray.ray))}
 }
 function cancel(e){
  if(e&&e.pointerId!==down?.pointerId)return
  moving=null;down=null;press=null;ctl.enableRotate=rotatable;can.style.cursor=''
 }
 function activate(e,target){
  explain();inspector.clear()
  const {items,hit}=target
  const selection=inspector.target(items)
  if(selection){inspector.picked(selection,e,api?.report);return}
  const direct=items.find(a=>a.data.pick||a.data.adjust)
  const note=items.find(a=>a.data.lessonNote)?.data.lessonNote
  if(direct?.data.pick){
   const result=act(e,()=>direct.data.pick(direct.hit.uv,direct.hit))
   if(result!==false)return
  }
  if(!hit)return
  const keys=direct?.data.adjust||items.find(a=>a.data.adjust)?.data.adjust
  edit.show(e,keys,direct?.data.lessonNote||note)
 }
 function pointerEnd(e){
  if(!down||e.pointerId!==down.pointerId)return
  if(drag<swipe&&(e.clientX!==down.clientX||e.clientY!==down.clientY))pointerMove(e)
  const target=press
  cancel()
  if(!target||drag>=swipe||e.button!==0)return
  activate(e,target)
 }

 function rotate(on){if(!rotatable)return;autoplay=ctl.autoRotate=on;box.querySelector('[data-ui=spin]')?.setAttribute('aria-pressed',String(on));refresh()}
 function command(a){
  if(!live||dead)return
  edit.dismiss();inspector.clear()
  if((a==='inspect'||a==='partView')&&api.inspect){explain();api.inspect(!api.specimen().inspecting);syncInspection()}
  if(a==='spin')rotate(!autoplay)
  if(a==='restore'){explain();if(api.inspect){api.inspect(false);syncInspection()}rotate(false);findFit();camera.position.copy(home);ctl.target.copy(center);camera.zoom=1;camera.lookAt(center);ctl.update()}
  if(a==='in'||a==='out')camera.zoom=T.MathUtils.clamp(camera.zoom*(a==='in'?1.2:1/1.2),ctl.minZoom,ctl.maxZoom)
  if(a.startsWith('extra-'))api.actions[+a.slice(6)]?.run(actions.querySelector('[data-ui="'+a+'"]'))
  camera.updateProjectionMatrix();refresh()
 }
 function keys(e){
  if((e.key==='Enter'||e.key===' ')&&edit.enabled){
   e.stopImmediatePropagation();e.preventDefault()
   const r=can.getBoundingClientRect()
   edit.show({clientX:r.left+r.width*.5,clientY:r.top+r.height*.48})
   box.querySelector('.vTune input,.vTune select')?.focus();return
  }
  if(!rotatable)return
  const len={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key]
  if(!len)return
  e.stopImmediatePropagation();e.preventDefault()
  const s=new T.Spherical().setFromVector3(camera.position.clone().sub(ctl.target));s.theta+=len[0]*.14;s.phi+=len[1]*.14;s.makeSafe()
  camera.position.setFromSpherical(s).add(ctl.target);ctl.update();refresh()
 }
 function leaveCanvas(){
  inspector.hideTip();roll=null;can.title=''
  if(!down)can.style.cursor=''
 }
 function armTag(o){
  // Dynamic labels may be created after the initial camera fit. Bind once,
  // but read the latest callback, caption and values at activation time.
  const d=o.userData
  if(api?.readPin&&!d.pick&&!d.observe){
   const note=d.lessonNote
   d.pick=()=>{
    if(note)api.report(...note.map(v=>typeof v==='function'?v():v))
    else api.readPin(o)
   }
   d.tip='查看标注说明'
  }
  if(!d.pick&&!d.adjust&&!d.observe&&!d.lessonNote&&!mod.unit&&!mod.reason&&edit.enabled){
   d.adjust=[]
   d.tip='查看并调节相关参数'
   d.lessonNote=[()=>o.element.textContent,mod.formula||mod.question||'']
  }
  if(!d.pick&&!d.adjust&&!d.observe&&!d.lessonNote)return
  connectPin(o,()=>rotate(false),(e,key)=>{
   if(!live||dead||paused||!visible(o))return
   rotate(false);edit.dismiss()
   activate(e,pinTarget(o,T))
   if(key)box.querySelector('.vTune input,.vTune select')?.focus({preventScroll:true})
  })
 }
 const events={pointerleave:leaveCanvas,pointerdown:pointerStart,pointermove:pointerMove,pointerup:pointerEnd,pointercancel:cancel,lostpointercapture:cancel,keydown:keys}
 const dispose=()=>{
  dead=true;cancel();inspector.dispose();cancelAnimationFrame(hoverFrame);can.title='';edit.dismiss();ro.disconnect();cancelAnimationFrame(pending);ctl.dispose()
  for(const [k,e] of Object.entries(events))can.removeEventListener(k,e,k==='pointerdown'||k==='pointermove')
  rig.dispose();api?.dispose?.();labels.forEach(x=>{x.element.remove();x.guide?.remove()});can.remove();disposeGraph(root);actions.innerHTML=''
 }
 const pause=(v)=>{paused=v;if(v){edit.dismiss();inspector.hideTip();cancel();cancelAnimationFrame(pending);pending=0}else{stamp=0;resize();refresh()}}
 current={sequence:()=>api?.entries, specimen:()=>api?.specimen?.(),dispose,update,command,refresh,pause,failed,resize,dismiss:()=>edit.dismiss()||inspector.clear(),get ready(){return live},get dynamic(){return !!api?.tick},info:()=>({rotatable,polar:ctl.getPolarAngle(),azimuth:ctl.getAzimuthalAngle(),zoom:camera.zoom,geometries:renderer.info.memory.geometries,calls:renderer.info.render.calls,triangles:renderer.info.render.triangles})}
 function reframe(){if(!live||dead)return;findFit();camera.updateProjectionMatrix();refresh()}
 const args={T,reframe,identify:inspector.identify,closeUp:()=>command('inspect'),seek:handlers.seek,finish:rig.finish,subject:sub,id:mod.id,m:mod,p:read()[0],base:lesson,load:asset,label,root,refresh,params,focus,explain,area,cue:(i)=>{const owner=box.closest('main')?.reader;if(owner)owner.cue(i);else params({line:i})}}
 try{
  if(mod.gallery)api=await gallery(args)
  else if(!forceCard&&mod.id!=='customAI')api=await create(args)
  if(!api&&!dead)throw Error('未载入场景 '+mod.id)
  if(dead||serial!==tag){api?.dispose?.();rig.dispose();disposeGraph(root);return}
  for(const [k,e] of Object.entries(events))can.addEventListener(k,e,k==='pointerdown'||k==='pointermove')
  ctl.addEventListener('change',refresh);ctl.addEventListener('start',()=>rotate(false))
  live=true;update();findFit();rig.configure();ro.observe(area)
  hint.textContent=api.hint||(rotatable?'点按模型调节 · 拖动旋转':edit.enabled?'点按模型调节参数':'')
  for(const o of labels)armTag(o)
  actions.replaceChildren()
  for(const [i,a] of (api.actions||[]).entries()){
   if(a.inline)continue
   const bt=document.createElement('button');bt.dataset.ui='extra-'+i;bt.textContent=a.name;actions.appendChild(bt)
  }
  if(['cellMap','waterCell','leafCarbon','lightBalance','rainSlope','snowLine','waterBalance','contour','profile'].includes(mod.id)){
    const b=document.createElement('button');b.dataset.ui='plate';b.textContent=sub==='bio'?'细胞图解':'地形图解';actions.appendChild(b)
  }
  box.dataset.ready='true';refresh()
 }catch(err){
  if(dead||tag!==serial)return
  console.error(sub,mod.id,err);clear3();failed()
 }
}

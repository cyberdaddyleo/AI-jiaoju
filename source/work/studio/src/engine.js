import {makeEditor} from './direct.js'
import * as T from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js'
import {create} from '../__GROUP__/scenes.js'
import {board} from './study.js'
// Orbit only when a second perspective reveals a physical structure.
const spatial = {
 bio:new Set('cellMap waterCell cellRatio stoma flowerFruit seedling bloodLoop heartVolume breath digestion reflex nephronRoutes scopeArea strandRatio'.split(' ')),
 geo:new Set('globe coord localTime seasons datelineFlight sunIncline contour plates rainSlope snowLine'.split(' ')),
 chem:new Set('electron nuclide ion molecule'.split(' '))
}
export const canOrbit=(sub,mod)=>!!spatial[sub]?.has(mod.id)&&!mod.unit&&!mod.reason
let current=null,renderer,envMap,assets,serial=0
let cardCache=null
const asset=async key=>{
 if(key==='card.glb'){
 if(!cardCache)cardCache=loadScene(key).then(o=>{o.traverse(g=>{if(g.geometry)g.userData.template=true});return o});
 return (await cardCache).clone()
 }
 return loadScene(key)
}
const loadScene=async key=>{
 assets??=JSON.parse(document.getElementById('library3').textContent)
 let uri=assets[key];if(!uri)throw Error('未找到模型 '+key)
 const raw=Uint8Array.fromBase64?Uint8Array.fromBase64(uri):Uint8Array.from(atob(uri),c=>c.charCodeAt(0))
 const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 return (await new GLTFLoader().parseAsync(buf,'')).scene
}
function makeRenderer(){
 if(renderer)return renderer
 const w=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power',preserveDrawingBuffer:false})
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
export async function present3(box,sub,mod,lesson,handlers,forceCard=false){
 clear3();const tag=serial,renderer=makeRenderer(),can=renderer.domElement
 const {params,refresh:read,focus:explain,failed}=handlers
 const scene=new T.Scene(),root=new T.Group(),camera=new T.OrthographicCamera(-1,1,1,-1,.001,2000)
 const rotatable=canOrbit(sub,mod)&&!forceCard
 const lever=sub==='phy'&&mod.id==='lever'
 box.dataset.orbit=String(rotatable)
 can.setAttribute('aria-label',mod.name+'。'+(rotatable?'拖动或使用方向键旋转，双指或滚轮缩放':lever?'点刻度移动钩码，拖动钩码改变力臂，点钩码调节重力':mod.unit||mod.reason?'点选答案，翻面查看解析':'点按模型调节，双指或滚轮缩放'))
 const lead=['cellMap','waterCell'].includes(mod.id)
 const labels=[],actions=box.querySelector('.vActions'),area=box.querySelector('.vFrame'),hint=box.querySelector('.vHint')
 let api=null,live=false,pending=0,dirty=true,paused=false,autoplay=false,stamp=0,life=0,scale=1,distance=10,down=null,drag=0,dead=false
 const hem=new T.HemisphereLight(0xfffbf8,0xd5e4ff,1.87),key=new T.DirectionalLight(0xfff8ee,1.96),rim=new T.DirectionalLight(0xe6f6ff,1.18)
 key.position.set(-4,7,4);rim.position.set(3,2,-3)
 scene.add(root,hem,key,rim);scene.environment=envMap.texture;scene.environmentIntensity=.42
 area.prepend(can)
 const ctl=new OrbitControls(camera,can);ctl.enableRotate=rotatable;ctl.enableDamping=false;ctl.enablePan=false;ctl.zoomSpeed=.85;ctl.minZoom=.32;ctl.maxZoom=4.2;ctl.minPolarAngle=.035;ctl.maxPolarAngle=Math.PI-.035;ctl.autoRotateSpeed=1.2
 const center=new T.Vector3(),home=new T.Vector3(),proj=new T.Vector3(),ray=new T.Raycaster(),mouse=new T.Vector2()
 const visible=x=>x.visible&&(!x.parent||visible(x.parent))
 function label(text,xyz,props={}){
  let o=new T.Object3D(),el=document.createElement('span');el.className='vLabel';el.textContent=text;el.style.color=props.color||'';o.element=el
  if(xyz?.isVector3)o.position.copy(xyz);else o.position.fromArray(xyz)
  if(lead){
   const l=document.createElement('span');l.className='vGuide';l.hidden=true;o.guide=l
   if(!dead)area.append(l)
  }
  labels.push(o);(props.parent||root).add(o);if(!dead)area.appendChild(el);return o
 }
 function focus(o,name,desc){if(o)o.userData.lessonNote=[name,desc]}
 function refresh(){dirty=true;if(live&&!paused&&!pending&&!dead)pending=requestAnimationFrame(frame)}
 function positionLabels(){
  let used=[],w=area.clientWidth,h=area.clientHeight
  for(const o of labels){
   const e=o.element;if(o.guide)o.guide.hidden=true
   if(!visible(o)||!o.parent){e.hidden=true;continue}
   o.getWorldPosition(proj).project(camera)
   const x=(proj.x+1)*w/2,y=(1-proj.y)*h/2
   if(x<0||x>w||y<0||y>h||Math.abs(proj.z)>1){e.hidden=true;continue}
   e.hidden=false
   let a=Math.min(w-e.offsetWidth-6,Math.max(6,x-e.offsetWidth*.5)),b=Math.max(10,Math.min(h-e.offsetHeight-6,y-e.offsetHeight*.56))
   const leader=lead&&w>600&&h>330&&camera.zoom<=1.28
   const left=x<w*.49
   if(leader){
    a=left?Math.max(8,Math.min(w*.143,x-e.offsetWidth-86)):Math.min(w-e.offsetWidth-8,Math.max(w*.79,x+86))
    b=Math.max(10,Math.min(h-e.offsetHeight-10,b+(y<h*.38?-44:y<h*.51?-17:38)))
   }
   for(let i=0;i<5;i++){
    if(!used.some(([l,t,r,s])=>l<a+e.offsetWidth+3&&r>a-3&&t<b+e.offsetHeight+2&&s>b-2))break
    b+=(y<h*.5?1:-1)*(e.offsetHeight+4)
   }
   if(leader){
    const dx=a+(left?e.offsetWidth-2:2)-x,dy=b+e.offsetHeight/2-y
    let ruler=o.guide;ruler.hidden=false;ruler.style.width=Math.hypot(dx,dy)+'px'
    ruler.style.transform='translate3d('+x+'px,'+y+'px,0) rotate('+Math.atan2(dy,dx)+'rad)'
   }
   o.bounds=[a,b,a+e.offsetWidth,b+e.offsetHeight];used.push(o.bounds)
   e.style.transform=`translate3d(${Math.round(a)}px,${Math.round(b)}px,0)`
  }
 }
 function frame(now){
  pending=0;if(dead||!live||paused||!area.isConnected)return
  const dt=stamp?Math.min(.08,Math.max(0,(now-stamp)/1e3)):0
  if((dirty||dt>.03)&&area.clientWidth>0){
   try{
    if(autoplay)ctl.update(dt)
    if(api.tick){life+=dt;api.tick(life,dt)}
    renderer.render(scene,camera);positionLabels();dirty=false;stamp=now
   }catch(e){console.error('三维场景更新失败',e);paused=true;failed();return}
  }
  if(!pending&&!paused&&!document.hidden&&(autoplay||api.tick))pending=requestAnimationFrame(frame)
 }
 function resize(){
  if(dead||!live)return
  edit.dismiss()
  const w=area.clientWidth,h=area.clientHeight;if(w<4||h<4)return
  const ratio=w/h,hh=Math.max(hFit,wFit/ratio)/2*scale
  camera.left=-hh*ratio;camera.right=hh*ratio;camera.top=hh;camera.bottom=-hh;camera.updateProjectionMatrix()
  renderer.setSize(w,h,false);refresh()
 }
 const ro=new ResizeObserver(resize)
 let wFit=1,hFit=1
 function findFit(){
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
  xMax=Math.max(Math.abs(bx.max.x),Math.abs(bx.min.x));yMax=Math.max(Math.abs(bx.max.y),Math.abs(bx.min.y))
  wFit=Math.max(.01,xMax*2.22);hFit=Math.max(.01,yMax*2.22)
  if(api.fit&&Number.isFinite(api.fit))scale=api.fit
  ctl.update();resize()
 }
 const edit=makeEditor({box,area,mod,read,params,explain})
 function update(){if(!live||dead)return;api.update?.(...read());edit.sync();refresh()}
 let moving=null,roll=null,hoverFrame=0,lastHover=0,press=null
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
  const r=aim(e),x=e.clientX-r.left,y=e.clientY-r.top
  const tag=labels.findLast(o=>!o.element.hidden&&o.bounds&&o.bounds[0]<=x&&x<=o.bounds[2]&&o.bounds[1]<=y&&y<=o.bounds[3])
  const items=[],seen=new Set()
  function add(h){
   if(!visible(h.object)||h.object.material?.visible===false)return
   for(let n=h.object;n;n=n.parent){
    if(seen.has(n))continue
    seen.add(n)
    let data=n.userData
    if(data.pick||data.drag||data.adjust||data.lessonNote)items.push({data,hit:h})
   }
  }
  if(tag){
   add({object:tag,point:tag.getWorldPosition(new T.Vector3())})
   if(tag.userData.pick||tag.userData.adjust||tag.userData.drag)return {items,hit:true}
  }
  let hit=!!tag
  for(const h of ray.intersectObject(root,true)){
   if(!visible(h.object)||h.object.material?.visible===false)continue
   hit=true;add(h)
  }
  return {items,hit}
 }
 function hover(e){
  if(!live||paused||down||dead||e.pointerType!=='mouse')return
  roll=e
  if(hoverFrame)return
  hoverFrame=requestAnimationFrame(now=>{
   hoverFrame=0
   if(down||dead||paused||!roll||now-lastHover<25)return
   lastHover=now
   const {items,hit}=hits(roll),obj=items.find(a=>a.data.pick||a.data.drag||a.data.adjust)?.data
   can.style.cursor=obj?.cursor||(obj?.drag?'grab':obj||hit&&edit.enabled||items.length?'pointer':'')
   const tip=obj?.tip||(obj?.drag?'拖动调节，点按查看':obj?.pick?'点按操作':hit&&edit.enabled?genericTip:'')
   if(can.title!==tip)can.title=tip
  })
 }
 function pointerStart(e){
  if(!live||dead||paused)return
  if(down||!e.isPrimary){drag=100;moving=null;press=null;return}
  if(e.button!==0)return
  edit.dismiss();rotate(false)
  down=e;drag=0
  press=hits(e)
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
  if(snapshot)edit.flash(snapshot,e)
  refresh();return result
 }
 function pointerMove(e){
  if(!down){hover(e);return}
  if(e.pointerId!==down.pointerId)return
  const old=drag
  drag=Math.max(drag,Math.hypot(e.clientX-down.clientX,e.clientY-down.clientY))
  if(drag>=5&&old<5)explain()
  if(moving&&drag>=5){aim(e);act(e,()=>moving(ray.ray))}
 }
 function cancel(e){
  if(e&&e.pointerId!==down?.pointerId)return
  moving=null;down=null;press=null;ctl.enableRotate=rotatable;can.style.cursor=''
 }
 function activate(e,target){
  explain()
  const {items,hit}=target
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
  if(drag<5&&(e.clientX!==down.clientX||e.clientY!==down.clientY))pointerMove(e)
  const target=press
  cancel()
  if(!target||drag>=5||e.button!==0)return
  activate(e,target)
 }

 function rotate(on){if(!rotatable)return;autoplay=ctl.autoRotate=on;box.querySelector('[data-ui=spin]')?.setAttribute('aria-pressed',String(on));refresh()}
 function command(a){
  if(!live||dead)return
  edit.dismiss()
  if(a==='spin')rotate(!autoplay)
  if(a==='restore'){rotate(false);findFit();camera.position.copy(home);ctl.target.copy(center);camera.zoom=1;camera.lookAt(center);ctl.update()}
  if(a==='in'||a==='out')camera.zoom=T.MathUtils.clamp(camera.zoom*(a==='in'?1.2:1/1.2),ctl.minZoom,ctl.maxZoom)
  if(a.startsWith('extra-'))api.actions[+a.slice(6)]?.run()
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
 const events={pointerdown:pointerStart,pointermove:pointerMove,pointerup:pointerEnd,pointercancel:cancel,lostpointercapture:cancel,keydown:keys}
 const dispose=()=>{
  dead=true;cancel();cancelAnimationFrame(hoverFrame);can.title='';edit.dismiss();ro.disconnect();cancelAnimationFrame(pending);ctl.dispose()
  for(const [k,e] of Object.entries(events))can.removeEventListener(k,e,k==='pointerdown')
  api?.dispose?.();labels.forEach(x=>{x.element.remove();x.guide?.remove()});can.remove();disposeGraph(root);actions.innerHTML=''
 }
 const pause=(v)=>{paused=v;if(v){edit.dismiss();cancel();cancelAnimationFrame(pending);pending=0}else{stamp=0;resize();refresh()}}
 current={dispose,update,command,refresh,pause,failed,resize,dismiss:edit.dismiss,get ready(){return live},get dynamic(){return !!api?.tick},info:()=>({rotatable,polar:ctl.getPolarAngle(),azimuth:ctl.getAzimuthalAngle(),zoom:camera.zoom,geometries:renderer.info.memory.geometries,calls:renderer.info.render.calls,triangles:renderer.info.render.triangles})}
 const args={T,subject:sub,id:mod.id,m:mod,p:read()[0],base:lesson,load:asset,label,root,refresh,params,focus,explain}
 try{
  if(!forceCard&&!mod.reason&&!mod.unit&&mod.id!=='customAI')api=await create(args)
  if(!api&&!dead){api=await board(args);box.dataset.kind='card'}
  if(dead||serial!==tag){api?.dispose?.();disposeGraph(root);return}
  for(const [k,e] of Object.entries(events))can.addEventListener(k,e,k==='pointerdown')
  ctl.addEventListener('change',refresh);ctl.addEventListener('start',()=>rotate(false))
  live=true;update();findFit();ro.observe(area)
  hint.textContent=api.hint||(rotatable?'点按模型调节 · 拖动旋转':edit.enabled?'点按模型调节参数':'')
  for(const o of labels){
   if(o.userData.pick||o.userData.adjust){
    o.element.dataset.direct='true';o.element.setAttribute('role','button');o.element.tabIndex=0
    o.element.onpointerdown=()=>rotate(false)
    o.element.onclick=o.element.onkeydown=ev=>{
     const key=ev.type==='keydown'
     if(key&&ev.key!==' '&&ev.key!=='Enter')return
     ev.preventDefault();ev.stopPropagation()
     const r=o.element.getBoundingClientRect()
     const e={clientX:r.left+r.width*.5,clientY:r.top+r.height*.5}
     rotate(false);edit.dismiss()
     activate(e,{items:[{data:o.userData,hit:{object:o,point:o.getWorldPosition(new T.Vector3())}}],hit:true})
     if(key)box.querySelector('.vTune input,.vTune select')?.focus()
    }
   }
  }
  actions.replaceChildren()
  for(const [i,a] of (api.actions||[]).entries()){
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

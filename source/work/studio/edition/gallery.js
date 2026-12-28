import {mechanics} from './mechanics.js'
import {optics} from './optics.js'
import {landforms} from './landforms.js'
import {life} from './life.js'
import {structures} from './structures.js'
/** A single pick path for the screen label, the mesh and its disassembled state. */
export async function gallery(ctx){
 const {m,root,T,load,area,label,params,refresh,closeUp,explain,subject}=ctx
 const data=m.gallery,defs=data.parts
 const sculpt=await load('v4_'+(data.asset||m.id)+'.glb')
 const assembly=new T.Group()
 root.add(assembly)
 const parts=defs.map((cfg,i)=>{
  const deck=new T.Group(),pivot=new T.Group()
  deck.add(pivot);assembly.add(deck)
  const pin=label(cfg.title,cfg.pin,{parent:pivot,color:cfg.color})
  pin.element.dataset.part=String(i)
  if(cfg.dock)pin.userData.dock=cfg.dock
  const focus=new T.Color(cfg.color)
  return {i,cfg,deck,pivot,pin,focus,mats:[],offset:new T.Vector3(...cfg.delta)}
 })
 const named=[],scrap=new Set()
 sculpt.traverse(o=>{if(o.isMesh)named.push(o)})
 for(const o of named){
   const found=/_p(\d+)_([a-z]+)/.exec(o.name)
   if(!found)throw Error('无标注的部件 '+o.name)
   const piece=parts[+found[1]]
   piece.pivot.add(o)
   o.traverse(x=>{
    if(!x.isMesh)return
    scrap.add(x.material)
    let mat=x.material=x.material.clone()
    mat.name='IV_'+found[2];mat.side=T.DoubleSide
    mat.userData.museum=true;mat.userData.kind=found[2]
    piece.mats.push(mat)
   })
 }
 for(const v of scrap)v.dispose()
 let chosen=-1,solo=false,latest,show=true,lastTap=0,lastIdx=-1
 const strategy=({phy:mechanics,math:optics,geo:landforms,bio:life,chem:structures})[subject]
 const custom=strategy?.({...ctx,assembly,parts,defs,data})||{}
 const caption=i=>parts[i].pin.element.textContent||defs[i].title
 function insight(i){
   if(parts[i].note)return parts[i].note
   const v=data.organic&&data.variants[latest.compound]
   return (v&&i<2&&(i?v.detail:v.text)?v.name+' · '+(i?v.detail:v.text)+' ':'')+defs[i].note
 }
 function markers(){
   for(const {i,cfg,pin} of parts){
    pin.visible=show&&!solo&&!parts[i].away&&((!cfg.minor&&!parts[i].dim)||chosen===i||pin.userData.revealFace)&&!cfg.silent
    pin.element.classList.toggle('ivCurrent',chosen===i)
   }
 }
 function tap(i,onObject=false){
   const time=performance.now(),isolate=chosen===i&&lastIdx===i&&time-lastTap<485&&(!onObject||!custom.directTap?.(i))
   lastTap=time;lastIdx=i
   if(isolate){lastTap=0;closeUp();return}
   params({part:i,...(onObject&&!solo&&custom.select?.(i,latest))})
   if(show&&!solo&&!(typeof covered!=='undefined'&&covered))explain(caption(chosen),insight(chosen))
 }
 for(const {i,pivot,pin,cfg} of parts){
  for(const parent of [pivot,pin]){
    // A labelled tab names a particular structure. Select and reveal only.
    // The physical piece below it retains its native experiment gesture.
    parent.userData.pick=()=>tap(i,parent===pivot)
    parent.userData.tip=parent.userData.draggable?'拖动调节 · 点击观察 · 双击放大':'点选观察 · 双击单独查看'
    parent.userData.cursor=parent.userData.draggable?'grab':'pointer'
  }
  if(!pivot.getObjectByProperty('isMesh',true))throw Error('缺少部件 '+cfg.title)
 }
 const home=new T.Box3().setFromObject(assembly,true)
 const size=home.getSize(new T.Vector3()),middle=home.getCenter(new T.Vector3())
 function locate(){
   for(const {deck,i,offset} of parts){
    deck.visible=!solo||i===chosen
    deck.position.copy(offset).multiplyScalar(solo?0:(latest?.layer||0)*.01)
   }
   assembly.position.set(0,0,0);assembly.scale.setScalar(1)
   assembly.updateMatrixWorld(true)
   if(solo){
     const box=new T.Box3(),at=new T.Box3()
     parts[chosen].deck.traverseVisible(o=>{
       if(!o.isMesh||o.isInstancedMesh||o.material?.visible===false)return
       if(!o.geometry.boundingBox)o.geometry.computeBoundingBox()
       box.union(at.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld))
     })
     const s=box.getSize(new T.Vector3())
     if(s.length()>.0001){
      const scale=Math.min(52,Math.max(...size.toArray())*.79/Math.max(...s.toArray()))
      assembly.scale.setScalar(scale)
      assembly.position.copy(middle).addScaledVector(box.getCenter(new T.Vector3()),-scale)
      assembly.updateMatrixWorld(true)
     }
   }
   markers()
 }
 function update(p,t,names){
   latest=p;show=!!names
   chosen=Number.isInteger(p.part)&&defs[p.part]?p.part:0
   if(!show&&solo)solo=false
   for(const o of parts)for(const v of o.mats){
     v.emissive.copy(o.focus);v.emissiveIntensity=nopick()?0:o.i===chosen?.073:0
   }
   function nopick(){return !show||solo}
   custom.update?.(p,t,show,solo)
   locate()
 }
 const info=()=>{
   const c=defs[chosen]||defs[0]
   const which=data.variants?'-v'+(latest.compound??latest.orb??latest.ion??latest.form??latest.solid??0):''
   return {show,name:caption(chosen),note:insight(chosen),tone:c.color,index:chosen,options:defs.map((d,i)=>caption(i)),inspectable:true,inspecting:solo,
    key:m.id+which+'-p'+chosen,reading:m.read(latest||ctx.p,0).slice(1).filter(([name])=>!(data.organic&&chosen===0&&name==='观察提示')),gallery:true}
 }
 const actions=[]
 if(data.layers!==false)actions.push({name:'分层 / 复原',run:()=>params({layer:latest.layer>=90?0:100})})
 if(custom.actions)actions.push(...custom.actions)
 actions.push({name:'下一部件',run:()=>{lastTap=0;tap((chosen+1)%parts.length);lastTap=0}})
 return {view:data.view,fit:data.fit,center:middle.toArray(),extent:custom.extent,actions,update,specimen:info,
  inspect(v){solo=!!v&&show;lastTap=0;custom.update?.(latest,0,show,solo);locate();refresh()},
  hint:data.hint||(data.orbit?'点选部件看说明 · 双击放大 · 拖动旋转':'点选部件看说明 · 双击放大'),
  tick:custom.tick,running:custom.running,dispose:custom.dispose}
}


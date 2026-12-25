import {casework} from './cabinet.js'
// Microscope plate. Section colours, tissue depth and occlusion are painted in
// sections.py. The browser adds a light coat, tiny surface relief and an accent
// only on the selected structure. No bitmap impostors or camera-facing cards.
const palette=['#7d40b7','#098987','#dc6029','#547e49','#61902c','#1988c7','#478a15','#385fce','#8f58c9','#c43b7e']
export const names=['细胞核','细胞膜','线粒体','细胞质','细胞壁','中央液泡','叶绿体','内质网','高尔基体','核糖体']
export const notes=[
 '储存和保护遗传物质，是细胞代谢和遗传的控制中心。',
 '将细胞与外界分隔开，控制物质进出细胞。',
 '有氧呼吸的主要场所。向内折叠形成的嵴，增大了内膜的表面积。',
 '细胞膜以内、细胞核以外的部分。多种代谢活动在这里进行。',
 '位于细胞膜外，主要成分为纤维素和果胶，起支持和保护作用。',
 '内部充满细胞液。成熟植物细胞吸水后，液泡膨大，有助于维持细胞形态。',
 '光合作用的场所。层层堆叠的类囊体组成基粒，膜上含有光合色素。',
 '膜性通道构成相互连通的网络，参与蛋白质的合成、加工以及脂质合成。',
 '扁平的膜囊层叠排列，对来自内质网的蛋白质进行加工、分类和包装。',
 '合成蛋白质的场所。既可以游离在细胞质基质中，也可以附着在内质网上。']
const points=[
 [[.79,.361,.702],[2.405,.445,.329],[1.23,-.704,.42],[1.534,.775,.158],[.12,-1.715,.214],[-.735,-.05,.504],[-1.28,-.962,.444],[.605,-.346,.529],[.483,-1.12,.395],[1.008,-1.332,.29]],
 [[-.10,.143,.817],[.826,-1.543,.048],[-1.33,-.58,.46],[-.59,-1.132,.21],[-1.02,.314,.51],[.937,-.69,.43],[1.105,-.215,.349]]]
const part=(j,i)=>j&&i>=4?i+3:i
function coat(mat,idx){
 mat.roughness=idx===5?.19:idx===0?.41:idx===4?.497:.325
 mat.metalness=.016
 const light={value:0}
 mat.onBeforeCompile=s=>{
  s.uniforms.selectedPart=light
  s.vertexShader='varying vec3 slidePos;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n slidePos=position;')
  s.fragmentShader=`
   varying vec3 slidePos;
   uniform float selectedPart;
   float fleck(vec3 v){v=fract(v*vec3(.1031,.1030,.0973));v+=dot(v,v.yxz+33.33);return fract((v.x+v.y)*v.z);}
   float powder(vec3 v){
     vec3 a=floor(v),f=fract(v);f=f*f*(3.-2.*f);
     vec2 sum=mix(vec2(fleck(a),fleck(a+vec3(0,0,1))),vec2(fleck(a+vec3(1,0,0)),fleck(a+vec3(1,0,1))),f.x);
     vec2 top=mix(vec2(fleck(a+vec3(0,1,0)),fleck(a+vec3(0,1,1))),vec2(fleck(a+vec3(1,1,0)),fleck(a+1.)),f.x);
     return mix(mix(sum.x,top.x,f.y),mix(sum.y,top.y,f.y),f.z);
   }
  `+s.fragmentShader.replace('#include <normal_fragment_maps>',`
    #include <normal_fragment_maps>
    vec3 idPos=slidePos*vec3(45.,46.,40.);
    float mid=powder(idPos*.28);float grain=powder(idPos+mid*1.42)-.5;
    float pores=fleck(floor(idPos*3.8))-.5;
    float textureStrength=smoothstep(.1,.43,roughness);
    normal=normalize(normal+vec3(grain,pores,mid-.5)*(.027+.113*textureStrength));
    diffuseColor.rgb*=1.+(pores*.111+grain*.144+(mid-.5)*.20)*(.4+textureStrength);
   `).replace('#include <opaque_fragment>',`
    vec3 eyeDir=normalize(vViewPosition);
    float fres=pow(1.0-clamp(dot(normal,eyeDir),0.,1.),3.0);
    vec3 bounce=reflect(-eyeDir,normal);
    float soft=pow(max(0.,dot(bounce,normalize(vec3(-.65,.66,.21)))),16.);
    float line=pow(max(0.,dot(bounce,normalize(vec3(.68,.52,.26)))),43.);
    outgoingLight*=1.+selectedPart*.12;
    outgoingLight+=(.055+.215*selectedPart)*fres*vec3(.63,.88,1.)+(.12*soft+.086*line)*vec3(.91,.94,1.);
    #include <opaque_fragment>`)
 }
 mat.customProgramCacheKey=()=> 'section-coat-2'
 return light
}
export async function cells(c){
 const {root,T,load,id,label,params}=c,water=id==='waterCell'
 const objects=await Promise.all((water?['plant']:['plant','animal']).map(k=>load(k+'.glb')))
 let active=0,marked=0,latest,lastShow=true,spread=false,anim=0,explosion=0
 let lastPick=null,lastTouched=null
 const named=()=>water||lastShow
 const groups=objects.map((o,j)=>{
  root.add(o);o.rotation.z=.132
  return points[j].map((xyz,i)=>{
   const g=o.getObjectByName((j?'a':'p')+'Part'+i),idx=part(j,i),light=coat(g.material,idx)
   c.focus(g,names[idx],notes[idx])
   const tag=label(names[idx],xyz,{parent:g,color:palette[idx]})
   tag.home=tag.position.clone()
   tag.visible=false
   tag.element.style.setProperty('--structure',palette[idx])
   // Keep the pointer on the actual instance selected (a group can contain
   // five chloroplasts). A stored local point follows osmosis and rotation.
   c.on([g,tag],(state,_,hit)=>{
    const body=hit?.object===g&&hit.point
    if(body){
     if(lastTouched&&lastTouched!==tag)lastTouched.position.copy(lastTouched.home)
     lastTouched=tag
     tag.position.copy(g.worldToLocal(hit.point.clone()))
    }
    const now=performance.now()
    const twice=named()&&marked===idx&&lastPick?.g===g&&now-lastPick.time<410&&lastPick.point.distanceTo(tag.position)<.17
    lastPick=twice?null:{g,time:now,point:tag.position.clone()}
    params({focus:i})
    if(twice){c.closeUp?.();return true}
    if(named()&&(typeof covered==='undefined'||!covered)){
     c.explain?.(names[idx],notes[idx])
     if(!reduced.matches)tag.element.animate?.([{opacity:.5},{opacity:1}],{duration:230})
    }
    return true
   })
   return {g,tag,idx,light}
  })
 })
 // The arrows in the osmosis lesson describe the initial net movement.
 // They stay on the section, including when pupils change the camera angle.
 const b=await casework(c)
 const channels=water?[[-1.823,.801],[1.843,-.702]].map(([x,y],j)=>{
    const inside=[x*.667,y*.606,.631],outside=[x*1.226,y*1.19,.772]
    const side=b.group(0,0,0,objects[0])
    const arrow=b.vector(inside,outside,0x1990de,side,.043)
    const flow=b.ball(.061,0x67cdff,0,0,0,side,{emissive:0x0977be})
    b.ball(.373,0xebfcff,.246,.161,.716,flow)
    const tag=b.pin('',outside,side,'#0875ae')
    // The flow graphic may overlap the plant. Open its *own* control,
    // never automatically change the condition underneath an observation.
    for(const q of [side,tag]){
     q.userData.adjust=[j?'step':'outer']
     q.userData.tip=j?'调节变化进度':'选择外液浓度'
    }
    return {side,arrow,flow,tag,inside,outside}
 }):[]
 const reduced=matchMedia('(prefers-reduced-motion: reduce)')
 const activity=()=>water&&lastShow&&!inspecting&&!reduced.matches
 function drift(t){
    if(!water)return
    channels.forEach(({flow,inside,outside},i)=>{
       const outward=latest.outer===2||latest.outer===1&&i
       const f=outward?1-((t*.56+.259*i)%1):(t*.56+.259*i)%1
       flow.position.fromArray(outside).lerp(b.vec(...inside),f)
       flow.position.z+=.079
    })
 }
 // The inspection view borrows the real mesh and its material. Parts containing
 // repeated organelles are cropped to one specimen in local model space.
 let inspecting=false,isolated=null,source=null,owned=false
 function release(){
  if(!isolated)return
  root.remove(isolated)
  if(owned)isolated.geometry.dispose()
  isolated=source=null;owned=false
 }
 function showSingle(){
  if(!inspecting){release();return}
  const original=groups[active].find(o=>o.idx===marked).g
  if(source===original)return
  release()
  source=original
  const crop={pPart9:[1.011,-1.192,.277],pPart6:[-1.29,-.952,.48],pPart2:[1.194,-.765,.565],aPart2:[.05,-1.184,.48],aPart6:[1.11,-.063,.314]}[source.name]
  let geo=source.geometry
  if(crop&&geo.index){
    const [u,v,r]=crop,valid=[],a=geo.attributes.position,index=geo.index.array
    const within=i=>(a.getX(i)-u)**2+(a.getY(i)-v)**2<r*r
    for(let i=0;i<index.length;i+=3){
      if(within(index[i])&&within(index[i+1])&&within(index[i+2]))valid.push(index[i],index[i+1],index[i+2])
    }
    if(valid.length>20){
     const tmp=new T.BufferGeometry().setIndex(valid)
     for(const key in geo.attributes)tmp.setAttribute(key,geo.attributes[key])
     geo=tmp.toNonIndexed();tmp.dispose();owned=true
    }
  }
  isolated=new T.Mesh(geo,original.material)
  geo.computeBoundingBox()
  const bounds=geo.boundingBox,extent=bounds.getSize(new T.Vector3())
  const size=Math.min(3.97/Math.max(extent.x,extent.y),3.05/Math.max(extent.y,extent.z))
  isolated.scale.setScalar(size)
  isolated.rotation.z=.127
  isolated.position.copy(bounds.getCenter(new T.Vector3())).multiplyScalar(-size).applyQuaternion(isolated.quaternion)
  isolated.position.z+=.033;isolated.castShadow=isolated.receiveShadow=true
  c.focus(isolated,names[marked],notes[marked])
  isolated.userData.tip='查看'+names[marked]+'的功能'
  isolated.userData.pick=()=>{c.explain?.(names[marked],notes[marked]);return true}
  root.add(isolated)
 }
 function inspect(value){
   if(!named()||inspecting===value)return
   lastPick=null
   inspecting=value;update(latest,0,lastShow)
 }
 const move=()=>{
  for(let j=0;j<objects.length;j++){
   for(const {g,idx} of groups[j]){
    const z=[.585,.085,.53,.012,-.145,.256,.41,.21,.36,.61][idx]
    g.position.z=explosion*z+(idx===marked&&idx!==3?.022:0)
   }
  }
 }
 function update(p,t,show){
  if((!water&&!show)||latest&&latest.type!==p.type)inspecting=false
  latest={...p};lastShow=show
  active=water?0:p.type
  const selected=groups[active][p.focus]||groups[active][water?5:0]
  if(lastTouched&&lastTouched!==selected.tag){
   lastTouched.position.copy(lastTouched.home)
   lastTouched=null
  }
  if(lastPick&&(lastPick.g!==selected.g||!named()))lastPick=null
  marked=selected.idx
  for(let j=0;j<objects.length;j++){
   objects[j].visible=j===active&&!inspecting
   for(const {g,tag,idx,light} of groups[j]){
    const match=idx===marked
    tag.visible=named()&&active===j&&(match||(!water&&(j?[0,2,7,8]:[0,5,6,2]).includes(idx)))
    tag.element.classList.toggle('isPin',match)
    tag.element.setAttribute('aria-pressed',String(match))
    g.userData.partName=named()?names[idx]:''
    g.userData.tip=tag.userData.tip=named()?names[idx]+' · 点选查看，双击单独观察':'点击选择结构'
    light.value=match?(named()?1:.64):0
    if(water&&idx!==4){
     // The fully expanded membrane already meets the inside of the
     // rigid wall. Give the initial state some clearance; expanding past
     // the wall would make the membrane disappear under it on a phone.
     const delta=-.028+(p.outer===2?-.237:p.outer===0?.028:0)*p.step/100
     const size=1+delta*(idx===5?1.53:1)
     g.scale.set(size,size,1+delta)
    }
   }
  }
  if(water){
    const direction=['初始净吸水','初始进出平衡','初始净失水'][p.outer]
    channels.forEach(({side,tag,inside,outside,arrow},j)=>{
      side.visible=show
      b.change(tag,j?'形态进度 '+p.step+'%':direction,j===0||p.outer!==1)
      const outward=p.outer===2||p.outer===1&&j
      arrow.set(...(outward?[inside,outside]:[outside,inside]))
      arrow.children.forEach(q=>q.material.color.set(outward?0xfe9634:0x197adb))
    })
    drift(0)
  }
  move();showSingle()
 }
 function explode(){
  spread=!spread;cancelAnimationFrame(anim)
  const began=performance.now(),from=explosion,to=+spread
  const step=now=>{
   const u=matchMedia('(prefers-reduced-motion: reduce)').matches?1:Math.min(1,(now-began)/480)
   explosion=from+(to-from)*(3-2*u)*u*u;move();c.refresh()
   if(u<1)anim=requestAnimationFrame(step)
  }
  anim=requestAnimationFrame(step)
 }
 function specimen(){
   return {inspecting,inspectable:true,name:names[marked],note:notes[marked],tone:palette[marked],index:marked,group:active,show:named(),options:points[active].map((_,i)=>names[part(active,i)])}
 }
 return {view:[.046,-.798,1],fit:.937,center:[0,0,.033],specimen,inspect,
  hint:'点选结构 · 双击单独观察 · 拖动旋转',
  actions:[{name:'分层 / 复原',run:explode},...(water?[{name:'比较初末',run:()=>params({step:latest.step>49?0:100})}]:[{name:'切换细胞',run:()=>params({type:1-latest.type})},{name:'下一结构',run:()=>params({focus:(latest.focus+1)%groups[active].length})}])],
  update,...(water?{tick:t=>{if(activity())drift(t)},running:activity}:{}),dispose:()=>{cancelAnimationFrame(anim);release()}}
}

import {hydrology,upland,vertical} from './stations.js'
import {model} from './landscape.js'
const {min,max,sin,cos,PI}=Math
const clip=x=>min(1,max(0,x))
const seed=i=>()=>{i=(Math.imul(i,1664525)+1013904223)>>>0;return i/4294967296}
const vec=(c,a)=>new c.T.Vector3(...a)
function ignoreFit(node){node.userData.noFit=true;return node}
// Sculpt and shade a set of overlapping wisps. A single cloud has one draw
// call and keeps an actual depth silhouette when observed from the far side.
function cloud(c,random){
 const {root,T}=c,r=random
 const g=new T.IcosahedronGeometry(1,4)
 const pos=g.attributes.position
 for(let j=0;j<pos.count;j++){
  const x=pos.getX(j),y=pos.getY(j),z=pos.getZ(j)
  const d=1+.049*sin(7*x-3.15*y+z)*sin(4*z-2.7*x)+.014*cos(z*12-3*y+x*7)
  pos.setXYZ(j,x*d,y*d,z*d)
 }
 const mat=new T.ShaderMaterial({
 uniforms:{storm:{value:0}},
 vertexShader:`varying vec3 point;varying vec3 nor;varying vec3 sun;
 void main(){
   vec4 p=instanceMatrix*vec4(position,1.);
   point=p.xyz;
   nor=normalMatrix*mat3(instanceMatrix)*position;
   sun=mat3(instanceMatrix)*position;
   gl_Position=projectionMatrix*modelViewMatrix*p;
 }`,
 fragmentShader:`varying vec3 point;varying vec3 nor;varying vec3 sun;uniform float storm;
 void main(){
   float up=smoothstep(-.112,.14,point.y);
   float light=smoothstep(-.9,.93,dot(normalize(sun),normalize(vec3(-.54,.76,.21))));
   float fres=pow(1.-abs(normalize(nor).z),2.);
   vec3 shade=vec3(.332,.474,.681)-storm*vec3(.205,.219,.216);
   vec3 c=mix(shade,vec3(1.,.989,.972),.566*up+.413*light);
   c+=.052*fres;
   gl_FragColor=vec4(c,1.);
   #include <colorspace_fragment>
 }`})
 const mesh=new T.InstancedMesh(g,mat,15),obj=new T.Object3D()
 for(let i=0;i<mesh.count;i++){
  const t=i/(mesh.count-1)-.5,edge=1-.55*Math.abs(t*2)
  const size=.134+edge*.07*r()
  obj.position.set(t*1.02,.056*edge+.084*r()-.078+.136*Math.exp(-t*t*19),.24*r()-.134)
  obj.scale.set(size*1.16,size*(.64+.54*r())*edge,size*.95);obj.updateMatrix();mesh.setMatrixAt(i,obj.matrix)
 }
 root.add(mesh);ignoreFit(mesh);return mesh
}
function storm(c,random,land){
 const {T,root}=c
 const vertical=new T.BufferGeometry(),data=new Float32Array(3*2*96)
 const rain=new T.LineSegments(vertical,new T.LineBasicMaterial({color:0x43a2ed,transparent:true,opacity:.73,depthWrite:false}))
 vertical.setAttribute('position',new T.BufferAttribute(data,3).setUsage(T.DynamicDrawUsage))
 root.add(rain);rain.frustumCulled=false;ignoreFit(rain)
 const info=Array.from({length:96},()=>[random()-.5,random()-.5,.014+.097*random(),.67+random()*.34,random()])
 function pour(o,t,quantity=1,scale=1){
  let n=0,count=min(info.length,Math.round(quantity*info.length))
  for(let j=0;j<count;j++){
   const [u,v,len,speed,start]=info[j]
   const top=o.position.y-.048
   const x=o.position.x+u*o.scale.x*.89,z=o.position.z+v*o.scale.z*.49
   const end=land.surface(x,z)*scale+.017
   if(top<=end)continue
   const h=top-end,y=top-((t*speed*.979+start)%1)*h
   data[n++]=x;data[n++]=y;data[n++]=z
   data[n++]=x+.006;data[n++]=max(end,y-len);data[n++]=z
  }
  vertical.setDrawRange(0,n/3);vertical.attributes.position.needsUpdate=true
 }
 rain.raycast=()=>{}
 return {rain,pour}
}
function trail(c,coords,color,radius=.016,n=2){
 const {T,root}=c
 const curve=new T.CatmullRomCurve3(coords.map(a=>vec(c,a))),node=new T.Group()
 const path=new T.Mesh(new T.TubeGeometry(curve,max(40,coords.length*2),radius,6,false),
  new T.MeshBasicMaterial({color,transparent:true,opacity:.75,depthWrite:false}))
 node.add(ignoreFit(path));root.add(node)
 const sizes=[n===3?.051:.068,n===3?.121:.162]
 const g=new T.ConeGeometry(...sizes,12),mat=new T.MeshStandardMaterial({color,roughness:.5,emissive:color,emissiveIntensity:.23})
 const heads=new T.InstancedMesh(g,mat,n),obj=new T.Object3D(),up=new T.Vector3(0,1,0)
 node.add(ignoreFit(heads));heads.frustumCulled=false
 const forward=curve.getLength()
 function flow(time,speed=.45){
  for(let i=0;i<n;i++){
   const u=(.41+i/n+time*speed/forward)%1
   obj.position.copy(curve.getPointAt(u))
   obj.quaternion.setFromUnitVectors(up,curve.getTangentAt(u))
   obj.scale.setScalar(min(1,.5+5*u,.5+4*(1-u)))
   obj.updateMatrix();heads.setMatrixAt(i,obj.matrix)
  }
  heads.instanceMatrix.needsUpdate=true
 }
 flow(0)
 return {node,path,heads,flow}
}
function control(c){
 let running=!matchMedia('(prefers-reduced-motion: reduce)').matches
 const label=()=>running?'暂停动效':'播放动效'
 const action={name:label(),run:button=>{
  running=!running;action.name=label()
  if(button){button.textContent=action.name;button.title=action.name;button.setAttribute('aria-label',action.name)}
  c.refresh()
 }}
 return {running:()=>running,actions:[action]}
}
function note(c,title,pos,ink,cb){
 const tag=c.label(title,pos,{color:ink});tag.element.classList.add('basinTag')
 tag.element.style.setProperty('--key',ink)
 if(cb)c.on(tag,cb)
 return tag
}
export async function catchment(c){
 const {local,update:indicate}=await hydrology(c)
 c=local
 const {id,on,next}=c,land=model(c),random=seed(254),budget=id==='waterBalance'
 const changeRain=()=>next(budget?'rain':'a',budget?100:50)
 const changeET=()=>next(budget?'e':'k',budget?50:40)
 const changeQ=()=>budget?next('q',50):changeRain()
 const move=control(c)
 const wind=trail(c,[[-2.73,1.34,.51],[-2.14,1.77,.33],[-1.21,1.97,.19],[-.424,1.967,.18],[.049,1.744,.128]],0xf29d26,.013,2)
 const evap=trail(c,[[-2.59,.04,.992],[-2.577,.493,.971],[-2.655,.898,.955],[-2.592,1.228,.93]],0xffa62b,.018,1)
 const et=trail(c,[[-1.07,.23,-.949],[-1.01,.738,-.913],[-1.088,1.236,-.911]],0xf4a329,.014,1)
 const fall=trail(c,[[.1,1.357,.452],[.1,.93,.452],[.1,.375,.452]],0x188fec,.015,1)
 const run=trail(c,Array.from({length:44},(_,i)=>{
   let [x,y,z]=land.route(1.074-i*2.75/43);return [x,max(y+.052,land.surface(x,z)+.058),z]
 }),0x00cbe5,.017,3)
 const under=trail(c,Array.from({length:75},(_,i)=>{
  const x=1.58-i*3.19/74,y=land.surface(x,land.Z)
  return [x,land.cross(x,y,land.Z,.199),land.Z+.038]
 }),0x0063ce,.017,3)
 const infiltrate=trail(c,[[-.44,land.surface(-.44,land.Z)+.12,land.Z+.04],[-.44,land.cross(-.44,land.surface(-.44,land.Z),land.Z,.185),land.Z+.04]],0x007fd9,.018,1)
 const clouds=[[-2.579,1.363,.756,.824],[-3.051,1.228,-.383,.726],[-1.992,1.548,-1.334,.61],[-.358,1.624,-.237,.978],[.332,1.569,.184,1.228],[2.742,1.437,1.043,.642]].map(([x,y,z,w])=>{
   const mesh=cloud(c,random);mesh.position.set(x,y,z);mesh.scale.setScalar(w)
   return {x,y,z,w,mesh}
 })
 const main=clouds[4].mesh,drips=[storm(c,random,land),storm(c,random,land)]
 const tags=[
  note(c,'蒸发',[-2.602,.676,.965],'#bb6107'),
  note(c,'水汽输送',[-1.363,1.99,.204],'#b56107'),
  note(c,'降水',[.11,1.108,.459],'#006bcc',budget?changeRain:null),
  note(c,'地表径流',[-.503,.29,.825],'#00788b'),
  note(c,'地下径流',[-.85,-.438,land.Z+.041],'#0058ba'),
  note(c,'蒸散发',[-1.01,.871,-.913],'#b9640c',budget?changeET:null)
 ]
 // Keep the gauges, forest, clouds and channel directly adjustable. Tapping
 // a process or the landscape should not advance an unrelated quantity.
 const etCtrl=['调节蒸散发',budget?'e':'k']
 const rainCtrl=['调节降水',budget?'rain':'a']
 const qCtrl=budget?['调节径流','q']:['调节降水与蒸散发','a','k']
 const all=budget?['调节流域收支','rain','e','q']:qCtrl
 const identify=c.identify
 identify([land.terrain,land.tray],'流域','河流汇集地表水和地下水的区域。沿坡面找一找，降到山上的水可能汇到哪里？',null,all)
 identify([land.sea,land.shelf,land.sails,evap.node,tags[0]],'海面蒸发','海水吸收热量，一部分水变成水蒸气进入空气。图中向上的橙色箭头表示这个过程。')
 identify([land.strata,under.node,tags[4]],'地下径流','下渗的水在地下流动，可以补给河流。流域出口的径流量包含地表和地下的贡献。',null,qCtrl)
 identify([land.lake],'湖泊蓄水','湖泊能暂时储存汇入的水，也会通过蒸发和径流等方式失去水分。',null,all)
 identify([land.fields,land.cottages,infiltrate.node],'下渗','到达地面的水一部分进入土壤，可能继续向下补给地下水。其余部分可能形成地表径流。')
 identify([run.node,tags[3]],budget?'地表径流':'年径流','水沿坡面流入河道。'+(budget?'地表径流与地下径流共同构成径流。':'本模型假设流域多年平均储水量不变，年径流深等于年降水量减去年蒸散量。'),null,qCtrl)
 identify([wind.node,tags[1]],'水汽输送','空气流动把水汽从海洋带向陆地。水汽遇冷达到饱和后，可能凝结成云。',null,rainCtrl)
 identify([et.node,budget?null:tags[5]],'蒸散发','地面和水面的蒸发与植物蒸腾合称蒸散发。它使地表的水重新进入大气。',null,etCtrl)
 identify([fall.node,budget?null:tags[2]],'降水','云中的水滴或冰晶增大并降到地面，成为流域水量的输入。',null,rainCtrl)
 on(land.trees,changeET)
 on(land.river,changeQ)
 on(clouds.slice(3).map(o=>o.mesh),changeRain)
 identify(clouds.slice(0,3).map(o=>o.mesh),'海上云层','海面蒸发的水汽随空气上升，遇冷凝结成小水滴或凝华成小冰晶，形成云。')
 let pRatio=1,eRatio=1,qRatio=1,phase=0
 function animate(t){
  phase=t
  land.sea.material.uniforms.tide.value=t
  clouds.forEach(({x,y,w,mesh},i)=>{
   mesh.position.x=x+.08*sin(t*.42+i*1.83)
   mesh.position.y=y+.036*cos(t*.522+i*1.091)
   mesh.scale.setScalar(w*(i>=3?.824+pRatio*.25:.798+eRatio*.244))
   mesh.material.uniforms.storm.value=i>=3?pRatio:0
  })
  drips[0].pour(main,t,.17+pRatio*.829)
  drips[1].pour(clouds[3].mesh,t,.133+pRatio*.61)
  wind.flow(t,.46);evap.flow(t,.49);et.flow(t,.15+eRatio*.58);fall.flow(t,.24+pRatio*.65)
  run.flow(t,.16+qRatio*.69);under.flow(t,.136+qRatio*.229);infiltrate.flow(t,.085+qRatio*.126)
 }
 return {...move,view:budget?[.217,.455,1]:[.067,.427,1],fit:budget?.997:1.019,center:budget?[0,.271,0]:[0,.206,.092],hint:budget?'点箭头看过程 · 点雨云、河道、林地调参数':'点箭头看过程 · 上下拖量筒调节年降水或蒸散量',
  actions:[...move.actions,{name:budget?'增加降水':'增加蒸散发',run:budget?changeRain:changeET}],
  tick(t){if(move.running())animate(t)},
  update(p,t,show){
   indicate(p,show)
   const mm=n=>n+' mm'
   tags[2].element.textContent=budget?'降水 '+mm(p.rain):'降水'
   tags[3].element.textContent=budget?'地表径流':'年径流 '+mm(p.a-p.k)
   tags[5].element.textContent=budget?'蒸散发 '+mm(p.e):'蒸散发'
   pRatio=budget?p.rain/1500:p.a/1800;eRatio=(budget?p.e:p.k)/800;qRatio=budget?p.q/600:(p.a-p.k)/1600
   const ground=budget?show:qRatio>0
   under.node.visible=infiltrate.node.visible=tags[4].visible=ground
   run.node.visible=tags[3].visible=qRatio>0
   et.path.material.opacity=.46+.54*eRatio;run.path.material.opacity=.61+.39*qRatio
   animate(phase)
  }}
}

// Cross-sectional relief. Heights are exaggerated. In the temperature
// lesson, the marker travels along a transect whose endpoints are the foot
// and highest sampled vertex. "0 °C" denotes an isotherm, not a snow line.
export async function alpine(c){
 const {T,root,id,on,next,apply}=c,land=model(c,true),random=seed(511)
 const rain=id==='rainSlope',motion=control(c),{high,summit,X,Z}=land
 const equipment=await upland(c,land,rain)
 const gauge=new T.Group();root.add(gauge)
 const raw=land.strata.geometry.attributes.position,original=new Float32Array(raw.array)
 function line(height,color){
  const points=[[-X,height,-Z],[X,height,-Z],[X,height,Z],[-X,height,Z],[-X,height,-Z]].map(p=>vec(c,p))
  const g=new T.BufferGeometry().setFromPoints(points)
  const ln=new T.Line(g,new T.LineDashedMaterial({dashSize:.076,gapSize:.061,color,transparent:true,opacity:.95}))
  ln.computeLineDistances();root.add(ignoreFit(ln));return ln
 }
 const level=line(0,'#dc792c')
 const sheet=new T.Mesh(new T.PlaneGeometry(2*X,2*Z),new T.MeshBasicMaterial({color:'#fea044',opacity:.096,transparent:true,side:T.DoubleSide,depthWrite:false}))
 sheet.rotation.x=-PI/2;root.add(ignoreFit(sheet))
 const ball=new T.Mesh(new T.SphereGeometry(.077,17,12),new T.MeshStandardMaterial({color:'#ff8322',emissive:'#c15c0c',emissiveIntensity:.27}))
 const flag=new T.Mesh(new T.CylinderGeometry(.012,.012,1,8),new T.MeshBasicMaterial({color:'#d96419'}))
 gauge.add(ignoreFit(ball),ignoreFit(flag))
 let last=1
 function scale(ratio){
  if(ratio===last)return
  last=ratio
  land.terrain.scale.y=land.trees.scale.y=ratio
  for(let j=1;j<raw.array.length;j+=3){
    const y=original[j]
    raw.array[j]=y>0?y*ratio:y
  }
  raw.needsUpdate=true;land.strata.geometry.computeBoundingSphere()
 }
 if(!rain){
  let state
  const set=(p,q)=>q&&apply({a:q.y/high*5000})
  const iso=note(c,'0 ℃ 高度',[2.56,1.45,1.97],'#b9630b',()=>next('k',1))
  on([land.terrain,land.trees,land.strata],set)
  gauge.visible=false;sheet.raycast=()=>{}
  return {view:[-.186,.429,1],fit:1.029,center:[0,.453,0],hint:'上下拖缆车或点山体选高度，点温标反查高度，点 0 ℃ 标记调山脚气温',
   actions:[{name:'定位零度等温线',run:()=>apply({a:state.k/.006},'定位到最接近 0 ℃ 的课程刻度。')}],
   update(p,t,show){
    state=p
    equipment(p,show)
    const zero=high*p.k/30
    iso.position.set(1.444,zero+.16,1.669);iso.element.textContent='0 ℃ · '+Math.round(p.k/.006)+' m'
    sheet.position.y=level.position.y=zero
    level.visible=sheet.visible=iso.visible=show
   }}
 }
 const windward=note(c,'迎风坡',[-1.72,.95,1.14],'#107c69')
 const leeward=note(c,'背风坡',[1.66,.95,1.14],'#b5692b')
 const lifted=note(c,'凝结高度',[2,1,.34],'#b9630b',()=>next('base',250))
 const clouds=[cloud(c,random),cloud(c,random)],rainfall=[storm(c,random,land),storm(c,random,land)]
 const rising=trail(c,[[-3.41,.36,.654],[-2.64,.706,.688],[-1.51,1.299,.77],[-.761,2.22,.51],[0,2.76,.29]],0x008ac3,.023,3)
 const falling=trail(c,[[.022,2.76,.294],[1.172,2.23,.611],[1.85,1.215,.756],[3.165,.546,.667]],0xef9952,.023,3)
 on([land.terrain,land.strata,land.trees],()=>next('wind'))
 const windCtrl=['切换来风方向','wind']
 c.identify([windward,rising.node],'迎风坡','湿润空气沿坡上升，气压减小、空气膨胀降温。抬升达到凝结高度后可能成云致雨。',null,windCtrl)
 c.identify([leeward,falling.node],'背风坡','越过山脊的气流沿坡下沉，受压增温，相对湿度通常减小，降水相对较少。',null,windCtrl)
 on([...clouds,level],()=>next('base',250))
 gauge.visible=false;sheet.raycast=()=>{}
 let state,phase=0
 function animate(t){
  phase=t
  const {ratio,rise,direction,quantity}=state
  for(let i=0;i<clouds.length;i++){
   const x=-direction*(1.2+.63*i+.071*sin(1.09*t+.8*i))
   const z=i===0?1.213:-.47
   const y=max(rise,land.surface(x,z)*ratio+.428)+.244+.037*cos(t*.7+i)
   const g=clouds[i];g.position.set(x,y,z);g.scale.setScalar(i?.882:1.166)
   g.material.uniforms.storm.value=quantity
   if(rainfall[i].rain.visible)rainfall[i].pour(g,t,.145+quantity*.847,ratio)
  }
  rising.flow(t,.758);falling.flow(t,.736)
 }
 return {...motion,view:[.168,.446,1],fit:.998,center:[0,.618,0],hint:'点箭头看坡面 · 点山坡换风向 · 拖旗调山高',
  actions:[...motion.actions,{name:'切换来风方向',run:()=>next('wind')}],
  tick(t){if(motion.running())animate(t)},
  update(p,t,show){
   equipment(p,show)
   const direction=p.wind?-1:1,ratio=p.h/2500,rise=high*p.base/2500
   state={ratio,rise,direction,quantity:clip((p.h-p.base)/1900)}
   scale(ratio)
   for(let i=0;i<2;i++){
    clouds[i].visible=p.h>p.base
    rainfall[i].rain.visible=clouds[i].visible
   }
   for(const a of [rising,falling])a.node.scale.set(direction,ratio,1)
   level.position.y=sheet.position.y=rise
   windward.position.set(-2.483*direction,.805*ratio+.12,1.451)
   leeward.position.set(2.419*direction,.811*ratio+.114,1.373)
   lifted.position.set(2.114*direction,rise,1.823);lifted.element.textContent='凝结高度 '+p.base+' m'
   windward.visible=leeward.visible=lifted.visible=level.visible=sheet.visible=show
   animate(phase)
  }}
}

export {cloud,storm,trail,control}

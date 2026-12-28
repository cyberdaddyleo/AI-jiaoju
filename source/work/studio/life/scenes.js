import {flower,pore,scope} from './details.js'
import {weatherDesk} from './climate.js'
import {tectonics} from './lithosphere.js'
import {riverLab} from './field.js'
import {routes} from './field.js'
import {contours} from './field.js'
import {measure} from './district.js'
import {farms} from './district.js'
import {zoning} from './district.js'
import {residents} from './district.js'
import {casework} from './cabinet.js'
import {chromosome} from './cytology.js'
import {transport} from './cytology.js'
import {nutrition} from './circulation.js'
import {respiratory} from './circulation.js'
import {cardiovascular} from './circulation.js'
import {impulses} from './anatomy.js'
import {vision} from './anatomy.js'
import {energy} from './botany.js'
import {heredity} from './botany.js'
import {sprouts} from './botany.js'
import {habitat} from './ecology.js'
import {observatory} from './observatory.js'
import {breeze,channel,weather} from './coast.js'
import {crosses,cellSize} from './traits.js'
import {division} from './division.js'
import {catchment,alpine} from './catchment.js'
import {cells} from './micro.js'
const {abs,sin,cos,min,max,PI,asin,sqrt,exp}=Math,rad=PI/180,full=PI*2;
const inSet=(key,ids)=>ids.split(' ').includes(key)
const clip=(x,lo=0,hi=1)=>max(lo,min(hi,x))
function helpers(c){
 const {T,root,focus}=c;
 const vector=(...p)=>new T.Vector3(...p);
 const group=(parent=root)=>{const g=new T.Group();parent.add(g);return g}
 const place=(shape,x,y,z,parent=root)=>{const o=shape;o.position.set(x,y,z);parent.add(o);return o}
 const mesh=(geo,col,x,y,z,parent,options={})=>place(new T.Mesh(geo,new T.MeshStandardMaterial({color:col,roughness:.37,...options})),x,y,z,parent)
 const ball=(r,col,x=0,y=0,z=0,parent,options)=>mesh(new T.SphereGeometry(r,24,16),col,x,y,z,parent,options);
 const rod=(r,col,pos1,pos2,parent)=>{const x=mesh(new T.CylinderGeometry(r,r,1,16),col,0,0,0,parent);line(x,pos1,pos2);return x}
 const line=(x,a,b)=>{const v=vector(...b).sub(vector(...a));x.scale.y=max(.0001,v.length());x.position.copy(vector(...a).lerp(vector(...b),.5));x.quaternion.setFromUnitVectors(vector(0,1,0),v.normalize())}
 const press=(obj,name,detail)=>obj.traverse(x=>{if(x.isMesh)focus(x,name,detail)})
 const find=(obj,key)=>obj.getObjectByName(key)
 return {vector,group,place,mesh,ball,rod,line,press,find}
}
// Derive the model-space point after any orbit, pan or zoom.
function interactions(c){
 const {m,root,params}=c
 let now=c.p
 const controls=new Map(m.params.map(q=>[q.key,q]))
 function apply(vals,why=''){
  const result={},note=[]
  for(const [key,val] of Object.entries(vals)){
   const q=controls.get(key)
   if(!q||!Number.isFinite(val))continue
   const x=q.options?val:+clip(q.min+Math.round((val-q.min)/q.step)*q.step,q.min,q.max).toFixed(6)
   const text=q.options?q.options.find(([v])=>v===x)?.[1]:String(x)+(q.unit||'')
   if(text==null)continue
   result[key]=x;note.push(q.label+' '+text)
  }
  if(!note.length)return false
  params(result)
  if(why)c.explain?.(note.join(' · '),why)
  return true
 }
 function next(key,amount,why=''){
  const q=controls.get(key)
  if(!q)return false
  const v=now[key],opts=q.options
  if(opts)return apply({[key]:opts[(opts.findIndex(([n])=>n===v)+1)%opts.length][0]},why)
  return apply({[key]:v>=q.max?q.min:min(q.max,v+(amount||q.step))},why)
 }
 function on(objects,fn,ref=root){
  const action=(uv,hit)=>fn(now,hit?.point?ref.worldToLocal(hit.point.clone()):null,hit)
  for(const obj of [objects].flat(Infinity)){
   if(!obj)continue
   obj.userData.pick=action
   obj.traverse(o=>{if(o.isMesh||o.element)o.userData.pick=action})
  }
 }
 return {apply,next,on,track:p=>{now=p}}
}
export async function create(c){
 const interact=interactions(c)
 const api=await prepare({...c,...interact})
 if(api){const update=api.update;api.update=(p,t,s)=>{interact.track(p);update?.(p,t,s)}}
 return api
}
async function prepare(c){
 const {id,subject}=c
 if(subject==='geo'){
  if(inSet(id,'plates'))return tectonics(c)
  if(inSet(id,'flood meander'))return riverLab(c)
  if(inSet(id,'profile chinaSteps'))return routes(c)
  if(inSet(id,'contour'))return contours(c)
  if(inSet(id,'scaleMap mapTravel'))return measure(c)
  if(inSet(id,'farmChoice farmProfit'))return farms(c)
  if(inSet(id,'rent'))return zoning(c)
  if(inSet(id,'age depRatio population urbanization'))return residents(c)
  if(inSet(id,'rainSlope snowLine'))return alpine(c)
  if(inSet(id,'waterBalance rainBudget'))return catchment(c)
  if(inSet(id,'globe coord localTime seasons datelineFlight sunIncline sunHeight'))return observatory(c)
  if(id==='cyclone'||id==='climate')return weatherDesk(c)
  if(id==='discharge')return channel(c)
  if(id==='front')return weather(c)
  if(id==='seaBreeze')return breeze(c)
 }
 if(subject==='bio'){
  if(inSet(id,'strandRatio'))return chromosome(c)
  if(inSet(id,'diffusionFlux carrierSat'))return transport(c)
  if(inSet(id,'digestion nephronRoutes'))return nutrition(c,instanceParts)
  if(inSet(id,'breath ventilation'))return respiratory(c,instanceParts)
  if(inSet(id,'heartVolume bloodLoop'))return cardiovascular(c)
  if(inSet(id,'stimulus reflex'))return impulses(c,instanceParts)
  if(inSet(id,'retinalFocus'))return vision(c)
  if(inSet(id,'pyramid trophicLoss'))return energy(c)
  if(inSet(id,'alleles heterozygote enzymeLoad feedbackLoop'))return heredity(c)
  if(inSet(id,'leafCarbon lightBalance seedling seedRate'))return sprouts(c,instanceParts)
  if(inSet(id,'deer speciesCurve predatorCycle growthRate carbon'))return habitat(c)
  if(inSet(id,'cellMap waterCell'))return cells(c)
  if(typeof bioMore==='function')return bioMore(c)
 }
 return null
}
function instanceParts(T,group){
 group.updateWorldMatrix(true,true)
 const sets=new Map(),inv=group.matrixWorld.clone().invert()
 group.traverse(mesh=>{
  if(!mesh.isMesh||mesh.isInstancedMesh)return
  const key=mesh.geometry.uuid+'/'+mesh.material.uuid
  if(!sets.has(key))sets.set(key,[])
  sets.get(key).push(mesh)
 })
 for(const list of sets.values()){
  if(list.length<3)continue
  const each=new T.InstancedMesh(list[0].geometry,list[0].material,list.length)
  each.name='batch_'+list[0].name
  list.forEach((o,i)=>{each.setMatrixAt(i,new T.Matrix4().multiplyMatrices(inv,o.matrixWorld));o.removeFromParent()})
  group.add(each)
 }
}
async function bioMore(c) {
 const {id,T,root,load,focus,label,params}=c,{mesh,ball,group,rod,line,press,find}=helpers(c)
 const mk=async(name)=>{const a=await load(name+'.glb');root.add(a);return a}
 const tags=[],tag=(name,xyz,g=root,color='#246955')=>{const x=label(name,xyz,{parent:g,color});tags.push(x);return x}
 const showTags=s=>tags.forEach(a=>a.visible=!!s)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i))
 const mark=(g,prefix,title,txt)=>g.traverse(x=>{if(x.isMesh&&x.name.startsWith(prefix))focus(x,title,txt)})
 if(id==='flowerFruit'){
  const a=await mk('bloom'),bloom=find(a,'Petals'),ov=find(a,'Ovary'),pollen=find(a,'Pollen')
  const atlas=await casework(c,'orchard')
  const shell=atlas.piece('pericarp',.021,-.012,.031,1.054)
  shell.material.side=T.DoubleSide
  const nuts=times(4,i=>atlas.piece('kernel',0,0,0))
  const eggs=times(4,i=>find(a,'Ovule'+i))
  instanceParts(T,bloom);instanceParts(T,pollen)
  press(bloom,'花冠与生殖结构','雄蕊的花药产生花粉，柱头可以接受花粉。')
  press(ov,'子房与胚珠','受精后，子房可发育成果实，胚珠可发育成种子。')
  const ta=tag('柱头',[0,.67,1]),tb=tag('子房',[.36,-.25,.52]),tc=tag('果实',[.92,.42,.61]),td=tag('种子',[-.45,.13,.92])
  let now
  const te=tag('花药',[.588,.34,.8],root,'#98611a'),tf=tag('花瓣',[-.908,-.53,.312],root,'#ac3b61')
  te.userData.offset=[.242,-.124];tf.userData.offset=[-.181,.19]
  ta.userData.offset=[-.271,-.191];tb.userData.offset=[.279,.196]
  flower(c,a,shell,nuts,[ta,tb,tc,td,te,tf])
  return {view:[.253,.184,1],fit:1.082,extent:[[-1.638,-1.784,.231],[1.64,1.817,.022]],hint:'点花的各部位观察 · 右上角切换阶段',actions:[{name:'下一阶段',run:()=>params({stage:(now.stage+1)%4})}],update(p,t,s){
   now=p
   const fruit=p.stage===3
   bloom.visible=!fruit;pollen.visible=p.stage===1
   ov.visible=!fruit;ov.scale.setScalar(p.stage===2?1.44:1)
   shell.visible=fruit
   nuts.forEach((o,i)=>{
      const u=i*full/p.ov-.533,r=p.ov===1?0:.331
      o.visible=fruit&&i<p.ov
      o.position.set(r*sin(u),r*cos(u),.086);o.rotation.z=-u
   })
   td.position.copy(nuts[0].position);td.position.z+=.085
   td.element.textContent='种子  '+p.ov+' 粒'
   tc.position.set(.821,.543,.115)
   ta.position.set(.012,.334,.912)
   tb.position.set(.275,-.177,.355)
   eggs.forEach((o,i)=>{o.visible=i<p.ov;const t=i*full/p.ov,d=p.ov>1?.157:0;o.position.set(d*sin(t),d*cos(t),p.ov>1?.487:.52);o.rotation.z=-t})
   te.visible=tf.visible=ta.visible=tb.visible=s&&!fruit;tc.visible=td.visible=s&&fruit
  }}
 }
 if(id==='stoma'){
  const skin=await mk('pore'),guards=times(2,i=>find(skin,'Guard'+i))
  for(let g of guards)press(g,'保卫细胞','成对的保卫细胞围成气孔，调节气体交换和水分散失。')
  // Anchor the outer membrane to the surrounding epidermis. Vary only the
  // inner wall and its contents so a closed pore never leaves a lateral hole.
  const cavity=find(skin,'Cavity'),shapes=[],grains=[]
  const deform=(x,y,s)=>{
   const a=sqrt(max(.0001,1-(y/.936)**2))
   const radius=.224*(.69+.31*a)*a**.224,mid=.332*a**.72
   const u=clip(.5+(x*s-mid)/(radius*2)),edge=mid+radius+.072*a
   return [s*(edge*u+.003*(1-u)*a),s*.198*(1-u)*a**1.33]
  }
  guards.forEach((g,i)=>{
   const s=i?1:-1
   g.traverse(o=>{
    if(!o.isMesh)return
    if(o.position.length()>.01){
     grains.push([o,...deform(o.position.x,o.position.y,s)])
     return
    }
    const pos=o.geometry.attributes.position,data=new Float32Array(pos.count*2)
    for(let j=0;j<pos.count;j++){
      const [base,dx]=deform(pos.getX(j),pos.getY(j),s)
      data[2*j]=base;data[2*j+1]=dx
    }
    shapes.push([o.geometry,pos,data])
   })
  })
  let aperture=-1
  const open=k=>{
    if(k===aperture)return
    aperture=k
    for(const [geo,pos,data] of shapes){
     for(let j=0;j<pos.count;j++)pos.setX(j,data[2*j]+k*data[2*j+1])
     pos.needsUpdate=true;geo.computeVertexNormals();geo.computeBoundingSphere()
    }
    for(const [o,base,dx] of grains)o.position.x=base+k*dx
    if(cavity){cavity.scale.x=.06+.196*k;cavity.visible=k>.01}
  }
  const vapor=times(9,i=>ball(.048,'#3b98dc',sin(i*4)*.164,cos(i*1.92)*.27,.38+i*.106))
  tag('保卫细胞',[-.37,.32,.39]);tag('气孔',[.032,-.21,.237])
  pore(c,skin,tags)
  c.on(vapor,()=>c.next('humidity',10))
  const reduced=matchMedia('(prefers-reduced-motion: reduce)')
  let alive=false
  const air=tag('相对湿度',[.154,.422,1.061],root,'#2a70b2')
  c.on(air,()=>c.next('humidity',10))
  return {actions:[{name:'完全闭合',run:()=>c.apply({open:0})},{name:'完全开放',run:()=>c.apply({open:100})}],view:[.42,-.46,1],hint:'点选结构查看作用 · 点水滴调湿度',update(p,t,s){
   const k=p.open/100
   open(k)
   vapor.forEach((v,i)=>v.visible=i<Math.round(k*(100-p.humidity)*9/80))
   showTags(s)
   air.element.textContent='湿度 '+p.humidity+'%'
   alive=vapor[0].visible&&!reduced.matches
  },running:()=>alive,tick(t,dt){
    if(!alive)return
    vapor.forEach((v,i)=>{
       const k=(t*.349+i*.827)%1
       v.position.set(sin(i*4+k*.783)*(.078+.197*k),cos(i*1.919+k)*.264,.337+k*.964)
       v.scale.setScalar(.413+.771*sin(k*PI))
    })
  }}
 }
 if(typeof dataBio==='function')return dataBio(c)
 return null
}

async function dataBio(c){
 const {T,id,root,label,params,focus,m,load}=c,{mesh,rod,line,ball,group,vector,find,press}=helpers(c)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i)),tags=[]
 const tag=(t,p,parent=root)=>{let o=label(t,p,{parent,color:'#1b6263'});tags.push(o);return o}
 const show=s=>tags.forEach(o=>o.visible=!!s)
 const box=(w,h,d,col,x,y,z,g=root,ops={})=>mesh(new T.BoxGeometry(w,h,d),col,x,y,z,g,ops)
 const bead=(g=root)=>ball(.07,'#fb982e',0,0,0,g,{emissive:'#ae5216'})
 const mk=async(name)=>{const a=await load(name+'.glb');root.add(a);return a}
 if(id==='scopeArea'){
  const a=await mk('scope');a.position.x=-.946;instanceParts(T,a)
  // The field of view and the students' specimen share a plane. Magnification
  // increases both specimen radius and the distance between specimen centres.
  const aperture=group()
  aperture.position.set(1.356,.016,.021)
  const rim=(r,t,col,z,rough=.4)=>mesh(new T.TorusGeometry(r,t,10,96),col,0,0,z,aperture,{metalness:.35,roughness:rough})
  const field=mesh(new T.CylinderGeometry(1.038,1.038,.092,96),'#dff6ec',0,0,0,aperture,{roughness:.39})
  field.rotation.x=PI/2
  rim(1.046,.065,'#294965',0);rim(1.043,.024,'#7596ae',.052);rim(.997,.013,'#115169',.054)
  const marks=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshBasicMaterial({color:0x88a7b2}),60),matrix=new T.Object3D()
  for(let i=0;i<60;i++){
   const th=i*PI/30,n=i%5===0?.083:.039
   matrix.position.set((.989-n*.52)*cos(th),(.989-n*.52)*sin(th),.055)
   matrix.rotation.z=th;matrix.scale.set(n,i%5===0?.014:.006,.003)
   matrix.updateMatrix();marks.setMatrixAt(i,matrix.matrix)
  }
  aperture.add(marks)
  const colony=(r,col,cap,roughness=.48)=>{
   const batch=new T.InstancedMesh(new T.SphereGeometry(r,r<.02?8:26,r<.02?5:15),new T.MeshStandardMaterial({color:col,roughness,metalness:.031}),cap)
   batch.frustumCulled=false;batch.userData.noFit=true;aperture.add(batch)
   return batch
  }
  const coats=colony(.107,'#4fba97',57),cells=colony(.092,'#a6dfb7',57),nuclei=colony(.039,'#498684',57),flecks=colony(.012,'#609d63',57*6)
  const set=(batch,i,x,y,z,w,h,d,angle=0)=>{
   matrix.position.set(x,y,z);matrix.rotation.z=angle;matrix.scale.set(w,h,d)
   matrix.updateMatrix();batch.setMatrixAt(i,matrix.matrix)
  }
  const atlas=await casework(c,'orchard')
  const slides=atlas.piece('slideSet',.198,-1.228,.598,.641,-.218)
  slides.rotation.x=.492
  const magnify=tag('物镜',[-1.26,.007,.25]),diameter=tag('视野',[1.347,1.068,.092])
  const span=rod(.009,0x15656c,[-.978,0,.363],[.978,0,.363],aperture)
  const ends=[-1,1].map(k=>rod(.011,0x15656c,[k*.972,-.076,.363],[k*.972,.076,.363],aperture))
  const magnifyTag=tag('基准直径',[.099,-1.204,.657])
  magnifyTag.userData.offset=[.002,.135]
  scope(c,a)
  c.on([aperture,tags],()=>c.next('a',5,'同一目镜下，物镜倍率越高，视野直径越小。'))
  c.on([slides,magnifyTag],()=>c.next('k',.5))
  return {view:[.116,.142,1],fit:1.128,hint:'点镜身认部件 · 点视野调倍率',update(p,t,s){
   span.visible=s;ends.forEach(o=>o.visible=s)
   magnify.element.textContent='物镜 '+p.a+'×'
   diameter.element.textContent='视野直径 '+Number((10*p.k/p.a).toFixed(2))+' mm'
   magnifyTag.element.textContent='10× 基准 '+p.k+' mm'
   show(s)
   const l=p.a/(10*p.k)
   let n=0
   for(let i=0;i<57;i++){
    const d=sqrt(i)*.252*l;if(d>=.997-.107*l)continue
    const x=d*cos(i*2.4),y=d*sin(i*2.4),az=i*3.72+.17
    set(coats,n,x,y,.08,l,.897*l,.244*l,az)
    set(cells,n,x,y,.086+.016*l,l,.896*l,.231*l,az)
    set(nuclei,n,x+.018*cos(az)*l,y+.025*sin(az)*l,.088+.04*l,.79*l,.73*l,.28*l,az)
    for(let j=0;j<6;j++){
     const u=az+PI/3*j,r=.066+.006*cos(u+az)
     set(flecks,n*6+j,x+r*cos(u)*l,y+r*sin(u)*l,.087+.034*l,l*.82,l*.61,.46*l,u)
    }
    n++
   }
   for(const batch of [coats,cells,nuclei,flecks]){
     batch.count=batch===flecks?n*6:n;batch.instanceMatrix.needsUpdate=true
     batch.computeBoundingSphere()
   }
  }}
 }
 if(id==='cellRatio')return cellSize(c)
 if(inSet(id,'mitosis meiosis'))return division(c)
 if(inSet(id,'pea independent'))return crosses(c)
 return evidence(c)
}


async function evidence(c){
 const {T,id,root,label,params,focus,m}=c,{mesh,rod,line,ball,group,vector}=helpers(c)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i)),tags=[]
 const tag=(t,p,parent=root)=>{let o=label(t,p,{parent,color:'#225657'});tags.push(o);return o}
 const show=s=>tags.forEach(o=>o.visible=!!s)
 const box=(w,h,d,col,x,y,z,g=root,ops={})=>mesh(new T.BoxGeometry(w,h,d),col,x,y,z,g,ops)
 const colors=['#31a473','#2c98d3','#f8a62c','#c56273']
 if(id==='web'){
  const species=['草','蝗虫','蛙','蛇','兔','鹰']
  const coords=[[-3.202,-.428,0],[-1.941,1.196,0],[0,1.203,0],[1.954,1.19,0],[-.751,-1.236,0],[3.147,-.747,0]]
  const source=await c.load('meadow.glb'),atlas=await casework(c,'orchard')
  const nodes=coords.map((xyz,i)=>{
   const hub=group();hub.position.fromArray(xyz)
   const inset=source.getObjectByName('node'+i)
   hub.add(inset)
   const scale=[.779,.683,.859,.869,.773,.608][i]
   inset.scale.setScalar(scale)
   inset.position.set(0,[.162,-.019,.03,.1,.03,.233][i],0)
   inset.rotation.y=[0,-.23,-.16,.04,-.16,-.18][i]
   const rim=atlas.piece(i===2?'pond':'islet',0,-.414,0,1,0,hub)
   const halo=mesh(new T.TorusGeometry(.655,.032,9,64),0x11a27c,0,-.329,0,hub,{emissive:0x036349})
   halo.rotation.x=-PI/2
   const pin=tag(species[i],[0,-.678,.305],hub)
   c.on([hub,pin],()=>c.apply({id:i}))
   return {hub,rim,inset,halo,pin,scale}
  })
  const arcs=[[0,1],[1,2],[2,3],[0,4],[4,5],[3,5],[2,5]].map(([u,v])=>{
    const a=vector(...coords[u]),b=vector(...coords[v]),d=b.clone().sub(a).normalize()
    const n=group()
    a.addScaledVector(d,[.716,.695,.69,.68,.707,.803][u])
    b.addScaledVector(d,-[.703,.717,.708,.694,.711,.807][v])
    const shaft=rod(.027,0x157463,a.toArray(),b.clone().addScaledVector(d,-.17).toArray(),n)
    const head=mesh(new T.ConeGeometry(.104,.237,20),0x137768,...b.clone().addScaledVector(d,-.116).toArray(),n)
    head.quaternion.setFromUnitVectors(vector(0,1,0),d)
    return {u,v,n,head,shaft}
  })
  return {view:[.02,.232,1],fit:1.034,hint:'点选生物，沿箭头观察能量流向',update(p,t,s){
   show(s)
   const active=new Set([p.id])
   for(const x of arcs){
    x.n.visible=!p.view||(p.view===1?x.v:x.u)===p.id
    if(x.n.visible){active.add(x.u);active.add(x.v)}
    const tone=[x.u,x.v].includes(p.id)?0xe57922:0x107363
    x.head.material.color.setHex(tone);x.shaft.material.color.setHex(tone)
   }
   nodes.forEach(({inset,halo,rim,pin,scale},i)=>{
    halo.visible=i===p.id;rim.material.color.setScalar(active.has(i)?1:.39);rim.material.emissive.set(i===p.id?0x243807:0)
    inset.scale.setScalar(scale*(i===p.id?1.066:.984))
    inset.traverse(o=>{if(o.material)o.material.color.setScalar(active.has(i)?1.12:.612)})
    if(pin.element){
     pin.element.style.color=i===p.id?'#fff':'#185350'
     pin.element.style.background=i===p.id?'#0a806e':''
    }
   })
  }}
 }
 return null
}

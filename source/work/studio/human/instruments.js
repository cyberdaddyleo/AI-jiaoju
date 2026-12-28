import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
// On the drawing surface a unit of length is independent of the zoom level.
// The same XY coordinates drive the printed scales, dynamic objects and pick rays.
const groups={
 drafting:'quadratic linear inverse exponential sinusoid tangent vertexRoot derivativeSlope absSym linearSystem vectorParallelogram complexRotation frequency',
 dial:'inscribed unitCircle sectorChord',
 beams:'equation',
 meter:'numberLine inequality',
 chance:'twoDice',
 sampleBase:'sequence statistics binomial sampleAtLeast geoSum',
}
const circle=Math.PI*2
export async function instrument(ctx){
 const {id,root,T,area,load,explain,m}=ctx
 const type=Object.keys(groups).find(k=>groups[k].split(' ').includes(id))||'forms'
 const library=new Map(),varnish=new Map()
 await Promise.all(['calipers','mathParts'].map(async id=>{
   const kit=await load(id+'.glb')
   kit.traverse(o=>{
    if(!o.isMesh)return
    library.set(o.name.slice(id.length+1),o.geometry)
    o.material.dispose()
   })
 }))
 // Reuse the machined parts on every drag; releasing their vertex buffers
 // after each value change would repeatedly upload identical geometry.
 const mount=(display,name,[x,y,z],scale=1,colour=0xffffff,yaw=0)=>{
  const metal=name!=='cap'&&name!=='weight'
  const key=(metal?'alloy':'enamel')+colour
  let material=varnish.get(key)
  if(!material){
   material=new T.MeshStandardMaterial({vertexColors:true,color:colour,metalness:metal?.386:.146,roughness:metal?.271:.241})
   material.userData.kind=metal?'steel':'enamel'
   ctx.finish?.(material)
   varnish.set(key,material)
  }
  const o=new T.Mesh(library.get(name),material)
  if(!library.has(name))throw Error('绘图仪缺少组件 '+name)
  o.name='plot.'+name
  o.position.set(x,y,z);o.rotation.z=yaw
  o.castShadow=o.receiveShadow=true;o.userData.machined=true
  if(Array.isArray(scale))o.scale.set(...scale);else o.scale.setScalar(scale)
  display.add(o)
  return o
 }
 const stage=area?.closest?.('.vWorld')
 let readout,value,tip,bar,tools
 const paper=type==='drafting'
 const ground=paper||type==='dial'||type==='chance'||type==='meter'
 if(stage){
  stage.classList.add('mathWorld');stage.dataset.gauge=type
  bar=document.createElement('section');bar.className='mathStrip';bar.setAttribute('aria-label','算式和结果')
  bar.innerHTML='<button type="button" class="mathExpression" title="查看核心公式"><strong></strong><small></small></button><output></output>'
  tools=stage.querySelector('.vTools')
  readout=bar.querySelector('strong');value=bar.querySelector('output');tip=bar.querySelector('small')
  bar.querySelector('button').onclick=()=>explain('核心公式',[m.formula,m.conclusion||m.question].filter(Boolean).join('　'))
  if(tools)bar.append(tools)
  stage.append(bar)
 }
 const expression=(name,answer)=>{
  if(!readout)return
  readout.textContent=name;readout.dataset.long=name.length>=22?'2':name.length>=15?'1':'0'
  value.textContent=answer;value.dataset.long=answer.length>=17?'2':answer.length>=13?'1':'0'
 }
 if(type!=='forms'){
  const rig=await load(type+'.glb')
  if(stage&&!stage.isConnected)return {type,expression}
  const materials=new Map()
  rig.traverse(o=>{
   if(!o.isMesh)return
   const enamel=/porcelain|rules/.test(o.name)
   if(!materials.has(enamel)){
    let mat=o.material.clone()
    mat.color.multiplyScalar(enamel?.768:.869);mat.metalness=enamel?.044:.309
    mat.roughness=enamel?.45:.328
    mat.userData.kind=enamel?'enamel':'steel'
    materials.set(enamel,mat)
   }
   o.material=materials.get(enamel)
  })
  root.add(rig)
 }
 // The proof pieces cast a soft shadow on an invisible receiver.
 if(type==='forms'||type==='beams'||type==='meter'){
  const shadow=new T.Mesh(new T.PlaneGeometry(10,6.7),new T.ShadowMaterial({color:0x24496f,transparent:true,opacity:.215,depthWrite:false}))
  shadow.position.set(0,3.174,type==='forms'?-.09:-.458);shadow.receiveShadow=true
  shadow.userData.noFit=true;shadow.raycast=()=>{};root.add(shadow)
 }
 const size=type==='meter'?[4.3,1.73]:type==='chance'?[3.473,2.81]:type==='dial'?[2.842,2.805]:type==='beams'?[3.901,2.68]:type==='sampleBase'?[4.197,2.621]:type==='forms'?[id==='pythagoras'||id==='squareIdentity'?3.42:3.908,2.572]:[4.397,2.914]
 const angle={drafting:[.066,.197,1],dial:[.101,.486,1],meter:[.041,.453,1],beams:[.163,.341,1],chance:[.111,.221,1],sampleBase:[.224,.231,1],forms:[.119,.391,1]}
 let straight=false
 const geometry=id==='pythagoras'||id==='squareIdentity'||id==='triangle'||id==='similarity'
 const calibration=geometry||paper||type==='dial'
 const actions=[
  {name:'正视图',run(el){
   straight=!straight
   if(el){el.textContent=straight?'立体图':'正视图';el.setAttribute('aria-pressed',String(straight))}
   ctx.reframe?.()
  }},
 ]
 function twoD(){return straight}
 const anchor=[0,3.167,type==='sampleBase'?.207:type==='forms'?.147:0]
 return {
   type,expression,mount,actions,twoD,ground,calibration,paper,
   get view(){return straight?[0,0,1]:angle[type]},center:anchor,
   extent:[[-size[0],anchor[1]-size[1],-.067],[size[0],anchor[1]-size[1],-.067],[-size[0],anchor[1]+size[1],.127],[size[0],anchor[1]+size[1],.127]],
   instruction(s){if(tip)tip.textContent=s},
   dispose(){library.forEach(g=>g.dispose());varnish.forEach(m=>m.dispose());if(bar){if(tools)stage.append(tools);bar.remove();stage.classList.remove('mathWorld');delete stage.dataset.gauge}}
 }
}
export function benchParts(T,add,display,rig){
 const part=(...args)=>rig.mount(display,...args)
 const chrome='#9ebdd4',light='#f2fbff',dark='#173d60',steel='#587f9e',copper='#eda143'
 function ingot(x,y,w,h,material,d=.253,z=.033,r=.048){
  const H=Math.max(h,.007),W=Math.max(w,.007)
  const obj=add(new RoundedBoxGeometry(W,H,d,2,Math.min(d*.45,W*.193,H*.193,r)),material,z+d/2)
  obj.position.x=x;obj.position.y=y;return obj
 }
 function post(x,y,r,h,c,z=0,n=24,r2=r){
  const obj=add(new T.CylinderGeometry(r2,r,h,n),c,z+h/2)
  obj.position.x=x;obj.position.y=y;obj.rotation.x=Math.PI/2;return obj
 }
 function fillet(x,y,r,t,c,z=0,n=36){
  if(r<=0||t<=0)return
  const obj=add(new T.TorusGeometry(r,t,7,n),c,z)
  obj.position.x=x;obj.position.y=y;return obj
 }
 function handle([x,y],c,r=.103,z=.218,flat=false){
  if(!Number.isFinite(x+y+z))return null
  const h=Math.max(.034,z-.016)
  if(!flat){
   post(x,y,r*.645,h,steel,.008,19)
   part('pivot',[x,y,h],r)
   return part('cap',[x,y,h],r,c)
  }
  const o=add(new T.SphereGeometry(r,20,12),c,h+.034)
  o.position.x=x;o.position.y=y;o.scale.z=flat?.66:.814
  return o
 }
 function plateMark(q,x,y,z,r,c,base=light){
  const set=[[],[4],[0,8],[0,4,8],[0,2,6,8],[0,2,4,6,8],[0,2,3,5,6,8]]
  const body=ingot(x,y,r,r,base,r*.317,z,r*.154)
  for(const k of set[q])post(x+((k%3)-1)*r*.265,y+(1-Math.floor(k/3))*r*.265,r*.068,.012,c,z+r*.316,10)
  return body
 }
 function lap(pts,color,start,end,width=.013){
  const [a,b]=pts,dx=b[0]-a[0],dy=b[1]-a[1],length=Math.hypot(dx,dy)
  if(length<.0001)return
  const o=add(new T.CylinderGeometry(width,width,length,7),color,start);o.rotation.z=Math.atan2(dy,dx)-Math.PI/2
  o.position.x=a[0]+dx/2;o.position.y=a[1]+dy/2
  return o
 }
 function square(pts,c,side,h,rim='#e5f6ff'){
  // A square of integer side is tiled as area units. Irrational lengths stay continuous.
  const [a,b,,d]=pts,u=[b[0]-a[0],b[1]-a[1]],v=[d[0]-a[0],d[1]-a[1]]
  const at=(x,y)=>[a[0]+u[0]*x+v[0]*y,a[1]+u[1]*x+v[1]*y]
  const angle=Math.atan2(u[1],u[0])
  const w=Math.hypot(...u),H=Math.hypot(...v)
  if(!w||!H)return
  const cells=Number.isInteger(side)&&side<=10&&side>=1?side:1
  const [mx,my]=at(.5,.5)
  const deck=ingot(mx,my,w-.014,H-.014,c,h-.045,.012,.046)
  deck.rotation.z=angle
  if(cells>1){
    const step=Math.min(w,H)/cells
    const geo=new RoundedBoxGeometry(w/cells-.023,H/cells-.023,.119,3,Math.min(.041,step*.185))
    const tint=new T.Color(c).multiplyScalar(1.14)
    const part=add(geo,tint.getHex(),0)
    display.remove(part)
    const batch=new T.InstancedMesh(geo,part.material,cells*cells)
    const temp=new T.Object3D();temp.rotation.z=angle
    for(let i=0;i<cells;i++)for(let j=0;j<cells;j++){
     const [x,y]=at((i+.5)/cells,(j+.5)/cells)
     temp.position.set(x,y,h-.009);temp.updateMatrix()
     batch.setMatrixAt(i*cells+j,temp.matrix)
     batch.setColorAt(i*cells+j,new T.Color().setScalar((i+j)%2===0?.907:1.02))
    }
    batch.castShadow=batch.receiveShadow=true;display.add(batch)
  }else{
   for(let i=0;i<4;i++)lap([pts[i],pts[(i+1)%4]],rim,h-.023,0,.009)
  }
 }
 function plateMarkings(x,y,k,cols,labelFn){
  const step=circle/k
  for(let i=0;i<k;i++){
   const a=step*i
   const r=2.134
   labelFn(i*360/k,x+r*Math.cos(a),y+r*Math.sin(a),31,cols[i%cols.length])
  }
 }
 function link(p,q,z,width=1){
  const x=q[0]-p[0],y=q[1]-p[1]
  if(Math.hypot(x,y)<.004)return
  return part('links',[(p[0]+q[0])*.5,(p[1]+q[1])*.5,z],[Math.hypot(x,y),width,1],0xffffff,Math.atan2(y,x))
 }
 return {ingot,post,fillet,handle,plateMark,lap,square,plateMarkings,part,link}
}

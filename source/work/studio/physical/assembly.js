// Blender parts are centred on their working pivot. Cache their read-only
// vertex arrays, never a mutable scene, camera, label or classroom state.
const kits=new WeakMap()
export async function workshop({load,subject,id}){
 let cache=kits.get(load)
 if(!cache)kits.set(load,cache=new Map())
 const names=new Set(['hardware'])
 if(subject==='chem'||'density hydro thermalMix heat melting boiling joule gasLaw firstLaw gasIso'.split(' ').includes(id))names.add('wetlab')
 names.add('atomworks')
 if(subject==='phy'&&'pressure fall uniform pendulum circular doppler projectile energy impulsePlot elasticWave resistance'.split(' ').includes(id))names.add('motionCabinet')
 if(subject==='phy'&&'incline projectile spring energy resultant'.split(' ').includes(id))names.add('benchDynamics')
 if(subject==='phy'&&'density buoy hydro efficiency pulley'.split(' ').includes(id))names.add('fluidLab')
 if(subject==='phy'&&'powerLines noise motor compass bendingB'.split(' ').includes(id))names.add('waveBench')
 if(subject==='chem'&&'relativeMass moleCount elementFraction valence balance'.split(' ').includes(id))names.add('formulaCase')
 if(subject==='chem'&&'conserve ppt saltFraction dilution crystals phColor solutionDrop weakPh molarity purityBar freeEnergy yieldLimit rateCurve reactionHeat catalysis dynamicEquilibrium equilibriumShift'.split(' ').includes(id))names.add('solutionWorks')
 if((subject==='chem'?'crystals solutionDrop molarity rateCurve catalysis dynamicEquilibrium equilibriumShift':'efficiency pendulum newton fall collision resistance impulsePlot elasticWave noise spring').split(' ').includes(id))names.add('plotWindow')
 if(subject==='phy'&&'pulley efficiency buoy density pressure hydro spring resultant uniform pendulum incline newton fall projectile energy circular gravity collision vTime resistance impulsePlot elasticWave'.split(' ').includes(id))names.add('kinetics')
 if(subject==='phy'&&'sound medium echo noise waveSpeed standing superpose doppler beatsAir acSin'.split(' ').includes(id))names.add('acoustic')
 if(subject==='phy'&&'quantum shadow pinhole reflection refraction mirror lens vision prism doubleSlit fiberLimit malusLaw'.split(' ').includes(id))names.add('photon')
 if(subject==='phy'&&'thermometer melting boiling thermalMix heat conduction molecule fuel gasLaw firstLaw gasIso joule'.split(' ').includes(id))names.add('thermal')
 if(subject==='phy'&&'emTravel ohm circuit rheostat voltammetry lamp joule compass solenoid motor induction internal coulomb capacitor transformer powerLines bendingB quantum decayRate atomicLines'.split(' ').includes(id))names.add('electric')
 const geometry=Object.create(null)
 await Promise.all([...names].map(async key=>{
  if(!cache.has(key)){
   const result=load(key+'.glb').then(scene=>{
    const model={}
    scene.traverse(o=>{
     if(!o.isMesh)return
     const name=o.name.slice(key.length+1)
     model[name]=o.geometry
     o.material.dispose()
    })
    return model
   })
   result.catch(()=>cache.delete(key));cache.set(key,result)
  }
  Object.assign(geometry,await cache.get(key))
 }))
 return geometry
}
// Compact labels rigidly attached to scales and control panels. Textures only
// change when the reading changes, with no font textures allocated mid-frame.
export function lettering(T,group){
 let i=0
 const pool=[]
 function text(s,x,y,z,w,h,color='#f5fbff',bg='',angle=0,tilt=0,family='Arial,"PingFang SC",sans-serif'){
  let a=pool[i++]
  if(!a){
   const canvas=document.createElement('canvas');canvas.width=384;canvas.height=116
   const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
   const mesh=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map,transparent:true,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1,depthWrite:false}))
   mesh.raycast=()=>{};mesh.renderOrder=5;group.add(mesh)
   pool.push(a={mesh,map,canvas})
  }
  const {mesh,canvas,map}=a
  const sig=[s,color,bg,family,w/h].join('|')
  if(sig!==a.sig){
   const ctx=canvas.getContext('2d')
   const px=Math.ceil(Math.min(768,Math.max(84,100*w/h)))
   if(px!==canvas.width){map.dispose();canvas.width=px}
   ctx.clearRect(0,0,canvas.width,116)
   if(bg){ctx.fillStyle=bg;ctx.fillRect(0,0,canvas.width,116)}
   ctx.fillStyle=color;ctx.textBaseline='middle';ctx.textAlign='center'
   ctx.font='bold 84px '+family;ctx.fillText(s,canvas.width*.5,61,canvas.width-4)
   map.needsUpdate=true;a.sig=sig
  }
  mesh.visible=true;mesh.renderOrder=5;mesh.material.depthTest=true;mesh.position.set(x,y,z);mesh.scale.set(w,h,1);mesh.rotation.set(tilt,angle,0,'YXZ')
  return mesh
 }
 return {text,begin(){i=0},end(){for(let k=i;k<pool.length;k++)pool[k].mesh.visible=false}}
}

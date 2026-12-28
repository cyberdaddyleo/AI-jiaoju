// Painterly light without video textures. All scene meshes stay pickable and
// the real-time clock stops when the reading room is paused or offscreen.
export function localSky(T,root,content,id,set){
 let time=0
 const clock={value:0}, dynamic=!!set.river||!!set.reflection||!!set.cascade||id==='frontier'
 const waterUniforms=(source,kind)=>{
   const mat=source.clone()
   mat.userData.separateShade=true
   mat.customProgramCacheKey=()=> 'weather'+kind
   mat.onBeforeCompile=shader=>{
     shader.uniforms.inkTime=clock
     shader.vertexShader='varying vec3 place;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nplace=position;')
     shader.fragmentShader='varying vec3 place;\nuniform float inkTime;\n'+shader.fragmentShader
     const mist=`
       float h=clamp((place.y-1.45)/2.05,0.,1.);
       float s=sin(8.*place.y-2.8*inkTime+sin(place.x*16.));
       diffuseColor.a*=clamp((1.-h*h)*(1.+.19*s),0.,1.);
       outgoingLight=mix(vec3(.10,.075,.067),vec3(.78,.72,.63),.19+.54*h+.06*s);
     `
     const falls=`
       float jet=cos(93.*place.x+sin(23.*place.x+3.*place.y)*4.);
       float age=inkTime*5.6+place.y*4.94-place.x*.34;
       float spray=pow(.5+.5*cos(age+4.1*jet+sin(place.x*27.+3.*place.y)),6.);
       float edge=smoothstep(2.86,3.44,place.y)+1.-smoothstep(.1,.96,place.y);
       vec3 hue=mix(vec3(.085,.425,.65),vec3(.53,.932,.97),.52+.38*jet);
       outgoingLight=mix(outgoingLight,hue,.54);
       outgoingLight+=vec3(.65,.82,.95)*(.25*spray+.18*jet+.176+edge*.36);
     `
     shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',(kind==='smoke'?mist:falls)+'\n#include <opaque_fragment>')
   }
   if(kind==='smoke'){mat.transparent=true;mat.depthWrite=false;mat.opacity=.86}
   return mat
 }
 const reflection=set.reflection?pond(T,content,id,set,clock):null
 const kept=new Set(),changed=new Set()
 content.traverse(o=>{
   if(!o.isMesh)return
   const key=o.name
   if(reflection&&key.endsWith('_cue2stillwater')){
     const old=o.material
     o.material=reflection.create(old)
     changed.add(old)
   }else if(/_cue(?:2plume|[23]falls)/.test(key)){
     const prev=o.material
     o.material=waterUniforms(prev,key.includes('plume')?'smoke':'falls')
     changed.add(prev)
   }else kept.add(o.material)
 })
 for(const old of changed)if(!kept.has(old))old.dispose()
 let desc=null,shots=[]
 if(set.cascade){
   const g=new T.SphereGeometry(1,6,4)
   desc=new T.InstancedMesh(g,new T.MeshBasicMaterial({color:0xe8ffff,transparent:true,opacity:.81,depthWrite:false}),124)
   desc.userData.noFit=true;desc.frustumCulled=false;desc.raycast=()=>{};root.add(desc)
   for(let i=0;i<124;i++){
     const phi=2.399*i,w=.51+.489*Math.sin(4.448*i),x=.493*(Math.sin(5.753*i)+Math.sin(.511*i)),v=(i*.61803399)%1
     shots.push([phi,w,x,v])
   }
 }
 const pose=new T.Object3D()
 function tick(dt){
   time+=dt;clock.value=time;reflection?.sync()
   if(!desc)return
   for(let j=0;j<shots.length;j++){
     const [phi,w,x,v]=shots[j],u=(v+time*(.722+.71*w))%1
     if(j<72){
       const z=u*u
       pose.position.set((.61+.325*z)*x,3.349-3.207*z,-.472+1.004*u+.534*z+.077*w)
       pose.scale.set(.014,.068*(.81+z),.015).multiplyScalar(.59+.81*w)
       pose.rotation.set(-.41,.081,.045*x)
     }else{
       pose.position.set(.877*x+.479*u*Math.cos(phi),.148+u*(1-u)*(.525+.97*w),.834+.497*u*Math.sin(phi))
       pose.scale.setScalar(.041*(1-u)*(.38+.8*w));pose.rotation.set(0,0,0)
     }
     pose.updateMatrix();desc.setMatrixAt(j,pose.matrix)
   }
   desc.instanceMatrix.needsUpdate=true
 }
 const lamps=[]
 if(id==='moonCourt'||id==='springRain'){
   const moon=new T.PointLight(0xdbf5ff,id==='moonCourt'?8.5:4.2,7.2,1.3)
   moon.position.set(.965,3.43,-1.077);root.add(moon)
   const warm=new T.DirectionalLight(0xffdd9e,0)
   warm.position.set(2.77,2.575,4.7);root.add(warm)
   lamps.push(moon,warm)
 }
 if(dynamic)tick(0)
 function daylight(at){
   if(id!=='springRain')return false
   const day=at===3
   lamps[0].intensity=day?.82:3.43
   lamps[1].intensity=day?2.18:0
   return day
 }
 return {tick,dynamic,daylight}
}


// Orthographic mirror. Intersect the upward reflected ray at the actual
// water level with the six cloud volumes. No extra WebGL context or image.
function pond(T,content,id,set,clock){
 const [p,ellipses]=set.reflection
 const target=content.getObjectByName(id+'_cue1sky')
 const coord=a=>new T.Vector3(a[0],a[2],-a[1])
 const up=coord(p),sky={value:up.clone()}
 const centers={value:ellipses.map(c=>coord(c))}
 const radii={value:ellipses.map(c=>new T.Vector3(c[3],c[5],c[4]))}
 return {
  sync(){sky.value.copy(up).applyMatrix4(target.matrix)},
  create(source){
    const shade=source.clone()
    shade.userData.separateShade=true
    shade.customProgramCacheKey=()=> 'clearWater'
    shade.transparent=true;shade.depthWrite=false;shade.side=T.FrontSide
    shade.onBeforeCompile=shader=>{
      Object.assign(shader.uniforms,{clock,sky,centers,radii})
      shader.vertexShader='varying vec3 mirrorPos;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nmirrorPos=(modelMatrix*vec4(position,1.)).xyz;')
      shader.fragmentShader=`
       varying vec3 mirrorPos;
       uniform vec3 sky;
       uniform vec3 centers[6],radii[6];
       uniform float clock;
      `+shader.fragmentShader
      shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
       vec3 toward=normalize(vec3(viewMatrix[0][2],viewMatrix[1][2],viewMatrix[2][2]));
       float phase=mirrorPos.x*12.+sin(4.*mirrorPos.z+clock)+.6*cos(6.*mirrorPos.x);
       float ripple=sin(mirrorPos.z*43.+clock*2.+sin(phase)*1.3);
       vec3 dir=vec3(-toward.x,toward.y,-toward.z);
       dir.z+=.015*ripple;dir.x+=.007*sin(phase*1.785-clock);
       float cover=0.;
       for(int j=0;j<6;j++){
         vec3 ray=dir/radii[j];
         vec3 pc=(sky+centers[j]-mirrorPos)/radii[j];
         float d=max(dot(ray,pc)/dot(ray,ray),0.);
         float hit=length(pc-d*ray);
         cover=max(cover,1.-smoothstep(.79,1.021,hit));
       }
       float caustic=smoothstep(.925,1.,sin(phase+2.4*cos(mirrorPos.z*8.+.7*clock)+clock));
       float rim=1.-abs(dir.y);
       vec3 fresh=mix(vec3(.017,.375,.412),vec3(.217,.76,.823),.57+.21*mirrorPos.x-.13*mirrorPos.z);
       outgoingLight=mix(fresh+caustic*vec3(.07,.115,.081),vec3(.849,.978,1.),cover*(.814+.031*ripple));
       diffuseColor.a=clamp(.386+.23*rim+.372*cover+.064*caustic,.3,.93);
       #include <opaque_fragment>
      `)
    }
    return shade
  }
 }
}

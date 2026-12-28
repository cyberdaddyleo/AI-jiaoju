/** Scalar teaching approximation. Sample the 2D aperture at sub-wavelength
 * intervals, sum cylindrical wavelets once, then animate complex phase on
 * the GPU. No frame readback, solver tick or external texture. */
export function rippleField(T,parts){
 const tau=2*Math.PI
 let cache=''
 const phase={value:0},paints=[]
 for(const i of [3,4]){
  const mesh=parts[i].pivot.children.find(n=>n.isMesh),g=mesh.geometry,a=g.getAttribute('position')
  mesh.castShadow=false;mesh.receiveShadow=false
  g.setAttribute('field',new T.BufferAttribute(new Float32Array(a.count*2),2))
  const field=g.getAttribute('field')
  const selected={value:0}
  mesh.material.dispose()
  const m=mesh.material=new T.ShaderMaterial({
   side:T.DoubleSide,uniforms:{phase,selected},
   vertexShader:`
   uniform float phase;
   attribute vec2 field;
   varying float ridge;
   varying vec3 ws;
   varying vec2 address;
   void main(){
    ridge=dot(field,vec2(cos(phase),sin(phase)));
    address=position.xz;
    vec3 p=vec3(position.x,.059*ridge,position.z);
    ws=(modelViewMatrix*vec4(p,1.)).xyz;
    gl_Position=projectionMatrix*vec4(ws,1.);
   }`,
   fragmentShader:`
   varying float ridge;
   varying vec3 ws;
   varying vec2 address;
   uniform float selected;
   void main(){
    vec3 n=normalize(cross(dFdx(ws),dFdy(ws)));
    float a=smoothstep(-1.15,1.12,ridge);
    float stroke=pow(max(0.,ridge*.854),3.);
    vec3 c=mix(vec3(.011,.102,.271),vec3(.041,.592,.678),a);
    c+=.746*stroke*vec3(.536,.879,.893);
    vec3 vv=normalize(-ws);
    vec3 lamp=normalize(vec3(-.404,.667,.626));
    c+=.584*vec3(.84,.971,1.)*pow(max(0.,dot(normalize(vv+lamp),n)),34.);
    c+=.032*selected;
    vec2 g=abs(fract(address*2.+.5)-.5)/max(fwidth(address*2.),vec2(.001));
    c+=.044*(1.-smoothstep(.06,.753,min(g.x,g.y)));
    c*=.814+.186*smoothstep(0.,.327,2.32-abs(address.y));
    gl_FragColor=vec4(c,1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
   }`
  })
  m.userData.separateShade=true
  paints.push({i,a,field,selected})
 }
 return p=>{
  const key=[p.aperture,p.lambda0].join()
  phase.value=p.motion*tau/360
  const d=p.aperture*.1,L=p.lambda0*.1,k=tau/L
  for(const {i,a,field,selected} of paints){
   selected.value=+(i===p.part)
   if(key===cache)continue
   const n=Math.max(12,Math.ceil(5*d/L))
   for(let j=0;j<a.count;j++){
    const x=a.getX(j)+.506,y=-a.getZ(j)
    if(i===3){
     field.setXY(j,Math.cos(k*x),Math.sin(k*x));continue
    }
    let u=0,v=0
    for(let s=0;s<n;s++){
     const h=y-d*((s+.5)/n-.5),dist=Math.sqrt(x*x+h*h+(L*.063)**2)
     const w=.5*(1+x/dist)/Math.sqrt(dist*L),phi=k*dist-tau*.125
     u+=w*Math.cos(phi);v+=w*Math.sin(phi)
    }
    const factor=d/n*Math.max(1,Math.min(5,1.3*L/d)**.944)
    const norm=Math.min(factor,1.16/Math.max(Math.hypot(u,v),.000001))
    field.setXY(j,u*norm,v*norm)
   }
   field.needsUpdate=true
  }
  cache=key
 }
}


// Unit-space laboratory glass. A flared mouth and a small pouring spout share
// the same azimuth on the outer wall and the rolled rim.
const {cos,sin,PI,exp}=Math
function spout(a){
 const d=Math.atan2(sin(a-2.92),cos(a-2.92))
 return exp(-d*d/.0197)
}
export function vessel(T){
 const p=[],idx=[],N=132
 const rows=[[-.499,.958],[-.492,.989],[-.468,1],[-.16,1],[.12,1],[.299,1],[.377,1],[.432,1],[.484,1.003],[.5,1.012]]
 for(let j=0;j<rows.length;j++){
  const [y,r]=rows[j]
  for(let i=0;i<N;i++){
   const a=2*PI*i/N,q=spout(a)*Math.max(0,(y-.326)/.174)**2
   const f=r+.158*q
   p.push(f*cos(a),y+.008*q,f*sin(a))
   if(!j)continue
   const k=j*N+i,b=j*N+(i+1)%N
   idx.push(k-N,k,b,b,b-N,k-N)
  }
 }
 const geo=new T.BufferGeometry();geo.setIndex(idx)
 geo.setAttribute('position',new T.Float32BufferAttribute(p,3))
 geo.computeVertexNormals()
 return geo
}
export function rolledLip(T){
 const geo=new T.TorusGeometry(1.012,.024,12,148),p=geo.attributes.position
 for(let i=0;i<p.count;i++){
  const x=p.getX(i),y=p.getY(i),q=spout(Math.atan2(y,x))
  p.setXYZ(i,x*(1+.156*q),y*(1+.156*q),p.getZ(i)-.018*q)
 }
 geo.computeVertexNormals()
 return geo
}
export function supportFace(T){
 // Shallow curved corners with an independent depth, sized for a lab panel.
 const shape=new T.Shape(),a=.5,r=.034
 shape.moveTo(-a+r,-a);shape.lineTo(a-r,-a);shape.quadraticCurveTo(a,-a,a,-a+r)
 shape.lineTo(a,a-r);shape.quadraticCurveTo(a,a,a-r,a);shape.lineTo(-a+r,a)
 shape.quadraticCurveTo(-a,a,-a,a-r);shape.lineTo(-a,-a+r);shape.quadraticCurveTo(-a,-a,-a+r,-a)
 return new T.ExtrudeGeometry(shape,{depth:1,steps:1,bevelEnabled:false,curveSegments:7}).translate(0,0,-.5)
}

// Both sides receive different elongated studio reflections. Deliberately
// non-refracting: the liquid level and submerged indicator have to agree.
export function optics(mat,kind){
 if(mat.userData.lens===kind)return
 if(!mat.userData.studio)mat.userData.studio=[mat.onBeforeCompile,mat.customProgramCacheKey]
 const [shine,key]=mat.userData.studio
 mat.userData.lens=kind
 mat.needsUpdate=true
 if(!kind){mat.onBeforeCompile=shine;mat.customProgramCacheKey=key;return}
 mat.customProgramCacheKey=()=>key.call(mat)+'-pyrex-'+kind
 mat.onBeforeCompile=(shader,r)=>{
  shine.call(mat,shader,r)
  shader.vertexShader='varying vec3 tubePoint;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ntubePoint=position;')
  shader.fragmentShader='varying vec3 tubePoint;\n'+shader.fragmentShader.replace('#include <opaque_fragment>',`
    float angle=abs(dot(normalize(vViewPosition),normal));
    float F=1.0-angle;
    float top=clamp(tubePoint.y+0.5,0.0,1.0);
    float edge=pow(F,2.27);
    float X=normal.x;
    float narrow=1.-smoothstep(.005,.018,abs(X+.584));
    float wide=1.-smoothstep(.034,.071,abs(X+.715));
    float light=1.-smoothstep(.009,.024,abs(X-.846));
    float stripLight=min(1.,wide*.64+narrow*.64+light*.77);
    float scatter=smoothstep(.1,.57,top);
    ${kind===1?`
    vec3 glaze=mix(vec3(.085,.25,.414),vec3(.441,.777,.878),F);
    outgoingLight=mix(glaze,vec3(.933,.991,1.),max(stripLight,scatter*.32));
    diffuseColor.a=clamp(.018+edge*.61+stripLight*(.21+scatter*.36),.01,.896);
    if(!gl_FrontFacing)diffuseColor.a*=.54;
    `:`
    vec3 solution=diffuse;
    outgoingLight=mix(outgoingLight,solution,.35)*(.86+.24*scatter-.42*edge);
    outgoingLight+=vec3(.089,.468,.626)*(.5+.28*scatter)*pow(1.-top,14.);
    outgoingLight+=vec3(.814,.914,.977)*(.236*stripLight+.159*pow(top,11.));
    diffuseColor.a=min(.963,opacity*(1.303-.23*top-.13*scatter+.113*edge));
    `}
    #include <opaque_fragment>`)
 }
}
export function tear(T){
 const pts=[[.001,-.975],[.38,-.895],[.55,-.653],[.58,-.416],[.498,-.161],[.297,.173],[.108,.677],[.01,.985]]
 return new T.LatheGeometry(pts.map(a=>new T.Vector2(...a)),24)
}
// A graduated reservoir, three-piece stoppered neck. Partial volume integrates
// the actual radius, so its height is not linearly distorted at the shoulder.
const shape=[[0,.816],[.017,.951],[.057,.993],[.108,1],[.283,.949],[.404,.81],[.52,.571],[.609,.322],[.689,.21],[.742,.18],[.996,.18],[1,.201]]
export function flask(T){
 return new T.LatheGeometry(shape.map(([h,r])=>new T.Vector2(r,h-.5)),86)
}
export function fillBottle(T,geometry,level){
 if(!geometry){
  geometry=flask(T)
  const N=shape.length,idx=[...geometry.index.array]
  const p=geometry.attributes.position,ring=N-1
  for(let j=1;j<85;j++)idx.push(ring,j*N+ring,(j+1)*N+ring,0,(j+1)*N,j*N)
  geometry.setIndex(idx)
 }
 const slices=shape.slice(1).map(([h,r],j)=>[h,r,...shape[j]])
 function volume([h,r,y,d],q=1){
  const t=d+(r-d)*q
  return (h-y)*q*(d*d+d*t+t*t)/3
 }
 // The reference mark is at 88% of the bottle height. Integrate only
 // to the reference line, preserving the unused space at the stopper.
 const max=slices.reduce((a,s)=>a+volume(s,Math.max(0,Math.min(1,(.88-s[2])/(s[0]-s[2])))),0)
 let v=level*max,Y=0,R=.816
 for(const s of slices){
  const full=volume(s)
  if(v<full){
   let a=0,b=1
   for(let k=0;k<18;k++){const q=(a+b)/2;if(volume(s,q)<v)a=q;else b=q}
   Y=s[2]+(s[0]-s[2])*a;R=s[3]+(s[1]-s[3])*a;break
  }
  v-=full;Y=s[0];R=s[1]
 }
 const p=geometry.attributes.position
 for(let i=0;i<p.count;i++){
  const j=i%shape.length
  const [y,r]=shape[j],t=Math.floor(i/shape.length)*2*PI/86
  const f=(y<=Y?r:R)*.963
  p.setXYZ(i,sin(t)*f,Math.min(y,Y)-.5,cos(t)*f)
 }
 p.needsUpdate=true;geometry.computeVertexNormals();geometry.computeBoundingBox();geometry.computeBoundingSphere()
 return {geometry,Y,R}
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {globeSurface} from '../src/globe.js'
// The atlas uses the real Natural Earth texture already distributed with the
// classroom. The graticule and dots use the same meridian as the main globe.
export const ll=(lon,lat,R=1.598)=>[R*sin(lon*degree)*cos(lat*degree),R*sin(lat*degree),R*cos(lon*degree)*cos(lat*degree)]
export async function sphere(d){
 const {c,T,rig,ball,hoop,rod,vec,tube}=d
 const body=await c.load('earth.glb')
 const world=body.getObjectByName('World'),texture=world.material.map
 world.material.dispose()
 const globe=(g,lon,lat,r=1.8,x=0,y=0,z=0,sunlight=null,grid=false)=>{
   const a=body.clone()
   g.add(a)
   const material=globeSurface(T,texture,vec(...(sunlight||[0,0,1])).normalize(),sunlight?'globe':'gravity')
   material.uniforms.grid.value=Number(grid)
   material.atlas=texture
   a.getObjectByName('World').material=material
   a.position.set(x,y,z)
   a.scale.multiplyScalar(r/1.55)
   a.rotation.set(lat*degree,-lon*degree,0,'XYZ')
   return a
 }
 const mark=(a,lon,lat,color=orange,r=.058)=>{
   const p=ll(lon,lat,1.585)
   ball(r*1.426,white,...p,a)
   return ball(r,color,...ll(lon,lat,1.585+.896*r),a,{emissive:color,emissiveIntensity:.453})
 }
 const latCircle=(a,y,color=amber,r=.014)=>{
   const l=hoop(cos(y*degree)*1.576,r,color,0,1.576*sin(y*degree),0,false,a,{emissive:color,emissiveIntensity:.413})
   return l
 }
 const meridian=(a,lon,col=amber,r=.014)=>{
   const o=tube(range(61,i=>ll(lon,3*i-90,1.577)),r,col,a,{emissive:col,emissiveIntensity:.481},91)
   return o
 }
 return {globe,mark,latCircle,meridian}
}
export function halfMoon(d,g,x,y,z,r,angle=0){
 const {T,mesh}=d
 const moon=mesh(new T.SphereGeometry(r,57,32),alloy,x,y,z,g)
 moon.material.dispose()
 moon.material=new T.ShaderMaterial({
  uniforms:{sunward:{value:d.vec(sin(angle),0,cos(angle))}},
  vertexShader:'varying vec3 n; varying vec3 v; void main(){n=normal; v=normalMatrix*normal; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 n; varying vec3 v; uniform vec3 sunward;
  float hash(vec2 uv){
   vec3 a=fract(uv.xyx*vec3(.10649,.1037,.103));
   a+=dot(a,a.yzx+33.33);
   return fract((a.x+a.y)*a.z);
  }
  float fb(vec2 uv){
    vec2 i=floor(uv); vec2 f=fract(uv);f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1.,0.)),f.x),mix(hash(i+vec2(0.,1.)),hash(i+1.),f.x),f.y);
  }
  float impact(vec2 uv){
    vec2 i=floor(uv);vec2 center=vec2(hash(i+3.),hash(i+4.))*.391+.304;
    float d=length(fract(uv)-center)/(hash(i+.1)*.196+.051);
    return .13*exp(-45.*(d-1.)*(d-1.))-.102*(1.-smoothstep(.79,1.,d));
  }
  void main(){
    vec3 p=normalize(n);
    float l=dot(p,sunward);
    vec2 p2=vec2(p.x+.21*p.z,p.y+.144*p.z);
    float c=fb(p2*3.75)+fb(p2*12.)*.45+fb(p2*27.)*.27+fb(p2*79.)*.157;
    float t=.114*(fb(p2*217.)-.5)+impact(p2*4.)+.775*impact(p2*11.)+.44*impact(p2*34.);
    vec3 stone=mix(vec3(.259,.293,.323),vec3(.87,.85,.791),smoothstep(.611,1.267,c))+t;
    vec3 col=mix(vec3(.027,.062,.121),stone*(.67+.28*l),smoothstep(-.01,.027,l))+.124*pow(1.-max(0.,normalize(v).z),3.);
    gl_FragColor=vec4(col,1.);
    #include <colorspace_fragment>
  }`})
 return moon
}

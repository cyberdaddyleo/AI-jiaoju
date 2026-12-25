import {coastField,hydrometer,synoptic} from './stations.js'
import {track} from './district.js'
// Shore and river sections. Strata continue around the cut edges; trees,
// houses, reeds and sails are vertex-coloured batches, never individual meshes.
import {batch,noise,seed,tone} from './landscape.js'
import {cloud,trail,storm,control} from './catchment.js'
const {PI,cos,sin,max,min,abs,exp}=Math
const clamp=(x,a=0,b=1)=>min(b,max(a,x))
const range=(n,fn)=>Array.from({length:n},(_,i)=>fn(i))
const mix=(a,b,t)=>a+(b-a)*t
const blend=(a,b,t)=>a.map((x,i)=>mix(x,b[i],t))
function tile(T,root,w,h,d,x,y,z,col,opt={}){
 const o=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshStandardMaterial({color:col,...opt}))
 root.add(o);o.position.set(x,y,z);return o
}
function pin(c,title,at,tone,select){
 const o=c.label(title,at,{color:tone});if(select)c.on(o,select)
 return o
}
function updatePin(o,title){if(o.element.textContent!==title)o.element.textContent=title}
function grove(b,r,x,y,z,h){
 const umbra=[76,116,53],bark=[112,72,47],a=r()*6
 const green=blend([23,87,61],[115,166,53],r()*.88)
 b.face(range(7,i=>[x+.29*h*cos(2*PI*i/7)+.053*h,y+.005,z+.215*h*sin(2*PI*i/7)]),umbra)
 b.cone(x,y-.014,z,h*.053,h*.57,6,bark,h*.045,a)
 for(let i=0;i<3;i++)b.cone(x,y+h*(.19+i*.188),z,h*(.259-.045*i),h*.443,8,tone(green,1+.125*i),0,a+i)
}
function house(b,x,y,z,w,roof=[186,57,31]){
 const h=w*.666,d=w*1.133,wall=[245,233,201]
 b.block(x,y-.026,z,w,h+.025,d,wall)
 b.block(x+w*.176,y,z+d*.501,w*.205,h*.817,.004,[66,60,48])
 b.block(x-w*.202,y+h*.32,z+d*.501,w*.221,h*.391,.004,[74,126,149])
 const point=(i,f)=>[x+w*i,y+h*(i===0?1.587:.99),z+d*f]
 for(const a of [-1,1]){
  b.face([point(-.5,a*.5),point(.5,a*.5),point(0,a*.5)],wall)
  b.strip(point(.566*a,.552),point(0,.552),point(0,-.552),point(.566*a,-.552),tone(roof,a>0?.82:1.1))
 }
 b.block(x-.218*w,y+h,z,w*.105,h*.55,w*.12,[162,94,67])
}
function layers(b,a,z,u,w,y,h,cols){
 // Polyline from A to B in plan. Each interface has its own folded profile.
 const height=(t,j)=>{
  const x=mix(a,u,t),v=mix(z,w,t),edge=y+(h-y)*j/cols.length
  return [x,edge+(j>0&&j<cols.length?.028*sin(x*4.6+v*6+j*.56)+noise(x*9+7*j,v*9)*.016:0),v]
 }
 const n=Math.ceil(Math.hypot(a-u,w-z)*13)
 for(let i=0;i<n;i++)for(let j=0;j<cols.length;j++){
  const p=i/n,q=(i+1)/n
  const c=tone(cols[j],1+.062*noise(2.1*i,j+z))
  b.strip(height(p,j),height(q,j),height(q,j+1),height(p,j+1),[tone(c,.922),tone(c,.9),c,c])
 }
}
function cut(c,x0,x1,D,y=-.455,h=.104){
 const b=batch(c)
 const courses=[[89,68,63],[168,111,79],[222,174,111],[149,94,64],[235,197,144],[173,124,92],[125,108,68]]
 for(const s of [-1,1]){
  layers(b,x0,s*D,x1,s*D,y,h,courses)
  const x=s<0?x0:x1
  layers(b,x,-D,x,D,y,h,courses)
 }
 b.block((x0+x1)*.5,y-.045,0,x1-x0,.047,D*2,[79,77,71])
 return b.mesh()
}
function boat(b,x,z,r){
 const y=.128,h=r*.917
 for(const t of [-1,1]){
  const p=d=>[x+d*r*.475,y+.19*r,z+.124*t*r]
  b.strip(p(-1),p(1),[x+.354*r,y,z+.05*t*r],[x-.36*r,y,z+.05*t*r],[163,80,33])
  b.strip(p(-1),p(1),[x+.47*r,y+.225*r,z+.123*t*r],[x-.47*r,y+.225*r,z+.123*t*r],[255,234,185])
  b.face([[x+.017*r*t,y+h*(t>0?1.4:1.203),z],[x+.029*r*t,y+.29*h,z],[x+.427*r*t,y+.327*h,z+.053*r]],t<0?[246,242,225]:[239,111,40])
 }
 b.block(x,y+.187*r,z,.021*r,1.142*r,.021*r,[120,68,47])
}
function lighthouse(b,x,y,z){
 const red=[207,51,25],milk=[251,240,224],blue=[44,70,96]
 for(let i=0;i<4;i++)b.cone(x,y+i*.127,z,.119-i*.01,.13,16,i%2?milk:red,.11-i*.01)
 b.cone(x,y+.511,z,.119,.038,18,blue,.117)
 b.cone(x,y+.552,z,.073,.119,16,[255,211,102],.073)
 for(let i=0;i<6;i++)b.block(x+.071*cos(i*PI/3),y+.54,z+.071*sin(i*PI/3),.011,.14,.011,blue)
 b.cone(x,y+.674,z,.108,.089,16,red)
 b.cone(x,y+.76,z,.012,.061,8,blue,.01)
}
function margin(z){return -.26+.25*sin(z*2.55)+.082*sin(z*4+.44)+.035*cos(z*12)}
function strand(c){
 const X=2.74,D=1.504,Y=.113,r=seed(3279),ocean=batch(c),land=batch(c),foam=batch(c)
 const base=cut(c,-X,X,D,-.47,-.018)
 for(let t=0;t<111;t++){
  const a=t/111*2*D-D,b=(t+1)/111*2*D-D
  const sea=(s,z)=>[mix(-X,margin(z),s),Y+.003*noise(s*36,z*13)*sin(PI*s),z]
  const pigment=(s,z)=>tone(blend([18,107,178],[31,203,204],s),1+.114*noise(22*s,z*32))
  for(let i=0;i<42;i++){
   const u=i/42,v=(i+1)/42
   ocean.strip(sea(u,a),sea(v,a),sea(v,b),sea(u,b),[pigment(u,a),pigment(v,a),pigment(v,b),pigment(u,b)])
  }
  const ground=(s,z)=>[mix(margin(z),X,s),s===0?Y:.207,z]
  const s=(z)=>.103+.035*sin(z*4.257)
  const shade=1+.035*r()
  land.strip(ground(0,a),ground(s(a),a),ground(s(b),b),ground(0,b),[[222,195,114],[255,230,148],[255,230,148],[222,195,114]])
  for(let i=0;i<29;i++){
   const p=i/29,q=(i+1)/29
   const region=(f,z)=>ground(mix(s(z),1,f),z)
   const col=blend([157,192,67],[97,151,44],.43+.911*noise(p*6,a*7))
   land.strip(region(p,a),region(q,a),region(q,b),region(p,b),tone(col,shade))
  }
  for(let i=0;i<3;i++){
   const crest=z=>[margin(z)-i*.097+.032*sin(i*3.29+z*17),Y+.006,z]
   if(i>0&&sin(i+5.4*a)+r()*.31<-.213)continue
   const outer=z=>{const p=crest(z);p[0]-=(.015+.027*r())/(1+.6*i);return p}
   foam.strip(crest(a),crest(b),outer(b),outer(a),[229,251,238])
  }
 }
 for(let i=0;i<158;i++){
   const z=(r()-.5)*D*1.938,x=-X+.071+r()*(margin(z)+X-.339)
   const d=r()*.096+.015,h=r()*.009+.003
   foam.strip([x,Y+.008,z],[x+d,Y+.008,z+h],[x+d*.11,Y+.008,z+h],[x-h,Y+.008,z],[155,229,247])
 }
 for(const s of [-1,1]){
  const z=s*D,x=margin(z),u=mix(x,X,.103+.035*sin(z*4.257))
  ocean.strip([-X,-.018,z],[x,-.018,z],[x,Y,z],[-X,Y,z],[[16,88,146],[25,143,162],[58,189,200],[28,129,194]])
  land.face([[x,-.018,z],[X,-.018,z],[X,.207,z],[u,.207,z],[x,Y,z]],[179,142,84])
  land.strip([u,.145,z],[X,.145,z],[X,.207,z],[u,.207,z],[111,155,58])
 }
 ocean.strip([-X,-.018,-D],[-X,-.018,D],[-X,Y,D],[-X,Y,-D],[21,114,181])
 land.strip([X,-.018,-D],[X,-.018,D],[X,.207,D],[X,.207,-D],[157,121,65])
 for(let i=0;i<129;i++){
  const x=.152+2.46*r(),z=(r()-.5)*2.804
  if(x<margin(z)+.453||(z>.43&&z<1.224&&x<2.21)||abs(z)<.393||(x<.596&&z<-.249))continue
  grove(land,r,x,.207,z,.173+.329*r())
 }
 for(let j=0;j<8;j++)house(land,.889+.368*(j%4),.207,.543+.399*Math.floor(j/4),.175+.056*r(),j%3?[199,74,38]:[68,114,151])
 lighthouse(land,.306,.207,-.795)
 for(let j=-1;j<=1;j+=2)boat(ocean,j===-1?-1.169:-2.15,.88*j,j===-1?.307:.243)
 return {land:land.mesh(),ocean:ocean.mesh(),base,foam:foam.mesh({transparent:true,opacity:.855,depthWrite:false})}
}

async function breeze(c){
 const shore=await coastField(c)
 const {T}=c
 const {land,ocean,base,foam}=strand(c)
 const warm=trail(c,[[1.476,.727,.03],[1.672,.978,.03],[1.632,1.85,.03],[1.238,2.166,.03],[.25,2.216,.03],[-.698,2.187,.03],[-1.412,2.104,.03]],0xe65e21,.024,4)
 const cool=trail(c,[[-1.428,2.088,.03],[-1.701,1.75,.03],[-1.703,.994,.03],[-1.328,.701,.03],[-.467,.655,.03],[.509,.654,.03],[1.426,.692,.03]],0x1279cf,.024,4)
 const flip=p=>c.apply(p.land>=p.sea?(p.sea<=12?{sea:16,land:12}:{land:max(12,p.sea-4)}):{land:p.sea+4})
 const r=seed(132)
 const gust=cloud(c,r);gust.scale.set(1.22,1.006,1)
 const water=pin(c,'海面',[-1.409,.194,1.02],'#0b64ac',()=>c.next('sea',2))
 const soil=pin(c,'陆地',[1.6,.325,1.023],'#347238',()=>c.next('land',2))
 const levels=range(2,j=>range(2,i=>pin(c,'',[(i*2-1)*1.037,j?1.808:1.044,.075],'#184c75',flip)))
 c.on([ocean,foam],()=>c.next('sea',2))
 c.on(land,()=>c.next('land',2))
 c.on(base,(p,pt)=>c.next(pt?.x<0?'sea':'land',2))
 c.on([gust,warm.node,cool.node],flip)
 return {view:[.162,.394,1],extent:[[-2.12,2.78,-.412],[2.12,2.78,-.412]],fit:1.013,
  hint:'拖两侧温度计改变温差，点气流调换方向，点温标旁的海陆升温',
  actions:[{name:'海陆同温',run:shore.equal},{name:'海风',run:()=>c.apply({sea:22,land:30})},{name:'陆风',run:()=>c.apply({sea:24,land:18})}],
  update(p,t,show){
   shore.update(p,t)
   const d=Math.sign(p.land-p.sea)
   updatePin(water,'海面 '+p.sea+' ℃');updatePin(soil,'陆地 '+p.land+' ℃')
   levels.forEach((row,j)=>row.forEach((tag,i)=>{
     tag.visible=!!d&&show
     const high=d*(1-2*i)*(1-2*j)>0
     updatePin(tag,high?'高压':'低压')
     tag.element.style.color=high?'#075da9':'#b54a1b'
   }))
   for(const route of [warm,cool]){
    route.node.visible=!!d
    route.node.scale.x=d||1
    route.flow(t,.525+abs(p.land-p.sea)*.041)
   }
   gust.visible=!!d;gust.position.set((1.386+.139*sin(t*.614))*d,2.395,-.437)
   foam.position.x=.016*sin(4.1*t)
  }}
}

export {breeze}

// Each metre of depth adds two metres to each bank. Measured quantities use
// the real trapezoid dimensions; the vertical scale is expanded for projection.
function sectionBank(c,sign){
 const {T,root}=c,g=new T.Group();root.add(g)
 const b=batch({T,root:g}),r=seed(86+sign*26)
 const X=2.022,D=1.566,H=.936,U=.696,s=sign
 const embankment=[[114,81,53],[191,141,82],[217,184,119],[171,123,81],[214,175,101],[104,133,57]]
 for(const z of [-D,D]){
  layers(b,s*U,z,s*X,z,0,H,embankment)
  for(let j=0;j<6;j++){
   const a=j/6,v=(j+1)/6
   b.strip([s*U*a,H*a,z],[s*U,H*a,z],[s*U,H*v,z],[s*U*v,H*v,z],embankment[j])
  }
 }
 layers(b,s*X,-D,s*X,D,0,H,embankment)
 for(let i=0;i<61;i++){
  const z0=(i/61*2-1)*D,z1=((i+1)/61*2-1)*D
  for(let k=0;k<13;k++){
   const a=k/13,v=(k+1)/13,delta=noise(4*z0,k*.62)
   const at=(x,z)=>[s*U*x,H*x,z]
   const col=tone(blend([155,116,78],[213,176,112],a),1+.205*delta)
   b.strip(at(a,z0),at(v,z0),at(v,z1),at(a,z1),col)
   const top=(f,z)=>[s*mix(U,X,f),H,z]
   b.strip(top(a,z0),top(v,z0),top(v,z1),top(a,z1),tone([153,183,65],1+.108*delta))
  }
 }
 for(let i=0;i<64;i++){
  const x=s*(.829+1.084*r()),z=2.811*r()-1.421
  if((sign>0&&x<1.67&&z<.95&&z>-.327)||z>1.133)continue
  grove(b,r,x,H,z,.156+.301*r())
 }
 if(s>0){
  house(b,1.187,H,.316,.35,[201,53,32])
  b.block(1.188,H,.834,.705,.013,.122,[212,192,149])
  for(let j=0;j<5;j++)b.block(.948+j*.102,H+.012,.834,.027,.075,.027,[255,234,199])
 }
 for(let i=0;i<35;i++){
  const x=s*(.748+r()*.15),z=-1.5+r()*3
  b.cone(x,H,z,r()*.036+.014,.064+r()*.102,6,[84,136,38])
 }
 return {group:g,bank:b.mesh()}
}
export async function channel(c){
 const {root,T}=c,D=1.566,move=control(c)
 const banks=[sectionBank(c,-1),sectionBank(c,1)]
 const station=await hydrometer(c,banks,D)
 const bed=cut(c,-1,1,D,-.522,-.004)
 const bedTop=tile(T,root,2,.018,2*D,0,-.009,0,0xac8b5b)
 const water=tile(T,root,1,1,D*2+.001,0,0,0,0x219ec7,{transparent:true,opacity:.69,depthWrite:false,side:T.DoubleSide,roughness:.22})
 const skin=new T.Mesh(new T.PlaneGeometry(1,2*D).rotateX(-PI/2),new T.ShaderMaterial({
  uniforms:{elapsed:{value:0}},
  vertexShader:'varying vec2 plane;void main(){plane=position.xz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `
  varying vec2 plane;uniform float elapsed;
  float hash(vec2 a){vec3 q=fract(a.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
  float ripple(vec2 p){
   vec2 a=floor(p),b=fract(p);b=b*b*(3.-2.*b);
   return mix(mix(hash(a),hash(a+vec2(1.,0.)),b.x),mix(hash(a+vec2(0.,1.)),hash(a+1.),b.x),b.y);
  }
  void main(){
   vec2 p=vec2(plane.x,plane.y-elapsed);
   float a=ripple(p*vec2(18.,6.));
   float shine=ripple(p*vec2(9.,52.)+vec2(a*1.6,a*6.2));
   float edge=smoothstep(.30,.538,abs(p.x)+.011*a);
   vec3 water=mix(vec3(.008,.314,.528),vec3(.038,.63,.612),edge+.213*a);
   float streak=smoothstep(.7,.968,shine);
   float rim=1.-smoothstep(.004,.022,.5-abs(p.x));
   water=mix(water,vec3(.8,.967,.916),rim*.64+streak*.27);
   gl_FragColor=vec4(water,1.);
   #include <colorspace_fragment>
  }
 `
 }))
 root.add(skin)
 const pos=water.geometry.attributes.position,orig=pos.array.slice()
 const flow=range(3,()=>trail(c,[[0,0,-1.511],[0,0,1.49]],0xf1ffff,.005,3))
 // A shallow camera compresses a round cone into a dot. These planar
 // chevrons lie on the stream, with their tips aligned to the velocity.
 const chevron=new T.BufferGeometry()
 chevron.setAttribute('position',new T.Float32BufferAttribute([-.066,-.079,0, 0,.137,0, .066,-.079,0, 0,-.001,0],3))
 chevron.setIndex([0,1,3,1,2,3])
 const white=new T.MeshBasicMaterial({color:0xf8ffff,side:T.DoubleSide})
 for(const route of flow){
   route.heads.geometry.dispose();route.heads.material.dispose()
   route.heads.geometry=chevron;route.heads.material=white
   route.path.material.opacity=.65
 }
 const r=seed(184),flashes=batch(c)
 for(let i=0;i<149;i++){
  const x=r()-.5,z=r()*2.93-1.466
  const w=.006*r()+.0025,h=.013+r()*.088
  flashes.face([[x,.016,z],[x+w,.016,z+h*.32],[x+w*.45,.016,z+h]],[170,240,243])
 }
 const glints=flashes.mesh({transparent:true,opacity:.725,depthWrite:false})
 const dimension=(color,cy=false)=>{
  const g=new T.Group();root.add(g)
  const shaft=tile(T,g,1,.015,.017,0,0,0,color)
  const ticks=[-1,1].map(f=>tile(T,g,.019,.101,.021,f*.5,0,0,color))
  if(cy)g.rotation.z=Math.PI/2
  return {g,place(x,y,z,length,s){
   g.visible=s;g.position.set(x,y,z)
   shaft.scale.x=length;ticks[0].position.x=-length/2;ticks[1].position.x=length/2
  }}
 }
 const surface=dimension(0x145ebb),bottom=dimension(0xeec067),side=dimension(0xcf6113,true)
 const deeper=()=>c.next('depth',.5),wider=()=>c.next('bottom',2),faster=()=>c.next('v',.25)
 const floorTag=pin(c,'',[0,-.328,D+.03],'#724120',wider)
 const surfaceTag=pin(c,'',[0,0,-D-.01],'#155cac',deeper)
 const heightTag=pin(c,'',[0,0,D+.026],'#ac4509',deeper)
 const speedTag=pin(c,'',[0,0,0],'#0a696e',faster)
 c.on([bed,bedTop,bottom.g],wider)
 c.on([water,glints,skin,side.g,surface.g],deeper)
 c.on(flow.map(a=>a.node),faster)
 c.on(banks.map(o=>o.bank),(_p,q)=>q?c.apply({depth:q.y/.156}):false)
 let speed=1,depth=0,elapsed=0
 for(const o of [water,glints,skin]){
   o.userData.cursor='ns-resize'
   o.userData.drag=(ray,hit)=>{
    const plane=new T.Plane(new T.Vector3(0,0,1),-hit.point.z)
    const start=depth,orig=hit.point.y,temp=new T.Vector3()
    return ray=>{if(ray.intersectPlane(plane,temp))c.apply({depth:start+(temp.y-orig)/.156})}
   }
 }
 return {...move,extent:[[-2.746,-.834,D+.294],[2.746,1.538,-D]],view:[.169,.571,1],fit:1.012,
  hint:'上下拖浮标或水面调水深，点河底调宽度，点箭头调流速',
  actions:[...move.actions,{name:'改变河宽',run:wider},{name:'改变流速',run:faster}],
  update(p,t,s){
   const w=.058*p.bottom,h=.156*p.depth,width=.058*(p.bottom+4*p.depth)
   depth=p.depth;speed=p.v
   station(p,s,w,h)
   bed.scale.x=(w/2+2.022);bedTop.scale.x=w*.5
   banks.forEach(({group},i)=>group.position.x=(i-.5)*w)
   water.position.y=h*.5;water.scale.y=h
   for(let j=0;j<pos.count;j++)pos.setX(j,orig[j*3]*mix(w,width,orig[j*3+1]+.5))
   pos.needsUpdate=true;water.geometry.computeVertexNormals();water.geometry.computeBoundingSphere();water.geometry.computeBoundingBox()
   skin.position.y=h+.002;skin.scale.x=width
   glints.position.y=h;glints.scale.x=width
   flow.forEach(({node},i)=>node.position.set((i-1)*width*.296,h+.048,0))
   surface.place(0,h+.023,D+.016,width,s)
   bottom.place(0,-.076,D+.01,w,s)
   side.place(width/2+.057,h*.5,D+.025,h,s)
   floorTag.visible=surfaceTag.visible=heightTag.visible=s
   surfaceTag.position.set(0,h+.156,-D-.011)
   heightTag.position.set(width/2+.399,h*.5,D+.12)
   speedTag.position.set(0,h+.109,.321)
   updatePin(floorTag,'河底宽 '+p.bottom+' m')
   updatePin(surfaceTag,'水面宽 '+(p.bottom+4*p.depth)+' m')
   updatePin(heightTag,'水深 '+p.depth+' m')
   updatePin(speedTag,speed+' m/s')
  },
  tick(_,dt){
   if(!move.running())return
   elapsed+=dt*speed*.54;skin.material.uniforms.elapsed.value=elapsed;flow.forEach(x=>x.flow(elapsed,1))
  }}
}

function airMass(c,cold){
 const {T,root}=c,h=1.376,z=1.743
 const g=new T.BoxGeometry(1,h,z,2,12,1)
 const mat=new T.ShaderMaterial({
  transparent:true,depthWrite:false,
  uniforms:{tone:{value:new T.Color(cold?0x2b99e8:0xf99c3e)}},
  vertexShader:'varying vec3 vN; varying vec3 vP;void main(){vN=normal;vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`
 varying vec3 vN;varying vec3 vP;uniform vec3 tone;
 void main(){
  float up=smoothstep(-.69,.69,vP.y);
  float rim=smoothstep(.941,.994,abs(vP.y)*1.449);
  vec3 base=mix(tone,vec3(1.),.28*up+.12*abs(vN.y));
  gl_FragColor=vec4(base,.31+.242*(1.-up)+.115*rim-.072*abs(vN.y));
  #include <colorspace_fragment>
 }`
 })
 const o=new T.Mesh(g,mat);root.add(o)
 const pos=g.attributes.position,base=pos.array.slice()
 o.position.set(0,h*.5+.025,-.341)
 o.renderOrder=1
 function shift(x,s){
  const west=cold===(s>0)
  for(let k=0;k<pos.count;k++){
   const f=base[3*k]+.5,u=base[3*k+1]/h+.5
   const edge=x-s*(s>0?.715:1.126)*u
   pos.setX(k,west?mix(-2.93,edge,f):mix(edge,2.93,f))
  }
  pos.needsUpdate=true;g.computeVertexNormals();g.computeBoundingSphere();g.computeBoundingBox()
 }
 return {o,shift}
}
export async function weather(c){
 const instruments=await synoptic(c)
 const {T,root}=c,X=2.93,D=1.407,r=seed(438)
 const layer=cut(c,-X,X,D,-.453,-.009),field=batch(c)
 field.block(0,-.006,0,2*X,.025,2*D,[148,184,75])
 for(let x=-2.801;x<2.85;x+=.24){
  field.block(x,.02,-.067,.239,.006,2.598,tone([132,174,64],.894+.159*r()),0)
  if(Math.abs(x)<1.586)field.block(x,.026,1.285,.015,.004,.162,[222,227,196])
 }
 for(let j=0;j<124;j++){
  const x=r()*5.556-2.778,z=-1.248+r()*2.446
  if((x>-.896&&x<1.4&&z>.447)||abs(x)<1.36&&z>-.744)continue
  if(z>.34&&abs(x)<1.991)continue
  grove(field,r,x,.025,z,.107+.221*r())
 }
 for(let i=0;i<5;i++)house(field,-1.681+(i%3)*.305,.025,.462+Math.floor(i/3)*.345,.166,[177,74,32])
 const ground=field.mesh()
 const cold=airMass(c,true),warm=airMass(c,false),station=instruments.station
 const turn=()=>c.next('mode'),move=()=>c.next('x',20)
 const st=pin(c,'测站',[0,.168,1.412],'#273a53',move)
 const labels=[pin(c,'冷气团',[-1.52,.672,.63],'#125cb5',turn),pin(c,'暖气团',[1.52,.672,.63],'#b44519',turn)]
 const rainClouds=range(3,()=>cloud(c,r))
 const showers=range(3,()=>storm(c,r,{surface:()=>.055}))
 const edge=tile(T,root,.039,1,1.754,0,.704,-.341,0x2172bc,{transparent:true,opacity:.771})
 const marker=tile(T,root,.053,.03,2.373,0,.041,-.133,0x134d99)
 const crest=tile(T,root,.038,.048,1.77,0,1.402,-.341,0x2278bd)
 const uplift=[
  trail(c,[[.777,.274,.623],[.151,.368,.623],[-.18,1.014,.623],[-.588,1.54,.623]],0xd54616,.022,2),
  trail(c,[[-.773,.309,.623],[-.077,.434,.623],[.334,.908,.623],[.936,1.505,.623]],0xc15416,.022,2)
 ]
 const march=trail(c,[[-.816,.165,.669],[-.12,.165,.669]],0x1161b3,.026,2)
 const follow=[cold.o,warm.o,edge,crest,marker,...rainClouds,...uplift.map(o=>o.node),march.node]
 c.on(follow,turn)
 track(c,station,{left:-.52,right:1.04,ground:.054,read:()=>(instruments.where().x-80)/120,select:f=>c.apply({x:80+120*f})})
 c.on(station,move)
 c.on([ground,layer],(_p,q)=>q?c.apply({x:q.x/.013+120}):false)
 return {view:[.155,.33,1],fit:1.02,center:[0,.603,0],extent:[[-2.94,-.941,1.638],[2.94,2.495,-.657]],
  actions:[{name:'定位锋面过站',run:instruments.at},{name:'更换锋面',run:turn}],
  hint:'拖动测站改位置，拖前方刻度看过程，点气团切换冷暖锋',update(p,t,show){
   instruments.update(p,t)
   const x=(24*t-120)*.013,s=p.mode?-1:1,delta=s>0?-.715:1.126
   cold.shift(x,s);warm.shift(x,s)
   edge.position.x=x+delta*.5;edge.scale.y=Math.hypot(delta,1.372);edge.rotation.z=-Math.atan2(delta,1.372)
   marker.position.x=x;crest.position.x=x+delta
   const col=p.mode?0xc84718:0x1060be
   for(const m of [edge,marker,crest,march.heads,march.path])m.material.color.setHex(col)
   march.heads.material.emissive.setHex(col);march.node.position.x=x;march.flow(t,.443)
   station.position.set((p.x-120)*.013,.036,1.052)
   st.position.x=station.position.x;st.position.y=-.829;st.position.z=1.526
   updatePin(st,'测站 '+p.x+' km')
   const split=x+.41*delta
   labels[0].position.x=mix(split,-2.93*s,.513)
   labels[1].position.x=mix(split,2.93*s,.513)
   for(const [i,route] of uplift.entries()){
    route.node.visible=!!show&&i===p.mode
    route.node.position.x=x;route.flow(t,.67)
   }
   for(let i=0;i<3;i++){
    const q=rainClouds[i],o=showers[i],j=i-1
    q.visible=o.rain.visible=!!show
    if(!show)continue
    const width=p.mode?1.056:(j?.684:1.112)
    q.scale.set(width,p.mode?.74:(j?.951:1.486),1)
    // Broader stratiform rainfall ahead of the warm front. The cold
    // front has a steeper cloud column just behind the surface boundary.
    const cloudX=x-s*(p.mode?.928:.426)+j*(p.mode?.55:.28)
    const size=clamp((2.965-abs(cloudX))/.616,.49,width)
    q.scale.x=size
    q.position.set(clamp(cloudX,-2.915+.636*size,2.915-.636*size),p.mode?1.675-.052*j:1.804-.155*abs(j),-.135+j*.332)
    q.material.uniforms.storm.value=p.mode?.55:.82
    o.pour(q,t,p.mode?.353:j?.368:.884)
   }
  }}
}

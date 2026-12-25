// Terrain, catchment and rock section generated in model units. Samples for
// buildings, trees, streams and the geological slice all share the same relief.
const {abs,min,max,floor,cos,sin,sqrt,exp,pow,PI}=Math
const clamp=(x,a=0,b=1)=>min(b,max(a,x))
const mix=(x,y,w)=>x+w*(y-x)
const step=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)}
const X=3.66,Z=2.02,waterDepth=1.18
const seed=i=>()=>{i=(Math.imul(1664525,i)+1013904223)>>>0;return i/4294967296}
const prng=seed(19432),lattice=Float32Array.from({length:256*256},()=>prng()-.5)
function noise(x,y){
 const u=floor(x),v=floor(y),a=u&255,b=(u+1)&255,c=(v&255)<<8,d=((v+1)&255)<<8
 const p=step(0,1,x-u),q=step(0,1,y-v)
 return mix(mix(lattice[a+c],lattice[b+c],p),mix(lattice[a+d],lattice[b+d],p),q)
}
const gauss=(x,z=0)=>exp(-x*x-z*z)
const coast=z=>-1.5+.117*sin(3.9*z)+.072*cos(7.7*z)-.123*z
const river=x=>.257-.396*x+.202*sin(3.18*x-1.26)+.08*sin(7.69*x+1.72)
const width=x=>.044+.062*step(1.4,-1.47,x)+.043*gauss((x+1.44)/.413)+.01*sin(13.43*x)
const stream=x=>.016+.048*max(0,x+1.4)+.069*max(0,x+.089)**1.66+.34*max(0,x-.67)**1.62
const lake=(x,z)=>Math.hypot((x-2.709+.125*sin(z*3.84))/.67,(z-.764)/.573)+noise(x*4,z*4)*.19
const peak=(dx,dz,h)=>h*pow(max(0,1-Math.hypot(dx,dz)),1.06)
function elevation(x,z,alpine=false){
 const bay=x-coast(z),a=noise(x*1.8,z*1.8),b=noise(x*5,z*5),c=noise(x*9,z*9),d=noise(x*20,z*20)
 if(!alpine&&bay<0)return max(-.438+.021*a,bay*.385)
 const chirp=sin(19*x+1.26*z+a*6+2*b)
 const rumple=.17*a+.135*b+.07*c+.053*d+.034*noise(x*40,z*40)
 const ridge=.15-abs(.141*chirp)+.06-.16*abs(noise(x*13+2*d,z*7.6+1))
 const u=x+.17*a+.091*b,w=z+.16*b+.11*c
 const bed=alpine?1:step(-.06,.213,bay)
 const plain=.054+.041*(sin(1.71*x-z*1.17)+1)*.5+.048*a+.027*b+.012*c+.008*d
 let h
 if(alpine){
   const r=max(peak((u-.04)/2.68,(w+.49)/2.9,2.34),peak((u+1.34)/1.71,(w+1.13)/1.79,1.75),peak((u-1.55)/1.58,(w+1.26)/1.97,1.78))
   const f=.61*gauss(u/1.98,w/3)+.21*gauss((u+1.38)/2.25,(w+.61)/3)
   h=.009+max(0,plain*.72+max(r,f)+step(.36,1.44,r)*(.77*rumple+ridge*.85)+.4*rumple*step(.01,.91,f)-.08)
 }else{
   const m=1.279-.304*w+.106*sin(3.49*w)+.16*a
   const wall=(.73+.49*gauss((w+.73)/.748)+.13*sin(3.6*w))*exp(-abs(u-m)*2.31)
   const crags=max(peak((u-1.682)/1.45,(w+1.30)/1.59,1.882),peak((u-1.077)/1.17,(w+.554)/1.28,1.57),
    peak((u-.671)/1.12,(w+1.551)/1.162,1.27),peak((u-2.979)/1.115,(w+1.247)/1.31,1.716),
    peak((u-2.323)/.866,(w+1.67)/1.3,1.399),peak((u-1.446)/1.16,(w-.69)/1.017,1.31),peak((u-.962)/1.097,(w-1.941)/1.367,1.11))
   const plateau=.109*step(-1.4,1.61,x)+.18*step(.563,1.81,x)+.28*gauss((x-2.67)/1.74,(z+1.488)/1.383)
   h=plain+plateau+max(crags,wall)+step(.08,1.018,max(wall,crags))*(ridge*1.07+rumple*1.39)
   const channel=abs(z-river(x))/width(x)
   const cut=step(1.653,1.06,x)
   const bank=(.007+.045*clamp(channel-1))-.029*step(1.13,.49,channel)
   h=mix(h,stream(x)+bank,cut*step(2.82,.74,channel))
   h=mix(h,.248+.13*(lake(x,z)-.91),step(1.34,.78,lake(x,z)))
 }
 return bed*max(-.005,h)
}
const tint=(a,b,r)=>[mix(a[0],b[0],r),mix(a[1],b[1],r),mix(a[2],b[2],r)]
const tone=(a,r)=>a.map(x=>clamp(x*r,0,255))
const linear=v=>v<=10.314?v/3294.6:pow((v/255+.055)/1.055,2.4)
const linearTable=Float32Array.from({length:256},(_,i)=>linear(i))
function toRGB(a,offset,c){for(let j=0;j<3;j++)a[offset+j]=linearTable[clamp(c[j]+.5,0,255)|0]}
function sea(c){
 const {T,root}=c
 const geom=new T.PlaneGeometry(3.38,2*Z,1,1);geom.rotateX(-Math.PI/2)
 const mat=new T.ShaderMaterial({
 uniforms:{tide:{value:0}},transparent:false,
 vertexShader:'varying vec3 pos;void main(){pos=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(pos,1.);}',
 fragmentShader:`
 varying vec3 pos;uniform float tide;
 float rand(vec2 p){vec3 p3=fract(p.xyx*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
 float ripple(vec2 p){
  vec2 a=floor(p),b=fract(p);b=b*b*(3.-2.*b);
  return mix(mix(rand(a),rand(a+vec2(1.,0.)),b.x),mix(rand(a+vec2(0.,1.)),rand(a+1.),b.x),b.y);
 }
 void main(){
  vec2 q=pos.xz;
  float bay=-1.5+.117*sin(3.9*q.y)+.072*cos(7.7*q.y)-.123*q.y-q.x;
  if(bay<-.018)discard;
  vec2 p=q*vec2(12.,66.);
  float fleck=ripple(p+vec2(tide*.2,-tide*.6));
  float current=ripple(q*vec2(4.,9.)+tide*.06+fleck*.19);
  float depth=smoothstep(.02,2.45,bay+(current-.5)*.34);
  vec3 c=mix(vec3(.122,.746,.756),vec3(.012,.226,.551),depth);
  c=mix(c,vec3(.47,.934,.806),.66*(1.-smoothstep(0.,.28,bay)));
  float line=sin(82.*bay+current*8.+tide*1.46);
  float foam=(.59+.5*current)*max(1.-smoothstep(.0,.038,bay),smoothstep(.83,.929,line)*(1.-smoothstep(.0,.19,bay)));
  c=mix(c,vec3(.917,.99,1.),foam);
  c+=vec3(.49,.671,.774)*(.097*current+.083*fleck+.42*smoothstep(.77,.92,fleck)*smoothstep(.27,.58,current));
  gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
 }`
 })
 const sheet=new T.Mesh(geom,mat)
 sheet.position.set(-X+1.69,.003,0);root.add(sheet)
 return sheet
}
function solidTerrain(c,alpine=false){
 const {T,root}=c
 const N=248,M=142,du=2*X/N,dv=2*Z/M,row=N+1,size=(M+1)*row
 const geo=new T.BufferGeometry(),pos=new Float32Array(size*3),rgb=new Float32Array(size*3),idx=[]
 let high=0,at=0
 for(let j=0;j<=M;j++){
  const z=-Z+dv*j
  for(let i=0;i<=N;i++){
   const x=-X+du*i,y=elevation(x,z,alpine),l=j*row+i
   pos.set([x,y,z],3*l)
   if(y>high){at=l;high=y}
   if(i<N&&j<M)idx.push(l,l+row,l+1,l+1,l+row,l+row+1)
  }
 }
 // Use precisely the same triangle for the base of a tree and for the ground.
 const y=i=>pos[i*3+1]
 const surface=(x,z)=>{
  const u=clamp((x+X)/du,0,N-.0001),v=clamp((z+Z)/dv,0,M-.0001)
  let i=floor(u),j=floor(v),a=u-i,b=v-j,k=i+j*row
  return a+b<=1?y(k)*(1-a-b)+a*y(k+1)+b*y(k+row):y(k+1)*(1-b)+y(k+row)*(1-a)+y(k+row+1)*(a+b-1)
 }
 const rng=seed(2258)
 for(let i=0;i<size;i++){
  const k=i*3,x=pos[k],z=pos[k+2],h=y(i)
  const gx=(y(i%row<N?i+1:i)-y(i%row>0?i-1:i))/(2*du)
  const gz=(y(i+row<size?i+row:i)-y(i>=row?i-row:i))/(2*dv)
  const steep=sqrt(gx*gx+gz*gz),light=clamp((.642*gx+.79-.22*gz)/sqrt(1+steep*steep))
  const rough=noise(x*11,z*11),moss=clamp(.47+noise(x*2+1,z*2.4)*.8+rough*.43)
  let color=tint([102,157,80],[177,198,96],moss)
  const r=step(.36,1.13,h-.107*x+.53*rough)
  if(!alpine){
   const coastDist=x-coast(z)
   const parched=step(1.228,2.68,x)*step(-.947,.668,z)
   color=tint(color,[203,184,122],parched*.74)
   const bank=abs(z-river(x))/width(x)
   if(x<1.5&&bank<1.32)color=tint(color,[210,204,157],.77*step(1.32,.76,bank))
   if(coastDist<.27)color=tint([236,219,172],color,step(.047,.25,coastDist+.084*rough))
   if(lake(x,z)<1.23)color=tint([204,220,176],color,step(.97,1.23,lake(x,z)))
  }
  color=tint(color,[66,127,83],clamp(r*.89))
  const crag=clamp(step(.78,1.91,steep+.31*rough)*step(.31,.82,h)+step(.713,1.36,h+.28*rough)*.79)
  color=tint(color,tint([106,102,110],[179,138,105],.53+.7*rough),crag)
  const cap=step(.625,.694,h/high+.058*rough-.037*(steep-1.27)+.026*sin(x*41+z*5))
  color=tint(color,[236,244,251],cap)
  // Height-field self shadow from the left, plus short range contact shading.
  let occlusion=0
  for(let j=2;j<46;j+=j<10?2:5){
    const block=surface(x-j*du,z+j*dv*.362)-h-1.064*j*du
    occlusion=max(occlusion,clamp(block/.217))
  }
  const base=.756+.312*light-.126*occlusion+(rng()-.5)*(.064+crag*.073)
  color=tone(color,base)
  if(occlusion)color=tint(color,[101,130,163],.185*occlusion)
  toRGB(rgb,k,color)
 }
 geo.setIndex(idx);geo.setAttribute('position',new T.BufferAttribute(pos,3));geo.setAttribute('color',new T.BufferAttribute(rgb,3))
 const terrain=new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}))
 root.add(terrain)
 const edges=[[],[],[],[]],v=i=>[pos[i*3],y(i),pos[i*3+2]]
 for(let i=0;i<=N;i++){edges[0].push(v(row*M+i));edges[2].push(v(N-i))}
 for(let j=0;j<=M;j++){edges[1].push(v(row*(M-j)+N));edges[3].push(v(j*row))}
 return {surface,edges,terrain,high,summit:v(at),rgb,row,du,dv}
}
// Each band follows a damped version of the mountain fold. Sub-layers are
// continuous around all four sides, including the ocean floor.
function section(c,land,alpine=false){
 const {T,root}=c
 const data=[],cs=[],uvs=[],faces=[]
 const layers=[
  [.026,[90,61,44],1],[.085,[176,119,74],2],[.119,[229,192,134],1],
  [.266,[104,157,198],5],[.29,[235,199,151],1],[.346,[143,104,93],2],
  [.435,[207,139,94],2],[.477,[229,174,119],1],[.574,[240,214,162],2],
  [.621,[166,130,127],1],[.641,[115,84,83],1],[.735,[192,125,91],2],
  [.849,[244,196,124],2],[.934,[199,145,103],2],[1,[124,90,76],1]]
 const cross=(x,h,z,t)=>{
    const bay=alpine?1:step(-.06,.32,x-coast(z))
    const rise=clamp(h,-.6,.42+.34*h)
    const y=mix(h,rise,step(0,.286,t))
    const basal=sin(1.44*x+.719*z)*.076*cos(z-.3*x)+.038*sin(3.3*x-1.1*z)
    return mix(y,-waterDepth,t)+sin(PI*t)*(basal+.108*bay)
 }
 let off=0
 for(let s=0;s<4;s++){
  const path=land.edges[s],damp=[1,.887,.82,.95][s]
  for(let j=0;j<layers.length;j++){
   const [end,col,count]=layers[j],start=j===0?0:layers[j-1][0]
   const mark=data.length/3
   for(let i=0;i<path.length;i++){
    const [x,h,z]=path[i],u=off+(i/(path.length-1))*(s%2?2*Z:2*X)
    let c1=col
    if(!alpine&&j<4)c1=tint([220-8*j,195-8*j,141-6*j],col,step(-.09,.07,x-coast(z)))
    const light=damp*(.98+.063*noise(2*x,4*z))
    data.push(x,cross(x,h,z,start),z,x,cross(x,h,z,end),z)
    for(let n=0;n<2;n++)cs.push(...tone(c1,light*(1-n*.039)).map(linear))
    uvs.push(u,0,count,j,u,1,count,j)
    if(i){const k=mark+2*i;faces.push(k-2,k-1,k,k,k-1,k+1)}
   }
  }
  off+=s%2?2*Z:2*X
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(data,3));g.setAttribute('col',new T.Float32BufferAttribute(cs,3));g.setAttribute('bed',new T.Float32BufferAttribute(uvs,4));g.setIndex(faces)
 const mat=new T.ShaderMaterial({side:T.DoubleSide,
 vertexShader:'varying vec3 vCol;varying vec4 band;attribute vec3 col;attribute vec4 bed;void main(){vCol=col;band=bed;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`
  varying vec3 vCol;varying vec4 band;
  float hash(vec2 p){return fract(sin(dot(p,vec2(21.432,74.134)))*41712.47);}
  void main(){
   float count=band.z;
   float y=band.y*count;
   float row=floor(y)+band.w*23.;
   float u=band.x*(count>=4.?13.2:(band.w<3.?10.:4.1))+hash(vec2(row,5.))*5.;
   float gy=min(fract(y),1.-fract(y))/max(.003,fwidth(y));
   float gx=min(fract(u),1.-fract(u))/max(.003,fwidth(u));
   float layer=smoothstep(.0,.95,min(band.y,1.-band.y)/max(.0001,fwidth(band.y)));
   float edge=(1.-smoothstep(.0,.78,min(gx,gy)))*.40;
   float grain=hash(floor(band.xy*vec2(390.,95.)));
   vec3 col=vCol*(.92+hash(vec2(floor(u),row))*.167+.06*(grain-.5))*(1.-edge)*(.69+.31*layer);
   gl_FragColor=vec4(col,1.);
   #include <colorspace_fragment>
  }`})
 const strata=new T.Mesh(g,mat);root.add(strata)
 return {strata,cross}
}
// The village, fields and woodland provide scale. They are batched by material
// into a handful of draw calls so that a full watershed can orbit on a laptop.
function batch(c){
 const {T,root}=c,pos=[],rgb=[],idx=[]
 const vertex=(a,color)=>{pos.push(...a);for(const s of color)rgb.push(linearTable[clamp(s+.5,0,255)|0]);return pos.length/3-1}
 const face=(p,color)=>{
  const i=pos.length/3
  for(let k=0;k<p.length;k++)vertex(p[k],Array.isArray(color[k])?color[k]:color)
  for(let j=2;j<p.length;j++)idx.push(i,i+j-1,i+j)
 }
 const strip=(a,b,c,d,col)=>face([a,b,c,d],col)
 function block(x,y,z,w,h,d,color,angle=0){
  const ax=cos(angle),az=sin(angle)
  const low=[[-w,-d],[w,-d],[w,d],[-w,d]].map(([u,v])=>[x+(u*ax-v*az)*.5,y,z+(u*az+v*ax)*.5])
  let high=low.map(([x,y,z])=>[x,y+h,z])
  for(let i=0;i<4;i++){
   const j=(i+1)%4
   strip(low[i],low[j],high[j],high[i],tone(color,[.86,.76,.93,1][i]))
  }
  face(high,tone(color,1.04));face(low,tone(color,.64))
 }
 function cone(x,y,z,r,h,n,color,top=0,angle=0){
   const v=(j,R,H)=>[x+R*cos(j*2*PI/n+angle),y+H,z+R*sin(j*2*PI/n+angle)]
   for(let j=0;j<n;j++){
    const light=.855+.15*sin((j+.45)*PI*2/n+angle-1.27)
    const a=tone(color,light*.9),b=tone(color,light*1.12)
    if(!top)face([v(j,r,0),v(j+1,r,0),[x,y+h,z]],[a,a,b])
    else strip(v(j,r,0),v(j+1,r,0),v(j+1,top,h),v(j,top,h),[a,a,b,b])
   }
 }
 function mesh(opt={}){
  if(!idx.length)return
  let g=new T.BufferGeometry();g.setIndex(idx)
  g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(rgb,3))
  const o=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide,...opt}))
  root.add(o);return o
 }
 return {vertex,face,strip,block,cone,mesh}
}
function bottom(c,land,alpine=false){
 const base=batch(c),glass=batch(c)
 base.block(0,-waterDepth-.09,0,2*X+.069,.07,2*Z+.069,[44,68,89])
 base.block(0,-waterDepth-.025,0,2*X+.022,.038,2*Z+.022,[183,169,128])
 base.block(0,-waterDepth-.133,0,2*X-.025,.047,2*Z-.025,[34,60,78])
 for(const path of land.edges){
  for(let i=1;i<path.length;i++){
   const a=path[i-1],b=path[i]
   if(a[1]>0&&b[1]>0)continue
   if(alpine||a[0]>.05||b[0]>.05)continue
   glass.strip(a,b,[b[0],.004,b[2]],[a[0],.004,a[2]],[[12,87,148],[12,87,148],[100,208,236],[100,208,236]])
  }
 }
 return {tray:base.mesh(),shelf:glass.mesh()}
}
function estuary(c,land){
 const channel=batch(c),lakeBed=batch(c)
 const route=x=>[x,stream(x)+.014,river(x)]
 let last
 for(let j=0;j<=176;j++){
  const x=mix(-1.856,1.132,j/176),[u,h,v]=route(x)
  const r=width(x),ch=[]
  for(let i=0;i<=8;i++){
   const t=(i-4)/4,z=v+t*r,ht=max(h,land.surface(x,z)+.008)
   const col=tint([16,144,199],[131,224,217],t*t*.85+.093*sin(u*11+2*t))
   ch.push([[u,ht-.008*step(-1.39,-1.811,x),z],col])
   if(last&&i){
     const [a,b,c,d]=[last[i-1],ch[i-1],ch[i],last[i]]
     channel.strip(a[0],b[0],c[0],d[0],[a[1],b[1],c[1],d[1]])
   }
  }
  last=ch
 }
 for(let i=0;i<72;i++){
  const point=j=>{
   const a=j*PI*2/72,z=.764+.514*cos(a)
   return [2.709+.59*sin(a)-.125*sin(z*3.84),.257,z]
  }
  lakeBed.face([[2.709,.26,.764],point(i),point(i+1)],[[32,153,184],[117,212,199],[117,212,199]])
 }
 return {river:channel.mesh(),lake:lakeBed.mesh(),route}
}
function populate(c,land,alpine=false){
 const {surface,du,dv,row,rgb}=land
 const random=seed(18427),farm=batch(c),wood=batch(c),village=batch(c),marine=batch(c)
 const near=(x,z)=>abs(z-river(x))<width(x)+.054&&x<1.68
 const dry=(x,z)=>alpine||x>coast(z)+.18&&!near(x,z)&&lake(x,z)>1.16
 const shade=(x,z,r)=>{
   const a=(x+X)/du,b=(z+Z)/dv
   const radius=1+floor(r/du)
   for(let u=floor(a)-radius;u<=floor(a)+radius;u++)for(let v=floor(b)-radius;v<=floor(b)+radius;v++){
    if(u<0||u>=row||v<0||v*row+u>=rgb.length/3)continue
    const i=(v*row+u)*3,d=((u-a)**2+(v-b)**2)*du*du/(r*r)
    if(d>1)continue
    const dark=.67+clamp(d)*.33
    rgb[i]*=dark;rgb[i+1]*=dark;rgb[i+2]*=dark
   }
 }
 if(!alpine){
  const greens=[[180,195,91],[204,187,89],[203,202,101],[122,175,97],[165,192,68],[140,177,68],[192,203,90],[110,170,85]]
  for(let i=0;i<9;i++)for(let j=0;j<18;j++){
   const x=-1.39+i*.197+.005*random(),z=-1.832+j*.213+.05*sin(3*x),length=.177+.01*random(),w=.153+.04*random()
   if(x>0||random()<.148||!dry(x,z)||surface(x,z)>.245||x<coast(z)+.199||abs(z-river(x))<.281)continue
   const color=greens[floor(random()*greens.length)]
   function field(a,b){
    const u=x+(a-.5)*w,v=z+(b-.5)*length
    return [u,surface(u,v)+.008,v]
   }
   for(let edge=0;edge<6;edge++)for(let part=0;part<3;part++){
    const a=edge/6,b=a+.159,t=part/3,q=(part+1)/3
    farm.strip(field(a,t),field(b,t),field(b,q),field(a,q),tone(color,1-.049*(edge%2)))
   }
  }
  const wall=[255,238,195]
  function cabin(x,z,w){
    if(abs(x)>X-.086||abs(z)>Z-.067||!dry(x,z)||surface(x,z)>.388)return
    const y=surface(x,z),h=w*.69,d=w*1.18
    const roof=random()>.19?[185,72,42]:[71,107,127]
    village.block(x,y-.024,z,w,h+.024,d,wall)
    village.block(x+w*.131,y,z+d*.501,w*.261,h*.83,.003,[62,82,87])
    village.block(x-w*.241,y+h*.33,z+d*.501,w*.185,h*.37,.003,[77,127,145])
    const front=z+.579*d,back=z-.579*d
    const t=(u,b)=>[x+w*u,y+h*(u===0?1.68:1),b]
    village.face([t(-.53,z+d*.5),t(.53,z+d*.5),t(0,z+d*.5)],wall)
    village.face([t(-.53,z-d*.5),t(.53,z-d*.5),t(0,z-d*.5)],wall)
    for(let s of [-.59,.59])village.strip(t(s,front),t(0,front),t(0,back),t(s,back),tone(roof,s>0?.82:1.16))
    shade(x+.034,z-.014,w*1.19)
  }
  for(const [u,v] of [[-.876,.056],[-.517,1.139],[-.264,-1.303],[-1.309,-.734],[.505,.597],[2.38,1.544]]){
   for(let j=0;j<8;j++)cabin(u+j%4*.096+random()*.019,v+.147*floor(j/4)+.033*random(),.043+.044*random())
  }
  // Coastal beacon, pier and sails.
  const z=1.262,x=coast(z)+.176,y=surface(x,z)
  village.cone(x,y-.027,z,.055,.092,12,[237,235,217],.043)
  village.cone(x,y+.063,z,.043,.049,12,[231,65,43],.038)
  village.cone(x,y+.112,z,.038,.064,12,[248,239,216],.031)
  village.cone(x,y+.176,z,.043,.046,12,[67,86,112],.043)
  village.cone(x,y+.222,z,.057,.043,12,[225,71,51])
  marine.block(-1.936,.013,1.5,.43,.027,.067,[156,120,78])
  for(let i=0;i<5;i++)marine.block(-2.14+.08*i,-.018,1.5,.017,.046,.074,[110,83,58])
  for(const [x,z,s] of [[-2.65,1.116,1.05],[-3.146,.464,.716],[-2.396,-1.329,.872]]){
   marine.block(x,.005,z,.124*s,.034*s,.053*s,[239,119,67])
   marine.block(x,.026,z,.005*s,.181*s,.005*s,[126,106,82])
   marine.face([[x-.079*s,.055*s,z],[x-.006*s,.055*s,z],[x-.006*s,.211*s,z]],[253,249,230])
   marine.face([[x+.064*s,.055*s,z],[x+.007*s,.055*s,z],[x+.007*s,.161*s,z]],[252,204,99])
   for(let j=0;j<2;j++)marine.face([[x-.052*s,.007,z],[x-.209*s,.007,z-(j-.5)*.109],[x-.141*s,.007,z-(j-.5)*.093]],[189,231,246])
  }
  const x0=-.637,z0=river(x0)
  village.block(x0,.122,z0,.092,.036,.346,[171,119,81])
  for(const t of [-1,1])village.block(x0+.034*t,.157,z0,.011,.029,.347,[238,190,122])
 }
 const tones=[[14,105,64],[77,146,56],[42,122,63],[27,101,61],[76,139,64],[27,117,78],[59,137,79],[32,110,79]]
 for(let j=0;j<6410;j++){
  const x=(random()-.5)*(2*X-.087),z=(random()-.5)*(2*Z-.081)
  if(!dry(x,z))continue
  const y=surface(x,z),rr=noise(x*3.1,z*3.1)*.899
  const dh=abs(y-surface(x+.042,z))+abs(y-surface(x,z-.046))
  if(y>1.092+rr*.58||dh>.149||(!alpine&&y<.038))continue
  const rate=alpine?.29+.24*rr:.552+.507*rr-.465*step(.18,-.56,x)-.415*step(1.65,2.182,x)*step(-.7,.4,z)
  if(random()>rate)continue
  const h=.072+random()*.13,r=h*(.161+random()*.119)
  const a=random()*PI,shadeColor=tones[floor(random()*tones.length)]
  wood.cone(x,y-.006,z,r*.197,h*.298,4,[106,75,46],r*.19)
  wood.cone(x,y+h*.153,z,r,.646*h,6,shadeColor,0,a)
  wood.cone(x,y+h*.411,z,r*.839,h*.597,6,tone(shadeColor,1.189),0,a+.21)
  shade(x+.022,z-.013,r*2.13)
 }
 return {trees:wood.mesh(),cottages:village.mesh(),sails:marine.mesh(),fields:farm.mesh()}
}
export function model(c,alpine=false){
 const land=solidTerrain(c,alpine)
 const geo=section(c,land,alpine),bed=bottom(c,land,alpine)
 const scenery=populate(c,land,alpine)
 const water=alpine?{}:{sea:sea(c),...estuary(c,land)}
 return {...land,...geo,...bed,...scenery,...water,X,Z}
}

// A landscape relief surrounding a measured transect. The front and the
// highlighted path reproduce each teaching knot and its linear interpolation
// exactly. Extra heights are introduced only outside the measured path.
export function transect(c,knots,china){
 const {T}=c,root=new T.Group(),b=batch({T,root}),rand=seed(china?352:87)
 c.root.add(root)
 const X=2.17,Z=.96,guide=.335,den=china?3300:472
 const path=knots.map(([u,h])=>[(u-50)*.0434,h/den])
 const at=x=>{
  const i=path.findIndex(([u])=>u>=x)
  if(i<=0)return path[i<0?path.length-1:0][1]
  const [u,h]=path[i],[j,r]=path[i-1]
  return mix(r,h,(x-j)/(u-j))
 }
 const height=(x,z)=>{
  const h=at(x),rough=noise(4*x,4*z)+.62*noise(10*x,9*z)+.33*noise(x*23,z*19)+.146*noise(61*x,44*z)
  const f=step(0,.54,abs(z-guide))*step(0,.19,Z-z)
  return max(.005,h+f*(rough*(.076+.19*h)+.12*h*sin(2.2*x+3.1*z)))
 }
 const xs=[-X]
 for(let j=1;j<path.length;j++){
  const l=path[j-1][0],r=path[j][0],n=max(1,Math.ceil((r-l)*33))
  for(let k=1;k<=n;k++)xs.push(mix(l,r,k/n))
 }
 const zs=[...Array.from({length:49},(_,i)=>Z*(i/24-1)),guide].sort((a,b)=>a-b)
 const hill=zs.map(z=>xs.map(x=>{
  const y=height(x,z),dx=(height(x+.013,z)-height(x-.013,z))/.026,dz=(height(x,z+.012)-height(x,z-.012))/.024
  const light=(.615+.456*(1+.54*dx+.349*dz)/sqrt(1+dx*dx+dz*dz))*(.93+rand()*.105)
  const green=tint([87,142,69],[170,193,80],.58+.7*noise(4*x,5*z))
  const rock=tint([147,128,101],[105,92,85],rand())
  const high=step(.725,1.507,y+noise(9*x,9*z)*.247)
  const turf=tint(green,rock,clamp(.89*high+.49*step(1.37,3.4,abs(dx))))
  const shade=china?tint(turf,[247,250,253],step(1.22,1.47,y+.146*noise(x*24,z*15))):turf
  return [[x,y,z],tone(shade,light)]
 }))
 const quad=(u,v,w,q)=>b.face([u[0],v[0],w[0],q[0]],[u[1],v[1],w[1],q[1]])
 for(let j=1;j<zs.length;j++)for(let i=1;i<xs.length;i++)quad(hill[j-1][i-1],hill[j][i-1],hill[j][i],hill[j-1][i])
 const strata=[[.032,[95,77,55]],[.108,[217,177,113]],[.141,[155,104,74]],[.217,[220,163,107]],[.287,[191,120,80]],[.39,[242,196,133]],[.47,[165,127,106]],[.548,[126,89,76]],[.738,[201,143,91]],[.803,[253,215,150]],[.944,[181,128,90]],[1,[156,99,69]]]
 const cross=([x,h,z],v)=>{
  const offset=sin(PI*v)*sin(3.39*x-1.77*z)*.071+sin(3*v*PI)*.014*sin(3.8*x+z*3)
  return [x,max(-.003,(1-v)*h+.7*h*offset),z]
 }
 for(const edge of [hill.at(-1),hill[0],hill.map(row=>row[0]),hill.map(row=>row.at(-1))]){
  for(let i=1;i<edge.length;i++){
   let t=0
   const p=edge[i-1][0],q=edge[i][0]
   for(const [end,color] of strata){
    const shade=(p[2]===q[2]?1:.81)*(.94+.114*rand()),v=tone(color,shade)
    b.strip(cross(p,t),cross(q,t),cross(q,end),cross(p,end),[tone(v,1.07),v,tone(v,.86),tone(v,.79)])
    t=end
   }
  }
 }
 // Send the sampled relief to the field kit. Tree trunks and huts stay
 // upright in world space when teachers exaggerate the vertical scale.
 root.sample=height
 const guidePts=path.map(([x,h])=>new T.Vector3(x,h+.026,guide))
 const link=new T.CurvePath()
 for(let i=1;i<guidePts.length;i++)link.add(new T.LineCurve3(guidePts[i-1],guidePts[i]))
 const tube=new T.Mesh(new T.TubeGeometry(link,431,.012,8),new T.MeshBasicMaterial({color:'#fff6c2'}))
 root.add(tube)
 for(const p of guidePts)b.cone(p.x,p.y,guide,.015,.026,7,[255,138,26],.014)
 b.mesh();return root
}

// Compact transects use the same deterministic sampling and vertex batches.
export {batch,noise,seed,tone}

/** Optical field stop, fixed to the model's viewing ring. The same specimen at
 * all magnifications; the virtual image always moves against the glass slide.
 * Coordinates are absolute on the slide to keep every nucleus identifiable. */
export function circularImage(ctx,index,x,y,z,r,size=896){
 const {T,parts}=ctx
 const canvas=document.createElement('canvas')
 canvas.width=canvas.height=size
 const g=canvas.getContext('2d',{alpha:false})
 const texture=new T.CanvasTexture(canvas)
 texture.colorSpace=T.SRGBColorSpace;texture.anisotropy=4
 const face=new T.Mesh(new T.CircleGeometry(r,116),new T.MeshBasicMaterial({map:texture,toneMapped:false,side:T.DoubleSide}))
 face.position.set(x,z,-y)
 face.castShadow=false
 parts[index].pivot.add(face)
 return fn=>{g.save();fn(g,size);g.restore();texture.needsUpdate=true}
}
export function slideField(ctx){
 const paint=circularImage(ctx,7,1.912,-.232,-.028,1.248)
 const source=document.createElement('canvas'),n=1024
 source.width=source.height=n
 const g=source.getContext('2d',{alpha:false})
 const low=document.createElement('canvas'),soft=low.getContext('2d',{alpha:false})
 const hash=i=>{const p=Math.sin(27.17*i+1.618)*8371.627;return p-Math.floor(p)}
 function sample(zoom,translation){
  g.save()
  g.fillStyle='#eaf5ab';g.fillRect(0,0,n,n)
  g.translate(512-translation,512)
  g.scale(zoom,zoom);g.rotate(-.48)
  const limit=820/zoom+Math.abs(translation/zoom)+420
  const y0=Math.floor(-limit/162),y1=Math.ceil(limit/162)
  for(let j=y0;j<=y1;j++){
    const row=162*j-83,off=j%2*232-156
    const rip=t=>Math.sin(t*.013+j*.27)*6+Math.sin(t*.025)*2.6
    for(let i=Math.floor((-limit-off)/431);i<=Math.ceil((limit-off)/431);i++){
      const u=j*1707+i*3071,h=k=>hash(u+k)
      const x=i*431+off+h(0)*71,y=row+h(54)*1.4
      const w=431+(hash(u+3071)-h(0))*71
      const pt=(a,b)=>[x+w*a,y+b*162+rip(x+w*a)]
      const t=new Path2D()
      t.moveTo(...pt(.047,0))
      for(let k=1;k<=8;k++)t.lineTo(...pt(.047+k*.112,0))
      t.quadraticCurveTo(...pt(1,0),...pt(1,.12));t.lineTo(...pt(1,.88))
      t.quadraticCurveTo(...pt(1,1),...pt(.948,1))
      for(let k=1;k<=8;k++)t.lineTo(...pt(.948-.112*k,1))
      t.quadraticCurveTo(...pt(.0,1),...pt(0,.863));t.lineTo(...pt(0,.128))
      t.quadraticCurveTo(...pt(0,0),...pt(.047,0));t.closePath()
      let base=g.createRadialGradient(x+w*.47,y+83,20,x+w*.476,y+88,w*.62)
      const tone=86+h(11)*12
      base.addColorStop(0,'hsl('+tone+' 67% '+(82+h(253)*7)+'%)')
      base.addColorStop(.77,'hsl('+tone+' 49% 71%)');base.addColorStop(1,'#91b077')
      g.fillStyle=base;g.fill(t)
      for(const [width,c] of [[21,'#10503013'],[12,'#50894283'],[8,'#2b703c'],[3.5,'#ceeaa7']]){
       g.lineWidth=width;g.strokeStyle=c;g.stroke(t)
      }
      g.save();g.clip(t)
      for(let k=0;k<53;k++){
       const v=179+3*k
       const [a,b]=pt(h(v),k&1?.043+.064*h(v+1):.96-.092*h(v+1))
       g.fillStyle=k%4?'#73934354':'#f6fff08c'
       g.beginPath();g.arc(a,b,.86+2.6*h(v+2),0,6.284);g.fill()
      }
      const [cx,cy]=pt(!i&&!j?.383:.24+h(10)*.52,!i&&!j?.684:h(36)<.5?.231:.764)
      const b=g.createRadialGradient(cx-4,cy-4,1,cx,cy,25)
      b.addColorStop(0,'#af8abb');b.addColorStop(.699,'#86508a');b.addColorStop(.88,'#79447d');b.addColorStop(1,'#d6b5b582')
      g.fillStyle=b;g.beginPath();g.ellipse(cx,cy,26,21,h(49),0,6.2832);g.fill()
      g.fillStyle='#5d3863';g.beginPath();g.arc(cx+5,cy,6.9,0,6.284);g.fill()
      g.restore()
    }
  }
  g.restore()
 }
 let prev='',key=''
 return p=>{
   const zoom=[.4,1,4][p.objective]*(p.ocular?1.5:1),stamp=zoom+'/'+p.slide
   if(stamp!==prev){prev=stamp;sample(zoom,p.slide*12*zoom)}
   if(key===stamp+'/'+p.focus)return
   key=stamp+'/'+p.focus
   paint((c,d)=>{
    const blur=Math.max(0,Math.abs(p.focus))*Math.sqrt(zoom)
    if(blur<.02)c.drawImage(source,0,0,d,d)
    else{
      const w=low.width=low.height=Math.max(21,Math.round(d/(1+blur*4.46)))
      soft.imageSmoothingQuality='high';soft.drawImage(source,0,0,w,w)
      c.imageSmoothingQuality='high';c.drawImage(low,0,0,d,d)
    }
    const v=c.createRadialGradient(.5*d,.48*d,.19*d,.5*d,.5*d,.5*d)
    v.addColorStop(0,'#fff8d41d');v.addColorStop(.67,'#9ab97706');v.addColorStop(.93,'#1b507433');v.addColorStop(1,'#0d3247ad')
    c.fillStyle=v;c.fillRect(0,0,d,d)
   })
 }
}


// A synthetic lunar disk, relief generated from impact bowls and rim ejecta.
// Nothing is fetched; the same terrain stays under the pupil as its field varies.
export function lunarField(ctx){
 const paint=circularImage(ctx,5,2.21,-.23,0,1.244)
 const moon=document.createElement('canvas'),n=1152
 moon.width=moon.height=n
 const g=moon.getContext('2d')
 const im=g.createImageData(n,n),h=new Float32Array(n*n),light=new Float32Array(n*n)
 let seed=235879103
 const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)>>>8)/16777216
 const noise=(step,amplitude,color)=>{
  const l=(n/step|0)+3,r=Float32Array.from({length:l*l},()=>rand()-.5)
  for(let j=0;j<n;j++){
   const y=j/step|0,alpha=j/step-y,v=alpha*alpha*(3-2*alpha)
   for(let i=0;i<n;i++){
    const x=i/step|0,beta=i/step-x,u=beta*beta*(3-2*beta),s=y*l+x
    const a=(r[s]*(1-u)+r[s+1]*u)*(1-v)+(r[s+l]*(1-u)+r[s+l+1]*u)*v
    h[j*n+i]+=amplitude*a
    light[j*n+i]+=color*a
   }
  }
 }
 for(let i=1;i<=8;i++)noise(2**i,Math.pow(1.43,i)*.51,i>4?.411:.138)
 function crater(x,y,r){
  const L=r*1.52,q=1/(r*r)
  for(let j=Math.max(0,Math.floor(y-L));j<n&&j<y+L;j++)for(let i=Math.max(0,Math.floor(x-L));i<n&&i<x+L;i++){
   const k=j*n+i,d2=((j-y)**2+(i-x)**2)*q
   if(d2>2.25)continue
   const d=Math.sqrt(d2)
   const bowl=Math.min(0,d2-1)*.246,spike=(r>17?.109:.013)*Math.exp(-91*d2)
   const rim=.127*Math.exp(-36*(d-.955)**2)
   h[k]+=r*(bowl+spike+rim)*(1+.053*(rand()-.5))
   light[k]+=.39*rim+.076*(rand()-.5)
  }
 }
 for(let i=0;i<3017;i++)crater(rand()*n,rand()*n,1.9+28*Math.pow(rand(),12))
 for(const a of [[509,645,103],[611,564,46],[847,415,63],[309,788,69],[659,507,24],[707,791,55]])crater(...a)
 for(let j=1;j<n-1;j++)for(let i=1;i<n-1;i++){
  const x=(i-n*.5)/(n*.49),y=(j-n*.5)/(n*.49),sq=x*x+y*y
  if(sq>=1)continue
  const z=Math.sqrt(1-sq),k=j*n+i
  const a=(h[k-1]-h[k+1])*.626+x*.637,b=(h[k-n]-h[k+n])*.626+y*.595
  const phase=.762*z-.692*x-.183*y
  const slope=(-.712*a-.235*b+.746*z)/Math.hypot(a,b,z)
  const shade=Math.min(1,Math.max(.069,.431+phase*3.2))
  const l=11+shade*(.943+light[k])*(49+157*Math.max(0,slope))+13*(1-z)
  const p=4*k
  im.data[p]=l*.992;im.data[p+1]=l*1.029+3;im.data[p+2]=l*1.067+8;im.data[p+3]=255
 }
 g.putImageData(im,0,0)
 const sky=Array.from({length:151},()=>[rand()*1.46-.73,rand()*1.46-.73,rand()**2])
 let previous
 return p=>{
  const zoom=[.74,1.48,2.96][p.eyepiece],key=zoom+'/'+p.azimuth
  if(previous===key)return
  previous=key
  paint((c,d)=>{
   c.fillStyle='#071425';c.fillRect(0,0,d,d)
   c.translate(d/2+p.azimuth*.0051*d*zoom,d/2)
   for(const [x,y,r]of sky){
    c.fillStyle='rgba(188,226,252,'+(.326+r*.647)+')'
    c.beginPath();c.arc(x*zoom*d,y*zoom*d,r*2.4,0,6.284);c.fill()
   }
   const size=d*zoom
   c.imageSmoothingQuality='high';c.drawImage(moon,-size/2,-size/2,size,size)
  })
 }
}

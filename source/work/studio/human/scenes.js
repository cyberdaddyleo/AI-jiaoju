import {plotter} from './plotter.js'
import {instrument,benchParts} from './instruments.js'

const sans='-apple-system, "PingFang SC", "Microsoft YaHei", Arial, sans-serif';
const serif='"Songti SC", STSong, "Noto Serif CJK SC", serif';
function sheet(T,X,Y,w,h,mode='plane'){
 const canvas=document.createElement('canvas');canvas.width=X;canvas.height=Y;
 const c=canvas.getContext('2d'),map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;map.anisotropy=6;
 const sprite=mode==='sprite';
 const opt={map,transparent:true,toneMapped:false,...(sprite?{depthWrite:false}:{side:T.FrontSide})};
 const mesh=sprite?new T.Sprite(new T.SpriteMaterial(opt)):new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial(opt));
 if(sprite)mesh.scale.set(w,h,1);
 function write(s,x,y,size=50,color='#193b55',weight=600,align='left',font=sans,max=undefined){
  c.textBaseline='middle';c.textAlign=align;c.fillStyle=color;c.font=weight+' '+size+'px '+font;
  c.fillText(String(s),x,y,max||X)
 }
 function box(x,y,w,h,r,color){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
 function flow(s,x,y,maxW,maxH,initial,color='#213a4c',font=sans,center=false,weight=500,source,english=false){
  let lines=[],size=initial;
  for(;size>16;size-=2){
   c.font=weight+' '+size+'px '+font;lines=[];let line='';
   for(const w of s.match(/[A-Za-z]+(?:['’\-][A-Za-z]+)*|[0-9]+|./gu)||[]){
    if(line&&!/^[。！、，；：？》”）,.;!?]/.test(w)&&c.measureText(line+w).width>maxW){lines.push(line);line=w.trimStart()}
    else line+=w
   }
   if(line)lines.push(line);
   if(lines.length*size*1.41<=maxH)break;
  }
  for(const [i,l] of lines.entries())write(l,center?x+maxW/2:x,y+(i-(lines.length-1)/2)*size*1.41,size,color,weight,center?'center':'left',font,maxW)
 }
 const paint=fn=>{c.clearRect(0,0,X,Y);fn({c,box,write,flow});map.needsUpdate=true}
 return {mesh,paint}
}
function daylight(group,amount=.72){
 const colors=new Set()
 group.traverse(o=>{if(o.isMesh){for(const m of [o.material].flat()){if(m&&!colors.has(m)){m.color.multiplyScalar(amount);m.roughness=.418;m.userData.kind="porcelain";colors.add(m)}}}})
}
function cast(T,root){
 let map;
 return (w,d,h,x=0,z=0,opacity=.26,color='#143d58')=>{
  if(!map){
   const c=document.createElement('canvas');c.width=c.height=128
   const g=c.getContext('2d'),grad=g.createRadialGradient(64,64,0,64,64,64)
   grad.addColorStop(0,'rgba(255,255,255,1)');grad.addColorStop(.48,'rgba(255,255,255,.73)');grad.addColorStop(.86,'rgba(255,255,255,.11)');grad.addColorStop(1,'rgba(255,255,255,0)')
   g.fillStyle=grad;g.fillRect(0,0,128,128)
   map=new T.CanvasTexture(c)
  }
  const o=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false,color,opacity}))
  o.rotation.x=-Math.PI/2;o.position.set(x,h,z);o.userData.noFit=true;root.add(o)
 }
}
export async function create(ctx){
 const {m,id,subject}=ctx;
 if(!m||m.reason||m.unit||id==='customAI')return null
 if(subject==='math')return mathScene(ctx)
 if(!['zh','en'].includes(subject))return null;
 if(m.dialog)return listenScene(ctx)
 if(m.readingSet)return readingScene(ctx)
 return null
}


const maths=['quadratic','linear','inverse','exponential','sinusoid','tangent','pythagoras','triangle','similarity','inscribed','unitCircle','ellipse','numberLine','equation','squareIdentity','linearSystem','inequality','sequence','complexRotation','statistics','frequency','twoDice','binomial','vectorParallelogram','vennExplorer','vertexRoot','absSym','sectorChord','derivativeSlope','geoSum','sampleAtLeast']
async function mathScene(ctx){
 const {T,m,id,load,root,params,focus,explain,p,finish}=ctx
 if(!maths.includes(id))return null
 const rig=await instrument(ctx)
 if(!rig.view)return null
 const plate=sheet(T,1664,1168,8.32,5.84)
 plate.mesh.position.set(0,3.51,.035)
 plate.mesh.material.transparent=true;plate.mesh.material.depthWrite=false
 plate.mesh.material.side=T.FrontSide;plate.mesh.userData.noFit=true
 root.add(plate.mesh)
 const display=new T.Group();root.add(display);
 let q=p,time=0,show=true,originalFunction=true,expanded=false,grid=true,alt=0,signature='',tap=null,readout=null,handles=[]
 // Remove the parallax between a raised curve and its graduations while preserving the depth of the machined case.
 const align=rig.paper||rig.type==='dial'||rig.type==='meter'||['ellipse','triangle','similarity','vennExplorer'].includes(id)
 function alignMarks(){
  if(!align)return
  const [x,y]=rig.view;display.matrixAutoUpdate=false
  display.matrix.makeShear(0,0,0,0,x,y).setPosition(-x*.035,-y*.035,0)
  display.matrixWorldNeedsUpdate=true
 }
 function aligned(point){
  if(!align)return point
  const [x,y]=rig.view
  point.x-=x*(point.z-.035);point.y-=y*(point.z-.035)
  return point
 }
 alignMarks()
 // Read points in the board's coordinates. Capture the mapping on press so replacing
 // a mesh on re-render cannot change a gesture's target or reset its reference plane.
 const target=(x,y)=>{
  if(y<.718||y>5.635||Math.abs(x)>4.025)return null
  let winner=null,best=Infinity
  for(const handle of handles){
   const d=handle.score(x,y)
   const weight=d-(handle.grip?1.2:0)
   if(weight<best&&d<=1){best=weight;winner=handle}
  }
  return winner||(!tap?null:{move:tap})
 }
 const point=(ray,depth)=>{
  const local=ray.clone().applyMatrix4(root.matrixWorld.clone().invert())
  if(Math.abs(local.direction.z)<1e-6)return null
  return local.at((depth-local.origin.z)/local.direction.z,new T.Vector3())
 }
 const start=(ray,hit)=>{
  const depth=!align&&hit?.point?root.worldToLocal(hit.point.clone()).z:plate.mesh.position.z
  const begin=point(ray,depth)
  if(!begin)return null
  const fn=target(begin.x,begin.y)
  if(!fn)return null
  return next=>{
   const pt=point(next,depth);if(!pt)return
   fn.move(pt.x,pt.y,pt.x-begin.x,pt.y-begin.y)
  }
 }
 const click=(uv,hit)=>{
  const local=hit?.point?aligned(root.worldToLocal(hit.point.clone())):uv?{x:(uv.x-.5)*8.32,y:3.51+(uv.y-.5)*5.84}:null
  if(!local)return false
  const fn=target(local.x,local.y)
  if(!fn)return false
  return (fn.click||fn.move)(local.x,local.y,0,0)
 }
 for(const item of [plate.mesh,display]){item.userData.pick=click;item.userData.drag=start}
 const B='#126cec',D='#173f70',A='#ff8221',F='#05a68f',P='#8454c8',R='#dd4b32',G='#365578',C='#92b6ce',ink='#102e51'
 const {sin,cos,PI,abs,min,max,hypot}=Math,rad=PI/180,
  fmt=(n,d=2)=>String(+n.toFixed(d)).replace(/^-/, '−'),
  pair=(x,y)=>'('+fmt(x)+', '+fmt(y)+')',term=x=>x<0?' − '+fmt(-x):x>0?' + '+fmt(x):'',mul=x=>x===1?'':x===-1?'−':fmt(x)
 const colors=new Map()
 const clean=()=>{readout=null;for(let o of display.children){if(o.isInstancedMesh)o.dispose();if(!o.userData.machined)o.geometry?.dispose();if(o.material?.map){o.material.map.dispose();o.material.dispose()}}display.clear()}
 const vector=(x,y,z)=>new T.Vector3(x,y,z)
 const add=(geometry,c,z,opacity=1)=>{
  let key=c+'/'+opacity;
  if(!colors.has(key)){
   const metal=['#9ebdd4','#587f9e','#eda143','#adc8de'].includes(c)
   let mat=new T.MeshStandardMaterial({color:c,roughness:metal?.298:.372,metalness:metal?.612:.072,transparent:opacity!==1,opacity,depthWrite:opacity===1})
   colors.set(key,finish?finish(mat):mat)
  }
  const obj=new T.Mesh(geometry,colors.get(key));obj.position.z=z;obj.castShadow=obj.receiveShadow=opacity===1;display.add(obj);return obj
 }
 const kit=benchParts(T,add,display,rig)
 const pin=(pt,col=A,r=.109,z=.24)=>kit.handle(pt,col,r*(id==='vennExplorer'?.85:1.113),z,id==='vennExplorer'||id==='frequency')
 function stroke(pts,c=B,r=.038,z=.18,smooth=false){
  pts=pts.filter((v,i)=>!i||hypot(v[0]-pts[i-1][0],v[1]-pts[i-1][1])>1e-6)
  if(pts.length<2)return
  if(pts.length>=4&&smooth){
   let geo=new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(([x,y])=>vector(x,y,0))),Math.min(448,pts.length*2),r,12,false)
   return add(geo,c,z)
  }
  for(let i=1;i<pts.length;i++){
   const [x,y]=pts[i-1],[u,v]=pts[i],length=hypot(x-u,y-v)
   const obj=add(new T.CylinderGeometry(r,r,length,16),c,z);
   obj.rotation.z=Math.atan2(v-y,u-x)-PI/2;obj.position.set((x+u)/2,(y+v)/2,z)
  }
 }
 const block=kit.ingot
 function poly(pts,c,z=.061,depth=.081,opacity=1){
  let shape=new T.Shape(pts.map(([x,y])=>new T.Vector2(x,y)))
  const bevel=Math.min(.022,depth*.22);const o=add(new T.ExtrudeGeometry(shape,{depth:depth-.5*bevel,bevelEnabled:true,bevelSize:bevel*.66,bevelThickness:bevel*.5,bevelSegments:3}),c,z,opacity)
  return o
 }
 function ring(x,y,r,c=B,z=.18,ry=r,start=0,end=2*PI){
  if(abs(end-start)<1e-6)return
  const pts=Array.from({length:80},(_,i)=>{let t=start+(end-start)*i/79;return [x+r*cos(t),y+ry*sin(t)]})
  return stroke(pts,c,.034,z,true)
 }
 function arrow(from,to,c,z=.17){
  let [x,y]=from,[u,v]=to,len=hypot(u-x,v-y);
  if(len<.02){pin(from,c,.073,z);return}
  const size=min(.21,len*.46),a=Math.atan2(v-y,u-x)
  stroke([from,[u-size*cos(a),v-size*sin(a)]],c,.04,z)
  const obj=add(new T.ConeGeometry(min(.105,size*.55),size,15),c,z)
  obj.rotation.z=a-PI/2;obj.position.set(u-cos(a)*size/2,v-sin(a)*size/2,z)
 }
 function draw(){
  clean();tap=null;handles=[]
  const delta=expanded?.164:.024
  const z1=.129+delta,z2=z1+.073+delta,z3=z2+.076+delta
  plate.paint(({c,write,box,flow})=>{
   const X=x=>832+200*x,Y=y=>1286-200*y;
   const txt=(s,x,y,size=38,color=ink,align='center',w=700)=>write(s,X(x),Y(y),size,color,w,align,sans)
   const banner=rig.expression
   const line2=([x,y],[u,v],col,w=3,dash=false)=>{
    c.beginPath();c.strokeStyle=col;c.lineWidth=w;c.setLineDash(dash?[11,10]:[]);c.moveTo(X(x),Y(y));c.lineTo(X(u),Y(v));c.stroke();c.setLineDash([])
   }
   const patch=(points,col)=>{c.beginPath();for(const [i,[x,y]] of points.entries())i?c.lineTo(X(x),Y(y)):c.moveTo(X(x),Y(y));c.closePath();c.fillStyle=col;c.fill()}
   const note=(s,x,y,col=D)=>{
    let xx=Math.max(-3.47,Math.min(3.47,x)),yy=Math.min(5.42,Math.max(.88,y))
    c.font='600 43px '+sans;let w=min(438,c.measureText(s).width+54)
    let u=max(8,min(1654-w,X(xx)-w/2))
    c.save();c.shadowColor='#1e477831';c.shadowBlur=18;c.shadowOffsetY=7;box(u,Y(yy)-39,w,78,22,'#ffffff');c.restore()
    write(s,u+w/2,Y(yy),42,col,660,'center',sans,w-16)
   }
   function chart(x0,x1,y0,y1,sx,sy,equal=false,xlabel='x',ylabel='y'){
    const offset=id==='frequency'?-1.039:0
    const dx=(offset?5.01:7.28)/(x1-x0),dy=4.16/(y1-y0)
    let rx=equal?min(dx,dy):dx,ry=equal?min(dx,dy):dy
    const fx=x=>offset+(x-(x0+x1)/2)*rx,fy=y=>3.174+(y-(y0+y1)/2)*ry
    let a=fx(x0),b=fx(x1),l=fy(y0),h=fy(y1)
    let zero=fx(Math.min(x1,max(x0,0))),axis=fy(Math.min(y1,max(y0,0)))
    const xy=(x,y)=>[fx(x),fy(y)]
    if(grid){
     const shade=c.createLinearGradient(0,Y(h),0,Y(l))
     shade.addColorStop(0,'#d4ebff54');shade.addColorStop(.67,'#effcff28');shade.addColorStop(1,'#bcdcf95f')
     c.fillStyle=shade;c.fillRect(X(a),Y(h),X(b)-X(a),Y(l)-Y(h))
     if(rx*sx>.344&&ry*sy>.344){
      for(let i=Math.ceil(x0/sx-.5);i<=Math.floor(x1/sx-.5);i++)line2([fx((i+.5)*sx),l],[fx((i+.5)*sx),h],'#abcdde65',1.4)
      for(let i=Math.ceil(y0/sy-.5);i<=Math.floor(y1/sy-.5);i++)line2([a,fy((i+.5)*sy)],[b,fy((i+.5)*sy)],'#abcdde65',1.4)
     }
     for(let i=Math.ceil(x0/sx);i<=Math.floor(x1/sx);i++)line2([fx(i*sx),l],[fx(i*sx),h],'#b5cadf',2.6)
     for(let i=Math.ceil(y0/sy);i<=Math.floor(y1/sy);i++)line2([a,fy(i*sy)],[b,fy(i*sy)],'#b5cadf',2.6)
    }
    line2([a-.05,axis],[b+.113,axis],G,4.4)
    line2([zero,l-.047],[zero,h+.136],G,4.4)
    patch([[b+.17,axis],[b+.05,axis-.055],[b+.05,axis+.055]],G)
    patch([[zero,h+.178],[zero-.055,h+.056],[zero+.055,h+.056]],G)
    // The axes and graduations stay in the calibration plane.
    if(grid){
     for(const [x,y] of [[a,l],[b,l],[a,h],[b,h]]){
      const sx=x===a?1:-1,sy=y===l?1:-1
      line2([x+sx*.135,y],[x,y],G,3.5);line2([x,y],[x,y+sy*.135],G,3.5)
     }
    }
    let stride=Math.ceil((x1-x0)/sx/12)
    for(let i=Math.ceil(x0/sx);i<=Math.floor(x1/sx);i+=stride){
     let x=fx(i*sx);if(abs(x-zero)<.1||(x<zero&&abs(x-zero)<.386))continue
     line2([x,axis],[x,axis-.07],G,3)
     txt(fmt(i*sx),x,id==='derivativeSlope'&&originalFunction&&q.a>=0?axis+.256:axis-.246,39,G,'center',560)
    }
    stride=Math.ceil((y1-y0)/sy/8)
    for(let i=Math.ceil(y0/sy);i<=Math.floor(y1/sy);i+=stride){
     let y=fy(i*sy);if(abs(y-axis)<.1||(y<axis&&abs(y-axis)<.369))continue
     line2([zero,y],[zero-.061,y],G,3)
     txt(fmt(i*sy),zero-.12,y,40,G,'right',560)
    }
    if(x0<=0&&x1>=0&&y0<=0&&y1>=0)txt('0',zero-.142,axis+(id==='derivativeSlope'&&originalFunction?.175:-.169),36,G,'right')
    txt(xlabel,b+.303,axis-.016,49,ink)
    txt(ylabel,zero+.214,h+.138,45,ink)
    function plot(fn,col=B,start=x0,end=x1,z=z1,width=.055){
     let pts=[]
     const flush=()=>{if(pts.length>1)stroke(pts,col,width,z,true);pts=[]}
     for(let j=0;j<=182;j++){
      let x=start+(end-start)*j/182,y=fn(x)
      if(y>=y0-1e-8&&y<=y1+1e-8)pts.push(xy(x,y));else flush()
     }
     flush()
    }
    function dot(x,y,col=A,z=z3,r=.107){
     if(!Number.isFinite(x)||!Number.isFinite(y)||x<x0||x>x1||y<y0||y>y1)return
     if(rig.paper&&show&&col===A&&r>.089){
      kit.part('indexCarriage',[fx(x),5.858,.036],1.091)
      kit.part('indexCarriage',[-4.151,fy(y),.041],.926,0xffffff,Math.PI/2)
     }
     if(show){line2(xy(x,y),[fx(x),axis],col,3,true);line2(xy(x,y),[zero,fy(y)],col,3,true)}
     return rig.paper&&id!=='frequency'?machine.stylus(xy(x,y),col,r,z):pin(xy(x,y),col,r,z)
    }
    return {xy,fx,fy,plot,dot,L:[a,b,l,h],fromX:x=>(x-offset)/rx+(x0+x1)/2,fromY:y=>(y-3.174)/ry+(y0+y1)/2}
   }
   const setCoord=(patch)=>{let values={};for(let [key,value] of Object.entries(patch)){
    let param=m.params.find(p=>p.key===key)
    if(!param||!Number.isFinite(value))continue
    if(param.options)values[key]=param.options.map(x=>x[0]).reduce((a,b)=>abs(value-a)<=abs(value-b)?a:b)
    else values[key]=+min(param.max,max(param.min,param.min+Math.round((value-param.min)/param.step)*param.step)).toFixed(6)
   }if(Object.entries(values).some(([key,value])=>q[key]!==value)){params(values);return true}
    return false
   }
   const grab=([cx,cy],project,r=.234)=>handles.push({
    grip:true,score:(x,y)=>hypot(x-cx,y-cy)/r,
    move:(x,y,dx,dy)=>setCoord(project(cx+dx,cy+dy,dx,dy)),
    click:()=>false
   })
   const areaHandle=(score,project,click)=>handles.push({score,move:(x,y,dx,dy)=>setCoord(project(x,y,dx,dy)),click:click||(()=>false)})
   const grip=(pos,color,project,depth=z3,size=.107)=>{
    pin(pos,color,size,depth);grab(pos,project)
   }
   const axisGrab=(ax,pos,project)=>grab(ax.xy(...pos),(x,y,dx,dy)=>project(ax.fromX(x),ax.fromY(y),dx,dy))

   function mapped(chart,project){tap=(x,y)=>setCoord(project(chart.fromX(x),chart.fromY(y)))}
   const {a,b,h,k,u,v,d,w,x,y,r,op,n,N}=q
   const machine=plotter({id,m,q,T,kit,add,sheet,display,setCoord,areaHandle,txt,note,fmt,stroke,poly,line2,arrow,ring,show,pin,rig,z1,z2,z3})
   if(rig.paper)machine.controls()
   switch(id){
    case 'derivativeSlope':{
     const root=Math.sqrt(max(k,0)/3),val=X=>X*X*X-k*X,slope=X=>3*X*X-k
     // Preserve the negative-derivative interval when changing views.
     const limit=max(4,Math.ceil(max(abs(27-3*k),2*root**3)/4)*4)
     const ax=originalFunction?chart(-3,3,-limit,limit,1,limit/4,false,'x','f'):chart(-3,3,-12,32,1,5,false,'x','f′')
     const Y=originalFunction?val:slope
     if(show&&k>0){
      for(const x of [-root,root]){
        line2(ax.xy(x,originalFunction?-limit:-12),ax.xy(x,originalFunction?limit:32),P,3,true)
        if(abs(x-a)>.093)ax.dot(x,Y(x),F,z1,.082)
      }
      ax.plot(Y,F,-3,-root);ax.plot(Y,A,-root,root);ax.plot(Y,F,root,3)
     }else ax.plot(Y)
     if(originalFunction)ax.plot(X=>val(a)+slope(a)*(X-a),P,max(-3,a-1.291),min(3,a+1.291),z2,.034)
     ax.dot(a,Y(a),B).userData.adjust='a'
     axisGrab(ax,[a,Y(a)],X=>({a:X}));mapped(ax,X=>({a:X}))
     banner((originalFunction?'f(x) = x³'+(k?' '+(k>0?'− ':'+ ')+mul(abs(k))+'x':''):'f′(x) = 3x²'+term(-k)),'f′('+fmt(a)+') = '+fmt(slope(a),4))
     break
    }
    case 'quadratic':case 'vertexRoot':case 'absSym':{
     const standard=id==='quadratic',absFn=id==='absSym'
     const coeff=standard?a:1,H=standard?h:1,K=k
     let bounds=standard?[-6,6,-4,4,1,1]:absFn?[-6,9,0,20,1,5]:[-3,5,-6,22,1,5]
     const drawGraph=chart(...bounds,standard);
     const {fx,fy,xy,plot,dot}=drawGraph
     const fn=X=>absFn?abs(X+2)+abs(X-k):coeff*(X-H)**2+K;
     if(standard)banner('y = '+mul(a)+(h?'(x'+term(-h)+')':'x')+'²'+term(k),'顶点 '+pair(h,k))
     
     else if(absFn)banner('y = |x + 2| + |x'+term(-k)+'|','最小值 '+fmt(k+2))
     else banner('y = (x − 1)²'+term(k),'动点 '+pair(a,fn(a)))
     if(!absFn&&show)line2(xy(H,bounds[2]),xy(H,bounds[3]),'#8d61b5',4,true)
     if(absFn){
      stroke([xy(-6,fn(-6)),xy(-2,k+2),xy(k,k+2),xy(9,fn(9))],B,.048,z1)
      stroke([xy(-2,k+2),xy(k,k+2)],F,.062,z2)
      if(show){
       machine.arm(xy(-2,.755),xy(a,.755),B,z2,.689)
       machine.arm(xy(a,1.641),xy(k,1.641),A,z2,.686)
       machine.legend('|x + 2| = '+fmt(abs(a+2)),-2.416,5.333,z3+.042,1.41,.209,D)
       machine.legend('|x − '+fmt(k)+'| = '+fmt(abs(k-a)),2.581,5.333,z3+.042,1.499,.209,'#a54600')
      }
     }else plot(fn)
     if(!absFn&&-K/coeff>=0&&show){
      let a=Math.sqrt(-K/coeff)
      dot(H-a,0,F,z2,.084)
      if(a>0)dot(H+a,0,F,z2,.084)
     }
     if(standard){
      dot(h,k,A).userData.adjust=['h','k']
      axisGrab(drawGraph,[h,k],(x,y)=>({h:x,k:y}))
      pin(xy(h+1,k+a),P,.093,z3).userData.adjust='a'
      axisGrab(drawGraph,[h+1,k+a],(_,y)=>({a:y-k}))
      mapped(drawGraph,(X,Y)=>({h:X,k:Y}))
     }else{
      dot(a,fn(a))
      axisGrab(drawGraph,[a,fn(a)],X=>({a:X}))
      if(absFn&&abs(k-a)>.4){
       pin(xy(k,fn(k)),F,.091,z3).userData.adjust='k'
       axisGrab(drawGraph,[k,fn(k)],X=>({k:X}))
      }
      mapped(drawGraph,X=>({a:X}))
     }
     break
    }
    case 'linear':case 'linearSystem':{
     const both=id==='linearSystem',m1=both?a:k,c1=b,m2=q.c,den=m1-m2
     const axes=chart(-6,6,-4,4,1,1,true)
     axes.plot(X=>m1*X+c1)
     if(both){
      axes.plot(X=>m2*X+d,A,-6,6,z2,.044)
      for(const [x,mx,off,key,col] of [[-1,m1,b,'b',B],[1,m2,d,'d',A]]){
       const y=x*mx+off
       pin(axes.xy(x,y),col,.109,z3).userData.adjust=key
       axisGrab(axes,[x,y],(_,Y)=>({[key]:Y-mx*x}))
       areaHandle((X,Y)=>abs(axes.fromY(Y)-mx*axes.fromX(X)-off)*3.3,
        (X,Y,dx,dy)=>({[key]:off+axes.fromY(dy)-axes.fromY(0)}))
      }
      const X=(d-c1)/den
      if(den)axes.dot(X,X*m1+c1,F)
      banner('y = '+mul(m1)+'x'+term(b)+'   ·   y = '+mul(q.c)+'x'+term(d),den?'交点 '+pair(X,X*m1+c1):b===d?'两直线重合':'两直线平行')
     }else{
      axes.dot(0,c1).userData.adjust='b'
      axisGrab(axes,[0,c1],(_,y)=>({b:y}))
      const stop=abs(2*k+b)<=4?2:-2
      pin(axes.xy(stop,stop*k+b),P,.107,z3).userData.adjust='k'
      axisGrab(axes,[stop,stop*k+b],(_,y)=>({k:(y-b)/stop}))
      if(m1&&show&&c1!==0)axes.dot(-c1/m1,0,F)
      banner('y = '+mul(k)+'x'+term(b),'纵截距  '+fmt(b))
     }
     mapped(axes,(_,Y)=>({b:Y}));break
    }
    case 'inverse':{
     const ax=chart(-7,7,-7,7,1,1,true),X=x*q.sign,Y=k/X
     banner('y = '+fmt(k)+' / x','|xy| = '+fmt(abs(k)))
     ax.plot(X=>k/X,B,-7,-.03)
     ax.plot(X=>k/X,B,.03,7)
     if(show)poly([[0,0],[X,0],[X,Y],[0,Y]].map(t=>ax.xy(...t)),'#efa94d',.025,.056,.53)
     ax.dot(X,Y)
     axisGrab(ax,[X,Y],u=>({x:abs(u),sign:u<0?-1:1}))
     mapped(ax,X=>({sign:X<0?-1:1,x:abs(X)}));break
    }
    case 'exponential':{
     const ax=chart(-3,6,-3,6,1,1,true),Y=a**u
     banner('y = '+fmt(a)+'ˣ   与   y = log'+(a===.5?'₀.₅':['','','₂','₃','₄'][a])+' x','互换坐标 '+pair(u,Y))
     ax.plot(X=>a**X,B)
     ax.plot(X=>Math.log(X)/Math.log(a),F,.012,6,z2)
     if(show)line2(ax.xy(-3,-3),ax.xy(6,6),P,4,true)
     ax.dot(u,Y);ax.dot(Y,u,F)
     axisGrab(ax,[u,Y],x=>({u:x}));axisGrab(ax,[Y,u],(_,y)=>({u:y}))
     mapped(ax,X=>({u:X}));break
    }
    case 'sinusoid':{
     const ax=chart(-7,7,-3,3,1,1)
     const frac=['','π/6','π/3','π/2','2π/3','5π/6','π'][abs(q.p)/30]
     banner('y = '+mul(a)+'sin('+mul(w)+'x'+(q.p?(q.p<0?' − ':' + ')+frac:'')+')','周期约 '+fmt(2*PI/w))
     ax.plot(X=>a*sin(w*X+q.p*rad))
     if(show)for(let v of [-a,a])line2(ax.xy(-7,v),ax.xy(7,v),A,4,true)
     const peak=((PI/2-q.p*rad+3*PI)%(2*PI)-PI)/w
     grip(ax.xy(peak,a),A,(_,Y)=>({a:ax.fromY(Y)}))
     mapped(ax,(X,Y)=>({a:abs(Y)}));break
    }
    case 'tangent':{
     const ax=chart(-4,4,-2,10,1,2),v=u+h
     banner('f(x) = x²    ·    切线斜率 '+fmt(2*u),h?'割线斜率 '+fmt(2*u+h):'两点重合')
     ax.plot(X=>X*X)
     if(show||!h)ax.plot(X=>u*u+(X-u)*2*u,F,-4,4,z2,.032)
     if(h)ax.plot(X=>u*u+(X-u)*(2*u+h),A,-4,4,z2,.035)
     ax.dot(u,u*u,B).userData.adjust='u'
     axisGrab(ax,[u,u*u],x=>({u:x}))
     if(h){
      ax.dot(v,v*v,A).userData.adjust='h'
      axisGrab(ax,[v,v*v],x=>({h:x-u}))
     }
     mapped(ax,X=>({h:X-u}));break
    }


    case 'pythagoras':{
     const scale=min(4.521/(2*b+a),4.597/(2*a+b))
     const X=a/2,Y=b/2
     const xy=(x,y)=>[(x-X)*scale,(y-Y)*scale+3.207]
     const O=xy(0,0),C=xy(a,0),H=xy(0,b)
     poly([O,C,H],D,.024,.151)
     kit.square([O,H,xy(-b,b),xy(-b,0)],F,b,.187+delta)
     kit.square([O,C,xy(a,-a),xy(0,-a)],B,a,.194+delta)
     kit.square([C,H,xy(b,b+a),xy(a+b,a)],A,hypot(a,b),.227+1.39*delta)
     const h0=Math.min(.207,a*scale*.21,b*scale*.21)
     stroke([[O[0]+h0,O[1]],[O[0]+h0,O[1]+h0],[O[0],O[1]+h0]],'#ffffff',.014,.203)
     grip(C,B,(_,__,dx)=>({a:a+2*dx/scale}),z3+.08)
     grip(H,F,(_,__,dx,dy)=>({b:b+2*dy/scale}),z3+.08)
     areaHandle((X,Y)=>X>=O[0]&&Y<=O[1]?.92:2,(_,__,dx,dy)=>({a:a+(dx-dy)/scale}))
     areaHandle((X,Y)=>X<O[0]&&Y>O[1]?.92:2,(_,__,dx,dy)=>({b:b+(dy-dx)/scale}))
     tap=(X,Y)=>setCoord({a:abs(X-O[0])/scale,b:abs(Y-O[1])/scale})
     if(show){
      note('a² = '+fmt(a*a),-2.81,3.18,B)
      note('b² = '+fmt(b*b),-2.81,4.12,F)
      note('c² = '+fmt(a*a+b*b),2.81,3.67,'#b04f0f')
     }
     banner('a² + b² = c²',fmt(a)+'² + '+fmt(b)+'² = '+fmt(a*a+b*b))
     break
    }
    case 'triangle':case 'similarity':{
     const sim=id==='similarity',base=sim?w:10,s=sim?.537:.61,apex=sim?-1.03*s:(x-5)*s
     const L=[-base*s/2,3.11-s*h/2],R=[base*s/2,L[1]],T=[apex,L[1]+s*h]
     poly([L,R,T],'#72b4f2',.045,.086,.571)
     kit.part('triangleRail',[0,L[1]-.011,.057],[(R[0]-L[0])/6.1,1,1])
     if(show)kit.part('measureBar',[apex,L[1],.086],[1,T[1]-L[1],1])
     kit.part('traveler',[apex,L[1],z1+.142],.993)
     if(!sim)grab([apex,L[1]],x=>({x:x/s+5}))
     for(const j of [L,R,T])kit.part('axisClamp',[...j,z2+.012],.773)
     if(!sim&&show){
      const arcAt=(v,a,b,r,col)=>{
       const l=Math.atan2(a[1]-v[1],a[0]-v[0]),h=Math.atan2(b[1]-v[1],b[0]-v[0])
       let da=(h-l+Math.PI*3)%(2*PI)-PI
       const wedge=[v,...Array.from({length:19},(_,i)=>[v[0]+r*cos(l+da*i/18),v[1]+r*sin(l+da*i/18)])]
       poly(wedge,col,z1+.042,.037,.9)
       stroke(wedge.slice(1),col,.026,z2+.021,true)
       if(v!==T){const step=v===L?1:-1;txt(fmt(abs(da/rad),1)+'°',v[0]+step*.589,v[1]-.327,42,col==='#068c78'?'#006950':'#ac4f06')}
      }
      arcAt(L,R,T,.569,'#068c78');arcAt(R,T,L,.569,'#ff922b')
      arcAt(T,L,R,.417,'#8d58c0')
     }
     if(show){
      const dir=apex<0?1:-1
      stroke([[apex+.153*dir,L[1]],[apex+.153*dir,L[1]+.154],[apex,L[1]+.154]],'#264668',.019,z2)
     }
     kit.link(L,R,z1+.026,1.062);kit.link(R,T,z1+.053);kit.link(T,L,z1+.085)
     if(show)line2([apex,L[1]],T,D,3,true)
     if(sim){
      const E=[apex+k*(L[0]-apex),T[1]-s*k*h],F=[apex+k*(R[0]-apex),E[1]]
      poly([E,F,T],'#ffa448',z1+.065,.074)
      stroke([E,F],A,.057,z2+.065)
      kit.part('wheelClutch',[(E[0]+F[0])/2,E[1],z2+.136],.958)
      areaHandle((x,y)=>x>=E[0]&&x<=F[0]?abs(y-E[1])/.153:2,(_,__,dx,dy)=>({k:k-dy/(s*h)}))
      txt('D',E[0]-.235,E[1]+.067);txt('E',F[0]+.238,F[1]+.068)
      banner('DE ∥ BC    ·    k = '+fmt(k),'面积比  '+fmt(k*k,4))
      for(let pt of [E,F])grip(pt,A,(_,y)=>({k:(T[1]-y)/(h*s)}))
      grab(T,(_,y)=>({h:(y-L[1])/s}))
      for(const p of [L,R])grab(p,x=>({w:2*abs(x)/s}))
      tap=(X,Y)=>setCoord({k:(T[1]-Y)/(h*s)})
     }else{
      let al=Math.atan(h/x)/rad,be=Math.atan(h/(10-x))/rad
      banner('∠A + ∠B + ∠C = 180°','∠C = '+fmt(180-al-be,1)+'°')
      grab(T,(x,y)=>({x:x/s+5,h:(y-L[1])/s}));tap=(X,Y)=>setCoord({x:X/s+5,h:(Y-L[1])/s})
     }
     for(const [pt,t,shift] of [[L,sim?'B':'A',-.416],[R,sim?'C':'B',-.416],[T,sim?'A':'C',.304]]){txt(t,pt[0],pt[1]+shift,45);pin(pt,A,.082,z3+.097)}
     break
    }
    case 'inscribed':case 'unitCircle':case 'ellipse':case 'sectorChord':{
     const ell=id==='ellipse',unit=id==='unitCircle',ins=id==='inscribed',Y=3.176,R=ell?min(3.287,1.96*a/b):1.938,S=ell?R*b/a:R
     const pt=t=>[R*cos(t*rad),Y+S*sin(t*rad)]
     const O=[0,Y]
     ring(0,Y,R,B,z1,S)
     if(rig.type==='dial'){
      kit.fillet(0,Y,R,.076,'#adc8de',.067,96)
      if(unit&&show)kit.plateMarkings(0,Y,12,[D,G],(a,x,y,s,c)=>{if(a%90!==0)txt(a+'°',x,y,s,c)})
      if(ins&&show)ring(0,Y,R,F,z1+.015,R,(-90-a/2)*rad,(-90+a/2)*rad)
     }
     pin(O,D,.073,z1)
     if(!ell)kit.part('plotTrunnion',[...O,z2+.131],.677)
     if(ell){
      kit.part('axisRunner',[0,Y,.031],[2*R,1,1])
      ring(0,Y,R+.121,'#8196ad',.045,S+.121)
      ring(0,Y,R+.208,'#b6d3e5',.021,S+.208)
      for(const t of [0,90,180,270]){const p=pt(t);kit.part('stud',[p[0]+.14*cos(t*rad),p[1]+.14*sin(t*rad),.016],.89)}
      if(show){
       line2([-R-.277,Y],[R+.277,Y],G,3,true)
       line2([0,Y-S-.28],[0,Y+S+.28],G,3,true)
       for(let j of [-1,1]){
        kit.post(j*R,Y,.074,.183,'#9ebdd4',.01,12)
        kit.post(0,Y+j*S,.074,.183,'#9ebdd4',.01,12)
       }
       note('a = '+fmt(a),2.947,Y+1.749,D)
       note('b = '+fmt(b),-2.947,Y+1.749,F)
      }
     }
     if(ins){
      let A1=pt(-90-a/2),B1=pt(-90+a/2),P1=pt(90-u)
      stroke([A1,P1,B1],A,.041,z2)
      if(show){
       const l=Math.atan2(A1[1]-P1[1],A1[0]-P1[0]),r=Math.atan2(B1[1]-P1[1],B1[0]-P1[0])
       ring(P1[0],P1[1],.292,A,z2+.026,.292,l,r)
       ring(0,Y,.361,F,z1+.014,.361,(-90-a/2)*rad,(-90+a/2)*rad)
      }
      if(show)for(const k of [A1,B1])machine.radius(O,k,F,z1,.696)
      for(let [point,word] of [[P1,'P'],[A1,'A'],[B1,'B']]){
       pin(point,A,.1,z3);txt(word,point[0]*1.14,Y+(point[1]-Y)*1.13,47)
      }
      banner('∠APB = '+fmt(a/2)+'°','∠AOB = '+fmt(a)+'°')
      const upper=(X,H)=>({u:Math.atan2(X,H-Y)/rad})
      const lower=(X,H)=>({a:2*Math.atan2(abs(X),Y-H)/rad})
      grab(P1,upper);grab(A1,lower);grab(B1,lower)
      tap=(X,H)=>setCoord((H>=Y?upper:lower)(X,H))
     }else if(unit){
      const [X,H]=pt(u)
      line2([-2.46,Y],[2.46,Y],G,4.4);line2([0,Y-2.31],[0,Y+2.3],G,4.4)
      txt('x',2.57,Y);txt('y',.23,Y+2.128)
      machine.radius(O,[X,H],A,z2,1.031)
      if(show){
       stroke([[0,Y],[X,Y]],B,.045,z2)
       stroke([[X,Y],[X,H]],F,.041,z2)
      }
      pin([X,H],A,.104,z3)
      banner('θ = '+(q.mode?fmt(u/180,3)+'π':fmt(u)+'°'),'P '+pair(X/R,(H-Y)/R))
      grab([X,H],(x,y)=>({u:(Math.atan2(y-Y,x)/rad+360)%360}));tap=(X,H)=>setCoord({u:(Math.atan2(H-Y,X)/rad+360)%360})
     }else if(ell){
      const c1=Math.sqrt(a*a-b*b)*R/a,P1=pt(u)
      if(show)stroke([[-c1,Y],P1,[c1,Y]],A,.041,z2)
      for(const side of [-1,1])kit.part('eccentric',[side*c1,Y,.075],.835)
      for(let j of [-1,1]){pin([c1*j,Y],F,.107,z2);txt(j<0?'F₁':'F₂',c1*j,Y+(sin(u*rad)<-.05?.281:-.281),43)}
      pin(P1,A,.1,z3)
      banner('x² / '+fmt(a*a)+' + y² / '+fmt(b*b)+' = 1','PF₁ + PF₂ = '+fmt(2*a))
      grab(P1,(x,y)=>({u:(Math.atan2((y-Y)/S,x/R)/rad+360)%360}))
      tap=(X,H)=>setCoord({u:(Math.atan2((H-Y)/S,X/R)/rad+360)%360})
     }else{
      const L=pt(90-a/2),H=pt(90+a/2)
      for(const k of [L,H])machine.radius(O,k,F,z1,.729)
      if(a){
       const edge=Array.from({length:35},(_,i)=>pt(90-a/2+a*i/34))
       if(a>=5)poly([O,...edge],'#72d4cb',.029,.023,.43)
       stroke(edge,A,.049,z1+.064,true)
       machine.radius(L,H,A,z2,.882)
      }
      for(let p of [L,H])pin(p,A,.083,z2)
      if(show)line2(O,[0,L[1]],G,3,true)
      banner('θ = '+a+'°    ·    r = '+k+' cm','弦长 '+fmt(2*k*sin(a*rad/2))+' cm')
      for(let pt of [L,H])grab(pt,(x,y)=>({a:2*Math.atan2(abs(x),y-Y)/rad}))
      tap=(X,H)=>setCoord({a:2*Math.atan2(abs(X),H-Y)/rad})
     }
     break
    }
    case 'vectorParallelogram':case 'complexRotation':{
     const vec=id==='vectorParallelogram'
     const ax=chart(...(vec?[-8,8,-6,6,2,2]:[-5,5,-5,5,1,1]),true,vec?'x':'Re',vec?'y':'Im'),O=ax.xy(0,0)
     if(vec){
      const S=ax.xy(a+u,q.c+v),U=ax.xy(a,q.c),V=ax.xy(u,v)
      machine.vector(O,U,V,S)
      const origC=q.c
      const left=(X,Y)=>({a:ax.fromX(X),c:ax.fromY(Y)})
      const right=(X,Y)=>({u:ax.fromX(X),v:ax.fromY(Y)})
      grab(U,left,.281);grab(V,right,.281)
      grab(S,(X,Y)=>({u:ax.fromX(X)-a,v:ax.fromY(Y)-origC}),.21)
      const ux=U[0]-O[0],uy=U[1]-O[1],vx=V[0]-O[0],vy=V[1]-O[1]
      for(let [x,y,pt,f] of [[ux,uy,U,left],[vx,vy,V,right]])areaHandle(
       (X,Y)=>{let t=max(0,min(1,((X-O[0])*x+(Y-O[1])*y)/(x*x+y*y||1)));return hypot(X-O[0]-t*x,Y-O[1]-t*y)*7+.1},
       (_,__,dx,dy)=>f(pt[0]+dx,pt[1]+dy))
      banner('u = '+pair(a,q.c)+'   ·   v = '+pair(u,v),'u + v = '+pair(a+u,q.c+v))
      mapped(ax,(X,Y)=>({u:X,v:Y}))
     }else{
      const [U,V]=[[x,-y],[-y,x],[-x,-y],[y,-x]][op]
      machine.rotor(O,ax.xy(x,y),ax.xy(U,V),U,V)
      axisGrab(ax,[x,y],(x,y)=>({x,y}))
      axisGrab(ax,[U,V],(u,v)=>[{x:u,y:-v},{x:v,y:-u},{x:-u,y:-v},{x:-v,y:u}][op])
      
      banner(['共轭','逆时针旋转 90°','旋转 180°','顺时针旋转 90°'][op],pair(x,y)+' → '+pair(U,V))
      mapped(ax,(X,Y)=>({x:X,y:Y}))
     }
     break
    }
    case 'squareIdentity':{
     const s=3.946/(a+b),L=-1.973,H=1.191
     const tile=(x,y,l)=>[[x,y],[x+l,y],[x+l,y+l],[x,y+l]]
     kit.square(tile(L,H,a*s),B,a,.164+delta)
     kit.square(tile(L+a*s,H+a*s,b*s),A,b,.213+delta)
     block(L+(a+b/2)*s,H+a*s/2,b*s,a*s,F,.138+2*delta)
     block(L+a*s/2,H+(a+b/2)*s,a*s,b*s,F,.138+2*delta)
     const split=X=>{const t=max(.01,min(.99,(X-L)/3.946));return {a:b*t/(1-t)}}
     grip([L+a*s,H+a*s],D,X=>split(X),z3+.175,.122)
     tap=X=>setCoord(split(X))
     const area=[['a² = '+fmt(a*a),B],['2ab = '+fmt(2*a*b),F],['b² = '+fmt(b*b),'#b04f0f']]
     if(show)area.forEach(([t,c],i)=>note(t,2.94,4.13-i*.819,c))
     txt(fmt(a),L+a*s/2,H-.208,43);txt(fmt(b),L+(a+b/2)*s,H-.208,43)
     txt(fmt(a),L-.246,H+a*s/2,43);txt(fmt(b),L-.246,H+(a+b/2)*s,43)
     banner('(a + b)² = a² + 2ab + b²','总面积 '+fmt((a+b)**2));break
    }
    case 'equation':{
     const left=a*x+b,right=q.c,T=3.059,slope=Math.atan2(left-right,right+left)*.47,side=2.384*cos(slope)
     const X=[-side,T-2.384*sin(slope)],Y=[side,T+2.384*sin(slope)]
     const bar=block(0,T,4.939,.162,'#587f9e',.366,.083,.048)
     bar.rotation.z=slope
     const edge=block(0,T,4.746,.054,'#eda143',.022,.458,.01);edge.rotation.z=slope
     kit.post(0,T,.249,.246,'#173d60',.356,36)
     kit.fillet(0,T,.216,.026,'#eda143',.606)
     kit.part('flange',[0,T,.59],1.14)
     arrow([0,T],[-.964*sin(slope),T+.964*cos(slope)],'#f86334',.021)
     kit.post(0,T,.146,.047,'#adc8de',.669,28)
     kit.post(0,T,.073,.061,D,.711,16)
     for(let [j,[u,v],t,c] of [[-1,X,fmt(left),B],[1,Y,fmt(right),A]]){
      kit.post(u,v,.179,.442,'#587f9e',.027)
      kit.post(u,v,.097,.063,c,.467)
      kit.part('dish',[u,v+.079,.002],1)
      const count=j<0?a:1
      for(let i=0;i<count;i++){
       let x=u+(i-(count-1)/2)*1.49/count
       const magnification=Math.min(1.143,1.589/count)
       kit.part('weight',[x,v+.266,.248],[magnification,1.123,magnification],c)
       kit.part('band',[x,v+.266,.248],[magnification,1.123,magnification])
      }
      note(t,u,v+1.161,c)
     }
     const slider=X=>({x:(X+3.15)*12/6.3})
     stroke([[-3.15,.882],[3.15,.882]],'#587f9e',.052,z1)
     for(let j=0;j<=12;j++)kit.post(-3.15+j*.525,.882,.034,.027,'#e9f1f7',z1+.046,8)
     grip([-3.15+x*6.3/12,.882],A,X=>slider(X))
     txt(0,-3.392,.882);txt(12,3.452,.882)
     const balance=()=>setCoord({x:(right-b)/a})
     areaHandle((X,Y)=>Y>1.27?.98:2,(X,Y,dx,dy)=>({x:x+(abs(dy)>abs(dx)?(X<0?-dy:dy):dx)*2}),balance)
     tap=X=>setCoord(slider(X))
     banner(mul(a)+'x'+term(b)+' = '+right,'x = '+fmt(x)+'　'+(left===right?'平衡':left>right?'左侧较重':'右侧较重'))
     break
    }
    case 'inequality':case 'numberLine':{
     const plus=id==='numberLine',M=plus?12:8,X=v=>v*3.52/M
     let Y=3.136
     stroke([[-3.744,Y],[3.744,Y]],D,.024,z1)
     for(let i=-M;i<=M;i++){
      line2([X(i),Y],[X(i),Y-.116],G,4.4);if(i%2===0)txt(fmt(i),X(i),Y-.3,43)
     }
     if(plus){
      machine.arm([0,Y+.47],[X(a),Y+.47],B,z2,.866)
      machine.arm([X(a),Y+.942],[X(a+b),Y+.942],A,z2,.866)
      kit.part('axisClamp',[0,Y+.47,z2],.63)
      kit.part('axisClamp',[X(a),Y+.942,z2],.63)
      for(let i of [0,a,a+b])line2([X(i),Y],[X(i),Y+.987],G,3,true)
      pin([X(a+b),Y],F,.113,z2)
      if(show){
       const gap=X(a/2)-X(a+b/2),shift=max(0,.503-abs(gap)/2)*(gap<=0?1:-1)
       note((a>=0?'+':'')+fmt(a),X(a/2)-shift,Y+1.548,B)
       note((b>=0?'+':'')+fmt(b),X(a+b/2)+shift,Y+1.548, A)
       note('合计 '+fmt(a+b),X(a+b),Y-1.062,F)
      }
      banner('从 0 出发，分两次移动',fmt(a)+term(b)+' = '+fmt(a+b))
      grab([X(a),Y+.47],x=>({a:x*M/3.52}))
      grab([X(a+b),Y+.942],x=>({b:x*M/3.52-a}))
      areaHandle((x,y)=>abs(y-Y-.47)/.203,(x,y)=>({a:x*M/3.52}),(x,y)=>setCoord({a:x*M/3.52}))
      tap=(u,v)=>setCoord({b:u*M/3.52-a})
     }else{
      const sign=a<0?(q.s+2)%4:q.s,op=['<','≤','>','≥'],L=q.c/a
      const valid=[x<L,x<=L,x>L,x>=L][sign]
      machine.arm([X(L),Y+.5],[sign<2?-3.765:3.765,Y+.5],B,z2,.823)
      if(sign%2)pin([X(L),Y+.5],B,.102,z2+.033)
      else{kit.post(X(L),Y+.5,.107,.044,'#f2fbff',z2+.046);ring(X(L),Y+.5,.115,B,z2+.096)}
      line2([X(L),Y],[X(L),Y+.5],D,3,true)
      kit.part('screwLever',[X(x),Y,z2-.11],.822)
      pin([X(x),Y],valid?F:A,.076,z2+.134)
      note('x = '+fmt(x)+'  '+(valid?'满足':'不满足'),X(x),Y-.977)
      banner(mul(a)+'x '+op[q.s]+' '+fmt(q.c),'x '+op[sign]+' '+(Number.isInteger(L)?fmt(L):fmt(q.c*Math.sign(a))+'/'+Math.abs(a)))
      grab([X(L),Y+.5],x=>({c:x*M*a/3.52}))
      tap=(u,v)=>setCoord({x:u*M/3.52})
     }
     break
    }
    case 'twoDice':{
     let count=0
     for(let i=1;i<=6;i++){
      machine.die(i,-2.041+(i-1)*.806,5.463,B)
      machine.die(i,-2.823,4.822-(i-1)*.681,A)
      for(let j=1;j<=6;j++){
       let s=i+j,pass=[s===q.sum,s>=q.sum,s<=q.sum][q.mode]
       if(pass)count++;
       let x=-2.041+(i-1)*.806,y=4.822-(j-1)*.681
       const cube=block(x,y,.726,.605,pass?F:'#ebf5f9',pass?.216+delta*.643:.082,.032,.055)
       cube.userData.pick=()=>params({sum:s})
       let face=sheet(T,115,91,.635,.499)
       face.paint(({write})=>write(s,57,46,52,pass?'#ffffff':ink,700,'center'))
       face.mesh.position.set(x,y,cube.position.z*2-.026)
       display.add(face.mesh)
      }
     }
     tap=(x,y)=>{
      const i=Math.round((x+2.041)/.806),j=Math.round((4.822-y)/.681)
      return i>=0&&i<6&&j>=0&&j<6&&setCoord({sum:i+j+2})
     }
     banner('点数和 '+['=','≥','≤'][q.mode]+' '+q.sum,'有利结果 '+count+' / 36')
     break
    }
    case 'vennExplorer':{
     kit.part('vennShelf',[0,3.156,0]);const A0=171,B0=171+q.dx,scale=.0174,X=x=>(x-247)*scale,Y=y=>3.118-(y-190)*scale
     for(const [px,pr,h,ink]of [[A0,108,z1,B],[B0,r,z2,A]]){
      const pane=add(new T.CylinderGeometry(pr*scale,pr*scale,.042,107),ink,h-.048,.143)
      pane.rotation.x=PI/2;pane.position.x=X(px);pane.position.y=Y(190)
      kit.fillet(X(px),Y(190),pr*scale,.049,ink,h,107)
     }
     let cnt=0
     for(let i=0;i<15;i++){
      const x=75+86*(i%5),y=130+60*Math.floor(i/5),a=hypot(x-A0,y-190)<=108,b=hypot(x-B0,y-190)<=r
      const on=[a&&b,a||b,a&&!b,!b][op];cnt+=+on
      const badge=kit.part('logicBead',[X(x),Y(y),z3+.022],1.197,on?F:'#cce1f0')
      machine.legend(String(i+1),X(x),Y(y),z3+.196,.292,.218,on?'#f9ffff':'#154164')
      badge.userData.lessonNote=['元素 '+(i+1),(a?'属于 A':'不属于 A')+'，'+(b?'属于 B':'不属于 B')+'。'+(on?'符合当前条件。':'不符合当前条件。')]
     }
     banner(['交集  A ∩ B','并集  A ∪ B','差集  A ∖ B','补集  ∁ᵤ B'][op],'选中 '+cnt+' 个元素')
     const mid=[X(B0),Y(190)],distance=q.dx
     kit.part('traveler',[mid[0],5.342,.168],.934)
     grab([mid[0],5.342],(_,__,dx)=>({dx:distance+dx/scale}))
     areaHandle((x,y)=>hypot(x-mid[0],y-mid[1])/(r*scale)+.109,(_,__,dx)=>({dx:distance+dx/scale}))
     if(show){txt('B',mid[0],5.074,45,'#bd4d01');txt('A',X(A0),1.117,45,B)}
     grip([mid[0],mid[1]-r*scale],F,(x,y)=>({r:hypot(x-mid[0],y-mid[1])/scale}))
     areaHandle((x,y)=>abs(hypot(x-mid[0],y-mid[1])-r*scale)/.137,(_,__,dx)=>({dx:distance+dx/scale}))
     tap=(x,y)=>setCoord({dx:x/scale+247-171});break
    }
    case 'frequency':{
     // Retain the entire trial path on the GPU. Playback only advances drawRange.
     let state=q.seed*12347+34159,count=0,series=[],counts=[]
     const ax=chart(0,N,0,1,N/5,.2,false,'n','f')
     const token=machine.coin()
     const tick=machine.tally()
     areaHandle((x,y)=>max(abs(x-2.907)/1.035,abs(y-3.389)/2.125),(_,__,dx,dy)=>({prob:q.prob+dy*.324}),()=>setCoord({seed:q.seed%50+1}))
     mapped(ax,(_,Y)=>({prob:Y}))
     if(show)grip(ax.xy(N*.78,q.prob),A,(_,y)=>({prob:ax.fromY(y)}))
     for(let i=1;i<=N;i++){
      state=(Math.imul(state,1664525)+1013904223)>>>0
      if(state/4294967296<q.prob)count++
      counts.push(count);series.push(ax.xy(i,count/i))
     }
     if(show)stroke([ax.xy(0,q.prob),ax.xy(N,q.prob)],A,.024,z1)
     const pts=[],idx=[]
     for(let j=0;j<N;j++){
      const [x,y]=series[j],[x0,y0]=series[max(j-1,0)],[x1,y1]=series[min(j+1,N-1)]
      const a=Math.atan2(y1-y0,x1-x0)
      for(let k=0;k<6;k++){
       const d=k*PI/3
       pts.push(x-.026*cos(d)*sin(a),y+.026*cos(d)*cos(a),.026*sin(d))
       if(j>0){const i=j*6+k,u=j*6+(k+1)%6;idx.push(i-6,u-6,i,i,u-6,u)}
      }
     }
     const geo=new T.BufferGeometry()
     geo.setAttribute('position',new T.Float32BufferAttribute(pts,3));geo.setIndex(idx);geo.computeVertexNormals()
     add(geo,B,z2)
     const point=pin(series[0],F,.085,z3)
     banner('正面概率 '+fmt(q.prob),'')
     let last=-1
     readout=t=>{
      const j=min(N,max(1,Math.round(N*t/8)))
      token.rotation.x=2*PI*t*1.25
      if(j===last)return;last=j
      tick(counts[j-1],j)
      geo.setDrawRange(0,(j-1)*36);point.position.set(...series[j-1],z3)
      banner('正面概率 '+fmt(q.prob),'频率 '+counts[j-1]+' / '+j+' ≈ '+fmt(counts[j-1]/j,4))
     }
     readout(time)
     break
    }
    case 'binomial':case 'statistics':case 'sequence':case 'sampleAtLeast':case 'geoSum':{
     let values=[],labels=[],accent=-1,percent=false,avg=null
     if(id==='binomial'){
      let coeff=1
      for(let j=0;j<=N;j++){values.push(100*coeff*q.q**j*(1-q.q)**(N-j));labels.push(j);coeff*=(N-j)/(j+1)}
      banner('成功次数 k = '+k,'P(X = '+k+') = '+fmt(values[k]??0,3)+'%')
      percent=true;accent=k
     }else if(id==='statistics'){
      values=[a,b,q.c,d];labels=['A','B','C','D'];avg=(a+b+q.c+d)/4
      banner('四组观测值','平均数 '+fmt(avg))
     }else if(id==='sequence'){
      for(let j=0;j<8;j++){values.push(q.q?a*d**j:a+j*d);labels.push(j+1)}
      banner(q.q?'等比数列':'等差数列','前 '+n+' 项和 '+fmt(values.slice(0,n).reduce((v,u)=>v+u,0),4))
      accent=n-1
     }else{
      percent=id==='sampleAtLeast'
      for(let i=1;i<=(percent?16:11);i++){labels.push(i);values.push(percent?100*(1-(1-k/100)**i):k===1?i:(1-k**i)/(1-k))}
      accent=a-1
      banner(percent?'至少一次成功   ·   n = '+a:'等比数列   ·   公比 '+fmt(k),percent?'概率 '+fmt(values[accent],3)+'%':'S'+String(a).replace(/[0-9]/g,d=>'₀₁₂₃₄₅₆₇₈₉'[+d])+' = '+fmt(values[accent],4))
     }
     const stride=6.692/values.length,base=min(0,...values),cap=id==='statistics'?20:id==='sampleAtLeast'?100:max(1,...values),Y=y=>1.41+(base<0?.544:0)+(y-base)*(base<0?2.928:3.47)/(cap-base)
     const index=x=>min(values.length-1,max(0,Math.floor((x+3.346)/stride)))
     const select=(x,y)=>{
      const j=index(x)
      if(id==='statistics')return {['abcd'[j]]:20*(y-1.41)/3.47}
      if(id==='sequence')return {n:j+1}
      if(id==='binomial')return {k:j}
      return {a:j+1}
     }
     tap=(x,y)=>setCoord(select(x,y))
     for(const sign of [-1,1]){
       const xx=3.619*sign
       const span=Y(cap)-1.41
       kit.part('datumPost',[xx,1.338,-.037],[.739,span/3.47,1])
       if(show&&avg!==null)kit.part('meanRider',[xx,Y(avg),.768],.737)
     }
     if(base<0){
      stroke([[-3.629,Y(0)],[3.629,Y(0)]],G,.017,.827)
      stroke([[-3.614,Y(0)],[3.614,Y(0)]],'#8ab0cc',.033,-.037)
     }
     else line2([-3.537,Y(0)],[3.537,Y(0)],G,4.4)
     for(let [j,value] of values.entries()){
      let x=-3.346+(j+.5)*stride,y=Y(value),z=Y(0)
      const width=min(.908,stride*.682),col=j===accent?A:id==='sequence'&&j>accent?C:value<0?P:id==='statistics'?[B,F,A,P][j]:B
      const height=abs(y-z),thickness=min(width,.533)+(j===accent?.166:.076)+delta
      let o=block(x,(y+z)/2,width,max(.029,height),col,thickness,.039,.026)
      if(base!==0)stroke([[x,1.386],[x,Y(0)]],'#94b4c9',.013,-.037);else kit.part('countCollar',[x,z-.063,.039+thickness*.5],[width*1.116,.688,thickness*1.089])
      if(height>.222){
        const top=kit.part('countEdge',[x,y+(value<0?.086:-.086),.039+thickness*.5],[width*1.099,.796,thickness*1.111])
        if(value<0)top.rotation.x=PI
      }
      if(height>.087){
       block(x,y+(value<0?.039:-.039),width+.017,.078,new T.Color(col).multiplyScalar(1.321).getHex(),thickness+.022,.035,.02)
       block(x-width*.355,(y+z)/2,.019,height*.849,new T.Color(col).multiplyScalar(1.443).getHex(),.009,thickness+.04,.004)
      }
      if(id==='statistics'){
       const key='abcd'[j]
       grip([x,y],A,(_,y)=>({[key]:20*(y-1.41)/3.47}),thickness+.119,.092)
       areaHandle((X,Y)=>abs(X-x)<stride/2?.974:2,(_,__,dx,dy)=>({[key]:value+20*dy/3.47}),(X,Y)=>setCoord(select(X,Y)))
      }
      if(id==='binomial')o.userData.pick=()=>params({k:j})
      if(['sampleAtLeast','geoSum'].includes(id))o.userData.pick=()=>params({a:j+1})
      const axisFace=sheet(T,128,86,Math.min(stride*.74,.528),Math.min(.277,stride*.511))
      axisFace.paint(({write})=>write(labels[j],64,45,63,D,780,'center',sans,103))
      axisFace.mesh.position.set(x,1.065,.708)
      display.add(axisFace.mesh)
      if(show&&(values.length<=9||j===accent||j===values.length-1)){
       const top=sheet(T,238,96,Math.min(stride*(values.length>9?1.081:.978),1.019),.364)
       top.paint(({write})=>write(((abs(value)<.05&&value!==0)?(percent?'<0.1':fmt(value,4)):fmt(value,values.length<=4?2:1))+(percent?'%':''),119,49,59,G,730,'center',sans,221))
       top.mesh.position.set(x,value<0?y-.261:max(1.84,y+(id==='statistics'?.377:.263)),thickness+.069)
       top.mesh.userData.noFit=true;display.add(top.mesh)
      }
     }
     if(show&&avg!==null){
      stroke([[-3.607,Y(avg)],[3.607,Y(avg)]],'#db5e18',.031,.833+delta)
      const sorted=[...values].sort((a,b)=>a-b)
      const median=(sorted[1]+sorted[2])/2
      banner('均值 '+fmt(avg)+'   ·   中位数 '+fmt(median),'方差 '+fmt(values.reduce((a,b)=>a+(b-avg)**2,0)/4,4))
     }
     break
    }
   }
  })
 }

 const actions=[{name:'切换示例',run:()=>{let k=m.presets.findIndex(([n,r])=>Object.entries(r).every(([key,v])=>q[key]===v));alt=((k<0?alt:k)+1)%m.presets.length;params({...m.presets[alt][1]})}},...rig.actions]
 if(['forms','dial','drafting'].includes(rig.type))actions.push({name:rig.paper?'隐藏网格':'分层查看',run:el=>{
  if(rig.paper){grid=!grid;if(el)el.textContent=grid?'隐藏网格':'显示网格'}
  else{expanded=!expanded;if(el)el.textContent=expanded?'合拢':'分层查看'}
  draw()
 }})
 if(id==='derivativeSlope')actions.unshift({name:'查看导函数',run:el=>{
  originalFunction=!originalFunction
  if(el){el.textContent=originalFunction?'查看导函数':'查看原函数';el.setAttribute('aria-pressed',String(!originalFunction))}
  draw()
 }})
 const hint=({derivativeSlope:'拖动蓝点看切线 · 橙色标出原函数递减段',quadratic:'拖动橙点平移，紫点调开口',linear:'拖动橙点改截距，紫点改斜率',linearSystem:'上下拖动蓝线或橙线',vectorParallelogram:'拖向量头或两侧滑块，绿色表示和向量',complexRotation:'拖箭头转动 · 点左旋钮切换变换',inscribed:'拖动圆周上的 A、B 或 P',equation:'拖动滑块试值，点天平调平',sequence:'点按或滑过柱形选择项数',twoDice:'点按方格，滑动改变点数和',statistics:'上下拖动柱顶改变数据',vennExplorer:'拖橙圈或上方滑块移动，拖底部绿点调半径',frequency:'点硬币换样本 · 竖拖调正面概率 · 播放看累计频率',pythagoras:'横拖蓝点，竖拖绿点',tangent:'拖动蓝点或橙点观察斜率'})[id]||'点按或拖动图形改变参数'
 rig.instruction(hint)
 return {
  get view(){alignMarks();return rig.view},beforeFit:alignMarks,center:rig.center,extent:rig.extent,fit:rig.type==='drafting'?1.002:rig.type==='beams'?1.029:.984,actions,hint,
  update(next,t=0,visible=true){
   q=next;show=visible;time=t
   const sig=JSON.stringify(q)+visible
   if(sig===signature){readout?.(t);return}signature=sig;draw()
  },
  dispose(){rig.dispose();for(let col of colors.values())col.dispose()}
 }
}


import locations from './locations.json'
import {speak,practiceSign} from './speakers.js'
import {scenePin,turnFor} from '../src/pins.js'
async function listenScene({T,id,m,p,area,load,root,label,params,focus,explain,cue,refresh,quietSigns=false}){
 const obj=await load(id+'.glb');root.add(obj);daylight(obj,.897)
 const set=locations[id]
 const shadow=cast(T,root)
 shadow(9.45,6.88,-.391,.11,-.12,.34)
 for(const row of set.shadows||[])shadow(...row)
 let q=p
 const n=m.artRows.length,anchors=[new T.Box3(),new T.Box3()]
 const jump=to=>cue(turnFor(to,q.line,n))
 obj.updateWorldMatrix(true,true)
 const gestures=speak(T,obj,area,m),main=area.closest('main')
 const panels=[],timed=obj.getObjectByName(id+'_cue3_timetable'),badge=obj.getObjectByName(id+'_cue3_listening')
 let masked
 for(const [i,[x,y,z,w,h,title,color='#236051',ink='#fff1c8',angle=0,dest=0]] of set.signs.entries()){
  const width=1024,ht=Math.round(width*h/w),banner=sheet(T,width,ht,w,h)
  const paint=text=>banner.paint(({box,write})=>{
   box(0,0,width,ht,ht*.145,color);box(8,8,width-16,ht-16,ht*.121,ink);box(12,12,width-24,ht-24,ht*.102,color)
   write(text,width/2,ht*.51,ht*.57,ink,760,'center',sans,width*.89)
  })
  const exercise=practiceSign(id,i)
  if(exercise)panels.push(hide=>paint(hide?exercise:title))
  else paint(title)
  banner.mesh.position.set(x,y,z);banner.mesh.rotation.y=angle;banner.mesh.userData.pick=()=>cue(dest);root.add(banner.mesh)
 }
 obj.traverse(item=>{
  if(!item.isMesh)return
  const name=item.name+' '+item.parent?.name
  if(/_host|_guest/.test(name)){
   const role=name.includes('_host')?0:1
   anchors[role].expandByObject(item)
   item.userData.pick=()=>jump(role)
   item.userData.tip='听 '+active(role)+' · '+m.dialog.roles[role]
   return
  }
  const k=/_cue([0-5])/.exec(name)
  if(k){item.userData.pick=()=>cue(+k[1]);item.userData.tip='听第 '+(+k[1]+1)+' 句'}
  else if(!/_base|_floor|_wall|_roof/.test(name)){item.userData.pick=()=>cue((q.line+1)%n);item.userData.tip='听下一句'}
 })
 function active(i){return i?'B':'A'}
 const heads=anchors.map((b,i)=>{
  if(b.isEmpty())throw Error('英语人物缺失 '+id+'/'+i)
  const center=b.getCenter(new T.Vector3())
  shadow(1.68,1.06,b.min.y+.018,center.x,center.z,.42)
  center.y=b.max.y+.368
  const tag=label(active(i),center);scenePin(tag.element,m,i)
  tag.userData.pick=()=>jump(i);return tag
 })
 return {...gestures,view:set.view||[id==='teaOrder'||id==='library'?-.29:.36,.438,1],fit:.924*(set.fit||1.03),hint:'点角色听对话',update(next){
  const covering=quietSigns||main.classList.contains('earOpen')
  if(masked!==covering){
   for(const draw of panels)draw(covering)
   if(timed)timed.visible=!covering
   if(badge)badge.visible=covering
   masked=covering
  }
  q=next;heads.forEach((tag,i)=>tag.element.classList.toggle('on',q.line%2===i))
 }}
}

import {storyMotion} from './tableau.js'
import {localSky} from './inklight.js'
async function readingScene({T,id,m,p,load,root,label,area,params,base,cue,refresh}){
 const set=m.readingSet,content=await load(id+'.glb'),task=!!m.artTasks
 root.add(content);daylight(content,set.season==='snow'?.771:.849)
 const shade=cast(T,root)
 for(const args of set.shadows||[])shade(...args)
 // Local warm light makes lamps and reflected fires stand out without any image backdrop.
 const weather=localSky(T,root,content,id,set)
 const practicals={
  springRain:[[.795,1.248,.954,4.2,2.27]],
  riceNight:[[1.563,.97,.432,2.8,2.39],[2.951,.9,.124,1.637,1.56]],
  springVillage:[[1.201,1.231,-.158,1.67,1.84]],
  moonCourt:[[-3.295,1.282,.135,2.79,2.184],[-1.27,1.274,.123,2.64,2.181]],
  night:[[-1.866,1.061,1.654,4.57,3.15],[1.95,1.57,.103,2.877,2.57]],
  paperBoat:[[-1.36,3.031,.182,5.7,3.97],[2.102,1.231,1.297,1.817,1.51]],
  classroom:[[-3.243,3.092,-.62,3.45,3.072],[2.033,2.407,-.569,2.361,2.622]],
  umbrella:[[-3.37,2.691,-.303,2.736,2.539]]
 }
 const glows=practicals[id]||[],lights=[]
 if(glows.length){
  const canvas=document.createElement('canvas');canvas.width=canvas.height=128
  const c=canvas.getContext('2d'),g=c.createRadialGradient(64,64,1,64,64,64)
  g.addColorStop(0,'#ffffee');g.addColorStop(.176,'#ffd369bc');g.addColorStop(.412,'#ff9e3447');g.addColorStop(1,'#f8952100')
  c.fillStyle=g;c.fillRect(0,0,128,128)
  const texture=new T.CanvasTexture(canvas);texture.colorSpace=T.SRGBColorSpace
  for(const [x,y,z,brightness,extent] of glows){
   const o=new T.PointLight(0xffb84d,brightness,extent,1.604)
   o.position.set(x,y,z+.212);root.add(o)
   const halo=new T.Sprite(new T.SpriteMaterial({map:texture,depthWrite:false,transparent:true,opacity:.625,blending:T.AdditiveBlending}))
   halo.scale.setScalar(extent*.575);halo.userData.noFit=true;halo.position.copy(o.position);halo.position.z+=.084;root.add(halo);lights.push({o,halo,brightness})
  }
 }
 const owner=area.closest('.vWorld')
 owner.dataset.poetry=set.season
 let q=p,last=-1,ship=null
 const choose=i=>cue(base.material?(i%m.artRows.length):i)
 const current=()=>task?q.variant:q.line
 content.traverse(o=>{
  if(!o.isMesh)return
  const key=(o.name+' '+o.parent?.name)
  const part=/_cue([0-9]+)/.exec(key)
  if(!part){
   if(/_lake|_wall|_floor|_plinth|_cliffs/.test(key))o.userData.pick=()=>choose((current()+1)%(task?m.artTasks.length:m.artRows.length))
   return
  }
  const i=+part[1]
  if(/boat/.test(key)&&set.sail)ship=o
  const flip=Object.entries(set.toggle||{}).find(([tag])=>key.includes(tag))?.[1]
  o.userData.pick=()=>{
   if(id==='typeCase'&&motion.liftPiece(o.name)){refresh();if(current()===1)return}
   choose(flip?(current()===flip[1]?flip[0]:flip[1]):i)
  }
  o.userData.tip=base.material?'切换语句':(set.pins[i]?.[0]||'')+' · 第 '+(i+1)+(task?' 题':' 句')
 })
 const cues=base.material?[]:set.pins.map(([name,x,y,z],i)=>{
  const o=label(name,[x,y,z],{ink:true});o.guide.style.setProperty("--marker","#af452c");scenePin(o.element,m,i)
  o.userData.pick=()=>choose(i)
  if(ship&&ship.name.includes('_cue'+i+'boat'))ship.add(o)
  if(id==='paperBoat'&&i===2)o.userData.downward=true
  if(id==='peachStone'&&i>=2){
    const make=(parent,x,y,z)=>{
     const dot=new T.Object3D();parent.add(dot);dot.position.set(x,y,z);return dot
    }
    o.userData.aim=[-1,1].map(d=>i===2?
     make(content.getObjectByName(id+'_cue2sash'+(d<0?0:4)),-.912,2.294,-d*.921):
     make(content,1.031,1.988,-.726*d))
    o.userData.nearest=true
  }
  return o
 })
 const calm=matchMedia('(prefers-reduced-motion:reduce)').matches
 const motion=storyMotion(T,content,id,set,cues,owner,area,calm)
 const snow=set.fall?.[0]==='snow',petals=set.fall?.[0]==='petal',seed=set.fall?.[0]==='seed',rain=set.fall?.[0]==='rain'
 let flakes,cloud,wind,angle=0,still=true,elapsed=0
 const from=new T.Vector3(),to=new T.Vector3()
 if(set.fall){
  const total=set.fall[1]
  const geometry=new T.SphereGeometry(1,6,4)
  const tint=new T.MeshStandardMaterial({color:snow?'#ffffff':petals?'#ff7190':seed?'#fff7de':rain?'#80a9c6':set.fall[0]==='maple'?'#dc5823':set.fall[0]==='osmanthus'?'#ffcc45':'#aabc4b',roughness:.52})
  flakes=new T.InstancedMesh(geometry,tint,total);flakes.count=total;flakes.userData.noFit=true;flakes.frustumCulled=false;root.add(flakes)
  cloud=Array.from({length:total},(_,j)=>[Math.sin(j*7.87)*3.155,Math.cos(j*3.1237)*1.832,(j*.618) %1,.52+(j*.347)%1])
  wind=new T.Object3D()
 }
 function tick(time,dt){
  motion.tick(dt)
  if(weather.dynamic&&area.dataset.still!=='true')weather.tick(dt)
  if(ship&&!still){
   elapsed+=dt;const t=Math.min(1,elapsed/1.12)
   ship.position.lerpVectors(from,to,t*t*(3-2*t));ship.position.y=Math.sin(t*Math.PI)*.042
   still=t===1
  }
  if(flakes?.visible&&area.dataset.still!=='true'){
   angle+=dt
   for(let j=0;j<cloud.length;j++){
    const [x,z,phase,v]=cloud[j],a=angle*(rain?5:seed?.48:snow?.86:1.31)
    const f=(phase+.112*v*a)%1
    wind.position.set(seed?-3.84+7.72*f:x+(rain?.34*(1-f):Math.sin(a+j)*.334),seed?2.756-f*.846+Math.cos(phase*11.3+a)*.53:3.96*(1-f)+.089,z+Math.cos(a*.58+j)*.138)
    wind.scale.setScalar((rain?.011:snow?.023:petals?.044:.037)*v*Math.min(1,f*9,(1-f)*9))
    if(!snow){wind.scale.y*=rain?9:.53;wind.scale.z*=.397;wind.rotation.set(rain?0:a+j,rain?0:a*.819+j,rain?-.173:a+j*.7)}
    wind.updateMatrix();flakes.setMatrixAt(j,wind.matrix)
   }
   flakes.instanceMatrix.needsUpdate=true
  }
 }
 if(calm&&flakes)tick(0,0)
 const run=()=>motion.running()||!calm&&(((!!flakes?.visible||weather.dynamic)&&area.dataset.still!=='true')||!still)
 const exposure=v=>{area.dataset.still=String(v);refresh()}
 return {view:set.view,fit:set.fit||1.024,hint:set.hint||'',extent:set.extent,activePins:motion.animated||!!ship,...(set.fall||set.sail||weather.dynamic||motion.animated?{tick,running:run,interval:.04}:{}),
  update(next){
   q=next;const index=current()
   if(index===last)return
   motion.set(index)
   if(id==='paperBoat'){
    const evening=index===2
    const bulbs=[evening?.183:1,index===3?1.684:0]
    lights.forEach(({o,halo,brightness},i)=>{
      o.intensity=brightness*bulbs[i]
      halo.material.opacity=Math.min(.859,.64*bulbs[i])
    })
    owner.dataset.poetry=evening?'night':'dusk'
    const guest=content.getObjectByName(id+'_cue2tenant')
    if(guest?.isMesh){
     if(!guest.userData.sepColor){guest.material=guest.material.clone();guest.userData.sepColor=true}
     guest.material.color.set(evening?'#879fc0':'#ffffff')
    }
   }
   if(id==='riceNight'&&flakes)flakes.visible=index===2
   cues.forEach((el,i)=>el.element.classList.toggle('selected',index===i))
   if(id==='springRain'&&flakes){
    const day=weather.daylight(index)
    flakes.visible=!day;owner.dataset.poetry=day?'peach':'night'
    const dark=content.getObjectByName(id+'_cue1clouds')
    if(dark)dark.visible=!day
   }
   if(ship){
    const [dx,dz]=set.sail[base.material?0:index]||[0,0]
    to.set(dx,0,dz);from.copy(ship.position)
    if(calm||last<0){ship.position.copy(to);still=true}else{elapsed=0;still=false}
   }
   last=index
  },exposure}
}

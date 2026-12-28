// Topographic sections are sampled at the same stations as the numerical
// lesson. Only the land outside the survey line has illustrative roughness.
import {casework,ink,sea,blue,orange,fmt,chart} from './cabinet.js'
import {transect,seed,noise} from './landscape.js'
import {track} from './district.js'
const {PI,max,min,sin,cos,abs,exp,round,ceil,floor,sqrt,atan}=Math,F=2*PI
const row=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const limit=(n,a=0,b=1)=>max(a,min(b,n))
const lerp=(a,b,t)=>a+(b-a)*t
export function sheet(c,b,nx,ny,parent,options={}){
 const {T}=c
 const shape=new T.BufferGeometry(),ix=[]
 const count=(nx+1)*(ny+1)
 const pos=new T.BufferAttribute(new Float32Array(count*3),3)
 const rgb=new T.BufferAttribute(new Float32Array(count*3),3)
 for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){
    const q=i+j*(nx+1),v=q+nx+1
    ix.push(q,v,q+1,q+1,v,v+1)
 }
 shape.setIndex(ix)
 shape.setAttribute('position',pos);shape.setAttribute('color',rgb)
 const object=b.mesh(shape,0xffffff,0,0,0,parent,{side:T.DoubleSide,vertexColors:true,roughness:.734,...options})
 object.material.userData.kind=object.material.roughness>.6?'rock':'resin'
 const color=new T.Color()
 const rebuild=fn=>{
   for(let y=0;y<=ny;y++)for(let x=0;x<=nx;x++){
      const k=y*(1+nx)+x
      const [a,h,d,t,s=1]=fn(x/nx,y/ny,x,y)
      color.set(t).multiplyScalar(s)
      rgb.setXYZ(k,color.r,color.g,color.b)
      pos.setXYZ(k,a,h,d)
   }
   pos.needsUpdate=rgb.needsUpdate=true
   shape.computeVertexNormals();shape.computeBoundingSphere();shape.computeBoundingBox()
   return object
 }
 return Object.assign(object,{rebuild})
}
export function courseLine(c,b,n,parent,radius=.018,color=0xf78929){
 const {T}=c
 const geom=new T.BufferGeometry(),pts=new T.BufferAttribute(new Float32Array((n+1)*18),3)
 const faces=[]
 for(let i=0;i<n;i++)for(let j=0;j<6;j++){
    const a=i*6+j,k=i*6+(j+1)%6
    faces.push(a,k,k+6,a,k+6,a+6)
 }
 geom.setIndex(faces);geom.setAttribute('position',pts)
 const ob=b.mesh(geom,color,0,0,0,parent,{side:T.DoubleSide,roughness:.42,emissive:color,emissiveIntensity:.117})
 const v=b.vec(),w=b.vec(),d=b.vec(),u=b.vec()
 ob.rebuild=fn=>{
    for(let i=0;i<=n;i++){
       const point=fn(i/n)
       d.fromArray(fn(min(1,(i+.5)/n))).sub(v.fromArray(fn(max(0,(i-.5)/n)))).normalize()
       u.set(0,1,0)
       if(abs(d.y)>.964)u.set(0,0,1)
       v.crossVectors(d,u).normalize();w.crossVectors(v,d).normalize()
       for(let j=0;j<6;j++){
          const a=j*PI/3
          u.fromArray(point).addScaledVector(v,radius*cos(a)).addScaledVector(w,radius*sin(a))
          pts.setXYZ(i*6+j,u.x,u.y,u.z)
       }
    }
    pts.needsUpdate=true;geom.computeVertexNormals();geom.computeBoundingSphere();geom.computeBoundingBox()
    return ob
 }
 return ob
}
export async function contours(c){
 const {T,id,root,on,next,apply,focus}=c
 const b=await casework(c,'expedition fieldMeter')
 const {piece,series,pin,change,ball,rod,segment,group}=b
 const base=piece('trailBase')
 const hill=sheet(c,b,212,96,root)
 const lines=row(11,i=>courseLine(c,b,206,root,.014,0x704327))
 const hike=piece('ranger',0,0,0,.676)
 const flag=piece('milestone',0,0,0,.647)
 flag.material.side=T.DoubleSide
 const peg=ball(.079,0xff5815,0,.13,0)
 const slopes=[-1,1].map(k=>{
   const tag=pin('',[k*2.778,.349,1.91],root,k===1?orange:sea)
   const path=rod([0,0,0],[1,1,0],.023,0xfff4c7,root,{emissive:0x554423})
   on(tag,()=>next('type'))
   return {tag,path}
 })
 const height=pin('',[0,1.653,0],root,blue)
 const peak=pin('600 m',[0,3.41,0],root,ink)
 const station=pin('',[0,-.452,2.666],root,ink)
 const gradient=[0x488547,0x91ac46,0xb3bc62,0xd4b159,0xc68147,0xa86238,0xedc380].map(x=>new T.Color(x))
 const pigment=new T.Color()
 const forest=series('larch',92),rocks=series('boulder',39),lower=series('moss',78)
 const extra=series('larch',36),huts=series('cabin',4)
 for(const [x,z] of [[-3.52,1.027],[-3.129,1.454],[3.568,-1.161],[3.102,-1.637]]){
   huts.addPart(x,.034,z,.339,.09)
   for(let i=0;i<7;i++)extra.addPart(x+.306*cos(i*1.41),.033,z+sin(i*1.41)*.295,.235+.072*sin(i),i)
 }
 extra.build();huts.build()
 track(c,[extra,huts],{left:-3.871,right:3.871,ground:.03,select:f=>apply({x:2800*f})})
 const left=-3.871,right=3.871
 const top=2.486,H=u=>.028+u*top,project=x=>left+(right-left)*x/2800
 let dx=0,prior=-1,current,interval
 function slope(u,a,lift=0){
    const k=sin(a),r=(1-u)*(1+(.057*sin(a*6+u*5)+.083*cos(3*a)-.044*cos(8*a)+.013*cos(18*a))*k*k)
    return [dx*u+right*r*cos(a),H(u)+lift,1.928*r*k]
 }
 const rebuild=()=>{
   hill.rebuild((a,u)=>{
     const t=min(5.999,u*6),j=floor(t)
     const position=slope(u,F*a)
     const [x,y,z]=position
     const value=.974+noise(5*x,6*z)*.139+.092*noise(28*x,36*z)+.032*cos(9*y+2.6*sin(x*5)+1.1*z)
     return [...position,pigment.copy(gradient[j]).lerp(gradient[j+1],t-j),value]
   })
   forest.count=rocks.count=lower.count=0
   const rand=seed(71119)
   for(let i=0;i<171;i++){
      const a=F*rand(),u=.027+rand()**2*.727,[x,y,z]=slope(u,a,-.045)
      if(abs(z)<.361||sin(a)>.83&&u>.255||abs(u*12-round(u*12))<.196)continue
      const batch=u>.489?rocks:rand()<.552?forest:lower
      batch.addPart(x,y,z,(u>.489?.299:.187)+rand()*.238,rand()*F)
   }
   for(const x of [forest,rocks,lower])x.build()
   slopes.forEach(({path},i)=>segment(path,[i?right:left,.089,0],[dx,H(1)+.062,0]))
   flag.position.set(dx,H(1),0)
 }
 const toStep=()=>next('step')
 const select=f=>apply({x:2800*f})
 track(c,[base],{left,right,ground:.028,select})
 // Rotating the terrain is still possible by dragging from anywhere on it
 // except the movable surveyor, the ruler and the trail.
 on([hill,forest,lower,rocks,lines,slopes.map(x=>x.path)],(p,q)=>q?select((q.x-left)/(right-left)):false)
 track(c,[hike,peg],{left,right,select,read:()=>current.x/2800,ground:.721})
 on([flag,peak],()=>next('type'))
 on([hike,height,peg,station],toStep)
 return {dragAnchors:[hike,peg],handleRadius:24,view:[.168,.951,1],fit:1.087,center:[0,.912,.163],extent:[[-4.291,-.564,2.593],[4.286,3.402,-.108]],
   hint:'拖测量员或点山坡读海拔，点旗换坡形。等高线不改变山体',
   actions:[{name:'切换等高距',run:toStep},{name:'比较两坡',run:()=>next('type')}],
   update(p,t,s){
      current=p
      const xpeak=1400+[0,485,-485][p.type]
      dx=project(xpeak)
      if(prior!==p.type)rebuild()
      if(prior!==p.type||interval!==p.step){
         lines.forEach((o,j)=>{
            const u=(j+1)*p.step/600
            o.visible=u<1
            if(o.visible)o.rebuild(a=>slope(u,F*a,.012))
         })
         interval=p.step;prior=p.type
      }
      const x=project(p.x),u=p.x<xpeak?p.x/xpeak:(2800-p.x)/(2800-xpeak)
      hike.position.set(x,H(u)+.049,.016)
      hike.rotation.y=x<dx?.24:PI-.24
      peg.position.set(x,H(u)+.081,.104)
      const close=abs(x-dx)<.586
      flag.visible=peak.visible=!close
      const y=H(u)+.938
      change(height,round(600*u)+' m',true,[x,y,0])
      change(peak,'山顶 600 m',s&&!close&&abs(x-dx)>1.196,[dx,3.491,.002])
      slopes.forEach(({tag,path},i)=>{
         change(tag,(i?'东坡  ':'西坡  ')+fmt(60000/(i?2800-xpeak:xpeak),1)+'%',s)
         path.visible=s
      })
      change(station,'距西侧山脚  '+p.x+' m    ·    等高距  '+p.step+' m',true)
   }}
}


 const knots=[[0,4300],[3,4650],[5,4480],[9,4570],[11,5120],[13,4400],[17,4500],[20,4320],[22,4420],[25,4250],[28,5090],[30,3630],[33,5700],[35,2780],[37,4210],[39,2380],[41,2830],[43,1010],[45,640],[48,570],[49,720],[51,480],[53,585],[56,380],[58,790],[60,570],[62,1140],[63,710],[66,1260],[68,1750],[70,880],[72,1060],[75,160],[78,78],[80,120],[83,42],[85,76],[88,31],[91,62],[95,20],[98,15],[100,4]];
 const northProfile=knots.map(([x,z])=>[x,x<=25?z:x>=75?Math.round(z*.8):({28:4950,30:4350,33:5500,35:3850,37:4100,39:2910,41:2350,43:1860,45:1670,48:1700,49:1290,51:1690,53:1630,56:1090,58:1480,60:1290,62:1370,63:980,66:1570,68:2140,70:1240,72:870})[x]]);


export async function routes(c){
 const {id,T,root,on,next,apply,m}=c
 const b=await casework(c,'expedition fieldMeter')
 const {series,box,piece,rod,ball,pin,change,segment,imageSurface,cursor}=b
 const china=id==='chinaSteps'
 const profiles=[[100,210,400,670,780,570,320,150,230,430,530],[650,580,450,290,140,100,130,210,350,540,640],[230,260,275,260,250,240,220,180,155,125,90]]
 const defs=china?[knots,northProfile]:profiles.map(d=>d.map((z,i)=>[i*10,z]))
 const regions=defs.map(path=>transect(c,path,china))
 const unit=1.937,left=-2.17*unit,right=-left,height=unit*(china?6000/3300:800/472)
 const X=n=>lerp(left,right,n/100)
 const foot=box(8.619,.53,3.932,0x26475b,0,-.294,0)
 const base=box(8.854,.056,4.087,0xddac54,0,-.034,0)
 const out=box(8.707,.115,3.991,0x2c6977,0,-.564,0)
 const plate=box(8.703,.581,.128,0x254e65,0,-.281,1.994)
 const face=imageSurface(8.688,.608,0,-.28,2.063,root,1676)
 const ticks=imageSurface(9.588,height+.693,-.458,height*.5,1.952,root,1604)
 const forest=series('larch',207),groves=series('bushes',67),rocks=series('boulder',88),village=series('camp',4)
 const explorer=piece('ranger',0,0,0,.684)
 const knot=ball(.094,0xe35e15,0,0,0,root,{emissive:0x89300b})
 const label=pin('',[0,1,0],root,ink)
 const drop=rod([0,0,0],[1,1,1],.018,0xff6727,root,{emissive:0x682e00})
 const projection=rod([0,0,0],[1,1,1],.023,0xff9f22,root,{emissive:0x603211})
 const needle=box(.043,.114,.048,0xffbe29,0,-.095,2.098)
 const axis=pin('',[-4.379,height+.548,.322],root,blue)
 const skin=box(.034,height,.036,0x3d6173,left-.153,height*.5,1.917)
 const phase=pin('',[0,-.911,2.001],root,sea)
 const crossings=china?[33,68].map(n=>rod([X(n),0,1.966],[X(n),2,1.966],.021,0xe07d2f)):null
 let last='',xi
 const choose=()=>next(china?'route':'s')
 const select=f=>apply(china?{site:f*100}:{x:f*10})
 cursor(face.face,q=>select(limit((q.x-left)/(right-left))))
 on([foot,base,out,plate,regions,forest,groves,rocks,village],(p,q)=>q?select((q.x-left)/(right-left)):false)
 const adjust=()=>china?choose():next('zoom')
 on([axis,skin],adjust)
 cursor(ticks.face,q=>q.x<left+.471?adjust():select(limit((q.x-.458-left)/(right-left))))
 track(c,[explorer,knot,drop,projection,needle],{left,right,ground:.142,select,read:()=>xi/100})
 on([label,explorer,knot,phase],choose)
 if(crossings)crossings.forEach((o,i)=>on(o,()=>select([.33,.68][i])))
 const axisPaint=(maximum,show)=>{
   ticks.paint(({text,line,rect})=>{
     rect(left+.042,0,.633,height+.352,.052,'#f8fcfff3')
     const steps=china?6:4
     for(let j=0;j<=steps;j++){
        const y=j*height/steps-height/2
        text(String(j*maximum/steps),left+.239,y,.188,'#204561','right',640,.554)
        line([left+.316,y],[left+.459,y],ink,.024)
        if(j&&(!china||show))for(let i=0;i<68;i++){
          const x=left+.473+(right-left)*i/68
          line([x,y],[x+.054,y],'#31566c63',.012)
        }
     }
   })
   face.paint(({text,line,rect})=>{
      if(china&&show){
        const parts=[0,33,68,100]
        for(let i=0;i<3;i++){
           const a=X(parts[i]),d=X(parts[i+1]),x=(a+d)/2
           rect(x,.009,d-a-.046,.396,.064,['#965132','#875d1b','#057767'][i])
           text(['第一级阶梯','第二级阶梯','第三级阶梯'][i],x,0,.218,'#fff')
        }
      }else for(let i=0;i<=10;i++){
         const x=X(i*10)
         line([x,.103],[x,.209],'#ffda88',.023)
         text(String(i*(china?10:1))+(china?'%':''),x,.011,china?.174:.217,'#fff',i===10?'right':i===0?'left':'center')
      }
   })
 }
 const feel=(i,amplitude)=>{
    const region=regions[i],rand=seed(china?273:147)
    const Y=(x,z)=>region.sample(x/unit,z/unit)*unit*amplitude
    const viable=(x,z,r)=>max(abs(Y(x,z)-Y(x+r,z)),abs(Y(x,z)-Y(x-r,z)))
    const models=[forest,groves,village,rocks]
    for(const o of models)o.count=0
    for(let j=0;j<395;j++){
       const x=(rand()-.5)*8.201,z=(rand()-.5)*3.436
       if(abs(z-.642)<.247)continue
       const y=Y(x,z)
       if(y/amplitude>2.638||viable(x,z,.111)/amplitude>.128)continue
       const rack=y/amplitude>1.359||rand()>.844?rocks:rand()>.808?groves:forest
       if(rack.count<rack.instanceMatrix.count)rack.addPart(x,y-.032,z,.157+.164*rand(),rand()*F)
    }
    for(const v of (china?[47,79,85,93]:i===1?[47,56]:i===2?[25,51,89]:[5,69])){
       const x=X(v),z=-.61+.637*sin(6*v)
       if(viable(x,z,.242)/amplitude<.202)village.addPart(x,Y(x,z)+.009,z,.596,.162*cos(v))
    }
    for(const o of models)o.build()
    if(china)crossings.forEach((o,j)=>{
       const x=X([33,68][j])
       segment(o,[x,0,1.965],[x,Y(x,1.86)+.091,1.965])
    })
 }
 return {view:[.161,.462,1],fit:1.069,center:[-.303,1.339,.009],extent:[[-5.247,-.969,2.398],[4.561,4.781,-1.887]],
   hint:china?'拖动测量员或点剖面，沿途查看海拔。点人物换路线，纵向已放大':'拖测量员读海拔，点左侧标尺换纵轴上限，点人物切换路线',
   actions:[{name:'切换路线',run:choose},...china?[{name:'两处阶梯分界',run:()=>select(abs(xi-33)<.5?.68:.33)}]:[{name:'调整纵轴',run:adjust}]],
   update(p,t,s){
     const i=china?p.route:p.s,ys=china?1:800/p.zoom,upper=china?6000:p.zoom
     const data=defs[i],sig=[i,ys,!!s].join(',')
     if(last!==sig){
       regions.forEach((o,j)=>{o.visible=i===j;o.scale.set(unit,unit*ys,unit)})
       feel(i,ys);axisPaint(upper,s)
       last=sig
     }
     xi=china?min(100,p.site+8*t):p.x*10
     const j=data.findIndex(([n])=>n>=xi),[u,w]=data[j],[prev,e]=data[max(0,j-1)]
     const h=lerp(e,w,(xi-prev)/(u-prev||1)),x=X(xi),y=h*height/upper
     explorer.position.set(x,y+.084,.335*unit)
     explorer.rotation.y=i===2?.432:-.438
     knot.position.set(x,y+.093,.335*unit)
     needle.position.x=x
     drop.visible=projection.visible=!!s&&!china
     if(china)crossings.forEach(o=>o.visible=!!s)
     segment(drop,[x,0,1.973],[x,y+.056,1.973])
     segment(projection,[x,y+.057,1.971],[x,y+.057,.335*unit])
     const readings=m.read(p,t)
     change(axis,'海拔 / m',true)
     change(phase,china?readings[2][1]+'  ·  '+readings[0][1]:'距起点 '+p.x+' km   ·   与起点高差 '+readings[1][1]+' m',true)
     change(label,round(h)+' m',true,[x,y+1.009,.335*unit])
   }}
}


// Changing sinuosity moves the banks, beaches, gauges and streamlines
// together. A positive Z lies toward the class (the lower bank on screen).
export async function riverLab(c){
 const {id,root,T,apply,next,on,seek}=c
 const flood=id==='flood',b=await casework(c,'expedition fieldMeter')
 const {group,piece,box,ball,pin,change,series,vector,rod,segment}=b
 const basin=group(flood?-2.366:0,0,0)
 basin.scale.setScalar(flood?.614:1)
 const width=4.07,breadth=2.416
 const X=u=>width*(2*u-1)
 const bend=u=>sin(F*u)
 let amplitude=1.248
 const Z=u=>amplitude*bend(u)
 const direction=u=>-atan(PI*amplitude*cos(u*F)/width)
 const bankSize=u=>.483+.059*cos(2*u*F)
 const bank=(u,k)=>Z(u)+k*bankSize(u)
 const channel=u=>Z(u)+bend(u)*.176
 const sky=sheet(c,b,194,18,basin,{roughness:.241,metalness:.069})
 const bed=sheet(c,b,194,14,basin)
 const bankColors=[0xe9c683,0xe1ad69,0xc4844a,0x9d663e,0xb0834c,0xbc954a,0x9fc25c,0x92b344,0x85a340]
 const cuts=[-1,1].map(k=>{
    const wall=sheet(c,b,194,11,basin),top=sheet(c,b,194,18,basin)
    const side=sheet(c,b,194,7,basin)
    const edge=[0,1].map(j=>sheet(c,b,32,7,basin))
    return {wall,top,k,side,edge}
 })
 const base=box(8.15,.177,4.878,0x285568,0,-.672,0,basin)
 const ribbon=box(8.162,.057,4.89,0xdaa060,0,-.569,0,basin)
 const soil=box(8.14,.32,4.822,0x805033,0,-.404,0,basin)
 const mainline=courseLine(c,b,179,basin,.024,0x004eb5)
 const foams=row(33,i=>{
    const o=ball(1,i%2?0xd4fff1:0x9ee7ef,0,0,0,basin,{roughness:.23})
    o.scale.set(.082+.029*(i%3),.014,.019)
    return o
 })
 const flow=row(6,i=>vector([-1,.1,0],[1,.1,0],0xfff8be,basin,.021))
 const racks=['larch','bushes','moss','boulder'].map(k=>series(k,142,basin))
 const fieldSites=[[-3.225,-1.301],[2.685,1.589],[.299,-1.937]]
 const villages=fieldSites.map(([x,z],i)=>piece('camp',x,.176,z,i===2?.579:.812,.064*sin(i),basin))
 const paving=fieldSites.map(([x,z],i)=>box(1.643,.039,.878,0x879795,x,.163,z,basin))
 const isUsed=(x,z)=>fieldSites.some(([a,d])=>abs(a-x)<.91&&abs(d-z)<.521)
 const levelAt=(x,z)=>.166+.019*sin(6*x+3*z)+.023*cos(7*z+8*x)
 const build=(strength,rural)=>{
   amplitude=strength
   for(const {wall,top,k,side,edge} of cuts){
      const high=(u,f)=>{
         const outer=limit(bend(u)*k*1.39),inside=limit(-bend(u)*k*1.12)
         const shift=lerp(-.008,-.227,inside)
         const d=lerp(shift,.148*inside+.099,f)
         const x=X(u),z=bank(u,k)+k*d
         const curve=outer?f**.507:inside?f*f:f
         const y=lerp(-.242,levelAt(x,z),curve)
         const shade=lerp(.964,.749,outer)*(1+.082*sin(u*91+23*f))
         return [x,y,z,bankColors[min(8,round(f*8)-floor(3*inside*f))],shade]
      }
      wall.rebuild(high)
      top.rebuild((u,f)=>{
         const [x,,z0]=high(u,1),z=lerp(z0,k*breadth,f),near=limit((f-.063)*8)
         const texture=noise(2*x,2*z)
         const green=texture>0?(noise(32*x,25*z)>.302?0xaac336:0x9cb743):texture<-.253?0x709b3a:0x89b444
         const y=levelAt(x,z)+(z===z0?0:noise(x*3.9,z*4.8)*.049*near)
         const isCity=!rural&&(isUsed(x,z)||(abs(z+1.268)<.145&&x<-.399)||(abs(z-1.464)<.152&&x>0))
         return [x,y,z,isCity?0x98a9a5:green,.978+texture*.232+.073*noise(13*x,23*z)]
      })
      const wallColor=[0x6c4933,0xb2774e,0xc78f57,0x965529,0xab693f,0xd19b63,0x684427,0x729632]
      side.rebuild((u,f,i,j)=>[X(u),lerp(-.55,levelAt(X(u),k*breadth),f),k*breadth,wallColor[j],.826+.091*sin(122*u+f*6)])
      edge.forEach((o,i)=>o.rebuild((u,f,q,j)=>{
        const x=X(i),z=lerp(bank(i,k),k*breadth,u)
        return [x,lerp(-.547,levelAt(x,z),f),z,wallColor[j]]
      }))
   }
   bed.rebuild((u,f)=>[X(u),-.261,bank(u,2*f-1),0x247496])
   for(const o of racks)o.count=0
   const rand=seed(28346)
   for(let j=0;j<420;j++){
      const x=(rand()-.5)*7.811,z=(rand()-.5)*4.601,u=.5+x/(2*width),k=z>=Z(u)?1:-1
      const near=abs(z-Z(u))-bankSize(u)
      if(near<.184||isUsed(x,z)||abs(abs(x)-2.021)<.443&&near<.548)continue
      const green=rand(),model=green<.283?0:green<.473?1:green<.886?2:3
      const sz=[.531,.421,.386,.334][model]*(.77+.674*rand())
      if(!rural&&j%4!==0)continue
      const rack=racks[model]
      if(rack.count>=142)continue
      rack.addPart(x,levelAt(x,z)-.021,z,sz,F*rand())
   }
   racks.forEach(o=>o.build());paving.forEach(o=>o.visible=!rural)
 }
 function setWater(level){
    const tint=[0x70d4ca,0x37b4c5,0x178cbc,0x0c75b0,0x067aa8,0x168bb2,0x35b7ce,0x7ed5ce]
    sky.rebuild((u,f)=>{
       const y=.01*sin(u*82+2*f)+.006*sin(213*u+f*18)
       return [X(u),y,bank(u,2*f-1),tint[round(f*7)],1+.073*cos(u*56+f*.683)]
    })
    mainline.rebuild(f=>[X(f),.027,channel(f)])
 }
 const water=(t,level,s)=>{
    sky.position.y=level
    mainline.position.y=level;mainline.visible=!flood&&!!s
    foams.forEach((o,i)=>{
       const u=(.0726*i+t*.101)%1
       const v=.37*sin(271.62*i)
       o.position.set(X(u),level+.023,Z(u)+v)
       o.rotation.y=direction(u)
    })
    flow.forEach((o,i)=>{
       const u=(i/6+.044+t*.125)%.977
       o.set([X(u),level+.073,channel(u)],[X(u+.036),level+.073,channel(u+.036)])
       o.visible=flood||!!s
    })
 }
 let prior='',now
 if(!flood){
    const probes=row(4,i=>{
       const beacon=piece('buoy',0,0,0,.859,0,basin)
       const u=i<2?.25:.75,k=i%2?1:-1
       const label=pin('',[X(u),.692,0],basin,i%2===floor(i/2)?sea:orange)
       const select=()=>apply({bank:floor(i/2),side:i%2})
       on([beacon,label],select)
       return {beacon,label,u,k}
    })
    const drift=piece('barge',0,0,0,.361,0,basin)
    const task=pin('',[0,-.847,2.607],basin,ink)
    const pointed=(p,q)=>{
       if(!q)return false
       return apply({bank:q.x>0?1:0,side:q.z>Z((q.x/width+1)/2)?1:0})
    }
    on([sky,bed,mainline,racks,paving,cuts.map(o=>[o.wall,o.top,o.side,o.edge]),villages,flow,foams],pointed,basin)
    const changeAmplitude=()=>next('a',8)
    on([base,ribbon,soil,drift],changeAmplitude)
    on(task,()=>next('side'))
    return {view:[.049,1.801,1],fit:1.062,center:[0,.068,.035],extent:[[-4.18,-.884,2.721],[4.14,.97,-2.486]],
      hint:'点四个浮标比较凹岸和凸岸，点船改变弯曲幅度。水从左流向右',
      actions:[{name:'换到对岸',run:()=>next('side')},{name:'改变弯曲幅度',run:changeAmplitude}],
      update(p,t,s){
         if(p.a!==prior){
            build(p.a*.0179,true)
            setWater()
            prior=p.a
         }
         water(t,.006,s)
         const u=t/9
         drift.position.set(X(.046+.908*u),.029,channel(.046+.908*u))
         drift.rotation.y=direction(.046+.908*u)
         const selected=p.bank*2+p.side,outer=p.side!==p.bank
         probes.forEach(({beacon,label,u,k},i)=>{
            const match=i===selected
            const z=bank(u,k)-k*.062
            beacon.position.set(X(u),.005,z)
            beacon.scale.setScalar(match?1.08:.741)
            beacon.material.color.setScalar(match?1:.709)
            change(label,match?(outer?'凹岸 · 侵蚀':'凸岸 · 堆积'):i%2===floor(i/2)?'凸岸':'凹岸',true,[X(u),.592,z+.132*k-(k<0?.329:0)])
         })
         change(task,'第'+(p.bank?'二':'一')+'弯道  ·  '+(outer?'外侧流速较快，岸壁受冲刷':'内侧流速较慢，泥沙易堆积'))
      }}
 }
 const meter=piece('rainMeter',-3.643,.189,1.175,1.24,0,basin)
 const clouds=[piece('raincloud',-1.773,2.842,-.911,1.233,.074,basin),piece('raincloud',.717,2.561,-.713,1.026,.812,basin)]
 const rain=row(49,i=>rod([0,0,0],[0,.2,0],.016,0x3c99c3,basin))
 const suburbs=[[-2.669,-.599],[-1.221,-1.613],[2.556,.724],[1.284,1.554],[3.471,.769]].map(([x,z],i)=>piece('cabin',x,.177,z,.549+.13*(i%3),.137,basin))
 const weather=pin('',[-1.048,3.859,-.592],basin,blue)
 const ground=pin('',[0,-.904,2.454],basin,sea)
 const plot=chart(c,b,{x:2.672,y:.58,z:.041,w:4.595,h:3.699,tilt:.558,minX:0,maxX:12,title:'径流量 / (m³/s)',unit:'时间 / h',intervals:6,select:x=>seek(x/12)})
 const wet=()=>next('r',10)
 const surface=()=>next('c',10)
 const timing=()=>next('h')
 on([clouds,rain,weather,meter],wet)
 on([base,suburbs,soil,paving,cuts.map(o=>[o.wall,o.top,o.side,o.edge]),villages,racks,ground],surface)
 on([sky,flow,foams,bed],timing)
 return {view:[.052,.557,1],fit:1.052,center:[0,.487,.06],extent:[[-5.064,-.675,1.78],[5.092,2.771,-.571]],
   hint:'点云调降雨，点地面调径流系数，点河道改达峰时间。拖图线定位',
   actions:[{name:'定位洪峰',run:()=>seek(now.h/12)},{name:'改变地表',run:surface}],
   update(p,t,s){
      now=p
      const type=p.c<55
      if(prior!==type){build(.773,type);setWater();prior=type;suburbs.forEach(o=>o.visible=!type)}
      const total=100*p.r*p.c,peak=total/(p.h*3600)
      const fn=x=>peak*max(0,1-abs(x-p.h)/p.h)
      const Q=fn(t)
      water(t,-.113+.235*sqrt(Q/250),true)
      rain.forEach((o,i)=>{
         const u=(t*1.114+i*.1677)%1
         const x=(i%2?.671:-1.847)+.918*cos(i*2.39)+min(1,t/p.h)*.649,y=2.46-2.062*u,z=-.605+.449*cos(3*i)
         segment(o,[x,y,z],[x+.042,y+.132,z])
         o.visible=t<=p.h&&i<round(.49*p.r)
      })
      clouds.forEach((o,i)=>{o.position.x=(i?.696:-1.773)+min(1,t/p.h)*.649;o.material.color.setScalar(.64+.33*min(1,t/p.h))})
      change(weather,'降雨 '+p.r+' mm',s)
      change(ground,'径流系数 '+p.c+'%    ·    径流 '+fmt(total/10000)+' 万 m³')
      plot.update({key:[p.r,p.c,p.h,s].join(),max:1.165*peak,lines:[fn],steps:120,
       yTicks:[0,peak/2,peak],ref:s?peak:null,footer:'第 '+p.h+' 小时达峰  ·  峰值 '+fmt(peak)+' m³/s'},t,[Q],fmt(t,1)+' h   ·   '+fmt(Q)+' m³/s',true)
   }}
}

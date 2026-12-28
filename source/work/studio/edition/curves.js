import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function curves(ctx){
 const {id,parts,T,params,refresh}=ctx,r=rig(ctx),actions=[]
 const {V,front,move,linear,extend,go,up,right,turn,active,show,bind,spin}=r
 const pi=Math.PI,rad=pi/180,clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(x,y,f)=>x+f*(y-x)
 const visit=(i,fn,kind)=>parts[i].pivot.children.filter(n=>n.isMesh&&(!kind||n.material.userData.kind===kind)).forEach(fn)
 function thin(i,a=.221,kind='ice',solid=false){
  visit(i,o=>{
   o.castShadow=false
   if(a<.465)o.userData.pickLayer=1
   const mat=o.material
   Object.assign(mat,{transparent:true,opacity:a,side:solid?T.FrontSide:T.DoubleSide,roughness:.244,depthWrite:false})
   mat.forceSinglePass=true
  },kind)
 }
 function warp(i,fn,kind,updateNormals=true){
  const todo=[]
  visit(i,o=>{
    const geo=o.geometry,a=geo.attributes.position
    const all=Array.from({length:a.count},(_,index)=>fn(new T.Vector3().fromBufferAttribute(a,index),o.material.userData.kind))
    todo.push(p=>{
     for(let j=0;j<all.length;j++){
      const v=all[j](p)
      a.setXYZ(j,v.x,v.y,v.z)
     }
     a.needsUpdate=true
     if(updateNormals)geo.computeVertexNormals()
     geo.computeBoundingBox();geo.computeBoundingSphere()
    })
  },kind)
  return p=>todo.forEach(f=>f(p))
 }
 function beam(i,a,b,len=1){
   const obj=parts[i].pivot,d=b.clone().sub(a)
   obj.visible=true
   obj.position.copy(a)
   const k=d.length()
   obj.scale.x=Math.max(.0001,k/len)
   obj.quaternion.setFromUnitVectors(right,k>.0001?d.multiplyScalar(1/k):right)
 }
 function align(i,origin,from,to,dest=origin){
   const obj=parts[i].pivot
   obj.quaternion.setFromUnitVectors(from.clone().normalize(),to.clone().normalize())
   obj.position.copy(origin).applyQuaternion(obj.quaternion).negate().add(dest)
 }
 function glow(i,tone,a,kind){
  visit(i,o=>{o.material.emissive.set(tone);o.material.emissiveIntensity=a;o.castShadow=false},kind)
 }
 function next(key,n){params({[key]:(active()[key]+1)%n})}
 function action(name,run){actions.push({name,run})}
 function fade(i,yes,kind){visit(i,o=>o.visible=yes,kind)}
 let pose=()=>{},select=null,pulse=null,running=null,release=null,extent
 if(id==='hyperbolaTrack'){
  linear([4,5,6],'yPos',1)
  select=(i,p)=>i===3?{sideY:1-p.sideY}:null
  action('换到另一支',()=>next('sideY',2))
  action('行进 / 暂停',()=>go('yPos',active().yPos>0?-2.16:2.16,3.96))
  action('回到顶点',()=>params({yPos:0}))
  pose=p=>{
    const y=p.yPos,x=(p.sideY?-.9:.9)*Math.sqrt(1+(y/1.2)**2)
    move(4,x,0,y)
    for(const j of [0,1]){
     const k=-.061-.099*j
     beam(5+j,V(-1.5+3*j,k,0),V(x,k,y))
    }
  }
 }
 if(id==='dandelinPair'){
  const [k,h,m,b,a,x0,u0,z0,w0,u1,z1,w1]=ctx.data.ellD
  function P(t){
   const x=x0+a*Math.cos(t)
   return V(x,b*Math.sin(t),h+m*x)
  }
  const start=P(-1.241)
  thin(0,.074);thin(1,.263)
  for(const j of [2,3])thin(j,.326,'resin',true)
  action('沿椭圆移动',()=>go('orbitD',180,5.23,active().orbitD>=180?-180:active().orbitD,'linear'))
  action('显隐锥面',()=>next('coneD',2))
  action('看焦点 / 恢复',()=>params({shellD:active().shellD<=16?51:9}))
  select=(i,p)=>i===0?{coneD:1-p.coneD}:null
  linear([6,7,8,9],'orbitD',92,'x')
  linear([2,3],'shellD',37)
  pose=(p,solo)=>{
   fade(0,solo||!!p.coneD,'ice')
   for(const j of [2,3])fade(j,solo||p.shellD>=17,'enamel')
   for(const j of [2,3])visit(j,o=>{
    o.material.opacity=solo?.912:p.shellD*.01
    o.userData.pickLayer=p.shellD>86?0:2
   },'resin')
   const point=P(p.orbitD*rad)
   parts[6].pivot.position.copy(point).sub(start)
   beam(7,V(u0,0,z0),point)
   beam(8,V(u1,0,z1),point)
   beam(9,point.clone().multiplyScalar(w0/point.y),point.clone().multiplyScalar(w1/point.y))
  }
 }
 if(id==='tangentWheels'){
  const draw=lcd(ctx,4,-2.331,-.12,-1.901,1.162,.328,316),x=-1.279
  const rods=parts[4].pivot.children.filter(o=>o.isMesh&&/_v[0-9]+$/.test(o.name))
  linear([1,2,3],'gapX',2,'x')
  select=(i,p)=>i===4?{edgeX:1-p.edgeX}:null
  action('内切',()=>params({gapX:1}))
  action('外切',()=>params({gapX:5}))
  action('显隐公切线',()=>next('edgeX',2))
  action('扫描 / 暂停',()=>go('gapX',7,7.625,0,'linear'))
  pose=(p,solo)=>{
   const d=p.gapX
   move(2,.5*d-1.69)
   for(const o of rods){
    const i=+o.name.split('_v').pop(),a=i<2?1:5
    o.visible=!!p.edgeX&&!solo&&(d>a||d===a&&!(i%2))
    if(!o.visible)continue
    const u=a/d,v=Math.sqrt(1-u*u)*(i%2?1:-1)
    const P=V(x+1.5*u,-.247,1.5*v),Q=V(x+d*.5+(i<2?1:-1)*u,-.247,(i<2?1:-1)*v)
    const L=P.distanceTo(Q),dir=V(Math.abs(v),0,-u*(i%2?1:-1)),out=d===a?1.589:.397
    o.position.copy(P).addScaledVector(dir,-out)
    o.quaternion.setFromUnitVectors(right,dir)
    o.scale.x=L+out*2
   }
   draw((g,w,h)=>{
    const {label,rect}=face(g,w,h)
    rect(0,0,w,h,'#173a51')
    label(ctx.m.read(p,0)[1][1],w*.5,h*.53,h*.766,'#fff6cf')
   })
  }
 }
 if(id==='racingCurves'){
  const screen=lcd(ctx,5,1.992,.615,1.027,1.399,1.093,373)
  const a=Math.sqrt((pi*pi+4)/9.8),b=pi/Math.sqrt(9.8),s=1.579
  linear([1,2,3,4],'clockR',.215,'x')
  select=(i,p)=>i===5?{delayR:1-p.delayR}:null
  action('同时释放 / 暂停',()=>go('clockR',1.25,active().delayR?5:1.25,0,'linear'))
  action('回到起点',()=>params({clockR:0}))
  action('看先到时刻',()=>params({clockR:1.004}))
  pose=p=>{
   const x=p.clockR,k=clamp(x/a)**2,t=clamp(x/b)*pi
   move(3,s*pi*k,0,-2*s*k)
   move(4,s*(t-Math.sin(t)),0,s*(Math.cos(t)-1))
   screen((g,w,h)=>{
    const {rect,label}=face(g,w,h)
    rect(0,0,w,h,'#133956')
    label('计时  /  s',w*.515,h*.164,h*.159,'#bbdce7')
    for(const [u,limit,col]of [[.441,a,'#83cdff'],[.791,b,'#ffbd71']]){
      rect(.067*w,(u-.134)*h,.051*w,h*.257,col)
      label(Math.min(x,limit).toFixed(3),w*.53,u*h,h*.254,x>=limit?'#fffada':col)
      if(x>=limit)rect(.194*w,(u+.151)*h,.68*w,.012*h,col)
    }
   })
  }
 }
 if(id==='mirrorFlower'){
  thin(1,.304);thin(2,.304)
  const copies=[]
  for(let k=3;k<12;k++){
   const copy=new T.Group()
   visit(5,o=>copy.add(o.clone()))
   parts[0].pivot.add(copy)
   copy.userData.pick=()=>params({part:5})
   copies.push(copy)
  }
  bind([0,3,4,5,6],(a,i,p)=>b=>{
   let ang=p.dialK+(Math.atan2(-b.z,b.x)-Math.atan2(-a.z,a.x))/rad
   params({dialK:((ang+540)%360)-180})
  },up)
  select=(i,p)=>i===1||i===2?{mirrorK:(p.mirrorK+1)%5}:i===6?{restK:1-p.restK}:null
  action('换镜轴夹角',()=>next('mirrorK',5))
  action('三瓣 / 全盘',()=>next('restK',2))
  action('旋转 / 暂停',()=>go('dialK',180,8.531,-180,'linear'))
  pose=(p,solo)=>{
   const n=p.mirrorK*2+4,a=2*pi/n,t=p.dialK*rad
   for(const j of [1,2])turn(j,t+a*(j-1.5),V(0,0,0),up)
   for(let i=0;i<12;i++){
    const obj=i<3?parts[3+i].pivot:copies[i-3]
    obj.scale.z=i%2?-1:1
    obj.quaternion.setFromAxisAngle(up,t+a*i)
    if(i>=3)obj.visible=!!p.restK&&i<n&&!solo
   }
  }
 }
 if(id==='spherePath'){
  const L=64*rad
  function basis(p){
   const f=p.latS*rad,A=Math.asin(Math.cos(f)*Math.sin(L)),B=Math.atan2(Math.sin(f),Math.cos(f)*Math.cos(L))
   return {f,A,B}
  }
  function q(t,r,extra,{f,A,B},j){
   if(!j)return V(r*Math.cos(f)*Math.sin(t),-r*Math.cos(f)*Math.cos(t),extra+r*Math.sin(f))
   const a=A*t/L,h=r*Math.cos(a)
   return V(r*Math.sin(a),-h*Math.cos(B)+extra*Math.sin(B),h*Math.sin(B)+extra*Math.cos(B))
  }
  const curves=[4,5].map((i,j)=>warp(i,v=>{
   const t=Math.atan2(v.x,v.z),r=Math.hypot(v.x,v.z),h=v.y
   return k=>q(t,r,h,k,j)
  }))
  linear([2,3,4,5],'latS',28)
  linear([6],'mileS',30,'x')
  select=(i,p)=>i===1?{latS:0}:null
  action('航行 / 暂停',()=>go('mileS',100,5.264,0,'linear'))
  action('到赤道',()=>go('latS',0,1.49))
  action('到北纬 50°',()=>go('latS',50,1.831))
  pose=p=>{
   const K=basis(p),v=L*(p.mileS*.02-1)
   for(let j=0;j<2;j++){
    const u=L*(2*j-1)
    turn(2+j,K.f,V(0,0,0),V(-Math.cos(u),-Math.sin(u),0))
    curves[j](K)
    parts[4+j].pin.position.copy(q(j?.248:-.381,2.253,0,K,j))
   }
   visit(6,o=>{
    const j=+o.name.split('_v').pop()
    o.position.copy(q(v,2.298,0,K,j)).sub(V(0,-2.298,0))
   })
   parts[6].pin.position.copy(q(v,2.298,0,K,1))
  }
 }
 if(id==='inductionRow'){
  const run=()=>go('stageI',100,4.6,0,'linear')
  linear([0,1,2,4,5],'stageI',19,'x')
  action('推动 / 暂停',run)
  action('取出 / 归位',()=>next('breakI',2))
  action('重新立起',()=>params({stageI:0}))
  select=(i,p)=>{if(i===1)run();if(i===3)return{breakI:1-p.breakI}}
  const pin=[-1,0,3,5,8,11]
  const roots=Array.from({length:12},(_,i)=>V((i-5.5)*.51-.238+.086,.442,.034))
  const saved=parts.map(s=>s.pin.position.clone())
  pose=p=>{
   let prev=0
   const A=[]
   for(let j=11;j>=0;j--){
     const k=clamp((p.stageI*.155-j)/4.374)
     const tilt=p.startI&&(!p.breakI||j<5)?k*pi/2:0
     const stop=j===11||p.breakI&&j===4?pi/2:prev+Math.asin((.51*Math.cos(prev)-.184)/.928)
     prev=A[j]=Math.min(tilt,stop)
   }
   const place=(o,j)=>{
    o.quaternion.setFromAxisAngle(front,-A[j])
    o.position.copy(roots[j]).applyQuaternion(o.quaternion).negate().add(roots[j])
    if(j===5&&p.breakI)o.position.z+=1.096
   }
   for(let i=1;i<=5;i++){
    visit(i,o=>{
     const j=+o.name.split('_v').pop()
     place(o,j)
     if(j===pin[i])parts[i].pin.position.copy(saved[i]).applyQuaternion(o.quaternion).add(o.position)
    })
   }
  }
 }
 return {actions,extent,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

import {curves} from './curves.js'
import {counting} from './counting.js'
import {spatial} from './spatial.js'
import {pins} from './pins.js'
import {rig} from './drive.js'
export function optics(ctx){
 if(ctx.data.curves)return curves(ctx)
 if(ctx.data.counting)return counting(ctx)
 if(ctx.data.spatial)return spatial(ctx)
 const {id,parts,T,params}=ctx,r=rig(ctx)
 const {V,turn,spin,linear,move,extend,go,active,front,up,right}=r,actions=[]
 const rad=Math.PI/180,pi=Math.PI
 let pose=()=>{},select=null,release=()=>{}
 const visit=(i,fn,kind)=>parts[i].pivot.children.filter(n=>n.isMesh&&(!kind||n.material.userData.kind===kind)).forEach(fn)
 function glass(i,opacity=.189,kind='ice',solid=false){
  visit(i,o=>{
    o.castShadow=false;if(opacity<.39)o.userData.pickLayer=1
    const mat=o.material
    Object.assign(mat,{transparent:true,opacity,side:solid?T.FrontSide:T.DoubleSide,roughness:.196,depthWrite:false})
    mat.forceSinglePass=true
  },kind)
 }
 function warp(i,fn,kind,updateNormals=false){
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
 if(id==='galtonBoard'){
  glass(2,.064,'ice',true)
  const board=pins(ctx,r)
  return {...board,update(p,t,show,solo){r.update(p,solo);board.update(p,solo)}}
 }
 if(id==='cubeSlice'){
  const a=1.511
  glass(0,.049,'ice',true)
  glass(2,.864,'resin')
  visit(2,o=>{o.material.emissive.set(0xf09612);o.material.emissiveIntensity=.18},'resin')
  const corners=[[-1,0,-1],[0,-1,-1],[1,-1,0],[1,0,1],[0,1,1],[-1,1,0]].map(p=>V(...p).multiplyScalar(a))
  // For each authored surface vertex, store its projection on the nearest
  // edge of the exact central section. As edges collapse, the tube diameter
  // and red brass intersections keep their original thickness.
  const point=v=>{
   let best=Infinity,from,to,f
   for(let j=0;j<6;j++){
    const x=corners[j],y=corners[(j+1)%6]
    const edge=y.clone().sub(x),u=T.MathUtils.clamp(v.clone().sub(x).dot(edge)/edge.lengthSq(),0,1)
    const d=v.distanceToSquared(x.clone().lerp(y,u))
    if(d<best){best=d;from=x;to=y;f=u}
   }
   const w=from.clone().lerp(to,f)
   const out=new T.Vector3()
   const b=v.clone().sub(w)
   const pos=(x,s)=>x===0?T.MathUtils.clamp(s,-1,1):x<0?Math.max(-1,s-2):Math.min(1,s+2)
   const h=(x,y,s)=>a*((1-f)*pos(x/a,s)+f*pos(y/a,s))
   return s=>out.set(-h(-from.x,-to.x,s),h(from.y,to.y,s),h(from.z,to.z,s)).add(b)
  }
  const sweep=warp(2,point)
  const beads=warp(3,v=>{
   const key=corners.reduce((best,w)=>w.distanceToSquared(v)<best.distanceToSquared(v)?w:best,corners[0])
   const f=point(key),b=v.clone().sub(key)
   return s=>f(s).add(b)
  })
  const pin=point(parts[3].pin.position.clone())
  pose=p=>{
   const s=(p.cut-50)*.06
   sweep(s);beads(s)
   move(4,-a*s/3,-a*s/3,a*s/3)
   parts[3].pin.position.copy(pin(s))
   const c=V(-a*s/3,-a*s/3,a*s/3)
   const u=point(corners[0])(s).clone().lerp(point(corners[2])(s),.5)
   parts[2].pin.position.copy(c.lerp(u,.623))
   visit(0,o=>{o.visible=!!p.shell},'ice')
  }
  actions.push({name:'移动截面',run:()=>go('cut',95,7,5,'linear')},{name:'过中心',run:()=>params({cut:50,part:2})})
 }
 if(id==='sphereSection'){
  const R=2.037,C=V(0,0,0)
  glass(0,.103,'ice',true);glass(1,.382,'ice',true)
  visit(1,o=>{o.material.emissive.set(0xf99d13);o.material.emissiveIntensity=.18},'ice')
  linear([1,5],'alt',5/R)
  pose=(p,alone)=>{
   const h=p.alt/5,k=Math.sqrt(1-h*h),z=h*R
   visit(0,o=>{o.visible=!!p.skin},'ice')
   move(1,0,0,z);move(5,0,0,z);move(3,0,0,z)
   parts[1].pivot.scale.set(k,1,k)
   extend(2,alone&&z===0?.6:h,'y',0)
   extend(3,k,'x',0)
   turn(4,Math.asin(h),C)
   r.show(5,z>.17||alone);r.show(2,z>0||alone)
  }
  actions.push({name:'移动截面',run:()=>go('alt',active().alt>2.5?0:4.9,3.5)})
 }
 if(id==='cylinderNet'){
  const R=1.386,H=R*5/6
  const wrap=point=>{
   const delta=Math.hypot(point.x,point.z)-R,az=Math.atan2(point.x,point.z),z=point.y
   const out=new T.Vector3()
   return ({k,d,w})=>{
    const x=az*k
    return out.set((k<1e-5?R*az:R*Math.sin(x)/k)+delta*Math.sin(x),z*w,
                     R-d+(k<1e-5?0:R*(Math.cos(x)-1)/k)+delta*Math.cos(x))
   }
  }
  const pieces=[2,3,4,5].map(i=>({i,doit:warp(i,wrap,null,true),pin:wrap(parts[i].pin.position.clone())}))
  pose=p=>{
   const u=p.unroll/100,k=1-u,d=R*u,w=p.height/5
   for(const {i,doit,pin} of pieces){doit({k,d,w});parts[i].pin.position.copy(pin({k,d,w}))}
   for(const [i,s]of [[0,1],[1,-1]]){
    const angle=T.MathUtils.smoothstep(u,0,.795)*pi*.5*s
    turn(i,angle,V(0,-R,s*H),right,V(0,-R+d,s*H*w))
   }
  }
  actions.push({name:'展开 / 合拢',run:()=>go('unroll',active().unroll>=60?0:100,3.91)})
 }
 if(id==='pyramidDivide'){
  pose=p=>{}
 }
 if(id==='archimedesSet'){
  const R=1.021
  const solids=[-2.506,0,2.506].map((x,i)=>{
    const radius=u=>i===0?1-u:i===1?Math.sqrt(Math.max(0,4*u*(1-u))):1
    glass(i,.132,'ice')
    const fn=v=>{
     const h=Math.max(0,Math.min(.625,.5*(v.y/R+1))),base=radius(h)
     const dx=v.x-x,z=v.z,y=v.y-R*(2*h-1),out=new T.Vector3()
     return u=>{
      const slice=h*u/.625,k=base<.0001?0:radius(slice)/base
      return out.set(x+dx*k,R*(2*slice-1)+y,z*k)
     }
    }
    return {change:warp(i,fn,'resin',true),pin:fn(parts[i].pin.position.clone())}
  })
  linear([4,0,1,2],'fill',50/R)
  pose=p=>{
   const u=p.fill*.01
   solids.forEach(({change,pin},i)=>{
    change(u);parts[i].pin.position.copy(pin(Math.max(.113,u)))
    visit(i,o=>{o.visible=u>.0001},'resin')
   })
   move(4,0,0,R*(u*2-1)-.252)
  }
  actions.push({name:'注满 / 排空',run:()=>go('fill',active().fill>98?0:100,3.208)})
 }
 if(id==='conicBench'){
  const H=1.924,d=.442,axis=V(0,0,d),M=Math.tan(60*rad)
  glass(0,.119,'ice');glass(1,.101,'ice');glass(2,.083,'ice',true)
  const sweeps=[1,-1].map(sign=>{
   const u0=Math.acos((1-sign*d/H)/M)
   const deform=warp(3,v=>{
    let a=Math.atan2(-sign*v.z,sign*v.x)
    if(sign>0&&a<0)a+=2*pi
    const f=sign>0?(a-pi)/(pi-u0):a/u0
    const h0=d/(1-M*Math.cos(a)),dr=sign*Math.hypot(v.x,v.z)-h0,dz=v.y-h0
    const out=new T.Vector3()
    return ({q,k})=>{
     const A=sign>0?pi+f*(pi-q):f*q
     const h=d/(1-k*Math.cos(A))
     // Orthogonal cross section around the curve, even in the nearly
     // vertical region where a cylindrical offset would vanish edge-on.
     const C=Math.cos(A),S=Math.sin(A)
     const dzda=-h*h*k*S/d
     const inv=1/Math.hypot(h,Math.SQRT2*dzda)
     const b=1.86/Math.SQRT2,c=dzda*inv,t=h*inv
     return out.set(h*C+b*(dr*C+dz*(-2*c*S-t*C)),
                    h+b*(-dr-t*dz),-h*S+b*(-dr*S+dz*(t*S-2*c*C)))
    }
   },sign>0?'enamel':'resin',true)
   return k=>{
    const cut=(1-sign*d/H)/k
    if(sign<0)visit(3,o=>{o.visible=cut<1},'resin')
    if(sign>0||cut<1)deform({q:Math.acos(Math.min(1,cut)),k})
   }
  })
  pose=(p,solo)=>{
   const k=Math.tan(rad*p.incline)
   turn(2,(p.incline-60)*rad,axis)
   r.show(2,p.plane||solo)
   for(const f of sweeps)f(k)
   const h=d/(1+k)
   parts[3].pin.position.set(-h,h,0)
   for(const mat of parts[3].mats){mat.emissive.set(0xec3f02);mat.emissiveIntensity=.528}
  }
  actions.push({name:'依次倾斜',run:()=>go('incline',70,8,0,'linear')})
 }
 if(id==='platonicDual'){
  glass(2,.127,'ice',true);glass(5,.656,'resin',true)
  pose=(p,solo)=>{
   const set=ctx.data.variants[p.solid]
   for(const {i,pin} of parts){
    const visible=solo||p.dual===1||(p.dual===0)===(i<3)
    r.show(i,visible)
    pin.position.fromArray(set.pins[i])
    visit(i,o=>{
     o.visible=visible&&o.name.endsWith('_v'+p.solid)
     if(i===2)o.material.opacity=p.dual===1&&!solo?.133:.488
     if(i===5)o.material.opacity=p.dual===1&&!solo?.637:.838
    })
   }
  }
  actions.push({name:'下一种',run:()=>params({solid:(active().solid+1)%5})})
 }
 if(id==='trammel'){
  const a=2.5
  r.bind([4],(v,i,p)=>b=>params({turn:(Math.atan2(b.y/(p.minor*.5),b.x/a)/rad+360)%360}))
  spin([3],'turn',V(0,0,0))
  for(const i of [1,2])r.bind([i],(v,j,p)=>b=>{
    const d=a-p.minor*.5,u=i===1?b.x:-b.y
    const x=Math.max(-1,Math.min(1,u/d))
    const angle=i===1?(Math.sin(p.turn*rad)<0?-1:1)*Math.acos(x):Math.cos(p.turn*rad)<0?pi-Math.asin(x):Math.asin(x)
    params({turn:(angle/rad+360)%360})
  })
  pose=(p,solo)=>{
   const b=p.minor*.5,d=a-b,c=Math.cos(p.turn*rad),s=Math.sin(p.turn*rad)
   move(1,d*c-1)
   move(2,0,0,-d*s)
   turn(3,p.turn*rad,V(0,0,0),front,V(0,0,-d*s))
   move(4,a*(c-1),0,b*s)
   extend(5,b/1.5,'y',0)
  }
  actions.push({name:'绘制一周',run:()=>go('turn',360,10.512,0,'linear')})
 }
 if(id==='circleComb'){
  const R=1.784
  linear([0,1,2],'spread',42,'x')
  pose=(p,solo)=>{
    const n=8<<p.cuts,u=p.spread*.01,a=pi/n,w=2*R*Math.sin(a),H=R*Math.cos(a)
    const change=Math.min(1,Math.max(0,(u-.12)/.76))
    const s=change*change*(3-2*change)
    const lifted=Math.sin(u*pi)**.88
    for(let t=0;t<2;t++){
     const sign=t?-1:1
     visit(t,o=>{
       const ver=Number(o.name.match(/_v(\d+)/)[1]),index=ver%100
       if(!(o.visible=Math.floor(ver/100)===p.cuts))return
       const delta=sign*((index+.5)*2*a-pi/2)
       const x=(index-(n/2-1)/2-.25*sign)*w+.116
       o.quaternion.setFromAxisAngle(front,delta*s)
       o.position.copy(V(x*s,-sign*.373*lifted,-sign*H*.5*s+sign*.38*lifted))
       if(index===Math.floor(n*(t?.153:.361))){
        const source=sign*pi/2-delta
        const theta=source+delta*s
        parts[t].pin.position.copy(V(1.215*Math.cos(theta),-.127,1.215*Math.sin(theta))).add(o.position)
       }
     })
    }
    move(2,(-n*.25*w-w*.251-.133)*s,-.401*lifted,-R*.5*s)
    move(3,.116*s,0,.779*s);move(4,.116*s,0,.779*s)
  }
  actions.push({name:'拼合 / 还原',run:()=>go('spread',active().spread>49?0:100,3.251)},{name:'增加等分',run:()=>params({cuts:(active().cuts+1)%4})})
 }
 if(id==='squareProof'){
  const a=.673
  linear([1,2,4,5,6,7],'shift',48);linear([3],'shift',-37,'x')
  pose=(p,solo)=>{
   const s=p.shift*.01
   const progress=Math.min(1,Math.max(0,(s-.16)/.68)),q=progress*progress*(3-2*progress)
   const h=Math.sin(q*Math.PI)
   move(1,0,-.157*h,3*a*q)
   move(3,-4*a*q,-.424*h)
   move(4,3*a*q,-.691*h,-4*a*q)
   for(let i=5;i<8;i++){
    const f=solo?1:i===5?1-s*6.25:(s-.84)*6.25
    r.show(i,f>0)
    move(i,0,.22*Math.max(0,1-f),0)
   }
  }
  actions.push({name:'平移拼合',run:()=>go('shift',active().shift<50?100:0,3.871)})
 }
 if(id==='rollingWheel'){
  const R=.848,pivot=V(-Math.PI*R,0,R-.664)
  linear([1,2,3,4,5],'roll',180/Math.PI/R,'x')
  pose=(p,solo)=>{
    const a=p.roll*rad,d=R*a,to=V(pivot.x+d,0,pivot.y)
    for(const i of [1,3])turn(i,-a,pivot,front,to)
    move(2,d);move(5,d)
    const mark=a<Math.PI?4*Math.PI/3:2*Math.PI/3
    parts[4].pin.position.copy(V(R*(mark-Math.sin(mark)-pi),.17,R*(1-Math.cos(mark))-.664))
  }
  actions.push({name:'滚动一周',run:()=>go('roll',360,9.16,0,'linear')})
 }
 if(id==='ruledTower'){
  const H=1.739
  const shear=(v)=>{
   const q=new T.Vector3(),k=(v.y+H)/(2*H)
   return ({c,s})=>q.set(v.x+k*(v.x*(c-1)+v.z*s),v.y,v.z+k*(-v.x*s+v.z*(c-1)))
  }
  const both=[2,3].map(i=>[i,warp(i,shear,null,true),shear(parts[i].pin.position.clone())])
  linear([1,2,3],'twist',55,'x')
  let last=-1
  pose=(p,solo)=>{
    const a=p.twist*rad,scale=Math.cos(a/2)
    turn(1,a,V(0,0,0),up)
    for(const [i,f,pin] of both){
     r.show(i,solo||!p.family||p.family===i-1)
     if(last===a)continue
     const vals={s:(i===2?1:-1)*Math.sin(a),c:Math.cos(a)}
     f(vals);parts[i].pin.position.copy(pin(vals))
    }
    last=a
    parts[4].pivot.scale.set(scale,1,scale)
  }
  actions.push({name:'旋转上圈',run:()=>go('twist',active().twist>119?0:138,4.356)})
 }
 if(id==='cavalieri'){
  const a=1.416,d=.118
  const sheets=[0,1].map(i=>warp(i,v=>{
   const j=Math.min(23,Math.max(0,Math.floor((v.y+a)/d)))
   const x=v.x,y=v.y,z=v.z
   return ({k,h,peel})=>{
    if(peel&&y>h+.002)return v.set((i?1.682:-1.682)+i*Math.min(23,Math.round((h+a)/d))*k,h-.002,0)
    return v.set(x+j*k*i,y,z)
   }
  }))
  linear([1],'slant',84,'x')
  linear([2,3,5],'slice',6/(2*a))
  let prev=-1
  pose=(p,solo)=>{
    const k=.01127*p.slant/23,h=p.slice*2*a/6-a
    for(const i of [0,1])r.show(i,solo||!p.peel||p.slice>0)
    const peel=p.peel&&!solo,id=k+'|'+(peel?h:'off')
    if(prev!==id)for(const f of sheets)f({k,h,peel})
    prev=id
    const y=peel?Math.min(.622,(h-a)/2):.622
    parts[1].pin.position.y=parts[0].pin.position.y=y
    parts[1].pin.position.x=1.682+Math.min(23,Math.floor((y+a)/d))*k
    move(2,0,0,h);move(3,k*Math.min(23,Math.round(p.slice*4)),0,h);move(5,0,0,h)
  }
  actions.push({name:'切开 / 复原',run:()=>params({peel:1-active().peel})},{name:'上下扫描',run:()=>go('slice',6,6.719,0,'linear')},{name:'侧移 / 复原',run:()=>go('slant',active().slant>50?0:100,3.413)})
 }
 if(id==='mobiusWalk'){
  linear([3],'march',110,'x')
  const veil=o=>{o.material.transparent=true;o.material.depthWrite=false;o.material.forceSinglePass=true;o.material.side=T.FrontSide}
  visit(0,veil)
  const origin=V(2.029,0,0),a=parts[3].pivot,matrix=new T.Matrix4()
  pose=(p,solo)=>{
    visit(0,o=>{o.material.opacity=p.clearStrip&&!solo?.31:1;o.material.depthWrite=solo||!p.clearStrip;o.userData.pickLayer=p.clearStrip?1:0})
    const theta=solo?0:p.march*rad,c=Math.cos(theta),s=Math.sin(theta),q=Math.cos(theta*.5),e=Math.sin(theta*.5)
    matrix.makeBasis(V(c*q,s*q,e),V(-c*e,-s*e,q),V(s,-c,0))
    a.quaternion.setFromRotationMatrix(matrix)
    a.position.copy(origin).applyQuaternion(a.quaternion).negate().add(V(2.029*c,2.029*s,0))
  }
  actions.push({name:'走一圈',run:()=>{
    const a=active().march===720?0:active().march,b=a<360?360:720
    go('march',b,Math.max(1.2,(b-a)/42),a,'linear')
  }},{name:'走两圈',run:()=>go('march',720,17.718,0,'linear')},{name:'纸带透视',run:()=>params({clearStrip:1-active().clearStrip})})
 }
 if(id==='cubeNets'){
  const g=ctx.data,origins=g.origins.map(([x,y])=>V(x,y,0))
  linear([0,1,2,3,4,5],'close',48)
  const tmp=new T.Box3(),nrm=new T.Vector3(),dir=new T.Vector3()
  for(const {pin} of parts){
   pin.userData.faceTest=camera=>!pin.userData.revealFace||nrm.set(0,1,0).transformDirection(pin.matrixWorld).dot(camera.getWorldDirection(dir))>.08
  }
  pose=(p,solo)=>{
    const loc=[],axis=[]
    let extent=tmp.makeEmpty()
    for(const [i,j,x,y]of g.nets[p.netIndex]){
     const base=j<0?new T.Quaternion():axis[j]
     const ori=j<0?base:base.clone().multiply(new T.Quaternion().setFromAxisAngle(V(y,-x,0),p.close*rad))
     const v=V(x*.5,y*.5,0)
     const mid=j<0?v:v.clone().applyQuaternion(base).add(loc[j]).add(v.applyQuaternion(ori))
     axis[i]=ori;loc[i]=mid
     for(const a of [-.5,.5])for(const b of [-.5,.5])extent.expandByPoint(V(a,b,0).applyQuaternion(ori).add(mid))
    }
    const middle=extent.getCenter(new T.Vector3()),size=extent.getSize(new T.Vector3())
    const k=solo?1:Math.min(1.544,4/size.x,3.043/(size.z+size.y*.481))
    for(const {i,pivot,pin} of parts){
     pin.userData.revealFace=p.close>=78&&!solo
     if(solo){pivot.quaternion.identity();pivot.scale.setScalar(1);pivot.position.setScalar(0);continue}
     pivot.quaternion.copy(axis[i]);pivot.scale.setScalar(k)
     pivot.position.copy(origins[i]).applyQuaternion(axis[i]).negate().add(loc[i]).sub(middle).multiplyScalar(k)
    }
  }
  actions.push({name:'折叠 / 展开',run:()=>go('close',active().close>60?0:90,3.736)},{name:'下一种展开图',run:()=>params({netIndex:(active().netIndex+1)%11,close:0})})
 }
 if(id==='pascalPlate'){
  const coins=ctx.data.coins
  const stock=[]
  visit(1,o=>{
   const idx=Number(o.name.match(/_v(\d+)/)[1]),[n,k,sum]=coins[idx]
   o.userData.pick=()=>{
    if(r.alone())return true
    const prev=n*(n-1)/2+k
    const intro=k===0||k===n?'边界系数为 1。':coins[prev-1][2]+' + '+coins[prev][2]+' = '+sum
    params({part:3,token:idx+1})
    ctx.explain('第 '+n+' 行 · 第 '+(k+1)+' 项',intro+'　这一行所有系数之和为 '+2**n+'。')
   }
   o.userData.cursor='pointer';o.userData.tip='查看系数 '+sum
   if(o.material.userData.kind!=='print')stock.push({m:o.material,odd:sum%2===1,idx})
  })
  pose=(p,solo)=>{
   const [n,k]=coins[p.token-1]
   const x=(k-n*.5)*.689,z=2.524-n*.586
   move(2,x,0,z);move(3,x,0,z)
   parts[2].pin.position.copy(V(-.345,-.212,.805))
   parts[3].pin.position.copy(V(.176,-.221,-.186))
   r.show(2,solo||k>0&&k<n)
   for(const {m,odd,idx}of stock){
    if(!p.pattern)m.color.setHex(idx===p.token-1?0xffdaad:0xffffff)
    else m.color.setHex(odd?0x65c5ff:0xfffbf1)
   }
  }
  actions.push({name:'镜像项',run:()=>{
   const p=active(),[n,k]=coins[p.token-1]
   params({token:p.token+n-2*k,part:3})
  }},{name:'奇偶着色',run:()=>params({pattern:1-active().pattern})})
 }
 if(id==='sierpinskiSolid'){
  glass(4,.314)
  pose=(p,solo)=>{
    for(let i=0;i<4;i++)visit(i,o=>o.visible=o.name.endsWith('_v'+(p.levelN-1)))
    r.show(4,solo||!!p.centerCut)
  }
  actions.push({name:'分割一级',run:()=>params({levelN:active().levelN%4+1})},{name:'中央空隙',run:()=>params({centerCut:1-active().centerCut})})
 }
 if(id==='parabolaMirror'){
  const focus=1.351,base=2.035*.77,hit=d=>-2.288+d*d/(4*focus),x0=hit(base),F=focus-2.288
  const convert=(i,v)=>{
    const x=v.x,y=v.y,z=v.z
    let showSide=Math.abs(z)<.154
    return ({d,simple})=>{
     const k=d/base,h=hit(d)
     if(simple&&!showSide&&i===3)return v.set(h,d,0)
     if(i===3)return v.set(x<.81?x+h-x0:x,y*k,z*k)
     return v.set(F+(x-F)*(h-F)/(x0-F),y*k,z*k)
    }
  }
  const track=[]
  for(const i of [3,4]){
   visit(i,o=>{
    const g=o.geometry,idx=g.index,orig=idx?.clone()
    if(!orig)return
    const pos=g.attributes.position,flags=[]
    const vals=Array.from({length:pos.count},(_,j)=>new T.Vector3().fromBufferAttribute(pos,j))
    for(let j=0;j<orig.count;j+=3){
     const tri=[0,1,2].map(k=>orig.getX(j+k))
     const x=tri.map(j=>vals[j]).sort((a,b)=>b.y**2+b.z**2-a.y**2-a.z**2)[0]
     if(Math.abs(x.z)<=Math.max(.025,Math.abs(x.y)*.2)&&Math.abs(x.y)>.048)flags.push(...tri)
    }
    const cut=new T.BufferAttribute(new Uint32Array(flags),1)
    track.push(simple=>g.setIndex(simple?cut:orig))
   })
  }
  const rays=[3,4].map(i=>warp(i,v=>convert(i,v),null,false))
  linear([3,4],'heightRay',.73)
  pose=(p,solo)=>{
   const d=p.heightRay,simple=p.rays===1
   for(const fn of track)fn(simple)
   for(const fn of rays)fn({d,simple:false})
   parts[3].pin.position.copy(V(1.935,0,d))
   parts[4].pin.position.copy(V((F+hit(d))*.5,0,-.5*d))
  }
  actions.push({name:'扫描反射面',run:()=>go('heightRay',active().heightRay>.99?.444:1.936,4.862)})
 }
 if(id==='triangleCenters'){
  const a=1.68,z=-.698,A=V(-a,0,z),B=V(a,0,z),start=V(-.737,0,1.759)
  function translate(i,k,from,end,p,q){
   visit(i,o=>{
    if(!o.name.endsWith('_v'+k))return
    const diff=end.clone().sub(from),next=q.clone().sub(p)
    o.quaternion.setFromUnitVectors(diff.clone().normalize(),next.clone().normalize())
    o.scale.setScalar(next.length()/diff.length())
    o.position.copy(from).multiplyScalar(-o.scale.x).applyQuaternion(o.quaternion).add(p)
   })
  }
  r.bind([2],(a,i,p)=>b=>params({apexX:p.apexX+b.x-a.x,apexY:p.apexY+b.y-a.y}))
  const next=()=>({which:(active().which+1)%4,part:5})
  select=i=>i===5?next():null
  pose=(p,solo)=>{
    const c=p.apexX,h=p.apexY,n=p.which,C=V(c,0,z+h)
    move(2,c-start.x,0,z+h-start.y)
    translate(3,0,A,start,A,C);translate(3,1,B,start,B,C)
    parts[3].pin.position.copy(C).lerp(B,.51)
    const {x,y,radius}=ctx.m.centroidCalc(p),G=V(x,0,z+y)
    move(5,x,0,z+y)
    const corners=[A,B,C]
    for(let i=0;i<3;i++){
     const a=corners[i],b=corners[(i+1)%3],c=corners[(i+2)%3],foot=b.clone().lerp(c,.5)
     const unit=c.clone().sub(b).normalize()
     let x=a.clone(),y=foot
     if(n===1)y=b.clone().lerp(c,a.distanceTo(b)/(a.distanceTo(b)+a.distanceTo(c)))
     if(n===2){
       const norm=V(-unit.y,0,unit.x)
       const dot=G.clone().sub(foot).dot(norm)
       x=foot.clone().addScaledVector(norm,Math.min(dot-.421,-.623));y=foot.clone().addScaledVector(norm,Math.max(dot+.47,.617))
     }
     if(n===3){
       const proj=b.clone().addScaledVector(unit,unit.dot(a.clone().sub(b)))
       let dir=proj.clone().sub(a).normalize()
       const d=G.clone().sub(a).dot(dir)
       x=a.clone().addScaledVector(dir,Math.min(0,d-.063));y=a.clone().addScaledVector(dir,Math.max(d+.086,proj.distanceTo(a)))
     }
     x.z=y.z=.002
     translate(4,i,V(0,0,0),V(1,0,0),x,y)
     if(i===1)parts[4].pin.position.copy(x).lerp(y,.333)
    }
    const rr=radius||1
    r.show(6,solo||!!radius)
    parts[6].pivot.scale.set(rr,rr,1);move(6,x,0,z+y)
    parts[6].pin.position.copy(V(-.7071,.013,-.7071))
    parts[5].pin.element.textContent=['重心','内心','外心','垂心'][n]
    parts[5].note=[
     '三条中线交于重心。沿任意中线从顶点出发，重心把它分成长度比为 2 ∶ 1 的两段。',
     '三条内角平分线交于内心。内心到三边的距离相等，正好是内切圆的半径。',
     '三边的垂直平分线交于外心。外心到三个顶点的距离相等，正好是外接圆的半径。',
     '三条高所在的直线交于垂心。拖动顶点 C，观察三角形变成钝角三角形时垂心在哪里。'
    ][n]
    parts[6].pin.element.textContent=n===1?'内切圆':n===2?'外接圆':'辅助圆'
  }
  actions.push({name:'切换四心',run:()=>params(next())},{name:'左右移动',run:()=>go('apexX',active().apexX>0?-1.19:1.19,4.93)})
 }
 return {actions,select,update(p,t,show,solo){r.update(p,solo);pose(p,solo,show)},tick:r.tick,running:r.running,dispose:()=>{r.dispose();release()}}
}

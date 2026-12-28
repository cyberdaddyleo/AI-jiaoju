import {ecology} from './ecology.js'
import {animal} from './animal.js'
import {organ} from './organ.js'
import {micro} from './micro.js'
import {rig} from './drive.js'
export function life(ctx){
 if(ctx.data.ecology)return ecology(ctx)
 if(ctx.data.animal)return animal(ctx)
 if(ctx.data.organ)return organ(ctx)
 if(ctx.data.micro)return micro(ctx)
 const {T,id,parts,params}=ctx,r=rig(ctx)
 const {V,front,move,linear,extend,go,up,right,turn,active}=r,actions=[]
 let pose=()=>{},select=null,release=null
 const meshes=(i,k)=>parts[i].pivot.children.filter(o=>o.isMesh&&(!k||o.material.userData.kind===k))
 const glass=(i,opacity,kind='ice',side=T.FrontSide)=>{
  for(const o of meshes(i,kind)){
   o.castShadow=false;o.userData.pickLayer=1
   Object.assign(o.material,{side,transparent:true,opacity,depthWrite:false,roughness:.155})
  }
 }
 function deform(i,build,k){
  const rows=meshes(i,k).map(o=>{
   const g=o.geometry,attr=g.attributes.position
   const work=[]
   for(let j=0;j<attr.count;j++)work.push(build(attr.getX(j),-attr.getZ(j),attr.getY(j),o.material.userData.kind))
   const v=new T.Vector3()
   return t=>{
    for(let j=0;j<work.length;j++){
      const a=work[j]
      if(a){a(t,v);attr.setXYZ(j,v.x,v.z,-v.y)}
    }
    attr.needsUpdate=true;g.computeVertexNormals();g.computeBoundingBox();g.computeBoundingSphere()
   }
  })
  let last=null
  return t=>{if(t===last)return;last=t;for(const fn of rows)fn(t)}
 }
 if(id==='eyeGlobe'){
  for(const [i,a]of [[4,.286],[6,.779],[8,.127]])glass(i,a)
  for(const i of [4,8])for(const o of meshes(i,'ice'))o.userData.pickLayer=2
  const iris=deform(5,(x,y,z)=>{
   const d=Math.hypot(y,z),f=Math.max(0,Math.min(1,(1.167-d)/.692))
   return (t,v)=>v.set(x,y*(1+(.247-t*.413)*f/d),z*(1+(.247-t*.413)*f/d))
  })
  const wires=deform(7,(x,y,z)=>{
   const d=Math.hypot(y,z),k=Math.max(0,Math.min(1,(1.564-d)*1.427))
   return (t,v)=>v.set(x,y*(1-k*t*.105),z*(1-k*t*.105))
  })
  linear([5],'light',-80)
  linear([6,7],'near',77,'x')
  pose=(p,solo)=>{
   const k=p.near*.01-.5
   extend(6,1+.523*k,'x',-.967)
   parts[6].pivot.scale.y=parts[6].pivot.scale.z=1-.112*k
   iris(p.light*.01);wires(k)
   for(const mat of parts[8].mats)mat.opacity=solo?.416:.103
  }
  actions.push({name:'看远 / 看近',run:()=>go('near',active().near>=76?0:100,1.643)},
   {name:'明暗切换',run:()=>go('light',active().light>=50?0:100,1.314)})
 }
 if(id==='skinPlate'){
  glass(6,.763)
  linear([5,6,7],'heat',89)
  const beds=deform(7,(x,y,z)=>{
    const j=Math.abs(y+1.377)<Math.abs(y+1.426)?0:1
    const a=x<-.5?-2.067:x<1.44?.252:2.075
    const center=a+j*.18+Math.sin((z+.88-j*.17)*7/1.493+a*2)*.074
    return (t,v)=>v.set(x+(x-center)*t,y,z)
  },'enamel')
  pose=(p,solo)=>{
   const k=p.heat*.01
   extend(6,solo?1:.017+1.211*k,'y',1.119)
   for(const o of parts[6].mats)o.opacity=solo?.76:.22+.537*k
   beds((k-.5)*.964)
  }
  actions.push({name:'增加 / 减少散热',run:()=>go('heat',active().heat>=72?0:100,2.346)})
 }
 if(id==='vesselWalls'){
  const leaflets=deform(5,(x,y,z,k)=>{
    const d=Math.min(1,(y/.739)**2),side=k==='porcelain'?-1:1
    const frac=Math.min(1,Math.max(0,(z+.479-.617*d)/(.829-.578*d)))
    const weight=.511*(1-d)**.62*frac**1.838
    return (t,v)=>v.set(x+side*t*weight,y,z-.071*t*weight)
  })
  linear([5,7],'valve',136)
  select=(i,p)=>i===5||i===7?{valve:p.valve>=50?0:100}:null
  pose=p=>{
    const k=p.valve/100
    leaflets(k)
    parts[5].pin.position.x=1.535-k*.262
    move(7,0,0,k*.722-.164)
  }
  actions.push({name:'顺流 / 防倒流',run:()=>go('valve',active().valve>=66?0:100,1.081)})
 }
 if(id==='sarcomereSlide'){
  linear([0,2],'overlap',100/.72,'x');linear([1,3],'overlap',-100/.72,'x')
  pose=p=>{
   for(const i of [0,1,2,3])move(i,(i%2?-1:1)*p.overlap*.0072)
  }
  actions.push({name:'收缩 / 舒张',run:()=>go('overlap',active().overlap>=94?0:100,2.37)})
 }
 if(id==='kneeHinge'){
  const axis=V(0,.094,.424),deg=Math.PI/180
  linear([1,2,4,5,7],'flex',32,'x')
  const tendons=[6,7,8].map(i=>deform(i,(x,y,z)=>{
    const u=i===6?Math.min(1,Math.max(0,(.317-z)/.93)):i===7?.564+.436*Math.min(1,Math.max(0,(.03-z)/1.204)):.564*Math.min(1,Math.max(0,(2.641-z)/1.732))
    return (t,v)=>{
     const c=Math.cos(t*u),s=Math.sin(t*u)
     v.set(x,.094+(y-.094)*c-(z-.424)*s,.424+(y-.094)*s+(z-.424)*c)
    }
  }))
  pose=(p,solo)=>{
    const theta=p.flex*deg
    for(const i of [1,2,4])turn(i,theta,axis,right)
    turn(5,theta*.564,axis,right)
    for(const f of tendons)f(theta)
    for(const [i,t]of [[6,.372],[7,.761],[8,.386]]){
      const a=parts[i].pin.position.fromArray(parts[i].cfg.pin)
      a.sub(axis).applyAxisAngle(right,t*theta).add(axis)
    }
  }
  actions.push({name:'屈曲 / 伸直',run:()=>go('flex',active().flex>=60?0:84,2.644)})
 }
 if(id==='rootApex'){
  const stretch=deform(5,(x,y,z)=>{
   const h=Math.hypot(y,z),s=Math.max(0,1-.79/h)
   return (t,v)=>v.set(x,y*(1-(1-t)*s),z*(1-(1-t)*s))
  })
  r.bind([5],(v,i,p)=>b=>params({hair:p.hair+(b.y-v.y)*(v.y<0?-1:1)*132}))
  pose=(p,solo)=>{
   const k=.06+.94*p.hair*.01
   stretch(k)
   parts[5].pin.position.set(1.143+.113*k,.777+.646*k,.112+.26*k)
  }
  actions.push({name:'收拢 / 伸展',run:()=>go('hair',active().hair>=86?0:100,2.375)})
 }
 if(id==='fernStudy'){
  const axis=V(1.812,0,0)
  linear([4,5],'flip',-104,'x')
  pose=(p,solo)=>{
   for(const i of [4,5])turn(i,solo?0:-p.flip*Math.PI/180,axis,up)
   parts[5].away=!solo&&p.flip>104
  }
  select=i=>i===4?{flip:active().flip>90?0:180}:i===5?{flip:0}:null
  actions.push({name:'翻动羽片',run:()=>go('flip',active().flip>=90?0:180,2.12)})
 }
 if(id==='stemDuo'){
  linear([2,3,4,5],'hoist',71)
  pose=(p,solo)=>{for(let i=2;i<6;i++)move(i,0,0,solo?0:.01045*p.hoist)}
  actions.push({name:'提起 / 放回',run:()=>go('hoist',active().hoist>=50?0:100,1.86)})
 }
 if(id==='butterflyBody'){
  for(const s of [-1,1])linear(s<0?[6,7]:[8,9],'fold',-s*66,'x')
  pose=(p,solo)=>{for(const i of [6,7,8,9]){
   const s=i<8?-1:1
   turn(i,solo?0:-s*p.fold*Math.PI/180,V(.166*s,.017,0),up)
  }}
  actions.push({name:'合翅 / 展翅',run:()=>go('fold',active().fold>=51?0:81,2.115)})
 }
 return {actions,select:(i,p)=>select?.(i,p),tick:r.tick,running:r.running,
  update(p,t,show,solo){r.update(p,solo);pose(p,solo,show)},
  dispose(){release?.();r.dispose()}}
}

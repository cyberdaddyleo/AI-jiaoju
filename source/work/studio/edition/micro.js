import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function micro(ctx){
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
 if(id==='ciliateBody'){
  thin(4,.284,'ice',true)
  const trace=new T.CatmullRomCurve3([[.748,-.218,.293],[1.148,.158,.28],[.747,.527,.313],[.234,.748,.313],[-.596,.862,.252],[-1.337,.42,.226],[-1.222,-.252,.232],[-.679,-.648,.231],[.029,-.739,.187]].map(v=>V(...v)))
  const vac=[[-2.127,.11,.202],[2.201,.061,.202]].map(q=>V(...q))
  action('活动 / 暂停',()=>go('cycleQ',100,8.7,0,'linear'))
  action('食物入口',()=>params({part:3,cycleQ:0}))
  linear([4,7,8],'cycleQ',-29,'x')
  select=(i,p)=>i===7||i===8?{cycleQ:p.cycleQ>48?9:87}:null
  pose=(p,solo)=>{
    const f=p.cycleQ*.01,q=trace.getPoint(f)
    for(let j=0;j<2;j++){
      const w=solo?1:.448+.588*(.5+.5*Math.cos((f*2.3+j*.47)*2*pi))
      visit(j+7,o=>{
       if(o.name.endsWith('_v1')){
        o.scale.setScalar(w);o.position.copy(vac[j]).multiplyScalar(1-w)
       }
      })
    }
    visit(4,o=>{if(o.name.endsWith('_v1'))o.position.copy(q).sub(V(.739,-.119,.264))})
    parts[4].pin.position.copy(q)
  }
 }
 if(id==='membraneRoute'){
  action('演示转运',()=>go('gateM',100,5.283,0,'linear'))
  action('停在膜内',()=>params({gateM:50}))
  linear([0,1,2,3,4,5],'gateM',-30)
  pose=p=>{
   const f=p.gateM*.01
   for(const [i,z] of [[1,1.648],[3,1.662],[5,1.672]]){
    visit(i,o=>{if(o.name.endsWith('_v1'))o.position.y=-2*z*f})
    parts[i].pin.position.copy(V(i===1?-1.883:i===3?.074:2.066,i===1?-.091:0,z*(1-2*f)))
   }
   visit(4,o=>{
    const n=+o.name.split('_v').pop(),t=pi*2*n/5,l=.119*Math.sin(pi*f)
    o.position.copy(V(l*Math.cos(t),l*Math.sin(t),.054*Math.cos(pi*f+n)))
   })
  }
 }
 if(id==='nuclearWindow'){
  const d=new T.Vector3(...ctx.data.portal)
  linear([0,1],'gapN',70)
  linear([5],'poreF',56)
  action('穿过核孔',()=>go('poreF',100,4.235,0,'linear'))
  action('分辨双膜',()=>go('gapN',active().gapN>=43?0:100,.994))
  pose=(p,solo)=>{
   const w=solo?0:p.gapN*.00129
   parts[0].pivot.scale.setScalar(1+w)
   parts[1].pivot.scale.setScalar(1-w*.227)
   const v=2.023+(w*1.7+.546)*(1-2*p.poreF*.01)+.824*w
   parts[5].pivot.position.copy(d).multiplyScalar(v-2.571)
   visit(2,o=>{
    const n=+o.name.split('_v').pop(),a=(n%13+.5)*pi*2/13,b=-.927+(Math.floor(n/13)+.5)*(1.17/4)
    o.position.copy(V(Math.cos(a)*Math.cos(b),Math.sin(a)*Math.cos(b),Math.sin(b))).multiplyScalar(w*.816)
   })
  }
 }
 if(id==='vesicleTraffic'){
  for(const i of [3,4])thin(i,.335,'ice',true)
  const track=new T.CatmullRomCurve3([[-2.69,-.588,1.076],[-2.022,-.681,.638],[-1.383,-.569,-.252],[-1.014,-.38,-.459],[-.361,-.42,-.476],[.048,-.74,.062],[.567,-.524,.83],[1.388,-.365,.917],[2.01,-.214,.459],[2.76,0,.021],[3.617,-.103,.188]].map(v=>V(...v)),false,'catmullrom',.507)
  linear([0,2,3,4,5,7],'routeC',16,'x')
  action('追踪 / 暂停',()=>go('routeC',100,8.494,0,'linear'))
  action('回到起点',()=>params({routeC:0,part:0}))
  pose=(p,solo)=>{
   const f=p.routeC*.01
   for(const [j,min,max,q] of [[3,.214,.343,V(-1.196,-.07,.128)],[4,.707,.854,V(1.921,-.19,.357)]]){
    const t=track.getPoint(clamp(f,min,max))
    parts[j].pivot.position.copy(t).sub(q)
   }
   parts[7].pivot.position.copy(track.getPoint(f)).addScaledVector(front,.216)
  }
 }
 if(id==='cellFamilies'){
  linear([2,5],'liftQ',54)
  action('核区对照',()=>go('liftQ',active().liftQ<51?100:0,1.16))
  pose=p=>{
   for(const i of [2,5])move(i,0,p.liftQ*.0086,p.liftQ*.0143)
  }
 }
 if(id==='neuronTree'){
  linear([1,2,4,5,6],'signalV',14,'x')
  linear([3],'liftV',59)
  action('传导 / 暂停',()=>go('signalV',100,5.279,0,'linear'))
  action('露出轴突',()=>go('liftV',active().liftV>46?0:100,1.137))
  const track=new T.CatmullRomCurve3([[-3.427,-.316,.706],[-2.86,-.286,.378],[-2.323,-.533,.167],[-1.935,-.569,.179],[-1.276,-.245,-.086],...Array.from({length:25},(_,j)=>{
    const x=-1.05+j*.158
    return [x,-.309,.133*Math.sin(1.637*x)+.025*Math.cos(6*x)]
   }),[3.176,-.182,.021],[3.774,-.198,.072]].map(v=>V(...v)))
  pose=p=>{
    move(3,0,p.liftV*.002,p.liftV*.011)
    const v=track.getPointAt(p.signalV*.01)
    parts[6].pin.position.copy(V(0,0,0))
    parts[6].pivot.position.copy(v)
  }
 }
 if(id==='bloodFilm'){
  thin(5,.292,'ice',true)
  linear([0,1],'tiltR',69)
  linear([2,3],'raiseN',64)
  action('正面 / 侧剖',()=>{const cutR=1-active().cutR;r.cancel();params({cutR});go('tiltR',cutR?-45:44,1.245)})
  action('看分叶核',()=>go('raiseN',active().raiseN>50?0:100,1.04))
  pose=(p,solo)=>{
   visit(0,o=>o.visible=+o.name.split('_v').pop()===p.cutR)
   turn(0,rad*p.tiltR,V(-1.922,-.534,.197),right)
   move(3,0,p.raiseN*.007,p.raiseN*.011)
  }
 }
 if(id==='airwayCilia'){
  thin(4,.312)
  const hairs=warp(2,v=>{
    const x=v.x,y=v.y,h=clamp((y-.153*Math.sin(x*1.316)-.038*Math.sin(-4*v.z+.3*x)-.732)*2.488)
    const w=h*h
    return t=>{
     const f=t-x*5.107-1.552*v.z
     return v.set(x+w*.167*Math.sin(f),y+w*(.072*Math.cos(f)-.031),v.z)
    }
  },'resin',false)
  linear([2,4,5],'sweepT',25,'x')
  action('摆动 / 暂停',()=>go('sweepT',100,6.61,0,'linear'))
  pose=p=>{
    const f=p.sweepT*.01,x=3.924*f
    move(5,x,0,.153*Math.sin((x-1.932)*1.316))
    hairs(f*10*pi)
  }
 }
 if(id==='forestFungi'){
  const base=V(-.351,0,1.689)
  linear([2,3],'capF',66)
  linear([4],'flipF',64,'x')
  select=(i,p)=>i===4?{flipF:p.flipF>30?0:96}:null
  action('观察菌褶',()=>go('flipF',active().flipF>32?0:100,1.41))
  action('菌盖分离',()=>go('capF',active().capF>32?0:97,1.235))
  pose=(p,solo)=>{
   const k=p.flipF*.01,h=Math.max(k*.577,p.capF*.0068)
   for(const i of [3,4])turn(i,-k*1.836,base,right,V(-.351-k*.236,-.998*k,1.689+h).addScaledVector(V(0,Math.sin(1.836*k),Math.cos(1.836*k)),i===3?.436*(1-k)*p.capF*.01:0))
  }
 }
 if(id==='shoreDuo'){
  const sway=warp(2,v=>{
   const x=v.x,y=v.y,z=v.z
   const a=Math.max(0,y+.211)
   return p=>v.set(x+.213*a*p*.01429*Math.sin(2.313*a+.544*z),y-.079*Math.abs(p/70)*a,z)
  },'resin',false)
  thin(0,.167)
  linear([2],'waveK',64,'x')
  linear([0],'clarityK',34)
  action('摆动藻体',()=>go('waveK',active().waveK>=0?-67:67,2.3))
  action('查看水下',()=>params({clarityK:active().clarityK>0?0:20,part:3}))
  select=(i,p)=>i===0?{clarityK:p.clarityK?0:20}:null
  pose=(p,solo)=>{
    sway(p.waveK)
    parts[2].pin.position.copy(V(-2.11+.213*1.572*p.waveK*.01429*Math.sin(2.313*1.572+.544*.306),-.306,1.361-.079*Math.abs(p.waveK/70)*1.572))
    visit(0,o=>{o.material.opacity=solo?.332:p.clarityK*.01;o.visible=!!p.clarityK||solo},'ice')
  }
 }
 return {actions,extent,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

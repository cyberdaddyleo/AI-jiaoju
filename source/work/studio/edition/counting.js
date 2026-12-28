import {rig} from './drive.js'
import {lcd} from './meters.js'
import {face} from './glassface.js'
export function counting(ctx){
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
 if(id==='countingFrame'){
  const screens=Array.from({length:6},(_,i)=>lcd(ctx,0,2.353-.941*i,-.383,1.862,.636,.257,368))
  const digit=(p,i)=>Math.trunc(p.shu/(10**i))%10
  function set(p,i,d){params({part:i+2,shu:p.shu+(clamp(d,0,9)-digit(p,i))*10**i})}
  for(let i=0;i<6;i++){
   visit(i+2,o=>{
    const j=+o.name.match(/_v([0-9]+)$/)[1]
    o.userData.pick=()=>{
     if(r.alone())return
     const p=active(),d=digit(p,i)
     set(p,i,!j?d+(d>=5?-5:5):d-d%5+(j>d%5?j:j-1))
    }
   })
   bind([i+2],(a,idx,p)=>b=>set(p,i,digit(p,i)+Math.round((b.y-a.y)*4)))
  }
  action('加一',()=>params({shu:Math.min(999999,active().shu+1)}))
  action('减一',()=>params({shu:Math.max(0,active().shu-1)}))
  action('清盘',()=>params({shu:0}))
  action('显隐数窗',()=>next('shutterQ',2))
  pose=p=>{
   screens.forEach((draw,i)=>{
    const d=digit(p,i)
    draw((g,w,h)=>{
     const {rect,label}=face(g,w,h)
     rect(0,0,w,h,'#17374b')
     if(p.shutterQ)label(d,w/2,h*.53,h*.94,i%3?'#f8f7db':'#ffcd65')
     else rect(w*.325,h*.442,w*.35,h*.1,'#ad8556')
    })
    visit(i+2,o=>{
     const j=+o.name.match(/_v([0-9]+)$/)[1]
     o.position.y=!j?(d>=5?-.59:0):j<=d%5?.691:0
    })
   })
  }
 }
 if(id==='euclidTile'){
  const n=p=>ctx.data.tiling[p.heightT].length
  const advance=p=>({divideT:p.divideT>=n(p)?1:p.divideT+1})
  action('从头铺',()=>params({divideT:1}))
  action('铺下一轮',()=>params(advance(active())))
  action('换矩形',()=>next('heightT',4))
  select=(i,p)=>i===2?{heightT:(p.heightT+1)%4}:i===3?advance(p):null
  linear([2],'heightT',-2)
  bind([3,1],(a,i,p)=>b=>params({divideT:Math.min(n(p),p.divideT)+2*(b.x-a.x)}))
  pose=p=>{
    const k=Math.min(n(p),p.divideT)-1,v=ctx.data.tiling[p.heightT][k]
    visit(2,o=>o.visible=+o.name.split('_v').pop()===p.heightT)
    visit(3,o=>{
      const key=+o.name.split('_v').pop()
      o.visible=Math.floor(key/10)===p.heightT&&key%10<=k
    })
    parts[3].pin.position.copy(V(v[4]-.067*v[1],-.139,v[5]-.061*v[1]))
  }
 }
 if(id==='fractionDial'){
  const screen=[-1.558,1.558].map(x=>lcd(ctx,0,x,-.026,-1.593,2.294,.352,304))
  const join=()=>go('joinQ',active().joinQ>=100?0:100,.913)
  action('切换通分',()=>next('commonQ',2))
  action('合盘 / 分开',join)
  action('换分数',()=>params({setQ:(active().setQ+1)%5,joinQ:0}))
  select=(i,p)=>i===3?{commonQ:1-p.commonQ}:i===1?{setQ:(p.setQ+1)%5,joinQ:0}:i===2?{joinQ:p.joinQ>50?0:100}:null
  linear([2],'joinQ',-100/3.116,'x')
  pose=p=>{
   const [a,b,c,d]=ctx.data.pairQ[p.setQ],f=p.joinQ*.01
   const gcd=(a,b)=>b?gcd(b,a%b):a,n=b*d/gcd(b,d),u=a*n/b,v=c*n/d
   for(const i of [1,2,3])visit(i,o=>o.visible=+o.name.split('_v').pop()===p.setQ*2+p.commonQ)
   for(const i of [1,2]){
    const t=pi*(i===1?a/b:2*a/b+c/d)
    parts[i].pin.position.copy(V((i===1?-1.558:1.558)+.723*Math.sin(t),-.176,.187+.723*Math.cos(t)))
   }
   move(2,-3.116*f,-.327*Math.sin(pi*f),0)
   screen.forEach((draw,j)=>draw((g,w,h)=>{
    const {rect,label}=face(g,w,h)
    rect(0,0,w,h,'#133956')
    const t=j?c:a,m=j?d:b,W=j?v:u
    label(f===1?(j?'还差  '+(n-u-v)+'/'+n:u+'/'+n+' + '+v+'/'+n+' = '+(u+v)+'/'+n):t+'/'+m+(p.commonQ&&n!==m?'   =   '+W+'/'+n:''),w/2,h*.54,f===1?h*.634:h*.746,j?'#ffce83':'#92eeff')
   }))
  }
 }
 if(id==='fibonacciTrace'){
  const seq=ctx.data.fibonacci,at=p=>Math.min(7,Math.floor(p.arcF/100))
  const run=()=>go('arcF',800,7.4,active().arcF>=800?0:active().arcF,'linear')
  action('循迹 / 暂停',run)
  action('下一项',()=>params({arcF:((at(active())+1)%8)*100+52}))
  action('抬起 / 放平',()=>go('liftF',active().liftF>50?0:100,.82))
  linear([3,2],'arcF',187,'x')
  linear([1],'liftF',73)
  const index=o=>+o.name.split('_v').pop()
  visit(1,o=>o.userData.pick=()=>{if(!r.alone())params({arcF:index(o)*100+55,part:1})})
  pose=p=>{
   const i=at(p),[x,z,a,d,n,u,w]=seq[i],t=a+(p.arcF/100-i)*pi/2
   const high=j=>j>=i-2&&j<=i?p.liftF*.0053:0
   for(const j of [1,2])visit(j,o=>o.position.z=high(index(o)))
   parts[1].pin.position.copy(V(u+(x-u)*.81,-.1-high(i),w+(z-w)*.157))
   parts[2].pin.position.copy(V(x+Math.cos(a+.73)*d,-.108-high(i),z+Math.sin(a+.73)*d))
   move(3,x+Math.cos(t)*d,-high(i),z+Math.sin(t)*d)
  }
 }
 if(id==='logRule'){
  const draw=lcd(ctx,3,0,-.649,-1.395,1.452,.331,384),L=3.176
  thin(2,.171)
  select=(i,p)=>i===3?{shadeB:1-p.shadeB}:null
  bind([0,1,2],(a,i,p)=>b=>{
    const key=i===2?'facB':'facA'
    params({[key]:p[key]*10**((b.x-a.x)/L)})
  })
  action('交换因数',()=>params({facA:active().facB,facB:active().facA}))
  action('显隐结果',()=>next('shadeB',2))
  pose=p=>{
    move(1,Math.log10(p.facA)*L)
    move(2,(Math.log10(p.facA*p.facB)-1)*L)
    draw((g,w,h)=>{
      const {rect,label}=face(g,w,h)
      rect(0,0,w,h,'#133956')
      label(p.shadeB?+((p.facA*p.facB).toFixed(2)):'?',w/2,h*.512,h*.93,'#ffdb8b')
    })
  }
 }
 if(id==='scatterBalls'){
  const draw=lcd(ctx,3,2.267,-.101,.408,1.639,2.541,287)
  const points=new T.InstancedMesh(new T.SphereGeometry(.031,9,6),new T.MeshStandardMaterial({roughness:.354}),3000)
  points.frustumCulled=false;points.count=0;points.castShadow=false
  parts[0].pivot.add(points)
  const matrix=new T.Matrix4()
  const c1=new T.Color(0xffdb67),c2=new T.Color(0xff4614)
  let last=-1,seq
  action('连续投点',()=>go('throwsP',3000,8.6,active().throwsP===3000?1:active().throwsP,'linear'))
  action('再投 100 点',()=>params({throwsP:Math.min(active().throwsP+100,3000)}))
  action('换样本',()=>next('seedP',5))
  select=(i,p)=>i===1?{seedP:(p.seedP+1)%5}:i===0||i===2?{throwsP:p.throwsP>=3000?1:Math.min(3000,p.throwsP+30)}:null
  linear([0,2,3],'throwsP',754)
  pose=p=>{
   const n=p.throwsP
   if(last!==p.seedP){
    seq=ctx.m.simulatePoints(p.seedP);last=p.seedP
    for(let j=0;j<seq.length;j++){
     const {x,y,hit}=seq[j]
     points.setMatrixAt(j,matrix.makeTranslation(x*1.9-1.052,y*1.9,-.013))
     points.setColorAt(j,hit?c1:c2)
    }
    points.instanceColor.needsUpdate=true;points.instanceMatrix.needsUpdate=true
    points.count=3000;points.computeBoundingSphere();points.computeBoundingBox()
   }
   points.count=n
   const here=seq[n-1]
   move(2,here.x*1.9-1.052,0,here.y*1.9)
   visit(2,o=>o.material.color.copy(here.hit?c1:c2),'porcelain')
   draw((g,w,h)=>{
    const {rect,label,line,circle}=face(g,w,h)
    rect(0,0,w,h,'#0f2a42')
    for(const [y,v,num,color]of [[.082,'落点',n,'#c7edfc'],[.224,'圆内',here.n,'#ffdb67'],[.365,'圆外',n-here.n,'#ff9c72']]){
     label(v,w*.085,h*y,h*.056,color,'left');label(num,w*.921,h*y,h*.077,color,'right')
    }
    line(.073*w,h*.451,.927*w,h*.451,'#7192aa',3)
    label('π ≈ '+(4*here.n/n).toFixed(4),w/2,h*.566,h*.097,'#f0fffe')
    const Y=v=>h*(.825-clamp((v-pi)*.258,-.135,.135))
    rect(.059*w,.683*h,.882*w,.287*h,'#1a415e')
    g.setLineDash([8,8]);line(.061*w,Y(pi),.938*w,Y(pi),'#fff2b7',4);g.setLineDash([])
    g.beginPath();g.strokeStyle='#71edd2';g.lineWidth=4.8;g.lineJoin='round'
    const end=Math.min(240,n)
    for(let k=1;k<=end;k++){
     const j=Math.ceil(k*n/end)
     g.lineTo(w*(.06+.88*k/end),Y(seq[j-1].n*4/j))
    }
    g.stroke();circle(w*.936,Y(here.n*4/n),7,'#eaffe9')
   })
  }
 }
 if(id==='chanceDrum'){
  const screens=[.688,-.932].map(z=>lcd(ctx,4,2.738,-.194,z,.514,.422,392))
  action('演示 / 暂停',()=>go('drawB',100,4.537,active().drawB>=100?0:active().drawB,'linear'))
  action('放回 / 不放回',()=>next('returnB',2))
  action('全部归位',()=>params({drawB:0}))
  linear([1,2,3],'drawB',33,'x')
  select=(i,p)=>i===1?{firstB:1-p.firstB}:i===2?{secondB:1-p.secondB}:i===0||i===4?{returnB:1-p.returnB}:null
  pose=p=>{
   const x=p.drawB,a=clamp(x/33)-(p.returnB?clamp((x-38)/23):0),b=clamp((x-67)/33)
   function flight(i,t,u,z){
    const k=t*t*(3-2*t)
    move(i,u*k,-.51*k-.927*Math.sin(pi*k),z*k+.419*Math.sin(pi*k))
   }
   flight(1,a,1.904+1.341,.688-1.053)
   flight(2,b,1.904+1.341-1.053*Math.sin(.4*pi),-.932-1.053*Math.cos(.4*pi))
   const color=i=>i?0x0f75cb:0xd83019
   for(const i of [1,2,3])visit(i,o=>{
    const j=+o.name.split('_v').pop()
    const type=i===1?p.firstB:i===2?p.secondB:j-2>=1+p.firstB+p.secondB
    o.material.color.set(color(type))
   },'enamel')
   screens.forEach((draw,j)=>draw((g,w,h)=>{
     const {rect,label}=face(g,w,h)
     const v=j?p.secondB:p.firstB
     rect(0,0,w,h,v?'#13528b':'#9b301b')
     label(v?'蓝':'红',w*.5,h*.286,h*.416,'#fffded')
     const d=3-v-(j&&!p.returnB&&p.firstB===v?1:0)
     label(d+'/'+(j?4+p.returnB:5),w*.5,h*.74,h*.414,'#fff6c4')
   }))
  }
 }
 if(id==='hanoiBench'){
  const screen=lcd(ctx,0,0,-1.43,-.239,2.482,.349,336)
  const route=ctx.data.routeH
  const encode=v=>v.reduce((s,x,j)=>s+x*3**j,0)
  const decode=n=>Array.from({length:4},(_,j)=>Math.floor(n/(3**j))%3)
  const top=(v,n)=>v.lastIndexOf(n)
  const init={manualH:81,handH:0,banH:0,countH:0}
  const home=()=>{r.cancel();params({stepH:0,...init})}
  const play=()=>{
    if(r.running()){r.cancel();return}
    const p=active(),s=p.manualH===81&&p.stepH<15?p.stepH:0
    params({stepH:s,...init});go('stepH',15,(15-s)*1.15,s,'linear')
  }
  const state=p=>p.manualH===81?route[Math.round(p.stepH)]:decode(p.manualH)
  function touch(i,p){
   if(!i)return
   r.cancel()
   const v=state(p).slice(),x=i<4?i-1:v[i-4],a=top(v,x),hand=p.handH-1,b=top(v,hand)
   const emit={manualH:encode(v),handH:0,countH:p.manualH===81?Math.round(p.stepH):p.countH,banH:0}
   if(hand<0){
    if(a<0)emit.banH=1
    else emit.handH=x+1
   }else if(hand!==x&&b>=0){
    if(a>b){emit.handH=p.handH;emit.banH=2}
    else{v[b]=x;emit.manualH=encode(v);emit.countH++}
   }
   return emit
  }
  for(let j=1;j<=7;j++)visit(j,o=>o.userData.pick=()=>{if(!r.alone())params({part:j,...touch(j,active())})})
  select=touch
  linear([0],'stepH',2.452,'x')
  action('最短解 / 暂停',play)
  action('下一步',()=>{r.cancel();params({stepH:active().stepH>=15?0:Math.floor(active().stepH)+1,...init})})
  action('重新摆盘',home)
  pose=p=>{
   const free=p.manualH!==81,k=Math.floor(p.stepH+1e-8),t=p.stepH-k,v=free?state(p):route[k],b=free?v:route[Math.min(k+1,15)]
   const hand=p.handH-1,tip=top(v,hand),num=free?p.countH:Math.floor(p.stepH),goal=v.every(j=>j===2)
   const z=(a,j)=>.293+.36*a.slice(0,j).filter(x=>x===a[j]).length
   for(let i=0;i<4;i++){
    let x=v[i],y=z(v,i)
    if(!free&&b[i]!==v[i]){
     x=mix(v[i],b[i],clamp((t-.3)/.4))
     y=t<.5?mix(y,2.331,clamp(t/.3)):mix(2.331,z(b,i),clamp((t-.7)/.3))
    }
    if(i===tip)y=2.331
    move(4+i,x*2.271,0,y-(.293+.36*i))
   }
   screen((g,w,h)=>{
    const {rect,label}=face(g,w,h)
    rect(0,0,w,h,'#133956')
    const text=p.banH?['','空柱，请重新选','大盘不能压小盘'][p.banH]:hand>=0?'从 '+'ABC'[hand]+' 移到哪一柱？':goal?'完成 · '+num+' 步':free?'自由操作 · '+num+' 步':num+'  /  15'
    label(text,w/2,h*.535,h*.68,p.banH?'#ffaf90':goal?'#7fffc8':'#fffbd6')
   })
  }
 }
 return {actions,extent,directTap:i=>id==='hanoiBench'&&i>0,select:(i,p)=>select?.(i,p),tick:(t,dt)=>{r.tick(t,dt);pulse?.(t,dt)},running:()=>r.running()||!!running?.(),dispose:()=>{r.dispose();release?.()},
 update(p,t,names,solo){r.update(p,solo);pose(p,solo,names)}}
}

import {slideField,lunarField,circularImage} from './eyepiece.js'
import {bellSound,forks} from './acoustics.js'
import {lcd} from './meters.js'
import {rig} from './drive.js'
import {instruments} from './instruments.js'
export function mechanics(ctx){
 if(ctx.data.stationBench)return instruments(ctx)
 const {id,parts,T,params}=ctx,r=rig(ctx)
 const {V,turn,spin,linear,move,extend,go,active,front,up,right}=r,actions=[]
 const rad=Math.PI/180
 let pose=()=>{},select=null,release=()=>{},tick=r.tick,running=r.running
 const translucent=(i,opacity,kind='ice',single=true)=>{
  for(const node of parts[i].pivot.children)if(node.isMesh&&node.material.userData.kind===kind){
    node.castShadow=false
    node.userData.pickLayer=1
    Object.assign(node.material,{transparent:true,opacity,depthWrite:false,roughness:.16,side:single?T.FrontSide:T.DoubleSide})
    node.material.forceSinglePass=true
  }
 }
 if(id==='gearTrain'){
  const a=V(-1.485,0,.216),b=V(.783,0,.216)
  spin([0,2],'angle',a,-1,720);spin([1,3],'angle',b,2,720)
  pose=p=>{
   for(const i of [0,2])turn(i,-p.angle*rad,a)
   for(const i of [1,3])turn(i,p.angle*rad*.5,b)
  }
  actions.push({name:'摇一圈 / 停',run:()=>{
   const p=active(),start=p.angle
   go('angle',start+360,3.27,start,'soft',720)
  }})
 }
 if(id==='hydraulicPress'){
  linear([0,2],'stroke',-10);linear([1,3],'stroke',40)
  const center=V(-.326,-.281,.387)
  r.bind([4],(origin,i,state)=>a=>{
   let degree=Math.atan2(a.y-center.y,a.x-center.x)/rad
   if(degree<-90)degree+=360
   params({force:(210-degree)/3})
  })
  pose=p=>{
   const d=-p.stroke*.1,u=p.stroke*.025
   move(0,0,0,d);move(1,0,0,u)
   extend(2,1+d/1.473,'y',-1.134);extend(3,1+u/.88,'y',-1.134)
   turn(4,rad*(210-p.force*3),center)
  }
  actions.push({name:'下压 / 复位',run:()=>go('stroke',active().stroke>=11.9?0:12,2.3)})
 }
 if(id==='fourStroke'){
  for(const mat of parts[4].mats){mat.transparent=true;mat.opacity=.68;mat.depthWrite=false;mat.side=T.FrontSide}
  const z=-1.073,R=.663,L=1.986,peak=z+L+R,top=2.046
  const a=V(0,0,z),big=V(0,0,z+R),end=new T.Vector3()
  spin([1,2],'crank',a,-1,720)
  r.bind([3],(pt,i,state)=>{
   let phase=Math.min(3,Math.floor(state.crank/180))
   const y=z+R*Math.cos(state.crank*rad)+Math.sqrt(L*L-Math.pow(R*Math.sin(state.crank*rad),2))
   return q=>{
    const h=Math.max(L-R,Math.min(L+R,y-z+q.y-pt.y))
    const a=Math.acos(Math.max(-1,Math.min(1,(h*h+R*R-L*L)/(2*h*R))))/rad
    params({crank:phase*180+(phase%2?180-a:a)})
   }
  })
  pose=p=>{
   const angle=p.crank*rad,stage=Math.min(3,Math.floor(p.crank/180))
   const x=R*Math.sin(angle),b=z+R*Math.cos(angle),y=b+Math.sqrt(L*L-x*x)
   turn(1,-angle,a);turn(2,Math.asin(x/L),big,front,end.set(x,b,0));move(3,0,0,y-peak)
   extend(4,(top-y-.288)/.94,'y',top)
   for(const m of parts[4].mats)m.color.set([0x5bd0fa,0xfbb445,0xf5681e,0x85969f][stage])
   const open=-.185*Math.abs(Math.sin(angle))
   move(5,0,0,stage===0?open:0);move(6,0,0,stage===3?open:0)
  }
  actions.push({name:'循环 / 暂停',run:()=>go('crank',720,11.2,0,'linear')})
 }
 if(id==='relayCut'){
  const hinge=V(-1.241,0,.667), contact=V(-2.855,-.079,-.699)
  const glass=parts[6].mats.find(x=>x.userData.kind==='ice')
  Object.assign(glass,{transparent:true,depthWrite:false,side:T.FrontSide,roughness:.15,opacity:.185})
  for(const item of parts[6].pivot.children)if(item.isMesh&&item.material===glass)item.castShadow=false
  const lamp=new T.PointLight(0xffba60,0,2.3,1.716)
  lamp.position.set(2.166,.584,.26)
  ctx.assembly.add(lamp)
  select=(i,p)=>i===4?{switchOn:1-p.switchOn}:null
  pose=(p,solo)=>{
   const on=p.switchOn===1
   turn(1,on?0:.178,hinge);turn(4,on?0:.484,contact)
   extend(2,on?1:.764,'y',1.7)
   lamp.intensity=on&&!solo?1.9:0
   glass.color.set(on?0xffaf50:0xc3eefc)
   glass.emissive.set(on?0xff9c2e:0x26476d);glass.emissiveIntensity=on?.76:.012;glass.opacity=on?.317:.175
   for(const mat of parts[5].mats){
    mat.emissive.set(0xffb333);mat.emissiveIntensity=on?3.19:.027
   }
  }
  actions.push({name:'切换开关',run:()=>params({switchOn:1-active().switchOn})})
 }
 if(id==='periscopeRay'){
  const top=V(.286,-.336,1.258),base=V(.286,-.336,-1.196)
  function direct(i,a,center,point,k,axis) {
   const item=parts[i].pivot
   item.scale[axis]=k
   item.quaternion.setFromAxisAngle(front,a)
   item.position.copy(center).multiply(item.scale).applyQuaternion(item.quaternion).negate().add(point)
  }
  r.bind([0],(q,i,state)=>b=>params({tilt:state.tilt+(b.y-q.y)*11}))
  pose=(p,solo)=>{
   const a=p.tilt*rad,c=Math.cos(2*a),s=Math.sin(2*a),distance=top.y-base.y
   const dx=distance*s/(c-s),B=base.clone().add(new T.Vector3(dx,-dx,0))
   turn(0,a,top)
   direct(3,2*a,top,top,1/(c-s),'y')
   direct(4,-2*a,base,B,(2.004-dx)/c/2.004,'x')
   for(let i=2;i<=4;i++){
    r.show(i,solo||p.phase>=i-1)
    for(const mat of parts[i].mats){mat.emissive.set(0xf88803);mat.emissiveIntensity=.274}
   }
  }
  actions.push({name:'分步光路',run:()=>params({phase:(active().phase+1)%4})})
 }
 if(id==='speakerMotion'){
  const moving=[]
  for(const node of parts[2].pivot.children)if(node.isMesh){
   const g=node.geometry,a=g.attributes.position,original=new Float32Array(a.count),weight=new Float32Array(a.count)
   for(let i=0;i<a.count;i++){
    const d=Math.hypot(a.getY(i)-.19,a.getZ(i))
    original[i]=a.getX(i)
    weight[i]=1-T.MathUtils.smoothstep(d,.411,1.401)
   }
   moving.push({g,a,original,weight})
  }
  let ac=null,current=null
  release=()=>{if(ac){ac.close().catch(()=>{});ac=null}}
  const hear=async()=>{
   const Audio=window.AudioContext||window.webkitAudioContext
   if(!Audio)return ctx.explain('试听','当前浏览器不支持单频音试听。')
   ac??=new Audio()
   if(ac.state==='suspended')await ac.resume()
   if(!ac)return
   if(current){current.stop();current.disconnect();current=null}
   const p=active()
   if(!p.amp)return ctx.explain('静止','振幅为零时没有声音。')
   const osc=ac.createOscillator(),gain=ac.createGain(),start=ac.currentTime
   osc.frequency.value=p.frequency
   gain.gain.setValueAtTime(0,start)
   gain.gain.linearRampToValueAtTime(.065*p.amp/100,start+.03)
   gain.gain.setTargetAtTime(0,start+.885,.023)
   osc.connect(gain);gain.connect(ac.destination)
   current=osc
   osc.onended=()=>{if(current===osc)current=null;osc.disconnect();gain.disconnect()}
   osc.start();osc.stop(start+1.02)
  }
  linear([1,2],'phase',226,'x')
  pose=(p,alone)=>{
   const d=alone?0:Math.sin(p.phase*rad)*p.amp*.00162
   move(1,d)
   for(const {a,original,weight}of moving){
    for(let i=0;i<a.count;i++)a.setX(i,original[i]+d*weight[i])
    a.needsUpdate=true
   }
   parts[2].pin.position.x=.375+d*.64
   r.show(4,alone||p.amp>0)
   extend(4,alone?1:.904+.128*p.phase/360,'x',.725)
  }
  actions.push({name:'慢放一周期',run:()=>go('phase',360,2.74*320/active().frequency,0,'linear')},{name:'试听 1 秒',run:()=>hear().catch(()=>ctx.explain('暂未发声','请检查浏览器声音权限后再次点按试听。'))})
 }
 if(id==='vernierGauge'){
  linear([2,3,5],'scale',1/.103,'x')
  pose=(p,solo)=>{
   const value=Math.round(10*p.scale),x=value*.0103,fine=value%10
   for(const i of [2,3])move(i,x)
   move(4,x+.0927*fine)
   extend(5,solo?1:Math.max(.0002,x/1.858),'x',-2.276)
   r.show(4,p.aid===1||solo);r.show(5,p.scale>0||solo)
  }
  actions.push({name:'提示 / 隐藏',run:()=>params({aid:1-active().aid})},{name:'换量块',run:()=>params({scale:(17+Math.round(active().scale*10)+67)%337/10,part:2})})
 }
 if(id==='windRotor'){
  const center=V(-1.933,0,.711)
  r.bind([0],(a,i,state)=>{
   const phi=b=>Math.atan2(b.z,b.y-center.y)
   const t=phi(a)
   return b=>params({az:(state.az+(phi(b)-t)/rad+720)%360})
  },right)
  linear([1,2],'az',127,'y')
  pose=p=>{for(const i of [0,1,2])turn(i,p.az*rad,center,right)}
  actions.push({name:'慢转 / 暂停',run:()=>{
   const {az,wind}=active()
   go('az',az+360,5*Math.PI/wind,az,'linear',360)
  }})
 }
 if(id==='compoundScope'){
  const view=slideField(ctx),turret=V(-1.73,.28,.654),fine=V(-.763,.493,-.254)
  linear([2,3],'slide',76,'x');linear([7],'slide',-28,'x');linear([4],'focus',9)
  pose=p=>{
   turn(1,-p.objective*Math.PI*2/3,turret,up,V(-1.73,.28,.654-.006*p.focus))
   turn(4,-p.focus*.144,fine,right)
   move(3,.0131*p.slide);move(0,0,0,p.ocular*.041)
   view(p)
  }
  select=(i,p)=>i===1?{objective:(1+p.objective)%3}:i===0?{ocular:1-p.ocular}:i===4?{focus:0}:null
  actions.push({name:'换物镜',run:()=>params({objective:(active().objective+1)%3,part:1})},{name:'清晰对焦',run:()=>params({focus:0,part:4})})
 }
 if(id==='lunarScope'){
  const field=lunarField(ctx)
  linear([5],'azimuth',52,'x')
  for(const i of [0,3])for(const v of parts[i].mats)if(v.userData.kind==='ice'){v.transparent=true;v.opacity=.642;v.depthWrite=false;v.side=T.FrontSide}
  pose=p=>{
    const s=[.155,0,-.0775][p.eyepiece]
    move(3,s*.93,0,-s*.369)
    field(p)
  }
  select=(i,p)=>i===3?{eyepiece:(1+p.eyepiece)%3}:null
  actions.push({name:'换目镜',run:()=>params({part:3,eyepiece:(1+active().eyepiece)%3})},{name:'视野居中',run:()=>params({azimuth:0,part:5})})
 }
 if(id==='pressureJar'){
  for(const i of [2,4])translucent(i,.149)
  translucent(2,.31,'resin')
  linear([0,1],'depth',-10)
  r.bind([5,6],(a,i,p)=>v=>params({depth:p.depth+(v.y-a.y)*(i===5?-20:20)/(.8+.2*p.liquid)}))
  const dyes=parts[2].mats.filter(m=>m.userData.kind==='resin')
  pose=p=>{
   const d=1.1-p.depth*.1,L=p.depth*.05*(.8+.2*p.liquid)
   move(0,0,0,d)
   extend(1,1-d/1.416,'y',1.87)
   extend(5,1-L/1.302,'y',-1.302);extend(6,1+L/1.302,'y',-1.302)
   for(const m of dyes)m.color.set([0xe4ac47,0xffffff,0x68edb3][p.liquid])
  }
  select=(i,p)=>i===2?{liquid:(p.liquid+1)%3}:null
  actions.push({name:'缓慢浸入 / 停',run:()=>go('depth',active().depth>=20?0:20,3.12)})
 }
 if(id==='cargoShip'){
  translucent(4,.33,'resin')
  const cases=parts[1].pivot.children.filter(m=>/_v\d+$/.test(m.name))
  linear([0,2,3],'cargo',-5.74);linear([1],'cargo',4.84)
  pose=(p,solo)=>{
   const rho=[1000,1025,1200][p.water]
   const dz=.21*(3.08-(1000+p.cargo*180)*2/rho)
   for(const m of cases)m.visible=+m.name.split('_v').pop()<p.cargo
   for(let i=0;i<4;i++)move(i,0,0,dz)
   for(const v of parts[4].mats)if(v.userData.kind==='resin')v.color.set([0xffffff,0x89dffb,0x8efece][p.water])
   parts[1].pin.position.y=-.418-.21*3.08+1.164+(p.cargo>3?.687:p.cargo?.314:.089)
  }
  select=(i,p)=>i===1?{cargo:(p.cargo+1)%7}:i===4?{water:(p.water+1)%3}:null
  actions.push({name:'装货 / 卸货',run:()=>go('cargo',active().cargo===6?0:6,3.22)})
 }
 if(id==='bellVacuum'){
  const sound=bellSound(ctx,r)
  tick=sound.tick;running=sound.active;release=sound.close
  const center=V(.91,-.15,.335)
  linear([3],'air',111)
  r.bind([4,5],()=>v=>{
    let deg=Math.atan2(v.y-center.y,v.x-center.x)/rad
    if(deg<-90)deg+=360
    params({air:(218-deg)/2.56})
  })
  pose=(p,solo)=>{
   turn(5,(218-p.air*2.56)*rad,center)
   move(3,0,0,r.running()?-.71*Math.sin(p.air*Math.PI/20)**2:(p.air-80)*.0085)
   translucent(2,solo?.422:.154)
   sound.level(p.air)
  }
  select=i=>{if(i===0||i===1)sound.ring();return null}
  actions.push({name:'敲铃试听',run:sound.ring},{name:'抽气 / 充气',run:sound.pump})
 }
 if(id==='newtonCradle'){
  const base=Array.from({length:5},(_,i)=>V((i-2)*.652,0,1.518))
  r.bind([0,1,3,4],(a,i,p)=>b=>{
   const side=i>2?1:-1
   const dx=side*(b.x-a.x)
   params({swing:Math.asin(Math.min(.775,Math.max(0,Math.sin(p.swing*rad)+dx/2.581)))/rad,phase:i>2?180:0,balls:i===0||i===4?0:1})
  })
  linear([2,5],'phase',103,'x')
  pose=p=>{
    const angle=-Math.cos(p.phase*rad)*p.swing*rad
    for(let j=0;j<5;j++)turn(j,j<=p.balls?Math.min(angle,0):j>=4-p.balls?Math.max(angle,0):0,base[j])
  }
  actions.push({name:'释放 / 停',run:()=>{
    const p=active(),u=p.phase===360?0:p.phase
    go('phase',u+720,6.03,u,'linear',360)
  }},{name:'球数切换',run:()=>params({phase:0,balls:1-active().balls})})
 }
 if(id==='forkSympathy'){
  const pair=forks(ctx,r)
  pose=pair.pose;tick=pair.tick;running=pair.active;release=pair.close
  linear([1,2],'freq',-1/.023)
  linear([4],'strike',84,'x')
  select=i=>{if(i===0||i===4)pair.play();return null}
  actions.push({name:'敲击试听',run:pair.play},{name:'同频 / 失谐',run:()=>params({freq:active().freq===440?400:440,part:2})})
 }
 if(id==='screwGauge'){
  const loupe=circularImage(ctx,7,1.067,-.142,-1.139,.843,700)
  let last=''
  const datum=V(-.174,0,.591)
  linear([1,3,5],'length',1/.172,'x')
  linear([4,7],'length',.326)
  pose=(p,solo)=>{
   const len=p.length*.172,angle=2*p.length*Math.PI*2
   const dest=V(-.174+len,0,.591)
   move(1,len)
   for(const i of [3,4]){
    turn(i,angle,datum,right,dest)
    parts[i].pin.position.fromArray(parts[i].cfg.pin).sub(datum).applyAxisAngle(right,-angle).add(datum)
   }
   parts[2].pin.position.set(-.346,.838,.216)
   if(last!==p.length){
    last=p.length
    loupe((c,d)=>{
     c.scale(d/500,d/500)
     const grad=c.createLinearGradient(0,0,0,500)
     for(const [a,k]of [[0,'#94a6b0'],[.33,'#f4f9fb'],[.655,'#cbd8de'],[1,'#798da5']])grad.addColorStop(a,k)
     c.fillStyle=grad;c.fillRect(0,0,500,500)
     const edge=282,steps=Math.round(p.length*100)
     c.fillStyle='#19334c';c.font='bold 33px sans-serif';c.textAlign='center'
     c.fillRect(0,247,edge,6)
     c.save();c.beginPath();c.rect(0,0,edge,500);c.clip()
     for(let j=0;j<=20;j++){
      const x=edge-7+(j*50-steps)*1.27
      if(x<-61||j*50>steps)continue
      c.fillRect(x-2,j%2?249:171,5,j%2?63:79)
      if(!(j%2))c.fillText(String(j/2),Math.min(x,edge-23),151)
     }
     c.restore()
     const brush=c.createLinearGradient(edge,0,491,0)
     for(const [a,k]of [[0,'#859eae'],[.162,'#cee1e9'],[.732,'#f6fcff'],[1,'#d1ddea']])brush.addColorStop(a,k)
     c.fillStyle=brush;c.fillRect(edge,0,235,500)
     c.fillStyle='#172c40';c.fillRect(edge-3,0,4,500)
     for(let i=-7;i<=7;i++){
      const y=250-i*36,n=(steps+i+50)%50
      c.fillStyle=i===0?'#bf421d':'#172c40'
      c.fillRect(edge+3,y-2,n%5?56:82,i?4:6)
      if(!(n%5))c.fillText(String(n),edge+126,y+11)
     }
     c.fillStyle='#bf421d';c.fillRect(edge-72,247,73,6)
    })
   }
   r.show(5,solo||p.length>0)
   extend(5,Math.max(.002,len),'x',-2.828)
  }
  select=(i,p)=>i===4?{length:Math.min(10,p.length+.01)}:i===6?{length:p.length}:null
  actions.push({name:'转一圈',run:()=>{
    const p=active()
    go('length',p.length>9.5?p.length-.5:p.length+.5,1.77)
  }},{name:'检查零点',run:()=>params({length:0,part:0})})
 }
 if(id==='beltBench'){
  const A=-1.668,B=1.278,h=.042,ra=.686,rb=ra*2
  const a=V(A,0,h),b=V(B,0,h),beta=Math.asin((rb-ra)/(B-A)),alpha=Math.PI*.5+beta
  const tag=V(A+ra*Math.cos(alpha),0,h+ra*Math.sin(alpha))
  const span=(B-A)*Math.cos(beta),long=2*alpha*rb,short=(2*Math.PI-2*alpha)*ra
  spin([0,4],'angle',a,-1,1440);spin([1],'angle',b,-2,1440)
  linear([2,3],'angle',1/(ra*rad),'x')
  pose=p=>{
   turn(0,-p.angle*rad,a);turn(1,-p.angle*rad*.5,b)
   turn(4,-p.angle*rad,a)
   const s=p.angle*rad*ra%(2*span+long+short)
   let angle,pos
   if(s<=span){angle=beta;pos=V(tag.x+s*Math.cos(beta),0,tag.y+s*Math.sin(beta))}
   else if(s<=span+long){
    const t=alpha-(s-span)/rb
    angle=t-Math.PI/2;pos=V(B+rb*Math.cos(t),0,h+rb*Math.sin(t))
   }else if(s<=2*span+long){
    const t=2*span+long-s
    angle=-Math.PI-beta;pos=V(tag.x+t*Math.cos(beta),0,h-ra*Math.sin(alpha)-t*Math.sin(beta))
   }else{
    const t=-alpha-(s-2*span-long)/ra
    angle=t-Math.PI/2;pos=V(A+ra*Math.cos(t),0,h+ra*Math.sin(t))
   }
   turn(3,angle,tag,front,pos)
  }
  actions.push({name:'慢放 / 停',run:()=>{
   const p=active()
   go('angle',1440,Math.max(.3,(1440-(p.angle===1440?0:p.angle))/p.speed),p.angle===1440?0:p.angle,'linear')
  }})
 }
 if(id==='solarBench'){
  const origin=V(-.996,.14,.004),along=V(0,Math.cos(.824),Math.sin(.824)),meter=lcd(ctx,4,2.071,-.588,-.962,1.534,.421)
  linear([0,1,3],'tilt',45,'x')
  linear([2,4,5],'sun',469)
  const metal=parts[5].pivot.children.find(n=>n.material?.userData.kind==='wax')
  translucent(5,.37)
  let last=''
  pose=p=>{
   const a=(p.tilt*rad-.542),P=p.sun*.30*Math.cos(p.tilt*rad),value=P.toFixed(1)
   turn(0,a,origin,along);turn(1,a,origin,along)
   for(const mat of parts[1].mats){mat.emissive.set(0x00df9e);mat.emissiveIntensity=.251}
   for(const mat of parts[2].mats){
    mat.color.setScalar(.16+p.sun/1200)
    mat.emissive.set(0xffa324);mat.emissiveIntensity=.346*p.sun/1000
   }
   for(const mat of parts[5].mats)if(mat.userData.kind==='ice'||mat.userData.kind==='wax'){
    mat.emissive.set(0xffbf46);mat.emissiveIntensity=P/230
    mat.color.setScalar(.33+.45*P/230)
   }
   if(metal)metal.visible=P>3
   if(last!==value){
    last=value
    meter((g,w,h)=>{
     g.fillStyle='#0d2131';g.fillRect(0,0,w,h)
     g.font='bold 70px sans-serif';g.fillStyle=P?'#95f3db':'#8db0af'
     g.textAlign='right';g.fillText(value,.764*w,.741*h)
     g.font='bold 42px sans-serif';g.fillStyle='#f1ffff';g.fillText('W',w*.943,h*.713)
    })
   }
  }
  actions.push({name:'转向光源',run:()=>go('tilt',0)},{name:'开灯 / 关灯',run:()=>params({sun:active().sun?0:800})})
 }
 if(id==='acDynamo'){
  const motor=V(-1.122,0,.054),meter=V(2.317,-.207,.257)
  spin([0,2,4],'angle',motor,-1)
  linear([1,5,6],'speed',66)
  pose=p=>{
   for(const i of [0,2,4])turn(i,-p.angle*rad,motor)
   const e=.5*Math.PI*p.speed/30*Math.sin(p.angle*rad)
   turn(5,(90-12.8*e)*rad,meter)
  }
  actions.push({name:'慢放 / 停',run:()=>{
   const p=active()
   if(!p.speed){ctx.explain('转轴静止','先调高转速，再启动慢放。');return}
   go('angle',p.angle+360,Math.min(13.8,338/p.speed),p.angle,'linear',360)
  }},{name:'翻转半周',run:()=>go('angle',active().angle+180,1.409,active().angle,'soft',360)})
 }
 if(id==='damSection'){
  const axis=V(.982,-1.483,-.752)
  spin([3],'phase',axis,-1,360)
  linear([0,1],'head',1/.075)
  linear([2,4],'flow',19,'x')
  pose=p=>{
   const depth=(p.head*.075-1.197+.612)
   extend(0,depth/(1.053+.612),'y',-.612)
   turn(3,-p.phase*rad,axis)
  }
  actions.push({name:'启动 / 暂停',run:()=>{
    const p=active()
    if(!p.flow){ctx.explain('水流停止','恢复流量后再观察水轮机。');return}
    go('phase',p.phase+1080,Math.min(13.1,99/p.flow),p.phase,'linear',360)
  }})
 }
 if(id==='lightMix'){
  const draw=lcd(ctx,3,0,1.046,.202,5.489,3.536,178)
  const keys=['red','green','blue'],palette=[0xff240d,0x23ff76,0x164dff]
  const centers=[[-.689,.783],[0,-.249],[.689,.783]]
  for(let j=0;j<3;j++){
   linear([j],keys[j],67)
   translucent(j,.108,'ice',false)
   for(const o of parts[j].pivot.children)if(o.material?.userData.kind==='ice')o.raycast=()=>{}
  }
  let last=''
  pose=p=>{
    const vals=keys.map(k=>p[k]/100),stamp=vals.join()
    for(let j=0;j<3;j++){
     const v=vals[j]
     for(const node of parts[j].pivot.children)if(node.material?.userData.kind==='ice')node.visible=v>0
     for(const m of parts[j].mats)if(m.userData.kind==='ice'||m.userData.kind==='resin'){
       m.emissive.set(palette[j]);m.emissiveIntensity=.729*v
       if(m.userData.kind==='ice')m.opacity=.088*v
       else m.color.setScalar(.052+.643*v)
     }
    }
    if(last===stamp)return
    last=stamp
    draw((g,w,h)=>{
     g.fillStyle='#091425';g.fillRect(0,0,w,h)
     g.globalCompositeOperation='lighter'
     for(let j=0;j<3;j++){
      const x=w*.5+centers[j][0]*(w/5.489),y=h*.5-(centers[j][1]-.202)*(h/3.536)
      const r=1.122*w/5.489
      const c=g.createRadialGradient(x,y,0,x,y,1.06*r),col=vals.map((v,k)=>j===k?Math.round(Math.sqrt(v)*247):0).join(',')
      for(const [f,a]of [[0,1],[.941,.987],[.944,.791],[.95,.103],[1,0]])c.addColorStop(f,'rgba('+col+','+a+')')
      g.fillStyle=c;g.fillRect(x-r*1.08,y-r*1.08,r*2.16,r*2.16)
     }
    })
  }
  select=(i,p)=>i<3?{[keys[i]]:p[keys[i]]?0:100}:null
  actions.push({name:'三色全开',run:()=>params({red:100,green:100,blue:100,part:3})},{name:'全部关灯',run:()=>params({red:0,green:0,blue:0})})
 }
 if(id==='liftDynamometer'){
  const pulley=V(-.6305,0,2.129),clock=V(1.974,-.154,.211)
  const meter=lcd(ctx,10,1.974,-.425,-1.423,1.764,.492)
  const distance=t=>t<1.5?t*t:t<4.5?t*3-2.25:13.5-(6-t)**2
  const direction=p=>p.travel?-1:1
  const height=(t,p)=>(distance(t)/13.5-.5)*1.76*direction(p)
  const moment=s=>s<2.25?Math.sqrt(s):s<=11.25?(s+2.25)/3:6-Math.sqrt(13.5-s)
  r.bind([0,1,2,3,5,6,7,8],(a,i,q)=>{
    const d=(i===2||i===3?-1:1)*direction(q),start=distance(q.elapsed)
    return b=>params({elapsed:moment(Math.max(0,Math.min(13.5,start+(b.y-a.y)*d*13.5/1.76)))})
  })
  linear([9,10],'load',27)
  let last=''
  translucent(0,.161)
  pose=p=>{
   const t=p.elapsed,dy=height(t,p),a=(t===0||t>=6?0:t<1.5?2:t<4.5?0:-2)*direction(p)
   const F=p.load*(10+a)
   for(const i of [0,5,6])move(i,0,0,dy)
   move(2,0,0,-dy)
   extend(1,1-dy/(2.129-1.037),'y',2.129)
   extend(3,1+dy/(2.129-.624),'y',2.129)
   turn(4,-dy/.6805,pulley)
   extend(7,F/685,'y',-.691);parts[7].pivot.position.y+=dy
   extend(8,p.load/68.5,'y',.413);parts[8].pivot.position.y+=dy
   turn(9,(218-256*F/1000)*rad,clock)
   const key=F+'|'+t
   if(last!==key){
    last=key
    meter((g,w,h)=>{
     g.fillStyle='#102b3e';g.fillRect(0,0,w,h)
     g.textAlign='center'
     g.font='bold 59px sans-serif'
     g.fillStyle=a>0?'#ffe599':a<0?'#99e1ff':'#a1f5de'
     g.fillText(F+' N',w*.5,h*.62)
     g.fillStyle='#d5ebf6';g.font='29px sans-serif';g.fillText(t.toFixed(2)+' s',w*.5,h*.913)
    })
   }
  }
  select=(i,p)=>i===6?{load:p.load>=80?40:p.load+5}:null
  actions.push({name:'运行 / 停',run:()=>go('elapsed',6,active().elapsed===6?6:6-active().elapsed,active().elapsed===6?0:active().elapsed,'linear')},{name:'换向',run:()=>params({travel:1-active().travel,elapsed:0})})
 }
 if(id==='thermalStrip'){
  const left=-2.179,center=.441,L=3.815,pivot=V(1.636,-.025,center)
  const beams=[]
  for(let i=0;i<2;i++){
    for(const obj of parts[i].pivot.children)if(obj.isMesh){
     const g=obj.geometry,a=g.attributes.position,b=g.attributes.normal
     beams.push({a,b,g,xx:a.clone(),norm:b.clone()})
    }
  }
  linear([0,1,2,3],'temp',-79)
  linear([5],'temp',52,'x')
  const screen=lcd(ctx,5,-.259,-.792,-1.065,1.317,.299,263)
  let old=-999
  pose=p=>{
    const angle=(20-p.temp)*.00523,k=angle/L
    if(old===p.temp)return
    old=p.temp
    const xy=(x,y=0)=>{
      const a=x*k
      if(!k)return [x+left,center+y]
      return [left+Math.sin(a)/k-y*Math.sin(a),center+(1-Math.cos(a))/k+y*Math.cos(a)]
    }
    for(const {a,b,g,xx,norm} of beams){
      for(let i=0;i<a.count;i++){
       const x=xx.getX(i)-left,y=xx.getY(i)-center
       const [X,Y]=xy(x,y),n=norm.getX(i),m=norm.getY(i)
       const c=Math.cos(k*x),s=Math.sin(k*x)
       a.setXY(i,X,Y);b.setXY(i,c*n-s*m,s*n+c*m)
      }
      a.needsUpdate=b.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
    }
    for(let i=0;i<2;i++){
      const [x,y,z]=parts[i].cfg.pin,[u,v]=xy(x-left,y-center)
      parts[i].pin.position.set(u,v,z)
    }
    const [x,y]=xy(L)
    turn(2,angle,pivot,front,V(x,-.025,y))
    for(const v of parts[5].mats)if(v.userData.kind==='wax'){
     v.color.set(p.temp<20?0x69d5ff:0xffedb1)
     v.emissive.set(p.temp<20?0x339def:0xff491c)
     v.emissiveIntensity=Math.abs(p.temp-20)/87
    }
    screen((g,w,h)=>{
     g.fillStyle='#0d2535';g.fillRect(0,0,w,h)
     g.font='bold 65px sans-serif';g.fillStyle=p.temp<=20?'#c9fcff':'#ffdfa7';g.textAlign='center'
     g.fillText(p.temp+' °C',w*.5,h*.799)
    })
  }
  actions.push({name:'升温 / 冷却',run:()=>go('temp',active().temp>=98?-20:100,3.6)},{name:'回到室温',run:()=>params({temp:20})})
 }
 if(id==='echoSounder'){
  const display=lcd(ctx,5,2.126,-.507,.212,2.224,1.414,276)
  linear([0,1,3],'distance',200,'x')
  linear([4,5],'velocity',68)
  r.bind([2],(a,i,p)=>v=>params({pulse:p.pulse+(v.y-a.y)*(p.pulse<50?-1:1)*50/((60+p.distance*.2)*.017)}))
  translucent(4,.18);translucent(4,.232,'resin',false)
  const pt=V(-1.45,0,0)
  let prev=''
  pose=(p,solo)=>{
   const dx=(p.distance-150)*.005,depth=60+.2*p.distance,d=depth*.017,back=p.pulse>50
   const t=depth*2e3/p.velocity,progress=(back?100-p.pulse:p.pulse)*.02
   move(0,dx);move(1,dx)
   turn(2,back?Math.PI:0,pt,front,V(-1.45+dx,0,.798-d*progress))
   parts[3].pin.position.set(-1.45+dx,.798-d,.012)
   for(const mat of parts[2].mats){mat.emissive.set(back?0x39f3b4:0xff8513);mat.emissiveIntensity=.46}
   const stamp=[p.distance,p.velocity,p.pulse].join('/')
   if(stamp===prev)return
   prev=stamp
   display((g,w,h)=>{
    g.fillStyle='#082838';g.fillRect(0,0,w,h)
    g.scale(w/630,h/395)
    const X=t=>49+2.59*t
    g.lineWidth=1.46;g.strokeStyle='#275263';g.textAlign='center';g.font='22px sans-serif'
    for(let i=0;i<=10;i++){
      const x=X(20*i)
      g.beginPath();g.moveTo(x,85);g.lineTo(x,306);g.stroke()
      if(i%2===0){g.fillStyle='#beebee';g.fillText(i*20,x,345)}
    }
    for(let j=0;j<=5;j++)g.fillRect(49,86+44*j,521,1.1)
    g.font='bold 34px sans-serif';g.fillStyle='#a2f7dd';g.textAlign='left'
    g.fillText(t.toFixed(1)+' ms',42,58)
    g.fillStyle='#ffc46c';g.textAlign='right';g.fillText(depth+' m',575,58)
    g.lineWidth=4.9;g.strokeStyle='#50d8be';g.beginPath()
    for(let i=-10;i<206;i+=.22){
     const wave=v=>Math.exp(-.078*v*v)*Math.cos(v*2.16)
     const y=197+96*wave(i)+70*wave(i-t)+2.13*Math.cos(i*.723)
     g.lineTo(X(i),y)
    }
    g.stroke()
    g.fillStyle='#ffb955';g.fillRect(X(t*p.pulse/100)-2,76,4,235)
    g.fillStyle='#d3e3ee';g.font='bold 24px sans-serif';g.fillText('t / ms',578,380)
   })
  }
  actions.push({name:'发出脉冲',run:()=>go('pulse',100,3.77,0,'linear')})
 }
 return {actions,select,update(p,t,show,solo){r.update(p,solo);pose(p,solo,show)},tick,running,dispose:()=>{r.dispose();release()}}
}

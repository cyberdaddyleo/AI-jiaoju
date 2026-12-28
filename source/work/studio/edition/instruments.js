import {rippleField} from './ripples.js'
import {lcd} from './meters.js'
import {rig} from './drive.js'

function screen(g,w,h,base='#0a2234'){
 g.fillStyle=base;g.fillRect(0,0,w,h)
 const txt=(s,x,y,size,color='#fff',align='center',weight=600)=>{
  g.textAlign=align;g.textBaseline='middle'
  g.fillStyle=color;g.font=weight+' '+size+'px system-ui,"PingFang SC",sans-serif'
  g.fillText(s,x,y)
 }
 const line=(x,y,a,b,col='#30748d',d=2)=>{
  g.strokeStyle=col;g.lineWidth=d;g.beginPath();g.moveTo(x,y);g.lineTo(a,b);g.stroke()
 }
 return {txt,line}
}
export function instruments(ctx){
 const {id,parts,T,params}=ctx,r=rig(ctx)
 const {V,turn,spin,linear,move,extend,go,active,front,up,right}=r,actions=[]
 const rad=Math.PI/180,tau=2*Math.PI
 let pose=()=>{},select=null,release=()=>{},tick=r.tick,running=r.running
 if(id==='scaleReader'){
  const displays=[-1.51,1.51].map((x,j)=>lcd(ctx,4+j,x,-.181,1.25,2.426,.988,264))
  const toggle=()=>({showScale:1-active().showScale})
  linear([1,2],'fromCm',1/.76,'x')
  linear([3],'sizeCm',1/.76,'x')
  select=i=>i>=4&&i<=5?toggle():{}
  let last=''
  pose=p=>{
    const dx=(p.fromCm-1.2)*.76,dy=dx+(p.sizeCm-4.45)*.76
    move(2,dx);move(3,dy)
    const ratio=p.sizeCm/4.45
    extend(1,ratio,'x',-2.128)
    parts[1].pivot.position.x+=dx
    const sig=[p.fromCm,p.sizeCm,p.showScale].join()
    if(last===sig)return
    last=sig
    displays.forEach((paint,i)=>paint((g,w,h)=>{
     g.scale(w/640,h/260)
     const ink=i?'#c44919':'#096f65',v=Math.round((p.fromCm+(i?p.sizeCm:0))*100)
     const {txt,line}=screen(g,640,260,'#fff6dd')
     g.fillStyle=ink;g.fillRect(0,0,640,87)
     txt(i?'右端':'左端',24,44,44,'#fff','left')
     txt(p.showScale?(v/100).toFixed(2)+' cm':'cm',615,44,50,'#fff','right',700)
     const start=Math.floor(v/10)*10
     line(0,103,640,103,'#4b3d2e',4)
     for(let j=start-40;j<=start+40;j+=10){
      if(j<0||j>800)continue
      const x=320+(j-v)*8.32,big=j%50===0
      line(x,105,x,big?199:165,'#142935',big?6:4)
      if(x>28&&x<613&&(big||j===start||j===start+10))txt((j/100).toFixed(1),x,226,37,'#243949')
     }
     line(320,92,320,178,i?'#ef5410':'#049888',6)
     g.fillStyle=ink;g.beginPath();g.moveTo(306,171);g.lineTo(334,171);g.lineTo(320,196);g.fill()
    }))
  }
  actions.push({name:'核对读数',run:()=>params(toggle())},{name:'移到零点',run:()=>go('fromCm',0,.9)})
 }
 if(id==='stopwatchBench'){
  const origin=V(-1.66,-.037,1.589),bearing=V(1.526,-.264,.34),display=lcd(ctx,6,1.526,-.175,-1.145,2.517,.676,224)
  const count=p=>[1,5,10,20][p.runs],seconds=p=>tau*Math.sqrt(p.cord/980),swing=9*rad
  const run=()=>{
   const p=active(),from=p.fraction<100?p.fraction:0
   go('fraction',100,Math.max(.08,(1-from/100)*seconds(p)*count(p)),from,'linear')
  }
  select=i=>{if(i===5)run();return {}}
  r.bind([2],(a,i,p)=>b=>{
   const n=count(p),turns=p.fraction*.01*n
   const k=Math.min(n-1,Math.floor(turns)),back=turns-k>.5
   const v=Math.asin(Math.max(-1,Math.min(1,(b.x-origin.x)/(.028*p.cord))))/swing
   const arc=Math.acos(Math.max(-1,Math.min(1,v)))/tau
   params({fraction:(k+(back?1-arc:arc))*100/n})
  })
  linear([1],'cord',-1/.028)
  r.bind([4],(a,i,p)=>{
   const az=b=>Math.atan2(b.y-bearing.y,b.x-bearing.x)
   let angle=az(a),sum=p.fraction
   return b=>{
    const next=az(b),delta=next-angle
    sum-=Math.atan2(Math.sin(delta),Math.cos(delta))*6000/(tau*seconds(p)*count(p))
    angle=next;params({fraction:sum})
   }
  })
  pose=p=>{
   const n=count(p),u=p.fraction/100,t=seconds(p)*n*u+(u===1?p.biasMs/1000:0)
   const bob=origin.clone(),theta=swing*Math.cos(tau*n*u),L=p.cord*.028
   bob.x+=L*Math.sin(theta);bob.y-=L*Math.cos(theta)
   turn(1,theta,origin)
   const holder=parts[1].pivot
   holder.scale.y=p.cord/100
   holder.position.copy(origin).multiply(holder.scale).applyQuaternion(holder.quaternion).negate().add(origin)
   turn(2,theta,V(-1.66,-.037,1.589-2.8),front,bob)
   turn(4,-tau*t/60,bearing)
   move(5,0,0,r.running()?-.052:0)
   display((g,w,h)=>{
    const {txt}=screen(g,w,h)
    txt(t.toFixed(2)+' s',w*.066,h*.494,h*.475,'#aeffed','left')
    txt(Math.floor(n*u+1e-7)+' / '+n,w*.763,h*.379,h*.277,'#ffcf7d')
    txt('完整往返',w*.763,h*.725,h*.201,'#e3eeee')
   })
  }
  actions.push({name:'计时 / 暂停',run},{name:'归零',run:()=>{if(r.running())run();params({fraction:0})}})
 }
 if(id==='riderScale'){
  const mark=lcd(ctx,2,-1.715,-.435,1.174,.612,.292,388)
  const clear={w5:0,w10:0,w20:0,w50:0,rider:0}
  const keys=['w50','w20','w10','w5'],arm=1.715,pivot=V(0,0,.126)
  const pos=[[-1.298,-.325,.293],[-.386,.357,.241],[.363,-.31,-.371],[1.069,.331,-.37]]
  const aim=p=>[36.4,72.8,57.6][p.sample]
  const slope=p=>Math.max(-.13,Math.min(.13,(aim(p)-p.w50*50-p.w20*20-p.w10*10-p.w5*5-p.rider)*.035))
  let prev=-1
  select=(i,p)=>i===2?{sample:(p.sample+1)%3,...clear}:i>=4&&i<=7?{[keys[i-4]]:1-p[keys[i-4]]}:{}
  linear([8],'rider',5/arm,'x')
  r.bind([9],(a,i,p)=>b=>params({rider:5/arm*(b.x*Math.cos(slope(p))+(b.y-.126)*Math.sin(slope(p)))}))
  pose=p=>{
   const a=slope(p),c=Math.cos(a),s=Math.sin(a)
   for(const i of [0,1,8,9])turn(i,a,pivot)
   for(const side of [-1,1])move(side<0?2:3,side*arm*(c-1),0,side*arm*s)
   pos.forEach(([x,dx,dy],j)=>p[keys[j]]?move(j+4,arm*c+dx-x,.493+dy,2.198+arm*s):move(j+4))
   const d=arm*p.rider/5
   parts[8].pivot.position.x+=d*c;parts[8].pivot.position.y+=d*s
   if(prev!==p.sample)mark((g,w,h)=>{
    const {txt}=screen(g,w,h,'#124863')
    txt('ABC'[p.sample],w/2,h/2,h*.78,'#dcffff')
    prev=p.sample
   })
  }
  const solve=()=>params([{w50:0,w20:1,w10:1,w5:1,rider:1.4},{w50:1,w20:1,w10:0,w5:0,rider:2.8},{w50:1,w20:0,w10:0,w5:1,rider:2.6}][active().sample])
  actions.push({name:'卸下砝码并归零',run:()=>params(clear)},{name:'示范调平',run:solve})
 }
 if(id==='trainPair'){
  const board=lcd(ctx,2,0,1.718,1.085,2.301,.547,260)
  const ref=p=>[0,p.blueV,p.orangeV][p.refer]
  const play=()=>{const p=active(),t=p.travel>=2.6?0:p.travel;go('travel',2.6,(2.6-t)*1.482,t,'linear')}
  const convert=.036,vel=p=>[p.blueV,p.orangeV,0,0,0].map(v=>v-ref(p))
  r.bind([0,1,2,3,4],(a,i,p)=>{
   const u=vel(p)[i]
   if(!u)return b=>params({travel:p.travel+(b.x-a.x)*1.4})
   return b=>params({travel:p.travel+(b.x-a.x)/(convert*u)})
  })
  select=i=>({refer:i<2?i+1:0})
  let last=-1
  pose=p=>{
   const v=vel(p),d=p.travel*convert
   for(let i=0;i<3;i++)move(i,v[i]*d)
   move(4,((v[4]*d+.1555+1.866)%.311)-.1555)
   if(last!==p.refer){
    board((g,w,h)=>{
     const {txt}=screen(g,w,h,['#155569','#0b648b','#9b400b'][p.refer])
     txt(['站台','蓝车','橙车'][p.refer]+' · 参照物',w*.5,h*.49,h*.469,'#fffbd9')
    })
    last=p.refer
   }
  }
  actions.push({name:'运行 / 暂停',run:play},{name:'回到起点',run:()=>{if(r.running())play();params({travel:0})}})
 }
 if(id==='alpinePressure'){
  const board=lcd(ctx,7,0,-1.578,-.878,4.383,.646,221)
  linear([6,0],'loadN',730)
  r.bind([1,3,4,5],(a,i,p)=>b=>params({contact:p.contact+(a.x<0?-1:1)*(b.x-a.x)*100/2.392}))
  select=(i,p)=>i===0?{loadN:p.loadN>=900?300:p.loadN+100}:{}
  const low=new T.Color('#40d9c1'),high=new T.Color('#ed3e14')
  let last=''
  pose=p=>{
   const k=p.contact/100,s=.002*p.contact,v=p.loadN/s/1000
   for(const i of [1,5])extend(i,k,'x',0)
   for(const i of [3,4])move(i,(k-1)*(i===3?2.392:-2.392))
   extend(6,p.loadN/600,'y',1.224)
   for(const mat of parts[5].mats)mat.color.copy(low).lerp(high,Math.min(v/8,1))
   if(last!==[k,v].join())board((g,w,h)=>{
    const {txt,line}=screen(g,w,h)
    txt('S  '+s.toFixed(3)+' m²',w*.251,h*.49,h*.402,'#a3efe2')
    line(.502*w,.165*h,.502*w,.83*h,'#31536a',3)
    txt(v.toFixed(2)+' kPa',w*.749,h*.484,h*.473,'#ffcd80')
    last=[k,v].join()
   })
  }
  actions.push({name:'短板 / 长板',run:()=>go('contact',active().contact>=81?50:100,.97)})
 }
 if(id==='noiseGate'){
  const marks=parts[4].pivot.children.filter(x=>x.isMesh),floor=-1.04,from=-.373,end=.558,line=from+(end-from)*1.116/3.209
  linear([1],'barrier',1)
  const changeEar=()=>params({protect:1-active().protect})
  select=(i,p)=>i===0?{quiet:1-p.quiet}:i===2||i===3?{protect:1-p.protect}:{}
  let ac,signal,source,tone
  function level(p){
   const h=Math.max(0,floor+p.barrier-line)
   const ratio=(p.quiet?.53:1)*(p.protect?.286:1)/(1+.98*h)
   if(!ac||!signal)return
   signal.gain.setTargetAtTime(.137*ratio,ac.currentTime,.03)
   tone.frequency.setTargetAtTime(3250/((p.protect?2.7:1)*(1+h*1.74)),ac.currentTime,.03)
  }
  const play=async()=>{
   const Audio=window.AudioContext||window.webkitAudioContext
   if(!Audio)throw new Error()
   ac??=new Audio()
   if(ac.state==='suspended')await ac.resume()
   if(!ac)return
   if(source){source.stop();source.disconnect()}
   if(!signal){
    signal=ac.createGain();signal.gain.value=0
    tone=ac.createBiquadFilter();tone.type='lowpass';tone.Q.value=.54
    tone.connect(signal);signal.connect(ac.destination)
   }
   level(active())
   const sr=ac.sampleRate,samples=ac.createBuffer(1,sr*3,sr),a=samples.getChannelData(0)
   let u=0
   for(let i=0;i<a.length;i++){
    const t=i/sr,k=t%(.435),b=tau*t*(107-3*t)
    u=.914*u+.086*(Math.random()*2-1)
    const w=.73*Math.exp(-k*24)+.64*Math.exp(-Math.abs(k-.092)*39)+.109
    a[i]=Math.min(1,t*13,(3-t)*5)*(.379*(Math.random()-.5)+1.26*u+.1*Math.sin(b)+.093*Math.sin(b*2.043)+w*Math.sin(2.37*b))
   }
   const voice=source=ac.createBufferSource()
   voice.buffer=samples;voice.connect(tone);voice.start()
   voice.onended=()=>{voice.disconnect();if(source===voice)source=null}
  }
  release=()=>{if(ac){ac.close().catch(()=>{});ac=null}source=null}
  pose=(p,solo)=>{
   const z=Math.max(line,p.barrier+floor)
   extend(1,p.barrier/2.04,'y',floor)
   if(!p.protect&&!solo)move(3,1.03,-1.274,-1.478)
   else move(3)
   for(const o of marks){
    const left=o.name.endsWith('_v0'),x=left?-1.116:2.093,dy=(left?from:end)-z,d=Math.hypot(x,dy)
    o.scale.x=d;o.rotation.z=Math.atan2(dy*Math.sign(x),Math.abs(x));o.position.y=z
    o.material.emissive.set('#ff7c08');o.material.emissiveIntensity=.329
   }
   parts[4].pin.position.set(-.617,z+(from-z)*.617/1.116,.229)
   for(const mat of parts[0].mats)mat.color.set(p.quiet?'#94cbbf':'#ffffff')
   level(p)
  }
  actions.push({name:'试听 3 秒',run:()=>play().catch(()=>ctx.explain('暂未发声','请检查声音权限后重试。'))},{name:'升降屏障',run:()=>go('barrier',active().barrier>1.28?.16:2.64,1.48)},{name:'戴上 / 摘下',run:changeEar})
 }
 if(id==='perceivedColor'){
  const masks=[7,1,2,4,3,6,5],names=['白','红','绿','蓝','黄','青','品红']
  const buttons=parts[5].pivot.children.filter(o=>o.isMesh)
  const next=()=>params({lampHue:(active().lampHue+1)%7})
  for(const mesh of buttons){
   const j=Number(mesh.name.at(-1))
   Object.assign(mesh.userData,{pick:()=>params({lampHue:j}),tip:names[j]+'光',cursor:'pointer'})
  }
  for(const o of parts[4].pivot.children)if(o.isMesh&&o.material.userData.kind==='ice'){
   Object.assign(o.material,{transparent:true,opacity:.086,depthWrite:false,roughness:1,side:T.FrontSide})
   o.castShadow=false
   o.userData.skipReflect=true
   o.raycast=()=>{}
  }
  select=(i,p)=>i===4?{lampHue:(p.lampHue+1)%7}:{}
  pose=(p,solo)=>{
   const mask=masks[p.lampHue],c=new T.Color().setRGB(mask&1?1:.008,mask&2?1:.008,mask&4?1:.008)
   for(const mat of parts[4].mats){
    if(!['ice','resin'].includes(mat.userData.kind))continue
    mat.color.copy(c);mat.emissive.copy(c);mat.emissiveIntensity=mat.userData.kind==='ice'?.255:.49
   }
   for(let i=0;i<4;i++)for(const mat of parts[i].mats){
    const dark=i<3&&!(mask&(1<<i)),leaf=i===0&&mat.userData.kind==='resin'
    const showLeaf=leaf&&mask&2
    mat.color.copy(c).multiplyScalar(dark&&!showLeaf?.029:1)
    mat.emissiveIntensity=0;mat.roughness=dark&&!showLeaf?.889:i>=2?.255:.421
   }
   for(const mesh of buttons){
    const on=mesh.name.endsWith('_v'+p.lampHue)
    mesh.position.z=on?.077:0
    mesh.material.emissive.copy(c);mesh.material.emissiveIntensity=on?.169:0
   }
   parts[5].pin.position.x=(p.lampHue-3)*.74
  }
  actions.push({name:'下一种光',run:next},{name:'回到白光',run:()=>params({lampHue:0})})
 }
 if(id==='wattHour'){
  const board=lcd(ctx,0,-2.819,-.984,.959,2.592,1.011,258)
  const fields=['heater','bulb','fanOn'],onWatts=p=>p.heater*1000+p.bulb*200+p.fanOn*50
  const menus=[-.156,1.721,3.537].map((x,i)=>{
   const draw=lcd(ctx,6,x,-1.325,-1.317,1.226,.341,243)
   const obj=parts[6].pivot.children.at(-1)
   obj.userData.pick=()=>params({[fields[i]]:1-active()[fields[i]]})
   obj.userData.cursor='pointer';obj.userData.tip='开关用电器'
   return draw
  })
  const light=new T.PointLight(0xffc669,0,2.262,1.642)
  light.position.copy(V(1.724,-.066,.41))
  ctx.assembly.add(light)
  select=(i,p)=>{const k=fields[Math.min(i-2,2)];return k?{[k]:1-p[k]}:{}}
  const play=()=>{
   const p=active(),from=p.useSec>=3600?0:p.useSec
   go('useSec',3600,(3600-from)/16,from,'linear')
  }
  linear([0,1],'useSec',1275,'x')
  let prior=''
  pose=(p,solo)=>{
   const W=onWatts(p),E=W*p.useSec/3.6e6,cycles=600*E
   turn(1,tau*cycles,V(-2.819,-.388,-.141),up)
   turn(5,p.fanOn*p.useSec*.857,V(3.537,0,.419))
   light.intensity=p.bulb&&!solo?.698:0
   for(const i of [2,3]){
    const on=i===2?p.heater:p.bulb
    for(const o of parts[i].pivot.children){
     if(!o.isMesh)continue
     const m=o.material,f=m.userData.kind
     if(f==='resin'){
      m.color.set(on?'#ffffff':'#433831')
      m.emissive.set(i===3?'#ffcf67':'#ff5814');m.emissiveIntensity=on?(i===3?3.6:.941):0
     }
     if(f==='ice'){
      Object.assign(m,{transparent:true,side:T.FrontSide,depthWrite:false,opacity:on?.511:.264,roughness:.14})
      o.castShadow=false;m.color.set(on?'#ffb754':'#c4edff');m.emissive.set('#ffb83f');m.emissiveIntensity=on?.741:0
     }
    }
   }
   if(prior!==W){
    menus.forEach((paint,i)=>paint((g,w,h)=>{
     const on=p[fields[i]]
     const {txt}=screen(g,w,h,on?'#007672':'#122b3c')
     txt([1000,200,50][i]+' W',w*.5,h*.51,h*.521,on?'#ffffff':'#a3cbd3')
    }))
    prior=W
   }
   board((g,w,h)=>{
    g.scale(w/720,h/280)
    const {txt,line}=screen(g,720,280,'#efeada')
    txt('kW·h',35,38,40,'#16354a','left',700)
    txt('600 r / (kW·h)',683,38,36,'#32485e','right')
    let values=(128+E).toFixed(3).replace('.','').padStart(8,'0')
    for(let i=0;i<8;i++){
     const x=23+i*83+(i>=5?16:0)
     g.fillStyle=i>=5?'#ad4326':'#1b3241';g.fillRect(x,76,79,114)
     txt(values[i],x+39.5,134,86,'#fff','center',700)
    }
    txt('·',443,167,55,'#192e37')
    txt(W+' W',34,232,46,'#015459','left')
    txt(+cycles.toFixed(2)+' 圈',683,232,45,'#173a50','right')
   })
  }
  actions.push({name:'16 倍计时 / 暂停',run:play},{name:'计时清零',run:()=>{if(r.running())play();params({useSec:0})}})
 }
 if(id==='waveTank'){
  const paint=rippleField(T,parts)
  const play=()=>{const t=active().motion;go('motion',t+2160,7.8,t,'linear',360)}
  select=i=>{if(i===0||i>=3&&i<=4)play();return {}}
  linear([0],'lambda0',5,'x')
  r.bind([1,2],(a,i,p)=>b=>params({aperture:p.aperture+(b.z-a.z)*(i===1?-20:20)}),up)
  linear([3,4],'motion',342,'x')
  pose=(p,solo)=>{
   const d=p.aperture*.05,k=(2.363-d)/1.854
   for(let i of [1,2]){
    const s=i===1?1:-1
    for(const mesh of parts[i].pivot.children)if(mesh.isMesh){
     const gate=mesh.name.endsWith('_v0')
     mesh.scale.z=gate?k:1
     mesh.position.z=-s*(gate?2.363*(1-k):d-.5)
    }
    parts[i].pin.position.z=-s*(d+.174)
    parts[i].pin.position.y=.629
   }
   move(0,0,0,.059*Math.cos((-3.387+.506)*tau/(p.lambda0*.1)-rad*p.motion))
   paint(p)
  }
  actions.push({name:'慢放 / 暂停',run:play},{name:'宽缝 / 窄缝',run:()=>go('aperture',active().aperture>=18?6:34,1.418)})
 }
 if(id==='crystalHeat'){
  const faces=[-2.037,2.037].map(x=>lcd(ctx,6,x,-.799,-1.703,1.826,.354,284))
  faces.forEach((fn,j)=>fn((g,w,h)=>{
   const {txt}=screen(g,w,h,j?'#7f431f':'#0d5365')
   txt(j?'B    云母':'A    玻璃',w*.5,h*.483,h*.693,'#fff6e2')
  }))
  const play=()=>{const f=active().warm;go('warm',100,3.741,f>=100?0:f,'linear')}
  select=(i,p)=>{
   if(i===4)play()
   return i===1||i===5?{axisDeg:(p.axisDeg+45)%180}:{}
  }
  r.bind([5],(a,i,p)=>{
   const v=V(0,0,.189),ang=q=>Math.atan2(q.y-v.y,q.x)
   if(Math.hypot(a.x,a.y-v.y)<.092)return b=>params({axisDeg:((p.axisDeg+(b.x-a.x+a.y-b.y)*126)%180+180)%180})
   const start=ang(a)
   return b=>params({axisDeg:((p.axisDeg+(ang(b)-start)/rad)%180+180)%180})
  })
  r.bind([0,1,2,3],(a,i,p)=>{
   const x=i%2?2.037:-2.037
   const v=b=>Math.hypot(b.x-x,b.y-.161)
   return b=>params({warm:p.warm+93*(v(b)-v(a))})
  })
  pose=(p,solo)=>{
   const angle=p.axisDeg*rad
   turn(5,angle,V(0,0,.189))
   const s=.052+1.232*Math.sqrt(.01*p.warm)
   for(const j of [0,1]){
    const x=j?2.037:-2.037,axis=V(x,0,.161),theta=j?angle:0
    for(const o of parts[2+j].pivot.children){
     if(!o.name.endsWith('_v1'))continue
     o.material.emissive.set('#eb7725');o.material.emissiveIntensity=.306;o.visible=p.warm>0;o.scale.set(s*(j?1:.775),s*(j?.563:.775),1)
     o.rotation.z=theta
     o.position.copy(axis).multiply(o.scale).applyQuaternion(o.quaternion).negate().add(axis)
    }
   }
   for(const mat of parts[4].mats)if(mat.userData.kind==='resin'){
    mat.emissive.set('#ff400b');mat.emissiveIntensity=p.warm*.0063
   }
  }
  actions.push({name:'加热 / 暂停',run:play},{name:'转动 90°',run:()=>go('axisDeg',active().axisDeg+90,1.84,active().axisDeg,'soft',180)})
 }
 if(id==='spectrograph'){
  const lcdBeam=lcd(ctx,2,1.624,-.766,.421,4.942,2.617,292),start=V(-2.911,-.861,-1.341)
  const rest=[656.3,486.1,434.0,410.2],letter=['α','β','γ','δ']
  for(const m of parts[1].mats)if(m.userData.kind==='porcelain'){
   m.emissive.set('#ffdb7c');m.emissiveIntensity=1.067
  }
  linear([2,4,5],'zShift',1/24.1,'x')
  spin([3],'balmer',start,-1/90,4)
  const next=()=>params({balmer:(active().balmer+1)%4})
  select=(i,p)=>i===3?{balmer:(p.balmer+1)%4}:i<=1?{zShift:p.zShift>0?-.05:.1}:{}
  let sig=''
  pose=p=>{
   const z=p.zShift,b=p.balmer,t=rest[b],v=t*(1+z)
   turn(3,-b*tau/4,start)
   move(4,z*24.1)
   if([z,b].join()===sig)return
   sig=[z,b].join()
   lcdBeam((g,w,h)=>{
    g.scale(w/1240,h/656)
    const {txt,line}=screen(g,1240,656,'#0b172c')
    const X=v=>63+(v-380)*(1114/380)
    txt('H'+letter[b],55,68,83,'#fff','left',700)
    txt('z = '+(z>0?'+':'')+z.toFixed(3),1149,66,62,z<0?'#6cdafa':'#ff916b','right')
    txt('参考    '+t.toFixed(1)+' nm',57,153,47,'#bbdee9','left')
    const gradient=g.createLinearGradient(63,0,1177,0)
    for(const [l,c] of [[380,'#44378d'],[415,'#6652e1'],[460,'#2364f1'],[490,'#0fadf3'],[515,'#15d98e'],[546,'#9bd93c'],[580,'#ffdb3d'],[620,'#ff7237'],[663,'#e44135'],[710,'#ba3235'],[760,'#552238']])gradient.addColorStop((l-380)/380,c)
    for(const j of [0,1]){
     const y=j?341:192
     g.fillStyle=gradient;g.fillRect(63,y,1114,97)
     for(let i=0;i<4;i++){
      const x=X(rest[i]*(j?1+z:1))
      g.fillStyle='#040d20';g.fillRect(x-6,y,12,97)
      if(i===b){
       line(x-9,y-2,x-9,y+99,'#fff',4)
       line(x+9,y-2,x+9,y+99,'#fff',4)
      }
     }
    }
    g.setLineDash([16,9])
    for(const t of rest)line(X(t),290,X(t*(1+z)),340,t===rest[b]?'#fff':'#465c7d',t===rest[b]?6:3)
    g.setLineDash([])
    for(let i=380;i<=760;i+=10){
     const x=X(i),big=(i%50===0)
     line(x,454,x,big?483:468,'#8baece',big?4:2)
     if(big)txt(String(i),x,517,42,'#b3ccdc')
    }
    txt('观测    '+v.toFixed(1)+' nm',57,602,54,'#ffefc1','left')
    txt(z>0?'红移':z<0?'蓝移':'对齐',1178,598,58,z<0?'#6cdafa':z>0?'#ff916b':'#eef6fa','right')
   })
  }
  actions.push({name:'下一条氢线',run:next},{name:'蓝移至红移',run:()=>go('zShift',.15,4.521,-.05)},{name:'对齐',run:()=>params({zShift:0})})
 }
 return {actions,select,update(p,t,show,solo){r.update(p,solo);pose(p,solo,show)},tick,running,dispose:()=>{r.dispose();release()}}
}

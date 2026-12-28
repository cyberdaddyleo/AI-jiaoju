import {casework,chart,ink,blue,orange,sea,fmt} from './cabinet.js'
const {sin,cos,PI,max,min,abs,sqrt,round}=Math
const row=(n,f)=>Array.from({length:n},(_,i)=>f(i))
export async function vision(c){
 const {T,id,m,root,on,apply,next}=c
 const b=await casework(c,'vision'),{piece,group,rod,segment,ball,pin,change,vector}=b
 const face=group()
 const cup=piece('retina',0,0,0,1,0,face)
 cup.material.side=T.DoubleSide
 const nerve=piece('opticNerve',0,0,0,1,0,face)
 const iris=piece('ciliary'),cornea=piece('cornea'),lens=piece('crystal')
 const alpha=(m,o)=>{
   m.material.transparent=true;m.material.opacity=o;m.material.depthWrite=false
   m.material.side=T.DoubleSide;m.material.roughness=.232
 }
 alpha(cornea,.45);alpha(lens,.512)
 const scale=2.10922/182,D=230*scale
 const frame=piece('spectacle',-D,0,0,1,PI*.084)
 const choices=['concave','convex'].map(k=>piece(k,-D,0,0,1,PI*.084))
 choices.forEach(o=>alpha(o,.394))
 const lensTag=pin('角膜与晶状体',[.032,.504,.052],root,blue)
 const target=pin('视网膜',[2.064,.281,.017],face,orange)
 const dot=ball(.078,0xff6117,0,0,.16,root,{emissive:0x9b2709})
 const note=pin('焦点',[1.417,.018,.161],root,'#b23d1b')
 const holder=pin('加镜片',[-D-.019,.984,.047],root,ink)
 const layers=[-1,1].map(sign=>{
    const rays=row(3,()=>rod([-1,1,0],[1,1,0],.018,0xf5a000,root,{emissive:0x8a3900,emissiveIntensity:.45}))
    const end=row(6,()=>rod([0,0,0],[1,0,0],.013,0xc9591c))
    const direction=vector([-3.579,.292*sign,.141],[-3.336,.292*sign,.141],0xf6a409,root,.033)
    return {rays,end,direction,sign}
 })
 const lensType=['不加镜片','凹透镜','凸透镜']
 const choice=()=>next('glass')
 const match=p=>apply({glass:p.axis},'眼球放松看远处。光路按等效薄透镜示意，焦点与视网膜重合。')
 const axis=['比较眼轴长度','axis']
 c.identify([cup,target],'视网膜','视网膜上的感光细胞感受光刺激。眼睛放松看远处时，可比较焦点与视网膜的位置。',null,axis)
 c.identify(nerve,'视神经','把来自视网膜的神经信号传向大脑。')
 c.identify(iris,'睫状体','睫状肌参与调节晶状体的曲度，使远近不同的物体能在视网膜上成清晰的像。')
 c.identify(cornea,'角膜','眼球最前方的透明结构。入眼光线经过角膜时发生明显折射。')
 c.identify(lens,'晶状体','透明、有弹性，曲度可以改变，参与对光线的会聚。')
 c.identify(lensTag,'角膜与晶状体','光经过角膜、晶状体等结构折射后，在视网膜上成像。',null,axis)
 on([holder,frame,choices],choice)
 on([dot,note],match)
 let current=c.p
 return {view:[.028,.116,1],fit:1.126,center:[0,0,0],extent:[[-4.04,-1.34,-.21],[4.1,1.359,.381]],
  hint:'点眼球认结构 · 点外部镜片切换凹凸',actions:[{name:'匹配镜片',run:()=>match(current)}],
  update(p,t,s){
    current=p
    const d=[182,227,141][p.axis],f=[182,227,141][p.glass]
    const v=(1/f-1/182),h=.292/(1+230*v)
    face.scale.x=d/182
    frame.visible=p.glass!==0
    choices.forEach((o,j)=>o.visible=p.glass===j+1)
    const correct=d===f
    const dest=f*scale
    dot.position.set(dest,0,.161)
    dot.material.color.set(correct?0x27d59c:0xff6117)
    dot.material.emissive.set(correct?0x007967:0x88270a)
    change(target,'视网膜',s)
    change(lensTag,'角膜与晶状体',s)
    change(holder,lensType[p.glass],s)
    change(note,correct?'焦点在视网膜上':f<d?'焦点在视网膜前':'焦点在视网膜后',s,[dest,-.008,.161])
    for(const {rays,end,sign} of layers){
       const y=sign*h,H=.292*sign,z=.143,src=[-D,H,z],cut=[0,y,z]
       segment(rays[0],[-4.032,H,z],src);segment(rays[1],src,cut)
       segment(rays[2],cut,[d*scale,y*(1-d/f),z])
       const at=q=>[scale*(d+q*(f-d)),y*(1-d/f)*(1-q),z]
       end.forEach((o,i)=>{o.visible=f>d;if(o.visible)segment(o,at(i/6),at((i+.587)/6))})
    }
  }}
}

export async function impulses(c,instanceParts){
 const {T,id,root,on,apply,next}=c
 const reflex=id==='reflex',b=await casework(c,reflex?'pathway':'fieldMeter')
 const {piece,group,rod,segment,tube,vec,ball,add,pin,change,vector,imageSurface,cursor}=b
 const makeSignal=()=>{
   const lamp=ball(.112,0xff9e19,0,0,0,root,{emissive:0xdf5106,emissiveIntensity:.684})
   ball(1.67,0xffc13d,0,0,0,lamp,{transparent:true,opacity:.275,depthWrite:false})
   return lamp
 }

 if(!reflex){
   const neuron=add(await c.load('nerve.glb'));instanceParts(T,neuron)
   neuron.position.set(-2.116,.998,0)
   const {face,paint}=imageSurface(2.727,.591,.326,-.606,.18,neuron,970)
   paint(({text,line,rect})=>{
     rect(0,0,2.718,.576,.079,'#20425c')
     for(let i=0;i<=20;i++){
       const x=(i-10)*.115
       line([x,.263],[x,i%5?.184:.102],'#aedbdd',.014)
       if(i%5===0)text(String(i*5),x,-.081,.185,'#fff')
     }
   })
   const scale=group(-.824,0,.041,neuron)
   const lamp=makeSignal()
   const mark=rod([0,.071,.179],[0,-.409,.174],.019,0xf18e16,scale)
   const note=pin('传导距离',[0,.505,.176],scale,orange)
   const speed=pin('速度',[-1.491,-1.356,.125],neuron,blue)
   const soma=pin('细胞体',[-1.571,1.269,.012],neuron),terminal=pin('末梢',[1.954,1.297,.076],neuron)
   const plot=chart(c,b,{x:2.413,y:1.013,w:3.867,h:3.111,tilt:.169,intervals:4,unit:'距离 / cm',title:'耗时 / ms',select:a=>apply({a})})
   const position=v=>apply({a:100*(v.x/2.30+.5)})
   cursor(face,position)
   on([neuron.children.filter(o=>![face,scale,speed,note,soma,terminal].includes(o))],(_,q)=>q&&apply({a:(q.x+.824)/.023}),neuron)
   on([speed],()=>next('k',5))
   on(soma,()=>apply({a:0}))
   on(terminal,()=>apply({a:100}))
   let distance=0,ms=0,time=0,playing=false
   const point=u=>lamp.position.set(neuron.position.x-.824+.023*u,.017+neuron.position.y,.154)
   const play=()=>{if(!distance)return;time=0;playing=true;point(0);c.refresh()}
   on([lamp,note,mark],play)
   return {view:[.013,.153,1],fit:1.093,hint:'拖动标尺或曲线选距离，点速度切换条件，慢放仅示意先后',
    actions:[{name:'慢放传导',run:play}],update(p,t,s){
      const fn=x=>10*x/p.k
      distance=p.a;ms=fn(p.a);playing=false
      scale.position.x=-.824+.023*p.a
      point(p.a)
      plot.update({key:p.k,max:fn(100),lines:[fn],footer:'速度保持 '+p.k+' m/s'},p.a,[ms],fmt(ms,3)+' ms',s)
      change(speed,'速度  '+p.k+' m/s',true)
      change(note,p.a+' cm',true)
      terminal.visible=soma.visible=s
    },running:()=>playing,tick(_,delta){
      if(!playing)return
      time+=delta
      const u=min(1,time/(.388+ms*.0487))
      point(distance*u);playing=u<1
    }}
 }
 // Successive sensory, spinal and motor pathways. A blocked arc always
 // terminates the animation upstream of the lesion, even for a preset.
 const skin=piece('sense',-3.133,1.354,-.155,1.076,-.157)
 const muscle=piece('muscle',-2.918,-1.282,-.15,1,.076)
 const cord=piece('cord',2.282,-.016,-.057,1.209,-.173)
 cord.material.side=T.DoubleSide
 const afferent=group(),motor=group(),synapse=group()
 const inbound=[[-2.986,1.552,.548],[-2.312,1.246,.332],[-1.541,1.115,.221],[-.826,1.177,.191],[-.165,1.257,.209],[.509,1.117,.219],[1.129,.957,.228],[1.686,.602,.208]]
 const center=[[1.686,.602,.208],[1.955,.491,.267],[2.047,.168,.269],[1.824,-.034,.201],[1.661,-.351,.256],[1.568,-.568,.212]]
 const outbound=[[1.568,-.568,.212],[1.068,-.815,.237],[.53,-1.132,.202],[-.229,-1.224,.186],[-.9,-1.166,.218],[-1.452,-1.111,.218],[-1.954,-.899,.183],[-2.361,-.971,.217],[-2.933,-1.251,.367]]
 const up=[[2.047,.168,.269],[2.623,.516,.172],[3.001,1.116,.031],[3.082,1.937,-.061]]
 const passing=(arr,color,parent)=>{
    const spline=new T.CatmullRomCurve3(arr.map(v=>vec(...v)))
    const trace=tube(arr,.052,color,parent,{emissive:color,emissiveIntensity:.18})
    return {trace,spline}
 }
 const input=passing(inbound,0x087fb7,afferent),output=passing(outbound,0xeca027,motor),bridge=passing(center,0x14856e,synapse)
 const upper=group()
 const ascent=passing(up,0x3487b8,upper)
 vector(up[2],up[3],0x3487b8,upper,.046)
 const upstream=pin('上行至大脑',up[3],upper,blue)
 const ganglion=piece('ganglion',.158,1.204,.228,1,0,afferent)
 for(const p of [center[0],center[2],center.at(-1)])piece('relay',...p,1.078,0,synapse)
 const steps=[inbound[0],[-.806,1.184,.218],center[2],[-.873,-1.166,.203],outbound.at(-1)]
 const points=[skin,afferent,cord,motor,muscle]
 for(const [index,{spline}] of [input,output].entries()){
    const parent=index?motor:afferent
    for(const u of (index?[.181,.261,.363,.465,.553,.646,.736]:[.163,.265,.355,.442,.779,.87])){
       const p=spline.getPointAt(u),node=piece('axonWrap',p.x,p.y,p.z,1.153,0,parent)
       node.quaternion.setFromUnitVectors(vec(1,0,0),spline.getTangentAt(u))
    }
    const a=spline.getPointAt(.394),z=spline.getPointAt(.482),dy=index?-.278:.283
    vector([a.x,a.y+dy,a.z],[z.x,z.y+dy,z.z],index?0xde781d:0x196fb2,parent,.038)
 }
 const names=['感受器','传入神经','神经中枢','传出神经','效应器']
 const colors=[blue,blue,sea,orange,orange]
 const namesAt=names.map((label,i)=>pin((i+1)+'  '+label,steps[i],root,colors[i]))
 namesAt.forEach((o,i)=>o.userData.offset=[[-.038,-.151],[-.014,-.147],[.11,-.008],[-.019,.154],[-.035,.151]][i])
 const obstruction=group()
 const strike=[-1,1].map(s=>rod([-.153,-.151*s,0],[.153,.151*s,0],.039,0xe82f39,obstruction))
 const lamp=makeSignal()
 const waypoints=[input.spline,bridge.spline,output.spline]
 const spot=u=>u<=1.74?waypoints[0].getPointAt(u/1.74):u<=2.25?waypoints[1].getPointAt((u-1.74)/.51):waypoints[2].getPointAt((u-2.25)/1.75)
 const locate=u=>{
    lamp.position.copy(spot(u));lamp.position.z+=.148
    if(u>=3.69){const k=min(1,(u-3.69)/.31);muscle.scale.set(1-.097*k,1+.094*k,1+.094*k)}
    else muscle.scale.setScalar(1)
 }
 let state=c.p,elapsed=0,running=false,writing=false,stop=4
 const select=at=>apply({at})
 const advance=()=>next('at')
 const play=()=>{
    elapsed=0;writing=true;select(0);writing=false
    running=true;c.refresh()
 }
 const interrupt=()=>next('breakAt')
 const messages=['感受刺激，产生兴奋。','将来自感受器的神经信号传向神经中枢。','对传入的信息进行处理，发出传出信号。','把神经信号传向效应器。','传出神经末梢及其支配的肌肉或腺体等，对信号作出反应。']
 namesAt.forEach((label,i)=>c.identify([label,points[i]],names[i],messages[i],()=>select(i)))
 on([synapse,upstream,upper],()=>select(2))
 on(lamp,advance);on(obstruction,interrupt)
 return {view:[-.122,.184,1],fit:1.162,extent:[[-4.209,-2.076,.186],[4.064,2.061,0]],
   hint:'点选五个环节，或播放信号，观察传入与传出受阻时的区别',
   actions:[{name:'播放反射',run:play},{name:'下一步',run:advance},{name:'切换阻断',run:interrupt}],
   update(p,t,s){
     state=p
     if(!writing)running=false
     const block=p.breakAt
     stop=block===1?.962:block===2?3.038:4
     obstruction.visible=!!block
     if(block){obstruction.position.copy(spot(stop));obstruction.position.z+=.338}
     const reached=min(p.at,stop)
     upper.visible=s
     upper.traverse(o=>{if(o.isMesh){o.material.transparent=true;o.material.opacity=reached>=2?1:.24}})
     const index=block&&p.at>=(block===1?1:3)?block===1?1:3:p.at
     points.forEach((part,i)=>{
        const blocked=(i===1&&block===1)||(i===3&&block===2)
        change(namesAt[i],(i+1)+'  '+names[i]+(blocked?' · 受阻':''),true)
        namesAt[i].element.style.color=blocked?'#bb3737':colors[i]
        namesAt[i].element.classList.toggle('activeSpecimen',i===index)
        part.traverse(o=>{
          if(o.isMesh){if(o.material.vertexColors)o.material.color.setScalar(i>reached+.168?.617:1);o.material.emissive.set(i===index?0x4b2a08:0)}
        })
     })
     locate(reached)
   },
   running:()=>running,tick(_,dt){
     if(!running)return
     elapsed+=dt
     const u=min(4,elapsed/.736),stage=min(4,Math.floor(u+.112))
     if(stage!==state.at){
       writing=true;select(stage);writing=false
     }
     locate(min(stop,u))
     if(u>=4)running=false
   }}
}

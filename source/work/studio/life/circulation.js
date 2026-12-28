import {airways,renalParts} from './details.js'
import {casework,chart,ink,sea,blue,orange,fmt} from './cabinet.js'
const {cos,sin,max,min,PI,round,abs,floor}=Math
const row=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const clamp=v=>min(1,max(0,v))
const scarlet='#b6303f',darkblue='#26508b'
function highlight(b,radius,colour,owner){
 const marker=b.ball(radius,colour,0,0,0,owner,{emissive:colour,emissiveIntensity:.288,depthWrite:false,depthTest:false,transparent:true})
 const rim=b.ball(1.535,colour,0,0,0,marker,{transparent:true,opacity:.396,depthWrite:false,depthTest:false})
 marker.renderOrder=9;rim.renderOrder=8;marker.userData.noFit=rim.userData.noFit=true
 return marker
}
export async function cardiovascular(c){
 const {T,id,root,on,apply,next}=c,pulse=id==='heartVolume'
 const b=await casework(c,pulse?'fieldMeter':'thorax')
 const {piece,pin,change,group,rod,add,vec,mesh,vector,tube}=b
 const g=add(await c.load('heart.glb'))
 const keys=['右心房','右心室','肺动脉','肺部毛细血管','肺静脉','左心房','左心室','主动脉','组织毛细血管','腔静脉']
 const messages=['右心房接收由腔静脉回流的血液。','右心室将血液泵至肺动脉。','肺动脉将血液送到肺。','在肺泡周围，血液与肺泡内的气体发生交换。','肺静脉把血液送回左心房。','左心房接收来自肺静脉的血液。','左心室将血液泵入主动脉。','主动脉把血液送往全身。','血液与组织细胞进行物质交换。','腔静脉把血液送回右心房。']
 function handle(i){
    if(pulse)return c.next(i===6||i===1?'k':'a',i===6||i===1?5:10)
    return apply({start:i},messages[i])
 }
 const groups=row(10,()=>[])
 g.traverse(o=>{
    if(!o.isMesh)return
    const name=o.name,rt=o.parent?.name==='Chamber-1'
    const i=name.startsWith('Atrium')?(rt?0:5):name.startsWith('Ventricle')?(rt?1:6):name.startsWith('VenaCava')?9:name.startsWith('PulmonaryVein')?4:name.startsWith('Pulmonary')?2:7
    if(name.startsWith('Septum')){c.identify(o,'心脏的隔','心脏左右两侧之间有隔分开，正常情况下两侧血液不在心腔内直接混合。');return}
    if(name.startsWith('Coronary')){c.identify(o,'冠状血管','为心肌自身的生命活动提供血液供应。');return}
    groups[i].push(o)
    c.identify(o,keys[i],messages[i],pulse?null:()=>apply({start:i}),pulse?[i===6||i===1?'调节每搏量':'调节心率',i===6||i===1?'k':'a']:null)
 })
 if(pulse){
    g.position.set(-1.887,0,0)
    const meter=chart(c,b,{x:1.54,y:.01,w:3.577,h:3.19,tilt:.124,color:'#c33a49',maxX:150,minX:50,intervals:4,unit:'次 / 分',title:'泵血量  L/min',select:v=>apply({a:v})})
    const atrium=pin('心率',[0,1.877,.348],g,scarlet),ventricle=pin('每搏量',[-.27,-1.663,.57],g,darkblue)
    on(atrium,()=>next('a',10));on(ventricle,()=>next('k',5))
    const velocities=row(4,i=>highlight(b,.041,0xffb335,g))
    const path=new T.CatmullRomCurve3([[.521,-.567,.557],[.239,-.057,.44],[.15,.881,.423],[.212,1.244,.304],[.527,1.321,.275],[.659,1.288,.181]].map(q=>vec(...q)))
    let phase=0,current,paused=matchMedia('(prefers-reduced-motion: reduce)').matches
    function pulseAt(dt){
       phase=(phase+dt*current.a/60)%1
       const contraction=sin(phase*PI)**5*current.k/100
       g.scale.set(1-.106*contraction,1-.075*contraction,1-.089*contraction)
       velocities.forEach((v,i)=>{
         const u=(phase-.185)*1.851-.061*i
         v.visible=u>=0&&u<1
         if(v.visible){path.getPointAt(u,v.position);v.scale.setScalar(.032+.029*current.k/100)}
       })
    }
    const toggle=btn=>{
      paused=!paused;btn.textContent=paused?'播放搏动':'暂停搏动';c.refresh()
    }
    return {view:[.048,.144,1],fit:1.069,center:[0,.173,.121],extent:[[-3.252,-1.907,.092],[3.413,2.089,-.139]],
      hint:'点选心腔 · 拖动曲线选读数',actions:[{name:paused?'播放搏动':'暂停搏动',run:toggle}],
      update(p,t,s){
         current=p
         const fn=x=>x*p.k/1000
         change(atrium,'心率  '+p.a+' 次/分',true)
         change(ventricle,'每搏量  '+p.k+' mL',true)
         meter.update({key:p.k,max:16,lines:[fn],footer:'频率 × 每搏量 ÷ 1000'},p.a,[fn(p.a)],fmt(fn(p.a),3)+' L/min',s)
         pulseAt(0)
      },running:()=>!paused,tick(_,dt){if(!paused)pulseAt(dt)}}
 }
 // Exchange sites are outside the central organ. The displayed trajectory
 // uses the same ten stations as the text, timeline and playback controls.
 const lung=piece('alveoli',2.484,.743,.013,1.118,-.064)
 const tissue=piece('tissue',-2.428,-.144,-.089,1.103,.089)
 const route=[[-.636,.391,.54],[-.517,-.432,.638],[.053,.833,.585],[2.503,.766,.783],[1.206,.555,.139],[.691,.42,.501],[.581,-.519,.653],[.215,1.26,.253],[-2.425,-.144,.278],[-.823,-.89,-.268]]
 const red=0xcb3e4b,indigo=0x326dc4
 const bends=[
   [[-.737,.104,.513]],[[-.331,.066,.613],[-.214,.454,.649]],
   [[.392,1.019,.419],[1.301,1.139,.11],[1.679,1.271,.19],[2.01,1.208,.606],[2.284,.989,.716]],
   [[2.19,.548,.739],[1.901,.298,.467],[1.591,.331,.102],[1.355,.508,.05]],
   [[1.013,.497,.09]],[[.681,.06,.641]],
   [[.287,.078,.586],[.237,.808,.41]],
   [[.312,1.509,.151],[-.319,1.807,-.186],[-1.496,1.551,-.332],[-1.667,.636,.041],[-2.087,.459,.195],[-2.333,.282,.223]],
   [[-2.408,-.439,.181],[-2.17,-.78,.015],[-1.657,-.827,-.013],[-1.245,-1.077,-.266],[-.821,-1.115,-.463]],
   [[-.716,-.351,-.334],[-.668,.027,-.01]]
 ]
 const curves=route.map((a,i)=>new T.CatmullRomCurve3([a,...bends[i],route[(i+1)%10]].map(q=>vec(...q))))
 const trace=(i,a,z,col,w,target)=>{
   const path=row(34,k=>curves[i].getPointAt(a+(z-a)*k/33).toArray())
   const vessel=tube(path,w,col,root,{roughness:.387})
   on(vessel,()=>handle(target))
 }
 trace(2,.538,.79,indigo,.077,2)
 trace(3,.279,.964,red,.063,4)
 trace(7,0,.843,red,.093,7)
 trace(8,.142,1,indigo,.102,9)
 const tagNames=[7,3,8,1,6]
 const anchors=[[.346,1.497,.233],[2.579,.128,.257],[-2.565,.443,.122],[-.537,-.598,.562],[.504,-.598,.569]]
 const labels=tagNames.map((i,k)=>{
    const tag=pin(keys[i],anchors[k],root,i===7||i===6?scarlet:i===1?darkblue:sea)
    tag.userData.offset=[[.144,-.124],[.016,.18],[.033,-.183],[-.191,.194],[.194,.192]][k]
    c.identify(tag,keys[i],messages[i],()=>apply({start:i}))
    return tag
 })
 c.identify(tissue,keys[8],messages[8],()=>apply({start:8}))
 c.identify(lung,keys[3],messages[3],()=>apply({start:3}))
 const arrows=[[2,.622],[3,.59],[7,.41],[8,.744]].map(([i,u])=>{
    const start=curves[i].getPointAt(u),end=curves[i].getPointAt(u+.081)
    const arr=mesh(new T.ConeGeometry(.112,.252,18),0xffcc42,0,0,0,root,{emissive:0xc66713,emissiveIntensity:.51,transparent:true,depthTest:false,depthWrite:false})
    arr.position.copy(start);arr.position.z+=.109;arr.quaternion.setFromUnitVectors(vec(0,1,0),end.sub(start).normalize())
    arr.renderOrder=6;on(arr,()=>handle(i))
    return arr
 })
 const marker=highlight(b,.084,0xffbc2e)
 const locator=pin('',route[0],root,'#99420d')
 locator.element.classList.add('currentHeart')
 let point=0
 const advance=()=>apply({start:(point+1)%10})
 // The active name replaces its regular label. It must keep describing
 // the same chamber or vessel. Only the pulse and Next button advance.
 on(marker,advance)
 c.identify(locator,()=>keys[point],()=>messages[point],()=>apply({start:point}))
 return {view:[.054,.128,1],fit:1.127,extent:[[-3.273,-1.905,.461],[3.427,2.103,-.227]],
   hint:'点心腔、血管或两侧的交换位置选择起点，沿黄色光点追踪血流',
   actions:[{name:'下一站',run:advance},{name:'切换标注',run:()=>next('legend')}],
   update(p,t,s){
     point=(p.start+floor(t))%10
     const f=clamp((t%1-.116)/.884)
     curves[point].getPointAt(f*f*(3-2*f),marker.position)
     const text=c.m.read(p,t)[p.legend?1:0][1]
     const station=route[point]
     locator.userData.offset=[[.004,-.191],[-.092,.214],[.063,-.211],[.006,-.21],[.162,.124],[.112,.186],[.14,.224],[.144,-.124],[.004,.174],[-.25,.135]][point]
     change(locator,text,true,station)
     arrows.forEach(o=>o.visible=!!s)
     labels.forEach((o,i)=>{o.visible=tagNames[i]!==point&&(i===1||i===2||!p.legend)})
     for(const [i,items] of groups.entries())for(const obj of items)obj.material.emissive.set(i===point?0x582500:0)
     lung.material.emissive.set(point===3?0x542105:0)
     tissue.material.emissive.set(point===8?0x542105:0)
   }}
}

export async function respiratory(c,instanceParts){
 const {T,root,on,apply,next,id}=c,rate=id==='ventilation'
 const b=await casework(c,'thorax fieldMeter')
 const {piece,pin,change,group,rod,add,vec,mesh,box,vector,tube,ball,imageSurface,cursor}=b
 const model=add(await c.load('airway.glb'))
 const find=g=>model.getObjectByName(g)
 const lungs=find('Lungs'),diaphragm=find('Diaphragm'),trachea=find('Trachea')
 instanceParts(T,trachea)
 const ribs=piece('ribcage',0,-.061,-.573,.978,0,model)
 ribs.material.roughness=.73
 const airway=vector([.348,1.674,.29],[.348,.898,.29],0x117ccc,model,.036)
 const cues=row(5,()=>ball(.047,0x26bcdf,0,0,.215,model,{emissive:0x0b75b5}))
 const arrows=[-1,1].map(x=>vector([.604*x,-1.216,.548],[.604*x,-1.66,.548],0xb5493d,model,.029))
 function inflate(amp,f,dir,show){
    lungs.scale.set(1+.081*amp,1+.193*amp,1+.109*amp)
    ribs.scale.set(1+.047*amp,1+.023*amp,1)
    ribs.rotation.x=.112*amp
    diaphragm.position.y=-1.419-.19*amp;diaphragm.scale.y=1-.657*amp
    airway.visible=!!dir&&show
    if(airway.visible)airway.set([.328,1.194+.338*dir,.26],[.328,1.194-.338*dir,.26])
    cues.forEach((o,i)=>{
       o.visible=show&&dir!==0
       o.position.y=.472+((1-f)*1.083+i*.215)%1.073
    })
    arrows.forEach((o,i)=>{
       o.visible=!!dir&&show
       if(o.visible){
          const H=-1.272-amp*.256,x=i?.809:-.809
          o.set([x,H+.224*dir,.618],[x,H-.224*dir,.618])
       }
    })
 }
 const changeRate=()=>next(rate?'a':'rate',2)
 const changeVolume=()=>next(rate?'k':'v',50)
 on(arrows,changeVolume)
 on([cues,airway],changeRate)
 let expanded=true
 const toggle={name:'隐藏肋骨',run:btn=>{expanded=!expanded;ribs.visible=expanded;btn.textContent=expanded?'隐藏肋骨':'显示肋骨'}}
 if(rate){
    airways(c,model,ribs,[],true)
    model.position.set(-1.918,.18,0)
    const plot=chart(c,b,{x:1.942,y:.081,w:3.658,h:3.204,tilt:.153,minX:10,maxX:30,intervals:4,unit:'次 / 分',title:'通气量  L/min',select:v=>apply({a:v})})
    const top=pin('呼吸频率',[0,1.881,.144],model,sea)
    const lower=pin('潮气量',[0,-1.983,.319],model,scarlet)
    on(top,changeRate);on(lower,changeVolume)
    let phase=0,current,paused=matchMedia('(prefers-reduced-motion: reduce)').matches
    const breathe=dt=>{
        phase=(phase+current.a*dt/60)%1
        const occ=(1-cos(phase*2*PI))*.5
        inflate(occ*current.k/800,occ,phase<.5?1:-1,true)
    }
    return {view:[.016,.118,1],fit:1.07,center:[.091,.142,.07],extent:[[-3.674,-1.966,.086],[3.796,2.259,-.078]],
       hint:'点选器官 · 拖动曲线选读数',
       actions:[{name:paused?'播放呼吸':'暂停呼吸',run:btn=>{paused=!paused;btn.textContent=paused?'播放呼吸':'暂停呼吸';c.refresh()}},toggle],
       update(p,t,s){
         current=p
         const fn=x=>x*p.k/1000
         change(top,'呼吸频率  '+p.a+' 次/分',true)
         change(lower,'潮气量  '+p.k+' mL',true)
         plot.update({key:p.k,max:24,lines:[fn],footer:'呼吸频率 × 潮气量 ÷ 1000'},p.a,[fn(p.a)],fmt(fn(p.a),3)+' L/min',s)
         breathe(0)
       },tick(_,dt){if(!paused)breathe(dt)},running:()=>!paused
    }
 }
 // The pointer on the volume scale is driven by the same two cycles as
 // the main timeline. The scale reads change from end-expiratory volume.
 model.position.x=-.36
 const tags=[
    pin('气管',[.03,1.304,.151],model,blue),pin('肺',[-.947,-.579,.387],lungs,scarlet),
    pin('膈肌',[.029,.187,.617],diaphragm,orange)
 ]
 tags.forEach((o,i)=>{o.userData.offset=[[.187,-.063],[-.153,-.117],[-.227,.104]][i]})
 airways(c,model,ribs,tags)
 const stand=group(1.986,.01,-.038)
 const {face,paint}=imageSurface(.953,2.953,0,0,.013,stand,416)
 paint(({text,line,rect})=>{
   rect(0,0,.949,2.948,.094,'#f4f9fb')
   rect(-.198,-.042,.309,2.143,.074,'#d1e8ee')
   for(let j=0;j<=12;j++){
     const y=-1.109+j*.1775
     line([-.05,y],[(j%2?.049:.132),y],'#336784',.016)
     if(j%2===0)text(String(50*j),.273,y,.131,ink)
   }
   text('气量增量',0,1.297,.149,ink)
   text('mL',.041,-1.327,.151,blue)
 })
 box(1.013,3.017,.165,0x244f62,0,0,-.094,stand)
 const amount=box(.275,1,.069,0x1197c3,-.198,0,.062,stand)
 amount.raycast=()=>{}
 const pointer=box(.47,.027,.045,0xf49c2a,-.178,0,.115,stand)
 pointer.raycast=()=>{}
 const level=pin('0 mL',[-.172,1.48,.056],stand,blue)
 level.userData.offset=[.057,-.088]
 let current
 cursor(face,q=>{
    const f=clamp((q.y+1.109)/2.13*600/current.v)
    c.seek(Math.acos(1-f*2)/(4*PI))
 })
 on(level,changeVolume)
 return {view:[.034,.094,1],fit:1.169,extent:[[-2.673,-1.786,-.572],[2.664,1.931,.171]],
   hint:'点选器官 · 拖右侧刻度定位吸气过程',
   actions:[{name:'吸气末',run:()=>c.seek(.25)},{name:'呼气末',run:()=>c.seek(.5)},toggle],
   update(p,t,s){
      current=p
      const a=t*p.rate*PI/30,q=(1-cos(a))/2,amp=q*p.v/600
      const dir=abs(sin(a))<.00001?0:sin(a)>0?1:-1
      inflate(amp,q,dir,s)
      amount.scale.y=max(.004,2.13*amp);amount.position.y=-1.109+amount.scale.y*.5
      amount.visible=amp>.0001
      pointer.position.y=-1.109+2.13*amp
      change(level,round(q*p.v)+' mL',true)
      change(tags[2],dir===1?'膈肌下移':dir===-1?'膈肌上移':'膈肌',true)
   }}
}

export async function nutrition(c,instanceParts){
 const {T,id,root,on,apply,next}=c
 const b=await casework(c,'thorax fieldMeter')
 const {piece,pin,change,group,rod,add,vec,mesh,box,vector,tube,ball,imageSurface,cursor}=b
 if(id==='digestion'){
    const gut=add(await c.load('tract.glb'))
    gut.position.set(-.554,0,0)
    const liver=piece('liver',0,.019,.044,.997,0,gut)
    const villi=piece('villi',1.343,-.793,.136,.779,-.198)
    const result=pin('小肠绒毛',[1.462,-.596,.531],root,sea)
    result.userData.offset=[.089,-.13]
    const gl=row(5,i=>gut.getObjectByName('Tract'+i)),names=['口腔','食管','胃','小肠','大肠']
    const places=[[.025,1.481,.287],[-.031,1.053,.137],[.432,.472,.396],[-.137,-.721,.244],[-.945,-.667,.182]]
    const marks=places.map((p,i)=>{
       const tag=pin(names[i],p,gut,i===3?sea:scarlet)
       tag.userData.offset=[[-.182,-.061],[-.173,.003],[.182,-.154],[-.203,.253],[-.156,.058]][i]
       instanceParts(T,gl[i])
       const notes=['咀嚼使食物变小，唾液中的淀粉酶可使部分淀粉分解。','通过蠕动把食物从咽送入胃。','暂时储存和搅拌食物，胃蛋白酶开始分解蛋白质。','消化和吸收的主要场所。观察内壁上增大吸收面积的小肠绒毛。','吸收一部分水、无机盐等物质，未被消化的残渣在这里形成粪便。']
       c.identify([tag,gl[i]],names[i],notes[i],()=>apply({pos:i}))
       return tag
    })
    const dot=highlight(b,.061,0xf59023,gut)
    const magnifier=mesh(new T.TorusGeometry(.201,.018,10,64),0x116d6a,-.021,-.628,.379,gut)
    const line=rod([-.374,-.628,.379],[.617,-.779,.338],.011,0x0d7e78)
    const parts=['淀粉','蛋白质','脂肪']
    const products=['葡萄糖','氨基酸','脂肪酸等']
    const palette=[0xd38415,0x5d63bd,0xb95682]
    const tray=group(1.473,.88,.088)
    const substrate=row(6,i=>ball(.088,palette[0],0,0,0,tray))
    const name=pin('淀粉',[0,.454,.011],tray,ink)
    const final=pin('',[.017,-.508,.011],tray,sea)
    name.userData.offset=[.014,-.069];final.userData.offset=[.018,.059]
    const links=row(5,i=>rod([0,0,0],[.01,.01,.01],.031,0xb88858,tray))
    const origin=p=>apply({pos:[0,2,3][p.kind]})
    const more=()=>next('kind')
    c.identify([magnifier,line,villi,result],'小肠绒毛','大量小肠绒毛增加了吸收面积。小分子营养物质可以通过绒毛表面的上皮进入体内。',()=>apply({pos:3}))
    c.identify(liver,'肝脏','肝脏分泌的胆汁可在小肠中乳化脂肪。胆汁中没有消化酶。',null,['选择营养物质','kind'])
    on([name,tray,final],more)
    let current=c.p
    return {view:[.148,.132,1],fit:1.119,extent:[[-2.099,-1.889,.244],[2.549,1.871,.165]],
     hint:'点器官追踪消化，点右上分子换营养物质，点绒毛看吸收部位',
     actions:[{name:'消化起点',run:()=>origin(current)},{name:'下一部位',run:()=>next('pos')},{name:'换营养物质',run:more}],
     update(p,t,s){
       current=p
       const k=p.kind,x=p.pos,started=x>=[0,2,3][k],done=x>=3
       dot.position.fromArray(places[x])
       gl.forEach((g,i)=>{
         marks[i].element.classList.toggle('activeSpecimen',i===x)
         g.traverse(o=>{if(o.isMesh)o.material.emissive.set(i===x?'#8b3c18':'#000000')})
       })
       change(name,parts[k],true)
       change(final,done?products[k]:started?'逐步分解':'尚未开始化学性消化',s)
       magnifier.visible=line.visible=x===3
       villi.material.emissive.set(x===3?0x572400:0)
       substrate.forEach((u,i)=>{
          const a=PI*i*2/6
          u.position.set((i-2.5)*.174,sin(i*2.36)*.089,cos(i*2.36)*.049)
          if(k===2)u.position.set(.192*cos(a),.166*sin(a),i%2*.056)
          if(done)u.position.set(.287*(i%3-1),floor(i/3)*.309-.141,.054*sin(i))
          if(started&&!done)u.position.x+=i>2?.056:-.056
          u.material.color.set(k===1&&i%2?0x3f93b1:palette[k])
          if(i){
             links[i-1].visible=!done&&(i!==3||!started)
             b.segment(links[i-1],u.position.toArray(),substrate[i-1].position.toArray())
          }
       })
     }}
 }
 const renal=add(await c.load('renal.glb'))
 const kidney=piece('kidney',-1.662,-.761,.066,.447,.26)
 const zoom=mesh(new T.TorusGeometry(.122,.015,8,56),0x116e6a,-1.832,-.432,.317)
 rod([-1.82,-.313,.338],[-1.528,.179,.344],.01,0x127770)
 const tags=[
    pin('肾小球',[-1.177,.557,.441],root,scarlet),
    pin('肾小管',[.231,-.969,.131],root,orange),
    pin('集合管',[1.487,-.621,.179],root,orange),
    pin('肾脏剖面',[-1.917,-.667,.236],root,scarlet),
    pin('血管',[1.629,1.073,.003],root,blue)
 ]
 tags.forEach((o,i)=>{
    o.userData.offset=[[-.058,-.221],[.145,.057],[.076,.14],[-.043,.224],[.035,-.106]][i]
    on(o,()=>apply({start:[20,52,96,0,97][i]}))
 })
 // Each route has five equal time intervals. Both markers share the exact
 // same curves until filtrate and reabsorbed water part company.
 const enter=[[-1.996,.962,.185],[-1.711,.813,.255],[-1.511,.728,.361],[-1.294,.617,.31]]
 const main=[
   enter,
   [enter.at(-1),[-1.203,.667,.335],[-1.332,.906,.265],[-1.431,1.165,.11],[-1.229,1.358,.052]],
   [[-1.229,1.358,.052],[-.505,1.065,.032],[-.315,.557,-.14],[-.194,-.681,-.063]],
   [[-.194,-.681,-.063],[.239,-1.216,-.051],[.585,-.986,-.05],[.752,-.603,-.041],[.851,.659,-.067]],
   [[.851,.659,-.067],[1.296,1.029,-.042],[2.004,1.061,-.045]]
 ]
 const filtered=[
   enter,
   [enter.at(-1),[-1.091,.533,.355],[-.87,.334,.108],[-.58,.287,.085],[-.431,.401,.085]],
   [[-.431,.401,.085],[-.393,.679,.037],[-.212,.778,.036],[-.061,.635,.044],[.047,-.514,.061],[.239,-.96,.059],[.525,-.414,.079],[.627,.577,.088]]
 ]
 const reabs=filtered.concat([[[.627,.577,.088],[.723,.701,.02],[.851,.659,-.067]],main[4]])
 const urine=filtered.concat([[[.627,.577,.088],[.817,.567,.068],[1.097,.293,.055],[1.317,.346,.035],[1.487,.433,.035]],[[1.487,.433,.035],[1.492,.005,.034],[1.49,-1.156,.048]]])
 function trajectory(points,col,start=0){
    const path=points.map(q=>new T.CatmullRomCurve3(q.map(v=>vec(...v))))
    const line=group()
    for(const coords of points.slice(start)){
      const a=tube(coords,.021,col,line,{transparent:true,opacity:.891,depthWrite:false,depthTest:false,emissive:col,emissiveIntensity:.299})
      a.renderOrder=4
    }
    return {path,line}
 }
 const paths=[trajectory(main,0x823cba),trajectory(reabs,0x2b756b),trajectory(urine,0x0578c6,3)]
 const dot=highlight(b,.079,0x6e37ae),second=highlight(b,.073,0x097dd3)
 const cycle=()=>next('item')
 renalParts(c,renal,tags,kidney)
 on(paths.map(p=>p.line),cycle)
 on([kidney,zoom],()=>apply({start:0},'肾单位是肾脏形成尿液的基本结构单位。放大图用于追踪物质的去向。'))
 on([dot,second],p=>apply({start:(p.start+20)%120}))
 const locate=(i,q,mark)=>{
   const j=min(4,Math.floor(q*5));paths[i].path[j].getPointAt(q*5-j,mark.position)
 }
 return {view:[.154,.169,1],fit:1.187,extent:[[-2.119,-1.683,.131],[2.153,1.633,.192]],
   hint:'点选结构 · 点光点推进 · 水滴仅示去向',
   actions:[{name:'下一种物质',run:cycle},{name:'重吸收阶段',run:()=>apply({start:65})}],
   update(p,t,s){
     const u=clamp((p.start+10*t)/100)
     const k=p.item
     paths.forEach((item,i)=>{item.line.visible=s&&(k===0?i===0:i===1||k===2&&i===2)})
     const color=[0x7134af,0xf2ae0b,0x078ecd][k]
     dot.material.color.set(color);dot.material.emissive.set(color);dot.children[0].material.color.set(color)
     locate(k?1:0,u,dot)
     second.visible=k===2&&u>.6
     if(second.visible)locate(2,u,second)
   }}
}

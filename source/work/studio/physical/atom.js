import {workshop} from './assembly.js'
const {sqrt,PI,cos,sin,max,min}=Math,rad=PI/180
const symbols='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split(' ')
const ink='#18395f',blue='#1555bc'
const superDigits=n=>String(n).replace(/\d/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[+d])
// A shell diagram is a counting aid, not a trajectory or a scale model.
export async function atom(env,mark,guide){
 const {T,id,p,root,focus,params,explain}=env
 const nuclear=id==='nuclide',ion=id==='ion',parts=await workshop(env)
 const nuc=new T.Group();root.add(nuc)
 const standard=(color,roughness,metalness,vertexColors=false)=>new T.MeshStandardMaterial({color,roughness,metalness,vertexColors})
 const enamel=standard(0xf4faff,.254,.093,true)
 const particle=(name,parent,r)=>{
  const obj=new T.Mesh(parts[name],enamel)
  obj.scale.setScalar(r);obj.name=name;parent.add(obj);return obj
 }
 const protons=Array.from({length:nuclear?10:20},()=>particle('proton',nuc,.237))
 const neutrons=Array.from({length:nuclear?12:24},()=>particle('neutron',nuc,.237))
 for(const o of protons)focus(o,'质子','带一个单位正电荷。元素的种类由质子数决定。')
 for(const o of neutrons)focus(o,'中子','中子不带电。质子数相同、中子数不同的同种元素的不同原子互称同位素。')
 let prev='',state=p,separated=false,highlight=-1,last=[p,0,true]
 const atomSetting=ion?['选择元素','i']:['调节质子数','z']
 env.identify(protons,'质子',()=>'带一个单位正电荷。当前原子核有 '+protons.filter(o=>o.visible).length+' 个质子，质子数决定元素种类。',null,atomSetting)
 env.identify(neutrons,'中子',()=>'不带电。图中原子核有 '+neutrons.filter(o=>o.visible).length+' 个中子。质子数相同、中子数不同的同种元素的不同原子互称同位素。',null,nuclear?['调节中子数','n']:null)
 // Reflective two-piece rails with fine subdivisions. Each level rotates as
 // a single body, with all markings on that level batched into one geometry.
 const shells=nuclear?[]:[2,8,8,2].map((capacity,j)=>{
  const r=1.477+j*.823,group=new T.Group();root.add(group)
  const hue=[0x1b76d7,0x0b94a3,0x7d6ec5,0xc27017][j]
  let base=new T.Mesh(new T.TorusGeometry(r,.017,9,136),standard(hue,.282,.236))
  const grip=new T.Mesh(new T.TorusGeometry(r+.034,.006,5,136),standard(0x8fbace,.304,.34))
  group.add(base,grip)
  const points=[]
  for(let i=0;i<96;i++){
   const a=i*PI/48
   for(let d of [.039,i%8===0?.119:.068])points.push((r+d)*cos(a),(r+d)*sin(a),0)
  }
  const ticks=new T.BufferGeometry();ticks.setAttribute('position',new T.Float32BufferAttribute(points,3))
  const marks=new T.LineSegments(ticks,new T.LineBasicMaterial({color:hue,transparent:true,opacity:.493}))
  marks.raycast=()=>{};group.add(marks)
  const band=new T.Mesh(new T.RingGeometry(r-.094,r+.104,144),new T.MeshBasicMaterial({color:hue,transparent:true,opacity:.1,depthWrite:false,side:T.DoubleSide}))
  band.renderOrder=-1;group.add(band)
  const dots=Array.from({length:capacity},()=>particle('electron',group,.14))
  for(const dot of dots){
   focus(dot,'电子','蓝色小球表示电子，圆环仅表示分层排布。')
   env.identify(dot,'电子 · 第 '+(j+1)+' 层',()=>'电子带一个单位负电荷。第 '+(j+1)+' 电子层有 '+dots.filter(o=>o.visible).length+' 个电子，圆环只表示分层排布。',()=>{
     highlight=j;paint(...last)
   },ion?['调节得失电子数','gain']:['选择元素','z'])
  }
  const pick=()=>{
   highlight=highlight===j?-1:j;paint(...last)
   if(highlight>=0)explain('第 '+(j+1)+' 层', '当前有 '+dots.filter(o=>o.visible).length+' 个电子。圆环用于区分电子层，不代表真实运动轨迹。')
  }
  for(const el of [base,grip,band]){el.userData.pick=pick;el.userData.tip='点按聚焦第 '+(j+1)+' 电子层'}
  return {r,capacity,base,band,group,dots,marks}
 })
 const tag=mark('原子核',[0,1,0],ink),tag2=mark(nuclear?'中子':'电子层',[0,-1,0],blue)

 for(const [i,label] of [tag,tag2].entries()){
  label.userData.adjust=ion?(i?'gain':'i'):nuclear?(i?'n':'z'):i?['style','z']:'z'
  label.userData.lessonNote=[()=>label.element.textContent,i?(nuclear?'改变中子数可以比较同种元素的不同核素。':'电子按能级分层分布，圆环仅用于示意。'):'质子数决定元素种类。']
 }
 function arrange(count,z,n){

  let a=0,b=0
  for(const [set,k] of [[protons,z],[neutrons,n]])set.forEach((o,i)=>o.visible=i<k)
  // Near-uniform points on nested shells. A core particle is retained for
  // larger nuclei so looking through the gaps never reveals a hollow core.
  const inner=count<12?0:count<24?1:Math.round(count*.17),radius=count<=1?0:count===2?.212:.122*sqrt(count)
  for(let j=0;j<count;j++){
   const positive=Math.floor((j+1)*z/count)>Math.floor(j*z/count),offset=positive?a:b
   const o=positive?protons[a++]:neutrons[b++]
   const m=j<inner?j:j-inner,N=j<inner?inner:count-inner
   const h=(m+.5)*2/N-1,angle=j*2.399963,dist=j<inner?inner===1?0:.36*radius:radius
   const r=sqrt(1-h*h)*dist
   if(separated){
    const k=positive?z:n,row=Math.min(5,k-5*Math.floor(offset/5))
    o.position.set((offset%5-(row-1)/2)*.541,(positive?1:-1)*(.32+.529*Math.floor(offset/5)),0)
    o.rotation.set(0,0,0)
   }else{
    o.position.set(r*cos(angle),h*dist,r*sin(angle))
    o.rotation.set(0,count===1?0:PI*.5-angle,.2*h)
   }

  }
 }
 function paint(q,t,show){
  state=q
  const z=ion?[11,12,8,17][q.i]:q.z
  const n=nuclear?q.n:[0,2,4,5,6,6,7,8,10,10,12,12,14,14,16,16,18,22,20,20][z-1]
  const count=z+n,N=z+(q.gain||0),s=symbols[z-1]
  const sig=[z,n,separated].join('/')
  if(sig!==prev){prev=sig;arrange(count,z,n)}
  const maxLayer=N>18?3:N>10?2:N>2?1:0
  const out=nuclear?1:2.257/(1.477+.823*maxLayer)
  nuc.scale.setScalar(nuclear?2.155/(.27+.122*sqrt(count)):Math.min(1.374,out*1.097))
  nuc.rotation.y=t*.275
  if(separated){
   nuc.rotation.y=0
   nuc.scale.setScalar(min(1.812,1.987/max(1,(Math.ceil(max(z,n)/5)-1)*.538+.593)))
  }
  if(highlight>maxLayer)highlight=-1
  const levels=[]
  let remain=N
  for(let j=0;j<shells.length;j++){
   const {r,capacity,group,dots,base,marks,band}=shells[j]
   const num=min(capacity,remain)
   remain-=num
   if(num)levels.push(num)
   group.visible=num>0&&!separated
   if(!group.visible)continue
   const split=highlight===j
   band.material.opacity=split?.29:.058
   base.material.emissive.copy(base.material.color);base.material.emissiveIntensity=split?.352:0
   marks.visible=show
   group.scale.setScalar(out)
   group.rotation.set(q.style?0:[-.72,.492,-.464,.44][j],q.style?0:[.51,-.356,.263,-.22][j],q.style?0:(33-4*j)*t*rad)
   dots.forEach((o,i)=>{
    o.visible=i<num;if(!o.visible)return
    const a=2*PI*i/num+.325+j*.18
    o.position.set(r*cos(a),r*sin(a),0)
    o.scale.setScalar((split?.178:.143)/out)
   })
  }
  const charge=(q.gain||0)===0?'':(['²⁺','⁺','','⁻','²⁻'][q.gain+2])
  const y=separated?max(1.413,((Math.ceil(max(z,n)/5)-1)*.53+.79)*nuc.scale.x):nuclear?2.413:2.612
  tag.userData.aim=protons;tag.userData.side=-1
  tag2.userData.aim=separated||nuclear?neutrons:shells[highlight<0?maxLayer:highlight].dots;tag2.userData.side=1
  guide(tag,0,y,0,separated?'质子 × '+z:nuclear?superDigits(count)+s+'   ·   质子 '+z:s+charge+'   ·   '+z+' 个质子',show)
  guide(tag2,0,-y,0,separated||nuclear?'中子 × '+n:highlight>-1?'第 '+(highlight+1)+' 层   ·   '+levels[highlight]+' 个电子':'电子排布   '+levels.join(' · '),show&&(!(nuclear||separated)||n>0))
 }
 const actions=[{name:'拆开原子核',run(el){
   separated=!separated;highlight=-1;prev='';paint(...last)
   if(el){el.textContent=separated?'合拢原子核':'拆开原子核';el.setAttribute('aria-pressed',String(separated))}
 }}]
 return {view:[.093,.122,1],center:[0,0,0],extent:[[-2.462,-2.57,-.01],[2.462,2.57,.01]],fit:nuclear?1.105:1.11,
  hint:nuclear?'点核子看性质 · 点读数调数量':'点粒子查看 · 点圆环聚焦电子层',
  update(q,t,show){last=[q,t,show];paint(...last)},actions}
}

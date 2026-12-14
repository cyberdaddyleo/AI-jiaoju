const {abs,sin,cos,min,max,PI,asin,sqrt,exp}=Math,rad=PI/180,full=PI*2;
const inSet=(key,ids)=>ids.split(' ').includes(key)
const clip=(x,lo=0,hi=1)=>max(lo,min(hi,x))
function helpers(c){
 const {T,root,focus}=c;
 const vector=(...p)=>new T.Vector3(...p);
 const group=(parent=root)=>{const g=new T.Group();parent.add(g);return g}
 const place=(shape,x,y,z,parent=root)=>{const o=shape;o.position.set(x,y,z);parent.add(o);return o}
 const mesh=(geo,col,x,y,z,parent,options={})=>place(new T.Mesh(geo,new T.MeshStandardMaterial({color:col,roughness:.37,...options})),x,y,z,parent)
 const ball=(r,col,x=0,y=0,z=0,parent,options)=>mesh(new T.SphereGeometry(r,24,16),col,x,y,z,parent,options);
 const rod=(r,col,pos1,pos2,parent)=>{const x=mesh(new T.CylinderGeometry(r,r,1,16),col,0,0,0,parent);line(x,pos1,pos2);return x}
 const line=(x,a,b)=>{const v=vector(...b).sub(vector(...a));x.scale.y=max(.0001,v.length());x.position.copy(vector(...a).lerp(vector(...b),.5));x.quaternion.setFromUnitVectors(vector(0,1,0),v.normalize())}
 const press=(obj,name,detail)=>obj.traverse(x=>{if(x.isMesh)focus(x,name,detail)})
 const find=(obj,key)=>obj.getObjectByName(key)
 return {vector,group,place,mesh,ball,rod,line,press,find}
}
// Derive the model-space point after any orbit, pan or zoom.
function interactions(c){
 const {m,root,params}=c
 let now=c.p
 const controls=new Map(m.params.map(q=>[q.key,q]))
 function apply(vals,why=''){
  const result={},note=[]
  for(const [key,val] of Object.entries(vals)){
   const q=controls.get(key)
   if(!q||!Number.isFinite(val))continue
   const x=q.options?val:+clip(q.min+Math.round((val-q.min)/q.step)*q.step,q.min,q.max).toFixed(6)
   const text=q.options?q.options.find(([v])=>v===x)?.[1]:String(x)+(q.unit||'')
   if(text==null)continue
   result[key]=x;note.push(q.label+' '+text)
  }
  if(!note.length)return false
  params(result)
  if(why)c.explain?.(note.join(' · '),why)
  return true
 }
 function next(key,amount,why=''){
  const q=controls.get(key)
  if(!q)return false
  const v=now[key],opts=q.options
  if(opts)return apply({[key]:opts[(opts.findIndex(([n])=>n===v)+1)%opts.length][0]},why)
  return apply({[key]:v>=q.max?q.min:min(q.max,v+(amount||q.step))},why)
 }
 function on(objects,fn,ref=root){
  const action=(uv,hit)=>fn(now,hit?.point?ref.worldToLocal(hit.point.clone()):null,hit)
  for(const obj of [objects].flat(Infinity)){
   if(!obj)continue
   obj.userData.pick=action
   obj.traverse(o=>{if(o.isMesh||o.element)o.userData.pick=action})
  }
 }
 return {apply,next,on,track:p=>{now=p}}
}
export async function create(c){
 const interact=interactions(c)
 const api=await prepare({...c,...interact})
 if(api){const update=api.update;api.update=(p,t,s)=>{interact.track(p);update?.(p,t,s)}}
 return api
}
async function prepare(c){
 const {id,subject}=c
 if(subject==='geo'){
  if(inSet(id,'globe coord localTime seasons datelineFlight sunIncline'))return earth(c)
  if(typeof geoMore==='function')return geoMore(c)
 }
 if(subject==='bio'){
  if(inSet(id,'cellMap waterCell'))return cells(c)
  if(typeof bioMore==='function')return bioMore(c)
 }
 return null
}
async function cells(c){
 const {root,T,load,id,label,params}=c,{press,find}=helpers(c),water=id==='waterCell';
 const objs=await Promise.all((water?['plant']:['plant','animal']).map(k=>load(k+'.glb')))
 const names=['细胞核','细胞膜','线粒体','细胞质','细胞壁','中央液泡','叶绿体','内质网','高尔基体','核糖体']
 const details=['含有遗传物质，是细胞代谢和遗传的控制中心。','将细胞和周围环境分隔开，控制物质进出。','有氧呼吸的主要场所，内膜折叠成嵴。','容纳多种细胞器，参与代谢活动。','在细胞膜外，对细胞起支持和保护作用。','含有细胞液，吸水后有助于细胞维持形态。','含光合色素，内部堆叠的绿色结构为基粒。','具有膜性通道，参与蛋白质等的合成和加工。','对来自内质网的蛋白质进行加工、分类和包装。','合成蛋白质的场所。']
 const anchors=[[[-1.12,-.08,.75],[-1.78,.22,.38],[1.51,.22,.53],[-.47,.55,.28],[-1.57,1.23,.43],[.36,.05,.62],[.81,.95,.52]],[[-.36,.13,.88],[1.67,-.16,.30],[.69,.94,.54],[-.6,-1.09,.33],[.04,-.52,.43],[.92,.22,.43],[-1.22,.22,.34]]]
 const groups=objs.map((o,j)=>{
  root.add(o)
  o.rotation.z=-.318
  o.traverse(obj=>{
   if(!obj.isMesh)return
   const a=obj.material
   a.roughness=.308
   a.onBeforeCompile=shader=>{
    shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
    float edge=pow(1.0-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.);
    vec3 R=reflect(-normalize(vViewPosition),normal);
    float panel=max(0.,dot(R,normalize(vec3(.54,.64,.4))));
    float strip=max(0.,dot(R,normalize(vec3(-.76,.31,.126))));
    outgoingLight*=.84+normal.y*.115;
    outgoingLight+=vec3(.64,.84,.94)*(.26*edge+pow(panel,34.)*.42+pow(strip,58.)*.5);
    #include <opaque_fragment>`)
   }
  })
  return anchors[j].map((xyz,i)=>{
   const g=find(o,(j?'a':'p')+'Part'+i),idx=j&&i>3?i+3:i
   instanceParts(T,g)
   press(g,names[idx],details[idx])
   const tag=label(names[idx],xyz,{parent:g,color:['#683aaa','#087670','#be5017','#235d68','#387644','#017a8c','#147748','#315bc1','#aa571b','#762469'][idx]})
   tag.visible=false
   c.on([g,tag],()=>{
    if(water)return c.next('outer',null,'观察原生质层与细胞壁之间的间距。')
    params({focus:i});c.explain?.(names[idx],details[idx]);return true
   })
   return {g,tag,idx}
  })
 })
 let spread=false,latest,lastShow=true
 const update=(p,t,show)=>{
  latest=p;lastShow=show
  const active=water?0:p.type,focus=water?5:p.focus
  for(let j=0;j<objs.length;j++){
   const obj=objs[j];obj.visible=j===active
   for(const {g,tag,idx} of groups[j]){
    const mark=idx===focus+(active===1&&focus>=4?3:0)
    tag.visible=!!show&&active===j&&(mark||(!water&&(idx===0||idx===(active?2:5))))
    const z=([.59,.12,.58,.06,0,.33,.55,.46,.45,.38][idx])
    g.position.z=(spread?z:0)+(mark&&idx!==3?.064:0)
    if(water){
      const delta=(p.outer===2?-.265:p.outer===0?.058:0)*p.step/100
      if(idx!==4){
       const size=1+delta*(idx===5?1.5:1)
       g.scale.set(size,size,1+delta)
      }
    }
   }
  }
 }
 const explode=()=>{spread=!spread;update(latest,0,lastShow)}
 return {view:[.16,-.706,1],hint:water?'点击细胞切换外液浓度':'点选细胞器，查看名称与功能',actions:[{name:'分层 / 复原',run:explode},...(water?[]:[{name:'切换细胞',run:()=>params({type:1-latest.type,focus:0})}])],update}
}
async function earth(c){
 const {T,id,root,load,label,focus}=c,{ball,rod,vector,find}=helpers(c)
 const model=await load('earth.glb');root.add(model)
 const world=find(model,'World'),image=world.material.map,solar=new T.Vector3(-1,0,0),R=1.55
 const pos=(lon,lat,r=R+.025)=>[r*sin(lon*rad)*cos(lat*rad),r*sin(lat*rad),r*cos(lon*rad)*cos(lat*rad)]
 const mat=new T.ShaderMaterial({
 uniforms:{surface:{value:image},solar:{value:solar},shade:{value:id==='coord'||id==='datelineFlight'?0:1},grid:{value:id==='coord'||id==='localTime'?1:0}},
 vertexShader:'varying vec2 st; varying vec3 N; varying vec3 V; void main(){ st=uv; N=normalize(position); V=normalMatrix*normal; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
 fragmentShader:`uniform sampler2D surface;uniform vec3 solar;uniform float shade;uniform float grid;varying vec2 st;varying vec3 N;varying vec3 V;
 void main(){
 vec3 n=normalize(N);vec3 v=normalize(V);
 vec3 c=pow(max(texture2D(surface,st).rgb,vec3(.001)),vec3(.45454));
 float ocean=smoothstep(.025,.088,min(c.b-c.r,2.4*(c.b-c.g)));
 vec3 land=clamp((c-vec3(.46,.45,.44))*vec3(1.52,1.35,1.45)+vec3(.35,.44,.32),.04,1.);
 vec3 sea=clamp(vec3(.07,.45,.73)+(c-vec3(.75,.82,.88))*vec3(.5,1.62,1.43),vec3(.025,.28,.60),vec3(.39,.86,.94));
 vec3 base=mix(land,sea,ocean);float L=dot(n,solar);
 float daylight=mix(1.,.19+.81*smoothstep(-.042,.055,L),shade);
 vec2 z=st*vec2(24.,12.);
 float k=min(abs(fract(z.x+.5)-.5)/max(.0001,fwidth(z.x)),abs(fract(z.y+.5)-.5)/max(.0001,fwidth(z.y)));
 base=mix(base,vec3(.95,.99,1.),(.39-.39*smoothstep(.3,1.05,k))*grid);
 base=base*daylight*(.78+.22*max(0.,dot(v,normalize(vec3(-.45,.58,1.)))))+vec3(.018,.052,.136)*(1.-daylight);
 base+=vec3(.28,.56,.74)*pow(1.-max(0.,v.z),3.)*.66;
 gl_FragColor=vec4(pow(max(base,vec3(0.)),vec3(2.2)),1.);
 #include <colorspace_fragment>
 }`})
 world.material.dispose();world.material=mat
 focus(world,'地球表面','地表影像来自 Natural Earth，自转方向为自西向东。')
 const ring=(col,w=.008,parent=model)=>{const q=new T.Mesh(new T.TorusGeometry(R+.012,w,6,160),new T.MeshBasicMaterial({color:col}));parent.add(q);return q}
 const latitude=ring('#ffefb6'),zero=ring('#ecfeff',.003),lonBand=ring('#fff6be'),term=ring('#ffd376',.006)
 zero.rotation.x=latitude.rotation.x=PI/2
 const axis=rod(.015,'#496582',[0,-1.84,0],[0,1.84,0],model)
 const a=ball(.064,'#ffac19',0,0,0,model,{emissive:'#ac4712'}),b=ball(.067,'#f04142',0,0,0,model,{emissive:'#b42317'})
 const labelA=label(id==='localTime'?'甲地':id==='datelineFlight'?'航班':'观测点',[0,.14,0],{parent:a,color:'#a35b02'})
 const labelB=label(id==='localTime'?'乙地':'直射点',[0,.14,0],{parent:b,color:'#ab352b'})
 const north=label('北极',[0,1.82,0],{parent:model,color:'#2e6077'})
 const locate=(p,q)=>{
  if(!q)return false
  const lon=Math.atan2(q.x,q.z)/rad,lat=asin(clip(q.y/q.length(),-1,1))/rad
  if(id==='coord')return c.apply({lat,lon},'按课程刻度定位，北纬和东经为正。')
  if(id==='localTime')return c.apply({b:lon},'乙地向东每移动 15°，地方时约提前一小时。')
  if(id==='datelineFlight')return c.next('dir',null,'以 180° 经线为理想日界线，比较两种跨越方向。')
  return c.apply(id==='sunIncline'?{a:lat}:{lat},'按模型刻度选取观测纬度，北纬为正、南纬为负。')
 }
 c.on([world,latitude,zero,lonBand,term,axis],locate,model)
 c.on([a,labelA],(p,q)=>id==='globe'?c.next('start',1,'地球每自转约 15°，地方时相差约 1 小时。'):id==='localTime'?c.next('hr',1):id==='coord'?c.next('lat',5):locate(p,q),model)
 c.on([b,labelB],()=>id==='localTime'?c.next('b',15):id==='sunIncline'?c.next('k',5):c.next('theta',30))
 c.on(north,()=>c.apply(id==='sunIncline'?{a:60}:{lat:80},'观测纬度已调到模型北侧上限。'))
 const tip={coord:'点地球定位经纬度',globe:'点地球选纬度，点观测点改时间',localTime:'点球面定位乙地经度',datelineFlight:'点地球切换航班方向',seasons:'点地球选纬度，点直射点换时节',sunIncline:'点球面选纬度，点红球改直射纬度'}
 let grid=mat.uniforms.grid.value
 let alwaysDay=false
 const update=(p,t,show)=>{
  const globe=id==='globe',season=id==='seasons',flight=id==='datelineFlight',time=id==='localTime',coord=id==='coord'
  const dec=globe?[23.5,0,-23.5][p.s]:season?asin(sin(23.5*rad)*sin((p.theta+t*20)*rad))/rad:id==='sunIncline'?p.k:0
  const lat=p.lat??p.a??0
  const hr=globe?p.start+t*2:time?p.hr:12
  const lon=flight?180+(p.dir?-1:1)*(t/12-.5)*30:time?p.a:coord?p.lon:120
  const sub=lon+(12-hr)*15
  const center=globe?sub+90:time?p.a+(Math.atan2(sin((p.b-p.a)*rad),cos((p.b-p.a)*rad))/rad)*.5:flight?180:coord?lon-16:lon+28
  model.rotation.y=-center*rad
  solar.set(...pos(sub,dec,1));term.quaternion.setFromUnitVectors(vector(0,0,1),solar)
  term.visible=!coord&&!flight&&!alwaysDay
  mat.uniforms.shade.value=coord||flight||alwaysDay?0:1;mat.uniforms.grid.value=grid
  latitude.visible=show&&!flight&&!time
  latitude.position.y=sin(lat*rad)*(R+.012);latitude.scale.setScalar(cos(lat*rad))
  lonBand.visible=coord||flight
  lonBand.rotation.y=(flight?270:lon+90)*rad
  a.position.set(...pos(lon,flight?26:time?0:lat,R+.031))
  b.position.set(...pos(time?p.b:sub,dec,R+.03))
  b.visible=!globe&&!coord&&!flight
  labelA.visible=!!show;labelB.visible=!!show&&b.visible&&(time?abs(p.a-p.b)>20:abs(lat-dec)>18)
  north.visible=!!show&&!(lat>62&&!time)
 }
 let state
 return {view:[.025,.14,1],hint:tip[id],dispose(){image?.dispose();image?.source?.data?.close?.()},actions:[{name:'经纬网',run:()=>{grid=1-grid;mat.uniforms.grid.value=grid}},...(id==='coord'||id==='datelineFlight'?[]:[{name:'昼夜明暗',run:()=>{alwaysDay=!alwaysDay;update(...state)}}])],update(p,t,s){state=[p,t,s];update(p,t,s)}}
}


function instanceParts(T,group){
 group.updateWorldMatrix(true,true)
 const sets=new Map(),inv=group.matrixWorld.clone().invert()
 group.traverse(mesh=>{
  if(!mesh.isMesh||mesh.isInstancedMesh)return
  const key=mesh.geometry.uuid+'/'+mesh.material.uuid
  if(!sets.has(key))sets.set(key,[])
  sets.get(key).push(mesh)
 })
 for(const list of sets.values()){
  if(list.length<3)continue
  const each=new T.InstancedMesh(list[0].geometry,list[0].material,list.length)
  each.name='batch_'+list[0].name
  list.forEach((o,i)=>{each.setMatrixAt(i,new T.Matrix4().multiplyMatrices(inv,o.matrixWorld));o.removeFromParent()})
  group.add(each)
 }
}
async function bioMore(c) {
 const {id,T,root,load,focus,label,params}=c,{mesh,ball,group,rod,line,press,find}=helpers(c)
 const mk=async(name)=>{const a=await load(name+'.glb');root.add(a);return a}
 const tags=[],tag=(name,xyz,g=root,color='#246955')=>{const x=label(name,xyz,{parent:g,color});tags.push(x);return x}
 const showTags=s=>tags.forEach(a=>a.visible=!!s)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i))
 const mark=(g,prefix,title,txt)=>g.traverse(x=>{if(x.isMesh&&x.name.startsWith(prefix))focus(x,title,txt)})
 if(id==='flowerFruit'){
  const a=await mk('bloom'),bloom=find(a,'Petals'),ov=find(a,'Ovary'),pollen=find(a,'Pollen')
  const eggs=times(4,i=>find(a,'Ovule'+i))
  instanceParts(T,bloom);instanceParts(T,pollen)
  press(bloom,'花冠与生殖结构','雄蕊的花药产生花粉，柱头可以接受花粉。')
  press(ov,'子房与胚珠','受精后，子房可发育成果实，胚珠可发育成种子。')
  const ta=tag('柱头',[0,.67,1]),tb=tag('子房',[.36,-.25,.52]),tc=tag('果实',[.92,.42,.61]),td=tag('种子',[-.45,.13,.92])
  let now
  c.on([a,ta,tb,tc],()=>c.next('stage'))
  c.on([eggs,td],()=>c.next('ov',1,'每枚胚珠正常受精发育时，可形成一粒种子。'))
  return {view:[.33,.26,1],hint:'点花冠切换发育阶段，点胚珠改变数量',actions:[{name:'下一阶段',run:()=>params({stage:(now.stage+1)%4})}],update(p,t,s){
   now=p
   const fruit=p.stage===3
   bloom.visible=!fruit;pollen.visible=p.stage===1
   ov.scale.setScalar(fruit?2.68:p.stage===2?1.44:1)
   ov.position.y=fruit?.21:0
   eggs.forEach((o,i)=>{o.visible=i<p.ov;const t=i*full/p.ov,d=p.ov>1?.157:0;o.position.set(d*sin(t),d*cos(t),p.ov>1?.487:.52);o.rotation.z=-t})
   ta.visible=tb.visible=s&&!fruit;tc.visible=td.visible=s&&fruit
  }}
 }
 if(inSet(id,'leafCarbon lightBalance seedling seedRate')){
  const seed=await mk('seed'),roots=find(seed,'Radicle'),shoot=find(seed,'Shoot'),pod=find(seed,'SeedPod')
  const leaves=[find(seed,'Leaf-1'),find(seed,'Leaf1')]
  const grow=id==='seedling',light=id==='leafCarbon'||id==='lightBalance'
  press(roots,'胚根发育为根','在适宜条件下，胚根首先突破种皮，发育为根。')
  press(shoot,'茎与叶','叶片能利用光能合成有机物，活细胞同时进行呼吸作用。')
  press(pod,'子叶','以菜豆为例，种子萌发时子叶可提供营养物质。')
  const tl=tag('根',[.36,-.49,.01],roots),tu=tag('叶',[.89,1.71,.11],shoot),tp=tag('子叶',[-.49,-.58,.15])
  const sun=ball(.21,'#ffa527',-1.45,1.38,.08,root,{emissive:'#ffc23c'});sun.visible=light
  const dots=times(15,i=>ball(.051,'#eab734',-1.72+i%5*.178,-1.55+Math.floor(i/5)*.19,.12))
  let now
  if(grow){
   c.on(seed,()=>c.next('phase'))
   c.on([roots,tl],()=>c.apply({part:0},'胚根最早突破种皮。'))
   c.on(tu,()=>c.apply({part:1},'胚芽发育成茎和叶。'))
   c.on(tp,()=>c.apply({part:2},'子叶提供幼苗萌发初期所需的营养。'))
  }else if(light)c.on([seed,sun,dots],()=>c.next(id==='leafCarbon'?'light':'a',10))
  else c.on([seed,dots],()=>c.next('a',1,'未萌发数增加时，发芽率下降。'))
  return {view:[.37,.03,1],center:grow?[0,0,0]:undefined,hint:light?'点太阳或叶片调节光强':grow?'点种子生长，点标签追踪结构':'点种子调未萌发数，色点表示比例',actions:grow?[{name:'下一阶段',run:()=>params({phase:(now.phase+1)%4})}]:[],update(p,t,s){
   now=p;const phase=grow?p.phase:3
   const L=light?(p.light??p.a)/100:0
   shoot.visible=phase>=2;roots.visible=phase>=1
   roots.scale.setScalar(phase===1?.7:1);shoot.scale.setScalar(phase===2?.53:1)
   leaves.forEach((o,i)=>{o.scale.setScalar(phase<3?.36:1);o.rotation.z=(i?1:-1)*(phase<3?.66:0)})
   tu.visible=s&&phase===3;tl.visible=s&&phase>0;tp.visible=s&&grow
   if(grow){for(const [i,obj] of [roots,shoot,pod].entries())obj.traverse(o=>{if(o.isMesh)o.material.emissive.set(i===p.part?'#794417':'#000000')})}
   sun.scale.setScalar(.4+.8*L)
   for(let i=0;i<dots.length;i++){
    const q=dots[i];q.visible=light?i<Math.round(L*dots.length):id==='seedRate'
    if(light){q.position.set(-1.45+(i%5)*.162,1.051-(i%5)*.077-Math.floor(i/5)*.14,.02);q.scale.setScalar(.49)}
    if(id==='seedRate')q.material.color.set(i<Math.round((1-p.a/p.k)*dots.length)?'#4eb13b':'#c59869')
   }
  }}
 }
 if(id==='stoma'){
  const skin=await mk('pore'),guards=times(2,i=>find(skin,'Guard'+i))
  for(let g of guards)press(g,'保卫细胞','成对的保卫细胞围成气孔，调节气体交换和水分散失。')
  const vapor=times(9,i=>ball(.048,'#3b98dc',sin(i*4)*.164,cos(i*1.92)*.27,.38+i*.106))
  tag('保卫细胞',[-.72,.48,.39]);tag('气孔',[0,-.35,.33])
  c.on([skin,tags],()=>c.next('open',25))
  c.on(vapor,()=>c.next('humidity',10))
  return {view:[.42,-.46,1],hint:'点气孔调开度，点蓝色水分调湿度',update(p,t,s){
   const k=p.open/100
   guards.forEach((o,i)=>{o.position.x=(i?1:-1)*(.183*k-.048);o.scale.x=.62+.38*k})
   vapor.forEach((v,i)=>v.visible=i<Math.round(k*(100-p.humidity)*9/80))
   showTags(s)
  }}
 }
 if(id==='strandRatio'){
  const a=await mk('dna');a.rotation.z=-.59
  let split=false
  const pairs=times(20,i=>times(2,j=>find(a,'Pair'+String(i).padStart(2,'0')+j)))
  const colors=['#ffba46','#ed5b76','#9c72cb','#4db451'].map(color=>new T.MeshStandardMaterial({color,roughness:.33}))
  const labelAT=tag('A–T',[-.08,-.83,.64],a,'#b94e1f'),labelGC=tag('G–C',[.13,.86,.64],a,'#6a43a6')
  let last
  c.on(a,()=>c.next('a',5,'示意 20 对碱基，比例取近似值。'))
  pairs.forEach((pair,i)=>c.on(pair,()=>c.apply({a:(20-i)*5},'选中位置至顶端表示 G–C，其余为 A–T。')))
  c.on(labelGC,()=>c.next('a',5));c.on(labelAT,p=>c.apply({a:p.a>0?max(0,p.a-5):100}))
  return {view:[.07,.11,1],hint:'点碱基划定 G–C 比例，示意 20 对',actions:[{name:'仅看骨架',run:()=>{split=!split;for(let x of pairs.flat())x.visible=!split;labelAT.visible=!split&&last[0];labelGC.visible=!split&&last[1]}}],update(p,t,s){
   const n=Math.round(p.a/5)
   for(let i=0;i<20;i++)for(let j=0;j<2;j++){
    let q=pairs[i][j],idx=(i>=20-n?2:0)+(i%2?1-j:j)
    q.material=colors[idx];focus(q,['腺嘌呤 A','胸腺嘧啶 T','鸟嘌呤 G','胞嘧啶 C'][idx],idx>1?'G 与 C 互补配对。':'A 与 T 互补配对。')
   }
   last=[s&&n<20,s&&n>0]
   labelAT.visible=!split&&last[0];labelGC.visible=!split&&last[1]
   labelAT.position.y=(-9.5+min(6,(19-n)/2))*.192;labelGC.position.y=(9.5-min(6,(n-1)/2))*.192
  }}
 }
 if(inSet(id,'breath ventilation')){
  const a=await mk('airway'),lungs=find(a,'Lungs'),diaphragm=find(a,'Diaphragm'),trachea=find(a,'Trachea')
  press(lungs,'肺','膈肌收缩下移，胸腔容积增加，肺扩张。')
  press(trachea,'气管','气管及各级支气管形成气体进出的通路。')
  press(diaphragm,'膈肌','吸气时膈肌收缩并变平，呼气时舒张上拱。')
  tag('气管',[.36,1.35,0]);tag('肺',[-1.02,-.28,.64]);const dt=tag('膈肌',[0,.18,.62],diaphragm)
  const bubbles=times(5,i=>ball(.043,'#00abdf',0,0,.182))
  const update=(p,t,s)=>{
   const q=(1-cos(t*(p.rate??p.a)*PI/30))/2
   const amp=id==='breath'?q*p.v/600:p.k/800
   lungs.scale.set(1+.071*amp,1+.207*amp,1+.097*amp)
   diaphragm.position.y=-1.426-.151*amp;diaphragm.scale.y=1-.655*amp
   showTags(s)
   bubbles.forEach((o,i)=>{o.visible=s&&id==='breath';o.position.y=.58+((1-q)*.96+i*.203)%.998})
  }
  c.on([lungs,diaphragm,tags[1],dt],()=>c.next(id==='breath'?'v':'k',100,'吸气时膈肌收缩下移，胸腔容积增大。'))
  c.on([trachea,bubbles,tags[0]],()=>c.next(id==='breath'?'rate':'a',2))
  return {view:[.294,.12,1],hint:'点肺调潮气量，点气管调呼吸频率',update}
 }
 if(inSet(id,'heartVolume bloodLoop')){
  const g=await mk('heart')
  mark(g,'Aorta','主动脉','连接左心室，将血液输送到全身。')
  mark(g,'PulmonaryArteries','肺动脉','将右心室泵出的血液输送到肺。')
  mark(g,'Atrium','心房','接收回流至心脏的血液。')
  mark(g,'Ventricle','心室','将血液泵入动脉。')
  const route=[[-.54,.394,.49],[-.475,-.42,.694],[-.16,.702,.716],[-1.42,1.22,.26],[1.18,.641,.16],[.697,.42,.54],[.591,-.47,.713],[.36,1.31,.117],[.119,-1.49,.15],[-.85,-.159,.233]]
  const bead=ball(.109,'#f7ae2c',0,0,.5,g,{emissive:'#c75702'}),pulse=id==='heartVolume'
  bead.visible=!pulse
  tag('主动脉',[.51,1.43,.23],g,'#bc2e43');tag('右心室',[-.688,-.619,.61],g,'#26508b');tag('左心室',[.712,-.616,.638],g,'#ae3643')
  let p0,sec=0
  const pulseAt=t=>{const f=sin(t*p0.a*PI/60)**4
   g.scale.setScalar(1-f*.14*p0.k/100)}
  function chooseHeart(i){
   if(pulse)return c.next(i===6||i===1?'k':'a',i===6||i===1?5:10)
   return c.apply({start:i},['右心房接收由腔静脉回流的血液。','右心室将血液泵至肺动脉。','肺动脉将血液送到肺。','肺部毛细血管进行气体交换。','肺静脉把血液送回左心房。','左心房接收来自肺静脉的血液。','左心室将血液泵入主动脉。','主动脉把血液送往全身。','血液与组织细胞进行物质交换。','腔静脉把血液送回右心房。'][i])
  }
  g.traverse(o=>{
   if(!o.isMesh)return
   const name=o.name,rt=o.parent?.name==='Chamber-1'
   const i=name.startsWith('Atrium')?(rt?0:5):name.startsWith('Ventricle')?(rt?1:6):name.startsWith('VenaCava')?9:name.startsWith('PulmonaryVein')?4:name.startsWith('Pulmonary')?2:7
   if(name.startsWith('Septum'))return
   c.on(o,()=>chooseHeart(i))
  })
  tags.forEach((q,i)=>c.on(q,()=>chooseHeart([7,1,6][i])))
  c.on(bead,p=>chooseHeart((p.start+1)%10))
  return {view:[.238,.108,1],hint:pulse?'点心室调每搏量，点心房调心率':'点心腔或血管选择循环起点',update(p,t,s){
   p0=p;showTags(s)
   if(!pulse){const i=(p.start+Math.floor(t))%10;bead.position.set(...route[i])}
  },...(pulse?{tick(_,delta){sec+=delta;pulseAt(sec)}}:{})}
 }
 if(inSet(id,'reflex stimulus')){
  const a=await mk('nerve')
  mark(a,'Dendrite','树突','接收传来的信息。');mark(a,'Axon','轴突','把兴奋传向轴突末梢。')
  mark(a,'Myelin','髓鞘','包绕在部分神经纤维外。')
  const bead=ball(.099,'#eb7d15',0,0,.2,root,{emissive:'#ad3e02'})
  tag('细胞体',[-1.35,.5,.235]);tag('轴突',[.484,-.067,.197]);tag('末梢',[1.89,.65,.17])
  if(id==='stimulus')c.on([a,bead],(p,q)=>q?c.apply({a:(q.x+.85)/.023}):false)
  else c.on([a,bead],()=>c.next('at',null,'本页模型展示单个神经元，完整反射弧请在课堂探究中查看。'))
  return {view:[.34,.238,1],hint:id==='reflex'?'点神经元推进反射过程':'点轴突选取信号传导距离',update(p,t,s){
   bead.visible=id==='stimulus'||[1,3].includes(p.at)
   if(id==='stimulus')bead.position.x=-.85+p.a*.023
   else {const blocked=(p.at===1&&p.breakAt===1)||(p.at===3&&p.breakAt!==0)
    bead.position.x=blocked?-.498:.937;bead.material.color.set(blocked?'#d81722':'#fcbe12')}
   showTags(s)
  }}
 }
 if(typeof dataBio==='function')return dataBio(c)
 return null
}

 const data=[
  ['冬冷夏雨',[-4,-1,6,15,21,25,27,26,21,14,5,-2],[3,5,9,21,34,76,188,160,51,24,8,3]],
  ['夏干冬雨',[10,11,13,16,20,25,28,28,24,20,15,11],[85,70,53,42,20,8,3,7,37,75,96,101]],
  ['全年高温多雨',[26,26,27,27,28,28,27,27,27,27,26,26],[228,165,181,178,171,149,166,182,161,193,230,241]]
 ];
 const knots=[[0,4300],[3,4650],[5,4480],[9,4570],[11,5120],[13,4400],[17,4500],[20,4320],[22,4420],[25,4250],[28,5090],[30,3630],[33,5700],[35,2780],[37,4210],[39,2380],[41,2830],[43,1010],[45,640],[48,570],[49,720],[51,480],[53,585],[56,380],[58,790],[60,570],[62,1140],[63,710],[66,1260],[68,1750],[70,880],[72,1060],[75,160],[78,78],[80,120],[83,42],[85,76],[88,31],[91,62],[95,20],[98,15],[100,4]];
 const northProfile=knots.map(([x,z])=>[x,x<=25?z:x>=75?Math.round(z*.8):({28:4950,30:4350,33:5500,35:3850,37:4100,39:2910,41:2350,43:1860,45:1670,48:1700,49:1290,51:1690,53:1630,56:1090,58:1480,60:1290,62:1370,63:980,66:1570,68:2140,70:1240,72:870})[x]]);

async function geoMore(c){
 const {id,T,root,load,focus,label,params,m}=c,{mesh,ball,group,rod,line,press,find,vector}=helpers(c)
 const mk=async name=>{const obj=await load(name+'.glb');root.add(obj);return obj}
 const tags=[],tag=(txt,p,parent=root,color='#255c68')=>{const q=label(txt,p,{parent,color});tags.push(q);return q}
 const show=s=>tags.forEach(x=>x.visible=!!s)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i))
 const box=(w,h,d,col,x,y,z,g=root,ops={})=>mesh(new T.BoxGeometry(w,h,d),col,x,y,z,g,ops)
 const disc=(r,h,col,x,y,z,g=root)=>mesh(new T.CylinderGeometry(r,r,h,72),col,x,y,z,g)
 const arrow=(col,a,b)=>{let o=new T.ArrowHelper(vector(0,1,0),vector(...a),1,col);root.add(o);orient(o,a,b);return o}
 const orient=(o,a,b)=>{o.position.set(...a);let v=vector(...b).sub(o.position);o.setLength(max(.01,v.length()),min(.17,v.length()*.31),.13);o.setDirection(v.normalize())}
 const pin=(col='#ff9123')=>ball(.083,col,0,0,0,root,{emissive:'#b44f06'})
 if(inSet(id,'rainSlope snowLine')){
  const view=await mk('highland'),alps=find(view,'Alpine'),cloud=find(view,'Nimbus'),drops=find(view,'Drops'),rain=id==='rainSlope'
  press(alps,'地形抬升','沿坡面上升的空气会逐渐冷却。')
  press(cloud,'抬升凝结高度','在理想条件下，湿空气达到抬升凝结高度后开始凝结。')
  instanceParts(T,drops)
  const wind=arrow('#166aab',[-1.72,.36,.24],[0,1.66,.24]),level=rod(.015,'#d6732e',[-2,1,.13],[2,1,.13]),point=pin()
  const windward=tag('迎风坡',[-1,.26,1.16]),leeward=tag('背风坡',[1,.26,1.16]),co=tag('凝结高度',[1.85,1,.36])
  const measure=tag('测温点',[0,.244,0],point)
  if(rain){
   c.on([view,wind,windward,leeward],()=>c.next('wind'))
   c.on([cloud,drops,level,co],()=>c.next('base',250,'比较山顶高度与抬升凝结高度。'))
  }else{
   c.on(view,(p,q)=>q?c.apply({a:q.y*5000/1.83}):false)
   c.on([point,measure],()=>c.next('a',250))
  }
  return {view:[.41,.584,1],center:[0,.8,0],fit:1.07,hint:rain?'点山坡换风向，点云调凝结高度':'点山体选择测温高度',update(p,t,s){
   const dir=p.wind?-1:1,mh=rain?p.h/1500:1.83,dh=rain?p.base/1500:0
   alps.scale.y=mh/1.83;cloud.visible=drops.visible=rain&&p.h>p.base
   cloud.position.set(-dir*clip(1.74-dh/mh,1.06,1.52),dh+.62,.56);drops.position.copy(cloud.position)
   wind.visible=rain;orient(wind,[-2.04*dir,.521,.66],[-.168*dir,mh+.29,.66])
   level.visible=s&&rain;level.position.y=dh;windward.position.x=-dir*1.25;leeward.position.x=dir*1.25
   co.position.y=dh;co.position.x=dir*1.739
   point.visible=!rain;point.position.set(-1.798+(p.a??0)/5000*1.91,(p.a??0)/5000*1.83+.099,.375)
   windward.visible=leeward.visible=co.visible=s&&rain;measure.visible=s&&!rain
   if(measure.element)measure.element.textContent=(p.a??0)+' m'
  }}
 }
 if(inSet(id,'waterBalance rainBudget meander flood')){
  const a=await mk('watershed'),channel=find(a,'Channel'),bank=find(a,'Bank'),foam=find(a,'Foam')
  const river=id==='meander',flood=id==='flood'
  press(channel,'河道','水从河道上游流向下游。')
  const bead=pin('#ffae2b'),spot=pin('#f05822')
  const path=[channel,bank,foam].map(o=>[o,o.geometry.attributes.position.array.slice()])
  const obs=tag('观察点',[0,.246,0],spot)
  const water=tag('河流',[0,.206,0],bead)
  const bars=times(3,i=>box(.207,1,.207,['#378bdd','#e97526','#189c74'][i],-1.02+1.0*i,0,-.842))
  const bl=['降水','蒸散','径流'].map((t,i)=>tag(t,[bars[i].position.x,1.2,-.842]))
  let last=''
  if(river){
   c.on([a,bead],(p,q)=>q?c.apply({bank:q.x<0?0:1,side:q.z>p.a*.0084*sin((q.x+2.27)*full/4.54)?1:0}):false)
   c.on([obs,spot],()=>c.next('side'))
  }else if(flood){
   c.on([a,bead],()=>c.next('r',10,'播放过程，观察洪峰与径流变化。'))
   c.on(channel,()=>c.next('h',1,'试着改变汇流时间，对照峰值流量。'))
  }else{
   c.on([a,bead],()=>c.next(id==='waterBalance'?'q':'a',50))
   bars.forEach((o,i)=>c.on([o,bl[i]],()=>c.next((id==='waterBalance'?['rain','e','q']:['a','k','a'])[i],id==='waterBalance'?null:i===1?40:50)))
  }
  return {view:river?[.096,1.88,1]:[.27,.84,1],hint:river?'点选两处弯道的上岸或下岸':flood?'点地面调降雨量，点河道换达峰时间':'点数据柱改变对应参数',update(p,t,s){
   const amp=river?p.a*.0084:.428,width=flood?.694+sqrt(p.r*p.c/100/p.h*max(0,1-abs(t-p.h)/p.h))*.16:1
   const sig=amp+','+width
   if(sig!==last){
    last=sig
    for(const [o,src] of path){
     const attr=o.geometry.attributes.position
     for(let j=0;j<src.length;j+=3){
      const w=sin((src[j]+2.27)*full/4.54)
      attr.array[j+2]=(src[j+2]-.47*w)*width+amp*w
     }
     attr.needsUpdate=true;o.geometry.computeBoundingSphere()
    }
   }
   const r=river?t/9:flood?t/12:.5
   bead.visible=water.visible=river||flood;water.visible=water.visible&&s
   bead.position.set((r-.5)*4.54,.14,sin(r*full)*amp)
   spot.visible=river;obs.visible=river&&s
   if(river){
    spot.position.set(p.bank?1.135:-1.135,.16,(p.bank?-amp:amp)+(p.side?.237:-.237))
    if(obs.element)obs.element.textContent=p.side===p.bank?'凸岸':'凹岸'
   }
   const vals=id==='waterBalance'?[p.rain,p.e,p.q]:[p.a,p.k,p.a-p.k]
   for(let i=0;i<3;i++){
    const h=max(.033,(vals[i]||1)/1000)
    bars[i].visible=!river&&!flood;bl[i].visible=s&&bars[i].visible
    bars[i].scale.y=h;bars[i].position.y=h*.5;bl[i].position.y=h+.173
   }
  }}
 }
 if(id==='plates'){
  const a=await mk('crust'),collide=find(a,'Collision'),spread=find(a,'Ridge'),sub=find(a,'Oceanic'),continent=find(a,'Continental'),l=find(a,'RidgeLeft'),r=find(a,'RidgeRight')
  press(sub,'大洋板块','较密的大洋板块向另一板块下方俯冲。')
  press(spread,'洋中脊','板块相互分离时，新的洋壳逐步形成。')
  const left=arrow('#126b9d',[-1.82,.741,0],[-.81,.741,0]),right=arrow('#b7522d',[1.82,.99,0],[.81,.99,0])
  const title=tag('俯冲带',[.18,-.48,1.2]),tt=tag('洋中脊',[0,.52,.4])
  let latest
  c.on([a,left,right,title,tt],()=>c.next('mode'))
  return {view:[.24,.39,1],hint:'点板块切换边界，位移已放大',actions:[{name:'切换边界',run:()=>params({mode:1-latest.mode})}],update(p,t,s){
   latest=p;const f=p.years*p.rate*.00155*t/8
   collide.visible=!p.mode;spread.visible=!!p.mode
   l.position.x=-f;r.position.x=f;sub.position.x=f;sub.position.y=-f*.242;continent.position.x=-f*.26
   const sign=p.mode?-1:1
   for(let [o,d,y] of [[left,-1,.751],[right,1,.938]]){
    orient(o,[d*(1.32+sign*.46),y,0],[d*(1.32-sign*.46),y,0]);o.visible=!!s
   }
   title.visible=s&&!p.mode;tt.visible=s&&!!p.mode
  }}
 }
 if(inSet(id,'farmChoice farmProfit urbanization rent mapTravel scaleMap population age depRatio')){
  const a=await mk('town'),city=find(a,'Urban'),country=find(a,'Rural')
  instanceParts(T,city);instanceParts(T,country)
  press(city,'城镇','高密度建筑群表示城镇用地。');press(country,'乡村','田块和农舍表示农业用地。')
  const loc=pin(),dist=rod(.017,'#e9830d',[-1.89,.167,.015],[1.89,.167,.015])
  const rural=tag('乡村',[-1.42,.74,-.61]),town=tag('城镇',[1.34,1.36,-.37]),at=tag('观测位置',[0,.241,.02],loc)
  const pop=inSet(id,'age population depRatio')
  const plots=times(3,i=>box(.407,1,.372,['#2d9e90','#347bd2','#eb8142'][i],(i-1)*.87,.3,.8))
  const keys=id==='age'?['少儿','劳动年龄','老年']:id==='population'?['出生','死亡','净迁移']:['劳动年龄','老年']
  const labels=keys.map((x,i)=>tag(x,[(i-1)*.87,1,.83]))
  if(pop){
   const keys=id==='age'?['child','old','old']:id==='population'?['birth','death','net']:['a','k']
   plots.forEach((q,i)=>c.on([q,labels[i]],p=>{
    if(id==='age'&&i===1)return c.apply(p.old>=10?{old:p.old-5}:p.child>=15?{child:p.child-5}:{child:25,old:10},'劳动年龄人口占比等于 100% 减去少儿和老年人口占比。')
    return c.next(keys[i],id==='age'?5:id==='depRatio'?5:1)
   }))
  }else{
   const [key,hi]={farmProfit:['a',300],farmChoice:['d',200],mapTravel:['a',10],scaleMap:['d',10],rent:['x',12],urbanization:['move',30]}[id]
   c.on(a,(p,q)=>q?c.apply({[key]:hi*clip(.5+(id==='rent'?-1:1)*q.x/3.66)}):false)
   c.on([dist,loc],(p,q)=>q?c.apply({[key]:hi*clip(.5+(id==='rent'?-1:1)*q.x/3.66)}):false)
   c.on(town,()=>c.apply({[key]:id==='rent'?0:hi}))
   c.on(rural,()=>c.apply({[key]:id==='rent'?hi:0}))
   c.on(at,()=>c.next(key,hi/10))
  }
  return {view:[.398,.64,1],hint:pop?'点数据柱调整人口参数':id==='urbanization'?'点道路选取迁移人数':'点道路或建筑选取距离',update(p,t,s){
   const urban=id==='urbanization'
   const pr=urban?clip(p.move/30):id==='rent'?p.x/12:id==='scaleMap'?p.d/10:id==='mapTravel'?p.a/10:id==='farmProfit'?p.a/300:(p.d??1)/200
   const x=1.83*(id==='rent'?1-2*pr:2*pr-1)
   loc.position.set(x,.198,0);loc.visible=dist.visible=!pop
   let offset=1.83*(id==='rent'?1:-1)
   line(dist,[offset,.168,0],[x+.001,.168,0])
   if(urban){city.scale.y=.77+.45*(p.move+p.town)/100;country.scale.y=1-pr*.69}
   rural.visible=town.visible=s&&!pop;at.visible=s&&!pop
   if(at.element&&!pop)at.element.textContent=urban?'迁移 '+p.move+' 万人':id==='mapTravel'?p.a+' cm':id==='scaleMap'?p.d+' cm':(p.x??p.d??p.a)+' km'
   if(pop){
    city.scale.y=country.scale.y=.174
    let values=id==='age'?[p.child,100-p.child-p.old,p.old]:id==='population'?[p.birth,p.death,p.net]:[p.a,p.k]
    const k=id==='age'?73:id==='population'?30:120
    labels.forEach((lb,i)=>{
     const h=max(.03,abs(values[i])*1.73/k)
     plots[i].scale.y=h;plots[i].position.y=h/2+.04;lb.position.y=h+.196;lb.visible=s
     if(lb.element)lb.element.textContent=keys[i]+' '+values[i]+(id==='age'?'%':id==='population'?'‰':'')
    })
    plots[2].visible=labels.length===3
   }else plots.forEach(x=>x.visible=false)
  }}
 }
 if(id==='sunHeight'){
  const floor=disc(2,.178,'#d5e8b0',0,-.096,0)
  const stick=rod(.051,'#e26828',[0,0,0],[0,1.21,0]),shadow=rod(.044,'#566066',[0,0,0],[1,0,0]),sun=ball(.116,'#f5a70d',1,1,1,root,{emissive:'#e77311'})
  const light=rod(.019,'#f5ad24',[0,0,0],[0,1.21,0])
  tag('北',[1.882,.104,0]);tag('南',[-1.882,.104,0])
  const reach=tag('影端',[0,.118,0])
  c.on([sun,light],()=>c.next('s'))
  c.on([stick,shadow,reach],()=>c.next('h',.5))
  c.on(floor,(p,q)=>q?c.apply({lat:q.x*40},'右方为北，左方为南。'):false)
  return {view:[.15,.517,1],hint:'点太阳换节气，点杆改高度，右方为北',update(p,t,s){
   const d=p.lat-[23.5,0,-23.5][p.s],el=(90-abs(d))*rad
   const ratio=min(.637,1.646/(p.h*max(.001,1/Math.tan(max(.001,el)))))
   const h=p.h*ratio,x=Math.sign(d)*h/Math.tan(max(.001,el))
   line(stick,[0,0,0],[0,h,0]);line(shadow,[0,.027,0],[x,.027,0])
   sun.position.set(-Math.sign(d)*1.34*cos(el),h+1.34*sin(el),0)
   line(light,sun.position.toArray(),[x,.028,0])
   shadow.visible=d!==0&&el>0;light.visible=sun.visible=el>0;show(s);reach.visible=s&&shadow.visible
   reach.position.x=x
  }}
 }
 if(id==='climate'){
  const base=box(4.5,.097,1.383,'#92aec5',0,-.084,0),bars=times(12,i=>box(.216,1,.294,'#409ad0',.338*(i-5.5),0,-.256)),pts=times(12,i=>ball(.057,'#ee6248',.338*(i-5.5),0,.281))
  const wires=times(11,i=>rod(.018,'#e66843',[0,0,0],[0,1,0]))
  const cur=tag('月份',[0,2.37,.0])
  tag('气温',[2.184,.264,.456],root,'#a94430');tag('降水',[-2.14,.28,-.47])
  let now
  for(let i=0;i<12;i++)c.on([bars[i],pts[i]],()=>c.apply({i:i+1}))
  c.on([base,wires],(p,q)=>q?c.apply({i:Math.round(q.x/.338+6.5)}):false)
  c.on(cur,()=>c.next('i'))
  return {view:[.161,.37,1],hint:'点降水柱或气温点查看对应月份',actions:[{name:'下一月',run:()=>params({i:now.i%12+1})}],update(p,t,s){
   now=p;show(s)
   const [_,a,b]=data[p.k]
   for(let i=0;i<12;i++){
    const j=(i+p.s*6)%12,h=b[j]*.0083,active=p.i===i+1
    bars[i].scale.y=h;bars[i].position.y=h/2;bars[i].material.color.set(active?'#1562b5':'#4cb9d8')
    pts[i].position.y=(a[j]+10)*.052;pts[i].scale.setScalar(active?1.65:1)
    if(i)line(wires[i-1],pts[i-1].position.toArray(),pts[i].position.toArray())
    if(active){
     cur.position.set(pts[i].position.x,max(h,pts[i].position.y)+.24,.31)
     if(cur.element)cur.element.textContent=p.i+'月 '+a[j]+'℃ · '+b[j]+' mm'
    }
   }
  }}
 }
 return relief(c)
}


async function relief(c){
 const {T,id,root,label,params,focus}=c,{mesh,rod,line,ball,group,vector}=helpers(c)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i)),tags=[]
 const tag=(t,p,parent=root)=>{let o=label(t,p,{parent,color:'#264e73'});tags.push(o);return o}
 const show=s=>tags.forEach(o=>o.visible=!!s)
 const box=(w,h,d,col,x,y,z,g=root,ops={})=>mesh(new T.BoxGeometry(w,h,d),col,x,y,z,g,ops)
 const bead=(g=root)=>ball(.083,'#fb871d',0,0,0,g,{emissive:'#af3629'})
 const base=()=>box(4.46,.29,2.375,'#b7895f',0,-.151,0)
 if(id==='contour'){
  base()
  const peak=mesh(new T.ConeGeometry(1,1,92), '#87b75b',0,.796,0)
  const levels=times(11,i=>mesh(new T.TorusGeometry(1,.012,7,110),'#866320',0,0,0))
  const v=peak.geometry.attributes.position,src=v.array.slice()
  const poi=bead(),survey=tag('测点',[0,.183,.08],poi)
  tag('西',[-2.15,.21,.78]);tag('东',[2.15,.21,.78])
  c.on([peak,levels],(p,q)=>q?c.apply({x:(q.x/2.11+1)*1400}):false)
  c.on([survey,poi],()=>c.next('step'))
  return {view:[.22,.711,1],fit:1.045,hint:'点坡面选测点，点测点换等高距',update(p,t,s){
   show(s);let px=[0,485,-485][p.type]/1400*2.11
   const h=1.58,xx=(p.x/1400-1)*2.11
   peak.position.y=h/2;peak.scale.y=h
   for(let j=0;j<v.count;j++)v.setX(j,src[3*j]*2.11+px*(src[3*j+1]+.5))
   v.needsUpdate=true;peak.geometry.computeVertexNormals();peak.geometry.computeBoundingSphere()
   levels.forEach((o,i)=>{let u=(i+1)*p.step/600;o.visible=u<1;o.rotation.x=PI/2;o.scale.set(2.11*(1-u),1-u,.818);o.position.set(px*u,h*u+.008,0)})
   poi.position.set(xx,.065+h*(1-abs(xx-px)/(xx<px?2.11+px:2.11-px)),0)
  }}
 }
 if(inSet(id,'profile chinaSteps')){
  const china=id==='chinaSteps'
  const paths=[[100,210,400,670,780,570,320,150,230,430,530],[650,580,450,290,140,100,130,210,350,540,640],[230,260,275,260,250,240,220,180,155,125,90]]
  const defs=china?[knots,northProfile]:paths.map(list=>list.map((h,i)=>[i*10,h]))
  base()
  const slopes=defs.map((d,i)=>{
    const x=new T.Shape();x.moveTo(-2.17,0);d.forEach(([q,h])=>x.lineTo((q-50)*.0434,h/(china?3300:472)));x.lineTo(2.17,0);x.closePath()
    const wall=mesh(new T.ExtrudeGeometry(x,{depth:1.63,bevelEnabled:false}),'#c99761',0,0,-.816)
    d.forEach(([u,h],j)=>{if(!j)return
      let [u1,h1]=d[j-1],dx=(u-u1)*.0434,dy=(h-h1)/(china?3300:472)
      const col=china&&h>4100?'#ddeaf9':h<(china?300:300)?'#5ea457':'#84b63f'
      const tile=box(Math.hypot(dx,dy)+.014,.042,1.654,col,(u+u1-100)*.0217,(h+h1)*.5/(china?3300:472),.815,wall)
      tile.rotation.z=Math.atan2(dy,dx)
    })
    return wall
  })
  const poi=bead();const here=tag('剖面测点',[0,.215,.07],poi)
  tag('起点',[-2.084,.184,1.08]);tag('终点',[2.084,.184,1.08])
  c.on(slopes,(p,q)=>q?c.apply(china?{site:q.x/.0434+50}:{x:q.x/.434+5}):false)
  c.on([poi,here],()=>c.next(china?'route':'s'))
  return {view:[.313,.43,1],hint:'点地形选测点，点测点换路线',update(p,t,s){
   show(s)
   const i=china?p.route:p.s,x=china?min(100,p.site+8*t):p.x*10,ys=china?1:800/p.zoom,d=defs[i]
   slopes.forEach((o,j)=>{o.visible=j===i;o.scale.y=ys})
   const j=d.findIndex(([u])=>u>=x),[u,z]=d[j],[u1,z1]=d[max(0,j-1)],h=z1+(z-z1)*(x-u1)/(u-u1||1)
   poi.position.set((x-50)*.0434,(h*ys)/(china?3300:472)+.097,.335)
   if(here.element)here.element.textContent=Math.round(h)+' m'
  }}
 }
 if(id==='discharge'){
  const water=box(1,1,2.17,'#2ca2c3',0,.524,0,root,{opacity:.73,transparent:true,depthWrite:false})
  const v=water.geometry.attributes.position,src=v.array.slice()
  const banks=[-1,1].map(s=>{
    const q=new T.Shape();q.moveTo(0,0);q.lineTo(s*1.19,.88);q.lineTo(s*1.99,.88);q.lineTo(s*1.99,-.11);q.lineTo(0,-.11);q.closePath()
    return mesh(new T.ExtrudeGeometry(q,{depth:2.18,bevelEnabled:false}),'#b18858',0,0,-1.09)
  })
  const bed=box(1,.11,2.18,'#b18858',0,-.054,0)
  const bedtag=tag('河底',[0,-.066,1.13]),surf=tag('水面',[0,.89,.01])
  c.on([bed,bedtag],()=>c.next('bottom',2))
  c.on([water,surf],()=>c.next('depth',.5))
  c.on(banks,(p,q)=>q?c.apply({depth:q.y/.147}):false)
  return {view:[.241,.435,1],fit:1.07,hint:'点岸坡选水深，点河底调宽度',update(p,t,s){
   show(s)
   const width=.0538*p.bottom,h=.147*p.depth
   banks.forEach((o,i)=>o.position.x=(i-.5)*width)
   bed.scale.x=width
   water.position.y=h/2;water.scale.y=h
   for(let j=0;j<v.count;j++)v.setX(j,src[j*3]*(width+(src[j*3+1]+.5)*p.depth*.2152))
   v.needsUpdate=true;water.geometry.computeVertexNormals();water.geometry.computeBoundingSphere()
   surf.position.y=h+.195
  }}
 }
 if(id==='seaBreeze'){
  base()
  const ocean=box(2.24,.155,2.395,'#34b4d3',-1.114,.062,0)
  const shore=box(2.24,.225,2.395,'#80bd52',1.107,.091,0)
  const air=times(24,i=>ball(.058,'#40abe0'))
  const flow=times(4,i=>mesh(new T.ConeGeometry(.1,.24,12),'#398ed7',0,0,0))
  tag('海面',[-1.416,.174,.944]);tag('陆地',[1.414,.228,.943])
  c.on([ocean,tags[0]],()=>c.next('sea',2))
  c.on([shore,tags[1]],()=>c.next('land',2))
  c.on([air,flow],p=>c.apply({land:p.sea+(p.land>p.sea?-4:4)}))
  return {view:[.31,.44,1],hint:'点击海面或陆地升温，点气流反向',update(p,t,s){
   show(s);let d=Math.sign(p.land-p.sea)
   for(let set of [air,flow])set.forEach((o,i)=>{
    let a=(i/set.length+(set===flow?0:t*d/9))*full
    o.visible=d!==0;o.position.set(1.453*cos(a),1.32+.824*sin(a),0)
    o.material.color.set(cos(a)*d>0?'#e96732':'#2687c8')
    if(set===flow)o.rotation.z=Math.atan2(1.453*sin(a)*d,.824*cos(a)*d)
   })
  }}
 }
 if(id==='cyclone'){
  mesh(new T.CylinderGeometry(1.822,1.822,.108,88),'#bcdae4',0,-.068,0)
  for(let i=0;i<5;i++){const o=mesh(new T.TorusGeometry(.41+i*.319,.011,6,96),'#408795',0,.018,0);o.rotation.x=PI/2}
  const winds=times(5,i=>times(19,j=>ball(j===18?.072:.038,'#1379cb')))
  const column=times(5,i=>mesh(new T.ConeGeometry(.067,.134,12),'#e97643',0,i*.18,0))
  const center=tag('中心气流',[0,1.35,0])
  c.on(root,()=>c.next('hemi'))
  c.on([column,center],()=>c.next('low'))
  return {view:[.106,1.64,1],hint:'点环流换半球，点中心切换气压',update(p,t,s){
   show(s);const dr=p.low?-1:1,rotate=p.low===p.hemi?1:-1
   winds.forEach((w,i)=>w.forEach((o,j)=>{
    const a=t/8*rotate*1.778+i*full/5+rotate*j/18*2.36
    const r=p.low?.316+1.329*j/18:1.645-1.329*j/18
    o.position.set(r*cos(a),.086,-r*sin(a))
   }))
   column.forEach((o,i)=>{o.rotation.z=p.low?PI:0;o.position.y=.134+((i+dr*t*1.836)%5+5)%5*.213})
   if(center.element)center.element.textContent=p.low?'高压 · 下沉':'低压 · 上升'
  }}
 }
 if(id==='front'){
  base()
  const cold=box(4.41,1.27,1.96,'#4097d0',0,.642,0)
  const warm=box(4.41,1.27,1.965,'#ed9a54',0,.642,0)
  const src=cold.geometry.attributes.position.array.slice()
  const site=rod(.026,'#324a5f',[0,0,1.07],[0,.645,1.07])
  const st=tag('测站',[0,.741,1.07])
  const coldName=tag('冷气团',[-1.46,.617,1.025]),warmName=tag('暖气团',[1.46,.617,1.025])
  c.on([cold,warm,coldName,warmName],()=>c.next('mode'))
  c.on([site,st],()=>c.next('x',20))
  return {view:[.315,.399,1],hint:'点气团切换锋面，点测站调整距离',update(p,t,s){
   show(s);const x=(24*t-120)*.012,sg=p.mode?-1:1
   for(let o of [cold,warm]){
    const v=o.geometry.attributes.position
    for(let j=0;j<v.count;j++){
     const q=src[j*3],h=src[j*3+1]+.635
     if((q*sg>0)===(o===cold))v.setX(j,clip(x-sg*h*(p.mode?.934:.478),-2.151,2.151))
     else v.setX(j,q)
    }
    v.needsUpdate=true;o.geometry.computeVertexNormals();o.geometry.computeBoundingSphere()
   }
   coldName.position.x=-1.88*sg;warmName.position.x=1.88*sg;site.position.x=st.position.x=(p.x-120)*.012
  }}
 }
 return null
}


async function dataBio(c){
 const {T,id,root,label,params,focus,m,load}=c,{mesh,rod,line,ball,group,vector,find,press}=helpers(c)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i)),tags=[]
 const tag=(t,p,parent=root)=>{let o=label(t,p,{parent,color:'#1b6263'});tags.push(o);return o}
 const show=s=>tags.forEach(o=>o.visible=!!s)
 const box=(w,h,d,col,x,y,z,g=root,ops={})=>mesh(new T.BoxGeometry(w,h,d),col,x,y,z,g,ops)
 const bead=(g=root)=>ball(.07,'#fb982e',0,0,0,g,{emissive:'#ae5216'})
 const mk=async(name)=>{const a=await load(name+'.glb');root.add(a);return a}
 if(id==='digestion'){
  const gut=await mk('tract')
  const gl=times(5,i=>find(gut,'Tract'+i)),names=['口腔','食管','胃','小肠','大肠']
  const places=[[0,1.48,.34],[0,1.036,.137],[.434,.49,.453],[-.01,-.76,.316],[.961,-.72,.264]]
  const point=bead(),at=tag('口腔',[.342,.099,.092],point)
  gl.forEach((a,i)=>{instanceParts(T,a);a.traverse(o=>{if(o.isMesh)o.userData.pick=()=>params({pos:i})})})
  let now
  return {view:[.23,.163,1],hint:'点按模型，追踪营养物质的消化起点',actions:[{name:'消化起点',run:()=>params({pos:[0,2,3][now.kind]})}],update(p,t,s){
   now=p;point.position.set(...places[p.pos]);at.visible=s;if(at.element)at.element.textContent=names[p.pos]
   gl.forEach((g,i)=>g.traverse(o=>{if(o.isMesh)o.material.emissive.set(i===p.pos?'#aa4b1c':'#000000')}))
  }}
 }
 if(id==='nephronRoutes'){
  const ren=await mk('renal'),q=bead(),r=bead()
  tag('肾小球',[-1.146,.36,.57]);tag('肾小管',[.31,-.826,.126]);tag('集合管',[1.515,-.61,.19])
  const wsp=pts=>new T.CatmullRomCurve3(pts.map(x=>vector(...x)))
  const blood=wsp([[-1.96,.942,.274],[-1.246,.537,.558],[-1.39,1.173,.171],[-.347,1.1,.132],[-.18,-.543,.096],[.254,-1.196,.092],[.853,.677,.13],[1.989,1.091,.15]])
  const urine=[[-1.96,.942,.274],[-1.246,.537,.558],[-.827,.339,.243],[-.433,.46,.173],[-.075,.606,.167],[.044,-.52,.165],[.244,-.975,.156],[.519,-.45,.213],[.633,.58,.17],[.918,.478,.167]]
  const filtered=wsp(urine.concat([[1.49,.421,.186],[1.49,-1.106,.186]])),reabs=wsp(urine.concat([[1.026,.905,.159],[1.981,1.061,.17]]))
  c.on(ren,()=>c.next('item',null,'光点只表示路径，位置与进度为示意。'))
  c.on([q,r],()=>c.next('start',20))
  tags.forEach((o,i)=>c.on(o,()=>c.apply({start:[10,60,95][i]},'不同物质的移动路径和终点不同。')))
  return {view:[.326,.22,1],hint:'点模型换追踪物质，点光点推进进度',update(p,t,s){
   let u=clip((p.start+10*t)/100);show(s)
   q.position.copy((p.item?reabs:blood).getPoint(u));r.visible=p.item===2;r.position.copy(filtered.getPoint(u));q.material.color.set(['#a052bc','#f8ca2d','#68bfe4'][p.item]);r.material.color.set('#68bfe4')
  }}
 }
 if(id==='scopeArea'){
  const a=await mk('scope');a.position.x=-.946
  const field=mesh(new T.CylinderGeometry(1.036,1.036,.079,60),'#ebfae9',1.347,.014,.017);field.rotation.x=PI/2
  const objs=times(57,i=>{const o=ball(.108,'#56b882',1.347,0,.115);o.scale.z=.5;return o})
  tag('物镜',[-1.264,.087,.25]);tag('视野',[1.347,1.144,.092])
  c.on([a,field,objs,tags],()=>c.next('a',5,'同一目镜下，物镜倍率越高，视野直径越小。'))
  return {view:[.29,.133,1],hint:'点显微镜或视野切换物镜倍率',update(p,t,s){
   show(s)
   const l=p.a/20
   objs.forEach((o,i)=>{const d=sqrt(i)*.252*l;o.visible=d<1-.097*l;o.position.x=1.347+min(d,.91)*cos(i*2.4);o.position.y=min(d,.91)*sin(i*2.4);o.scale.set(l,l,.5*l)})
  }}
 }
 if(id==='retinalFocus'){
  const eye=ball(1,'#93c6e2',1.06,0,0,root,{transparent:true,opacity:.31,depthWrite:false}),ret=ball(1,'#e47258',2.03,0,0),lens=ball(1,'#3fb5bd',.096,0,0)
  lens.scale.set(.125,.544,.537);ret.scale.set(.048,.43,.436)
  const cor=ball(1,'#299cb6',-1.621,0,0,root,{transparent:true,opacity:.52})
  const bc=times(14,i=>{let a=(i/13-.5)*PI;return mesh(new T.TorusGeometry(.64*i/13,.021+.071*(i/13)**2,6,36),'#42c7d8',-1.621,0,0)})
  bc.forEach(o=>o.rotation.y=PI/2)
  cor.scale.set(.135,.646,.644)
  const focusPoint=bead(),rays=[-1,1].map(()=>times(3,i=>rod(.018,'#e7a22b',[-2,0,0],[2,0,0])))
  tag('晶状体',[.12,.718,0]);tag('视网膜',[0,1.52,.1],ret);tag('焦点',[0,-.261,.29],focusPoint)
  c.on([eye,ret,tags[1]],()=>c.next('axis'))
  c.on([lens,cor,bc,tags[0]],()=>c.next('glass'))
  c.on([focusPoint,tags[2]],p=>c.apply({glass:p.axis},'在这个简化模型里，合适的镜片使焦点位于视网膜上。'))
  return {view:[.07,.252,1],hint:'点眼球改眼轴，点焦点匹配镜片',update(p,t,s){
   show(s);const d=[182,227,141][p.axis],b=[182,227,141][p.glass],u=1/b-1/182,h=.244*(1-230*u/(1+230*u))
   eye.scale.set((d*.0075+.37)*.5,1,1);eye.position.x=.096+(d*.0075-.37)*.5;ret.position.x=.096+d*.0075
   cor.visible=p.glass===2;bc.forEach(o=>o.visible=p.glass===1)
   focusPoint.position.set(.096+b*.0075,0,.042)
   rays.forEach((r,j)=>{const f=j?1:-1;line(r[0],[-2.47,.244*f,0],[-1.621,.244*f,0]);line(r[1],[-1.621,.244*f,0],[.096,f*h,0]);line(r[2],[.096,f*h,0],[.096+max(d,b)*.0075,f*h*(1-max(d,b)/b),0])})
  }}
 }
 if(id==='cellRatio'){
  const cubes=times(64,i=>box(1,1,1,'#40af90',0,0,0))
  let spread=true,now
  function update(p){
   now=p;const n=p.n,l=(1.994+p.a*.018)/n
   cubes.forEach((o,i)=>{o.visible=i<n**3
    if(!o.visible)return
    o.scale.setScalar(l*.989)
    o.position.set(i%n-(n-1)/2,Math.floor(i/n)%n-(n-1)/2,Math.floor(i/n/n)-(n-1)/2).multiplyScalar(l*(spread?1.207:1))
    o.material.color.setHSL(.388+i%5*.025,.49,.465+i%3*.045)})
  }
  c.on(cubes,()=>c.next('n',1))
  return {view:[.748,.526,1],fit:1.23,hint:'点立方体切换每边等分数',actions:[{name:'分开 / 合拢',run:()=>{spread=!spread;update(now)}}],update}
 }
 if(inSet(id,'mitosis meiosis')){
  const reduction=id==='meiosis'
  const shells=times(4,i=>ball(1,'#73d8c1',0,0,0,root,{opacity:.243,transparent:true,depthWrite:false}))
  const units=times(12,i=>{
   const g=group();let a=rod(.046,'#3361b2',[-.115,-.184,0],[.115,.184,0],g),b=rod(.046,'#3361b2',[.115,-.184,0],[-.115,.184,0],g)
   const y=ball(.056,'#f5ae2d',0,0,0,g);return {a,b,g}
  })
  const title=tag('分裂阶段',[0,1.58,.12])
  let now
  c.on([shells,units.map(q=>q.g),title],()=>c.next('phase'))
  return {view:[.08,.14,1],hint:'点细胞切换阶段，结构按计数示意',actions:[{name:'下一阶段',run:()=>params({phase:(now.phase+1)%5})}],update(p,t,s){
   now=p;show(s);const q=p.phase,n=reduction?[1,1,2,2,4][q]:q===4?2:1
   if(title.element)title.element.textContent=m.params[0].options[q][1]
   const count=reduction?[4,4,2,4,2][q]:p.n*(q===3?4:2)
   shells.forEach((o,i)=>{o.visible=i<n;o.scale.set(n===1?1.972:.952,n===4?.698:1.238,.626);o.position.set(n>1?(i%2?1.07:-1.07):0,n===4?(i<2?.746:-.746):0,0)})
   units.forEach(({a,b,g},i)=>{
    const j=Math.floor(i/count),k=i%count
    g.visible=i<n*count;if(!g.visible)return
    const split=q===3||(reduction&&q===1),copies=split?count/2:count
    const relax=(q===0||!reduction&&q===1)
    g.position.copy(shells[j].position)
    if(relax){g.position.x+=1.027*cos(i*full/count);g.position.y+=.632*sin(i*full/count)}
    else{g.position.x+=split?(k<copies?-1:1)*(n===1?.868:.417):0;g.position.y+=(k%copies-(copies-1)*.5)*min(.544,1.868/copies)}
    const idx=reduction&&q>=1?((q===1?(k<copies?0:1):q===4?Math.floor(j/2):j)+(p.way&&k%2?1:0))%2:k%2
    a.material.color.set(idx?'#d94750':'#2366c4');b.material.color.copy(a.material.color)
    b.visible=q<3;g.scale.setScalar(copies>4?.637:.9)
   })
  }}
 }
 if(inSet(id,'pea independent')){
  const n=id==='pea'?2:4,r=1.263/n,k=2.993/n
  const grid=times(n*n,i=>{const x=(i%n-(n-1)/2)*k,y=((n-1)/2-Math.floor(i/n))*k;const o=ball(r,'#ffc348',x,y,0);o.userData.pick=()=>params({focus:i});return o})
  const chosen=tag('组合',[0,0,.52])
  let now
  const combo=a=>n===2?['AA','Aa','aa'][a].split(''):(g=>[g[0]+g[2],g[0]+g[3],g[1]+g[2],g[1]+g[3]])(['AaBb','aabb','Aabb','aaBb'][a])
  c.on(chosen,()=>c.next('focus'))
  return {view:[.312,.222,1],hint:'点按方格中的球体核对组合',actions:[{name:'下一组合',run:()=>params({focus:(now.focus+1)%(n*n)})}],update(p,t,s){
   now=p;show(s);const left=combo(p.a),right=combo(p.b)
   grid.forEach((o,i)=>{
    const x=left[i%n],y=right[Math.floor(i/n)],g=[x[0],y[0]].sort().join('')+(n===4?[x[1],y[1]].sort().join(''):'')
    o.material.color.set(n===2?(g==='aa'?'#62b14a':'#f8ad25'):['#2b9a65','#dca930','#9b68c3','#229ca4'][(g.includes('A')?0:2)+(g.includes('B')?0:1)])
    o.position.z=i===p.focus?.41:0
    if(i===p.focus){chosen.position.copy(o.position);chosen.position.z+=r;if(chosen.element)chosen.element.textContent=g}
   })
  }}
 }
 if(inSet(id,'pyramid trophicLoss')){
  const n=id==='pyramid'?4:6
  const levels=times(n,i=>{let g=mesh(new T.CylinderGeometry(2.12-i*1.84/n-1.73/n,2.12-i*1.84/n,2.427/n,4),['#439867','#7eba3c','#e3ab34','#e48636','#d95a49','#744aad'][i],0,2.663*i/n,0);g.rotation.y=PI*.25;g.userData.pick=()=>params(id==='pyramid'?{level:i}:{a:i+1});return g})
  const top=tag('选中营养级',[0,1,.17])
  c.on(top,()=>c.next(id==='pyramid'?'level':'a'))
  return {view:[.498,.312,1],hint:'各层大小示意能量递减，点选查看数值',update(p,t,s){
   show(s);const x=p.level??p.a-1
   levels.forEach((o,i)=>{o.position.z=i===x?.274:0;o.material.emissive.set(i===x?'#615525':'#000000')})
   top.position.set(0,levels[x].position.y,1.72-x*1.18/n)
   if(top.element)top.element.textContent='第 '+(x+1)+' 级 · '+Number(((p.first??1000)*((p.r??p.k)/100)**x).toPrecision(5))+(id==='pyramid'?' kJ':'')
  }}
 }
 return evidence(c)
}


async function evidence(c){
 const {T,id,root,label,params,focus,m}=c,{mesh,rod,line,ball,group,vector}=helpers(c)
 const times=(n,f)=>Array.from({length:n},(_,i)=>f(i)),tags=[]
 const tag=(t,p,parent=root)=>{let o=label(t,p,{parent,color:'#225657'});tags.push(o);return o}
 const show=s=>tags.forEach(o=>o.visible=!!s)
 const box=(w,h,d,col,x,y,z,g=root,ops={})=>mesh(new T.BoxGeometry(w,h,d),col,x,y,z,g,ops)
 const colors=['#31a473','#2c98d3','#f8a62c','#c56273']
 if(id==='web'){
  const species=['草','蝗虫','蛙','蛇','兔','鹰']
  const coords=[[-1.825,-.01,0],[-1.062,.873,.18],[0,.971,-.18],[1.102,.877,.14],[-.259,-.955,.14],[1.832,-.3,-.187]]
  const nodes=coords.map((xyz,i)=>{
   const o=ball(.269,['#50a63e','#dc8b27','#229f77','#8048bc','#d3895a','#3595c3'][i],...xyz)
   o.userData.pick=()=>params({id:i})
   tag(species[i],[0,.343,.153],o)
   return o
  })
  const arcs=[[0,1],[1,2],[2,3],[0,4],[4,5],[3,5],[2,5]].map(([u,v])=>{
    const d=vector(...coords[v]).sub(nodes[u].position),l=d.length()-.612
    const n=new T.ArrowHelper(d.normalize(),nodes[u].position.clone().addScaledVector(d,.29),l,'#24736c',.164,.114);root.add(n)
    return {u,v,n}
  })
  tags.forEach((q,i)=>c.on(q,()=>c.apply({id:i})))
  return {view:[.148,.39,1],hint:'点击生物节点，箭头表示能量流向',update(p,t,s){
   show(s)
   for(const x of arcs)x.n.visible=!p.view||(p.view===1?x.v:x.u)===p.id
   nodes.forEach((o,i)=>{o.scale.setScalar(i===p.id?1.205:.932);o.material.emissive.set(i===p.id?'#325125':'#000000')})
  }}
 }
 if(inSet(id,'carrierSat diffusionFlux')){
  const carrier=id==='carrierSat',g=group()
  for(let i=0;i<11;i++)for(let z of [-.38,0,.38])for(let s of [-1,1]){
   const x=(i-5)*.317
   if(carrier&&abs(x)<.4)continue
   ball(.139,'#6db9d0',x,.345*s,z,g)
   rod(.039,'#dfb16f',[x,.294*s,z],[x,.018*s,z],g)
  }
  instanceParts(T,g)
  if(carrier){
   for(let s of [-1,1]){
    const q=ball(.332,'#8056be',s*.393,0,0);q.scale.y=1.84
    focus(q,'载体蛋白','载体数目有限，因此提高外侧浓度时运输速率逐渐趋于上限。')
   }
  }
  const dots=times(32,i=>ball(.066,'#ef8e13',-1.462+(i%8)*.412,.704+.323*Math.floor(i/8),0))
  const d=new T.ArrowHelper(vector(0,-1,0),vector(0,.92,.718),1.89,'#168371',.184,.139);root.add(d)
  tag('膜外',[-1.924,1,.1]);tag('膜内',[-1.924,-1,.1]);tag(carrier?'载体蛋白':'细胞膜',[carrier?.419:1.501,.058,.519])
  c.on([g,d,tags],()=>c.next('a',carrier?2:1))
  dots.forEach((o,i)=>c.on(o,()=>c.apply({a:carrier?min(20,i+1):(i-9)/1.78})))
  return {view:[.354,.29,1],hint:carrier?'点膜调节外侧浓度':'点膜改变浓度差，箭头表示净运输',update(p,t,s){
   show(s)
   const n=carrier?p.a:Math.round(10+p.a*1.78)
   dots.forEach((o,i)=>{const j=i<n?i:i-n;o.visible=i<(carrier?n+6:20);o.position.set(-1.466+(j%8)*.406,(i<n?1:-1)*(.79+.289*Math.floor(j/8)),.15*sin(j))})
   d.visible=p.a!==0;d.position.y=p.a>0?.928:-.928;d.setDirection(vector(0,-Math.sign(p.a||1),0))
  }}
 }
 if(inSet(id,'alleles heterozygote carbon predatorCycle')){
  const gen=id==='alleles'||id==='heterozygote',pred=id==='predatorCycle'
  const text=gen?['AA','Aa','aa']:pred?['野兔指数','狐狸指数']:['光合吸收','总释放']
  const cylinders=text.map((t,i)=>{const x=(i-(text.length-1)/2)*1.137;const o=mesh(new T.CylinderGeometry(.354,.373,1,40),colors[i],x,0,0);tag(t,[x,1.962,.37]);return o})
  box(3.958,.113,1.64,'#9fc3c9',0,-.08,0)
  cylinders.forEach((o,i)=>c.on([o,tags[i]],()=>{
   if(id==='heterozygote')return c.apply({a:[90,50,10][i]},'在这个模型中，A 的频率为 50% 时杂合子比例最高。')
   const k=gen?text[i]:pred?['hare','fox'][i]:['in','resp'][i]
   return c.next(k,gen?1:5,id==='carbon'&&i===1?'本次调节动植物呼吸释放量。':'')
  }))
  return {view:[.31,.425,1],center:[0,1.047,0],fit:1.127,hint:id==='heterozygote'?'点柱体对比不同的 A 频率':gen?'点柱体增加相应基因型个体数':pred?'点柱体改变野兔或狐狸初始指数':'点柱体改变光合吸收或呼吸释放',update(p,t,s){
   show(s)
   let vals
   if(id==='heterozygote'){let f=p.a/100;vals=[f*f*p.k,2*f*(1-f)*p.k,(1-f)**2*p.k]}
   else if(gen)vals=[p.AA,p.Aa,p.aa]
   else if(pred)vals=m.read?m.read(p,t).slice(0,2).map(r=>Number(r[1])):[p.hare,p.fox]
   else vals=[p.in,p.resp+p.soil+p.fuel]
   const norm=gen?max(...vals,1):pred?185:100
   cylinders.forEach((o,i)=>{
    const h=max(.023,vals[i]*1.817/norm)
    o.scale.y=h;o.position.y=h*.5;tags[i].position.y=h+.143
    if(tags[i].element)tags[i].element.textContent=text[i]+' '+Number(vals[i].toFixed(2))
   })
  }}
 }
 const specs={
  deer:['经过时间','估计数量',24,p=>p.time,(p,x)=>p.K/(1+(p.K/p.start-1)*exp(-.36*x))],
  feedbackLoop:['纠偏轮次','剩余偏差',10,p=>p.a,(p,x)=>10*(1-p.k/100)**x],
  growthRate:['种群数量','增长速率',1000,p=>p.a,(p,x)=>.2*x*(1-x/p.k)],
  speciesCurve:['取样面积','累积种数',100,p=>p.a,(p,x)=>80*x/(x+p.k)],
  enzymeLoad:['底物浓度','初速',20,p=>p.a,(p,x)=>12*x/(p.k+x)]
 }
 const spec=specs[id]
 if(!spec)return null
 const [key,out,hi,input,fn]=spec,n=id==='feedbackLoop'?11:25
 const bars=times(n,i=>box(3.582/n,1,.346,'#36aa91',(i/(n-1)-.5)*4,0,-.21))
 const u=times(n,i=>ball(.046,'#3366c2',(i/(n-1)-.5)*4,0,.152)),l=times(n-1,i=>rod(.016,'#3179b9',[0,0,.142],[0,1,.142]))
 const a=ball(.092,'#ff9627',0,0,.207)
 const note=tag(out,[0,.223,.06],a)
 tag('0',[-2.025,-.112,.25]);tag(key+' '+hi,[2,-.112,.22])
 box(4.26,.03,.981,'#5c89aa',0,-.013,0)
 const inputKey=id==='deer'?'time':'a'
 bars.forEach((o,i)=>c.on([o,u[i]],()=>c.apply({[inputKey]:hi*i/(n-1)})))
 c.on(l,(p,q)=>q?c.apply({[inputKey]:hi*(q.x/4+.5)}):false)
 c.on([note,a],()=>c.next(inputKey,hi/(n-1)))
 return {view:[.253,.279,1],hint:'点柱体或曲线，切换'+key,update(p,t,s){
  show(s)
  const val=bars.map((x,i)=>fn(p,hi*i/(n-1))),peak=max(...val.map(abs),.001),h=1.863/peak
  bars.forEach((o,i)=>{
   o.scale.y=max(.01,abs(val[i]*h));o.position.y=val[i]*h*.5
   o.material.color.set(val[i]<0?'#ec796a':'#36aa91')
   u[i].position.y=val[i]*h
   if(i)line(l[i-1],u[i-1].position.toArray(),u[i].position.toArray())
  })
  const x=input(p),y=fn(p,x)
  a.position.set(4*(x/hi-.5),y*h,.164)
  if(note.element)note.element.textContent=out+' '+Number(y.toFixed(2))
 }}
}


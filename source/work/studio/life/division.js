import {casework} from './cabinet.js'
// Schematic, fixed-camera chromosome counting. Model state, timing and the
// observation log are still controlled by the original lesson. All geometry
// below is reused between stages.
export async function division(c){
 const b=await casework(c,'v4_cytology')
 const {T,root,id,m,label,params,on,next}=c,PI=Math.PI
 const meiotic=id==='meiosis'
 const list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
 const v=(x,y,z=0)=>new T.Vector3(x,y,z)
 const add=(parent,obj)=>{parent.add(obj);return obj}
 const surface=(parent,shape,col,options={})=>add(parent,new T.Mesh(shape,new T.MeshStandardMaterial({color:col,roughness:.34,metalness:.023,...options})))
 const ball=new T.SphereGeometry(1,18,13)
 const sphere=(g,r,color,options)=>{const o=surface(g,ball,color,options);o.scale.setScalar(r);return o}
 function skin(g,outer){
  const geo=new T.SphereGeometry(1,88,52),pos=geo.attributes.position
  for(let i=0;i<pos.count;i++){
    const x=pos.getX(i),y=pos.getY(i),z=pos.getZ(i)
    const delta=1+.011*Math.cos(x*13+y*2.3)*Math.sin(y*11+z*8)+.008*Math.sin(17*y-3.61*x)
    pos.setXYZ(i,x*delta,y*delta,z*delta)
  }
  geo.computeVertexNormals()
  // The illuminated edge is two-sided. A clear centre keeps the counting
  // objects visible from the fixed teaching perspective.
  const material=new T.ShaderMaterial({
   transparent:true,depthWrite:false,side:outer?T.FrontSide:T.BackSide,
   vertexShader:`varying vec3 n;varying vec3 pos;
    void main(){pos=position;n=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
   fragmentShader:`varying vec3 n;varying vec3 pos;
    float hash(vec3 p){p=fract(p*vec3(.1052,.1098,.1013));p+=dot(p,p.yzx+17.78);return fract((p.x+p.y)*p.z);}
    void main(){vec3 normal=normalize(n);float f=1.-abs(normal.z);
     float edge=pow(f,2.2);float f2=pow(f,5.);
     float l=pow(max(0., dot(normal,normalize(vec3(-.34,.56,.76)))),28.);
     float grain=hash(floor(pos*vec3(149.,127.,22.)));
     vec3 col=mix(vec3(.38,.848,.792),vec3(.024,.284,.261),.36*edge+.43*f2+f*.21);
     col+=l*.76+grain*.064;
     gl_FragColor=vec4(col,${outer?'.062+.874*edge+.22*l+grain*.088':'.39+.56*edge+grain*.143'});
     #include <colorspace_fragment>
    }`
  })
  const o=add(g,new T.Mesh(geo,material));o.renderOrder=outer?5:-4
  return o
 }
 const shifted=new Map()
 function local(name,xyz,parent,scale=1){
   const item=b.piece(name,0,0,0,scale,0,parent)
   if(!shifted.has(name))shifted.set(name,item.geometry.clone().translate(...xyz))
   item.geometry=shifted.get(name);item.material.roughness=.303
   return item
 }
 const cells=list(4,i=>{
  const g=add(root,new T.Group())
  // A translucent cutaway reveals the structures behind it. Reserve it
  // for an empty patch; never steal a chromosome or centromere tap.
  skin(g,true).userData.pickLayer=1;skin(g,false).userData.ignorePointer=true
  const base=b.piece('p1_wax',-1.54,0,0,1,0,g),rim=b.piece('p2_resin',1.732,0,.144,1,0,g)
  base.userData.pickLayer=2
  c.identify(rim,'细胞膜','把细胞与周围环境隔开。这里采用剖面观察同一细胞内各组结构。')
  const granules=new T.InstancedMesh(new T.SphereGeometry(1,7,5),new T.MeshStandardMaterial({color:0x49ada6,roughness:.43}),167)
  let seed=334+i
  const random=()=>{seed=(seed*16807)%2147483647;return seed/2147483647}
  for(let j=0;j<granules.count;j++){
    const u=random()*2*PI,d=.694+random()*.252,r=.005+random()**2*.016
    const mat=new T.Matrix4().makeScale(r,r*1.3,r)
    mat.setPosition(d*Math.cos(u),d*Math.sin(u),-.245+random()*.39)
    granules.setMatrixAt(j,mat)
    granules.setColorAt(j,new T.Color(j%3===0?'#8ad1a3':j%3===1?'#359393':'#99d1d8'))
  }
  g.add(granules)
  const nucleus=sphere(g,.677,'#ad90e3',{transparent:true,opacity:.295,depthWrite:false})
  nucleus.userData.pickLayer=2
  c.identify(nucleus,'细胞核','核膜包围核内的遗传物质。注意观察分裂过程中核膜的消失与重建。')
  for(let j=0;j<6;j++){
     const a=.523+1.043*j+i*.244
     const mitochondrion=local('p8_resin',[-1.064,3.312,0],g,.632)
     mitochondrion.position.set(.762*Math.cos(a),.815*Math.sin(a),-.081)
     mitochondrion.rotation.z=a+PI*.426
     c.identify(mitochondrion,'线粒体','有氧呼吸的主要场所。图中分散在细胞质内的橙色小体表示线粒体。')
  }
  const halo=b.piece('p3_pearl',0,-1.821,.225,1,0,nucleus)
  halo.userData.pickLayer=1
  return {g,nucleus}
 })
 const filaments=list(6,k=>new T.TubeGeometry(new T.CatmullRomCurve3(list(41,j=>{
   const t=(j-20)/20
   const phase=k*3.92+t*6
   return v(.574*t+.074*Math.sin(phase*1.932),.067*Math.cos(phase)+.043*Math.sin(phase*2.735),.012+.069*Math.sin(phase*2))
 })),89,.0172,8,false))
 const units=list(12,j=>{
  const g=add(root,new T.Group())
  const arms=list(2,i=>{
   const o=b.piece('p0_pearl',0,0,0,1,0,g)
   o.material.roughness=.304
   o.rotation.z=i?.57:-.57;return o
  })
  const strand=surface(g,filaments[j%6],'#336bab')
  const joint=sphere(g,.061,'#ffbe37',{emissive:'#ca6b0d',emissiveIntensity:.15})
  joint.position.z=.04
  return {g,arms,joint,strand}
 })
 const poles=list(4,()=>{const a=add(root,new T.Group())
  const pair=local('p7_gold',[0,3.312,0],a,.981)
  pair.rotation.z=-.141
  return a
 })
 const fibres=list(24,()=>{
   const line=new T.TubeGeometry(new T.LineCurve3(v(0,0,0),v(1,0,0)),60,.009,5,false)
   const l=add(root,new T.Mesh(line,new T.MeshStandardMaterial({color:'#158776',roughness:.364})))
   l.frustumCulled=false;l.renderOrder=-1
   return l
 })
 let nf=0
 const connect=(pole,end,sign)=>{
  const l=fibres[nf++];l.visible=true
  const a=l.geometry.attributes.position
  for(let j=0;j<=60;j++){
    const t=j/60,bend=.137*sign*Math.sin(t*PI),x=pole.x+(end.x-pole.x)*t,y=pole.y+(end.y-pole.y)*t+bend,z=pole.z+(end.z-pole.z)*t-.017
    const dx=end.x-pole.x,dy=end.y-pole.y+.137*sign*PI*Math.cos(t*PI),r=.0075/Math.hypot(dx,dy)
    for(let i=0;i<=5;i++){
     const h=Math.cos(i*PI*.4)*r
     a.setXYZ(j*6+i,x-dy*h,y+dx*h,z+.0075*Math.sin(i*PI*.4))
    }
  }
  a.needsUpdate=true;l.geometry.computeVertexNormals();l.geometry.computeBoundingBox();l.geometry.computeBoundingSphere()
 }
 const at=(name,color)=>label(name,[0,0,0],{color})
 const armTag=at('染色体','#3449a3'),centerTag=at('着丝粒','#a56808'),memTag=at('细胞膜','#146c6e')
 const spindle=at('纺锤体的一极','#956133'),nucTag=at('细胞核','#7855a3')
 let annotations=true
 function track(pin,cond,point,dx=0,dy=0){
   pin.visible=annotations&&cond
   pin.position.copy(point);pin.position.x+=dx;pin.position.y+=dy
 }
 const equator=add(root,new T.Line(new T.BufferGeometry().setFromPoints([v(0,1.13,-.22),v(0,-1.13,-.22)]),new T.LineDashedMaterial({color:'#518e98',dashSize:.043,gapSize:.041})))
 equator.computeLineDistances()
 let now
 function update(p,t,show){
   now=p;const phase=p.phase
   const n=meiotic?[1,1,2,2,4][phase]:phase===4?2:1
   const name=m.params[0].options[phase][1]
   const sync=()=>{
    const second=c.area.closest('.vWorld')?.querySelector('[data-ui="extra-1"]')
    if(!second||second.textContent==='当前 · '+name)return
    second.textContent='当前 · '+name;second.dataset.phase='true'
    second.disabled=true;second.setAttribute('aria-live','polite')
    second.setAttribute('aria-label','当前阶段'+name)
   }
   if(c.area.isConnected)queueMicrotask(sync)
   const count=meiotic?[4,4,2,4,2][phase]:p.n*(phase===3?4:2)
   const hasSpindle=meiotic?(phase===1||phase===3):show&&phase>0&&phase<4
   const split=phase===3||meiotic&&phase===1
   const relaxed=!meiotic&&phase===0
   equator.visible=!meiotic&&phase===2&&show
   cells.forEach(({g,nucleus},i)=>{
    g.visible=i<n;g.scale.set(n===1?1.97:.958,n===4?.661:1.235,.644)
    g.position.set(n>1?(i%2?1.069:-1.069):0,n===4?(i<2?.72:-.72):0,0)
    nucleus.visible=relaxed||phase===4
    nucleus.scale.set(relaxed?.511:.734,n===4?.725:.827,.926)
   })
   poles.forEach((a,i)=>{
    const j=i>>1
    a.visible=hasSpindle&&j<n
    a.position.copy(cells[j].g.position);a.position.x+=(i%2?1:-1)*(n===1?1.579:.792)
    a.position.z=.123
   })
   nf=0
   units.forEach(({g,arms,joint,strand},i)=>{
    const cell=Math.floor(i/count),k=i%count
    g.visible=i<n*count;if(!g.visible)return
    const body=cells[cell].g.position
    g.position.copy(body);g.position.z=.113
    const copies=split?count/2:count
    let idx=k%2,size=1
    if(meiotic){
     const side=phase<2||phase===3?k%2:cell%2
     const pair=phase<2||phase===3?k>>1:k
     const set=phase<2?side:phase===4?Math.floor(cell/2):cell
     idx=!show?2:set^(pair&&p.way?1:0)
     size=pair?.733:1
     g.position.x+=(side?1:-1)*[.291,.873,0,.407,0][phase]
     g.position.y+=(pair?-.303:.276)*(n===4?.7:1)
     if(n===4)size*=.734
    }else{
     if(phase===1)g.position.x+=(k%2?1:-1)*.54
     else if(split)g.position.x+=(k<copies?-1:1)*.881
     else if(phase===4)g.position.x+=(k%2?1:-1)*.203
     g.position.y+=(k%copies-(copies-1)*.5)*Math.min(.475,(phase===4?1.69:1.965)/copies)
     size=(copies>4?.691:.942)*(phase===4?.868:1)
    }
    g.scale.setScalar(size)
    const hue=['#2062cb','#e43b51','#8557c6'][idx]
    arms[0].rotation.z=phase===3?(g.position.x>body.x?.616:-.616):-.57
    arms[0].visible=joint.visible=!relaxed;arms[1].visible=!relaxed&&phase<3
    strand.visible=relaxed;strand.material.color.set(hue)
    arms.forEach(o=>o.material.color.set(hue))
    if(hasSpindle){
     for(const side of [0,1]){
      if(split&&side!==+(g.position.x>body.x))continue
      connect(poles[2*cell+side].position,g.position,Math.max(-1,Math.min(1,1.75*(g.position.y-body.y))))
     }
    }
   })
   for(let i=nf;i<fibres.length;i++)fibres[i].visible=false
   const a=cells[0].g,cap=cells[n-1].g
   track(armTag,!relaxed,units[0].g.position,-.066,phase===4?-.057:-.105)
   track(centerTag,!relaxed&&phase<4,units[count-1].g.position)
   track(memTag,true,cap.position,cap.scale.x*.696,cap.scale.y*.686)
   track(spindle,hasSpindle,poles[0].position)
   track(nucTag,(relaxed||phase===4),a.position,-.539*a.scale.x,.226*a.scale.y)
 }
 on(cells.map(o=>o.g),()=>next('phase'))
 c.identify(armTag,'染色体',()=>now.phase<3?'着丝粒把姐妹染色单体连接在一起。先数着丝粒，再判断染色体数。':'姐妹染色单体分开后，各自成为一条染色体。')
 c.identify(centerTag,'着丝粒','黄点表示着丝粒所在的位置。染色体计数以着丝粒为依据。')
 c.identify(memTag,'细胞膜','沿细胞周围的青绿色轮廓，判断有几个细胞。')
 c.identify(nucTag,'细胞核','以紫色包膜为界，观察细胞核内的遗传物质。')
 c.identify(spindle,'纺锤体的一极','纺锤体与染色体在分裂过程中的移动有关。')
 for(const {joint,arms,strand} of units){
  c.identify(joint,'着丝粒','姐妹染色单体在着丝粒处相连。用着丝粒数判断染色体数。')
  c.identify(strand,'染色质','细胞分裂间期，遗传物质以较松散的染色质形式存在。')
  c.identify(arms,'染色体',()=>now.phase<3?'不同颜色方便追踪染色体。一个着丝粒连接的两条姐妹染色单体属于同一条染色体。':'着丝粒分裂后，两条姐妹染色单体分开，分别成为一条染色体。')
 }
 c.identify(poles,'纺锤体的两极','细胞分裂时，染色体在纺锤体作用下向两极移动。')
 c.identify(fibres,'纺锤丝','纺锤丝与染色体的定向排列和分离有关。')
 c.identify(equator,'赤道板','这是用来描述染色体排列位置的假想平面。')

 return {view:[.021,.086,1],fit:1.031,extent:[[-2.146,-1.542,.04],[2.146,1.715,.081]],center:[0,.059,0],hint:'点结构查看 · 点细胞空处切换阶段',actions:[{name:'上一阶段',run:()=>params({phase:(now.phase+4)%5})},{name:'当前阶段',run:()=>params({phase:(now.phase+1)%5})},{name:'下一阶段',run:()=>params({phase:(now.phase+1)%5})},{name:'标注开关',run:()=>{annotations=!annotations;params({})}}],update}
}

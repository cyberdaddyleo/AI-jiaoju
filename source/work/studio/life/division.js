import {casework} from './cabinet.js'
// Schematic, fixed-camera chromosome counting. Model state, timing and the
// observation log are still controlled by the original lesson. All geometry
// below is reused between stages.
export async function division(c){
 const b=await casework(c,'histology')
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
 const cells=list(4,i=>{
  const g=add(root,new T.Group())
  // A translucent cutaway reveals the structures behind it. Reserve it
  // for an empty patch; never steal a chromosome or centromere tap.
  skin(g,true).userData.pickLayer=1;skin(g,false).userData.ignorePointer=true
  const equator=surface(g,new T.TorusGeometry(.956,.011,7,116),'#52bbb2',{transparent:true,opacity:.64,depthWrite:false})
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
     const mitochondrion=b.piece('fold',.766*Math.cos(a),.812*Math.sin(a),-.225,.344,0,g)
     mitochondrion.rotation.z=a+PI*.426
     c.identify(mitochondrion,'线粒体','有氧呼吸的主要场所。图中分散在细胞质内的橙色小体表示线粒体。')
  }
  return {g,nucleus}
 })
 const tube=(pts,r)=>new T.TubeGeometry(new T.CatmullRomCurve3(pts),18,r,9,false)
 const rod=tube([v(0,-.183),v(-.016,-.074),v(.002,0),v(-.009,.111),v(.005,.183)],.044)
 const thread=tube(list(15,j=>v((j-7)*.069,Math.sin(1.25*j)*.029,.039*Math.cos(j))),.022)
 const units=list(12,()=>{
  const g=add(root,new T.Group())
  const arms=list(2,i=>{
   const o=surface(g,rod,'#3854d9')
   for(const s of [-1,1]){
    const cap=add(o,new T.Mesh(ball,o.material))
    cap.position.set(s<0?0:.005,s*.183,0);cap.scale.setScalar(.043)
   }
   o.rotation.z=i?.57:-.57;return o
  })
  const strand=surface(g,thread,'#336bab')
  const joint=sphere(g,.061,'#ffbe37',{emissive:'#ca6b0d',emissiveIntensity:.15})
  joint.position.z=.04
  return {g,arms,joint,strand}
 })
 const poles=list(4,()=>{const a=add(root,new T.Group())
  const pair=b.piece('spindle',0,0,0,.474,0,a)
  pair.rotation.x=.741
  const star=[]
  for(let k=0;k<12;k++){
    const angle=k*PI/6+.083
    star.push(0,0,-.023,.197*Math.cos(angle),.197*Math.sin(angle),-.054)
  }
  const glow=new T.BufferGeometry()
  glow.setAttribute('position',new T.Float32BufferAttribute(star,3))
  a.add(new T.LineSegments(glow,new T.LineBasicMaterial({color:0x96713a,transparent:true,opacity:.518})))
  return a
 })
 const fibres=list(24,()=>{
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.BufferAttribute(new Float32Array(61*3),3))
   const l=add(root,new T.Line(geo,new T.LineBasicMaterial({color:'#308e8b',transparent:true,opacity:.72})))
   l.frustumCulled=false;l.renderOrder=-1
   return l
 })
 let nf=0
 const connect=(pole,end,sign)=>{
  const l=fibres[nf++];l.visible=true
  const a=l.geometry.attributes.position
  for(let j=0;j<a.count;j++){
    const t=j/(a.count-1),bend=.18*sign*Math.sin(t*PI)
    a.setXYZ(j,pole.x+(end.x-pole.x)*t,pole.y+(end.y-pole.y)*t+bend,pole.z+(end.z-pole.z)*t-.01)
  }
  a.needsUpdate=true;l.geometry.computeBoundingBox();l.geometry.computeBoundingSphere()
 }
 const title=label('',[0,1.576,.12],{color:'#17635f'})
 const equator=add(root,new T.Line(new T.BufferGeometry().setFromPoints([v(0,1.13,-.22),v(0,-1.13,-.22)]),new T.LineDashedMaterial({color:'#518e98',dashSize:.043,gapSize:.041})))
 equator.computeLineDistances()
 let now
 function update(p,t,show){
   now=p;const phase=p.phase
   const n=meiotic?[1,1,2,2,4][phase]:phase===4?2:1
   const name=m.params[0].options[phase][1]
   if(title.element.textContent!==name)title.element.textContent=name
   title.visible=true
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
    arms[0].visible=joint.visible=!relaxed;arms[1].visible=!relaxed&&phase<3
    strand.visible=relaxed;strand.material.color.set(hue)
    arms.forEach(o=>o.material.color.set(hue))
    if(hasSpindle){
     for(const side of [0,1]){
      if(split&&side!==+(g.position.x>body.x))continue
      connect(poles[2*cell+side].position,g.position,k%2?1:-1)
     }
    }
   })
   for(let i=nf;i<fibres.length;i++)fibres[i].visible=false
 }
 on([cells.map(o=>o.g),title],()=>next('phase'))
 for(const {joint,arms,strand} of units){
  c.identify(joint,'着丝粒','姐妹染色单体在着丝粒处相连。用着丝粒数判断染色体数。')
  c.identify(strand,'染色质','细胞分裂间期，遗传物质以较松散的染色质形式存在。')
  c.identify(arms,'染色体',()=>now.phase<3?'不同颜色方便追踪染色体。一个着丝粒连接的两条姐妹染色单体属于同一条染色体。':'着丝粒分裂后，两条姐妹染色单体分开，分别成为一条染色体。')
 }
 c.identify(poles,'纺锤体的两极','细胞分裂时，染色体在纺锤体作用下向两极移动。')
 c.identify(fibres,'纺锤丝','纺锤丝与染色体的定向排列和分离有关。')
 c.identify(equator,'赤道板','这是用来描述染色体排列位置的假想平面。')

 return {view:[.021,.086,1],fit:1.031,extent:[[-2.146,-1.542,.04],[2.146,1.715,.081]],center:[0,.059,0],hint:'点结构查看 · 点细胞空处切换阶段',actions:[{name:'上一阶段',run:()=>params({phase:(now.phase+4)%5})},{name:'下一阶段',run:()=>params({phase:(now.phase+1)%5})}],update}
}

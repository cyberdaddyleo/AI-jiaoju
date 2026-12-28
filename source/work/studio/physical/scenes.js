import {tracer} from './traces.js'
import {audition} from '../edition/acoustics.js'
import {controlReading} from './readouts.js'
import {workshop,lettering} from './assembly.js'
import {atom} from './atom.js'
import {globeSurface} from '../src/globe.js'
import {vessel,rolledLip,supportFace,tear,optics as opticalGlass,flask,fillBottle} from './glass.js'
// Subject-specific teaching models. All dimensions and coordinates are schematic.
const PI=Math.PI,rad=PI/180,{sin,cos,sqrt,abs,max,min}=Math;
const bound=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const symbols='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split(' ');
const B=0x236ddd,O=0xf57d2e,A=0x009c9e,R=0xe44e42,D=0x224064,L=0x9fb8cd,Y=0xffc34a,W=0xeaf5ff,C=0x4cc8ed,V=0x8654cf,G=0x24a974,M=0x637e9e;
const ink='#18395f',blue='#1555bc',orange='#bf4a0a',mint='#026f74';
function write(o,s){if(o.element&&o.element.textContent!==s)o.element.textContent=s}
function guide(o,x,y,z,s,show=true){o.position.set(x,y,z);o.visible=show;write(o,s)}
export async function create(env){
 const {T,subject,id,m,p,base,load,label,root,refresh,params,focus}=env;
 if(!['phy','chem'].includes(subject)||m.unit||m.reason)return null;
 const mark=(txt,pos,color=ink,parent=root)=>label(txt,pos,{color,parent});
 if(subject==='phy'&&id==='lever'){
   const rig=await load('balance.glb');root.add(rig);
   const part=name=>rig.getObjectByName(name);
   const beam=part('Beam'),stand=part('Fulcrum'),cm=.078;
   focus(beam,'刻度杠杆','水平时，力臂是从支点到竖直重力作用线的距离。');
   focus(stand,'支点','均匀杠杆在重心处固定，忽略支点摩擦和杠杆自重的力矩。');
   function setArm(point){
     const x=beam.worldToLocal(point.clone()).x
     if(Math.abs(x)<.32)return false
     params({[x<0?'a':'b']:Math.max(10,Math.min(50,Math.round(Math.abs(x)/cm)))})
   }
   beam.userData.pick=(_,h)=>setArm(h.point)
   beam.userData.drag=(ray,h)=>{
     if(Math.abs(h.point.x)<.32)return
     const plane=new T.Plane(new T.Vector3(0,0,1),-h.point.z),v=new T.Vector3()
     return r=>{if(r.intersectPlane(plane,v))setArm(v)}
   }
   beam.userData.cursor='ew-resize'
   beam.userData.tip='点刻度定位，也可以沿尺拖动'
   const entries=[['Left',-1,'l','a',blue],['Right',1,'r','b',orange]].map(([name,sign,key,dist,color])=>{
     const hook=part(name+'Hook'),first=part(name+'Weight');
     const weights=hook.children.filter(o=>o.name.startsWith(name+'Weight'));
     while(weights.length<5){const w=first.clone();w.position.y-=.344*weights.length;hook.add(w);weights.push(w)}
     const who=sign===-1?'左':'右';
     focus(hook,who+'侧钩码','每个钩码重 1 N。可调整数量或位置，观察两侧力矩的关系。');
     const limits=m.params.find(v=>v.key===dist);
     hook.userData.drag=(ray,hit)=>{
       // Keep the grab offset on the original depth plane, even as the beam tips.
       const plane=new T.Plane(new T.Vector3(0,0,1),-hit.point.z),point=new T.Vector3();
       const anchor=hit.point.x,initial=state[dist],pitch=sign*cm*cos(beam.rotation.z);
       return moved=>{
         if(!moved.intersectPlane(plane,point))return;
         const value=bound(Math.round(initial+(point.x-anchor)/pitch),limits.min,limits.max);
         if(value!==state[dist])params({[dist]:value});
       };
     };
     const tag=mark(who+'侧力臂',[sign*1.45,.6,0],color);
     Object.assign(hook.userData,{adjust:[key,dist],cursor:'ew-resize',tip:'点击增减钩码，左右拖动改变力臂'})
     Object.assign(tag.userData,{adjust:[dist,key],lessonNote:[who+'侧力臂','拖动钩码，或在这里直接修改长度。'],tip:'点击修改力臂'})
     const arm=new T.Group();beam.add(arm);
     const mat=new T.MeshBasicMaterial({color}),geo=new T.BoxGeometry();
     const seg=()=>{let o=new T.Mesh(geo,mat);arm.add(o);return o};
     let line=seg(),start=seg(),end=seg();[start,end].forEach(o=>o.scale.set(.02,.139,.02));arm.position.set(0,.437,.12);
     return {hook,sign,key,dist,tag,weights,arm,line,start,end};
   });
   let state=p;
   function balance(){
     const target=state.l*state.a,all=[];
     for(let r=1;r<=5;r++){let b=target/r;if(Number.isInteger(b)&&b>=10&&b<=50)all.push({r,b})}
     all.sort((a,b)=>abs(a.r-state.r)-abs(b.r-state.r));
     params(all[0]||{r:state.l,b:state.a});
   }
   return {view:[0,.137,1],fit:.962,hint:'点刻度定位 · 拖钩码调力臂 · 点钩码调重力',actions:[{name:'调平右侧',run:balance}],
     update(q,t,show){
       state=q;const angle=4.2*rad*Math.sign(q.l*q.a-q.r*q.b);beam.rotation.z=angle;
       for(const {hook,sign,key,dist,tag,weights,arm,line,start,end} of entries){
         const x=sign*cm*q[dist];hook.position.set(x*cos(angle),x*sin(angle),0);
         weights.forEach((w,i)=>w.visible=i<q[key]);arm.visible=show;line.position.x=x/2;line.scale.set(abs(x),.019,.017);end.position.x=x;
         guide(tag,sign*max(.72,abs(x)/2),.765+x*sin(angle)/2,.11,q[dist]+' cm',show);
       }
     }};
 }
 if(subject==='chem'&&['electron','nuclide','ion'].includes(id))return atom(env,mark,guide)
 const pieces=await workshop(env)
 return exhibit({...env,pieces,planet:id==='gravity'?await load('earth.glb'):null},mark)

}

// A small retained geometry pool lets parameters change as the original simulation runs.
function exhibit(env,mark){
 const {T,subject,id,m,p,root,focus,params}=env,physics=subject==='phy';
 const vec=a=>new T.Vector3(...a),up=vec([0,1,0]),mixed=(a,b,k)=>new T.Color(a).lerp(new T.Color(b),bound(k)).getHex();
 let pool=[],geos={},li=[],used=0,nl=0,t=0,show=true,q=p,values=[],time=0;
 const group=new T.Group();root.add(group);
 const inked=lettering(T,group),print=inked.text,chart=tracer(T,group)
 function monitor(x,y,z,scale,height=0,motion=null,click=null,retained=false){
   if(!show&&!retained)return
   const k=used
   fab('observationPanel',x,y,z,scale)
   if(height>0)for(const d of [-1,1])fab('monitorLeg',x+1.749*scale*d,y-height+.15*scale,z,.96*scale,height,scale)
   zone(k,motion,click)
   chart.locate(x,y,z,scale,id,q,t,m,show)
 }
 const dragAnchors=id==='lens'?[]:null
 const sockets={}
 let terrain=null
 if(env.planet){
   const globe=env.planet,world=globe.getObjectByName('World')
   terrain=world.material.map
   world.material.dispose();world.material=globeSurface(T,terrain,vec([-.44,.36,.818]).normalize(),id)
   globe.rotation.y=-1.699
   globe.scale.setScalar((6400/5200)/1.55)
   group.add(globe)
 }
 // A gesture always uses the original model frame. A redraw can move, reuse or
 // resize the picked mesh, so no geometry or live parameter references are held.
 const descriptors=new Map(m.params.map(d=>[d.key,d]));
 function commit(vals){
   if(!vals)return;
   const patch={};
   for(const [k,n] of Object.entries(vals)){
      if(!Number.isFinite(n))continue;
      const d=descriptors.get(k);
      let value=n;
      if(d?.options){
         if(!d.options.some(([v])=>v===n))continue;
      }else if(Number.isFinite(d?.min)){
         const step=d.step||1;
         value=+bound(d.min+Math.round((n-d.min)/step)*step,d.min,d.max).toFixed(6)
      }
      if(value!==q[k])patch[k]=value;
   }
   if(Object.keys(patch).length)params(patch)
 }
 function bind(obj,motion,click){
   const data=obj.userData;
   if(click)data.pick=()=>commit(click(q));
   if(motion){
     data.cursor=motion.cursor||'move';if(motion.key)data.adjust=motion.key;
     data.drag=(ray,hit)=>{
       group.updateWorldMatrix(true,false);
       const basis=group.matrixWorld.clone().invert();
       const anchor=hit.point.clone().applyMatrix4(basis),initial={...q};
       const normal=vec(motion.xz?[0,1,0]:[0,0,1]),local=ray.clone().applyMatrix4(basis);
       if(abs(normal.dot(local.direction))<.21)normal.copy(local.direction);
       const plane=new T.Plane().setFromNormalAndCoplanarPoint(normal,anchor),at=new T.Vector3();
       return moved=>{
         if(!local.copy(moved).applyMatrix4(basis).intersectPlane(plane,at))return;
         commit(motion(initial,at.x-anchor.x,at.y-anchor.y,anchor,at))
       }
     }
   }
   return obj
 }
 function zone(from,motion,click){for(let i=from;i<used;i++)bind(pool[i],motion,click)}
 const shift=(key,pitch,vertical=false)=>Object.assign((s,dx,dy)=>({[key]:s[key]+(vertical?dy:dx)/pitch}),{key,cursor:vertical?'ns-resize':'ew-resize'});
 const horiz=(key,pitch)=>shift(key,pitch),vert=(key,pitch)=>shift(key,pitch,true);
 const cycle=(key,count,min=0)=>state=>({[key]:min+(state[key]-min+1)%count});
 const toggle=key=>state=>({[key]:state[key]===0?1:0});
 function clearControls(o){o.userData.observe=o.userData.drag=o.userData.pick=o.userData.cursor=o.userData.adjust=undefined}
 function onTop(start){
   for(let j=start;j<used;j++){const mesh=pool[j];mesh.material.depthTest=false;mesh.renderOrder=15}
 }
 function boxGeo(){
   const geo=new T.BoxGeometry(1,1,1,5,5,5),a=geo.attributes.position,n=geo.attributes.normal;
   for(let i=0;i<a.count;i++){
     let v=new T.Vector3().fromBufferAttribute(a,i); for(const j of ['x','y','z'])if(abs(v[j])>.29&&abs(v[j])<.49)v[j]=Math.sign(v[j])*.422; const k=v.clone().clampScalar(-.422,.422);
     v.sub(k);
     v.normalize();n.setXYZ(i,v.x,v.y,v.z);v.multiplyScalar(.078).add(k);a.setXYZ(i,v.x,v.y,v.z)
   }
   return geo
 }
 function geo(s){if(env.pieces[s])return env.pieces[s];if(!geos[s])geos[s]=({
   flask:()=>flask(T),tear:()=>tear(T),vessel:()=>vessel(T),water:()=>new T.CylinderGeometry(1,1,1,72),tank:()=>new T.BoxGeometry(),lip:()=>rolledLip(T),panel:()=>supportFace(T),
   round:boxGeo,box:()=>new T.BoxGeometry(),ball:()=>new T.SphereGeometry(1,32,20),dot:()=>new T.SphereGeometry(1,12,9),cyl:()=>new T.CylinderGeometry(1,1,1,60),shaft:()=>new T.CylinderGeometry(1,1,1,10),cone:()=>new T.ConeGeometry(1,1,24),ring:()=>new T.TorusGeometry(1,.021,10,96),tire:()=>new T.TorusGeometry(1,.086,10,64),tri:()=>new T.CylinderGeometry(1,1,1,3),shard:()=>new T.OctahedronGeometry(1)})[s]();return geos[s]}
 function part(s,col,xyz,scale,opacity=1,lum=0){
    let o=pool[used++];
    if(!o){
      o=new T.Mesh(geo(s),env.finish(new T.MeshStandardMaterial({roughness:.34,metalness:.076})));
      group.add(o);pool.push(o)
    }else o.geometry=geo(s);
    clearControls(o);o.name=s;
    // An acrylic wall is still draggable in empty space. It must yield to
    // a probe, a specimen or a stirrer visible through it.
    o.userData.pickLayer=opacity<.56?(['tank','water','fluid'].includes(s)?2:1):0;
    const a=o.material;a.colorWrite=true;a.depthTest=true;
    const fabricated=!!env.pieces[s]
    if(a.vertexColors!==fabricated){a.vertexColors=fabricated;a.needsUpdate=true}
    o.receiveShadow=opacity>=1;o.castShadow=opacity>=1&&s!=='dot'&&s!=='shaft';
    const side=s==='vessel'||s==='flask'?T.DoubleSide:T.FrontSide
    const liquid=s==='water'||s==='tank'||s==='fluid'
    if(a.userData.lens||s==='vessel'||s==='flask'||liquid||s==='lightBulb')opticalGlass(a,liquid?2:s==='vessel'||s==='flask'||s==='lightBulb'?1:0)
    if(a.side!==side){a.side=side;a.needsUpdate=true}
    o.renderOrder=s==='vessel'||s==='flask'?3:s==='lip'?4:0
    a.color.set(col);a.emissive.set(col);a.emissiveIntensity=lum;a.opacity=opacity;
    a.roughness=opacity<1?.172:(s==='shaft'||s==='ring'||s==='ball'||s==='tire')?.266:s==='round'?.342:.379
    a.metalness=opacity<1?.01:(col===D||col===M||col===L)?.32:s==='ring'?.22:.053
    if(fabricated){
       const metal=['bearing','terminal','cleat','junction','deck','barRail','liftSleeve','liftCrown','linearScale','countGrip','sampleClamp','footplate'].includes(s)
       a.roughness=metal?.291:.329;a.metalness=metal?.401:.114
    }
    if(a.transparent!==(opacity<1)){a.transparent=opacity<1;a.depthWrite=!a.transparent;a.needsUpdate=true}
    o.visible=opacity>.001&&scale.every(x=>abs(x)>.00001);o.position.set(...xyz);o.scale.set(...scale);o.rotation.set(0,0,0);
    return o;
 }
 const fab=(name,x,y,z,w=1,h=w,d=w,col=0xf5faff)=>{
   if(!env.pieces[name])throw Error('缺少组件 '+name)
   return part(name,col,[x,y,z],[w,h,d])
 }
 const box=(x,y,z,a,b,c,col,k=1,r=true)=>part(r?'round':'box',col,[x,y,z],[a,b,c],k);
 const ball=(x,y,z,r,col,k=1,lum=0)=>part(r<.115?'dot':'ball',col,[x,y,z],[r,r,r],k,lum);
 function cyl(x,y,z,r,h,col,axis='y',k=1,lum=0){
    const o=part(r<.055?'shaft':'cyl',col,[x,y,z],[r,h,r],k,lum);
    if(axis==='x')o.rotation.z=-PI/2;if(axis==='z')o.rotation.x=PI/2;return o
 }
 function ring(x,y,z,r,col,axis='z',wide=false,k=1){
    const o=part(wide?'tire':'ring',col,[x,y,z],[r,r,r],k,.04);
    if(axis==='x')o.rotation.y=PI/2;if(axis==='y')o.rotation.x=PI/2;return o
 }
 function rod(a,b,r,col,k=1,lum=0,tip=false){
   const u=vec(a),v=vec(b),dir=v.clone().sub(u),length=dir.length();
   const o=part(tip?'cone':r<=.065?'shaft':'cyl',col,u.lerp(v,.5).toArray(),[r,length,r],k,lum);
   if(length>.0001)o.quaternion.setFromUnitVectors(up,dir.normalize());return o
 }
 function arrow(a,b,col,r=.037,k=1){
   const u=vec(a),v=vec(b),d=u.distanceTo(v);if(d<.015)return;
   const f=min(.42,r*6/d),e=v.clone().lerp(u,f).toArray();
   rod(a,e,r,col,k);rod(e,b,r*2.65,col,k,0,true)
 }
 // Smooth indexed tubes. Geometry and buffers are reused when animation changes.
 const tubes=[];let nt=0;
 function curve(n,fn,r,col,opacity=1,lit=0){
   n=max(1,Math.round(n))
   const idx=nt++,sides=8;
   let o=tubes[idx];
   if(!o){
     o=new T.Mesh(new T.BufferGeometry(),env.finish(new T.MeshStandardMaterial({roughness:.283,metalness:.107})));
     group.add(o);tubes.push(o)
   }
   o.visible=true;
   clearControls(o);
   const g=o.geometry;
   if(!g.attributes.position||g.attributes.position.count!==(n+1)*sides){
     g.dispose();
     g.setAttribute('position',new T.BufferAttribute(new Float32Array((n+1)*sides*3),3));
     g.setAttribute('normal',new T.BufferAttribute(new Float32Array((n+1)*sides*3),3));
     const idxs=[];
     for(let i=0;i<n;i++)for(let j=0;j<sides;j++){
       let a=i*sides+j,b=i*sides+(j+1)%sides;
       idxs.push(a,b,a+sides,b,b+sides,a+sides);
     }
     g.setIndex(idxs);
   }
   const a=g.attributes.position,b=g.attributes.normal,forward=new T.Vector3(),u=vec([0,0,1]),v=new T.Vector3(),normal=new T.Vector3(),pt=new T.Vector3();
   let prev=vec(fn(0)),cur=prev,next=vec(fn(1/n));
   for(let i=0;i<=n;i++){
     forward.subVectors(next,prev).normalize();
     if(forward.lengthSq()===0)forward.set(1,0,0);
     if(abs(forward.dot(u))>.97)u.set(0,1,0);
     v.crossVectors(forward,u).normalize();u.crossVectors(v,forward).normalize();
     for(let j=0;j<sides;j++){
       const ang=2*PI*j/sides,ii=i*sides+j;
       normal.copy(u).multiplyScalar(cos(ang)).addScaledVector(v,sin(ang));
       pt.copy(cur).addScaledVector(normal,r);
       a.setXYZ(ii,pt.x,pt.y,pt.z);b.setXYZ(ii,normal.x,normal.y,normal.z)
     }
     prev=cur;cur=next;next=(i+2<=n)?vec(fn((i+2)/n)):cur;
   }
   a.needsUpdate=b.needsUpdate=true;g.computeBoundingSphere();g.computeBoundingBox();o.position.set(0,0,0);
   o.material.color.set(col);o.material.emissive.set(col);o.material.emissiveIntensity=lit;o.material.opacity=opacity;
   if(o.material.transparent!==(opacity<1)){o.material.transparent=opacity<1;o.material.depthWrite=opacity===1;o.material.needsUpdate=true}
   return o
 }
 function tag(text,x,y,z,color=ink,always=false){
   let o=li[nl++];
   if(!o){o=mark(text,[x,y,z],color,group);controlReading(physics,m,o,li.length);li.push(o)}
   if(o.element?.style)o.element.style.color=color;guide(o,x,y,z,text,always||show);return o
 }
 function read(i){const row=values[i];return row?row[0]+'  '+row[1]+(row[2]?' '+row[2]:''):''}
 function val(i){return parseFloat(values[i]?.[1])||0}
 function v(i){return values[i]?.[1]}
 const fix=(n,k=2)=>String(+n.toFixed(k));
 const wrap=n=>n-Math.floor(n);
 function support(x,y,z,w,d,h=.14){
    if(['uniform','newton','collision','vTime','impulsePlot','elasticWave','resistance','resultant'].includes(id))return fab('deck',x,y-.012,z,w/7,h/.158,d/1.527)
    return fab('footplate',x,y,z,w/4,h/.138,d/2)
 }
 function gauge(x,y,z,h,n,col=M){for(let i=0;i<=n;i++)box(x,y+i*h/n,z,i%5===0?.23:.10,.017,.019,col,1,false)}
 function beaker(x,y,z,r,h,level,col=C,alpha=.52){
   // Thin double lip, ground foot and a raised meniscus. The material is
   // transparent to the inner particles and keeps the same calibrated height.
   part('vessel',0x99d6e8,[x,y+h/2,z],[r,h,r],.068)
   part('lip',0x5792ac,[x,y+h,z],[r,r,r],.843).rotation.x=PI/2
   part('lip',0xddf9ff,[x,y+h+.014,z],[.986*r,.986*r,.82*r],.895).rotation.x=PI/2
   ring(x,y+.028,z,r,0x5e86a8,'y',false,.78)
   ring(x,y+.069,z,r*.979,0xc4e7fa,'y',false,.76)
   cyl(x,y+.036,z,r,.067,0x79b5d6,'y',.29)
   const s=h*bound(level,.00,.97)
   if(s>.001){
     const water=part('water',col,[x,y+s/2+.043,z],[r*.971,s,r*.971],alpha);water.renderOrder=1
     ring(x,y+s+.042,z,r*.959,mixed(col,0x0097bd,.31),'y',false,.76)
     ring(x,y+s+.052,z,r*.94,mixed(col,0xeeffff,.75),'y',false,.89)
     cyl(x,y+s+.049,z,r*.945,.011,mixed(col,0xffffff,.163),'y',min(.62,alpha*.91)).renderOrder=2
   }
   const busy=['ppt','catalysis','dynamicEquilibrium','equilibriumShift','density','hydro'].includes(id)
   const bearing=busy?-.473:-.112
   const n=id==='density'?30:busy?10:20
   for(let i=0;i<=n;i++){
    if(id==='density'&&(i===0||i===n))continue
    const mark=box(x+sin(bearing)*r,id==='density'?y+.043+h*i/n:y+.18+(h-.373)*i/n,z+cos(bearing)*r*1.012,(i%5===0?.236:.111)*r,i%5===0?.021:.012,.011,0x173a57,.745,false)
    mark.rotation.y=bearing;mark.renderOrder=5
   }
   if(!busy&&h>2.22){
    const a=.594
    const logo=['dilution','weakPh','thermalMix','heat','conserve'].includes(id)?(x<0?'A':x===0?'C':'B'):''
    if(logo)print(logo,x+sin(a)*r*1.012,y+h*.76,z+cos(a)*r*1.012,r*.236,r*.251,'#204a66','#f3fcffd2',a)
   }
   return y+s+.043;
 }
 function pipette(x,y,z,angle=0,clr=C,s=1){
   const tip=vec([x,y,z]),dir=vec([-sin(angle),cos(angle),0])
   const pt=t=>tip.clone().addScaledVector(dir,t*s).toArray()
   const r=.12*s
   part('tear',clr,pt(-.156),[r,r*1.32,r],.91)
   rod(pt(0),pt(.18),.037*s,0x52829f,.77)
   rod(pt(.18),pt(1.02),.106*s,0x82c7ea,.33)
   fab('dropDetail',x,y,z,s).rotation.z=angle
   rod(pt(.153),pt(.676),.075*s,clr,.838)
   fab('drip',...pt(.977),s).rotation.z=angle
 }
 function weighing(x,y,z,k,caption){
   const scale=fab('scale',x,y,z,k)
   print(caption,x,y-.313*k,z+1.651*k,1.468*k,.268*k,'#97fff5')
   return scale
 }
 function probe(x,y,z,k,caption){
   fab('probe',x,y,z,k)
   print(caption,x,y+1.686*k,z+.204*k,.448*k,.19*k,'#97fff5')
 }
 function flaskSample(x,y,z,r,h,level,col){
   const fluid=fillBottle(T,geos.fluid,level)
   geos.fluid=fluid.geometry
   part('flask',0x99d6e8,[x,y+h*.5,z],[r,h,r],.083)
   const water=part('fluid',col,[x,y+h*.5+.048,z],[r,h,r],.75)
   water.renderOrder=1
   ring(x,y+h*fluid.Y+.048,z,fluid.R*r*.969,0xbdebf9,'y',false,.82)
   ring(x,y+.048,z,r*.876,0x425c7f,'y',false,.714)
   ring(x,y+h,z,.201*r,0x7eb7cb,'y',true,.923)
   ring(x,y+h*.88+.048,z,.181*r,R,'y')
   cyl(x,y+h+.06,z,.171*r,.211,A)
   cyl(x,y+h+.238,z,.229*r,.19,D);cyl(x,y+h+.351,z,.229*r,.059,L)
   return y+h*fluid.Y+.048
 }
 function lattice(x,y,z,n,col,r=.1){
   for(let i=0;i<n;i++){
     const a=i*2.3999,k=sqrt((i+.3)/n)*.8;
     let o=part('shard',col,[x+k*cos(a),y+r*(.85+sin(5*i)*.26),z+k*sin(a)],[r,r*1.16,r]);o.rotation.set(.13,i*.55,.31)
   }
 }
 function car(x,y,z,c,w=1,h=.36){
   const cap=max(.161,h-.128),roof=y+.308+cap
   fab('cart',x,y,z,w,1,1)
   fab('cartCover',x,y+.308,z,w,cap,1,c)
   fab('cartTop',x,roof,z,w,1,1)
   if(show&&h>=.267){
    const s=id==='collision'?(c===B?q.a:q.b)+' kg':id==='uniform'?(c===B?'A':'B'):id==='newton'?q.m+' kg':''
    if(s)print(s,x,y+.314+cap*.619,z+.339,.574*w,min(.179,cap*.72),'#f6fdff')
   }
   for(let side of [-1,1])for(let j of [-1,1]){
    const tire=fab('wheel',x+w*.325*side,y+.149,z+j*.344)
    tire.rotation.set(0,j===1?0:PI,-x/.148,'ZXY')
   }
 }
 function pulleyWheel(x,y,z,c,r=.41,turn=0){
   const k=r/.41
   for(const [name,col] of [['sheave',0xf5fbff],['sheaveRim',c]]){
    const piece=fab(name,x,y,z,k,k,k,col);piece.rotation.z=turn
   }
 }
 function hinge(x,y,z,r,length,top=.32){
   fab('bearing',x,y,z,r/.118);cyl(x,y+length*.5,z,r,length,L)
   cyl(x,y+length-.143,z,1.318*r,.235,D)
   cyl(x,y+length-.064,z,1.389*r,.057,0xc1daed)
   if(top>0)fab('cleat',x,y+length-top,z,r/.099)
 }
 function bollard(x,y,z,scale=1){
   const ret=fab('bearing',x,y,z,scale);ret.rotation.z=-PI/2;return ret
 }
 function spring(a,b,r,n,col=0xbe6837){
   return curve(max(44,n*14),u=>[a+(b-a)*u,r*cos(u*2*n*PI),r*sin(u*2*n*PI)],.038,col)
 }
 function dashed(a,b,n,col=M,r=.012){
   const u=vec(a),v=vec(b);
   for(let i=0;i<n;i++)rod(u.clone().lerp(v,i/n).toArray(),u.clone().lerp(v,(i+.53)/n).toArray(),r,col,.7)
 }
 function quantityRack(free){
   // Compare on a shared scale. For the thermal pair, the middle arrow is a
   // directed difference, not an absolute value masquerading as a column.
   const entropic=q.k*q.a/1000
   const maxValue=free?max(40,Math.ceil(entropic/20)*20):5
   const y=n=>.159+2.66*n/maxValue
   const levels=free?[30,entropic]:[q.a,q.k/2,min(q.a,q.k/2)]
   const names=free?['ΔH','TΔS']:['A','B ÷ 2','C']
   const colors=free?[V,B]:[B,O,A]
   const last=levels[2]
   const line=free?30-entropic:0
   const label=free?(line>0?'ΔG = +':'ΔG = ')+fix(line,3)+' kJ/mol':
     (q.a===q.k/2?'恰好反应':q.a>q.k/2?'余 A   '+fix(q.a-last)+' mol':'余 B   '+fix(q.k-2*last)+' mol')
   bind(fab('energyShift',0,0,0),free?vert('k',.016):horiz('a',.619))
   print(label,0,-.202,1.134,2.634,.259,line>0?'#ffbf88':'#95ffeb')
   for(let i=0;i<levels.length;i++){
     const x=free?(i?1.526:-1.526):1.623*(i-1),start=used,top=y(levels[i]),ht=top-.159
     const k=free?1.237:1
     const move=free?(i?vert('a',.0057):vert('k',.016)):i===0?vert('a',.532):vert('k',.266)
     fab('glassPiston',x,-.031,0,k,1,k)
     part('vessel',0x95c6fa,[x,1.625,0],[.485*k,2.958,.485*k],.11)
     ring(x,3.113,0,.486*k,0x679eb5,'y',false,.847)
     if(ht>.00001){
       cyl(x,.159+ht*.5,0,.452*k,ht,colors[i],'y',.852)
       box(x-.236*k,.159+ht*.5,.393*k,.047,ht*.949,.016,W,.34)
     }
     fab('glassPiston',x,top,0,k,.925,k)
     cyl(x,(top+3.369)*.5,0,.089,3.211-top,L)
     cyl(x,3.081,0,.187,.244,D)
     cyl(x,3.255,0,.237,.132,M)
     cyl(x,3.329,0,.182,.052,colors[i])
     for(let j=0;j<=20;j++){
       const y0=.159+j*.133
       box(x+.246*k,y0,.433*k,j%5===0?.16:.071,.015,.013,0x17385b,.884)
     }
     zone(start,move)
     tag(names[i]+' = '+fix(levels[i],3)+(free?' kJ/mol':' mol'),x,3.916,0,i===0?blue:i===1&&!free?orange:mint)
   }
   const entry=used
   box(0,3.093,-.027,5.161,.242,.094,D)
   if(free){
     const p=y(30),h=y(entropic)
     for(const [x,H,c] of [[-1.526,p,V],[1.526,h,B]]){
       rod([x,H,.647],[0,H,.647],.026,c)
       ball(x,H,.647,.063,c)
     }
     if(abs(p-h)>.089)arrow([0,h,.647],[0,p,.647],line>0?O:A,min(.073,abs(p-h)*.129))
     else if(!line){
       ring(0,p,.686,.191,A)
       print('=',0,p,.698,.228,.226,'#0e605d')
     }else rod([0,p,.647],[0,h,.647],.027,M)
     zone(entry,vert('a',.0057))
     tag(q.a+' K',0,3.881,0)
     tag('ΔS   '+q.k+' J/(mol·K)',0,-1.081,.198)
   }else{
     const x=levels[0]<levels[1]?-1.623:0
     if(show){
       rod([x,y(last),.557],[1.623,y(last),.557],.023,A)
       for(const a of [x,1.623])ball(a,y(last),.557,.077,A)
     }
     zone(entry,vert('a',.532))
     tag('A  +  2B  →  C',0,-1.035,.043)
   }
 }
 function outlined(x,y,z,w,h,nx,ny){
   box(x,y,z-.222,w+.327,h+.374,.162,D)
   box(x,y,z-.135,w+.266,h+.325,.086,L)
   box(x,y,z-.083,w+.169,h+.218,.056,0xe9f5fe)
   for(let j=0;j<=nx;j++)box(x+(j/nx-.5)*w,y,z-.049,.014,h,.009,M,.238,false)
   for(let j=0;j<=ny;j++)box(x,y+(j/ny-.5)*h,z-.049,w,.014,.009,M,.238,false)
   for(let i of [-1,1])for(let j of [-1,1]){
     cyl(x+i*(w*.5+.038),y+j*(h*.5+.054),z-.043,.039,.029,M,'z')
   }
   const below=y-h*.5-.238
   for(let i of [-1,1])fab('slot',x+w*.378*i,below,z-.14,.886,1.416,1.127)
 }
 function bond(a,b,r,colour,radA,radB){
   const A=vec(a),B=vec(b),dir=B.clone().sub(A).normalize(),L=A.distanceTo(B)
   rod(a,b,r,colour)
   for(let i of [-1,1]){
    const orientation=dir.clone().multiplyScalar(i)
    const start=(i===1?A:B).clone().addScaledVector(orientation,(i===1?radA:radB)*.878)
    const link=fab('junction',...start.toArray(),r*10.71)
    link.quaternion.setFromUnitVectors(up,orientation)
   }
 }
 // For didactic arrays, share the bead mesh and material. The containing
 // vessel is the fit reference, while individual cells remain raycastable.
 let dots
 function batch(count,fn){
    if(!dots){
      const mat=env.finish(new T.MeshStandardMaterial({roughness:.265,metalness:.077}))
      dots=new T.InstancedMesh(new T.SphereGeometry(1,19,12),mat,count)
      dots.frustumCulled=false
      group.add(dots)
    }
    dots.visible=true
    const m=new T.Matrix4(),col=new T.Color()
    for(let i=0;i<count;i++){
      let [x,y,z,r,c]=fn(i)
      dots.setMatrixAt(i,m.makeScale(r,r,r).setPosition(x,y,z))
      dots.setColorAt(i,col.set(c))
    }
    dots.instanceMatrix.needsUpdate=true
    dots.instanceColor.needsUpdate=true
    dots.boundingSphere=null
    return dots
 }
 function render(a,b=0,c=true){
   q=a;t=b;show=c;used=nl=nt=0;inked.begin();chart.hide();if(dots)dots.visible=false;
   values=m.read?m.read(q,t):[];
   time=bound(t/(m.duration?.(q)||1));
   spec();inked.end();
   for(let i=used;i<pool.length;i++){let o=pool[i];o.visible=false;o.position.set(0,0,0);o.scale.setScalar(0)}
   for(let i=nl;i<li.length;i++)li[i].visible=false;
   for(let i=nt;i<tubes.length;i++)tubes[i].visible=false
 }


 const phy={
 pulley(){
   const {n,h,G:g}=q,dy=.055+h*1.72,H=2.646,step=.812
   const wheel=(x,y,clr,j)=>{
      const start=used
      pulleyWheel(x,y,0,clr,.404,(clr===O?1:-1)*1.72*h*j/.412)
      zone(start,clr===O?vert('h',1.72):null,cycle('n',3,2))
   }
   fab('zero',0,3.564,0,1.159,1.096,1.07)
   const base=-n*step/2
   bind(fab('jibBadge',0,3.569,.318),null,cycle('n',3,2))
   print(n+' 段承重',0,3.575,.601,1.176,.23,'#ffe8ba')
   const rope=(x,y1,y2)=>rod([x,y1,0],[x,y2,0],.027,0xa55a2f)
   let low=[]
   for(let i=0;i<n;i++){
      const fixed=(n-i)%2===1,x=base+step*(i+.5),y=fixed?H:dy
      const pos=base+step*i
      rope(pos,dy,i||fixed?H:3.47)
      if(show){
       const j=used,row=dy+(H-dy)*.545
       fab('vectorSleeve',pos,row,0)
       print(''+(i+1),pos,row,.114,.207,.243)
       arrow([pos,row+.168,0],[pos,row+.507,0],A,.029)
       zone(j,vert('h',1.72),cycle('n',3,2))
      }
      wheel(x,y,fixed?B:O,i+1)
      for(let j of [-1,1]){
       box(x,(y+(fixed?3.46:dy-.63))*.5,j*.197,.081,fixed?3.46-y:.63,.046,M)
       cyl(x,y,j*.237,.077,.034,L,'z')
       cyl(x,y,j*.26,.042,.018,D,'z')
      }
      if(!fixed)low.push(x)
      else cyl(x,3.445,0,.135,.146,D)
      curve(32,u=>[x-.406*cos(u*PI),y+(fixed?1:-1)*.406*sin(u*PI),0],.027,0xa55a2f)
   }
   if(n%2){low.push(base);rope(base,dy,dy-.63)}else{cyl(base,3.38,0,.084,.175,M)}
   const cx=(min(...low)+max(...low))/2,lift=used
   box(cx,dy-.63,0,max(.47,max(...low)-min(...low)+.19),.125,.46,D)
   const wg=.644+g/434
   fab('load',cx,dy-1.393,0,wg,1.022,1.058,0xa6d4ff)
   fab('blockHook',cx,dy-1.113,0,1.106)
   print(g+' N',cx,dy-1.393,.384,.535*wg,.186,'#ecfbff')
   zone(lift,vert('h',1.72))
   const pull=used,x=-base,y=2.16-h*n*1.72
   rope(x,H,y);fab('pullGrip',x,y,0)
   arrow([x,y-.321,0],[x,y-.881,0],R,.044)
   zone(pull,vert('h',-1.72*n))
   tag('物重 '+g+' N',cx,dy-2.046,0);tag(read(0),x+.437,y-1.156,0,orange)
 },
 efficiency(){
   const h=q.h*.552+.113
   const base=-1.629,x=base+.367,clamp=vert('h',.552)
   support(base-.587,0,0,4.391,2.28)
   const post=used
   fab('derrick',base,0,0)
   print(q.time+' s',base-1.554,.427,.592,.671,.287,'#98ffe0')
   zone(post,vert('time',.31),s=>({time:s.time>=10?2:s.time+1}))
   const ropes=used
   pulleyWheel(base+.028,4.126,0,B,.339,-h/.339)
   const c=0x89522c,y=h+1.019
   rod([x,4.126,0],[x,y,0],.026,c)
   curve(18,u=>[base+.028+.339*cos(u*PI/2),4.126+.339*sin(u*PI/2),0],.025,c)
   rod([base+.028,4.465,0],[base-.973,4.465,0],.025,c)
   curve(18,u=>[base-.973-.19*sin(u*PI/2),4.275+.19*cos(u*PI/2),0],.026,c)
   rod([base-1.163,4.275,0],[base-1.229,.958,0],.026,c)
   fab('liftingEye',x,y,0)
   for(let i of [-1,1])for(let j of [-1,1])rod([x,y-.129,0],[x+i*.867,h+.338,j*.688],.019,M)
   zone(ropes,clamp)
   bind(fab('goodsBasket',x,h,0),clamp,s=>({basket:s.basket>=150?25:s.basket+25}))
   print(q.load+' N',x,h+.12,.871,.704,.223,'#b2f7fd')
   const start=used
   for(let i=0;i<q.load/50;i++)fab('goodUnit',x+[0,-1,1][i%3]*.546,h+.029,([1.5,.5,-.5,-1.5][Math.floor(i/3)])*.316)
   zone(start,clamp,s=>({load:s.load>=600?100:s.load+50}))
   if(show){
     arrow([base+1.522,.098,0],[base+1.522,h-.015,0],A,.036)
     zone(used-2,clamp)
   }
   monitor(2.139,-.269,-.295,.869,0,vert('time',.316))
   tag(q.h+' m',base+1.6,h+.369,.025,blue)
   tag('机械效率 '+v(2)+'%',2.111,3.037,0,mint)
 },
 buoy(){
   const side=1.09*Math.cbrt(q.vol),ratio=q.rho/q.fluid,d=q.vol*min(ratio,1),water=2.442+d*1.09**3/(3.91*1.98)
   support(0,0,0,4.31,2.417)
   const k=used
   fab('floatRim',0,0,0);fab('floatTray',0,0,0)
   part('tank',0x37c7ec,[0,water/2+.035,0],[3.91,water,1.98],.246)
   box(0,water+.038,0,3.91,.029,1.98,0xc8ffff,.37,false)
   for(let i of [-1,1]){
     box(i*1.995,1.704,0,.078,3.4,2.094,L,.105,false)
     box(0,1.704,i*1.03,4.048,3.4,.07,L,.068,false)
   }
   zone(k,vert('fluid',1.879))
   print('V排  '+v(2)+' L',0,-.061,1.296,1.947,.316,'#8dfade')
   const y=ratio<1?water+.035+side*(.5-ratio):ratio===1?1.395:.245+side/2
   bind(fab('floatPlank',0,y,0,side),vert('rho',-1.15),s=>({vol:s.vol>=2?.5:+(s.vol+.1).toFixed(1)}))
   print(q.vol+' L',0,y,side*.577,side*.487,side*.182,'#e9f7ff')
   if(show){
     const top=1.282*min(1,1/ratio),z=side*.61
     const j=used
     arrow([-.256,y,z],[-.256,y+top,z],B,.043)
     arrow([.256,y,z],[.256,y-1.282,z],R,.043)
     if(ratio>1)arrow([.982,.244,z],[.982,.244+1.282-top,z],G,.041)
     zone(j,vert('rho',-1.15))
   }
   tag(read(0),-.932,y+.929,1.086,blue)
   tag(read(1),1.141,y-.444,1.106,orange)
   tag(ratio>1?'支持力  '+fix((q.rho-q.fluid)*q.vol*10)+' N':'',1.515,1.774,1.141,mint).visible=show&&ratio>1
 },
 density(){
   // The graduated cylinders have identical bores. The submerged volume of
   // the orange cylinder displaces exactly V in the glass on the right.
   const h=3.55,r=.86,pitch=h/150,len=q.V*pitch*(r*.971/.669)**2,ax=-2.363
   const s=used
   fab('balanceBed',ax,0,0)
   print(q.m+' g',ax,-.244,1.228,1.078,.262,'#92f7d4')
   fab('volumeRod',ax,0,0,1,len,1)
   fab('volumeCollar',ax,len,0)
   print('m',ax,len*.494,.739,.474,min(.213,.33*len),'#fafbff')
   zone(s,vert('m',.012),s=>({m:s.m>=250?50:s.m+5}))
   for(const [i,x]of [[0,-.073],[1,2.268]]){
     const start=used,L=q.w+i*q.V
     const level=beaker(x,0,0,r,h,L/150,C,.265)
     fab('sampleTray',x,0,0,.892)
     for(let j=1;j<=5;j++)print(String(25*j),x-.144,.043+3.55*j/6,.872,.235,.172,ink)
     print('mL',x-.249,3.403,.867,.272,.192,ink)
     if(show){
       fab('meterArrow',x+.913,level,.706)
       rod([x-.381,level,.882],[x+.725,level,.859],.016,i?O:B)
     }
     if(i){
       fab('volumeRod',x,.103,0,1,len,1)
       fab('volumeCollar',x,.103+len,0)
       print('m',x,.103+len*.492,.74,.447,min(.216,.329*len),'#f5ffff')
       rod([x,len+.217,0],[x,3.921,0],.016,D)
       fab('sampleHandle',x,3.97,0)
     }
     zone(start,vert(i?'V':'w',pitch))
     tag(L+' mL',x+.57,level+.476,1.013,i?orange:blue)
   }
   tag(read(2),ax,len+.694,.118,mint)
 },
 pressure(){
   const side=sqrt(q.a)*.088,depth=.408*Math.pow(q.f*10/q.a/60,.669),area=(s,dx,dy,anchor)=>({a:(max(0,sqrt(s.a)*.088+2*dx*(anchor.x<0?-1:1))/.088)**2})
   const force=vert('f',.0033),addForce=s=>({f:s.f>=600?100:s.f+50})
   fab('forceDeck',0,0,0)
   const pad=fab('foamPad',0,0,0)
   if(!geos.foamOwn)geos.foamOwn=pad.geometry.clone()
   const geo=pad.geometry=geos.foamOwn,pos=geo.attributes.position,initial=env.pieces.foamPad.attributes.position
   if(geo.userData.key!==side+' '+depth){
     for(let i=0;i<pos.count;i++){
       const y=initial.getY(i),outside=Math.hypot(max(0,abs(pos.getX(i))-.5*side),max(0,abs(pos.getZ(i))-.5*side))
       const falloff=bound(outside/.278)
       pos.setY(i,y-depth*(1-falloff*falloff*(3-2*falloff))*bound(1+y/.572))
     }
     pos.needsUpdate=true;geo.computeVertexNormals();geo.computeBoundingBox();geo.computeBoundingSphere();geo.userData.key=side+' '+depth
   }
   bind(pad,area,s=>({a:s.a>=600?100:s.a+50}))
   bind(fab('forcePlate',0,-depth,0,side,1,side),area)
   const start=used,n=q.f/50,top=-depth+.157+.134*n
   for(let j=0;j<n;j++)fab('forceMass',0,.157-depth+j*.134,0)
   fab('forceCap',0,top,0)
   arrow([0,top+.971+.001*q.f,0],[0,top+.274,0],R,.061)
   zone(start,force,addForce)
   if(show){
     const k=used,dy=.115+.51*q.f*10/q.a/60
     const count=max(3,Math.round(2.76*side))
     for(let j=0;j<count;j++){
       const x=side*((j+.5)/count-.5)
       for(let [a,b]of [[x,.5*side+.037],[.5*side+.037,x]]){
         arrow([a,.141+dy-depth,b],[a,.128-depth,b],B,.021)
       }
     }
     zone(k,area)
   }
   print(fix(q.f*10/q.a,2)+'  kPa',0,-.859,1.665,1.413,.301,'#7df6c9')
   tag(read(0),0,top+1.223+.001*q.f,0,orange)
   tag(read(2),.02,-1.474,1.32,blue)
   tag(read(1),-.5*side-.584,.361-depth,.465*side,ink)
 },
 hydro(){
   const y=3.35-q.h*.56
   support(0,0,0,3.769,3.438)
   const stage=used
   beaker(0,0,0,1.478,3.93,3.307/3.93,mixed(C,B,(q.rho-800)/400),.259)
   zone(stage,vert('rho',.0045))
   const start=used
   fab('pressureHead',.374,4.819,0)
   print(fix(val(2),1)+' kPa',.315,4.871,.249,1.231,.291,'#86f6d0')
   cyl(.374,(y+.28+4.195)/2,0,.047,4.195-y-.28,L)
   for(let i=0;i<q.h*2;i++)cyl(.374,3.481+.112-i*.28,0,.052,.025,M)
   fab('depthProbe',.374,y,0)
   zone(start,vert('h',-.56))
   if(show){
     const s=used
     fab('waterGauge',-.954,1.95,1.234)
     for(let i=0;i<=5;i++)print(''+i,-1.041,3.35-.56*i,1.364,.18,.166,ink)
     print('m',-.954,3.757,1.214,.273,.214,ink)
     fab('meterArrow',-.471,y,1.316)
     dashed([-.571,y,1.251],[.102,y,.044],7,D)
     for(let i=0;i<6;i++){
       const d=PI/6+i*PI/3
       const dir=r=>[.374+r*cos(d),y+r*sin(d),.11]
       if(q.h>0)arrow(dir(.298+q.h*.103*q.rho/1000),dir(.274),B,.026)
     }
     zone(s,vert('h',-.56))
   }
   tag(read(0),1.682,y+.378,.539,ink)
   tag(read(2),-.02,-.78,.973,blue)
 },
 spring(){
   const x=-1.974,top=4.647,step=.1226,y=top-step*(10+100*q.force/q.k)
   fab('springFrame',x,0,0)
   const anchor=used
   fab('meterStick',x-.741,top-15*step,.068,1,30*step/4,1)
   for(let i=0;i<=10;i++)print(''+3*i,x-.828,top-3*i*step,.169,.175,.143,ink)
   print('cm',x-.741,top-31.49*step,.132,.327,.19,ink)
   zone(anchor,vert('k',.018))
   const moving=used
   const tension=vert('force',-step*100/q.k)
   bind(curve(320,u=>[x+.244*cos(u*24*PI),top+(y-top)*u,.244*sin(u*24*PI)],.039,0xc66f31),tension)
   fab('springBuckle',x,y,0)
   if(q.force){
    fab('springPull',x,y,0)
    print(q.force+' N',x,y-.6,.341,.432,.161,'#ffffff')
   }
   zone(moving,tension)
   if(show){
     const zero=top-10*step
     dashed([x+.325,zero,0],[x+.683,zero,0],3,M)
     if(q.force){
       rod([x+.581,zero,0],[x+.581,y,0],.022,O)
       for(const Y of [zero,y])rod([x+.481,Y,0],[x+.681,Y,0],.023,O)
     }
   }
   monitor(1.087,-.253,-.099,.944,0,vert('k',.021))
   tag(read(1),.476,3.645,.093,orange)
   tag(read(0),1.512,4.394,.138,blue)
 },
 resultant(){
   support(0,0,0,6.557,1.913)
   car(0,.028,.239,0x1274c9,1.553,.593)
   const d=q.r-q.l
   fab('forceSign',0,0,-.568,1,2.123,1)
   bind(pool[used-1],undefined,s=>({r:s.l}))
   if(show){
     print('水平合力',0,2.146,-.397,1.324,.267,'#c1d9ef')
     print(d===0?'0 N   平衡':(d<0?'向左  ':'向右  ')+abs(d)+' N',0,1.677,-.395,1.579,.381,d===0?'#72f2ce':d<0?'#8bc9fd':'#ffb774')
     if(d)arrow([0,1.32,.005],[d*.214,1.32,.005],A,.056)
   }else{
     print('合力有多大？',0,2.066,-.397,1.731,.341,'#c7dcff')
     print('点此配平',0,1.631,-.397,1.261,.239,'#85e4cb')
   }
   for(const side of [-1,1]){
    const k=side<0?'l':'r',v=q[k],c=side<0?B:O,motion=horiz(k,side*.214)
    const i=used
    rod([side*.747,.606,.239],[side*(.977+v*.214),.606,.239],.027,M)
    if(v)arrow([side*.879,.606,.311],[side*(.879+v*.214),.606,.311],c,.057)
    fab('forceKnuckle',side*(.982+v*.214),.606,.257,.874)
    zone(i,motion,cycle(k,11))
   }
   tag(read(0),-2.136,1.808,.145,blue);tag(read(1),2.136,1.808,.145,orange);tag(read(2),0,-.693,.147,mint)
 },
 uniform(){
   fab('raceTrack',0,0,0)
   const ds=.207,x0=-3.105,zBack=-1.57
   for(let j=0;j<=30;j+=5)print(j+'',x0+j*ds,-.132,1.563,.166,.153,'#061e3b')
   fab('clockTower',2.992,0,zBack)
   print(t.toFixed(2)+' s',2.992,1.01,zBack+.143,1.126,.337,'#90ffe2')
   if(show){
    fab('paceConsole',-.26,0,zBack)
    const z=zBack+.27,x0=-1.915,y0=.644
    for(let i=0;i<=6;i++)print(''+i,x0+i*.464,.509,z,.116,.148,'#d9efff')
    for(let i=0;i<=30;i+=10)print(''+i,x0-.15,y0+.0454*i,z,.163,.156,'#f4fbff')
    print('s / m',x0+.01,2.148,z,.441,.174,'#d9f3ff')
    print('t / s',1.326,.638,z,.424,.18,'#d9f3ff')
    for(let i=0;i<2;i++){
     const speed=i?q.b:q.a,sz=i?0xff9737:0x35b7ff,fy=s=>y0+.0454*s*speed
     const a=used
     rod([x0,y0,z],[x0+.464*6,fy(6),z],.011,sz,.532,.196)
     ball(x0+.464*6,fy(6),z+.01,.041,sz,1,.152)
     if(t>0)rod([x0,y0,z+.009],[x0+t*.464,fy(t),z+.009],.021,sz,1,.206)
     ball(x0+t*.464,fy(t),z+.041,.058,sz,1,.291)
     print(i?'乙':'甲',1.462,1.69-i*.424,z,.185,.169,i?'#ffa051':'#7bd3ff')
     zone(a,vert(i?'b':'a',.268))
    }
   }
   for(let i=0;i<2;i++){
    const z=i?-.717:.717,speed=i?q.b:q.a,x=x0+speed*t*ds,a=used
    const cab=fab(i?'orangeCoupe':'blueCoupe',x,.014,z,1.099)
    for(let j of [-1,1])for(let n of [-1,1]){
     const tire=fab('alloyWheel',x+.4495*j,.171,z+.309*n,1.099)
     tire.rotation.set(0,n===1?0:PI,-speed*t*ds/.158,'ZXY')
    }
    if(show&&t>.049)box((x+x0)*.5,.021,z+.473,max(.002,x-x0),.013,.043,i?O:0x31baf3)
    const key=i?'b':'a'
    zone(a,horiz(key,.782),s=>({[key]:s[key]===5?1:s[key]+.5}))
    tag(read(i),i&&show?-.291:x,i?(show?3.129:1.02):-.698,z+(i?-.251:.663),i?orange:blue)
   }
 },
 pendulum(){
   const L0=q.len*2.29,th=q.amp*rad*cos(t*sqrt(q.g/q.len)),x=L0*sin(th),y=3.7-L0*cos(th)
   const amplitude=horiz('amp',.078),length=vert('len',-2.29)
   bind(fab('swingFrame',0,0,0),length)
   for(let i=-10;i<=10;i+=10){
     print(String(Math.abs(i)),1.046*sin(i*rad),3.7-1.046*cos(i*rad),-.105,.139,.129,i===0?'#ca3e13':'#143655')
   }
   for(let j=0;j<=8;j++)print((.2*j).toFixed(1),-1.032,3.7-.458*j,-.108,.183,.136,'#253144')
   const b=.964*Math.cbrt(q.mass/100)
   const z=.305
   bind(rod([0,3.7,z],[x,y,z],.018,D),length)
   const bob=fab('swingBob',x,y,z,b)
   bob.rotation.z=th
   bind(bob,length,s=>({mass:s.mass<200?s.mass+25:50}))
   const end=rod([0,3.7,z],[.943*sin(th),3.7-.943*cos(th),z],.022,O)
   bind(end,amplitude)
   if(show){
     dashed([0,3.7,.128],[0,3.7-L0,.128],27,L,.009)
     curve(32,u=>[L0*sin((2*u-1)*q.amp*rad),3.7-L0*cos((2*u-1)*q.amp*rad),.079],.019,O)
     bind(tubes[nt-1],amplitude)
     dashed([-.814,3.7-L0,.011],[0,3.7-L0,.011],12,0x5382af,.006)
   }
   const cx=1.746,hy=1.49
   bind(fab('watchClock',cx,hy,0),null,s=>({g:s.g>5?1.62:9.8}))
   for(let i=0;i<12;i++)print(String(i*5),cx+.421*sin(PI*i/6),hy+.421*cos(PI*i/6),.213,.141,.125,'#1d3450')
   fab('watchNeedle',cx,hy,.294).rotation.z=-2*PI*t/60
   print(t.toFixed(2)+' s',cx,hy-1.179,.108,.972,.265,'#88fcdb')
   print((q.g>5?'地球  ':'月球  ')+q.g+' m/s²',cx,hy-1.464,.108,1.129,.19,'#c5e7ff')
   tag(read(1),.831,3.243,0)
   tag(read(0),1.72,2.779,.142,blue)
   monitor(4.683,-.574,-.197,1.009,0,vert('amp',.122))
 },
 incline(){
   const a=q.angle*rad,c=cos(a),s=sin(a),u=-2.35+4.7*min(1,t*t*5*max(0,s-q.mu*c)/3)
   const px=2.77,py=.371,bx=px-2.844*c,by=py+2.844*s
   const angle=Object.assign((init,dx,dy,o)=>({angle:init.angle+(o.x<px-.41?dy:-dy)*19}),{key:'angle',cursor:'ns-resize'})
   const colX=bx-2.548*c,colH=by+2.548*s
   support(.114,0,0,6.815,2.032)
   const k=used
   fab('slideCollet',colX,0,0)
   cyl(colX,colH*.41,0,.134,.78*colH,M)
   cyl(colX,colH*.81,0,.093,.32*colH,L)
   for(let j=1;j<=10;j++)cyl(colX,colH*.071*j,0,.14,.009,j%5?L:D)
   cyl(colX,colH-.091,0,.147,1.121,M,'z')
   fab('slope',bx,by,0).rotation.z=-a
   zone(k,angle)
   const j=used
   fab('rampPivot',px,py,0)
   fab('rampScale',px,py,0)
   for(let i=0;i<=5;i++){
    const d=i*10*rad;print(''+10*i,px-.714*cos(d),py+.714*sin(d),.959,.129,.136,ink)
   }
   fab('rampPointer',px,py,.962).rotation.z=-a
   zone(j,vert('angle',.06))
   const x=bx+u*c+.11*s,y=by-u*s+.11*c
   function block(id,d){return fab(id,x+d*s,y+d*c,0)}
   const l=used
   block('frictionSled',0).rotation.z=-a
   print(q.m+' kg',x+.227*s-.154*c,y+.227*c+.154*s,.629,.339,.169,'#f7fcff').rotation.z=-a
   for(let i=1;i<=q.m;i++)block('sledLoad',.474+(i-1)*.122).rotation.z=-a
   const adjust=horiz('mu',2.124)
   zone(l,adjust,cycle('m',5,1))
   if(show){
    const h=.373+.051*(q.m-1),cx=x+h*s,cy=y+h*c,z=.767
    const G=.412*q.m,L=G*c,K=G*min(q.mu*c,s)
    const n=used
    arrow([cx,cy,z],[cx,cy-G,z],R,.035)
    arrow([cx,cy,z],[cx+L*s,cy+L*c,z],B,.035)
    if(K>.01)arrow([cx,cy,z],[cx-K*c,cy+K*s,z],A,min(.035,K*.137))
    ball(cx,cy,z,.055,0xffdb98)
    onTop(n)
    zone(n,adjust,cycle('m',5,1))
    const glyph=(txt,x,y,color)=>{const label=print(txt,x,y,.781,.253,.213,color,'#f4f9ff');label.material.depthTest=false;label.renderOrder=27}
    glyph('G',cx+.174,cy-G-.081,'#b43328')
    glyph('N',cx+(L+.147)*s+.074,cy+(L+.149)*c,blue)
    if(K>.01)glyph('f',cx-(K+.147)*c-.071,cy+(K+.147)*s,mint)
   }
   tag(read(0),-.916,-.702,.207,mint)
   tag(q.angle+'°',2.639,-.705,.215,blue)
   tag(read(2),.944,-.718,.207,ink)
 },
 newton(){
   support(0,0,0,8,1.37)
   const x=-3.16+.174*q.f*t*t/(2*q.m)
   const start=used
   car(x,.033,0,B,1.12,.49)
   for(let j=0;j<Math.round((q.m-1)*2);j++)fab('weight',x,.756+j*.101,0,.766,.533,.632)
   zone(start,horiz('f',.197),s=>({m:s.m===4?1:s.m+.5}))
   const z=.42,magnitude=q.f*.164
   arrow([x+.545,.459,z],[x+.545+magnitude,.459,z],R,.049)
   zone(used-2,horiz('f',.164))
   monitor(.08,.885,-1.014,1.063,1.096,vert('m',-.456))
   tag(read(0),-2.885,2.149,-.255,blue);tag(read(2),x,-.654,.199)
   tag('合力  '+q.f+' N',3.022,2.149,-.255,orange)
 },
 fall(){
   const h=q.h/10,y=h-(q.v*t+.5*q.g*t*t)/10
   support(0,-.317,0,2.637,1.674)
   const n=used
   fab('meterStick',-.777,h/2,0,1,h/4,1)
   hinge(-1.135,-.304,-.221,.087,h+.499,.103)
   for(let j=0;j<=5;j++)print(String(j*q.h/5),-.869,h*j/5,.13,.164,.15,'#183548')
   fab('zero',-.301,h+.347,-.1,.527,.724,.814)
   cyl(.36,h+.232,0,.165,.097,M)
   fab('sampleTray',.36,-.191,0,.384)
   zone(n,vert('h',.1))
   bind(fab('loadBall',.36,y,0,.353),vert('h',.083),s=>({g:s.g>5?1.62:9.8}))
   if(show){
    dashed([.36,h,0],[.36,y,0],10,L)
    const tm=m.duration(q)
    for(let j=0;j<=6;j++){
     const u=tm*j/6,Y=h-(q.v*u+.5*q.g*u*u)/10
     const spot=ring(-.206,Y,0,.045,j===6?R:B,'z',true)
     bind(spot,vert('v',-.122))
    }
   }
   tag('高度  '+q.h+' m',-.443,h+.822,0)
   tag(read(0),.777,y+.372,.154,orange)
   monitor(3.598,-.455,-.094,.972,0,vert('v',.169))
 },
 projectile(){
   const tot=q.v*sqrt(q.h/5),k=min(5.62/tot,3.53/q.h),h=q.h*k,end=tot*k,x0=-end*.5
   const floor=-.325,dx=.05*q.v,dy=.50*t
   support(-.231,floor,0,end+3.198,1.682)
   const rise=vert('h',.112),speed=horiz('v',.192),b=used
   fab('slideCollet',x0-.667,floor,0)
   cyl(x0-.667,(h-.47+floor)/2,0,.111,h-.47-floor,L)
   for(let i=0;i<q.h;i++)cyl(x0-.667,-.078+(h-.449)*i/q.h,0,.113,.01,i%5?D:O)
   fab('flightLauncher',x0,h,0)
   zone(b,rise)
   const ax=x0+q.v*t*k,ay=max(0,h-5*t*t*k)
   if(show){
    curve(78,u=>[x0+end*u,h*(1-u*u),0],.015,0x548ed3,.687)
    for(let j=1;j<=8;j++){let progress=j/8;ball(x0+end*progress,h*(1-progress**2),0,.047,B,.744)}
    dashed([x0,0,0],[x0+end,0,0],17,L,.014)
    const i=used
    arrow([ax,ay,.184],[ax+dx,ay,.184],B,.033)
    if(dy>.004){
     arrow([ax,ay,.176],[ax,ay-dy,.176],O,.034)
     dashed([ax,ay-dy,.177],[ax+dx,ay-dy,.177],5,M,.009)
     dashed([ax+dx,ay,.177],[ax+dx,ay-dy,.177],5,M,.009)
     arrow([ax,ay,.207],[ax+dx,ay-dy,.207],A,.037)
    }
    onTop(i);zone(i,speed)
    const base=min(.94,(end+.858)/4)
    for(let [i,c,s] of [[-1,blue,'vₓ = '+q.v],[0,orange,'vᵧ = '+fix(t*10,1)],[1,mint,'v = '+fix(Math.hypot(q.v,10*t),1)]]){
      print(s,i*1.67*base-.592,-.948,.326,1.512*base,.233*base,c)
    }
   }
   bind(fab('loadBall',ax,ay,0,.308),speed)
   bind(fab('gimbalTarget',x0+end,-.08,0),speed)
   tag(read(0),x0+end*.769,h+.605,0,blue)
   tag(read(1),x0-.274,h+.605,0,orange)
 },
 energy(){
   const h=.176*q.v*q.v/20,y=.176*max(0,q.v*t-5*t*t),r=.224*Math.cbrt(q.m),x=-1.579,focusH=.317+h
   support(0,0,0,5.784,2.008)
   const st=used
   fab('gimbalTarget',x,.282,0,1.183,1,1.183)
   fab('trajectoryTrack',-2.365,1.974,-.101,1.35,1,1)
   const launch=Object.assign((s,dx,dy)=>({v:sqrt(max(0,s.v*s.v+dy*20/.176))}),{key:'v',cursor:'ns-resize'})
   bind(fab('launchFlag',-2.355,focusH,-.057),launch)
   if(show){
    dashed([x,.241,0],[x,focusH,0],17,M)
    dashed([-1.968,focusH,0],[x+.232,focusH,0],5,M)
    print(fix(h/.176,2)+' m',x+.078,focusH+.296,.087,.914,.212,ink)
   }
   fab('loadBall',x,.317+y,0,r/.543)
   zone(st,launch,s=>({m:s.m>=3?.5:s.m+.5}))
   const h1=bound(y/h),le=used,E=.5*q.m*q.v*q.v
   fab('energyTubes',.917,0,0)
   for(let [i,v,c,kind] of [[-1,1-h1,B,'动能'],[0,h1,A,'势能'],[1,1,O,'总能量']]){
     const a=.917+i*1.14,vh=2.658*v
     cyl(a,1.704,0,.38,2.686,0x8bbee8,'y',.16)
     if(vh>.004){
       cyl(a,.391+vh/2,0,.367,vh,c)
       fab('energyCap',a,.39+vh,0)
     }
     print(show?fix(E*v,1)+' J':'—',a,.202,.686,.87,.201,'#f8feff')
     print(kind,a,3.508,.041,.877,.244,[blue,mint,orange][i+1])
   }
   zone(le,vert('m',.819))
   tag(read(2),.923,-.771,.124,orange)
   tag('质量  '+q.m+' kg',x,-.763,.124,ink)
 },
 circular(){
   const a=2*PI*t/q.T,r=q.r,x=r*cos(a),y=r*sin(a),h=.758*(Math.cbrt(q.m)-1)+.683
   const move=(s,dx,dy,a,b)=>({r:s.r+Math.hypot(b.x,b.y)-Math.hypot(a.x,a.y)})
   bind(fab('motionWheel',0,0,0),move,s=>({T:s.T>=6?2:s.T+.5}))
   for(let j=0;j<12;j++){
     const b=j*PI/6
     print((j*30)+'°',2.834*cos(b),2.834*sin(b),.008,.413,.172,'#25475e')
   }
   print('r  '+q.r+' m    T  '+q.T+' s',0,-3.806,.748,1.842,.312,'#87f4e5')
   const start=used
   ring(0,0,.066,r,0x009882,'z',false,.713)
   fab('travelArm',0,0,0,r,1,1).rotation.z=a
   fab('rotatingMass',x,y,.072,.832*Math.cbrt(q.m))
   zone(start,move,s=>({m:s.m>=4?1:s.m+.5}))
   if(show){
     const n=used
     arrow([x,y,h],[.18*x,.18*y,h],R,.052)
     arrow([x,y,h],[x-1.178*sin(a),y+1.178*cos(a),h],B,.052)
     zone(n,move)
   }
   tag(read(2),0,3.827,0,orange)
 },
 gravity(){
   let r=q.r/5200,ang=2*PI*time,x=r*cos(ang),z=r*sin(ang);
   const orbitStart=used;
   const orbit=ring(0,0,0,r,0x396c9d,'y',false,.72)
   orbit.scale.z*=.624
   fab('moonlet',x,0,z,.934).rotation.y=-ang
   const toward=(x*.25+z)/Math.hypot(.25,.74,1)
   const visible=toward>=0||r*r-toward*toward>(6400/5200)**2
   if(show&&visible){
     // A force vector is an annotation. Keep its head above the visible
     // hemisphere, but let the Earth hide it on the far side of the orbit.
     const first=used
     arrow([x,.126,z],[x*.526,.066,z*.526],O,.044)
     for(let j=first;j<used;j++){
       const stripe=pool[j]
       stripe.material.depthTest=false;stripe.material.depthWrite=false
       stripe.renderOrder=7
     }
   }
   zone(orbitStart,Object.assign((s,dx,dy,a,b)=>({r:s.r+5200*(Math.hypot(b.x,b.z)-Math.hypot(a.x,a.z))}),{xz:true}));
   const side=.747*max(0,toward/r)
   if(visible)tag('卫星 '+q.m+' kg',x+side,.53,z-side*.25)
   tag(read(1),0,-1.73,0)
 },
 collision(){
   support(0,0,0,8.19,1.419)
   const tm=4/q.v,dt=max(0,t-tm)
   const va=(q.a-q.b*q.e)*q.v/(q.a+q.b),vb=q.a*(1+q.e)*q.v/(q.a+q.b)
   const gap=1.036,x0=-3.232,stop=x0+.72*4
   const a=x0+.72*(min(4,q.v*t)+va*dt),b=stop+gap+.72*vb*dt
   for(const [x,hue,mass,key] of [[a,B,q.a,'a'],[b,O,q.b,'b']]){
     const k=used
     car(x,.024,0,hue,1,.512)
     for(let j=1;j<mass;j++)fab('weight',x,.791+(j-1)*.154,0,.828,.833,.651)
     zone(k,vert(key,.275),toggle('e'))
   }
   monitor(.037,1.139,-.829,1.084,1.365,null,toggle('e'))
   tag('甲 '+v(0)+' m/s',-2.973,1.949,.232,blue);tag('乙 '+v(1)+' m/s',3.027,1.949,.232,orange)
   tag('总动量  '+v(2)+' kg·m/s',.096,-.708,.116)
 },


 sound(){
   const panel=scope(0,0,-.038)
   const cycles=q.freq*.004,f=u=>{
     let a=2*PI*(u*cycles-t*q.freq/500)
     return q.amp*.012*[sin(a),2/PI*Math.asin(sin(a)),Math.tanh(40*sin(a))][q.wave]
   }
   box(0,0,-.108,6.059,.015,.01,0x306481)
   const wave=curve(328,u=>[-3+6*u,f(u),.002],.029,0x34e4e5,1,.61)
   curve(328,u=>[-3+6*u,f(u),-.066],.061,0x04e1dc,.161,.368)
   for(let i=0;i<9;i++){const x=-3+i*.75;ball(x,f(i/8),.035,i===4?.093:.047,i===4?O:0x91fafa,1,.296)}
   zone(0,vert('amp',.012),cycle('wave',3))
   bind(wave,vert('amp',.012),cycle('wave',3))
   print(['正弦波','三角波','方波'][q.wave],-2.421,1.371,.062,.947,.249,'#91f4ed')
   print('4 ms',2.563,-1.377,.062,.731,.24,'#a7ddef')
   panel.controls((q.freq-100)/900,q.amp/100)
   tag(read(0),-1.371,2.497,0);tag(read(1),1.493,2.497,0)
 },
 medium(){
   speaker(-3.422,0,0)
   box(.39,0,0,6.11,2.074,1.44,[C,B,M,L][q.mat],q.mat===3?.055:.135,false)
   for(let i of [-1,1])for(let j of [-1,1]){
     rod([-2.682,i*1.034,j*.701],[3.467,i*1.034,j*.701],.027,0x6692a6)
     box(3.45,i*1.04,j*.699,.196,.142,.144,D)
   }
   support(.393,-1.088,0,6.329,1.63)
   if(q.mat!==3)bind(batch(145,k=>{
      let j=Math.floor(k/29),i=k%29,x=-2.34+i*.196,y=(j-2)*.33,a=2*PI*(i*(.126/val(2))-q.f*t/500)
      return [x+.122*sin(a),y,.098*sin(.2*i+j),.068,j===2&&i===14?O:B]
   }),null,cycle('mat',4))
   zone(0,null,cycle('mat',4));
   tag('传播介质 · '+v(0),.42,1.59,0);tag(q.mat===3?'真空不能传声':read(2),.42,-1.964,0)
 },
 echo(){
   const x=-1.81+q.d*.028;
   speaker(-3.19,0,0);bind(fab('barrier',x,0,0),horiz('d',.028))
   const w=abs(time*2-1),pulse=x-(x+2.7)*w;
   ring(pulse,0,0,.627,time<.5?B:O,'x',true);
   cyl(pulse,0,0,.624,.029,time<.5?B:O,'x',.23);
   rod([-2.74,0,0],[x,0,0],.016,M);
   tag(read(2),(-2.7+x)/2,1.7,0);tag(read(1),(-2.7+x)/2,-1.7,0)
 },
 noise(){
   const x=-2.32+q.d*.326
   fab('noiseRail',0,0,0)
   for(let i=0;i<=16;i+=2)print(''+i,-2.32+i*.326,-1.216,1.071,.223,.154,ink)
   print('m',3.234,-1.222,1.071,.164,.16,ink)
   const s=used
   speaker(-3.49,-.038,.184)
   zone(s,vert('ref',.044),s=>({ref:s.ref>=100?60:s.ref+5}))
   const r=used
   fab('noiseSlide',x,0,.177)
   mic(x,.012,.177)
   zone(r,horiz('d',.326),s=>({d:s.d>=16?1:s.d*2}))
   monitor(.342,1.326,-.768,.948,2.511,horiz('d',.181))
   if(show){
    for(let j=0;j<18;j++){
      const f=-2.543+j*.32
      if(f<x-.131)ring(f,.083,.188,.374+j*.031,B,'x',true,.743-j*.027)
    }
   }
   tag(read(1),x,1.253,.319,blue);tag(read(0),x,-1.921,.738,ink)
   tag('1 m 处  '+q.ref+' dB',-3.601,1.481,.188,orange)
 },
 waveSpeed(){
   const λ=q.v/q.f,panel=scope(0,0,-.115,1,1.078)
   const wave=curve(258,u=>[-3+6*u,.841*sin(2*PI*(4*u/λ-t*q.f/500)),0],.032,0x55e9d3,1,.49)
   if(show){
     const dx=λ*1.5
     arrow([-dx/2,1.231,0],[dx/2,1.231,0],O);arrow([dx/2,1.231,0],[-dx/2,1.231,0],O)
     for(const i of [-1,1])dashed([dx*i/2,-.872,0],[dx*i/2,1.402,0],11,Y,.012)
     print('λ = '+fix(λ,3)+' m',0,-1.291,.074,2.79,.305,'#ffcb72')
   }
   zone(0,horiz('v',.026));bind(wave,horiz('f',.009))
   panel.controls((q.f-100)/400,(q.v-300)/100)
   tag(read(0),-1.442,2.547,0,orange);tag(read(1),1.448,2.547,0)
 },
 standing(){
   const l=q.L*2.5
   support(0,-1.228,0,l*2+1.121,1.156)
   for(let i of [-1,1]){
     const anchor=used
     fab('railStart',l*i,0,0);zone(anchor,horiz('L',i*2.5))
   }
   const joint=used
   const fn=(u,s)=>[-l+2*l*u,.97*sin(q.k*PI*u)*s,.332]
   curve(139,u=>fn(u,cos(2*PI*t*q.v*q.k/(2*q.L)/500)),.039,B)
   if(show){
     for(let i of [-1,1])curve(117,u=>fn(u,i),.016,A,.533)
     for(let j=0;j<=q.k;j++)ball(...fn(j/q.k,0),.087,O)
   }
   for(let j=0;j<nt;j++)bind(tubes[j],null,cycle('k',5,1))
   zone(joint,null,cycle('k',5,1))
   tag(read(0),0,1.363,0);tag(read(2),0,-2.076,0)
 },
 superpose(){
   const panel=scope(0,0,-.116,1.079,1.479)
   for(let i=0;i<3;i++){
     let y=[1.564,.213,-1.338][i],c=[0x5ad4ff,0xff9d43,0x3ae8b4][i]
     rod([-3,y,-.053],[3,y,-.053],.013,0x5785a1)
     const wave=curve(199,u=>{let a=PI*2*(3*u-t*q.f/500);return [-3+6*u,y+.368*((i===1?0:sin(a))+(i===0?0:q.b*sin(a+q.ph*rad))),.067]},.029,c,1,.507)
     const motion=i===0?horiz('f',.009):i===1?horiz('ph',-2/360):vert('b',1.82)
     bind(wave,motion)
     const region=box(0,y,-.16,6,1.286,.014,D,.003,false)
     region.material.colorWrite=false;bind(region,motion)
     print(['A','B','A+B'][i],-2.829,y+(i===0?.55:.65),.116,.498,.248,['#88e5ff','#ffbd65','#57fcaf'][i])
   }
   panel.controls((q.f-200)/400,q.ph/360)
   tag(read(2),0,3.259,0)
 },
 doppler(){
   // The source and the centres of the successive wavefronts share
   // one slow-motion clock. The front at age dt left x-v*dt.
   const k=.437,x=-.614+q.v*t*k/500
   support(-.013,-.761,0,6.711,1.422)
   box(-.589,-.719,0,5.466,.031,1.097,0x485f72)
   for(let i=0;i<15;i++)box(-3.122+.351*i,-.692,.422,.183,.019,.049,W)
   const start=used
   for(let i=0;i<6;i++){
     const dt=(wrap(q.f*t/500)+i)/q.f,r=340*dt*k
     if(r>.023)ring(x-q.v*dt*k,.028,-.382,r,i===0?0x0c89ec:B,'z',false,.944-i*.107)
   }
   fab('signalVan',x,.017,0,.709)
   for(let j of [-.722,.577])for(let n of [-1,1]){
    const tire=fab('alloyWheel',x+.709*j,-.542,.29*n,1.115)
    tire.rotation.set(0,n===1?0:PI,-(x+.614)/.161,'ZXY')
   }
   const flash=sin(2*PI*t)
   for(let s of [-1,1]){
    let o=box(x,.049,.175*s,.152,.17,.086,s===1?B:R)
    o.material.emissiveIntensity=.228+.416*(1+s*flash)
   }
   if(q.v&&show)arrow([x,.255,.023],[x+.011*q.v,.255,.023],O,.024)
   zone(start,horiz('v',.016),s=>({v:-s.v||60}))
   bind(fab('mic',2.661,-.285,0,.619),vert('f',.006),s=>({f:s.f>=600?300:s.f+50}))
   tag(read(0),x,.786,.211,orange);tag(read(1),2.50,.911,0,blue)
   if(show)tag('右侧波长 '+v(2)+' m',1.024,-1.377,0,ink)
 },
 shadow(){
   const x=q.u-3,h=q.h,H=6*h/q.u
   rail(-2.146,7.628,-.127)
   seat(-3.356,-2.146,-.189)
   illuminator(-3,0,0,.889)
   seat(3,-2.146,-1.833)
   fab('slide',3,0,0,1,1.156,1.412)
   box(3.031,0,0,.042,3.548,2.611,0xbfe4f6,.658,false)
   box(2.977,0,0,.016,H,H*.62,0x163153,.919,false)
   const stop=used
   seat(x,-2.146,-h/2)
   box(x,0,0,.087,h,h*.62,B,1,false)
   for(const i of [-1,1])box(x+.033,0,h*.29*i,.038,h,.02,0x93dcff)
   // The edges of the stop and shadow are derived from one object height.
   zone(stop,horiz('u',1))
   if(show)for(const d of [-1,1])for(const s of [-1,1])rod([-3,0,0],[2.98,d*H/2,s*H*.31],.019,0xff9e28,.88,.27)
   tag(read(0),x,h*.5+.457,0,blue);tag(read(1),3,H*.5+.456,0)
 },
 pinhole(){
   const x=-q.u/16,y=q.v/16,h=q.h/7,H=h*y/-x
   const span=max(1.5,H+.187),low=-span-.584
   rail(low,8.317)
   seat(0,low,-1.582)
   fab('slide',0,0,0,1,1.043,1)
   for(const side of [-1,1]){
     box(0,side*.826,0,.083,1.519,1.84,0x243952,1,false)
     box(0,0,side*.501,.083,.139,.844,0x243952,1,false)
     ring(.049*side,0,0,.095,0xffde89,'x',true)
   }
   const pane=used
   seat(y,low,-span)
   fab('slide',y,0,0,1,span/1.50,1)
   box(y,0,0,.055,2*span,1.839,0xb6daef,.676,false)
   arrow([y-.087,0,0],[y-.087,-H,0],R,.066)
   zone(pane,horiz('v',1/16))
   const object=used;seat(x,low,0)
   cyl(x,-.03,0,.158,.074,D)
   arrow([x,0,0],[x,h,0],B,.082);zone(object,horiz('u',-1/16))
   if(show){
     rod([x,h,0],[y,-H,0],.018,O,1,.24);rod([x,0,0],[y,0,0],.015,0xffb839)
     rod([x,h,0],[y,-H,0],.057,O,.163,.38)
   }
   tag(read(0),x,h+.417,0,blue);tag(read(1),y,-H-.418,0,orange)
 },
 reflection(){optics(false)},
 refraction(){optics(true)},
 mirror(){
   const x=.064*q.u,h=q.h*.084
   support(0,0,0,2*x+1.485,2.742,.221)
   box(0,1.365,0,.048,2.587,2.064,0x93d4e6,.361,false)
   fab('slide',0,1.365,0,1.265,.863,1.156)
   for(let i of [-1,1]){
     const start=used
     const col=i<0?O:B,k=i<0?1:.515
     cyl(i*x,.074,0,.226,.139,D,'y',k)
     cyl(i*x,.141,0,.217,.046,col,'y',k)
     arrow([i*x,.154,0],[i*x,h+.154,0],col,.097,k)
     for(let j=0;j<3;j++)ring(i*x,.197+j*.056,0,.098,W,'y',true,k)
     zone(start,horiz('u',i*.064))
     box(0,.093,i*1.031,.521,.203,.291,D)
     if(show){
       rod([0,.044,.491],[i*x,.044,.491],.016,col)
       for(let j=0;j<=q.u;j+=5)box(i*j*.064,.041,.491,.018,.039,j%10===0?.246:.115,D)
       rod([-x,h+.154,0],[0,1.226*i*.639+1.393,0],.014,0xff9d19,.937,.08)
       dashed([0,1.226*i*.639+1.393,0],[x,h+.154,0],11,M,.012)
     }
   }
   if(show)dashed([-x,h+.154,0],[x,h+.154,0],10,L)
   tag('物体 '+q.u+' cm',-x,h+.681,0,orange);tag('虚像 '+q.u+' cm',x,h+.681,0,blue)
 },
 lens(){
   dragAnchors.length=0
   const {f,u}=q,k=.068,x=-u*k,h=.468,inv=1/f-1/u
   // The same world scale applies to u, f and v. A virtual image is the
   // intersection of the backward extensions, even close to the focal point.
   const image=Math.abs(inv)>.00001?k/inv:null
   const top=image===null?0:h*image/x
   const left=min(-3.81,(image??0)-.439),right=max(3.81,(image??0)+.439)
   const low=min(-1.806,top<0?top-.548:-1.806)
   rail(low,max(8.112,min(11.42,right-left+.582)),(left+right)*.5)
   seat(0,low,-1.066)
   const lens=ball(0,0,0,1.12,C,.333)
   lens.scale.set(.165,.942,.942)
   const frame=fab('lensRing',0,0,0)
   bind(frame,vert('f',.098))
   rod([left,0,0],[right,0,0],.012,L)
   const piece=used
   seat(x,low,-.032)
   cyl(x,-.025,0,.111,.064,O)
   zone(piece,horiz('u',-k))
   for(const i of [-1,1]){
     const begin=used
     dragAnchors.push(ball(i*k*f,0,0,.079,D))
     cyl(i*k*f,0,.005,.015,.281,0x286986)
     print('F',i*k*f,.264,0,.162,.194,'#26496c')
     zone(begin,horiz('f',i*k))
   }
   if(show){
     const end=image>0?image+min(.575,abs(x)*.449/h):min(right,abs(x)*1.345/h,k*f*(1+1.405/h))
     rod([x,h,0],[0,h,0],.019,0xf09a12,1,.079)
     rod([0,h,0],[end,h*(1-end/(k*f)),0],.019,0xf09a12,1,.079)
     rod([x,h,0],[end,h*end/x,0],.018,R,1,.085)
     if(image<0){
       const steps=Math.ceil(abs(image)*3.24)+5
       dashed([image,top,0],[0,h,0],steps,0xde8512,.018)
       dashed([image,top,0],[x,h,0],steps,R,.016)
     }
   }
   arrow([x,0,.017],[x,h,.017],O,.055);zone(used-2,horiz('u',-k))
   dragAnchors.push(pool[used-1],pool[used-2])
   if(image!==null)arrow([image,0,.02],[image,top,.02],B,min(.057,abs(top)*.204),image<0?.737:1)
   tag('物距 '+u+' cm',min(x,-1.076),-.481,.042,orange)
   tag(String(v(1)),image===null?1.717:image>0?max(1.148,image):min(-1.285,image),image===null?.763:top+(image<0?.329:-.347),.02,blue)
 },
 vision(){
   const d=1000/(q.eye+q.lens)*.154,retina=154/60
   fab('eyeCup',1.405,0,-.096,1,1,.828)
   for(const [r,c,w] of [[1.268,0xe0c9ae,.031],[1.205,0x983621,.021],[retina-1.405,0xe89949,.034]]){
      curve(40,u=>[1.405+r*cos((u-.5)*1.173),r*sin((u-.5)*1.173),-.052],w,c)
   }
   if(show){
     tag('视网膜',2.802,.981,.078,mint)
     rod([retina-.059,.237,.042],[2.837,.783,.042],.011,A)
   }
   const gut=ball(1.405,0,-.101,1.123,0x99dcf4,.156)
   gut.scale.z=.862
   // Front cornea, ciliary fibres, crystalline lens and retina are separate
   // layers, with the thin-lens principal plane at x=0 in this teaching model.
   const start=used
   const thickness=.17+(q.eye-60)*.011
   ball(0,0,0,.81,0x1fa3ce,.52).scale.set(thickness,.933,.933)
   for(let h of [-1,1]){
     rod([.06,.704*h,.015],[.336,.629*h,.015],.026,0xb04e2e)
     rod([.085,.619*h,.028],[.31,.612*h,.013],.018,0xb66741)
     rod([.046,.678*h,.006],[.26,.707*h,.046],.013,0xb04e2e)
   }
   curve(44,u=>[-.275+.497*(2*u-1)**2,.981*(2*u-1),.024],.027,0x88bdcf,.833)
   zone(start,vert('eye',.184))
   if(q.lens!==0){
     const off=used
     // Vary edge versus centre thickness. The frame stays on the same axis.
     const profile=Array.from({length:61},(_,j)=>{
        const r=(j<=30?j:60-j)/30
        return new T.Vector2(r*1.014,(j<=30?-1:1)*(.046+.119*abs(q.lens)/5*(q.lens>0?1-r**2:r**2)))
     })
     const name='corrector'+q.lens
     if(!geos[name])geos[name]=new T.LatheGeometry(profile,54)
     const glass=part(name,0x3aaef9,[-1.14,0,0],[1,1,1],.519)
     glass.rotation.z=PI/2
     ring(-1.14,0,0,1.015,0x1e6eb5,'x')
     for(let sign of [-1,1])curve(40,u=>[-1.14+sign*(.046+.119*abs(q.lens)/5*(q.lens>0?1-(u*2-1)**2:(u*2-1)**2)),(u*2-1)*1.014,.04],.018,0x3c89d0)
     zone(off,vert('lens',.219))
   }
   if(show)for(let i=-2;i<=2;i++){
     const h=.281*i;rod([-3.137,h,.14],[0,h,.14],.018,0xef9424,1,.232)
     rod([0,h,.14],[d,0,.14],.022,0xf79827,1,.293)
     if(d<retina)rod([d,0,.14],[retina,h*(1-retina/d),.14],.012,0xf29a29,.866)
   }
   if(show){
     ball(d,0,.14,.074,q.eye+q.lens===60?G:R,1,.24);bind(pool[used-1],horiz('eye',-.043))
     ball(d,0,.14,.173,q.eye+q.lens===60?G:R,.193,.322);bind(pool[used-1],horiz('eye',-.043))
   }
   tag(q.lens===0?read(0):q.lens>0?'凸透镜  +'+q.lens+' D':'凹透镜  '+q.lens+' D',-1.327,1.508,0,blue)
   tag(read(1),1.508,-1.681,0)
 },
 prism(){
   const half=q.a*rad/2,tan=Math.tan(half),h=2.48,w=tan*h;
   // Triangular cross-section, apex up.
   const tri=part('tri',0x7cb9f9,[0,0,0],[w/.8660254,1.098,h/1.5],.255);
   tri.rotation.set(-PI/2,0,0);bind(tri,horiz('a',.11),toggle('mat'));
   const top=h*2/3,bottom=-h/3,x0=-1*tan,y0=top-1;
   for(const z of [-.549,.549])for(const i of [-1,1])rod([0,top,z],[i*w,bottom,z],.016,A,.7);
   for(const z of [-.549,.549])rod([-w,bottom,z],[w,bottom,z],.016,A,.7);
   for(const x of [-w,0,w])rod([x,x?bottom:top,-.549],[x,x?bottom:top,.549],.016,A,.7);
   support(0,bottom-.082,0,2*w+.406,1.712,.249)
   box(0,bottom-.042,0,2*w+.157,.092,1.357,D)
   for(const sign of [-1,1])box(sign*(w+.004),bottom+.02,0,.114,.162,1.154,L)
   const light=used
   support(-3.142,bottom-.057,0,1.22,1.164,.244)
   seat(-3.142,bottom+.024,y0-.196)
   illuminator(-2.79,y0,0,.946)
   zone(light,null,toggle('mat'))
   rod([-2.79,y0,0],[x0,y0,0],.087,0xffca5a,.212,.322)
   rod([-2.79,y0,0],[x0,y0,0],.054,0xe7e8ff,1,.568)
   const colors=[0xee3645,O,0xf2bb18,G,C,B,V];
   colors.forEach((clr,i)=>{
      let n=1.5+i*(q.mat?.06:.02)/6,a=half-Math.asin(sin(half)/n),theta=Math.asin(n*sin(half+a))-half;
      let x=x0+2*tan/(1-Math.tan(a)*tan),y=y0-(x-x0)*Math.tan(a);
      rod([x0,y0,0],[x,y,0],.016,clr,1,.18);rod([x,y,0],[3.363,y-(3.363-x)*Math.tan(theta),0],.024,clr,1,.26);
   });
   tag(read(0),2.68,.291,.036,orange);tag(read(1),2.292,-2.766,.036,blue)
 },
 doubleSlit(){
   let dx=q.d,dist=q.L*1.6,c=waveColor(q.w),x=-1.28;
   const w=min(1.54,max(.135,val(0)*.181));
   rail(-2.588,6.16,-.362)
   seat(-2.784,-2.588,-.155)
   illuminator(-2.438,0,0,.917)
   seat(x,-2.588,-1.686);fab('slide',x,0,0,.996,1.091,.861)
   const shutter=used;box(x,0,0,.086,dx-.06,1.53,D,1,false);
   for(let i of [-1,1])box(x,i*(.822+dx/4+.03),0,.086,1.64-dx/2-.074,1.53,D);
   for(let i of [-1,1])rod([x-1.167,i*dx/2,0],[x,i*dx/2,0],.023,c);
   zone(shutter,vert('d',3));const screen=used;
   seat(x+dist,-2.588,-2.216)
   fab('slide',x+dist,0,0,1,1.409,1.091)
   box(x+dist,0,0,.081,4.24,1.97,D);
   for(let j=-Math.floor(2/w);j<=Math.floor(2/w);j++){
     let y=j*w;box(x+dist-.051,y,0,.023,w*.248,1.827,c);
     box(x+dist-.065,y,0,.017,w*.624,1.827,c,.28);
     box(x+dist-.058,y,.977,.028,w*.248,.041,c);
   }
   zone(screen,horiz('L',1.6));
   for(let i of [-1,1])for(const h of [-w,0,w])rod([x,i*dx/2,0],[x+dist-.053,h,0],.011,c,.48,.14);
   tag(read(0),x+dist,2.69,0)
 },


 thermometer(){
    const h=(q.temp+20)/120*3.857,top=-1.836+h
    fab('celsius',0,0,0)
    print('°C',.297,2.34,.166,.331,.227)
    cyl(-.363,.11,.219,.114,4.155,C,'y',.197)
    cyl(-.363,-1.93+(h+.094)/2,.218,.066,h+.094,0xe13429)
    ball(-.363,-2.052,.22,.212,R)
    rod([-.391,-1.876,.278],[-.391,top,.278],.009,0xffc797)
    ball(-.363,-2.052,.22,.253,0xaad7fe,.246)
    for(let u=-20;u<=100;u+=q.div){
      let y=-1.836+(u+20)*3.857/120
      const major=u%10===0
      box(major?-.05:-.112,y,.146,major?.328:u%5===0?.272:.164,major?.016:.009,.016,u===0?B:D,1,false)
      if(major)print(String(u),.343,y,.151,.435,.206,u===0?blue:ink)
    }
    zone(0,vert('temp',3.857/120))
    if(show){
      const y=bound(top,-1.387,1.334),x=2.473
      rod([-.297,top,.327],[.921,top,.327],.013,R)
      rod([.921,top,.327],[x-.817,y,.189],.014,R)
      fab('thermoLoupe',x,y,.021,1.207)
      const low=bound((Math.floor(q.temp/(2*q.div))*2-4)*q.div,-20,100-8*q.div)
      const p0=y-.765,reading=p0+(q.temp-low)*.19125/q.div
      box(x-.475,y,.211,.237,1.827,.031,0xb4d2e5)
      box(x-.475,(p0-.13+reading)/2,.247,.153,reading-p0+.13,.029,R,1,false)
      for(let i=0;i<=8;i++){
         let n=low+i*q.div,v=p0+.19125*i
         box(x-.092,v,.222,n%5===0?.43:.237,.015,.019,D,1,false)
         if(i%2===0)print(String(n),x+.503,v,.226,.466,.226,ink)
      }
      rod([x-.603,reading,.28],[x+.125,reading,.28],.017,R)
      arrow([x+.971,reading,.284],[x+.767,reading,.284],R,.025)
      tag(read(0),x,y+1.674,.186,orange)
      tag(read(2),x,y-1.638,.174,ink)
    }
 },
 melting(){heating(true)},boiling(){heating(false)},
 thermalMix(){
   const c=a=>mixed(0x29addd,0xff6033,bound((a-5)/85))
   for(let i of [1,2]){
      const x=i===1?-2.643:2.643,start=used
      weighing(x,0,0,.704,q['m'+i]+' g')
      const y=beaker(x,0,0,.737,2.424,q['m'+i]/485,c(q['t'+i]),.692)
      zone(start,vert('m'+i,2.424/485))
      const sensor=used
      probe(x+.17,.176,-.096,1.758,q['t'+i]+'°')
      arrow([x*.721,1.71,.14],[x*.444,1.71,.14],i===1?O:B,.057)
      zone(sensor,vert('t'+i,.051))
      tag((i===1?'热水  ':'冷水  ')+q['t'+i]+' ℃',x,4.024,.073,i===1?orange:blue)
   }
   weighing(0,.109,0,.902,(q.m1+q.m2)+' g')
   beaker(0,.109,0,.995,2.652,(q.m1+q.m2)/915,c(val(0)),.688)
   tag(read(0),0,3.339,0,mint)
 },
 heat(){
   for(const [i,x] of [[0,-1.49],[1,1.49]]){
     const start=used
     hotplate(x,0,.902,q.q+' kJ',q.q/12);zone(start,horiz('q',.184))
     const jar=used
     beaker(x,.034,0,.941,2.731,(i?q.oil*1.136:q.water)*1.871,i?Y:C,.676)
     probe(x+.163,.215,-.091,1.955,'+'+v(i)+'°')
     zone(jar,vert(i?'oil':'water',2.731*1.871*(i?1.136:1)))
     tag(read(i),x,4.439,0,i?orange:blue)
   }
 },
 conduction(){
   let n=28,d=.139+sqrt(q.area)*.133,x=q.len*.124
   for(let j=0;j<n;j++){
     const c=mixed([0xc0834c,L,0x8493a6][q.mat],0xf45131,show?(1-j/n)*(q.hot-20)/81:0)
     cyl((j+.5)*x/n-x/2,0,0,d,x/n+.001,c,'x')
   }
   zone(0,horiz('len',.062),cycle('mat',3))
   for(let i of [-1,1]){
     const ix=i*(x/2+.526),start=used
     const housing=fab('heatSink',ix,0,0)
     if(i===1)housing.rotation.y=PI
     cyl(ix,.874,0,.215,.098,i<0?R:B)
     print((i<0?q.hot:20)+' °C',ix,0,.892,.666,.246,i<0?'#ffbe7a':'#84e9ff')
     cyl(i*(x/2-.018),0,0,d+.026,.085,i<0?R:B,'x')
     zone(start,i<0?vert('hot',.034):horiz('len',.062))
   }
   if(show){
     for(let s=1;s<=3;s++){
       const X=x*(s/4-.5),c=mixed(B,R,(1-s/4)*(q.hot-20)/80)
       ring(X,0,0,d+.009,0xccd9e8,'x',true)
       if(x>2.65||s===2){
         rod([X,-d,0],[X,-.793,0],.011,M)
         print(fix(20+(q.hot-20)*(1-s/4),1)+'°',X,-.972,.028,min(.613,x*.239),.227,'#133e63')
       }
     }
     arrow([-x/2,.764,0],[x/2,.764,0],O,.044)
   }
   tag(read(2),0,-1.483,0);tag(read(0),0,1.457,0)
 },
 molecule(){
   const s=val(1)
   box(0,0,0,5.59,3.49,2.96,C,.081,false)
   for(const k of [-1,1])for(let i of [-1,1]){
     box(k*2.8,i*1.75,0,.062,.062,2.96,L)
     box(0,k*1.75,i*1.48,5.6,.068,.068,M)
     box(k*2.8,0,i*1.48,.062,3.5,.062,L)
     for(const j of [-1,1])fab('cageCorner',k*2.8,i*1.75,j*1.48)
   }
   support(0,-1.886,0,6.124,3.461,.267)
   const bounce=(v,size)=>size*(1-4*abs(wrap(v/(4*size))-.5))
   for(let j=0;j<q.n;j++){
      let a=j*2.4,b=j*3.745,r=.103*Math.cbrt(q.mass),v=t*s*1.872
      const trajectory=u=>[bounce(u*cos(a)*cos(b)+.58*j,2.77-r),bounce(u*sin(a)+1.8*j,1.724-r),bounce(u*cos(a)*sin(b)+1.24*j,1.44-r)]
      const marked=j%7===0
      ball(...trajectory(v),r,marked?O:B)
      if(show&&marked&&t>.042)curve(19,k=>trajectory(v-min(.383*s,v)*(1-k)),.019,0xf6a43c,.688)
   }
   zone(0,vert('temp',.0054),s=>({mass:s.mass===4?1:s.mass*2}))
   tag(read(1),0,2.319,0)
 },
 fuel(){
    const eta=q.eta/100
    const machine=fab('diesel',0,0,0,1)
    bind(machine,vert('eta',.046))
    // The widths of the two outgoing bands sum to the input width.
    const ribbon=(x1,x2,y,width,c,key)=>{
      const dir=Math.sign(x2-x1),start=used
      box((x1+x2-.386*dir)/2,y,0,abs(x2-x1)-.35,width,.192,c,1,false)
      if(!geos.ribbonTip){
        const tri=new T.Shape()
        tri.moveTo(0,-.5);tri.lineTo(1,0);tri.lineTo(0,.5);tri.closePath()
        geos.ribbonTip=new T.ExtrudeGeometry(tri,{depth:1,bevelEnabled:false})
      }
      part('ribbonTip',c,[x2-.414*dir,y,-.106],[.414*dir,width+.16,.212])
      zone(start,key==='eta'?vert(key,.046):horiz('kg',.459))
    }
    ribbon(-4.298,-1.413,-.126,1.316,0xe8a029,'kg')
    ribbon(1.319,4.294,.819,1.316*eta,A,'eta')
    ribbon(1.319,4.294,-.899,1.316*(1-eta),O,'eta')
    tag('总热量  '+v(0)+' MJ',-2.972,.926,0)
    tag('有用功  '+v(1)+' MJ',2.701,1.609,0,mint)
    tag('损失  '+v(2)+' MJ',2.758,-1.984,0,orange)
 },
 gasLaw(){gas()},gasIso(){gas()},firstLaw(){gas()},
 ohm(){network()},circuit(){network()},rheostat(){network()},lamp(){network()},internal(){network()},voltammetry(){network()},
 joule(){
   support(0,-.082,0,5.921,2.892,.224)
   for(let i=0;i<2;i++){
     const x=i===0?-1.498:1.498,h=val(i)/3600,r=i?q.r2:q.r1
     const start=used
     fab('sampleTray',x,.036,0,.977)
     beaker(x,.056,0,.977,2.546,.711,mixed(0x3bbfe4,0xff6631,h),.523)
     fab('cell',x,2.594,0,.927,.672,.927)
     const N=3+r/5
     const wire=curve(24*N,u=>[x+.437*cos((2*N+1)*PI*u),.353+.963*u,.437*sin((2*N+1)*PI*u)],.039,mixed(0x96431a,0xe63c22,h))
     for(let j of [-1,1]){
       const from=j>0?.352:1.314
       rod([x+j*.437,from,0],[x+j*.437,2.878,0],.04,M)
     }
     probe(x,.232,-.051,1.88,show?fix(20+val(i)/100,1)+'°':'—')
     const drag=vert(i?'r2':'r1',.136)
     zone(start,drag);bind(wire,drag)
     tag(read(i),x,4.253,0)
     print(r+' Ω',x,-.196,1.477,.795,.242,'#ffffff','#214968')
   }
   const cable=curve(42,u=>[-1.047+2.094*u,2.915+.294*sin(PI*u),.067*sin(PI*u)],.048,0xb85837)
   bind(cable,vert('i',.539))
   // Both calorimeters are in series on this constant-current feed.
   for(let j of [-1,1]){
     const col=j<0?0xc74829:D
     curve(45,u=>[j*(1.953+.624*sin(PI*u)-1.687*u**3),2.935*(1-u*u)+.834*sin(2*PI*u),-1.369*u],.043,col)
   }
   rod([-.312,-.006,-1.369],[.312,-.006,-1.369],.043,M)
   tag(q.i+' A',0,3.622,0,blue)
 },
 compass(){
   const k=.01141
   const bed=fab('magneticBench',0,0,0)
   bed.userData.pick=(_,h)=>{
     const a=group.worldToLocal(h.point.clone())
     const theta=Math.atan2(a.y/129,a.x/270)/rad
     commit({angle:(theta+360)%360})
   }
   for(let i=0;i<12;i++){
     const theta=i*PI/6
     print(i*30+'°',3.466*cos(theta),1.944*sin(theta),-.284,.461,.201,ink)
   }
   if(show){
     // Two-pole approximation, in the same coordinates and aspect ratio as
     // the needle calculator. Integrate up to the mid-plane, then mirror.
     for(const angle of [32,48,62,74,85]){
       let x=-142+4*cos(angle*rad),y=4*sin(angle*rad),line=[]
       while(x<0&&line.length<600){
         line.push([x*k,y*k])
         const a=Math.hypot(x+142,y)**3,b=Math.hypot(x-142,y)**3
         const vx=(x+142)/a-(x-142)/b,vy=y/a-y/b,h=2/Math.hypot(vx,vy)
         x+=vx*h;y+=vy*h
       }
       for(const j of [-1,1]){
         const points=[...line,[0,y*k],...line.slice().reverse().map(([a,b])=>[-a,b])]
         const N=points.length-1
         curve(N,u=>{const [px,py]=points[Math.round(u*N)];return [px,py*j,-.063]},.012,0x5785ae,.853)
         const dir=q.flip?-1:1
         rod([-.121*dir,y*k*j,-.055],[.133*dir,y*k*j,-.055],.069,0x3274b8,1,0,true)
       }
     }
   }
   for(let j of [-1,1]){
     const north=(q.flip?1:-1)===j
     box(j*.833,0,0,1.673,.664,.471,north?R:B)
     box(j*1.625,0,0,.128,.699,.503,north?0xbf3629:0x144aac)
     print(north?'N':'S',j*1.228,0,.246,.388,.418)
     box(j*.207,0,.003,.034,.67,.471,0xf2f6fc)
   }
   zone(1,null,toggle('flip'))
   const start=used,x=270*k*cos(q.angle*rad),y=129*k*sin(q.angle*rad),a=val(1)*rad
   fab('direction',x,y,.342)
   fab('needle',x,y,.474).rotation.z=a
   zone(start,(s,dx,dy)=>({angle:(360+Math.atan2((y+dy)/129,(x+dx)/270)/rad)%360}))
   tag(read(1),0,-2.967,0)
 },
 solenoid(){
   support(0,-1.481,0,6.318,2.537,.232)
   const start=used
   for(const i of [-1,1]){
      const reel=fab('solenoidEnd',2.067*i,0,0)
      if(i<0)reel.rotation.y=PI
      box(i*2.067,-1.091,0,.316,.8,.879,0x425d74)
      box(i*2.067,-1.357,0,.847,.263,1.454,0x24466a)
      fab('terminal',i*2.594,-1.432,.756,1.122)
      cyl(i*2.594,-1.199,.756,.121,.151,i*(q.rev?-1:1)<0?R:B)
   }
   cyl(0,0,0,.687,4.178,0xaed7ec,'x',.205)
   if(q.core){
      cyl(0,0,0,.641,4.633,L,'x')
      for(const i of [-1,1]){
        cyl(2.316*i,0,0,.596,.034,M,'x')
        for(let j=1;j<5;j++)ring(i*2.341,0,0,.119*j,0xa2bccb,'x')
      }
   }
   zone(start,null,toggle('core'))
   const n=Math.round(q.n/20)
   const winding=curve(n*24,u=>[-2+4*u,.753*cos(2*PI*n*u),.753*sin(2*PI*n*u)],.063,0xd77128)
   bind(winding,vert('i',.758),toggle('rev'))
   for(const i of [-1,1])curve(41,u=>[i*(2+.591*sin(u*PI/2)),.752-1.878*u,.756*u],.051,0xba652c)
   if(q.i&&show){
      arrow([q.rev?2.549:-2.549,1.284,0],[q.rev?-2.549:2.549,1.284,0],B,.032+q.i*.009)
      const d=q.rev?1:-1
      for(const j of [-1,1])arrow([j*.934,-d*.279,.812],[j*.934,d*.282,.812],Y,.036)
   }
   tag(String(v(0)),-2.895,.136,0,q.rev?orange:blue)
   tag(String(v(1)),2.895,.136,0,q.rev?blue:orange)
   tag(read(2),0,-2.253,0)
 },
 motor(){
   const d=q.l*.061,a=(q.rev?1:-1)*t*45*rad,c=cos(a),s=sin(a)
   for(let k of [-1,1]){
     const start=used
     fab('magnetShoe',2.351*k,0,0).rotation.y=k>0?PI:0
     box(2.289*k,0,0,1.111,2.086,2.031,k<0?R:B)
     print(k<0?'N':'S',k*2.308,.041,1.026,.738,.701)
     zone(start,vert('b',1.652))
   }
   support(0,-1.667,0,6.561,max(3.536,2*d+1.487),.236)
   const anchor=used
   cyl(0,0,0,.088,2*d+1.332,M,'z')
   fab('generatorAxle',0,0,-d-.339)
   fab('collector',0,0,d+.307).rotation.z=a+PI*.5
   fab('coilArmature',0,0,0,1,1,max(1,d/.41)).rotation.z=a
   function point(x,y,z){return [x*c-y*s,x*s+y*c,z]}
   for(let side of [-1,1]){
      // Two active sides parallel to the shaft form one turn. Mark the
      // instantaneous current with a dot (toward viewer) or a cross.
      rod(point(side,0,-d),point(side,0,d),.078,0xde762c)
      rod(point(0,0,-d),point(side,0,-d),.062,0xdf8a3f)
      rod(point(.232*side,0,d+.119),point(side,0,d),.061,0xdf8a3f)
      for(let j of [-1,1])ball(side*c,side*s,j*d,.079,0xe9a153)
      fab('brushArm',side*.382,0,d+.262)
      rod([side*.387,-1.492,d+.262],[side*1.289,-1.493,d+.262],.046,side===1?B:R)
      if(show&&abs(c)>.019){
        const sign=(q.rev?1:-1)*side*Math.sign(c)
        const k=used
        arrow([side*c,side*s,d+.145],[side*c,side*s+sign*(.443+.851*val(1)),d+.145],A,.041)
        onTop(k)
        print(sign>0?'⊙':'⊗',side*c,side*s,d+.221,.326,.326,ink,'#fff8e5').material.depthTest=false
      }
   }
   zone(anchor,vert('i',.669),toggle('rev'))
   tag(read(1),0,-2.377,.293)
   tag('转角  '+v(0)+'°',0,1.941,.336,blue)
 },
 induction(){
   const x=-2.443+(q.rev?4-3*time:1+3*time)*1.184
   fab('circuitBoard',0,0,0,.953,.961,1)
   box(0,0,-.265,5.531,2.613,.166,0xbaddf8,.402)
   if(show)box((x-2.443)/2,0,-.091,x+2.443,2.088,.041,0x30c5bc,.231,false)
   for(const k of [-1,1]){
     rod([-2.58,k*1.044,.03],[2.613,k*1.044,.03],.081,0x9eb4c6)
     for(let i of [-1,1])fab('socket',i<0?-2.443:2.564,k*1.044,0)
     rod([-2.443,k*.588,.023],[-2.443,k*1.044,.023],.056,0x936039)
   }
   const first=used
   fab('ohmic',-2.443,0,.027,.889).rotation.z=PI/2
   cyl(-2.443,0,.027,.193,.604,0xda6d1a)
   print(q.r+' Ω',-2.443,.013,.242,.374,.222)
   zone(first,vert('r',.186))
   bind(fab('crossBar',x,0,.212),horiz('v',.216),toggle('rev'))
   for(let u=-2;u<=2;u++)for(let j of [-.435,.435]){
     for(let i of [-1,1])rod([u-.077,j-.077*i,-.043],[u+.077,j+.077*i,-.043],.015,B)
   }
   arrow([x,1.473,.175],[x+(q.rev?-1:1)*.687,1.473,.175],R)
   tag(read(0),0,-1.761,0);tag(read(2),-.418,1.854,0)
 },
 coulomb(){
   const d=.097*q.r,unlike=q.q2%2
   const q2=[2,-2,4,-4][q.q2]
   for(let i of [-1,1]){
      const charge=i===1?q2:q.q1,r=.236+.081*Math.cbrt(abs(charge))
      const start=used
      fab('chargePost',i*d,-1.186,0,1,1.038,1)
      fab(charge>0?'proton':'electron',i*d,0,0,r)
      zone(start,horiz('r',i*.097),i===1?s=>({q2:s.q2^1}):null)
      tag((charge>0?'+':'')+charge+' nC',i*d,.715,0,charge>0?orange:blue)
      if(show){
        const x=(unlike?-1:1)*i
        const force=unlike?min(d*.92,.697):.73
        arrow([i*d,-.61,.441],[i*d+x*force,-.61,.441],unlike?A:O,.042)
      }
   }
   if(show){
     for(let i of [-1,0,1]){
       const end=i===0?d-.394:min(d-.168,1.43-d)
       if(end>-d+.44)arrow([-d+.364,i*.172,.015],[end,i*min(.79,d*.68),.015],B,.021,.687)
     }
   }
   tag(read(1),0,-1.947,0)
 },
 capacitor(){
   const d=.257*q.d
   support(0,-1.946,0,5.628,3.613,.219)
   for(const z of [-.844,.844])rod([-2.331,-1.819,z],[2.333,-1.819,z],.063,L)
   for(let i of [-1,1]){
     const plate=used
     box(i*d,0,0,.097,2.753,2.611,0xabc1d3)
     box(i*(d+.046),0,0,.049,2.807,2.61,i<0?R:B)
     for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++){
       box(i*(d+.079),.852*j,.743*k,.023,.038,.284,W)
       if(i<0)box(i*(d+.079),.852*j,.743*k,.023,.284,.038,W)
     }
     for(let j of [-1,1]){
       box(i*d,-1.501,j*.843,.307,.394,.217,M)
       box(i*d,-1.767,j*.843,.424,.287,.346,D)
       cyl(i*d,j*1.38,0,.032,2.649,L,'z')
       cyl(i*d,0,j*1.31,.034,2.787,L)
     }
     fab('terminal',i*2.238,-1.923,.199,1.667)
     if(!q.free)curve(56,u=>[i*(d+(2.235-d)*u),-.713-.962*u+.303*sin(PI*u),.205],.035,i<0?R:B)
     zone(plate,horiz('d',i*.257))
   }
   if(q.er>1)bind(box(0,0,0,2*d-.114,2.74,2.535,C,.2+.039*q.er,false),vert('er',.377))
   if(show)for(let i=-1;i<=1;i++)arrow([-.84*d,i*.78,1.42],[.84*d,i*.78,1.42],O,.031)
   tag(read(0),0,-2.629,0);tag(read(1),0,1.979,0)
 },
 transformer(){
   fab('stack',0,0,0)
   bind(pool[0],null,s=>({a:s.b,b:s.a}))
   for(const i of [-1,1]){
     const key=i<0?'a':'b',turns=Math.round(q[key]/25)
     const g=curve(turns*24,u=>[i*1.763+.572*cos(u*2*PI*turns),-1.19+2.38*u,.572*sin(u*2*PI*turns)],.047,i<0?0xcd6923:0x097eb0)
     bind(g,vert(key,.004611),s=>({a:s.b,b:s.a}))
     for(let j of [-1,1]){
       const x=i*1.763+.572
       wireLead([x,1.186*j,0],[i*2.001+j*.289,-2.022,1.021],i<0?0xb55425:0x286caa,.033,.154)
     }
     tag(i<0?'原线圈 '+q.a+' 匝':'副线圈 '+q.b+' 匝',1.835*i,2.356,0)
   }
   tag(read(0),0,-2.857,0)
 },
 vTime(){
   support(0,0,0,6.263,1.378)
   const x=-1.83+(8*q.a+q.k*q.a*q.a/2)*.059,track=used
   car(x,.015,0,B,1.1)
   zone(track,horiz('a',.668))
   const V=8+q.k*q.a
   if(V)arrow([x,.904,0],[x+.091*V,.904,0],O)
   // Velocity and displacement share a single time cursor, including when
   // velocity becomes negative. The drawn ordinate has a fixed 0.068 scale.
   const x0=-2.245,h=1.898,pt=s=>[x0+s*.881,h+(8+q.k*s)*.068,-.503]
   const panel=used
   outlined(0,2.071,-.72,5.711,2.166,10,5)
   rod([x0,h-.796,-.564],[x0,h+1.309,-.564],.023,D)
   arrow([x0,h,-.563],[2.693,h,-.563],D,.024)
   for(let i=0;i<=5;i++){
    const u=x0+.881*i
    print(String(i),u,h-.143,-.462,.162,.202,'#264762')
    cyl(u,h+.034,-.55,.013,.067,D)
   }
   for(let i=-10;i<=15;i+=5)if(i)print(String(i),x0-.221,h+i*.068,-.465,.272,.202,'#264762')
   print('v (m/s)',x0+.268,h+1.137,-.449,.668,.212,'#264762')
   print('t (s)',2.541,h-.177,-.449,.364,.21,'#264762')
   rod(pt(0),pt(5),.032,B)
   const X=pt(q.a);ball(...X,.113,O)
   if(show){
    dashed([X[0],h,-.506],X,8,M)
    for(let j=0;j<30;j++){
     const a=q.a*(j+.5)/30,v=8+q.k*a
     box(x0+a*.881,h+v*.034,-.634,q.a*.0293,abs(v)*.068,.016,v>=0?B:O,.217,false)
    }
   }
   zone(panel,horiz('a',.881))
   tag(read(1),X[0],3.674,-.42,V<0?orange:blue)
 },
 resistance(){
   support(0,0,0,7.13,2.164)
   const a=-1.759,motion=vert('a',-.106),friction=horiz('k',-1.77)
   // The block slides to the right. Show contact pressure and opposing friction,
   // not a spurious equal pulling force as another result of changing μ.
   for(let j=0;j<14;j++)box(a-1.408+j*.212,.014,.753,.113,.013,.103,j%2===0?M:L)
   box(a,.017,.142,3.278,.034,1.199,0xe2be8f)
   const s=used
   fab('forceShoe',a,.034,.142)
   print('μ = '+fix(q.k,2),a,.427,.787,.958,.224,'#9ffbde')
   zone(s,motion,s=>({k:s.k>=.8?.1:+(s.k+.05).toFixed(2)}))
   monitor(1.699,.003,-.275,.815,0,vert('k',2.55))
   if(q.a){
    const j=used
    arrow([a,.871+q.a*.105,.144],[a,.866,.144],R,.053)
    zone(j,vert('a',.105))
    const i=used
    arrow([a,.156,.785],[a-q.a*q.k*.102,.156,.785],B,.044)
    zone(i,friction)
   }
   arrow([a+.378,.529,.131],[a+1.377,.529,.131],G,.038)
   print('v',a+1.328,.695,.139,.155,.168,'#148065')
   tag(read(1),a-.481,-.823,.66,blue)
   tag(read(0),a,1.189+q.a*.105,.146,orange)
 },
 impulsePlot(){
   support(0,0,0,6.366,2.237)
   const x=-1.951+q.a*2.612
   const tune=horiz('a',2.612),shiftI=vert('k',.083)
   fab('bufferGuide',-2.767,0,.32)
   bind(pool[used-1],shiftI)
   spring(-2.472,x-.117,.312,7,0x266cac).position.set(0,.714,.322)
   bind(tubes[nt-1],tune)
   bind(fab('bufferPiston',x,.714,.32),tune)
   bind(fab('loadBall',x+.759,.714,.32),tune,s=>({k:s.k>=20?2:s.k+2}))
   const st=used
   const F=q.k/q.a
   arrow([x+.759,1.397,.363],[x+.759+F*.018,1.397,.363],O,.052)
   zone(st,shiftI)
   monitor(.16,1.809,-.75,.934,1.937,tune)
   tag(read(1),2.213,1.695,.387,orange)
   tag('缓冲时间  '+v(0),x+.572,-.889,.637,blue)
 },
 elasticWave(){
   support(0,0,0,6.883,2.021)
   const x=q.a*.193,y=.518,z=.303
   const motion=horiz('a',.193),calibrate=vert('k',.023)
   bind(fab('bufferGuide',-3.088,0,z,.738,.725,.738),calibrate)
   spring(-2.867,x-.668,.269,8,0xc27c34).position.set(0,y,z)
   bind(tubes[nt-1],calibrate)
   const s=used
   fab('bufferPiston',x-.612,y,z,.762)
   fab('forceShoe',x,0,z,.656,1.121,.876)
   print(fix(q.a,1)+' cm',x,.437,.876,.698,.192,'#a9fcff')
   zone(s,motion,s=>({a:s.a===0?4:-s.a}))
   for(let j=-10;j<=10;j++)box(j*.193,.022,.878,j?.013:.046,.024,j%5?.081:.18,j?M:R)
   if(show){
    dashed([0,.044,.892],[0,1.576,.892],8,M)
    const h=used
    arrow([x,1.22,.319],[x-.196*q.k*q.a/100,1.22,.319],R,.046)
    zone(h,motion)
   }
   monitor(.16,1.706,-.662,.895,1.823,calibrate)
   tag(read(1),x,-.829,.433,orange)
 },
 beatsAir(){
   const x=-2.324+q.k/218;speaker(-3,0,0);const start=used;mic(x,0,0);
   zone(start,horiz('k',1/218));
   const fronts=used;for(let i=1;i<14;i++){
     let y=-2.54+i*.374;if(y>=x-.166)break;ring(y,0,0,.54+.062*i,mixed(C,R,(q.a+10)/50),'x')
   }
   zone(fronts,vert('a',.055));
   tag(read(0),0,1.58,0);tag(read(1),0,-1.632,0)
 },
 fiberLimit(){
   const core=used
   box(0,0,0,6,1.671,1.354,0x89d3f6,.384,false)
   for(let j of [-1,1])box(0,0,j*.677,5.984,1.661,.012,0xb7eafa,.146,false)
   zone(core,horiz('a',7));const skin=used
   for(let i of [-1,1]){
     box(0,i*.931,0,6,.184,1.392,0x285fb7,.378,false)
     box(0,i*1.021,.688,5.978,.028,.02,0x3b7ccb)
     box(0,i*.839,.684,5.979,.02,.02,0x4983a6)
     box(0,i*1.022,-.693,6,.029,.026,0x9bc5ed)
     fab('collar',i*3.139,0,0,1.326,1.21,.957)
   }
   zone(skin,horiz('k',10))
   const critical=Math.asin(q.k/q.a),width=1.68*Math.tan(critical)
   let start=[-3,-.84,0]
   for(let i=0;i<7;i++){
     let end=[-3+width*(i+1),i%2?-.84:.84,0]
     const last=end[0]>=3
     if(last)end=vec(start).lerp(vec(end),(3-start[0])/width).toArray()
     rod(start,end,.032,0xff8117,1,.219)
     rod(start,end,.087,0xff9719,.174,.348)
     if(last)break
     ball(...end,.071,0xf07708,1,.249)
     if(show){
       dashed([end[0],-1.166,0],[end[0],1.166,0],11,M,.012)
       if(i===0)curve(28,u=>[end[0]-.528*sin(u*critical),.84-.528*cos(u*critical),.037],.019,D)
     }
     start=end
   }
   tag('n₁  '+fix(q.a,2),-.738,.014,.775,blue)
   tag('n₂  '+fix(q.k,2),.913,1.409,0)
   tag(read(1),0,-1.711,0,orange)
 },
 malusLaw(){
   rail(-1.831,7.146)
   seat(-3.112,-1.831,-.173)
   illuminator(-2.795,0,0,.859)
   for(let i of [-1,1]){
     const start=used,a=i<0?0:q.a*rad
     seat(i,-1.831,-1.064)
     cyl(i,0,0,1.051,.071,0x367cd5,'x',.246)
     fab('lensRing',i,0,0).rotation.x=-a
     for(let j=-5;j<=5;j++){
       const off=j*.182
       const pt=k=>[i-.071,off*sin(a)+k*cos(a),off*cos(a)-k*sin(a)]
       const L=sqrt(1-off**2)
       rod(pt(L),pt(-L),j?.016:.033,j?B:0x033e76,j?.688:1)
     }
     for(let s of [-1,1])ball(i-.092,1.085*s*cos(a),-1.085*s*sin(a),.081,i<0?B:O)
     zone(start,i===1?vert('a',.014):vert('k',.026))
   }
   seat(3.024,-1.831,-.505)
   const target=used
   fab('lensRing',3.024,0,0,.794,.522,.522)
   cyl(3.045,0,0,.546,.097,0x334668,'x')
   cyl(2.982,0,0,.514,.033,0xf9bd3d,'x',val(1)/100,val(1)/100)
   zone(target,vert('a',.014))
   for(const [from,to,k] of [[-2.817,1,q.k/100],[1,2.981,val(1)/100]]){
     rod([from,0,0],[to,0,0],.075,0xff9b12,k,.342)
     rod([from,0,0],[to,0,0],.151,Y,k*.291,.542)
   }
   tag('偏振方向  0°',-1,1.627,0,blue)
   tag('夹角  '+q.a+'°',1,1.627,0,orange)
   tag(read(1),2.884,.93,0)
 },
 powerLines(){
   const power=100000,I=100/q.a,loss=q.k*I*I,sent=power-loss
   const adjust=vert('a',.113),link=horiz('k',.314),s=used
   fab('gridBase',0,0,0)
   fab('gridPlant',-1.231,-1.766,.108)
   fab('gridHome',.862,-1.775,.062)
   fab('gridCabin',1.989,-1.774,.036)
   fab('gridSolar',-3.681,-1.773,.129,.644,.841,.984)
   for(const i of [-1,1])fab('pylon',i*2.56,.023,0)
   zone(s,adjust,s=>({a:s.a>=30?5:min(30,s.a+5)}))
   const lead=mixed(0x155280,R,bound(loss/1540))
   for(let z of [-1.121,1.121]){
     bind(curve(71,u=>[-2.56+u*5.12,1.075-.474*sin(u*PI),z],.032,lead),link)
     bind(curve(36,u=>[-2.56+.967*u,1.07-1.738*u-.248*sin(u*PI),z+(.208*Math.sign(z)+.108-z)*u],.023,D),link)
     bind(curve(36,u=>[2.56-.522*u,1.07-1.891*u-.123*sin(u*PI),z+(.225*Math.sign(z)+.036-z)*u],.021,D),link)
   }
   bind(curve(60,u=>[-2.56+u*5.12,1.838-.215*sin(PI*u),0],.014,M),link)
   print('送达  '+fix(sent/1000,2)+' kW',0,-1.994,1.962,2.643,.341,'#9df4d1')
   if(show){
    for(let i=0;i<4;i++){
     const x=-1.681+i*.977
     arrow([x,1.11-.474*cos((x+.189)*PI/5.12),1.121],[x+.452,1.11-.474*cos((x+.285)*PI/5.12),1.121],lead,.046)
     zone(used-2,link)
    }
   }
   tag(read(0),-1.54,2.121,0,blue);tag(read(1),1.633,2.068,0,orange)
   tag('电流  '+fix(I,2)+' A',0,.047,1.041,mint)
 },
 bendingB(){
   const radius=q.a*.001/q.k,span=radius<=.1?.1:radius<=1?1:radius<=3?3:10,r=2.142*radius/span
   const field=vert('k',8.436),speed=horiz('a',.002142/(span*q.k))
   const start=used
   fab('fieldPlate',0,0,0)
   fab('particleSpool',0,0,0)
   print('B = '+fix(q.k,2)+' T     ×   向里',0,-2.551,.381,2.526,.287,'#b8f5dc')
   zone(start,field)
   const anchor=used
   curve(98,u=>[r*cos(u*2*PI),r*sin(u*2*PI),.022],.023,B)
   bind(tubes[nt-1],speed)
   fab('proton',r,0,.145,min(.167,r*.403))
   ball(0,0,.064,.036,A)
   if(show){
     arrow([r,0,.242],[r,.998,.242],B,.044)
     arrow([r,0,.227],[0,0,.227],R,min(.042,.139*r))
     print('v',r-.124,1.137,.237,.227,.261,blue)
     print('F',r/2,-.189,.237,.223,.258,'#ae2625','#eef6ff')
     rod([-1.116,-1.386,.072],[-.581,-1.386,.072],.021,D)
     for(let x of [-1.116,-.581])rod([x,-1.459,.071],[x,-1.313,.071],.015,D)
     print(span/4+' cm',-.848,-1.646,.096,1.027,.221,ink,'#e4f4fe')
   }
   zone(anchor,speed)
   tag(read(1),0,3.175,0)
   tag('速率  '+q.a+' km/s',0,-3.179,0,blue)
 },
 acSin(){
   const panel=scope(0,0,-.095,1,1.093)
   rod([-3,0,-.07],[3,0,-.07],.019,0x7b97aa)
   const wave=curve(267,u=>[-3+6*u,1.157*sin(PI*2*q.k*u*.05),0],.031,0x50dde7,1,.412)
   let x=-3+6*q.a/50,y=val(1)*.1157;ball(x,y,.071,.104,O);rod([x,0,.06],[x,y,.06],.017,O);zone(0,horiz('a',.12));bind(wave,horiz('a',.12))
   for(let i=0;i<=5;i++)print(''+i*10,-2.931+1.171*i,-1.463,.056,.293,.248,'#a2cfdf')
   print('u / V',-2.587,1.414,.034,.663,.269,'#a2cfdf')
   panel.controls((q.k-20)/80,q.a/50)
   tag(read(1),x,2.621,0)
 },
 emTravel(){
   const cycles=5*q.a/(300*q.k)
   const start=used
   for(const i of [-1,1])fab('radio',3.783*i,0,0)
   arrow([-3.493,0,0],[3.527,0,0],M,.026)
   for(let j of [0,1]){
     const wave=curve(max(142,Math.ceil(cycles*35)),u=>{
       const h=1.162*sin(PI*2*u*cycles)
       return [-3.158+6.316*u,j?0:h,j?h:0]
     },.037,j?O:B)
     bind(wave,horiz('a',.018))
   }
   if(show)for(let side of [-1,1]){
     const ext=side*3.16
     arrow([ext,-1.233,0],[ext,1.337,0],B,.019)
     arrow([ext,0,-1.354],[ext,0,1.379],O,.023)
     print('E',ext,1.547,.012,.222,.267,blue)
     print('B',ext,0,1.594,.227,.258,orange)
   }
   zone(start,horiz('k',7.54))
   tag(q.a+' MHz',0,1.737,0);tag(read(1),0,-1.822,0)
 },
 quantum(){
   const k=.4136*q.a-q.k,energy=max(0,k),lambda=3000/q.a
   const col=lambda<380?V:lambda>780?0xa53732:waveColor(lambda)
   fab('photoPad',0,-.566,0)
   box(0,-.601,0,4.648,.102,1.786,mixed(0xe9bd76,0x708e9f,(q.k-1.5)/3.5))
   print('W = '+q.k+' eV',0,-.931,1.197,1.717,.241,'#aefbf7')
   zone(0,horiz('k',.918))
   for(let i=-1;i<=1;i++){
     const x=i*1.504,start=used
     illuminator(x-.768,1.692,0,.811,-Math.atan2(2.223,.768))
     const beam=curve(136,u=>[x-.768+.768*u+.079*sin(PI*u*q.a),1.692-u*2.21,0],.024,col,1,.12)
     rod([x-.768,1.692,0],[x,-.519,0],.109,col,.156,.146)
     ball(x,-.509,0,.084,0xffd149,1,.149)
     const drag=vert('a',.184)
     zone(start,drag);bind(beam,drag)
     if(k>0){
       const y=.317+1.63*sqrt(energy/5.536)
       arrow([x,-.481,0],[x+.542,y,0],B,.028)
       fab('electron',x+.548,y+.127,0,.134)
     }
   }
   tag(q.a+' × 10¹⁴ Hz',-.725,2.751,0,blue)
   tag(k<0?'未达到截止频率':read(1),0,-1.83,0,k<0?orange:blue)
 },
 decayRate(){
   const frac=2**(-q.a/q.k),N=Math.round(100*frac)
   const base=fab('dotPlate',-1.985,0,0)
   const beads=batch(100,i=>[-1.985+(i%10-4.5)*.381,(Math.floor(i/10)-4.5)*.381,.058,.149,(i*47)%100<N?0x1166da:0xcad9e4])
   const slide=horiz('a',.171)
   bind(beads,slide);bind(base,slide)
   const x=.988,y=-1.236,w=3.143,h=2.658
   box(x+w/2,y+h/2,-.133,w+1.118,h+1.431,.232,0x315779)
   box(x+w/2,y+h/2,.003,w+1.023,h+1.315,.074,0xf5fbff)
   for(let i=0;i<=4;i++){
     const X=x+w*i/4,Y=y+h*i/4
     rod([x,Y,.074],[x+w,Y,.074],i?.009:.016,i?0xbed4e4:M)
     rod([X,y,.074],[X,y+h,.074],i?.009:.016,i?0xbed4e4:M)
     print(String(i*25),x-.254,Y,.077,.418,.218,ink)
     print(String(i*5),X,y-.249,.082,.318,.216,ink)
   }
   print('剩余 / %',x+.298,y+h+.361,.069,1.11,.246,ink)
   print('时间 / 年',x+w-.217,y-.547,.069,1.112,.224,ink)
   const decay=curve(93,u=>[x+u*w,y+h*2**(-20*u/q.k),.112],.033,0x107cb4)
   bind(decay,vert('k',.194))
   const X=x+q.a/20*w,Y=y+h*frac
   if(show){
     dashed([X,Y,.137],[X,y,.137],8,O,.013)
     dashed([X,Y,.137],[x,Y,.137],8,O,.013)
   }
   bind(ball(X,Y,.147,.112,O),horiz('a',w/20))
   tag('蓝色  '+N+' / 100',-1.985,2.543,0,blue)
   tag(read(1),2.421,2.543,0)
 },
 atomicLines(){
   const r=n=>.387+sqrt(n)*.535,cx=-1.83
   const E=i=>13.6*(1/(q.k*q.k)-1/(i*i)),nm=i=>1239.84198/E(i)
   const wavelength=nm(q.a),colour=wavelength<380?V:wavelength>780?R:waveColor(wavelength)
   fab('proton',cx,0,0,.254)
   for(let i=1;i<=q.a;i++){
     const main=i===q.a||i===q.k,low=i===q.k
     const orbit=ring(cx,0,0,r(i),low?B:main?0x3e759a:0x90adc6,'z',false,main?1:.345)
     if(main)bind(orbit,null,low?cycle('k',min(3,q.a-1),1):cycle('a',11,4))
   }
   const electron=fab('electron',cx+r(q.k),0,0,.141)
   bind(electron,null,cycle('k',3,1))
   const ghost=ball(cx+r(q.a),0,0,.098,L,.631)
   bind(ghost,null,cycle('a',11,4))
   arrow([cx,r(q.a),.074],[cx,r(q.k),.074],O,.038)
   curve(69,u=>[cx+r(q.k)+u*(.661-cx-r(q.k)),.19*sin(PI*9*u),.138],.029,colour,1,.193)
   const x=2.888,y=.073
   const meter=fab('spectralBox',x,y,0)
   bind(meter,null,cycle('a',11,4))
   const early=q.k===1&&q.a<4,lo=[0,90,350,800][q.k],step=early?1.5:[0,.4,6,50][q.k],hi=lo+step*24
   const axis=lambda=>x+3.733*((lambda-lo)/(hi-lo)-.5)
   for(let i=0;i<=6;i++)print(fix(lo+i*4*step,1),x+3.733*(i/6-.5),y-.789,.051,.454,.197,'#cfe4f8')
   print('λ / nm',x,y-1.062,.061,.693,.193,'#d5edff')
   print((q.k===1?'紫外':q.k===3?'红外':wavelength<380?'近紫外':'可见光')+'   '+fix(wavelength,1)+' nm',x,y+.874,.065,3.013,.291,'#e7faff')
   for(let i=early?2:4;i<=14;i++){
     const L=nm(i),X=axis(L),selected=i===q.a
     if(!selected&&!show)continue
     if(L<lo||L>hi)continue
     const c=q.k===1?0x9278ff:q.k===3?0xf36047:waveColor(L)
     const act=state=>({a:i})
     bind(box(X,y+.071,.047,selected?.051:.024,1.003,.029,c,selected?1:.579,false),null,act)
     if(selected){
       box(X,y+.073,.055,.141,1.013,.024,c,.223,false)
       arrow([X,y+.727,.092],[X,y+.504,.092],W,.019)
     }
   }
   tag('n = '+q.a+'  →  n = '+q.k,cx,r(q.a)+.487,0)
   tag(read(1),x,-1.828,0,blue)
 }
 };


 function waveColor(w){return w<471?V:w<495?B:w<521?C:w<571?G:w<590?Y:w<635?O:R}
 function speaker(x,y,z){
    fab('monitor',x,y,z).rotation.y=-.236
 }
 function mic(x,y,z){
    fab('mic',x,y,z,1.154)
 }
 function scope(x,y,z,w=1,h=1){
    const console=fab('scope',x,y,z,w,h,1)
    const controls=(upper,lower)=>{

      const pairs=id==='sound'?[
       ['freq',upper,'Hz',String(q.freq),false, .009],['amp',lower,'%',String(q.amp),true,.011]
      ]:id==='superpose'?[
       ['f',upper,'Hz',String(q.f),false,.012],['ph',lower,'°',String(q.ph),false, .013]
      ]:id==='waveSpeed'?[
       ['f',upper,'Hz',String(q.f),false,.013],['v',lower,'m/s',String(q.v),true,.028]
      ]:[
       ['k',upper,'Hz',String(q.k),false,.028],['a',lower,'ms',String(q.a),false,.046]
      ]
      pairs.forEach(([key,u,unit,value,vertical,pitch],j)=>{
        const c=j===0?B:O,k=j===0?1:-1
        const angle=2.88-4.17*bound(u),X=x+3.75*w,Y=y+k*.524*h
        const start=used
        cyl(X,Y,z+.037,.278*min(w,h),.087,c,'z')
        const marker=box(X+cos(angle)*.179*w,Y+sin(angle)*.179*h,z+.094,.147*w,.047*h,.021,W)
        marker.rotation.z=angle
        zone(start,vertical?vert(key,pitch):horiz(key,pitch))
        print(value+' '+unit,X,y+k*1.503*h,z+.045,.94*w,.255*h,'#162d4e','#e6f2fb')
      })
    }
    return {controls,console}
 }
 function rail(y,l=6.846,x=0){
    fab('opticRail',x,y,0,l/6.846,1,1)
 }
 function seat(x,low,high){
    fab('opticMount',x,low,0)
    if(high>low+.201)rod([x,low+.193,0],[x,high,0],.057,0xafc4da)
    if(high>low+.358)cyl(x,high-.045,0,.097,.109,D)
 }
 function illuminator(x,y,z,scale=1,a=0){
   const o=fab('rayBox',x-.417*scale*cos(a),y-.417*scale*sin(a),z,scale)
   o.rotation.z=a
   ball(x,y,z,.093*scale,0xffda59,1,.57)
   ball(x,y,z,.183*scale,0xffac42,.198,.74)
 }
 function optics(bend){
    const a=rad*(bend?q.angle:q.a),dir=q.side?-1:1
    const s=bend?sin(a)*[1,1.33,1.5][q.above]/[1,1.33,1.5][q.below]:0
    const p=[-dir*2.76*sin(a),2.76*cos(a),.106],reflected=!bend||s>1+1e-8
    const b=reflected?a:Math.asin(min(s,1)),sg=reflected?1:-1
    const end=[dir*2.766*sin(b),sg*2.766*cos(b),.106]
    if(show){
      fab(bend?'rose':'arcGuide',0,0,-.23,2.681,2.681,1)
      for(let m of bend?[1,-1]:[1]){
        for(let j=-80;j<=80;j+=20){
          const angle=j*rad
          print(String(abs(j)),sin(angle)*2.308,m*cos(angle)*2.308,-.109,.318,.196,'#1b385a')
        }
      }
      dashed([0,bend?-2.965:.023,-.04],[0,2.971,-.04],24,0x45617c,.014)
      const arc=(u,k,c,r,d=1)=>u>.004&&curve(48,v=>[d*r*sin(u*v),k*r*cos(u*v),.051],.027,c,1,.15)
      arc(a,1,O,.972,-dir);arc(b,sg,B,.845,dir)
    }
    if(bend){
      for(const i of [-1,1]){
        const mat=i<0?q.below:q.above
        const color=mat===1?C:mat===2?B:0xd9e7f0
        if(mat)box(0,i*1.471,-.137,6.22,2.936,.412,color,mat===1?.221:.269,false)
        box(0,i*1.465,-.436,6.294,2.977,.111,mat?color:0xf7fcff,mat?.614:1)
        for(const j of [-1,1])cyl(j*3.027,i*2.849,-.31,.056,.144,M,'z')
        print(['空气','水','玻璃'][mat],i>0?2.673:-2.673,i*2.595,.122,.727,.226,mat===2?'#084583':'#174868')
      }
      box(0,0,-.01,6.377,.035,.142,D)
    }else{
      box(0,-.085,0,6.262,.179,.739,0x6e8aa2)
      box(0,-.021,.017,6.301,.045,.783,0xccedf9)
      rail(-.193,6.63)
      for(const i of [-1,1])cyl(i*2.634,-.133,.357,.061,.14,D,'z')
    }
    const start=used
    illuminator(...p,.941,Math.atan2(-p[1],-p[0]))
    const delta=a<.001&&reflected?.039:0
    rod([p[0]-delta,p[1],p[2]],[-delta,0,p[2]],.034,0xf48016,1,.175)
    rod([p[0]-delta,p[1],p[2]],[-delta,0,p[2]],.093,0xf98419,.19,.326)
    rod([p[0]*.61-delta,p[1]*.61,p[2]],[p[0]*.503-delta,p[1]*.503,p[2]],.116,O,1,.08,true)
    zone(start,(s,dx,dy)=>{
      const rx=p[0]+dx,ry=max(.001,p[1]+dy)
      return bend?{angle:Math.atan2(max(0,-rx),ry)/rad}:{side:rx>0?1:0,a:Math.atan2(abs(rx),ry)/rad}
    },bend?state=>({above:state.below,below:state.above}):toggle('side'))
    rod([delta,0,.106],[end[0]+delta,end[1],end[2]],.036,B,1,.14)
    rod([delta,0,.106],[end[0]+delta,end[1],end[2]],.094,B,.195,.361)
    rod([end[0]*.484+delta,end[1]*.484,.106],[end[0]*.592+delta,end[1]*.592,.106],.117,B,1,.112,true)
    ball(0,0,.106,.084,Y,1,.2)
    tag(read(0),-dir*(a<34*rad?2.423:.982),a<34*rad?1.295:3.223,0,orange)
    tag(bend&&reflected?'全反射':read(1),dir*(b<34*rad?2.423:.982),sg*(b<34*rad?1.295:3.223),0,blue)
 }
 function hotplate(x,y,s,value,power){
    fab('stir',x,y,0,s)
    print(value,x,y-.409*s,1.554*s,.976*s,.231*s,'#a2fff5','#152f4c')
    for(let j=0;j<2;j++)ring(x,y+.018,-.044*s,(.827+j*.211)*s,0xff6719,'y',false,power*.914)
 }
 function heating(melt){
    const dry=!melt&&val(2)>=q.mass*1000-.001
    hotplate(0,0,1.092,q.power+' W',q.power/1500)
    zone(0,horiz('power',.0023))
    const glass=used
    const rem=bound(1-val(2)/1000/q.mass),h=q.mass*2.36+.076
    beaker(0,.038,0,1.155,2.71,h*(melt?1-rem:rem),C,.587)
    if(melt&&rem>.0001){
       for(let i of [-1,1])for(let j of [-1,1]){
         const side=Math.cbrt(rem*q.mass/.3)*.733
         const level=.152+max(side*.511,2.71*h*(1-rem)-side*.259)
         const ice=box(i*.452,level,j*.452,side,side,side,0xb7e8f7,.849)
         ice.rotation.y=.213*i*j
         ice.rotation.x=.103*j
         ice.rotation.z=.088*i
         for(let k=0;k<4;k++)ball(i*.452+.27*side*cos(k*3.42),level+.262*side*sin(k*2.397),j*.452+.274*side*sin(k*4.01),side*.049,0xffffff,.673)
       }
    }else if(!melt&&!dry&&val(1)>=99.945){
       for(let i=0;i<26;i++){
          let frac=wrap(.277*i+t*.848)
          ball(.867*cos(2.64*i),.134+frac*(2.654*h*rem),.668*sin(i*1.9),min(.026+.048*frac,.28*rem),0xeafdff,.765)
       }
       for(let i=0;i<7;i++){
          const f=wrap(t*.712+.338*i)
          curve(21,u=>[.664*sin(i*4.13)+.074*sin((f+u*.391)*PI*3),2.115+f*.929+u*.7,.455*cos(i*2.918)],.017,0x90bacc,sin(f*PI)*.591)
       }
    }
    zone(glass,vert('mass',2.36*2.71))
    fab('retort',-1.698,-.408,-.416,1,1.205,1)
    fab('boss',-1.698,3.203,-.416,1.153)
    rod([-1.689,3.203,-.416],[0,3.203,-.211],.043,M)
    cyl(0,3.203,-.21,.174,.137,D)
    const sensor=used
    probe(0,.157,-.211,2.081,dry?'—':v(1)+'°')
    zone(sensor,vert('temp',.047))
    tag(dry?'水已汽化':read(1),.673,4.505,0,orange)
    tag(read(2),.479,-1.543,0)
    // Temperature vs real heating time. The boiling preset deliberately stops
    // when 20% of the water has vaporised. The latent heat is not a duration.
    const rise=(melt?2.1*(-q.temp):4.2*(100-q.temp))*q.mass
    const latent=(melt?334:2256)*q.mass
    const span=rise+(melt?latent+4.2*q.mass*30:.20*latent)
    const at=melt?0:100,high=melt?30:100
    const X=2.135,Y=.137,w=3.255,g=2.816
    const xp=u=>X+w*u/span,yp=T=>Y+g*(T-q.temp)/(high-q.temp)
    const step=bound(t*20*q.power/1000,0,span)
    box(X+w/2,Y+g/2,-.06,w+.983,g+1.263,.132,0x315578)
    box(X+w/2,Y+g/2,.017,w+.908,g+1.194,.043,0xf9fdff)
    print('T / °C',X+.067,Y+g+.298,.061,.669,.219,ink)
    print('t / s',X+w-.137,Y-.412,.061,.472,.219,ink)
    for(const n of [q.temp,at,...(melt?[30]:[])]){
      const y=yp(n)
      rod([X,y,.061],[X+w,y,.061],.011,n===q.temp?M:L)
      print(String(n),X-.238,y,.084,.424,.221,n===at?orange:ink)
    }
    const knots=[[0,q.temp],[rise,at],[melt?rise+latent:span,at],...(melt?[[span,high]]:[])]
    for(let i=0;i<knots.length;i++){
      const [here,v]=knots[i],x=xp(here),y=yp(v)
      if(!i)rod([X,Y,.062],[X,Y+g+.13,.062],.012,M)
      if(i&&here/span>.13&&here/span<.95)dashed([x,Y,.061],[x,y,.061],10,L,.009)
      const seconds=String(+((here*1000/q.power).toFixed(1)))
      // Separate the initial tick and onset of melting even for very cold,
      // small samples at high power. The guide itself stays on the true time.
      const tick=i===1?Math.max(X+.34,x):i===0?X-.038:x
      if(tick-x>.071)rod([x,Y,.063],[tick-.025,Y-.082,.063],.008,M)
      print(seconds,tick,Y-.191,.098,i===0?.136:.449,.179,ink)
      if(i===0)continue
      const [prev,u]=knots[i-1],ax=xp(prev),ay=yp(u)
      const frac=bound((step-prev)/(here-prev))
      if(show)rod([ax,ay,.074],[x,y,.074],.021,0x8dabc7,.688)
      if(frac>.0001)rod([ax,ay,.093],[ax+(x-ax)*frac,ay+(y-ay)*frac,.093],.032,i===2?O:B,1,.077)
    }
    ball(xp(step),yp(val(1)),.121,.084,O,1,.153)
    tag('加热 '+v(0)+' s',X+w*.5,Y+g+1.058,.051,blue)
 }
 function gas(){
    const iso=id==='gasIso',thermal=id==='firstLaw'
    const vol=thermal?.57-q.w*.00053:(iso?q.a/6:q.vol/4)
    const h=.078+2.724*vol,clr=mixed(B,O,thermal?bound(.5+val(2)/1200):iso?.175:(q.T-200)/300)
    fab('gasBed',0,0,0)
    print(thermal?('Q '+q.q+' J'):iso?q.k+' J':q.T+' K',0,-.237,1.452,1.054,.245,'#99faf9')
    part('vessel',0x99d6e8,[0,1.651,0],[1.208,3.302,1.208],.116)
    fab('gasCover',0,3.198,0)
    const units=iso?6:4
    if(!thermal)for(let j=1;j<=units*5;j++){
      const y=.078+2.724*j/(units*5),main=j%5===0
      box(-.387,y,1.153,main?.244:.107,main?.022:.014,.016,D)
      if(main)print(j/5+'',-.615,y,1.022,.144,.168,ink,'',-.48)
    }
    fab('gasSeal',0,h,0)
    const handle=3.834+h*.453
    cyl(0,(handle+h)/2,0,.153,handle-h,0xa6c4dc)
    fab('press',0,handle,0)
    for(let i=0;i<34;i++){
      let r=sqrt((i+.39)/34)*1.08
      ball(r*cos(i*2.3999),.126+wrap(i*.643)*(h-.239),r*sin(i*2.3999),.066,clr)
    }
    const key=thermal?'w':iso?'a':'vol'
    zone(0,vert(key,thermal?-.00144372:2.724/units))
    if(thermal){
      for(const [k,value,left] of [['q',q.q,true],['w',q.w,false]]){
        const start=used
        const x=left?-2.051:2.071,y=left?1.488:3.787,l=.671+abs(value)*.00323
        let a=left?[x-.621,y,0]:[x,y+.688,0],b=left?[x-.621+l,y,0]:[x,y+.688-l,0]
        if(value!==0)arrow(value>0?a:b,value>0?b:a,left?O:B,.079)
        else box(x,y,0,.461,.083,.044,M)
        zone(start,left?horiz(k,.0033):vert(k,-.0032))
        tag(read(left?0:1),x,y+(left?.571:1.183),0,left?orange:blue)
      }
      tag(read(2),.14,-1.026,0)
    }else{
      const maxV=iso?6:4,maxP=400,vol=iso?q.a:q.vol,press=iso?q.k/vol:(2/3)*q.T/vol
      const x=2.183,y=.874,z=.084,w=3.231,ht=2.791
      const xp=v=>x+v*w/maxV,yp=p=>y+p*ht/maxP
      box(x+w/2,y+ht/2,.001,w+.875,ht+1.145,.114,0x38617f)
      box(x+w/2,y+ht/2,.083,w+.803,ht+1.078,.032,0xf3faff)
      for(let i=0;i<=4;i++){
        rod([x,yp(i*100),.121],[x+w,yp(i*100),.121],i?.008:.015,i?0xb2cadd:M)
        print(String(i*100),x-.213,yp(i*100),.14,.318,.163,ink)
      }
      for(let j=0;j<=maxV;j++){
        rod([xp(j),y,.121],[xp(j),y+ht,.121],j?.006:.014,j?0xb2cadd:M)
        if(j)print(j+'',xp(j),y-.159,.135,.144,.171,ink)
      }
      print('p / kPa',x+.223,y+ht+.243,.142,.835,.227,ink)
      print('V / L',x+w-.116,y-.368,.138,.536,.193,ink)
      const cursor=xp(vol),py=yp(press)
      if(show){
        const K=iso?q.k:press*vol
        curve(72,u=>[xp(1+(maxV-1)*u),yp(K/(1+(maxV-1)*u)),.142],.026,B)
        dashed([cursor,y,.155],[cursor,py,.155],7,O,.012)
        dashed([x,py,.155],[cursor,py,.155],7,O,.012)
      }
      bind(ball(cursor,py,.182,.091,O),horiz(key,w/maxV))
      const axis=box(x+w/2,y+ht/2,.109,w,ht,.011,D,.0015)
      axis.material.colorWrite=false
      bind(axis,horiz(key,w/maxV))
      tag(read(iso?1:0),x+w*.5,4.691,0)
      tag(read(iso?0:1),.562,h+.572,.62,blue)
    }
 }
 function circuitResistance(x,y,r,colour,key,scale=1,z=0){
    const first=used
    fab('ohmic',x,y,z,scale)
    cyl(x,y,z,.211*scale,.681*scale,colour,'x')
    // The numeric value is explicit: decorative end rings are not a colour code.
    for(let i of [-1,1])cyl(x+i*.453*scale,y,z,.242*scale,.042*scale,0x9fb9cd,'x')
    print(r+' Ω',x,y,z+.216*scale,.621*scale,.192*scale,'#ffffff')
    const d=descriptors.get(key)
    if(d)zone(first,horiz(key,2.25/(d.max-d.min)))
 }
 function needleMeter(x,y,num,limit,unit,display,size=1){
    fab('galvanometer',x,y,0,size)
    const k=PI*(.86-.72*bound(num/limit))
    rod([x,y,.14*size],[x+.505*size*cos(k),y+.505*size*sin(k),.14*size],.015*size,R)
    print(unit,x,y-.149*size,.151*size,.299*size,.155*size,ink)
    print(display,x,y-.298*size,.153*size,.739*size,.192*size,'#affff1')
    print('0',x-.491*size,y+.111*size,.129*size,.094*size,.116*size,ink)
    print(limit+'',x+.451*size,y+.11*size,.129*size,.217*size,.119*size,ink)
 }
 function wireLead(a,b,colour=0x344f6c,r=.048,arch=.087){
   const p=vec(a),v=vec(b)
   const length=p.distanceTo(v)
   if(length<.01)return
   if(length<.484||arch===0)return rod(a,b,r,colour)
   return curve(20,u=>[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+sin(PI*u)*arch],r,colour)
 }
 function knife(x,y,k,open){
   const start=used
   fab('throwBase',x,y,0).rotation.z=k
   const vx=x-.461*cos(k),vy=y-.461*sin(k)
   const lever=fab('throwLever',vx,vy,0)
   lever.rotation.z=k+(open?.635:0)
   zone(start,null,toggle('on'))
 }
 function network(){
    const parallel=id==='circuit'&&q.mode===1
    const x=2.832,y=-1.371,h=(id==='ohm'||id==='internal')?.816:id==='voltammetry'?.986:id==='lamp'?.051:id==='rheostat'?.631:1.231
    const output=0xe05232,returnWire=0x294968,tip=0xa9bfcf
    const wire=(u,v,X,Y,c=returnWire,z=0,arc=.064)=>wireLead([u,v,z],[X,Y,z],c,.047,arc)
    const post=(u,v,c=0x234164)=>{
      fab('socket',u,v,0)
      cyl(u,v,.007,.126,.066,c,'z')
    }
    const inline=(from,to,yy,clips,c=returnWire)=>{
      let left=from
      for(let [center,w] of clips){wire(left,yy,center-w,yy,c);left=center+w}
      wire(left,yy,to,yy,c)
    }
    fab('circuitBoard',0,0,0)
    const powerKey=id==='internal'?'e':'u',span=descriptors.get(powerKey)
    const left=id==='internal'?.667:0
    const source=used
    fab('supply',left,y,0)
    print(q[powerKey]+' V',left-.019,y,.354,.735,.226)
    zone(source,horiz(powerKey,2.77/(span.max-span.min)))
    inline(-x,left-.98,y,id==='internal'?[[-1.536,.631]]:[])
    wire(left+.976,y,x,y,output)
    wire(-x,y,-x,h)
    if(id==='circuit'){
      wire(x,y,x,-1.181,output)
      knife(x,-.723,PI/2,!q.on)
      wire(x,-.262,x,h,output)
    }else wire(x,y,x,h,output)
    for(const i of [-1,1])for(const row of [y,h])post(i*x,row,i<0?returnWire:output)
    if(id==='lamp'){
      const drive=q.u/[6,6,3][q.kind],amp=drive**2
      const tap=state=>({u:state.u===0?[6,6,3][state.kind]:0}),drag=horiz('u',.369)
      wire(-x,h,-.569,h)
      wire(x,h,.569,h,output)
      const bulb=used
      fab('lampCap',0,h+.119,0)
      if(!geos.lightBulb){
         const profile=[[.286,.588],[.279,.721],[.291,.781],[.347,.828],[.411,.889],[.485,.982],[.547,1.113],[.563,1.255],[.557,1.359],[.521,1.51],[.477,1.588],[.399,1.679],[.322,1.739],[.174,1.806],[.018,1.826],[0,1.827]]
         const spline=new T.SplineCurve(profile.map(([r,y])=>new T.Vector2(r,y)))
         geos.lightBulb=new T.LatheGeometry(spline.getPoints(52),64)
      }
      const glass=part('lightBulb',0x71b4da,[0,h+.119,0],[1,1,1],.386)
      opticalGlass(glass,1)
      const intensity=bound(amp*.72,0,1)
      for(let sign of [-1,1]){
        const x0=.156*sign
        rod([.089*sign,h+.669,0],[x0,h+1.397,0],.019,M)
        rod([x0,h+1.397,0],[.236*sign,h+1.391,0],.017,D)
      }
      let filament=curve(133,u=>[(u-.5)*.47,h+1.398+.051*cos(u*PI*26),.055*sin(u*PI*26)],.018,amp>0?0xffbb42:0x616f81,1,bound(amp*1.272,0,1.55))
      bind(filament,drag,tap)
      if(amp>0){
        ball(0,h+1.38,0,.554,0xffbf30,intensity*.341,.599)
        ball(0,h+1.39,0,.741,0xffb312,intensity*.118,.512)
        if(drive>.914)for(let j=0;j<11;j++){
          const a=(j-5)*PI*.117+PI/2,edge=min(1.044,.834+.089*amp)
          rod([.684*cos(a),h+1.39+.684*sin(a),0],[edge*cos(a),h+1.39+edge*sin(a),0],.026,drive>1?R:O,.893,.312)
        }
      }
      zone(bulb,drag,tap)
      if(show)print(['6 V · 3 W','6 V · 6 W','3 V · 1.5 W'][q.kind],0,-.519,.055,1.683,.267,ink)
      tag(read(1),1.763,h+1.092,0,orange)
    }else if(id==='voltammetry'){
      const left=q.inside?-2.312:-.549,right=1.964,xA=-1.452,xV=.597,lower=-.289
      inline(-x,xA-.558,h,[]);wire(xA+.535,h,-.107,h)
      circuitResistance(.593,h,q.r,0xd57030,'r')
      wire(1.291,h,x,h,output)
      for(let sx of [left,right]){
        const c=sx<0?returnWire:output
        wire(sx,h,sx,lower,c)
        wire(sx,lower,xV+Math.sign(sx)*.536,lower,c)
        post(sx,h,c)
      }
      const entry=used
      needleMeter(xA,h,val(1),1500,'mA',v(1),1.114)
      zone(entry,null,toggle('inside'))
      const exit=used
      needleMeter(xV,lower,val(0),6,'V',v(0),1.139)
      zone(exit,null,toggle('real'))
      tag('A  '+v(1)+' mA',xA-.216,h+1.053,0,blue)
      tag('V  '+v(0)+' V',xV+1.334,lower+.302,.361,orange)
      if(show)print(q.real?'0.5 Ω  /  1 kΩ':'理想电表',-1.548,lower-.382,.198,1.52,.242,ink)
    }else if(id==='rheostat'){
      const startX=-.841,dx=2.836,xx=startX+dx*q.pos/100
      wire(-x,h,-2.444,h)
      circuitResistance(-1.802,h,q.r,B,'r',.836)
      wire(-1.176,h,startX,h)
      const top=h+.782
      wire(startX,top,2.254,top,M,0,0)
      wire(2.22,top,x,top,output);wire(x,top,x,h,output);post(x,top,output)
      cyl(startX+dx*.5,h,0,.222,dx,0x8ba7bb,'x')
      const component=pool[used-1]
      const coil=spring(startX,startX+dx,.258,32,0xca7032)
      coil.position.y=h
      for(let i of [startX-.117,startX+dx+.117])fab('sliderEnd',i,h,0,1,1.49,1)
      const locate=(_,hit)=>{const at=group.worldToLocal(hit.point.clone());commit({pos:100*(at.x-startX)/dx})}
      const motion=horiz('pos',dx/100)
      for(let obj of [component,coil])bind(obj,motion).userData.pick=locate
      bind(fab('wireGrip',xx,h,0,1,1.239,1),motion)
      if(show){
        rod([startX,h-.449,.148],[xx,h-.449,.148],.023,O)
        for(let p of [startX,xx])box(p,h-.449,.148,.033,.16,.035,O)
        tag(read(0),xx,-.421,0,orange)
      }
    }else if(id==='circuit'){
      const rx=parallel?0:1.276,lower=parallel?.115:h
      if(parallel){
         for(let i of [-1,1])post(i*x,lower,i<0?returnWire:output)
         for(let row of [h,lower]){
           wire(-x,row,-.727,row);wire(.727,row,x,row,output)
         }
      }else{
         wire(-x,h,-rx-.721,h);wire(-rx+.725,h,rx-.725,h);wire(rx+.721,h,x,h,output)
      }
      circuitResistance(-rx,h,q.r1,0x1167ba,'r1')
      circuitResistance(rx,lower,q.r2,0xc36124,'r2')
      if(show){
         tag('R₁   '+v(1)+' A',parallel?-1.647:-rx,h+.568,.068,blue)
         tag('R₂   '+v(2)+' A',parallel?1.604:rx,lower+(parallel?-.509:.568),.068,orange)
      }
    }else{
      if(id==='ohm'){
        wire(-x,h,-1.941,h);wire(-1.019,h,-.595,h)
        knife(-1.481,h,0,!q.on)
      }else{
        circuitResistance(-1.536,y,q.r,0xd17435,'r',.9)
        tag('内阻  '+q.r+' Ω',-1.536,y+.631,.015,orange)
        wire(-x,h,-.595,h)
      }
      const r=id==='ohm'?q.r:q.load
      circuitResistance(.132,h,r,0x185fa9,id==='ohm'?'r':'load')
      wire(.865,h,1.132,h,output);wire(2.471,h,x,h,output)
      tag('R  '+r+' Ω',.132,h+.593,0,blue)
      const current=val(id==='ohm'?1:0),maxI=id==='ohm'?3:5
      needleMeter(1.789,h,current,maxI,'A',fix(current,3),1.114)
      if(show)print((id==='ohm'?(q.on?'S  闭合':'S  断开'):'E  '+q.e+' V'),-1.481,.202,.111,1.056,.246,q.on===0?orange:ink)
    }
    if(show&&q.on!==0&&(id!=='lamp'||q.u>0)){
      const lo=id==='circuit'?.355:-.823
      arrow([x,lo,.061],[x,lo+.651,.061],A,.046)
    }
    tag(id==='lamp'?read(0):id==='ohm'?read(1):id==='voltammetry'||id==='rheostat'?read(2):read(0),0,y-.75,0)
 }
 const chem={
 molecule(){
   const {i,y,style}=q;
   const a=y*rad,rot=([x,y,z])=>[(x*cos(a)+z*sin(a))*1.74,y*1.74,(z*cos(a)-x*sin(a))*1.74];
   const d=104.5/2*rad,offset=sqrt((1+2*cos(107*rad))/3),base=sqrt(1-offset**2);
   const pts=[
    [[-sin(d),cos(d),0],[sin(d),cos(d),0]],
    [[-1,0,0],[1,0,0]],
    [[0,-1,0],[0,.333333,-.942809],[-.816497,.333333,.471405],[.816497,.333333,.471405]],
    Array.from({length:3},(_,i)=>[base*cos(2*PI*i/3),offset,base*sin(2*PI*i/3)])
   ][i].map(rot);
   const filled=!!style,r=filled?1.288:.584,outer=[];
   const main=ball(0,0,0,r,[R,D,D,B][i])
   const adjustment=['选择分子与模型','i','style']
   const formula=['水分子','二氧化碳分子','甲烷分子','氨分子'][i]
   const angles=['两个 O–H 键的夹角约为 104.5°，分子呈 V 形。','两个 C=O 键的夹角为 180°，分子呈直线形。','四个 C–H 键指向正四面体的四个顶点，键角约为 109.5°。','三个 N–H 键形成三角锥形结构，键角约为 107°。']
   env.identify(main,['氧原子','碳原子','碳原子','氮原子'][i],'这是'+formula+'的中心原子。'+angles[i],null,adjustment)
   for(const pt of pts){
     const radius=(i===1?.525:.402)*(filled?2.165:1);
     const end=ball(...pt,radius,i===1?R:0xbad7ed)
     outer.push(end);env.identify(end,i===1?'氧原子':'氢原子',formula+'中有 '+pts.length+' 个'+(i===1?'氧':'氢')+'原子。'+angles[i],null,adjustment)
     if(!filled)for(let j of i===1?[-1,1]:[0])bond([0,j*.124,0],[pt[0],pt[1]+j*.124,pt[2]],i===1?.057:.077,M,r,radius)
   }
   // Draw the bond angle on the plane spanned by a pair of actual bonds.
   // The projection changes as the learner turns the molecule.
   if(show&&!filled){
     const u=vec(pts[0]).normalize(),v=vec(pts[i===2?3:1]).normalize()
     const theta=u.angleTo(v),axis=i===1?vec([0,1,0]):v.addScaledVector(u,-u.dot(v)).normalize()
     const start=i===1?Math.asin(.124/.932):0
     const arc=f=>{
       const angle=start+f*(theta-2*start)
       return u.clone().multiplyScalar(.932*cos(angle)).addScaledVector(axis,.932*sin(angle)).toArray()
     }
     const line=curve(44,arc,.016,0xe2941f,1,.062)
     bind(line,horiz('y',.018),toggle('style'))
     for(const f of [.09,.91])ball(...arc(f),.028,0xf09b36)
   }
   zone(0,horiz('y',.018),toggle('style'));
   const centerMark=tag(['H₂O  ·  104.5°','CO₂  ·  180°','CH₄  ·  109.5°','NH₃  ·  107°'][i],0,0,0,orange)
   const outerMark=tag((i===1?'氧原子':'氢原子')+' × '+pts.length,0,0,0,blue)
   Object.assign(centerMark.userData,{aim:[main],adjust:['i','style']})
   Object.assign(outerMark.userData,{aim:outer,side:-1,adjust:['style','i']})
 },
 balance(){
   const eq=[['Fe','O₂','Fe₂O₃'],['N₂','H₂','NH₃'],['Mg','O₂','MgO']][q.eq]
   const clr=[[M,R],[B,0x98cee7],[A,R]][q.eq],n=[[1,2,2,3],[2,2,1,3],[1,2,1,1]][q.eq]
   const diff=[q.a*n[0]-q.c*n[2],q.b*n[1]-q.c*n[3]],balanced=diff.every(k=>k===0)
   bind(fab('formulaBench',0,0,0),null,cycle('eq',3))
   const code=i=>(q['abc'[i]]===1?'':q['abc'[i]])+eq[i]
   print(code(0)+'  +  '+code(1)+'   →   '+code(2),0,-.323,1.023,4.322,.338,balanced?'#86ffcf':'#effbff')
   // Each tray shows the constituents of a formula unit. The spacing is
   // intended for counting and does not represent a bonded crystal structure.
   for(let i=0;i<3;i++){
      const x=[-2.784,-.551,2.422][i],times=[q.a,q.b,q.c][i],w=i===2?2.182:1.481
      const atoms=i===2?[...Array(n[2]).fill(clr[0]),...Array(n[3]).fill(clr[1])]:Array(n[i]).fill(clr[i])
      const step=.512,r=min(.216,w*.768/(2.076*atoms.length)),key='abc'[i]
      const row=used
      fab('formulaWall',x,0,0,w,1,1)
      fab('formulaDrum',x,3.378,0,w+.043,1.201,1)
      fab('slot',x,-.036,.167,w,1.109,1.407)
      print(times+' × '+eq[i],x,3.382,.245,w*.802,.294,balanced?'#94ffd5':'#f8fbff')
      for(let j=0;j<6;j++){
        const y=.347+j*step,active=j<times
        box(x,y-.24,.542,w*.886,.038,.039,active?i<2?B:balanced?G:O:L)
        for(let side of [-1,1])cyl(x+side*w*.482,y,-.004,.039,.046,active?A:M,'z')
        if(active)for(let k=0;k<atoms.length;k++){
          const cx=x+(k-(atoms.length-1)*.5)*2.074*r
          ball(cx,y-.213+r,.232,r,atoms[k])
        }
      }
      zone(row,vert(key,step),cycle(key,6,1))
      tag(code(i),x,3.978,0,ink)
   }
   arrow([.39,1.651,.021],[1.135,1.651,.021],balanced?G:O,.065)
   box(-1.672,1.651,0,.39,.091,.091,D);box(-1.672,1.651,0,.091,.399,.091,D)
 },
 conserve(){
   const mass=q.m,amount=mass*q.progress*.0044,solid=mass-amount,x=2.742
   support(.146,0,.023,8.252,2.635)
   // Three independent accounting stations. The model does not depict a
   // sealed vessel being heated. Both gas and solid remain visible.
   for(let i=0;i<2;i++){
     const stage=used,u=i?.11:-2.774,kg=i?solid:mass,turn=vert('m',.026)
     fab('sampleTrayB',u,0,0)
     print(show?fix(kg,2)+' g':'—',u,.116,1.112,1.022,.244,'#99ffe1')
     const N=max(1,Math.round(kg*.743))
     for(let j=0;j<N;j++){
       const f=2.39996*j,r=.539*sqrt((j+.341)/N)
       const shell=(1-j/N)*.0155*kg
       const cluster=fab('calciumRock',u+r*cos(f),.628+shell,r*sin(f),.877,.931,.877,i?0xffeec8:0xf7fcff)
       cluster.rotation.y=f
     }
     zone(stage,i?horiz('progress',.026):turn,i?s=>({progress:s.progress>=100?0:s.progress+10}):s=>({m:s.m>=100?5:s.m+5}))
   }
   const stage=used
   fab('gasVault',x,0,0)
   fab('gasButton',x,2.458,0,1,1,1,q.open?0xc9c4c3:0xffddb0)
   cyl(x,1.281,0,.887,1.846,0x93cce7,'y',.093)
   const amountShown=Math.ceil(amount*.69)
   for(let i=0;i<amountShown;i++){
    const theta=i*2.4,r=.622*sqrt((i+.25)/amountShown),X=x+r*cos(theta),Z=r*sin(theta),Y=.623+1.37*wrap(.442*i)
    ball(X,Y,Z,.096,D)
    for(let s of [-1,1])ball(X+.142*cos(theta)*s,Y+.059*s,Z-.141*sin(theta)*s,.079,R)
   }
   print(show?fix(amount,2)+' g':'—',x,.137,1.119,1.032,.248,'#97e8ff')
   zone(stage,horiz('progress',.027),toggle('open'))
   arrow([-1.622,1.454,.161],[-1.017,1.454,.161],M,.046)
   print(q.open?'不计入':'+',1.452,1.457,.258,.51,q.open?.198:.526,q.open?orange:mint)
   tag('反应前 · CaCO₃',-2.774,2.548,.116)
   tag('反应后 · 固体',.048,2.552,.116)
   tag(q.open?'CO₂ · 未计入':'CO₂ · 已计入',x,3.443,.202,q.open?orange:mint)
   tag('计入总量  '+v(2)+' g',.165,-.963,.921,blue)
 },
 ppt(){
   const s=used,n=min(q.a,q.b)
   fab('sampleClamp',0,0,0,1.696)
   beaker(0,0,0,1.648,3.289,.841,0x39b5e9,.098)
   const col=[V,O,0x1482be,0x28ad80]
   for(let i=0;i<2;i++){
     let u=i?1:-1,key=i?'b':'a',start=used
     fab('retortPillar',2.443*u,-.012,-.529)
     pipette(1.139*u,3.107,0,-u*.568,col[i],.94)
     fab('countStrip',2.487*u,3.416,-.159,1.145,1.226,1)
     print((i?'CO₃²⁻':'Ca²⁺')+' × '+q[key],2.487*u,3.409,.081,1.382,.252,i?'#ffc199':'#d7baff')
     zone(start,vert(key,.302),cycle(key,8,1))
   }
   for(let i=0;i<n;i++){
     const x=(i%4-1.5)*.566,z=(Math.floor(i/4)-.5)*.723
     bind(ball(x,.242,z,.185,V),null,cycle('a',8,1))
     bind(ball(x,.571,z,.167,O),null,cycle('b',8,1))
     ring(x,.416,z,.182,0xa7b4ec,'y',false,.797)
   }
   for(let j=0;j<abs(q.a-q.b);j++){
     const k=j*2.4
     bind(ball(.999*cos(k),1.193+j*.187,.893*sin(k),.147,q.a>q.b?V:O),null,cycle(q.a>q.b?'a':'b',8,1))
   }
   if(show){
     for(let i=0;i<2;i++){
       const count=(i?q.a:q.b)*2,entry=used
       for(let j=0;j<count;j++){
        const a=2.3999*j+i*1.2,r=.639+.497*wrap(.3773*j+i*.471)
        const x=r*cos(a),y=.897+1.672*wrap((j*2+i)*.337),z=r*sin(a)
        ball(x,y,z,.088,col[i+2])
       }
       const u=i?1:-1
       fab('countStrip',u*2.429,1.316,0,.917,1.062,1)
       print((i?'Cl⁻':'Na⁺')+' × '+count,u*2.429,1.318,.231,1.117,.242,i?'#84f8c3':'#89dfff')
       ball(u*2.428,1.957,0,.19,col[i+2])
       print('旁观离子',u*2.42,.806,.118,1.09,.239,ink)
       zone(entry,vert(i?'a':'b',.302),cycle(i?'a':'b',8,1))
     }
   }
   tag('余 Ca²⁺  '+(q.a-n),-1.901,4.478,.072,ink)
   tag('余 CO₃²⁻  '+(q.b-n),1.966,4.471,.088,ink)
   tag('沉淀计量单位  '+n,0,-.992,.182,blue)
 },
 valence(){
   const el=[ [['H',2,1],['O',1,q.x]], [['O',3,-2],['Fe',2,q.x]], [['H',2,1],['O',4,-2],['S',1,q.x]], [['H',3,1],['N',1,q.x]] ][q.i]
   const formula=['H₂O','Fe₂O₃','H₂SO₄','NH₃'][q.i]
   const total=el.reduce((a,[,n,c])=>a+n*c,0),angle=.146*Math.tanh(total*.614)
   const plus=x=>x>0?'+'+x:x<0?'−'+abs(x):'0'
   const slide=vert('x',.231),trial=cycle('x',12,-4)
   bind(fab('valueBase',0,0,0),slide,cycle('i',4))
   bind(fab('valueBeam',0,3.242,0),slide,trial).rotation.z=angle
   print('0',0,4.282,.103,.155,.181,ink)
   print(formula,0,2.579,.341,1.06,.273,'#e5f6ff')
   print(v(0)+'    '+plus(q.x),0,1.646,.757,1.181,.343,'#ffd47c')
   print('代数和',0,.857,.787,1.252,.234,'#b2d4fa')
   print(show?plus(total):'？',0,.533,.788,1.183,.386,total?'#ffa961':'#87f9ce')
   for(let side of [-1,1]){
     const x=side*2.424*cos(angle),y=3.242+side*2.424*sin(angle)-2.14
     const s=used,count=el.reduce((a,[,n,c])=>a+max(0,-side*n*c),0)
     fab('valuePan',x,y,0)
     print(side<0?'正价  '+(show?plus(count):''):'负价  '+(show?plus(-count):''),x,y-.057,.704,1.201,.231,side<0?'#ffd399':'#91d3ff')
     for(let j=0;j<count;j++){
       const a=x+.44*[0,-1,1][j%3],b=y+.073+.253*Math.floor(j/3)
       fab('valueToken',a,b,.009,1,1,1,side<0?0xf28b31:0x2563cf)
       print(side<0?'+':'−',a,b+.115,.261,.223,.229)
     }
     zone(s,slide,trial)
   }
   tag('试填  '+v(0)+'   '+plus(q.x),0,-1.11,.141,orange)
   tag(el.map(([,n,d])=>n+'×('+plus(d)+')').join(' + ')+(show?' = '+plus(total):''),0,5.197,-.024,total?ink:mint)
 },
 saltFraction(){
   const x=.717
   const k=used
   weighing(x,0,0,1.193,fix(q.salt+q.water)+' g')
   const h=beaker(x,0,0,1.42,3.358,val(1)/249,mixed(C,0x197cbc,q.salt/18),.39)
   zone(k,vert('water',.0134))
   const j=used
   support(-2.091,-.632,.011,2.201,1.791)
   fab('aromaJar',-2.097,-.609,0,.937)
   print('NaCl',-2.098,.19,.798,.844,.263,'#d0edff')
   fab('weighSpade',.61,3.936,.027,1.202).rotation.z=.317
   if(show){
     for(let i=0;i<q.salt;i++){
       let a=i*2.4
       ball(x+.962*cos(a),.222+(h-.331)*wrap(.6829*i),.938*sin(a),.076,V)
     }
   }
   zone(j,horiz('salt',.136),cycle('salt',15,1))
   if(show){
     const y=2.507
     bind(cyl(-2.092,1.612,-.086,.081,.515,M),horiz('salt',.144))
     cyl(-2.092,1.524,-.086,.115,.11,D)
     const pct=q.salt/(q.water+q.salt)
     cyl(-2.092,y,-.105,.835,.177,ink,'z')
     cyl(-2.092,y,.017,.766,.141,W,'z')
     curve(84,u=>[-2.092+.605*sin(u*PI*2),y+.605*cos(u*PI*2),.111],.083,B)
     bind(curve(84,u=>[-2.092+.605*sin(u*PI*2*pct),y+.605*cos(u*PI*2*pct),.209],.093,O),horiz('salt',.144))
     print(fix(pct*100,2)+'%',-2.092,y,.134,.825,.224,ink)
     zone(used-2,vert('water',.0134))
   }
   tag(read(0),.409,4.681,.183,orange)
   tag('水  '+q.water+' g',x,-1.294,1.234,blue)
   tag(read(2),-2.026,-1.37,.239,ink)
 },
 dilution(){
   const x=1.892
   const salt=q.mass*q.w/100
   support(.024,-.19,-.341,6.702,3.568)
   for(let i=0;i<2;i++){
     const a=i?x:-x,z=.152,mass=i?q.mass+q.added:q.mass,c=100*salt/mass
     const k=used
     fab('sampleTray',a,0,z,1.148)
     const level=beaker(a,0,z,1.097,3.259,mass/491,mixed(0x63def2,B,c/20),.296)
     if(show){
       // For a given pair of vessels the same number of markers denotes the
       // same solute mass. Only the solvent amount changes.
       const n=max(1,Math.round(salt))
       for(let j=0;j<n;j++){
        const d=j*2.3999,r=.861*sqrt((j+.628)/n)
        ball(a+r*cos(d),.167+(level-.241)*wrap(.684*j),z+r*sin(d),.061,V)
       }
       fab('countStrip',a,.161,1.329,.879,.87,1)
       print('盐  '+fix(salt,2)+' g',a,.164,1.562,1.038,.216,'#dbbbff')
     }
     zone(k,vert(i?'added':'mass',3.259/491),i?null:s=>({w:s.w>=20?5:s.w+5}))
     tag(mass+' g  ·  '+fix(c,2)+'%',a,-.879,.625,i?blue:ink)
   }
   const n=used
   fab('benchApparatus',.193,-.021,-.544,1,1.228,1)
   fab('inletBottle',x,3.488,-.544)
   print('H₂O',x,4.669,-.086,.427,.184,'#aee5ff')
   part('tear',C,[x,3.314,-.544],[.092,.148,.092],.833)
   zone(n,horiz('added',.0091),s=>({added:s.added>=250?0:s.added+20}))
   arrow([-.723,1.314,.421],[.746,1.314,.421],A,.054)
   tag('加入水  '+q.added+' g',-.879,4.621,-.258,blue)
 },
 crystals(){crystal(false)},solutionDrop(){crystal(true)},
 phColor(){
   const n=q.value,a=phshade(n,q.which)
   fab('sampleClamp',0,0,0,1.286)
   fab('testRack',0,0,-1.336,1,1,1)
   support(0,-.241,-.411,5.35,3.142,.108)
   beaker(0,0,0,1.175,2.66,.67,a,q.which===1&&n<9?.181:.687)
   zone(0,horiz('value',.493),cycle('which',3))
   let first=used
   fab('reagent',-2.046,0,.112,1.248)
   print(['石蕊','酚酞','通用'][q.which],-2.046,.574,.58,.623,.197,'#143860')
   pipette(1.107,2.684,.631,-1.136,a,.77)
   zone(first,horiz('value',.493),cycle('which',3))
   const h=4.093
   box(0,h,-.189,5.163,.91,.281,D)
   for(const t of [-1,1])rod([2.03*t,4.09,-1.36],[2.03*t,4.09,-.251],.06,L)
   box(0,h,-.032,5.056,.831,.115,W)
   for(let j=0;j<10;j++){
    const x=(j-4.5)*.493
    bind(box(x,h+.101,.107,.439,n===j+2?.523:.427,n===j+2?.356:.224,phshade(j+2,q.which)),horiz('value',.493),()=>({value:j+2}))
    print(''+(j+2),x,h-.242,.108,.362,.249,'#153651')
    if(n===j+2){arrow([x,h+1.052,0],[x,h+.421,0],D,.046);zone(used-2,horiz('value',.493))}
   }
   tag('pH  '+n+'  ·  '+v(2),0,-1.026,0)
 },
 acidCurve(){
   support(-.27,0,0,3.798,2.866)
   fab('bearing',-1.607,0,0,1.154);cyl(-1.607,2.324,0,.079,4.61,M)
   cyl(-1.607,4.665,0,.104,.11,D)
   for(const H of [3.028,4.173]){
     fab('cleat',-1.607,H,0,.811);box(-.788,H,0,1.395,.098,.126,M)
     fab('tubeClip',0,H,0,.986)
   }
   const k=used
   beaker(0,0,0,1.031,1.717,(20+q.v)/72,C,.402);zone(k,vert('v',1.717/72))
   const start=used,y=2.31
   cyl(0,3.731,0,.164,2.36,C,'y',.29);const rem=2*(1-q.v/40)
   cyl(0,2.667+rem/2,0,.151,rem,B,'y',.586);gauge(.084,2.67,.18,2,20)
   for(let j=0;j<=4;j++)print(String(10*j),-.068,4.67-j*.5,.185,.144,.141,'#113352')
   ring(0,4.911,0,.168,M,'y',true)
   fab('valve',0,y,0,1).rotation.y=q.v*.044
   if(q.v>0&&q.v<40)part('tear',B,[0,1.827,0],[.096,.128,.096],.851)
   zone(start,vert('v',-.05))
   tag('强碱 '+q.v+' mL',1.052,3.411,0)
   tag(read(0),0,-1.122,0)
 },
 relativeMass(){atomCounts()},elementFraction(){atomCounts()},moleCount(){atomCounts()},
 molarity(){
   const x=-2.142
   fab('flaskArm',x,0,0)
   const h=flaskSample(x,0,0,1.385,3.879,q.V/500,mixed(C,B,bound(val(2)*1.47)))
   print(q.V+' mL',x,-.221,1.586,1.39,.287,'#aef8ff')
   zone(0,vert('V',.006),toggle('i'))
   monitor(1.728,-.381,-.011,.93,0,vert('amount',31),toggle('i'))
   tag((q.i?'NaCl':'葡萄糖')+'  '+v(0)+' g',x,4.773,0)
   tag(read(2),1.728,3.167,0,blue)
   tag(q.V+' mL',x-1.184,h,.626)
 },
 purityBar(){
   // Each porcelain sample cup has exactly 1/20 of the model mass.
   const n=Math.round(q.rate/5)
   bind(fab('assayBench',0,0,0),vert('mass',.018))
   for(let i=0;i<20;i++){
     const x=(i%5-2)*1.051,z=-.284+(Math.floor(i/5)-1.5)*1.054,active=i<n
     const s=used
     fab('fractionBowl',x,.209,z)
     fab('grainGroup',x,.209,z,1,1,1,active?0x1a82fc:0xbc9873).rotation.y=i*2.399
     print('5%',x,.143,z+.448,.471,.132,'#f9fdff','',0,-PI*.5)
     zone(s,horiz('rate',.054),()=>({rate:(i+1)*5}))
   }
   print(q.mass+' g   ×   '+q.rate+'%',0,.246,2.315,2.256,.348,'#a4f8fe','',0,-PI*.388)
   tag('蓝色 · '+read(0),-1.594,.889,-2.576,blue)
   tag('棕色 · '+read(1),1.638,.889,-2.576,ink)
   tag(q.rate+'%   ·   每份 '+fix(q.mass/20)+' g',0,-.484,2.917,mint)
 },
 reactionHeat(){
   const hi=q.Ea*.0186,tail=q.dH*.0186,base=-1.436
   function fun(u){
     const a=u<=.5?u*2:(u-.5)*2,k=a*a*(3-2*a)
     return u<=.5?hi*k:hi+(tail-hi)*k
   }
   bind(fab('transitionBench',0,base,0),vert('Ea',.0186))
   print('ΔH = '+(q.dH>0?'+':'')+q.dH+' kJ/mol',0,base-.234,.985,2.779,.291,'#99ffdf')
   for(const j of [-1,1]){
     const x=j*2.657,Y=j<0?0:tail
     const start=used
     cyl(x,(base+Y)*.5,-.037,.081,Y-base,L)
     cyl(x,Y-.178,-.037,.128,.22,D)
     cyl(x,Y-.209,-.037,.14,.051,M)
     fab('energyShelf',x,Y,0)
     print(j===-1?'反应物':'生成物',x,Y-.006,.572,.788,.221,'#b9f8ff')
     for(const i of [-1,1])ball(x+i*.119,Y+.163,.076,.128,j<0?B:A)
     zone(start,j<0?vert('Ea',.0186):vert('dH',.0186))
   }
   for(let j of [-1,1]){
     const z=.153*j
     bind(curve(95,u=>[-2.43+u*4.86,fun(u)+.115,z],.039,j>0?B:M),vert('Ea',.0186))
   }
   for(let j=1;j<24;j++){
     const p=j/24,y=fun(p)+.115,x=p*4.86-2.43
     bind(cyl(x,y,0,.023,.329,L,'z'),vert('Ea',.0186))
   }
   bind(fab('barrierGrip',0,hi+.115,.174,1.113),vert('Ea',.0186))
   const s=used
   if(show){
     dashed([-1.929,hi+.115,.306],[1.929,hi+.115,.306],21,M,.011)
     arrow([1.775,tail+.115,.404],[1.775,hi+.115,.404],A,.043)
   }
   arrow([-1.775,.115,.404],[-1.775,hi+.115,.404],O,.043)
   zone(s,vert('Ea',.0186))
   tag('正向  '+q.Ea+' kJ/mol',-1.798,hi+.653,0,orange,true)
   tag('逆向  '+v(1)+' kJ/mol',1.798,hi+.653,0,mint)
   tag(q.dH===0?'两端能级相同':q.dH>0?'吸热反应':'放热反应',0,base-1.039,0,ink)
 },
 catalysis(){
    for(let i=0;i<2;i++){
      const x=i?3.295:-3.295
      reactor(x,val(i),1,i?'催化 × '+q.mult:'无催化剂')
      tag('B   '+v(i)+' mol/L',x,4.236,0,i?orange:blue)
    }
    monitor(0,-.513,-.138,.833,0,vert('mult',.59),cycle('K',4,1),true)
    tag('平衡时   B '+v(2)+' mol/L',0,2.986,0,mint)
 },
 dynamicEquilibrium(){mixture()},equilibriumShift(){mixture()},
 carbonRail(){
   // Skeletal angles are constructed in 3D. sp3, sp2 and sp use tetrahedral,
   // trigonal-planar and linear directions at the unsaturated end.
   const n=q.n,b=q.b,theta=Math.acos(1/3),pos=[new T.Vector3()],carbons=[]
   const slope=b===2?(n>3?-theta*.416:0):b===1?PI/6:theta*.5
   for(let i=1;i<n;i++){
    let ang=b===2?(i<=2||i%2===0?slope:slope+theta):b===1?(i===1?slope:i%2?theta-slope:-slope):i%2?slope:-slope
    const distance=i===1?[1.364,1.262,1.189][b]:1.364
    pos.push(pos[i-1].clone().addScaledVector(vec([cos(ang),sin(ang),0]),distance))
   }
   const center=new T.Box3().setFromPoints(pos).getCenter(new T.Vector3())
   for(const o of pos)o.sub(center)
   const Z=vec([0,0,1]),first=cycle('b',3)
   for(let j=0;j<n;j++){
    const at=pos[j],s=used,atom=ball(...at.toArray(),.327,D)
    carbons.push(atom);env.identify(atom,'碳原子 · 第 '+(j+1)+' 个','沿碳链从第一个碳原子开始计数。模型中共有 '+n+' 个碳原子，碳原子的成键总数为 4。',null,['调节碳链','n','b'])
    if(j>0){
      const links=j===1?b+1:1
      const axis=at.clone().sub(pos[j-1]).normalize()
      const perp=Z.clone().cross(axis)
      for(let i=0;i<links;i++){
        const off=(i-(links-1)*.5)*.154
        const p=pos[j-1].clone().addScaledVector(perp,off)
        const u=at.clone().addScaledVector(perp,off)
        bond(p.toArray(),u.toArray(),links<2?.066:.046,M,.327,.327)
      }
    }
    const neighbours=[pos[j-1],pos[j+1]].filter(Boolean).map(o=>o.clone().sub(at).normalize())
    const order=j<=1?b:0,hydrogen=[]
    const u=neighbours[0],v=Z.clone().cross(u)
    if(neighbours.length===1){
      if(order===2)hydrogen.push(u.clone().negate())
      else if(order===1)for(const i of [-1,1])hydrogen.push(u.clone().multiplyScalar(-.5).addScaledVector(v,i*sqrt(.75)))
      else for(let i=0;i<3;i++){
       const a=2*PI*i/3+(j===0?.249:.075)
       hydrogen.push(u.clone().multiplyScalar(-1/3).addScaledVector(v,cos(a)*sqrt(8)/3).addScaledVector(Z,sin(a)*sqrt(8)/3))
      }
    }else if(order!==2){
      const side=u.clone().add(neighbours[1]).multiplyScalar(-.5)
      if(order===1)hydrogen.push(side.normalize())
      else for(const a of [-1,1])hydrogen.push(side.clone().addScaledVector(Z,a*sqrt(max(0,1-side.lengthSq()))))
    }
    for(const direction of hydrogen){
      const pt=at.clone().addScaledVector(direction,1.032).toArray()
      bond(at.toArray(),pt,.054,L,.327,.218)
      env.identify(ball(...pt,.218,0xc4def5),'氢原子','浅色小球表示氢原子，每个氢原子与一个碳原子形成一个单键。')
    }
    zone(s,null,j<=1?first:cycle('n',5,2))
   }
   Object.assign(tag(v(0),0,2.028,0).userData,{aim:carbons,side:1,adjust:['n','b']})
   const corner=pos[0].clone().lerp(pos[1],.5)
   Object.assign(tag(['C－C 单键','C＝C 双键','C≡C 三键'][b],...corner.toArray(),orange).userData,{adjust:['b','n']})
 },
 yieldLimit(){quantityRack(false)},
 weakPh(){
   for(let i=0;i<2;i++){
     const ph=q.k+(i?q.a:0),x=i?1.746:-1.746,start=used
     fab('transferCell',x,0,0)
     beaker(x,.033,0,1.042,2.641,.692,phshade(Math.floor(ph),2),.532)
     fab('acidProbe',x,3.33,0,1.098)
     print(fix(ph,1),x,3.415,.464,.77,.412,'#91ffe3')
     print(i?'× '+fix(10**q.a):'× 1',x,-.182,1.367,1.168,.247,'#a5f5ff')
     zone(start,i?vert('a',.897):vert('k',1.61))
     tag((i?'稀释后':'原液')+'   pH '+fix(ph,1),x,4.233,0,i?mint:ink)
   }
   const s=used
   arrow([-.556,1.433,.016],[.556,1.433,.016],A,.088)
   zone(s,vert('a',.873))
   tag('体积 × '+fix(10**q.a),0,2.223,.12,ink)
 },
 rateCurve(){
   const c=1/(1+q.a*q.k)
   reactor(-2.527,c,1,'k = '+q.k)
   monitor(1.662,-.538,-.064,1.112,0,horiz('a',.312),null,true)
   tag(read(1),-2.527,4.278,0,blue)
   tag(read(0),1.662,3.517,0,orange)
 },
 freeEnergy(){quantityRack(true)},
 periodAtom(){
   fab('wall',0,0,-.019)
   for(let i=0;i<100;i++)ball((i%10-4.5)*.41,(Math.floor(i/10)-4.5)*.41,0,.171,(i*47)%100<q.a?O:B);
   zone(0,horiz('a',.041),cycle('k',5,36));
   tag('橙色 · 质量数 '+q.k+'  占 '+q.a+'%',0,2.68,0,orange);tag(read(1),0,-2.68,0)
 }
 };
 function phshade(n,k){
   return k===0?n<=4?0xd53a4f:n<7?0xae487d:n===7?0x8043ac:n===8?0x5444b4:0x2558bc:k===1?n<9?0xd4e6f1:n===9?0xffa0c5:0xe64287:
   [0xc92e3b,0xe6552c,0xed8d25,0xf7c72b,0xbacc45,0x41ac66,0x179c98,0x1777b5,0x4247b3,0x7f439c][bound(n-2,0,9)]
 }
 function crystal(drop){
    const n=val(drop?1:2),w=drop?100-q.a:q.water,x=-2.381
    fab('stir',x,0,0,1.213)
    beaker(x,0,0,1.307,3.012,.832*w/(drop?100:200),C,.263)
    if(!drop){
      probe(x+.623,.267,-.176,2.075,q.temp+'°')
    }else{
      fab('dropArc',x,3.522,-.109,1.246,.747,1)
      for(let j=0;j<3;j++){
        const u0=(j-1)*.621
        curve(31,u=>[x+u0+.081*sin(7*u+j*.6),2.936+u*(j===1?1.149:.876),.156],.024,0x4dace9,.489)
      }
    }
    const cn=Math.ceil(n*(drop?1.41:.562))
    for(let j=0;j<cn;j++){
      const a=j*2.39996+.156,d=1.02*Math.sqrt((j+.167)/cn)
      const size=.768+.174*sin(1.42*j)+.19*d
      fab('crystalsBlue',x+d*cos(a),.079,d*sin(a),size,size*(1+.259*sin(j)),size).rotation.y=a
    }
    zone(0,drop?vert('a',-.025):horiz('temp',.036),drop?null:s=>({water:s.water===200?100:s.water+25}))
    monitor(1.573,-.717,-.066,1.032,0,drop?vert('k',.063):vert('load',.039),null,true)
    tag('水  '+w+' g',x,-1.375,.763,blue)
    tag((drop?'溶解度  '+q.k:'投料  '+q.load)+' g',1.638,3.125,0,ink)
    tag(read(drop?1:2),1.578,-1.325,.173,ink)
 }
 function atomCounts(){
   const atoms=[ [['H',2,0x95c8e6],['O',1,R]], [['C',1,0x354361],['O',2,R]], [['C',6,0x354361],['H',12,0x95c8e6],['O',6,R]], [['Ca',1,V],['C',1,0x354361],['O',3,R]] ][q.i]
   const weights={H:1,C:12,O:16,Ca:40},mass=atoms.reduce((a,[k,n])=>a+n*weights[k],0)
   const letters=['H₂O','CO₂','C₆H₁₂O₆','CaCO₃'][q.i]
   const model=['unitWater','unitGas','unitSugar'][q.i]
   const choose=s=>({e:['O','C','H','Ca'].indexOf(s)})
   const target=v(0),count=id==='moleCount',fraction=id==='elementFraction'
   const left=-2.152,right=2.072
   if(fraction){
    const first=used
    fab('compositionDial',left,1.964,0)
    print(q.m+' g   '+letters,left,-.225,.981,1.954,.27,'#a3ffde')
    const drag=vert('m',.016)
    zone(first,drag,cycle('i',4))
    let start=PI/2
    for(let j=0;j<atoms.length;j++){
      const [el,n,c]=atoms[j],k=el===target,ratio=weights[el]*n/mass,end=start-2*PI*ratio
      const name='massFan'+q.i+'_'+el
      if(!geos[name]){
        const shape=new T.Shape()
        const gap=min(.016,(start-end)*.073)
        shape.absarc(0,0,1.478,end+gap,start-gap,false)
        shape.absarc(0,0,.436,start-gap,end+gap,true)
        shape.closePath()
        geos[name]=new T.ExtrudeGeometry(shape,{depth:.136,bevelEnabled:true,curveSegments:70,bevelSegments:3,bevelThickness:.014,bevelSize:.009})
      }
      const z=k?.261:.115,mid=(start+end)/2,d=.98
      bind(part(name,c,[left,1.964,z],[1,1,1]),drag,()=>choose(el))
      if(start-end>.265)print(el,left+d*cos(mid),1.964+d*sin(mid),z+.162,.462,.347,el==='H'?ink:'#ffffff')
      start=end
    }
    bind(fab('compositionHub',left,1.964,.192),drag,cycle('i',4))
    print(target,left,1.964,.548,.563,.396,'#ffffe0')
   }else{
    const trigger=count?cycle('i',3):cycle('n',5,1),scale=count?1.13:.971
    const gesture=horiz('n',count?1.421:.524)
    const first=used
    fab('formulaConsole',left,0,0,.945,1,1)
    fab('formulaDeck',left,.202,0,scale)
    print(count?fix(q.n*mass,2)+' g':(q.n===1?'':q.n+' × ')+letters,left,-.109,1.397,1.972,.337,'#9efbde')
    zone(first,gesture,cycle('i',3))
    const copies=count?1:q.n,firstRow=Math.ceil(copies/2),zScale=[0,1.21,.653,.589,.565,.491][copies]
    const factor=zScale*(q.i===2?.847:1),g=geo(model)
    if(!sockets[model]){
      const surface=g.attributes.position
      let low=new T.Vector3(),score=Infinity,pt=new T.Vector3()
      for(let id=0;id<surface.count;id+=1){
        pt.fromBufferAttribute(surface,id)
        const distance=pt.y+.985*Math.hypot(pt.x,pt.z)
        if(distance<score){score=distance;low.copy(pt)}
      }
      sockets[model]=low
    }
    for(let i=0;i<copies;i++){
      let cols=copies<=2?copies:firstRow
      const upper=i>=cols,j=upper?i-cols:i
      if(upper)cols=copies-firstRow
      const x=left+(j-(cols-1)/2)*3.008/cols
      const scale=factor*(q.i===2&&copies>1?.811:1)
      const y=2.194+(copies<=2?.141:upper?.809:-.653)
      const k=used
      const theta=-.266+.117*j,source=sockets[model].clone().multiplyScalar(scale).applyAxisAngle(up,theta)
      const z=upper?-.342:.042,sy=y+source.y,sx=x+source.x,sz=z+source.z
      cyl(sx,(sy+.473)/2,sz,.026,max(.01,sy-.435),L)
      cyl(sx,sy-.009,sz,.076,.082,M)
      cyl(sx,.525,sz,.094,.053,0xdfae4f)
      fab(model,x,y,z,scale).rotation.y=theta
      zone(k,gesture,trigger)
    }
   }
   if(count){
     const n=used
     fab('moleCounter',right,-.276,-.446)
     const motion=vert('n',1.286)
     zone(n,motion,cycle('i',3))
     print('分子数   N',right,2.385,.112,2.236,.289,'#92cef5')
     print(fix(q.n*6.02,3)+' × 10²³',right,1.969,.111,2.494,.398,'#f5f8ff')
     print('原子总数',right,1.239,.112,2.655,.254,'#9cefd6')
     print(show?fix(q.n*6.02*atoms.reduce((a,b)=>a+b[1],0),3)+' × 10²³':'？',right,.838,.112,2.517,.387,'#f5f8ff')
     fab('counterTray',right,-.392,1.124,.851,1.328,1)
     for(let k=0;k<8;k++){
       const x=right+.449*(k-3.5),on=(k+1)<=q.n*4
       const b=used
       fab('countTile',x,-.056+(on?.16:0),1.124,.869,1,1,on?0x54f0c9:0xb2c4d8)
       print(''+(k+1)/4,x,-.224,1.708,.344,.174)
       zone(b,horiz('n',1.797),()=>({n:(k+1)/4}))
     }
     tag(letters+'    '+q.n+' mol',left,q.i===2?4.423:3.976,.166,blue)
     tag('每格  0.25 mol',right,-.956,1.24,mint)
   }else{
     const main=used,L=atoms.length
     support(right,-.134,-.234,3.946,1.616)
     for(let i of [-1,1])cyl(right+1.165*i,.862,-.385,.074,1.983,M)
     zone(main,null,cycle('i',fraction?4:3))
     for(let i=0;i<L;i++){
       const [el,n,col]=atoms[i],y=.436+(L-i)*.886,k=used
       const frac=weights[el]*n/mass,special=fraction&&el===target
       fab('massIndicator',right,y,-.224,1,1,1,special?0xffdfa2:0xf5faff)
       ball(right-1.188,y,.241,.242,col)
       print(el,right-1.188,y,.494,.421,.234,el==='H'?ink:'#fff')
       let s
       if(fraction)s=show?fix(100*frac,2)+'%   ·   '+fix(q.m*frac,2)+' g':n+' × '+weights[el]
       else s=show?n+' × '+weights[el]+'  =  '+n*weights[el]:n+' 个 '+el
       print(s,right+.348,y,.139,2.39,.296,special?'#ffc76f':'#ebf4fa')
       zone(k,fraction?vert('m',.02):horiz('n',.523),fraction?()=>choose(el):cycle('n',5,1))
     }
     const base=used
     fab('massIndicator',right,.421,-.224)
     const formula=fraction?target+'    '+v(1)+'%':'Mᵣ  =  '+mass
     print(show?formula:letters,right,.421,.151,2.789,.37,'#88f5d6')
     zone(base,fraction?vert('m',.02):horiz('n',.523),cycle('i',fraction?4:3))
     if(fraction){
       tag('样品  '+q.m+' g',left,4.29,0)
       tag(target+' 的质量  '+v(2)+' g',right,.44+.884*L+.839,0,orange)
     }else{
       tag('分子数  '+q.n+'  ·  '+read(1),left,q.i===2?4.463:4.161,0,blue)
       tag('单个分子的组成',right,.44+.884*L+.812,0,mint)
     }
   }
 }
 function reactor(x,b,sum,text){
   const dynamic=id==='dynamicEquilibrium',rate=id==='rateCurve',cat=id==='catalysis'
   const touch=used,move=dynamic?horiz('b',.037):rate?vert('k',3.211):cat?vert('mult',.561):horiz('event',.79)
   const set=dynamic||cat?cycle('K',4,1):rate?null:cycle('act',4)
   const r=1.117,h=2.782
   fab('kineticFrame',x,0,0)
   fab('kineticCap',x,2.869,0)
   fab('kineticWhorl',x,.081,0).rotation.y=t*3.67
   for(let j of [-1,1])fab('tapHandle',x+j*.619,3.491,.213,1,1,1,j>0?O:B).rotation.y=.347*j
   beaker(x,.087,0,r,h,.839,rate?mixed(0x99dffd,0x076ac4,b):C,rate?.44:.116)
   print(text,x,-.305,1.543,1.49,.265,'#93ffea')
   if(cat&&x>0){
     for(let j=0;j<8;j++)cyl(x+.906*cos(j*PI/4),.151,.906*sin(j*PI/4),.115,.098,0x859093)
   }
   if(!dynamic||show){
     const count=rate?Math.round(56*b):Math.round(38*sum)
     const bCount=rate?0:Math.round(count*b/sum)
     for(let i=0;i<count;i++){
       const a=i*2.39996+t*.497,r=(.214+.731*wrap(.36441*i+.056*sin(i*7.4192+t*.331))),y=.464+1.746*wrap(i*.71341+t*.056)
       ball(x+r*cos(a),y,r*sin(a),count>92?.082:rate?.088:.105,Math.floor((i+1)*bCount/count)>Math.floor(i*bCount/count)?O:B)
     }
   }
   zone(touch,move,set)
 }
 function mixture(){
    const dynamic=id==='dynamicEquilibrium'
    const a=val(0),b=val(1),x=-2.59
    const action=['加入 A','加入 B','移走 A','移走 B']
    reactor(x,b,a+b,dynamic?'K = '+q.K:action[q.act]+'  '+q.percent+'%')
    monitor(1.586,-.563,0,1.129,0,dynamic?vert('total',1.436):vert('percent',.045),cycle('K',4,1),true)
    tag('A   '+v(0)+'   ·   B   '+v(1)+' mol/L',x,4.242,0)
    tag(dynamic?'A   ⇌   B  ·  K = '+q.K:'Q = '+v(2)+'    K = '+q.K,1.616,3.529,.11,mint)
 }
 const spec=(physics?phy:chem)[id];
 if(typeof spec!=='function')return null;
 const views={
   incline:[.133,.203,1],energy:[.146,.273,1],resultant:[.096,.223,1],
   efficiency:[.111,.194,1],resistance:[.159,.235,1],impulsePlot:[.126,.216,1],elasticWave:[.144,.232,1],
   pulley:[.156,.164,1],spring:[.119,.166,1],density:[.106,.159,1],hydro:[.173,.233,1],gravity:[.25,.74,1],circular:[.212,.146,1],thermometer:[0,0,1],thermalMix:[.126,.228,1],heat:[.203,.264,1],melting:[.084,.194,1],boiling:[.084,.194,1],molecule:physics?[.435,.365,1]:[.19,.176,1],gasIso:[.096,.194,1],gasLaw:[.096,.194,1],firstLaw:[.238,.279,1],fuel:[.145,.24,1],conduction:[.14,.346,1],doubleSlit:[-.782,.228,1],shadow:[-.65,.38,1],pinhole:[-.71,.3,1],mirror:[-.61,.35,1],
   lens:[.319,.116,1],prism:[.211,.202,1],refraction:[0,0,1],reflection:[0,0,1],vision:[-.041,.047,1],fiberLimit:[.228,.305,1],standing:[.22,.34,1],solenoid:[.415,.351,1],compass:[0,.088,1],joule:[.147,.286,1],coulomb:[.14,.297,1],motor:[.406,.497,1],induction:[.15,.25,1],transformer:[.299,.323,1],powerLines:[.264,.405,1],bendingB:[0,.141,1],atomicLines:[.046,.109,1],decayRate:[.08,.145,1],quantum:[.195,.238,1],
   uniform:[.245,.597,1],collision:[.179,.268,1],newton:[.163,.296,1],fall:[.154,.214,1],doppler:[.151,.216,1],vTime:[.13,.221,1],pendulum:[.087,.143,1],projectile:[.132,.268,1],malusLaw:[-.673,.372,1],emTravel:[.383,.632,1],ohm:[.113,.263,1],circuit:[.097,.231,1],lamp:[.257,.283,1],voltammetry:[.118,.214,1],internal:[.151,.231,1],rheostat:[.183,.236,1],capacitor:[-.772,.432,1],
   weakPh:[.122,.146,1],crystals:[.124,.193,1],solutionDrop:[.131,.205,1],molarity:[.152,.171,1],yieldLimit:[.134,.169,1],freeEnergy:[.139,.173,1],conserve:[.121,.224,1],ppt:[.131,.163,1],dilution:[.112,.211,1],saltFraction:[.165,.196,1],valence:[.093,.187,1],balance:[.112,.191,1],relativeMass:[.11,.193,1],moleCount:[.126,.239,1],elementFraction:[.126,.165,1],dynamicEquilibrium:[.126,.157,1],equilibriumShift:[.126,.157,1],catalysis:[.038,.182,1],rateCurve:[.105,.167,1],purityBar:[.129,1.647,1],reactionHeat:[.116,.211,1],carbonRail:[.291,.362,1],sound:[.145,.202,1],waveSpeed:[.146,.175,1],superpose:[.136,.157,1],acSin:[.108,.141,1],echo:[.53,.35,1],noise:[.216,.201,1],medium:[.426,.35,1],pressure:[.491,.579,1],buoy:[.345,.268,1],lever:[.23,.23,1]
 };
 const chemGestures={
  valence:'竖拖托盘调化合价 · 点立柱换化学式 · 每块代表 1',catalysis:'上下拖动调速率常数倍数，点击切换 K',
  yieldLimit:'上下拖前两根柱子改变 A、B 起始量',weakPh:'拖左杯调初始 pH · 右杯调稀释倍数 · 颜色仅作示意',
  freeEnergy:'拖左管调熵变 · 右管调温度 · 中间箭头表示 ΔG',periodAtom:'横拖圆球调丰度，点击改变重者质量',
  molecule:'点原子查看 · 横拖分子转动 · 点键切换模型',balance:'每排代表一份 · 点按加一 · 竖拖调系数 · 点底座换反应',conserve:'竖拖左盘调质量 · 横拖中盘调进度 · 点右舱切换统计范围',
  ppt:'点击不同颜色的离子增加初始数量',saltFraction:'点盐瓶加盐 · 拖量杯调水量 · 橙弧表示食盐占比',dilution:'点左杯换浓度 · 点水瓶加水 · 紫点表示溶质',crystals:'横拖烧杯调温度 · 拖曲线屏调投料 · 点杯换水量',solutionDrop:'下拖液面蒸发 · 竖拖曲线屏调溶解度',
  phColor:'点色块选择 pH，点击烧杯切换指示剂',acidCurve:'下拖滴定管或上拉液面增加滴加量',molarity:'上拉液面增加体积 · 点瓶换溶质 · 拖屏调物质的量',
  purityBar:'点样品杯调纯度 · 竖拖底座调总质量 · 一杯占 5%',reactionHeat:'上下拖橙色峰顶或右侧平台',equilibriumShift:'拖反应器调时刻 · 点阀门换扰动 · 竖拖屏幕调改变量',
  carbonRail:'点击首个碳碳键切换键型，示意键角',relativeMass:'点模型改分子数 · 点底座换物质 · 右侧按单个分子计算',elementFraction:'点扇区或元素键选元素 · 竖拖调样品质量',moleCount:'点刻度选物质的量 · 点模型换物质 · 盘上模型代表种类',
  dynamicEquilibrium:'横拖反应器调初始比例 · 点按调 K · 竖拖读数屏调总浓度',rateCurve:'横拖曲线屏调时间 · 竖拖反应器调系数 k'
 };
 const gestures={
  waveSpeed:'横拖蓝色波形调频率，拖箭头调波速',standing:'横拖支点改变弦长，点弦切换阶数',superpose:'横拖橙色波形调相位差，上下拖合成波调振幅',
  doppler:'拖声源车改速度 · 点车换向 · 点话筒调频率',vision:'上下拖眼球或镜片调屈光力',doubleSlit:'上下拖狭缝调间距，横拖光屏调距离',
  melting:'上拖烧杯增加质量，横拖底座调功率',boiling:'上拖烧杯增加质量，横拖底座调功率',thermalMix:'上拖杯子调质量，拖箭头调温度',
  heat:'上拖烧杯调质量，横拖底座调热量',conduction:'横拖导热棒调长度，点击换材料',molecule:'上下拖调温度，点击切换相对分子质量',
  fuel:'上拖发动机调效率，横拖输入带调质量',joule:'上下拖动杯体或线圈改变电阻',vTime:'横拖小车调时间',resistance:'下拖增加压力 · 点物块换接触面 · 绿箭头指向滑动方向',
  beatsAir:'横拖探头调距离，上下拖波面调气温',fiberLimit:'横拖内外层调折射率',malusLaw:'上下拖右片改变夹角，左片调入射强度',
  powerLines:'上拖电塔升压 · 横拖导线调电阻 · 观察线损',bendingB:'横拖调速率 · 竖拖调磁场 · 标尺随量程切换',acSin:'横拖波形或圆点调时间',
  emTravel:'横拖波形调频率',quantum:'上拖光波提高频率，横拖金属板调逸出功',decayRate:'横拖调节时间，100 个球表示剩余比例',atomicLines:'点击外环调初态，内环调终态',
  pulley:'上下拖重物或绳端，点击滑轮换绳段',efficiency:'拖吊篮调高度 · 点货物加重 · 拖图表调用时',buoy:'竖拖方块调密度 · 点按换体积 · 拖水槽调液体密度',
  density:'拖电子秤调质量 · 拖量筒调水量或体积',pressure:'横拖底板调面积 · 点砝码加压 · 蓝箭头示意压强',
  hydro:'竖拖探头调深度 · 拖量杯调液体密度',spring:'下拉砝码调拉力 · 上下拖刻度尺或图表调劲度系数',resultant:'左右拖拉环调节拉力 · 点显示器配平',
  uniform:'拖小车调速度 · 播放观察路程与时间',pendulum:'拖摆球调摆长 · 轻点换质量 · 点计时器换重力',incline:'竖拖斜面调角度 · 点滑块加质量 · 横拖调摩擦',
  newton:'拖小车调合力 · 点车换质量',fall:'拖球调高度 · 点球换重力 · 拖图表调初速度',projectile:'竖拖发射器调高度 · 横拖球调初速度 · 速度单位 m/s',
  energy:'拖橙色游标调初速度 · 点球换质量 · 三管同一能量刻度',circular:'拖球改半径 · 点球换质量 · 点盘换周期',gravity:'拖动卫星改变轨道半径',
  collision:'点小车换碰撞方式 · 上下拖车调质量',sound:'上下拖动波形调振幅，点击切换波形',medium:'点击模型切换介质',
  echo:'水平拖动反射面',noise:'横拖探头改距离 · 点探头加倍 · 竖拖音箱调参考声级',shadow:'左右拖动蓝色遮挡物',pinhole:'左右拖动物体或光屏',
  reflection:'拖动光源改变入射角，点击换边',refraction:'拖动光源调节角度，点击交换介质',mirror:'左右拖动物体改变物距',
  lens:'左右拖橙色物体调物距，拖焦点调焦距',prism:'横拖棱镜调顶角，点击换材质',thermometer:'上下拖动温度计改变示数',
  gasLaw:'拖动活塞调节体积',gasIso:'拖动活塞调节体积',firstLaw:'上下拖活塞改变外界做功',
  ohm:'点击开关，左右拖动电源或电阻',circuit:'点击右侧开关，横拖电阻调整阻值',rheostat:'拖动滑片或点选线圈位置',
  voltammetry:'点击 A 表切换接法，点 V 表切换电表模型',lamp:'点击灯泡开关，左右拖动调压',internal:'左右拖动电阻改变阻值',
  compass:'点刻度移动磁针 · 拖磁针环绕 · 点磁体翻转磁极',solenoid:'点击线圈改变电流方向',motor:'点转子换向 · 拖磁极调磁场 · ⊙ 电流向外，⊗ 向里',induction:'点击绿色导体棒切换方向',
  coulomb:'横拖电荷改变间距，点击右球换电性',capacitor:'左右拖动极板改变间距',transformer:'点击铁芯交换原、副线圈匝数',
  impulsePlot:'横拖小球调缓冲时间 · 点球调冲量 · 观察面积',elasticWave:'横拖振子改变位移 · 点按反向 · 拖弹簧调劲度系数'
 };
 const hints={
   molecule:physics?'粒子运动为简化示意':'转动模型观察键角和相对位置',carbonRail:'连接关系示意，未按实际键角绘制',
   balance:'球表示原子计数，核对反应两侧',relativeMass:'按元素分列统计原子',moleCount:'展示单个分子的原子组成',elementFraction:'按化学式统计原子组成',
   lens:'比较物距、像距与焦距的关系',fiberLimit:'临界角边界示意',weakPh:'颜色为酸性强弱示意',decayRate:'100 个图标按剩余比例取整',periodAtom:'100 个圆球表示相对丰度',solenoid:'线圈匝数按比例简化',
   ohm:'改变电压或电阻，观察电流变化',bendingB:'半径变化示意，读数以参数为准',gravity:'球体与轨道按比例，卫星放大显示',
   reactionHeat:'比较反应物、过渡态和生成物能量',projectile:'水平方向匀速，竖直方向自由落体',
   lamp:'发光强度为功率示意',saltFraction:'液面高度示意质量，颜色仅作区分',dilution:'液面按质量比例示意',conserve:'比较固体和逸出气体的质量',
   quantum:'观察是否有光电子发射',dynamicEquilibrium:'微粒数按浓度比例取整',equilibriumShift:'微粒数按浓度比例取整',catalysis:'微粒数按浓度比例取整'
 };

 // Retain a stable comparison frame during playback. Only reframe after a change
 // of apparatus, and only when larger geometry would otherwise leave the view.
 const adapt = new Set(('crystals solutionDrop molarity weakPh yieldLimit purityBar reactionHeat ppt pulley efficiency pressure pendulum spring resistance incline fall projectile energy circular gravity echo noise standing doppler mirror pinhole lens conduit conduction compass coulomb beatsAir atomicLines malusLaw bendingB reflection shadow valence freeEnergy relativeMass moleCount elementFraction carbonRail molecule').split(' '));
 const view=views[id]||[.327,.285,1];
 const basis=new T.Matrix4().lookAt(vec(view),vec([0,0,0]),up).invert(),pt=new T.Vector3(),mat=new T.Matrix4();
 let bounds=null,sig='';
 function updated(state,t0=0,s0=true){
   render(state,t0,s0);
   if(!adapt.has(id))return;
   const now=JSON.stringify(state)+s0;if(now===sig)return;sig=now;
   group.position.set(0,0,0);group.scale.setScalar(1);group.updateMatrixWorld(true);
   let frame=new T.Box3(),local=new T.Box3();
   group.traverseVisible(o=>{
     if(!o.isMesh)return;
     const g=o.geometry;
     if(!g.boundingBox)g.computeBoundingBox();
     frame.union(local.copy(g.boundingBox).applyMatrix4(o.matrixWorld))
   });
   const mid=frame.getCenter(new T.Vector3());let bx=new T.Box3();
   group.traverseVisible(o=>{
     if(!o.isMesh)return;
     const pos=o.geometry.attributes.position;
     mat.copy(o.matrixWorld);mat.elements[12]-=mid.x;mat.elements[13]-=mid.y;mat.elements[14]-=mid.z;mat.premultiply(basis);
     for(let j=0;j<pos.count;j+=max(1,Math.floor(pos.count/2268)))bx.expandByPoint(pt.fromBufferAttribute(pos,j).applyMatrix4(mat))
   });
   const x=max(abs(bx.min.x),abs(bx.max.x)),y=max(abs(bx.min.y),abs(bx.max.y));
   if(!bounds){bounds={mid,x,y};return}
   const factor=min(1,1.061*max(bounds.x,bounds.y*.81)/x,1.08*max(bounds.y,bounds.x*.465)/y);
   group.scale.setScalar(factor);group.position.copy(bounds.mid).addScaledVector(mid,-factor)
 }
 focus(group,m.name,m.formula||m.question);
 const controls={
    pulley:['增加绳段',()=>({n:q.n===4?2:q.n+1})],ohm:['开合开关',()=>({on:1-q.on})],circuit:['切换接法',()=>({mode:1-q.mode})],
    solenoid:['改变电流方向',()=>({rev:1-q.rev})],compass:['调换磁极',()=>({flip:1-q.flip})],
    motor:['反向供电',()=>({rev:1-q.rev})],induction:['导体换向',()=>({rev:1-q.rev})],coulomb:['改变电性',()=>({q2:q.q2^1})],
    reflection:['切换光源',()=>({side:1-q.side})],refraction:['交换介质',()=>({above:q.below,below:q.above})],
    prism:['更换玻璃',()=>({mat:1-q.mat})],buoy:['调至悬浮',()=>({rho:q.fluid})],
    molecule:physics?null:['球棍 / 填充',()=>({style:1-q.style})],phColor:['更换指示剂',()=>({which:(q.which+1)%3})],
    carbonRail:['改变首键',()=>({b:(q.b+1)%3})],balance:['配平',()=>{const [a,b,c]=[[4,3,2],[1,3,2],[2,1,2]][q.eq];return {a,b,c}}]
 };
 const action=controls[id];
 const actions=action?[{name:action[0],run(){params(action[1]())}}]:[];
 let preview
 if(physics&&['doppler','echo','standing','superpose','waveSpeed'].includes(id)){
   preview=audition(env)
   const hear=(name,play)=>actions.push({name,async run(){if(await preview.open())play(preview)}})
   if(id==='doppler'){
    hear('听声源',a=>a.mode(q.f,.74,1.31,.302))
    hear('听接收端',a=>a.mode(340*q.f/(340-q.v),.74,1.31,.302))
   }else if(id==='echo'){
    hear('听往返回声',a=>{
     // Sonar pulse followed after the physical two-way time, independent of visual playback.
     for(let j=0;j<=1;j++)a.mode(925,.874-.306*j,.048,.007,j*2*q.d/q.v)
    })
   }else if(id==='standing'){
    hear('听当前振动',a=>a.mode(q.v*q.k/(2*q.L),.772,1.84,.417))
   }else if(id==='waveSpeed'){
    hear('试听当前频率',a=>a.mode(q.f,.721,1.31,.312))
   }else{
    hear('听 A 波',a=>a.mode(q.f,.479,1.57,.423))
    hear('听叠加波',a=>{
     const ratio=Math.hypot(1+q.b*cos(q.ph*rad),q.b*sin(q.ph*rad))
     if(ratio<1e-6)env.explain('完全相消','同频、等幅、相位相差 180°，理想叠加的振幅为零。')
     else a.mode(q.f,.479*ratio,1.57,.423)
    })
   }
 }

 return {actions,view,dragAnchors,fit:['compass','gravity','doppler','nuclide'].includes(id)?1.275:1.151,hint:(physics?gestures[id]:chemGestures[id])||hints[id]||'',update:updated,dispose(){preview?.close();chart.dispose();terrain?.dispose();terrain?.source?.data?.close?.();for(const geometry of Object.values(geos))geometry.dispose()}}
}

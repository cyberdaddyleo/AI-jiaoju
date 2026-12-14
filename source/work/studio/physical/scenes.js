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
 if(subject==='chem'&&['electron','nuclide','ion'].includes(id)){
   const tpl=await load('orbit.glb');
   const copy=(name,to=root)=>{let o=tpl.getObjectByName(name).clone();o.position.set(0,0,0);to.add(o);return o};
   const nuc=new T.Group();root.add(nuc);
   const nuclear=id==='nuclide';
   const group=(name,count)=>Array.from({length:count},()=>copy(name,nuc));
   let protons=group('Proton',20),neutrons=group('Neutron',24);
   protons.forEach(o=>focus(o,'质子','带一个单位正电荷，质子数决定元素种类。'));
   neutrons.forEach(o=>focus(o,'中子','中子不带电。质子数相同、中子数不同的同种元素的不同原子互称同位素。'));
   if(nuclear){
     protons.forEach(o=>o.userData.pick=()=>params({z:state.z%10+1}));
     neutrons.forEach(o=>o.userData.pick=()=>params({n:(state.n+1)%13}));
   }
   const shells=nuclear?[]:[2,8,8,2].map((capacity,j)=>{
      let r=1.56+j*.815,ring=new T.Group();root.add(ring);
      let rail=copy(j?'Ring2':'Ring1',ring);rail.scale.setScalar(r/(j?2.45:1.56));
      rail.traverse(o=>{if(o.isMesh){o.material=o.material.clone();o.material.color.set([0x4395ef,0x486aba,0x8e79cf,0xd18338][j]);o.material.metalness=0}});
      let dots=Array.from({length:capacity},()=>copy('Electron',ring));
      dots.forEach(o=>focus(o,'电子','每个蓝色小球表示一个电子，圆环只表示分层排布，运动不代表实际轨迹。'));
      dots.forEach(o=>o.userData.pick=()=>params(id==='electron'?{z:state.z%20+1}:{gain:state.gain===2?-2:state.gain+1}));
      return {capacity,r,ring,dots};
   });
   const tag=mark('原子核',[0,1,0],ink),tag2=mark(nuclear?'中子':'电子层',[0,-1,0],blue);
   let separated=false,prev='',state=p;
   function paint(q,t,show){
     state=q;
     const z=id==='ion'?[11,12,8,17][q.i]:q.z;
     const n=nuclear?q.n:[0,2,4,5,6,6,7,8,10,10,12,12,14,14,16,16,18,22,20,20][z-1];
     const count=z+n,N=z+(q.gain||0),s=symbols[z-1];
     let key=[z,n,separated].join('/');
     if(prev!==key){
       prev=key;protons.forEach((o,i)=>o.visible=i<z);neutrons.forEach((o,i)=>o.visible=i<n);
       let a=0,b=0;const dist=count===1?0:.128*sqrt(count);
       for(let j=0;j<count;j++){
          let isP=Math.floor((j+1)*z/count)>Math.floor(j*z/count);
          const o=isP?protons[a++]:neutrons[b++],u=(j+.5)*2/count-1,angle=j*2.399963,r=sqrt(1-u*u)*dist;
          o.position.set(r*cos(angle),u*dist,r*sin(angle));
       }
     }
     const out=nuclear?1:1/max(2.375,1.56+.815*(N>18?3:N>10?2:N>2?1:0))*2.375;
     nuc.scale.setScalar(nuclear?2.48:out*.92);
     nuc.rotation.y=t*.25;
     if(separated){
       for(const set of [protons,neutrons])set.forEach((o,i)=>{if(o.visible)o.position.set((i%5-2)*.48,(set===protons?1:-1)*(.34+.485*Math.floor(i/5)),0)});
       nuc.rotation.y=0;nuc.scale.setScalar(nuclear?1.6:1.08);
     }
     let remaining=N,levels=[];
     for(let j=0;j<shells.length;j++){
       const {capacity,r,ring,dots}=shells[j];const num=Math.min(capacity,remaining);remaining-=num;ring.visible=!!num&&!separated;
       if(num)levels.push(num);
       ring.scale.setScalar(out);ring.rotation.set(q.style?0:[-.62,.43,-.43,.43][j],q.style?0:[.28,-.25,.17,-.12][j],q.style?0:(38-5*j)*t*rad);
       dots.forEach((o,i)=>{o.visible=i<num;if(!o.visible)return;const a=2*PI*i/num+.26+j*.16;o.position.set(r*cos(a),r*sin(a),0);o.scale.setScalar(1.18/out)});
     }
     const spread=separated||nuclear;
     const unit=(q.gain||0)===0?'':(['²⁺','⁺','','⁻','²⁻'][q.gain+2]);
     const extent=nuclear?max(.85,.32*sqrt(count)+.9):2.5;
     const y=separated?max(1.15,(Math.ceil(max(z,n)/5)-1)*.5+.84)*(nuclear?1.6:1.08):extent;
     guide(tag,0,y,0,spread?'质子 '+z:s+unit+'   ·   '+z+' 个质子',show);
     guide(tag2,0,-y,0,spread?'中子 '+n:'电子排布   '+levels.join(' · '),show);
   }
   let last=[p,0,true];
   return {view:[.21,.15,1],fit:nuclear?1.28:1.175,hint:nuclear?'点击核子增加同类粒子，达到上限后重置':id==='electron'?'点蓝色电子切换元素，点原子核查看说明':'点蓝色电子改变得失电子数',
   update(q,t,show){last=[q,t,show];paint(...last)},
   actions:[{name:'拆合原子核',run(){separated=!separated;prev='';paint(...last)}}]};
 }
 return exhibit(env,mark);
}

// A small retained geometry pool lets parameters change as the original simulation runs.
function exhibit(env,mark){
 const {T,subject,id,m,p,root,focus,params}=env,physics=subject==='phy';
 const vec=a=>new T.Vector3(...a),up=vec([0,1,0]),mixed=(a,b,k)=>new T.Color(a).lerp(new T.Color(b),bound(k)).getHex();
 let pool=[],geos={},li=[],used=0,nl=0,t=0,show=true,q=p,values=[],time=0;
 const group=new T.Group();root.add(group);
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
 function clearControls(o){o.userData.drag=o.userData.pick=o.userData.cursor=o.userData.adjust=undefined}
 function boxGeo(){
   const geo=new T.BoxGeometry(1,1,1,5,5,5),a=geo.attributes.position,n=geo.attributes.normal;
   for(let i=0;i<a.count;i++){
     let v=new T.Vector3().fromBufferAttribute(a,i); for(const j of ['x','y','z'])if(abs(v[j])>.29&&abs(v[j])<.49)v[j]=Math.sign(v[j])*.422; const k=v.clone().clampScalar(-.422,.422);
     v.sub(k);
     v.normalize();n.setXYZ(i,v.x,v.y,v.z);v.multiplyScalar(.078).add(k);a.setXYZ(i,v.x,v.y,v.z)
   }
   return geo
 }
 function geo(s){if(!geos[s])geos[s]=({
   round:boxGeo,box:()=>new T.BoxGeometry(),ball:()=>new T.SphereGeometry(1,32,20),dot:()=>new T.SphereGeometry(1,12,9),cyl:()=>new T.CylinderGeometry(1,1,1,36),shaft:()=>new T.CylinderGeometry(1,1,1,10),cone:()=>new T.ConeGeometry(1,1,24),ring:()=>new T.TorusGeometry(1,.024,9,80),tire:()=>new T.TorusGeometry(1,.086,10,64),tri:()=>new T.CylinderGeometry(1,1,1,3),shard:()=>new T.OctahedronGeometry(1)})[s]();return geos[s]}
 function part(s,col,xyz,scale,opacity=1,lum=0){
    let o=pool[used++];
    if(!o){
      o=new T.Mesh(geo(s),new T.MeshStandardMaterial({roughness:.32,metalness:.069}));
      group.add(o);pool.push(o)
    }else o.geometry=geo(s);
    clearControls(o);
    const a=o.material;a.color.set(col);a.emissive.set(col);a.emissiveIntensity=lum;a.opacity=opacity;
    if(a.transparent!==(opacity<1)){a.transparent=opacity<1;a.depthWrite=!a.transparent;a.needsUpdate=true}
    o.visible=opacity>.001&&scale.every(x=>abs(x)>.00001);o.position.set(...xyz);o.scale.set(...scale);o.rotation.set(0,0,0);
    return o;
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
   const idx=nt++,sides=8;
   let o=tubes[idx];
   if(!o){
     o=new T.Mesh(new T.BufferGeometry(),new T.MeshStandardMaterial({roughness:.27,metalness:.11}));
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
   if(!o){o=mark(text,[x,y,z],color,group);li.push(o)}
   if(o.element?.style)o.element.style.color=color;guide(o,x,y,z,text,always||show);
 }
 function read(i){const row=values[i];return row?row[0]+'  '+row[1]+(row[2]?' '+row[2]:''):''}
 function val(i){return parseFloat(values[i]?.[1])||0}
 function v(i){return values[i]?.[1]}
 const fix=(n,k=2)=>String(+n.toFixed(k));
 const wrap=n=>n-Math.floor(n);
 function support(x,y,z,w,d,h=.14){
    box(x,y-h/2,z,w,h,d,0x436182);
    box(x,y+.005,z,w*.992,.024,d*.98,0xd4e2e9);
    for(let i of [-1,1])for(let j of [-1,1])cyl(x+i*w*.406,y-h-.046,z+j*d*.38,min(d*.1,.117),.105,D);
 }
 function gauge(x,y,z,h,n,col=M){for(let i=0;i<=n;i++)box(x,y+i*h/n,z,i%5===0?.23:.10,.017,.019,col,1,false)}
 function beaker(x,y,z,r,h,level,col=C,alpha=.52){
   cyl(x,y+h/2,z,r,h,0x8cdaf9,'y',.115);
   ring(x,y+h,z,r,L,'y');ring(x,y+.04,z,r,L,'y');
   cyl(x,y+.03,z,r,.067,L,'y',.38);
   const s=h*bound(level,.00,.97);
   if(s>.001){cyl(x,y+s/2+.043,z,r*.97,s,col,'y',alpha);ring(x,y+s+.043,z,r*.96,col,'y',false,.7)}
   gauge(x,y+.144,z+r+.01,h-.32,10,D);
   return y+s+.043;
 }
 function lattice(x,y,z,n,col,r=.1){
   for(let i=0;i<n;i++){
     const a=i*2.3999,k=sqrt((i+.3)/n)*.8;
     let o=part('shard',col,[x+k*cos(a),y+r*(.85+sin(5*i)*.26),z+k*sin(a)],[r,r*1.16,r]);o.rotation.set(.13,i*.55,.31)
   }
 }
 function car(x,y,z,c,w=1,h=.36){
   box(x,y+.2+h/2,z,w,h,.675,c);
   box(x,y+.21+h,z,w*.65,.046,.47,W);
   box(x,y+.2,z,w,.085,.69,0x274565);
   for(let i of [-1,1])for(let k of [-1,1]){
      let xx=x+i*w*.32;cyl(xx,y+.148,z+k*.337,.148,.117,D,'z');
      cyl(xx,y+.148,z+k*.406,.08,.031,L,'z');
      cyl(xx,y+.148,z+k*.426,.036,.025,c,'z')
   }
 }
 function spring(a,b,r,n,col=0xbe6837){
   return curve(max(44,n*14),u=>[a+(b-a)*u,r*cos(u*2*n*PI),r*sin(u*2*n*PI)],.038,col)
 }
 function dashed(a,b,n,col=M,r=.012){
   const u=vec(a),v=vec(b);
   for(let i=0;i<n;i++)rod(u.clone().lerp(v,i/n).toArray(),u.clone().lerp(v,(i+.53)/n).toArray(),r,col,.7)
 }
 function bars(items,w=1.15,unit=''){
   const m=max(...items.map(x=>abs(x[1])),.001),width=items.length*1.74;
   support(0,0,0,width,1.56);
   items.forEach(([text,value,col],i)=>{
      let x=(i-(items.length-1)/2)*1.74,h=value/m*2.35;
      box(x,h/2+.025,0,w,max(.02,abs(h)),.91,col);
      const bar=pool[used-1];
      if(id==='fuel')bind(bar,i===0?vert('kg',.58):vert('eta',i===1?.0235:-.0235));
      if(id==='valence')bind(bar,vert('x',.335),cycle('i',4));
      if(id==='yieldLimit')bind(bar,i===0?vert('a',.51):vert('k',.364));
      if(id==='freeEnergy')bind(bar,i===0?vert('k',.015):vert('a',i===1?.0055:-.0055));
      tag(text+' '+fix(value)+unit,x,h+Math.sign(h||1)*.43,0,ink)
   })
 }
 function render(a,b=0,c=true){
   q=a;t=b;show=c;used=nl=nt=0;
   values=m.read?m.read(q,t):[];
   time=bound(t/(m.duration?.(q)||1));
   spec();
   for(let i=used;i<pool.length;i++){let o=pool[i];o.visible=false;o.position.set(0,0,0);o.scale.setScalar(0)}
   for(let i=nl;i<li.length;i++)li[i].visible=false;
   for(let i=nt;i<tubes.length;i++)tubes[i].visible=false
 }


 const phy={
 pulley(){
   const {n,h,G:g}=q,dy=.1+h*1.72,H=2.64,step=.82;
   const wheel=(x,y,clr)=>{
      const start=used;
      cyl(x,y,0,.408,.14,clr,'z');
      for(let k of [-1,1]){
        cyl(x,y,k*.083,.43,.038,clr,'z');cyl(x,y,k*.117,.31,.035,W,'z');
        cyl(x,y,k*.145,.132,.052,L,'z');cyl(x,y,k*.19,.068,.048,D,'z');
      }
      zone(start,clr===O?vert('h',1.72):null,cycle('n',3,2));
   };
   box(0,3.48,0,3.85,.16,.72,D);
   const base=-n*step/2;
   const rope=(x,y1,y2)=>rod([x,y1,0],[x,y2,0],.031,0x9a5526);
   let low=[];
   for(let i=0;i<n;i++){
      const fixed=(n-i)%2===1,x=base+step*(i+.5),y=fixed?H:dy;
      const pos=base+step*i;
      rope(pos,dy,i||fixed?H:3.45);
      wheel(x,y,fixed?B:O);
      for(let j of [-1,1])box(x,(y+(fixed?3.46:dy-.63))*.5,j*.165,.089,fixed?3.46-y:.63,.054,M);
      if(!fixed)low.push(x);
      curve(32,u=>[x-.41*cos(u*PI),y+(fixed?1:-1)*.41*sin(u*PI),0],.031,0x9a5526)
   }
   if(n%2){low.push(base);rope(base,dy,dy-.63)}else{cyl(base,3.38,0,.084,.175,M)}
   const cx=(min(...low)+max(...low))/2;
   const lift=used;
   box(cx,dy-.63,0,max(.47,max(...low)-min(...low)+.19),.125,.46,D);
   cyl(cx,dy-.89,0,.04,.47,L);
   const wg=.63+g/400;box(cx,dy-1.37,0,wg,.57,.69,B);
   zone(lift,vert('h',1.72));const pull=used;
   const x=-base,y=2.05-h*n*1.3;rope(x,H,y);cyl(x,y,0,.086,.22,R);arrow([x,y-.15,0],[x,y-.77,0],R,.044);
   zone(pull,vert('h',-1.3*n));
   tag('物重 '+g+' N',cx,dy-2,0);tag(read(0),x+.19,y-1.08,0,orange);
 },
 efficiency(){
   let h=q.h*.65;
   support(0,-.12,0,4,1.3);
   box(-1.36,2,0,.27,4.16,.41,M);box(-.35,4.04,0,2.38,.20,.53,D);
   cyl(.35,3.84,0,.27,.36,B,'z');cyl(.35,3.84,.195,.104,.06,L,'z');
   rod([.35,3.71,0],[.35,h+.34,0],.025,M);
   const basket=used;
   box(.35,h,0,1.94,.19,1.18,O);
   for(let i of [-1,1])for(let j of [-1,1])rod([.35,h+.49,0],[.35+i*.85,h,j*.5],.022,M);
   for(let i=0;i<Math.ceil(q.load/100);i++){let x=i%3,z=Math.floor(i/3);box(.35+(x-1)*.48,h+.275,(z-.5)*.43,.432,.369,.403,B)}
   arrow([1.64,0,0],[1.64,h,0],A);
   zone(basket,vert('h',.65));
   tag(q.h+' m',1.68,h+.37,0);tag('机械效率 '+v(2)+'%',-.41,-.67,0);
 },
 buoy(){
   const side=1.09*Math.cbrt(q.vol),ratio=q.rho/q.fluid,d=q.vol*min(ratio,1),water=2.51+d*.114;
   support(0,0,0,4.27,2.32);
   box(0,water/2+.035,0,3.91,water,1.98,C,.29,false);
   for(let i of [-1,1]){
      box(i*1.995,1.704,0,.078,3.4,2.094,L,.29,false);box(0,1.704,i*1.03,4.048,3.4,.07,L,.088,false);
      box(i*1.995,3.413,0,.084,.054,2.14,M);box(0,3.413,i*1.03,4.068,.058,.079,M)
   }
   gauge(-1.69,.215,1.082,2.94,20);
   for(let i=-3;i<=3;i++)box(i*.246,.198,0,.119,.09,1.71,0x60788d);
   const y=ratio<1?water+.035+side*(.5-ratio):ratio===1?1.42:.243+side/2;
   bind(box(0,y,0,side,side,side,ratio<=1?0xe79b3c:O),vert('rho',-1.53));
   if(show){
     const top=1.47*val(0)/max(val(0),val(1)),z=side/2+.092;
     arrow([-.24,y,z],[-.24,y+top,z],B,.049);arrow([.24,y,z],[.24,y-1.47,z],R,.049);
     if(ratio>1)arrow([.97,.24,z],[.97,.24+1.47-top,z],G,.046)
   }
   tag(read(0),-.96,y+.77,1.2,blue);tag(read(1),.89,y-.55,1.2,orange)
 },
 density(){
   const x=1.12;
   for(const i of [-x,x]){
     const glass=used;
     const h=beaker(i,0,0,.86,3.55,(q.w+(i>0?q.V:0))/150,C,.35);
     cyl(i,-.075,0,1,.15,D);
     zone(glass,vert(i<0?'w':'V',3.55/150));
     tag((i<0?q.w:q.w+q.V)+' mL',i,h+.41,.45,i<0?blue:orange)
   }
   const r=.168*Math.cbrt(q.V);
   bind(ball(x,r+.093,0,r,O),vert('V',3.55/150));rod([x,r+.12,0],[x,3.95,0],.016,D);
   tag(read(2),0,-.67,0)
 },
 pressure(){
   const side=sqrt(q.a)*.088;support(0,-.75,0,4.25,2.89);
   box(0,-.374,0,4,.75,2.68,0x9bd5da);box(0,.074,0,side,.141,side,O);
   box(0,.522,0,side*.966,.76,side*.966,0x5577ae);
   zone(used-2,(s,dx,dy,anchor)=>({a:(max(0,sqrt(s.a)*.088+2*dx*(anchor.x<0?-1:1))/.088)**2}));
   arrow([0,1.28+q.f*.0021,0],[0,.92,0],R,.065);
   zone(used-2,vert('f',.0021));
   tag(read(0),0,1.7+q.f*.0021,0,orange);tag(read(2),0,-.33,1.37,blue)
 },
 hydro(){
   const y=.55+(5-q.h)*.56;
   support(0,0,0,3.38,3.38);
   beaker(0,0,0,1.49,3.93,3.307/3.93,mixed(C,B,(q.rho-800)/400),.32);
   cyl(.52,(y+4.36)/2,0,.061,4.36-y,M);ball(.52,y,0,.256,O);zone(used-2,vert('h',-.56));
   if(show)for(let a=0;a<6;a++){let k=a*PI/3;let u=r=>[.52+r*cos(k),y+r*sin(k),0];arrow(u(.30+val(2)*.011),u(.26),B,.029)}
   tag(read(0),.78,y+.32,.59);tag(read(2),-.25,-.61,0)
 },
 spring(){
   const y=2.64-1.245-val(1)*.125;
   box(0,3,0,2.54,.174,.54,D);cyl(0,2.78,0,.048,.37,M);
   curve(170,u=>[.312*cos(u*22*PI),2.64+(y-2.64)*u,.312*sin(u*22*PI)],.048,0xb4672b);
   cyl(0,y-.22,0,.042,.5,M);if(q.force)cyl(0,y-.64,0,.385,.43,O);
   const tension=vert('force',-12.5/q.k);bind(tubes[nt-1],tension);
   zone(used-(q.force?2:1),tension);
   box(-.83,.721,0,.411,4.25,.117,0xffce7c);gauge(-.78,-1.17,.061,3.75,30);
   arrow([-.12,y,0],[-.68,y,0],R);zone(used-2,tension);
   tag(read(1),.77,y-.07,0,orange);tag(read(0),.14,y-1.23,0)
 },
 resultant(){
   car(0,.08,0,D,1.56,.67);support(0,.04,0,6,1.22);
   if(q.l){arrow([-.81,.64,0],[-.81-q.l*.206,.64,0],B,.065);zone(used-2,horiz('l',-.206))}
   if(q.r){arrow([.81,.64,0],[.81+q.r*.206,.64,0],O,.065);zone(used-2,horiz('r',.206))}
   for(const d of [-1,1])bind(ball(.81*d,.64,0,.113,d<0?B:O),horiz(d<0?'l':'r',d*.206));
   tag(read(0),-1.84,1.31,0,blue);tag(read(1),1.84,1.31,0,orange);tag(read(2),0,-.81,0)
 },
 uniform(){
   for(let i=0;i<2;i++){
     let z=i?-.95:.95,x=-3.03+val(i)*.207;
     support(0,0,z,7.8,1.27);const start=used;car(x,.031,z,i?O:B,1.18,.445);zone(start,horiz(i?'b':'a',.627));tag(read(i),x,1.12,z,i?orange:blue)
   }
 },
 pendulum(){
   const L0=q.len*2.29,th=q.amp*rad*cos(t*sqrt(q.g/q.len)),x=L0*sin(th),y=3.7-L0*cos(th);
   support(0,-.47,0,3,1.85);
   box(-1.21,1.84,-.336,.15,4.62,.245,D);box(-.34,4.02,-.245,1.93,.214,.55,M);
   ring(0,3.818,0,.118,D,'z',true);rod([0,3.7,0],[x,y,0],.022,M);
   ball(x,y,0,.221*Math.cbrt(q.mass/90),B);zone(used-2,vert('len',-2.29));
   if(show){dashed([0,3.7,.057],[0,3.7-L0,.057],12,L);curve(24,u=>[L0*sin((2*u-1)*q.amp*rad),3.7-L0*cos((2*u-1)*q.amp*rad),0],.014,O)}
   tag(read(1),.79,3.14,0);tag(read(0),x+.382,y-.573,0,blue)
 },
 incline(){
   const a=q.angle*rad,c=cos(a),s=sin(a),u=-2.35+4.7*val(2)/3;
   box(0,0,0,5.95,.175,1.47,D).rotation.z=-a;
   const ramp=(s,dx,dy,anchor)=>({angle:s.angle+dy*(anchor.x>0?-1:1)*22});
   bind(pool[used-1],ramp);
   rod([-2.78*c,2.78*s,0],[-2.78*c,-2.98*s-.07,0],.093,M);support(0,-2.98*s-.08,0,6,1.52);
   const h=.44+.104*q.m;
   const x=u*c+(h/2+.09)*s,y=-u*s+(h/2+.09)*c;
   box(x,y,0,1.08,h,1,O).rotation.z=-a;bind(pool[used-1],ramp);
   if(show)arrow([x,y,.55],[x,y-1.27,.55],R);
   tag(read(2),x,y+.96,0);tag(q.angle+'°',2.52,-2.98*s-.59,0)
 },
 newton(){
   support(0,0,0,8,1.37);const x=-3.16+val(2)*.174;
   const carStart=used;
   car(x,.033,0,B,1.12,.49);for(let i=1;i<q.m;i++)box(x,.746+(i-.51)*.19,0,.84,.18,.5,L);
   arrow([x+.54,.475,0],[x+.54+q.f*.167,.475,0],R,.052);zone(carStart,horiz('f',.167));
   tag(read(0),x,1.749,0,blue);tag(read(2),0,-.672,0)
 },
 fall(){
   const h=q.h/10,y=h-val(0)/10;
   support(0,-.24,0,2.54,1.565);box(-.74,h/2,0,.34,h+.173,.117,0xffc060);gauge(-.67,0,.068,h,q.h/5);
   ball(.36,y,0,.224,B);zone(0,vert('h',.1));dashed([.36,h,0],[.36,y,0],10,L);
   tag(read(0),1.15,y+.48,0);tag('高度 '+q.h+' m',-.71,h+.426,0)
 },
 projectile(){
   const tot=q.v*sqrt(q.h/5),k=min(5.62/tot,3.53/q.h),h=q.h*k,end=tot*k,x0=-end*.5;
   support((end-.65)/2+x0,-.175,0,end+2.03,1.43);
   box(x0-.55,h/2-.16,0,1.1,h,1.1,D);ball(x0+val(0)*k,h-val(1)*k,0,.158,O);zone(used-2,vert('h',.128));
   if(show)curve(62,u=>[x0+end*u,h*(1-u*u),0],.023,B,.49);
   tag(read(0),x0+end/2,-.727,0,blue);tag(read(1),x0-.263,h+.46,0,orange)
 },
 energy(){
   const y=.17*max(0,q.v*t-5*t*t);
   support(0,-.32,0,4.41,1.64);
   const h=.17*q.v*q.v/20;
   dashed([-1.31,0,0],[-1.31,h,0],13,M);ball(-1.31,y,0,.232*Math.cbrt(q.m),O);zone(used-14,vert('v',.205));
   const ht=bound(y/h)*2.94;
   for(const [x,v,c] of [[.32,2.94-ht,B],[1.45,ht,A]]){
     box(x,-.306+v/2,0,.66,max(.012,v),.699,c);
     tag(read(x<1?0:1),x,-.856,0)
   }
 },
 circular(){
   let a=2*PI*t/q.T,r=q.r;
   ring(0,0,0,r,M);cyl(0,0,0,.149,.32,D,'z');
   let x=r*cos(a),y=r*sin(a);
   rod([0,0,0],[x,y,0],.028,M);ball(x,y,0,.184*Math.cbrt(q.m),O);
   zone(0,(s,dx,dy,a,b)=>({r:s.r+Math.hypot(b.x,b.y)-Math.hypot(a.x,a.y)}));
   if(show){arrow([x,y,.223],[.23*x,.23*y,.223],R);arrow([x,y,.223],[x-sin(a),y+cos(a),.223],B)}
   tag(read(2),0,-r-.54,0)
 },
 gravity(){
   let r=q.r/5200,ang=2*PI*time,x=r*cos(ang),z=r*sin(ang);
   ball(0,0,0,6400/5200,0x1669c5);ball(0,0,0,6480/5200,C,.113);
   for(let u of [-.96,-.57,0,.57,.96])ring(0,u,0,sqrt(1.52-u*u),C,'y',false,.51);
   const orbitStart=used;
   ring(0,0,0,r,0x789fc1,'y',false,.68);
   box(x,0,z,.278,.282,.292,Y);box(x,0,z,.098,.074,1.1,M);
   for(let i of [-1,1])box(x,0,z+i*.41,.27,.055,.424,D);
   if(show)arrow([x,.17,z],[x*.52,.17,z*.52],O);
   zone(orbitStart,Object.assign((s,dx,dy,a,b)=>({r:s.r+5200*(Math.hypot(b.x,b.z)-Math.hypot(a.x,a.z))}),{xz:true}));
   tag('卫星 '+q.m+' kg',x,.573,z);tag(read(1),0,-1.73,0)
 },
 collision(){
   support(0,0,0,8.19,1.4);const dt=max(0,t-4/q.v);
   let a=-3.23+.72*(min(4,q.v*t)+val(0)*dt),b=.65+.72*val(1)*dt;
   car(a,.026,0,B,1,.224+.137*q.a);car(b,.026,0,O,1,.224+.137*q.b);
   zone(0,null,toggle('e'));
   tag('甲 '+v(0)+' m/s',a-.33,1.467,0,blue);tag('乙 '+v(1)+' m/s',b+.33,1.467,0,orange)
 },


 sound(){
   speaker(-3.31,0,0);const cycles=q.freq*.004;
   rod([-2.65,0,0],[3.44,0,0],.014,L);
   const f=u=>{let a=2*PI*(u*cycles-t*q.freq/500);return q.amp*.012*[sin(a),2/PI*Math.asin(sin(a)),Math.tanh(40*sin(a))][q.wave]};
   curve(227,u=>[-2.65+6*u,f(u),0],.037,B);
   for(let i=0;i<19;i++){let x=-2.65+i/3;ball(x,f(i/18),0,.06,i===9?O:B)}
   zone(0,vert('amp',.012),cycle('wave',3));bind(tubes[nt-1],vert('amp',.012));
   tag(read(0),0,1.83,0);tag(read(1),0,-1.79,0)
 },
 medium(){
   speaker(-3.36,0,0);box(.39,0,0,6.11,2.074,1.44,[C,B,M,L][q.mat],q.mat===3?.11:.152,false);
   if(q.mat!==3)for(let j=0;j<5;j++)for(let i=0;i<29;i++){
      let x=-2.34+i*.196,y=(j-2)*.33,a=2*PI*(i*(.126/val(2))-q.f*t/500);
      ball(x+.122*sin(a),y,.098*sin(.2*i+j),.068,j===2&&i===14?O:B);
   }
   zone(0,null,cycle('mat',4));
   tag('传播介质 · '+v(0),.42,1.59,0);tag(q.mat===3?'真空不能传声':read(2),.42,-1.59,0)
 },
 echo(){
   const x=-1.81+q.d*.028;
   speaker(-3.19,0,0);box(x+.083,0,0,.166,2.77,2.62,D);bind(pool[used-1],horiz('d',.028));
   const w=abs(time*2-1),pulse=x-(x+2.7)*w;
   ring(pulse,0,0,.627,time<.5?B:O,'x',true);
   cyl(pulse,0,0,.624,.029,time<.5?B:O,'x',.23);
   rod([-2.74,0,0],[x,0,0],.016,M);
   tag(read(2),(-2.7+x)/2,1.7,0);tag(read(1),(-2.7+x)/2,-1.7,0)
 },
 noise(){
   const x=-1.62+q.d*.32;
   speaker(-3.47,0,0);const receiver=used;mic(x,0,0);zone(receiver,horiz('d',.32));
   for(let j=0;j<6;j++){
     let y=-2.69+j*.897;
     if(y<=x)ring(y,0,0,.59+j*.13,B,'x',false,.75-j*.067)
   }
   tag(read(1),x,1.38,0,blue);tag(read(0),(-2.83+x)/2,-1.9,0)
 },
 waveSpeed(){
   const λ=q.v/q.f;
   dashed([-3,0,0],[3,0,0],22,L);
   curve(218,u=>[-3+6*u,.74*sin(2*PI*(4*u/λ-t*q.f/500)),0],.039,B);
   if(show){
     let dx=λ*1.5;arrow([-dx/2,1.13,0],[dx/2,1.13,0],O);arrow([dx/2,1.13,0],[-dx/2,1.13,0],O)
   }
   zone(0,horiz('v',.026));bind(tubes[nt-1],horiz('f',.009));
   tag(read(0),0,1.65,0,orange);tag(read(1),0,-1.31,0)
 },
 standing(){
   const l=q.L*2.5;
   for(let i of [-1,1]){
     box(l*i,0,0,.179,2.38,.538,D);cyl(l*i,0,.336,.176,.153,O,'z');zone(used-2,horiz('L',i*2.5));
   }
   const fn=(u,s)=>[-l+2*l*u,.97*sin(q.k*PI*u)*s,.332];
   curve(117,u=>fn(u,cos(2*PI*t*q.v*q.k/(2*q.L)/500)),.045,B);
   if(show){
     for(let i of [-1,1])curve(117,u=>fn(u,i),.018,A,.4);
     for(let j=0;j<=q.k;j++)ball(...fn(j/q.k,0),.094,O)
   }
   for(let j=0;j<nt;j++)bind(tubes[j],null,cycle('k',5,1));
   zone(4,null,cycle('k',5,1));
   tag(read(0),0,1.434,0);tag(read(2),0,-1.486,0)
 },
 superpose(){
   for(let i=0;i<3;i++){
     let y=[1.45,.16,-1.36][i],c=[B,O,A][i];
     rod([-3,y,0],[3,y,0],.013,L);
     curve(145,u=>{let a=PI*2*(3*u-t*q.f/500);return [-3+6*u,y+.447*((i===1?0:sin(a))+(i===0?0:q.b*sin(a+q.ph*rad))),.08]},.031,c);bind(tubes[nt-1],i===0?horiz('f',.009):i===1?horiz('ph',-2/360):vert('b',1.82));
   }
   tag(read(2),0,-2.665,0)
 },
 doppler(){
   const x=-1.007+q.v*t*.00148;
   for(let i=0;i<5;i++){
     const dt=(wrap(q.f*t/500)+i)/q.f,r=340*dt*.537;
     if(r>.018)ring(x-q.v*dt*.537,0,0,r,B,'z',false,.75-i*.089)
   }
   ball(x,0,0,.19,O);zone(0,horiz('v',.018));mic(2.6,0,0);tag(read(0),x,.544,.23,orange);tag(read(1),2.49,1.53,0,blue)
 },
 shadow(){
   let x=q.u-3,h=q.h,H=6*h/q.u;
   ball(-3,0,0,.14,Y,1,.4);box(3.031,0,0,.082,3.74,2.51,L,.24);
   box(x,0,0,.076,h,h*.62,B);bind(pool[used-1],horiz('u',1));box(2.977,0,0,.016,H,H*.62,D,.84,false);
   for(const d of [-1,1])for(const s of [-1,1])rod([-3,0,0],[2.98,d*H/2,s*H*.31],.015,O,.853,.25);
   tag(read(0),x,h*.5+.45,0,blue);tag(read(1),3,H*.5+.434,0)
 },
 pinhole(){
   const x=-q.u/16,y=q.v/16,h=q.h/7,H=h*y/-x;
   for(const side of [-1,1]){
     box(0,side*.826,0,.048,1.519,1.84,D);
     box(0,0,side*.501,.048,.139,.844,D)
   }
   box(y,0,0,.049,2*max(1.5,H+.06),1.84,W,.49);bind(pool[used-1],horiz('v',1/16));
   arrow([x,0,0],[x,h,0],B,.072);zone(used-2,horiz('u',-1/16));arrow([y-.04,0,0],[y-.04,-H,0],R,.052);zone(used-2,horiz('v',1/16));
   rod([x,h,0],[y,-H,0],.019,O,1,.25);rod([x,0,0],[y,0,0],.012,M);
   tag(read(0),x,h+.47,0,blue);tag(read(1),y,-H-.449,0,orange)
 },
 reflection(){optics(false)},
 refraction(){optics(true)},
 mirror(){
   let x=.064*q.u,h=q.h*.084;
   support(0,0,0,2*x+1.24,2.46);
   box(0,1.3,0,.038,2.6,2.07,C,.34);
   for(let i of [-1,1]){
     box(0,1.3,i*1.035,.08,2.67,.052,L);
     arrow([i*x,.035,0],[i*x,h,0],i<0?O:B,.093,i<0?1:.51);zone(used-2,horiz('u',i*.064))
   }
   box(0,2.62,0,.086,.071,2.17,L);
   dashed([-x,h,0],[x,h,0],11,M);
   tag('物体 '+q.u+' cm',-x,h+.483,0,orange);tag('虚像 '+q.u+' cm',x,h+.483,0,blue)
 },
 lens(){
   const {f,u}=q,k=.068;
   const h=.59,inv=1/f-1/u,dx=abs(inv)>.00001?k/inv:0,x=-k*u;
   const mag=dx?dx/x:0;
   ball(0,0,0,1.12,C,.36).scale.set(.224,1.125,1.125);
   ring(0,0,0,1.125,A,'x');
   const right=3.89;
   rod([-3.85,0,0],[right,0,0],.017,L);for(let i of [-1,1])bind(ball(i*k*f,0,0,.097,D),horiz('f',i*k));
   arrow([x,0,0],[x,h,0],O,.069);zone(used-2,horiz('u',-k));
   const end=min(right,abs(x)*1.88/h),limit=min(right,k*f*(1+1.56/h));
   rod([x,h,0],[0,h,0],.023,Y,1,.24);
   rod([0,h,0],[limit,h*(1-limit/(k*f)),0],.021,Y,1,.24);rod([x,h,0],[end,h*end/x,0],.021,R,1,.19);
   if(dx<0){let w=max(-3.86,dx,x*1.8/h);dashed([w,h*(1-w/(k*f)),0],[0,h,0],11,Y,.018);dashed([w,h*w/x,0],[x,h,0],9,R,.018)}
   if(dx&&abs(dx)<3.86&&abs(h*mag)<1.9)arrow([dx,0,0],[dx,h*mag,0],B,.04,dx<0?.64:1);
   tag('物距 '+u+' cm',x,1.11,0,orange);tag(String(v(1)),1.394,-1.35,0,blue)
 },
 vision(){
   const d=1000/(q.eye+q.lens)*.154;
   ball(1.28,0,0,1.294,C,.16);
   ring(1.28,0,0,1.284,M);
   ball(0,0,0,.81,0x23b8ce,.43).scale.set(.169,.89,.89);zone(0,vert('eye',.229));
   if(q.lens!==0){
     ball(-1.23,0,0,1,0x5e91eb,.4).scale.set(.153,1,1);ring(-1.23,0,0,1,B,'x');zone(used-2,vert('lens',.229));
   }
   for(let i=-2;i<=2;i++){
     const h=.317*i;rod([-3.22,h,0],[0,h,0],.019,O);rod([0,h,0],[d,0,0],.021,O)
   }
   ball(d,0,0,.094,R);bind(pool[used-1],horiz('eye',-.065));cyl(2.567,0,0,.264,.081,D,'x');
   tag(read(0),-1.7,1.424,0);tag(read(1),1.405,-1.741,0)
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
   cyl(-3.12,y0,0,.217,.65,D,'x');cyl(-2.787,y0,0,.145,.068,W,'x',1,.37);
   rod([-2.79,y0,0],[x0,y0,0],.055,0xd5ddff,1,.36);
   const colors=[0xee3645,O,0xf2bb18,G,C,B,V];
   colors.forEach((clr,i)=>{
      let n=1.5+i*(q.mat?.06:.02)/6,a=half-Math.asin(sin(half)/n),theta=Math.asin(n*sin(half+a))-half;
      let x=x0+2*tan/(1-Math.tan(a)*tan),y=y0-(x-x0)*Math.tan(a);
      rod([x0,y0,0],[x,y,0],.016,clr,1,.18);rod([x,y,0],[3.363,y-(3.363-x)*Math.tan(theta),0],.024,clr,1,.26);
   });
   tag(read(0),2.66,.13,.036,orange);tag(read(1),2.32,-2.923,.036,blue)
 },
 doubleSlit(){
   let dx=q.d,dist=q.L*1.6,c=waveColor(q.w),x=-1.28;
   const w=min(1.54,max(.135,val(0)*.181));
   box(x,0,0,.086,dx-.06,1.53,D);
   for(let i of [-1,1])box(x,i*(.822+dx/4+.03),0,.086,1.64-dx/2-.074,1.53,D);
   for(let i of [-1,1])rod([x-1.167,i*dx/2,0],[x,i*dx/2,0],.023,c);
   zone(0,vert('d',3));const screen=used;
   box(x+dist,0,0,.081,4.24,1.97,D);
   for(let j=-Math.floor(2/w);j<=Math.floor(2/w);j++){
     let y=j*w;box(x+dist-.051,y,0,.023,w*.248,1.827,c);
     box(x+dist-.058,y,.977,.028,w*.248,.041,c);
   }
   zone(screen,horiz('L',1.6));
   for(let i of [-1,1])for(const h of [-w,0,w])rod([x,i*dx/2,0],[x+dist-.053,h,0],.011,c,.48,.14);
   tag(read(0),x+dist,-2.554,0)
 },


 thermometer(){
    const h=(q.temp+20)/120*3.857;
    box(0,.11,0,1.68,5.23,.262,W);
    cyl(-.297,.06,.219,.134,4.31,C,'y',.21);
    cyl(-.297,-1.836+h*.5,.218,.076,h+.21,R);
    ball(-.297,-2.057,.22,.235,R);gauge(.103,-1.836,.142,3.857,120/q.div);
    zone(0,vert('temp',3.857/120));
    tag(read(0),.87,-1.836+h,.179,orange);tag(read(1),0,-2.901,0)
 },
 melting(){heating(true)},boiling(){heating(false)},
 thermalMix(){
   const c=a=>mixed(B,R,(a-20)/60);
   for(let i of [1,2]){
      const x=i===1?-2.254:2.254;
      const start=used;const y=beaker(x,0,0,.721,2.48,q['m'+i]/485,c(q['t'+i]),.73);zone(start,vert('m'+i,2.48/485));
      tag(q['t'+i]+' ℃',x,y+.44,.473);
      arrow([x*.733,1.71,0],[x*.478,1.71,0],M);zone(used-2,vert('t'+i,.051));
   }
   beaker(0,0,0,.962,2.652,val(2)/915,c(val(0)),.734);tag(read(0),0,-.532,0)
 },
 heat(){
   for(const [i,x] of [[0,-1.28],[1,1.28]]){
     const start=used;let h=beaker(x,0,0,.94,2.94,min(.86,(i?q.oil*1.14:q.water)*1.81),i?Y:C);zone(start,vert(i?'oil':'water',2.94*1.81*(i?1.14:1)));
     support(x,-.01,0,2.2,2.2);cyl(x,.132,0,.65,.074,O,'y',bound(q.q/12,.12,1));zone(used-2,horiz('q',.21));
     tag(read(i),x,h+.795,0)
   }
 },
 conduction(){
   let n=18,d=.18+sqrt(q.area)*.117,x=q.len*.124;
   for(let j=0;j<n;j++){
     const c=mixed([0xca8547,L,M][q.mat],R,(1-j/n)*(q.hot-20)/70);cyl((j+.5)*x/n-x/2,0,0,d,x/n,c,'x');
   }
   zone(0,horiz('len',.073),cycle('mat',3));
   for(let i of [-1,1])box(i*(x/2+.18),0,0,.371,1.52,1.41,i===-1?R:B);bind(pool[used-1],horiz('len',.062));bind(pool[used-2],vert('hot',.034));
   arrow([-x/2,1.05,0],[x/2,1.05,0],O);
   tag(read(2),0,-1.235,0);tag(read(0),0,1.57,0)
 },
 molecule(){
   const s=val(1);box(0,0,0,5.59,3.49,2.96,C,.091,false);
   for(const k of [-1,1])for(let i of [-1,1]){
     box(k*2.8,i*1.75,0,.034,.034,2.96,M);box(0,k*1.75,i*1.48,5.6,.034,.034,M);box(k*2.8,0,i*1.48,.034,3.5,.034,M)
   }
   const bounce=(v,size)=>size*(1-4*abs(wrap(v/(4*size))-.5));
   for(let j=0;j<q.n;j++){
      let a=j*2.4,b=j*3.745,r=.085*Math.cbrt(q.mass),v=t*s*2;
      ball(bounce(v*cos(a)*cos(b)+.58*j,2.77-r),bounce(v*sin(a)+1.8*j,1.724-r),bounce(v*cos(a)*sin(b)+1.24*j,1.44-r),r,j%4===0?O:B)
   }
   zone(0,vert('temp',.0054),s=>({mass:s.mass===4?1:s.mass*2}));
   tag(read(1),0,2.28,0)
 },
 fuel(){bars([['总热量',val(0),M],['有用功',val(1),A],['损失',val(2),O]],1.17,' MJ')},
 gasLaw(){gas()},gasIso(){gas()},firstLaw(){gas()},
 ohm(){network()},circuit(){network()},rheostat(){network()},lamp(){network()},internal(){network()},voltammetry(){network()},
 joule(){
   support(0,0,0,5.25,2.42);
   for(let i=0;i<2;i++){
     let x=i===0?-1.305:1.305,h=val(i)/3600;
     const start=used;beaker(x,0,0,1,2.69,.72,mixed(C,R,h),.405);
     curve(120,u=>[x+.554*cos(u*10*PI),.31+.78*u,.554*sin(u*10*PI)],.043,mixed(M,R,h));
     for(let j of [-1,1])cyl(x+j*.55,1.628,0,.046,2.758,M);
     zone(start,vert(i?'r2':'r1',.136));bind(tubes[nt-1],vert(i?'r2':'r1',.136));
     tag(read(i),x,3.484,0)
   }
 },
 compass(){
   for(let s of [-1,1])box(s*.75,0,0,1.5,.555,.5,(q.flip?1:-1)===s?R:B);
   for(let s of [-1,1])for(let j=1;j<=3;j++)
      curve(55,u=>[-1.5-1.66*j*.18*sin(2*PI*u)+3*u,s*.63*j*sin(PI*u),0],.014,M,.51);
   zone(0,null,toggle('flip'));const needle=used;
   let x=2.51*cos(q.angle*rad),y=2.51*sin(q.angle*rad),a=val(1)*rad;
   cyl(x,y,0,.53,.109,L,'z',.35);ring(x,y,.058,.532,D);
   for(const i of [-1,1])rod([x,y,.129],[x+i*.468*cos(a),y+i*.468*sin(a),.129],.092,i===1?R:B,1,0,true);
   zone(needle,(s,dx,dy)=>({angle:(360+Math.atan2(y+dy,x+dx)/rad)%360}));
   tag(q.flip?'S':'N',-.816,0,.43);tag(q.flip?'N':'S',.816,0,.43)
 },
 solenoid(){
   if(q.core)cyl(0,0,0,.647,4.46,L,'x');
   const n=Math.round(q.n/20);
   curve(n*16,u=>[-2+4*u,.732*cos(2*PI*n*u),.732*sin(2*PI*n*u)*(q.rev?-1:1)],.064,0xcc6e25);
   bind(tubes[nt-1],null,toggle('rev'));zone(0,null,toggle('core'));
   if(q.i)arrow([q.rev?2.75:-2.75,1.146,0],[q.rev?-2.75:2.75,1.146,0],B,.035+q.i*.013);
   tag(String(v(0)),-2.868,0,0);tag(String(v(1)),2.868,0,0);tag(read(2),0,-1.493,0)
 },
 motor(){
   for(let s of [-1,1]){
     box(2.364*s,0,0,1.44,2.08,2.18,s<0?R:B);
     tag(s<0?'N':'S',s*1.95,1.582,0)
   }
   const a=(q.rev?1:-1)*t*45*rad,c=cos(a),s=sin(a),d=q.l*.061;
   cyl(0,0,0,.113,2*d+.84,M,'z');
   for(let i of [-1,1]){
      rod([i*c,i*s,-d],[i*c,i*s,d],.083,O);
      rod([c,s,d*i],[-c,-s,d*i],.076,O);
      if(show&&abs(c)>.019)arrow([i*c,i*s,d+.145],[i*c,i*s+(q.rev?1:-1)*i*Math.sign(c)*(.44+.7*val(1)),d+.145],A,.046)
   }
   zone(2,null,toggle('rev'));
   tag(read(1),0,-1.84,0)
 },
 induction(){
   let x=-2.51+(q.rev?4-3*time:1+3*time)*1.22;
   box(0,0,-.22,5.57,2.827,.155,C,.191);
   for(let z of [-1,1])box(0,z*1.044,0,5.448,.099,.138,L);
   box(-2.51,0,0,.125,2.158,.135,D);box(-2.51,0,.05,.385,.729,.358,O);
   box(x,0,.142,.193,2.54,.17,A);bind(pool[used-1],null,toggle('rev'));
   for(let u=-2;u<=2;u++)for(let j of [-.435,.435]){
     for(let i of [-1,1])rod([u-.07,j-.07*i,-.058],[u+.07,j+.07*i,-.058],.012,B)
   }
   arrow([x,1.44,.175],[x+(q.rev?-1:1)*.717,1.44,.175],R);
   tag(read(0),0,-1.885,0);tag(read(2),-.722,1.913,0)
 },
 coulomb(){
   const d=.097*q.r,unlike=q.q2%2;
   const q2=[2,-2,4,-4][q.q2];
   for(let i of [-1,1]){
      const charge=i===1?q2:q.q1,r=.184+.104*Math.cbrt(abs(charge));
      ball(i*d,0,0,r,charge>0?R:B);bind(pool[used-1],horiz('r',i*.097),i===1?s=>({q2:s.q2^1}):null);
      tag((charge>0?'+':'')+charge+' nC',i*d,.79,0);
      if(show){
        const x=(unlike?-1:1)*i;
        arrow([i*d,-.64,0],[i*d+x*(unlike?min(d*.91,1):1),-.64,0],D)
      }
   }
   tag(read(1),0,-1.231,0)
 },
 capacitor(){
   const d=.257*q.d;
   for(let i of [-1,1]){
     const plate=used;
     box(i*d,0,0,.099,2.83,2.616,i<0?R:B);
     for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++){
       box(i*(d+.059),.852*j,.743*k,.023,.038,.284,W);
       if(i<0)box(i*(d+.059),.852*j,.743*k,.023,.284,.038,W)
     }zone(plate,horiz('d',i*.257));
   }
   if(q.er>1)box(0,0,0,2*d-.114,2.74,2.535,C,.2+.039*q.er,false);
   if(show)for(let i=-1;i<=1;i++)arrow([-.84*d,i*.78,1.42],[.84*d,i*.78,1.42],O,.031);
   tag(read(0),0,-1.99,0);tag(read(1),0,1.97,0)
 },
 transformer(){
   for(const i of [-1,1]){
     box(0,i*1.63,0,4.24,.49,.576,M);
     box(1.832*i,0,0,.568,3.22,.568,M);
     const turns=Math.round((i<0?q.a:q.b)/25);
     curve(turns*15,u=>[i*1.832+.50*cos(u*2*PI*turns),-1.2+2.4*u,.501*sin(u*2*PI*turns)],.045,i<0?0xcd6a26:B);
     tag(i<0?'原线圈 '+q.a+' 匝':'副线圈 '+q.b+' 匝',1.832*i,2.294,0)
   }
   zone(0,null,s=>({a:s.b,b:s.a}));
   tag(read(0),0,-2.483,0)
 },
 vTime(){
   support(0,0,0,6.26,1.378);
   const x=-2+(8*q.a+q.k*q.a*q.a/2)*.058;
   car(x,.015,0,B,1.1);zone(1,horiz('a',.668));arrow([x,.991,0],[x+.094*val(1),.991,0],O);
   tag(read(1),x,1.55,0)
 },
 resistance(){
   support(0,0,0,6.34,1.9);box(0,.452,0,1.62,.87,1.11,O);bind(pool[used-1],vert('a',-.082));
   if(q.a)arrow([0,1.2+q.a*.082,0],[0,.94,0],D,.063);if(q.a)zone(used-2,vert('a',.082));
   arrow([-.83,.109,0],[-.83-q.k*q.a*.125,.109,0],B);if(q.a)zone(used-2,horiz('k',-.125*q.a));
   tag(read(1),-1.74,.66,0);tag(read(0),.047,1.516+q.a*.082,0)
 },
 impulsePlot(){
   support(0,0,0,5.58,1.482);
   box(-2.358,.992,0,.233,2,1.27,M);const x=-1.841+q.a*2.427;
   spring(-2.229,x,.356,8,B).position.y=.69;ball(x+.551,.651,0,.555,O);bind(pool[used-1],horiz('a',2.427));
   arrow([x+.619,1.584,0],[x+.632+min(1.88,val(1)*.018),1.584,0],O,.042);
   tag(read(1),0,2.21,0)
 },
 elasticWave(){
   support(0,0,0,6.515,1.349);
   box(-3,.49,0,.224,.958,.956,M);
   const x=q.a*.187;
   spring(-2.89,x-.435,.237,10,B).position.y=.52;box(x,.49,0,.87,.938,.885,O);bind(pool[used-1],horiz('a',.187));
   dashed([0,.044,.59],[0,1.855,.59],9,M);
   arrow([x,1.267,0],[x-.155*q.a,1.267,0],R);
   tag(read(1),x,1.926,0)
 },
 beatsAir(){
   const x=-2.557+q.k/211;speaker(-3,0,0);const start=used;mic(x,0,0);
   zone(start,horiz('k',1/211));
   const fronts=used;for(let i=1;i<14;i++){
     let y=-2.582+i*.374;if(y>=x)break;ring(y,0,0,.54+.062*i,mixed(C,R,(q.a+10)/50),'x')
   }
   zone(fronts,vert('a',.055));
   tag(read(0),0,1.58,0);tag(read(1),0,-1.632,0)
 },
 fiberLimit(){
   box(0,0,0,6,1.68,1.365,C,.37);for(let i of [-1,1])box(0,i*.93,0,6,.179,1.4,B,.18);
   bind(pool[0],horiz('a',7));zone(1,horiz('k',10));
   const width=1.68*Math.tan(val(1)*rad);let start=[-3,-.84,0];
   for(let i=0;i<7;i++){let end=[-3+width*(i+1),i%2?-.84:.84,0];if(end[0]>3){const u=vec(start).lerp(vec(end),(3-start[0])/width);rod(start,u.toArray(),.03,O);break}
      rod(start,end,.031,O);start=end;if(show)dashed([end[0],-1.366,0],[end[0],1.366,0],11,M)
   }
   tag(read(1),0,-1.767,0)
 },
 malusLaw(){
   for(let i of [-1,1]){
     const start=used;const a=i<0?0:q.a*rad;
     cyl(i,0,0,1.085,.082,B,'x',.222);ring(i,0,0,1.085,D,'x',true);
     for(let j=-4;j<=4;j++){
       const off=j*.22;
       const pt=k=>[i-.062,off*sin(a)+k*cos(a),off*cos(a)-k*sin(a)];
       const L=sqrt(1-off**2);rod(pt(L),pt(-L),.014,B,.652)
     }
     zone(start,i===1?vert('a',.014):vert('k',.026));
   }
   rod([-3,0,0],[1,0,0],.078,Y,q.k/100,.54);rod([1,0,0],[3,0,0],.078,Y,val(1)/100,.54);
   tag(read(1),0,-1.735,0)
 },
 powerLines(){
   for(const i of [-1,1]){
     let x=i*2.56;
     for(let j of [-1,1])rod([x+.57*j,-1.772,0],[x,1.153,0],.076,M);
     box(x,1.083,0,.306,.151,2.49,D);box(x,-.381,0,.713,.125,.336,D)
   }
   for(let z of [-.89,.89])curve(63,u=>[-2.56+u*5.12,1.164-.41*sin(u*PI),z],.026,mixed(B,R,bound(val(1)/1250)));
   zone(0,vert('a',.097));for(let j=0;j<nt;j++)bind(tubes[j],horiz('k',.398));
   tag(read(0),0,1.854,0);tag(read(1),0,-1.775,0)
 },
 bendingB(){
   let r=min(2.2,.097+sqrt(val(1))*.521);
   box(0,0,-.253,5.357,5.05,.099,C,.208);bind(pool[used-1],vert('k',7.9));
   ring(0,0,0,r,B);ball(r,0,0,.145,O);zone(used-2,horiz('a',.0053));
   if(show){arrow([r,0,0],[r,1.02,0],B);arrow([r,0,0],[0,0,0],R)}
   tag(read(1),0,-3.01,0)
 },
 acSin(){
   rod([-3,0,0],[3,0,0],.019,L);
   curve(207,u=>[-3+6*u,1.235*sin(PI*2*q.k*u*.05),0],.036,B);
   let x=-3+6*q.a/50,y=val(1)*.1235;ball(x,y,0,.122,O);rod([x,0,0],[x,y,0],.017,O);zone(0,horiz('a',.12));bind(tubes[nt-1],horiz('a',.12));
   tag(read(1),0,-1.847,0)
 },
 emTravel(){
   const cycles=bound(5/val(1),.5,8);
   arrow([-3.1,0,0],[3.429,0,0],M);
   for(let j of [0,1]){
     curve(217,u=>{let h=1.07*sin(PI*2*u*cycles);return [-3+6*u,j?0:h,j?h:0]},.036,j?O:B);
   }
   zone(0,horiz('k',7.54));for(let j=0;j<nt;j++)bind(tubes[j],horiz('a',.016));
   tag('相互垂直的电场与磁场',0,1.671,0);tag(read(1),0,-1.678,0)
 },
 quantum(){
   box(0,-.671,0,4.889,.179,2.12,M);bind(pool[used-1],horiz('k',.92));
   for(let i=-1;i<=1;i++){
     const x=i*1.524;curve(86,u=>[x-.65+.65*u+.076*sin(u*q.a*PI),1.738-u*2.319,0],.021,V);bind(tubes[nt-1],vert('a',.165));
     if(val(1)>0){
       let h=.483+val(1)*.298;arrow([x,-.543,0],[x+.59,h-.51,0],B);ball(x+.59,h-.51,0,.123,B);
     }
   }
   tag(read(1),0,-1.342,0)
 },
 decayRate(){
   const f=2**(-q.a/q.k);
   for(let i=0;i<100;i++)ball((i%10-4.5)*.373,(Math.floor(i/10)-4.5)*.373,0,.142,(i*47)%100<Math.round(100*f)?B:0xc9d5e3);
   zone(0,horiz('a',.184));
   tag(read(1),0,-2.32,0)
 },
 atomicLines(){
   const r=n=>.369+sqrt(n)*.637;
   ball(0,0,0,.197,R);
   for(let i of [q.k,q.a])ring(0,0,0,r(i),i===q.a?L:B);
   ball(r(q.k),0,0,.114,B);bind(pool[1],null,cycle('k',3,1));bind(pool[2],null,cycle('a',11,4));bind(pool[3],null,cycle('k',3,1));arrow([r(q.a),0,0],[r(q.k),0,0],R,.028);
   curve(84,u=>[-r(q.k)-1.715*u,.125*sin(30*u),0],.029,O);
   tag(read(1),0,-r(q.a)-.393,0)
 }
 };


 function waveColor(w){return w<471?V:w<495?B:w<521?C:w<571?G:w<590?Y:w<635?O:R}
 function speaker(x,y,z){
    box(x,y,z,.721,1.941,1.221,D);box(x+.341,y,z,.139,1.881,1.138,M);
    for(let h of [-.353,.479]){
       const r=h<0?.444:.283;cyl(x+.444,y+h,z,r,.082,D,'x');ring(x+.518,y+h,z,r,O,'x',true);
       ball(x+.503,y+h,z,r*.499,L)
    }
 }
 function mic(x,y,z){
    box(x,y-.64,z,.594,.109,.518,M);cyl(x,y-.272,z,.054,.657,D);
    cyl(x,y+.209,z,.153,.614,D);ball(x,y+.514,z,.21,O)
 }
 function optics(bend){
    const a=rad*(bend?q.angle:q.a),dir=q.side?-1:1;
    const s=bend?sin(a)*[1,1.33,1.5][q.above]/[1,1.33,1.5][q.below]:0;
    let p=[-dir*2.66*sin(a),2.66*cos(a),0],end=[-p[0],p[1],0];
    if(bend){
      for(const i of [-1,1]){
        const mat=i<0?q.below:q.above;
        if(mat)box(0,i*1.441,0,6.17,2.88,1.254,mat===1?C:B,mat===1?.183:.234,false)
      }
      box(0,0,0,6.19,.025,1.28,M,.75,false)
    }else box(0,-.087,0,6.12,.155,1.394,L);
    if(show)dashed([0,bend?-2.97:.023,0],[0,2.97,0],14,D);
    const head=vec(p).multiplyScalar(.89),tail=vec(p).multiplyScalar(1.161);
    rod(head.toArray(),tail.toArray(),.121,D);arrow(p,[0,.012,0],O,.039);
    zone(used-3,(s,dx,dy)=>{
      const rx=p[0]+dx,ry=max(.001,p[1]+dy);
      return bend?{angle:Math.atan2(max(0,-rx),ry)/rad}:{side:rx>0?1:0,a:Math.atan2(abs(rx),ry)/rad}
    },bend?state=>({above:state.below,below:state.above}):toggle('side'));
    if(!bend||s>1)arrow([0,.012,0],end,B,.043);
    if(bend&&s<=1)arrow([0,0,0],[s*2.66,-sqrt(1-s*s)*2.66,0],B,.039);
    ball(0,0,0,.077,Y);
    tag(read(0),p[0]-.437*dir,p[1]+.478,0,orange);
    tag(bend&&s>1?'全反射':read(1),bend&&s<=1?s*2.66+.29:end[0]+.51*dir,bend&&s<=1?-sqrt(1-s*s)*2.66-.43:end[1]+.42,0,blue);
 }
 function heating(melt){
    support(0,0,0,3.047,3.044,.26);cyl(0,.086,0,1.256,.16,D);cyl(0,.164,0,1.14,.074,R,'y',1,q.power/3000);zone(0,horiz('power',.0023));const glass=used;
    const rem=bound(1-val(2)/1000/q.mass),h=q.mass*2.36+.076;
    beaker(0,.185,0,1.25,2.821,h*(melt?1-rem:rem),C,.47);
    if(melt&&rem>.0001){
       for(let i of [-1,1])for(let j of [-1,1]){
        const side=Math.cbrt(rem*q.mass/.3)*.819;
        box(i*.47,.262+2.82*h*(1-rem)+side*.5,j*.47,side,side,side,0xb9edf8,.88)
       }
    }else if(!melt&&val(1)>=99.95){
       for(let i=0;i<18;i++){
         let frac=wrap(.277*i+t*.848);ball(.847*cos(2.64*i),.341+frac*(2.61*h*rem),.597*sin(i*1.9),.035+.045*frac,W,.58)
       }
    }
    zone(glass,vert('mass',2.36*2.82));
    tag(read(1),0,3.49,0,orange);tag(read(2),0,-.81,0)
 }
 function gas(){
    const iso=id==='gasIso',thermal=id==='firstLaw';
    const vol=thermal?.57-q.w*.00053:(iso?q.a/6:q.vol/4);
    const h=.39+2.64*vol,clr=mixed(B,O,thermal?bound(.5+val(2)/1200):iso?.175:(q.T-200)/300);
    support(0,0,0,2.89,2.883);beaker(0,0,0,1.26,3.311,0,C);
    cyl(0,h+.072,0,1.18,.168,D);cyl(0,h+.18,0,1.081,.078,L);cyl(0,(4.143+h)/2,0,.165,4.143-h,M);cyl(0,4.143,0,.51,.109,O);
    for(let i=0;i<34;i++){
      let r=sqrt((i+.39)/34)*1.08;
      ball(r*cos(i*2.3999),.133+wrap(i*.643)*(h-.245),r*sin(i*2.3999),.068,clr)
    }
    zone(0,thermal?vert('w',-.0013992):vert(iso?'a':'vol',2.64/(iso?6:4)));
    tag(read(thermal?2:iso?1:0),.51,h+.476,.787);tag(read(thermal?1:iso?0:1),0,-.66,0)
 }
 function network(){
    const parallel=id==='circuit'&&q.mode===1;
    const wire=(a,b,c,d,clr=D)=>rod([a,b,0],[c,d,0],.042,clr);
    const resistor=(x,y,r,clr)=>{
      const first=used;
      const h=.162+.015*sqrt(r);cyl(x,y,0,h,.893,clr,'x');
      for(let i of [-1,1]){cyl(x+i*.421,y,0,h+.01,.078,L,'x');cyl(x+i*.237,y,0,h+.006,.039,D,'x')}
      const key=id==='internal'?(y<0?'r':'load'):id==='circuit'?(clr===B?'r1':'r2'):'r';
      const f=descriptors.get(key);if(f)zone(first,horiz(key,2.2/(f.max-f.min)));
    };
    const x=2.66,y=-1.232,h=1.223;
  
    for(const i of [-1,1]){
      if(id==='circuit'&&i===1)wire(i*x,-.21,i*x,h);else       wire(i*x,y,i*x,h);wire(i*x,y,i*.656,y);ball(i*x,h,0,.064,D);ball(i*x,y,0,.064,D);
      cyl(i*.597,y,0,.236,.208,i<0?D:O,'x');
    }
    if(id==='circuit'){
      wire(x,y,x,-1.057);
      const start=used;
      for(const j of [-1.057,-.21])ball(x,j,0,.112,O);
      rod([x,-1.057,0],[q.on===0?x+.51:x,q.on===0?-.422:-.21,0],.077,M);
      zone(start,null,toggle('on'))
    }
    cyl(0,y,0,.252,1.03,0x3374ac,'x');cyl(.76,y,0,.107,.164,M,'x');
    const powerKey=id==='internal'?'e':'u',span=descriptors.get(powerKey);
    if(span)zone(used-2,horiz(powerKey,2.36/(span.max-span.min)));
    if(id==='lamp'){
      const bulb=used;
      wire(-x,h,-.163,h);wire(x,h,.163,h);cyl(0,h+.108,0,.334,.352,M);
      for(let j=0;j<3;j++)ring(0,h+.054+j*.114,0,.348,L,'y',true);
      const amp=val(2)/100;
      ball(0,h+.774,0,.639,amp>0?Y:C,.30+bound(amp*.29),bound(amp,.02,1));
      for(let i of [-1,1])rod([i*.156,h+.207,0],[i*.18,h+.793,0],.024,D);
      curve(73,u=>[(u-.5)*.36,h+.793+.052*sin(u*PI*8),.04*cos(u*PI*8)],.022,amp>0?O:M,1,amp);
      const lampMotion=horiz('u',.36),lampClick=s=>({u:s.u===0?(s.kind===2?3:6):0});
      zone(bulb,lampMotion,lampClick);bind(tubes[nt-1],lampMotion,lampClick);
      tag(read(1),1.108,h+.74,0)
    }else if(id==='voltammetry'){
      const measure=(x,y,col,txt)=>{
        cyl(x,y,0,.45,.251,col,'z');cyl(x,y,.141,.377,.071,W,'z');
        zone(used-2,null,toggle(col===B?'inside':'real'));
        tag(txt,x,y,.246)
      };
      wire(-x,h,x,h);resistor(0,h,q.r,O);
      const left=q.inside?-1.97:-.77;
      wire(left,h,left,-.147);wire(left,-.147,.93,-.147);wire(.93,-.147,.93,h);
      measure(-1.443,h,B,'A  '+v(1)+' mA');measure(-.12,-.147,O,'V  '+v(0)+' V');
    }else if(id==='rheostat'){
      wire(-x,h,-1.21,h);resistor(-1.91,h,q.r,B);
      const xx=-1.21+2.97*q.pos/100;
      cyl(.276,h,0,.172,3.02,M,'x');
      const springwire=spring(-1.21,1.76,.228,22,O);springwire.position.y=h;
      box(xx,h+.104,0,.18,.651,.613,D);wire(xx,h+.378,xx,1.918);wire(xx,1.918,x,1.918);wire(x,1.918,x,h);
      zone(used-4,horiz('pos',.0297));
      const locate=(_,hit)=>{const at=group.worldToLocal(hit.point.clone());commit({pos:100*(at.x+1.21)/2.97})};
      pool[used-4].userData.pick=locate;
      bind(tubes[nt-1],horiz('pos',.0297)).userData.pick=locate;
      tag(read(0),xx,.604,0,orange);
    }else{
      if(id==='ohm'){
        wire(-x,h,-1.762,h);wire(-.847,h,x,h);
        for(let i of [-1.762,-.847])ball(i,h,0,.112,O);
        rod([-1.762,h,0],[q.on===0?-1.083:-.847,h+(q.on===0?.558:0),0],.077,M);
        zone(used-3,null,toggle('on'))
      }else wire(-x,h,x,h);
      if(id==='circuit'){
        const r1x=parallel?0:-1.063,r2x=parallel?0:1.063,r2y=parallel?-.05:h;
        if(parallel){wire(-x,r2y,x,r2y);for(let i of [-x,x])ball(i,r2y,0,.1,D)}
        resistor(r1x,h,q.r1,B);resistor(r2x,r2y,q.r2,O);
        tag('R₁  '+q.r1+' Ω',r1x,h+.542,0,blue);tag('R₂  '+q.r2+' Ω',r2x,r2y+(parallel?-.542:.542),0,orange)
      }else{
        const r=id==='ohm'?q.r:q.load;
        resistor(.379,h,r,B);tag('R  '+r+' Ω',.379,h+.574,0,blue);
        if(id==='internal'){resistor(-1.641,y,q.r,O);tag('内阻 '+q.r+' Ω',-1.641,y+.51,0,orange)}
      }
    }
    if(show&&q.on!==0)arrow([x,.094,.061],[x,.928,.061],A,.049);
    tag(id==='lamp'?read(0):id==='ohm'?read(1):id==='voltammetry'||id==='rheostat'?read(2):read(0),0,y-.701,0)
 }


 const chem={
 molecule(){
   const {i,y,style}=q;
   const a=y*rad,rot=([x,y,z])=>[(x*cos(a)+z*sin(a))*1.74,y*1.74,(z*cos(a)-x*sin(a))*1.74];
   const d=104.5/2*rad;
   const pts=[
    [[-sin(d),cos(d),0],[sin(d),cos(d),0]],
    [[-1,0,0],[1,0,0]],
    [[0,-1,0],[0,.333333,-.942809],[-.816497,.333333,.471405],[.816497,.333333,.471405]],
    [[.939,.344,0],[-.47,.344,.813],[-.47,.344,-.813]]
   ][i].map(rot);
   const filled=!!style,r=filled?1.288:.578;
   ball(0,0,0,r,[R,D,D,B][i]);
   for(const pt of pts){
     const radius=(i===1?.525:.402)*(filled?2.165:1);
     ball(...pt,radius,i===1?R:0xbad7ed);
     if(!filled)for(let j of i===1?[-1,1]:[0])rod([0,j*.124,0],[pt[0],pt[1]+j*.124,pt[2]],.063,M)
   }
   zone(0,horiz('y',.018),toggle('style'));
   tag(['H₂O  ·  104.5°','CO₂  ·  180°','CH₄  ·  109.5°','NH₃  ·  107°'][i],0,i===2?-2.73:-1.56,0)
 },
 balance(){
   const eq=[['Fe','O₂','Fe₂O₃'],['N₂','H₂','NH₃'],['Mg','O₂','MgO']][q.eq];
   const clr=[[M,R],[B,0x98cee7],[A,R]][q.eq],n=[[1,2,2,3],[2,2,1,3],[1,2,1,1]][q.eq];
   const diff=[q.a*n[0]-q.c*n[2],q.b*n[1]-q.c*n[3]];
   const balanced=diff.every(k=>k===0);
   for(let i=0;i<3;i++){
      const x=[-2.59,-.89,2.07][i],times=[q.a,q.b,q.c][i];
      const atoms=i===2?[...Array(n[2]).fill(clr[0]),...Array(n[3]).fill(clr[1])]:Array(n[i]).fill(clr[i]);
      const row=used;support(x,0,0,1.484,1.31);
      for(let j=0;j<times;j++){
        for(let k=0;k<atoms.length;k++)ball(x+(k-(atoms.length-1)/2)*.223,.223+j*.371,0,.123,atoms[k])
      }
      zone(row,vert(['a','b','c'][i],.371),cycle(['a','b','c'][i],6,1));
      tag(times+' '+eq[i],x,-.559,0)
   }
   arrow([.109,1,0],[1.121,1,0],balanced?G:O,.061);
   box(-1.781,1,0,.366,.056,.089,D);box(-1.781,1,0,.056,.366,.089,D)
 },
 conserve(){
   const mass=q.m,amount=mass*q.progress/100*.44,solid=mass-amount;
   support(0,0,0,5.64,2.38);
   beaker(-1.299,0,0,.98,2.492,.017+.77*mass/100,M,.753);zone(0,vert('m',.02));const right=used;
   beaker(1.26,0,0,.98,2.492,.017+.77*solid/100,A,.783);
   for(let i=0;i<Math.round(amount*.72);i++){
      const y=1.79+.0192*solid+.054*i;
      ball(1.26+.75*cos(i*2.31),y,.69*sin(i*2.31),.07,q.open?M:O,q.open?.43:1)
   }
   zone(right,horiz('progress',.032),toggle('open'));
   arrow([-.236,1.49,0],[.236,1.49,0],M,.047);
   tag(mass+' g',-1.299,-.643,0);tag(read(2),1.26,-.643,0);tag(read(1),1.26,3.841,0)
 },
 ppt(){
   beaker(0,0,0,1.608,3.287,.845,C,.18);
   const n=min(q.a,q.b);
   for(let i=0;i<n;i++){
     let x=(i%4-1.5)*.51,z=(Math.floor(i/4)-.5)*.762;
     bind(ball(x,.252,z,.166,V),null,cycle('a',8,1));bind(ball(x,.575,z,.166,O),null,cycle('b',8,1))
   }
   const extras=abs(q.a-q.b);
   for(let j=0;j<extras;j++){
     const k=j*2.4;bind(ball(.882*cos(k),1.238+j*.176,.873*sin(k),.148,q.a>q.b?V:O),null,cycle(q.a>q.b?'a':'b',8,1))
   }
   tag('Ca²⁺  '+(q.a-n),-.91,3.655,0);tag('CO₃²⁻  '+(q.b-n),.91,3.655,0);tag('沉淀计量单位  '+n,0,-.504,0)
 },
 valence(){
   const parts=[[['H',2,1],['O',1,q.x]],[['O',3,-2],['Fe',2,q.x]],[['H',2,1],['O',4,-2],['S',1,q.x]],[['H',3,1],['N',1,q.x]]][q.i];
   bars(parts.map(([k,num,d])=>[num+k,num*d,k===v(0)?O:B]),1.027)
 },
 saltFraction(){
   beaker(0,0,0,1.42,3.375,val(1)/240,C,.48);zone(0,horiz('salt',.18));
   tag(read(0),0,3.819,0);tag(read(2),0,-.558,0)
 },
 dilution(){
   for(let i=0;i<2;i++){
     let x=i?1.63:-1.63,h=i?val(1):q.mass,c=i?val(2):q.w;
     const start=used;beaker(x,0,0,1.11,3.524,h/485,mixed(C,B,c/20),.714);zone(start,vert(i?'added':'mass',3.524/485));
     tag(h+' g  ·  '+c+'%',x,-.503,0,i?blue:ink)
   }
   arrow([-.384,1.158,0],[.384,1.158,0],A,.06);
   {bind(ball(1.63,3.991,0,.165,C),horiz('added',.011),s=>({added:s.added>=250?0:s.added+25}));tag('加水 '+q.added+' g',1.63,4.534,0)}
 },
 crystals(){crystal(false)},solutionDrop(){crystal(true)},
 phColor(){
   const n=q.value,a=phshade(n,q.which);
   beaker(0,0,0,1.175,2.66,.67,a,q.which===1&&n<9?.28:.72);zone(0,horiz('value',.493),cycle('which',3));
   for(let j=0;j<10;j++){const x=(j-4.5)*.493;bind(box(x,3.687,0,.442,.35,.44,phshade(j+2,q.which)),horiz('value',.493),()=>({value:j+2}));if(n===j+2){arrow([x,4.523,0],[x,3.95,0],D,.041);zone(used-2,horiz('value',.493))}}
   tag('pH  '+n+'  ·  '+v(2),0,-.54,0)
 },
 acidCurve(){
   const y=beaker(0,0,0,1.114,2.173,(20+q.v)/72,C,.414);zone(0,vert('v',2.173/72));
   support(0,0,0,2.846,2.868);cyl(-1.32,2.215,0,.062,4.439,M);box(-.627,3.855,0,1.473,.143,.165,D);
   const start=used;cyl(0,3.653,0,.171,2.258,C,'y',.312);let rem=2*(1-q.v/40);
   cyl(0,2.562+rem/2,0,.158,rem,B,'y',.62);gauge(.05,2.57,.179,2,20);
   cyl(0,2.55,0,.038,.387,M);cyl(0,2.642,0,.072,.685,O,'x');zone(start,vert('v',-.05));
   tag('强碱 '+q.v+' mL',.995,3.388,0);tag(read(0),0,-.596,0)
 },
 relativeMass(){atomCounts()},elementFraction(){atomCounts()},moleCount(){atomCounts()},
 molarity(){
   const h=beaker(0,0,0,1.31,3.148,q.V/610,mixed(C,B,val(2)/1.5),.585);zone(0,vert('V',3.148/610),toggle('i'));
   tag((q.i?'NaCl':'葡萄糖')+' '+q.amount+' mol',0,3.583,0);tag(read(2),0,-.539,0);tag(q.V+' mL',.84,h,.893)
 },
 purityBar(){
   const n=Math.round(q.rate);
   for(let i=0;i<100;i++)bind(box((i%10-4.5)*.411,(Math.floor(i/10)-4.5)*.411,0,.375,.375,.38,i<n?B:0xd0dbe8),horiz('rate',.0411),()=>({rate:i+1}));
   tag('蓝色 · '+read(0),0,-2.488,0,blue);tag(read(1),0,2.488,0)
 },
 reactionHeat(){
   const hi=q.Ea*.0186,tail=q.dH*.0186;
   function fun(u){
     const a=u<=.5?u*2:(u-.5)*2,k=a*a*(3-2*a);
     return u<=.5?hi*k:hi+(tail-hi)*k
   }
   curve(137,u=>[-2.7+u*5.4,fun(u),0],.061,B);
   box(-2.71,0,0,.931,.117,.641,D);box(2.71,tail,0,.931,.117,.641,A);ball(0,hi,0,.129,O);bind(pool[used-1],vert('Ea',.0186));bind(pool[used-2],vert('dH',.0186));
   arrow([-1.952,0,0],[-1.952,hi,0],O,.035);arrow([1.952,tail,0],[1.952,hi,0],A,.035);
   tag('正向  '+q.Ea+' kJ/mol',-1.952,hi+.478,0,orange);tag('逆向  '+v(1)+' kJ/mol',1.952,hi+.478,0,mint);
   tag(read(2),0,min(0,tail)-.5,0)
 },
 catalysis(){
    for(let i=0;i<2;i++){
      const x=i?1.44:-1.44;
      const start=used;reactor(x,val(i),1,i?'有催化剂':'无催化剂');zone(start,vert('mult',.533),cycle('K',4,1));
    }
    tag('蓝色 A  ·  橙色 B',0,-.609,0)
 },
 dynamicEquilibrium(){mixture();zone(0,horiz('b',.036),cycle('K',4,1))},equilibriumShift(){mixture();zone(0,horiz('event',.79),cycle('act',4))},
 carbonRail(){
   const n=q.n,b=q.b,spacing=1.374;
   const pos=Array.from({length:n},(_,i)=>[(i-(n-1)/2)*spacing,(b===2&&i<3)?0:(i%2?.314:-.314),0]);
   for(let j=0;j<n;j++){
     const xyz=pos[j],num=(j===0||j===n-1?3:2)-(j<=1?b:0);
     ball(...xyz,.323,D);if(j<=1)bind(pool[used-1],null,cycle('b',3));
     if(j>0){
       const links=j===1?b+1:1;
       for(let i=0;i<links;i++){
          const off=(i-(links-1)/2)*.188;rod([pos[j-1][0],pos[j-1][1],off],[xyz[0],xyz[1],off],.057,M);if(j===1)bind(pool[used-1],null,cycle('b',3))
       }
     }
     for(let k=0;k<num;k++){
       let dir,edge=j===0||j===n-1,up=j%2?1:-1,side=j===0?-1:1,angle=PI*2*k/num;
       if(b&&j<=1){
          if(b===2)dir=[side,0,0];
          else if(edge)dir=[side*.78,(k===0?-1:1)*.823,0];
          else dir=[0,1.097,0];
       }else if(edge)dir=[side*.704,cos(angle)*.847,sin(angle)*.847];
       else dir=[0,.625*up,(k===0?-1:1)*.887];
       let end=vec(xyz).add(vec(dir)).toArray();rod(xyz,end,.058,L);ball(...end,.225,0xabceed)
     }
   }
   tag(v(0),0,1.919,0);tag(read(2),0,-1.917,0)
 },
 yieldLimit(){bars([['A',q.a,B],['B ÷ 2',q.k/2,O],['C',val(1),G]],1.13,' mol')},
 weakPh(){
   for(let i=0;i<2;i++){
     const ph=i?val(1):q.k, x=i?1.457:-1.457;
     const start=used;beaker(x,0,0,1.012,2.664,.715,phshade(Math.round(ph),2),.578);zone(start,i?vert('a',.873):vert('k',1.46));
     tag((i?'稀释后':'稀释前')+' pH '+ph,x,-.589,0)
   }
   arrow([-.328,1.332,0],[.328,1.332,0],M);tag('稀释至 '+fix(10**q.a)+' 倍',0,3.296,0)
 },
 rateCurve(){
    const Y=x=>3/(1+x*q.k),x=q.a*.52-2.6;
    rod([-2.6,0,0],[2.6,0,0],.023,M);rod([-2.6,0,0],[-2.6,3.25,0],.023,M);
    curve(132,u=>[-2.6+u*5.2,Y(u*10),0],.038,B);ball(x,Y(q.a),0,.116,O);bind(pool[used-1],horiz('a',.52));
    dashed([x,0,0],[x,Y(q.a),0],9,M);tag(read(1),x,Y(q.a)+.514,0,orange);tag(read(0),0,-.57,0)
 },
 freeEnergy(){bars([['ΔH',30,M],['TΔS',q.k*q.a/1000,B],['ΔG',val(1),val(1)>0?O:A]],1.025,' kJ/mol')},
 periodAtom(){
   for(let i=0;i<100;i++)ball((i%10-4.5)*.41,(Math.floor(i/10)-4.5)*.41,0,.171,(i*47)%100<q.a?O:B);
   zone(0,horiz('a',.041),cycle('k',5,36));
   tag('橙色 · 质量数 '+q.k+'  占 '+q.a+'%',0,2.47,0,orange);tag(read(1),0,-2.45,0)
 }
 };
 function phshade(n,k){
   return k===0?n<=4?0xd53a4f:n<7?0xae487d:n===7?0x8043ac:n===8?0x5444b4:0x2558bc:k===1?n<9?0xd4e6f1:n===9?0xffa0c5:0xe64287:
   [0xc92e3b,0xe6552c,0xed8d25,0xf7c72b,0xbacc45,0x41ac66,0x179c98,0x1777b5,0x4247b3,0x7f439c][bound(n-2,0,9)]
 }
 function crystal(drop){
    let n=val(drop?1:2),w=drop?100-q.a:q.water;
    beaker(0,0,0,1.401,3.151,.8*w/(drop?100:200),C,.371);
    if(n>0)lattice(0,.12,0,max(1,Math.round(n*1.23)),V,.147);zone(0,drop?vert('a',-3.151*.8/100):horiz('temp',.038));
    tag('剩余水量 '+w+' g',0,3.671,0);tag(read(drop?1:2),0,-.5,0)
 }
 function atomCounts(){
   let atoms=[ [['H',2,0xadcae1],['O',1,R]], [['C',1,D],['O',2,R]], [['C',6,D],['H',12,0xadcae1],['O',6,R]], [['Ca',1,V],['C',1,D],['O',3,R]] ][q.i];
   let copies=id==='relativeMass'?q.n:1;
   const labels=atoms.map(([text,total,col])=>[text,total*copies,col]);
   if(id==='moleCount'){
     // A row of graduated indicators represents the proportion of the amount slider.
     let y=Math.min(4.46,Math.max(...labels.map(a=>a[1]))*.5+.562);
     for(let k=0;k<8;k++)bind(ball((k-3.5)*.426,y,0,.123,k<q.n*4?B:L),horiz('n',.426*4),()=>({n:(k+1)/4}));
     tag(read(1),0,y+.514,0,blue)
   }
   const maxHeight=max(...labels.map(k=>k[1])),cols=Math.ceil(maxHeight/8);
   for(let j=0;j<labels.length;j++){
      const [s,n,c]=labels[j],x=(j-(labels.length-1)/2)*2.25,r=min(.236,.885/cols),w=2.04;
      const first=used;support(x,0,0,w,1.1);
      for(let k=0;k<n;k++)ball(x+(k%cols-(cols-1)/2)*r*2.22,.054+r*(1+Math.floor(k/cols)*2.14),0,r,c);
      if(id==='elementFraction'&&s===v(0)){
        box(x,-.08,.573,1.678,.079,.032,O);tag(s+'  × '+n+' · '+v(2)+' g',x,-.557,0,orange)
      }else tag(s+'  × '+n,x,-.557,0,ink)
      zone(first,null,id==='relativeMass'?cycle('n',5,1):id==='elementFraction'?()=>({e:['O','C','H','Ca'].indexOf(s)}):cycle('i',3))
   }
 }
 function reactor(x,b,sum,text){
   beaker(x,0,0,1.169,2.959,.825,C,.136);
   const count=max(1,Math.round(38*sum)),bCount=Math.round(count*b/sum);
   for(let i=0;i<count;i++){
     let a=i*2.39996+t*.39,r=(.255+.691*wrap(.3483*i+.05*sin(i*7.4192))),y=.293+1.9*wrap(i*.7134+t*.041);
     ball(x+r*cos(a),y,r*sin(a),.108,Math.floor((i+1)*bCount/count)>Math.floor(i*bCount/count)?O:B)
   }
   tag(text+'  B '+fix(b,3),x,3.475,0)
 }
 function mixture(){
   let a=val(0),b=val(1);reactor(0,b,a+b,'A '+v(0)+'  · ');
   tag('蓝色 A  ·  橙色 B',0,-.577,0)
 }
 const spec=(physics?phy:chem)[id];
 if(typeof spec!=='function')return null;
 const views={
   gravity:[.25,.74,1],circular:[.35,.25,1],doubleSlit:[-.94,.38,1],shadow:[-.65,.38,1],pinhole:[-.71,.3,1],mirror:[-.61,.35,1],
   prism:[.233,.253,1],refraction:[.255,.248,1],reflection:[.28,.43,1],standing:[.22,.34,1],solenoid:[.464,.377,1],
   uniform:[.272,.712,1],malusLaw:[-.673,.372,1],emTravel:[.383,.632,1],network:[.286,.363,1],capacitor:[-.772,.432,1],
   molecule:[.349,.276,1],carbonRail:[.31,.284,1],pressure:[.575,.398,1],buoy:[.522,.317,1],lever:[.23,.23,1]
 };
 const chemGestures={
  valence:'上下拖动调化合价，点柱体切换化学式',catalysis:'上下拖动调速率常数倍数，点击切换 K',
  yieldLimit:'上下拖前两根柱子改变 A、B 起始量',weakPh:'上拖左杯调初始 pH，右杯调稀释倍数',
  freeEnergy:'上拖中间柱子提高温度，左柱调熵变',periodAtom:'横拖圆球调丰度，点击改变重者质量',
  molecule:'横拖分子转动，点击切换模型',balance:'点击物质增加系数，上下拖动可增减',conserve:'上拖左杯增加质量，横拖右杯改变反应进度',
  ppt:'点击不同颜色的离子增加初始数量',saltFraction:'横拖烧杯调节食盐质量',dilution:'横拖水滴或上拉右杯增加水量',crystals:'横拖烧杯调温度',solutionDrop:'下拖液面蒸发溶剂',
  phColor:'点色块选择 pH，点击烧杯切换指示剂',acidCurve:'下拖滴定管或上拉液面增加滴加量',molarity:'上拉液面增加体积，点烧杯换溶质',
  purityBar:'横拖改变纯度，点击格子直接设置',reactionHeat:'上下拖橙色峰顶或右侧平台',equilibriumShift:'横拖调整干预时间，点击切换干预方式',
  carbonRail:'点击首个碳碳键切换键型，示意键角',relativeMass:'点击原子增加分子数量',elementFraction:'点击原子查看该元素的质量分数',moleCount:'点击顶部圆点改变物质的量',
  rateCurve:'横拖橙色圆点观察浓度变化'
 };
 const gestures={
  waveSpeed:'横拖蓝色波形调频率，拖箭头调波速',standing:'横拖支点改变弦长，点弦切换阶数',superpose:'横拖橙色波形调相位差，上下拖合成波调振幅',
  doppler:'横拖声源改变速度',vision:'上下拖眼球或镜片调屈光力',doubleSlit:'上下拖狭缝调间距，横拖光屏调距离',
  melting:'上拖烧杯增加质量，横拖底座调功率',boiling:'上拖烧杯增加质量，横拖底座调功率',thermalMix:'上拖杯子调质量，拖箭头调温度',
  heat:'上拖烧杯调质量，横拖底座调热量',conduction:'横拖导热棒调长度，点击换材料',molecule:'上下拖调温度，点击切换相对分子质量',
  fuel:'上下拖动有用功柱调效率',joule:'上下拖动杯体或线圈改变电阻',vTime:'横拖小车调时间',resistance:'下拖物块增加压力，横拖摩擦力箭头调动摩擦因数',
  beatsAir:'横拖探头调距离，上下拖波面调气温',fiberLimit:'横拖内外层调折射率',malusLaw:'上下拖右片改变夹角，左片调入射强度',
  powerLines:'上拖电塔提高电压，横拖导线调电阻',bendingB:'横拖圆环调速率，上下拖背景调磁场',acSin:'横拖波形或圆点调时间',
  emTravel:'横拖波形调频率',quantum:'上拖光波提高频率，横拖金属板调逸出功',decayRate:'横拖调节时间，100 个球表示剩余比例',atomicLines:'点击外环调初态，内环调终态',
  pulley:'上下拖重物或绳端，点击滑轮换绳段',efficiency:'上下拖动吊篮调节高度',buoy:'下拖方块增大密度，上拖减小密度',
  density:'上下拖左右量筒，调整水量或样品体积',pressure:'横拖底座调面积，上下拖箭头调压力',
  hydro:'上下拖动探头改变深度',spring:'下拉砝码或弹簧增加拉力',resultant:'水平拖动左右拉环调节拉力',
  uniform:'水平拖动小车调节速度',pendulum:'上下拖动摆球调节摆长',incline:'上下拖动斜面两端调节倾角',
  newton:'水平拖小车或箭头调节合力',fall:'上下拖动小球改变起始高度',projectile:'上下拖动平台调节高度',
  energy:'上下拖动小球调节上抛速度',circular:'拖动小球改变半径',gravity:'拖动卫星改变轨道半径',
  collision:'点击小车切换碰撞方式',sound:'上下拖动波形调振幅，点击切换波形',medium:'点击模型切换介质',
  echo:'水平拖动反射面',noise:'左右拖动测量探头',shadow:'左右拖动蓝色遮挡物',pinhole:'左右拖动物体或光屏',
  reflection:'拖动光源改变入射角，点击换边',refraction:'拖动光源调节角度，点击交换介质',mirror:'左右拖动物体改变物距',
  lens:'左右拖橙色物体调物距，拖焦点调焦距',prism:'横拖棱镜调顶角，点击换材质',thermometer:'上下拖动温度计改变示数',
  gasLaw:'拖动活塞调节体积',gasIso:'拖动活塞调节体积',firstLaw:'上下拖活塞改变外界做功',
  ohm:'点击开关，左右拖动电源或电阻',circuit:'点击右侧开关，横拖电阻调整阻值',rheostat:'拖动滑片或点选线圈位置',
  voltammetry:'点击 A 表切换接法，点 V 表切换电表模型',lamp:'点击灯泡开关，左右拖动调压',internal:'左右拖动电阻改变阻值',
  compass:'拖动小磁针，点击磁体调换磁极',solenoid:'点击线圈改变电流方向',motor:'点击转子反向供电',induction:'点击绿色导体棒切换方向',
  coulomb:'横拖电荷改变间距，点击右球换电性',capacitor:'左右拖动极板改变间距',transformer:'点击铁芯交换原、副线圈匝数',
  impulsePlot:'左右拖小球改变缓冲时间',elasticWave:'左右拖动振子改变位移'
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
 const adapt = new Set(('pulley efficiency pressure spring incline fall projectile circular gravity echo noise standing doppler mirror pinhole conduit conduction compass coulomb beatsAir atomicLines malusLaw bendingB reflection shadow valence freeEnergy relativeMass moleCount elementFraction carbonRail molecule').split(' '));
 const view=views[id]||[.327,.285,1];
 const basis=new T.Matrix4().lookAt(vec(view),vec([0,0,0]),up).invert(),pt=new T.Vector3(),mat=new T.Matrix4();
 let bounds=null,sig='';
 function updated(state,t0=0,s0=true){
   render(state,t0,s0);
   if(!adapt.has(id))return;
   const now=JSON.stringify(state);if(now===sig)return;sig=now;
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
     for(let j=0;j<pos.count;j++)bx.expandByPoint(pt.fromBufferAttribute(pos,j).applyMatrix4(mat))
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

 return {actions,view,fit:['compass','gravity','doppler','circular','nuclide'].includes(id)?1.275:1.151,hint:(physics?gestures[id]:chemGestures[id])||hints[id]||'',update:updated,dispose(){for(const geometry of Object.values(geos))geometry.dispose()}}
}


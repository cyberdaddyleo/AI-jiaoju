// Geography instruments. Geodetic longitude is positive east of Greenwich.
// Rotations apply to the atlas body; the daylight normal stays in its local frame.
import {casework,ink,sea,blue,orange,fmt} from './cabinet.js'
import {globeSurface} from '../src/globe.js'
const {sin,cos,PI,atan2,asin,acos,abs,min,max,round,floor,tan}=Math
const rad=PI/180,mod=(x,n)=>((x%n)+n)%n,clamp=(x,a=0,b=1)=>min(b,max(a,x))
const row=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const span=(v,flag=false)=>abs(v)+'°'+(v===0||abs(v)===180?'':flag?v>0?'E':'W':v>0?'N':'S')
const meridian=v=>span(v,true)
const latName=v=>span(v)
const hh=m=>[floor(mod(m,1440)/60),mod(m,60)].map(n=>String(n).padStart(2,'0')).join(':')
const pos=(lon,lat,r=1.58)=>[r*sin(lon*rad)*cos(lat*rad),r*sin(lat*rad),r*cos(lon*rad)*cos(lat*rad)]
const brass={roughness:.282,metalness:.367}
function sun(c,b,r,parent){
 const {T}=c
 const {group,add,mesh}=b
 const g=group(0,0,0,parent)
 // Fixed granulation in object space keeps the surface quiet on a projector.
 const disk=mesh(new T.SphereGeometry(r,48,30),0xffd653,0,0,0,g)
 disk.material.dispose()
 disk.material=new T.ShaderMaterial({
   vertexShader:'varying vec3 v; varying vec3 n; void main(){v=position;n=normalMatrix*normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:`varying vec3 v;varying vec3 n;
    void main(){
     vec3 p=normalize(v),q=normalize(n);
     float dotp=clamp(dot(q,normalize(vec3(-.36,.42,.84))),0.,1.);
     float grain=.07*sin(p.x*133.+p.z*97.)*cos(p.y*155.-p.x*73.)+.05*sin(p.z*91.+p.y*23.)*sin(87.*p.x);
     float t=clamp(.25*q.z+.72*dotp+grain,0.,1.);
     vec3 col=mix(vec3(1.,.16,.006),vec3(1.,.89,.181),t);
     gl_FragColor=vec4(col,1.);
     #include <colorspace_fragment>
    }`})
 const corona=mesh(new T.SphereGeometry(r*1.202,48,30),0xff960d,0,0,0,g,{side:T.BackSide,transparent:true,opacity:.159,depthWrite:false,emissive:0xe76f0e})
 return g
}
function analog(c,b,{x,y,z,k=1,color=0x195f9e,parent}){
 const {group,piece,box,ball,imageSurface}=b
 const g=group(x,y,z,parent);g.scale.setScalar(k);g.rotation.x=-.19
 const frame=piece('chronometer',0,0,0,1,0,g)
 const dial=imageSurface(1.331,1.331,0,0,.062,g,454)
 dial.paint(({text,ctx})=>{
    const porcelain=ctx.createRadialGradient(-.17,-.2,.094,0,0,.623)
    porcelain.addColorStop(0,'#fffcf5');porcelain.addColorStop(.848,'#f9f1da')
    porcelain.addColorStop(1,'#e7d6b4')
    ctx.fillStyle=porcelain;ctx.beginPath();ctx.arc(0,0,.599,0,PI*2);ctx.fill()
    ctx.strokeStyle='#b78943';ctx.lineWidth=.004
    for(const radius of [.422,.604]){ctx.beginPath();ctx.arc(0,0,radius,0,2*PI);ctx.stroke()}
    for(let j=1;j<=12;j++){
       const a=j*PI/6
       text(String(j),.511*sin(a),.511*cos(a),.164,ink)
    }
 })
 const a=piece('minuteNeedle',0,0,.101,1,0,g),h=piece('hourNeedle',0,0,.146,1,0,g)
 a.material.color.setHex(color);h.material.color.setHex(0x1b344a)
 piece('timeAxis',0,0,.159,1,0,g)
 function rotateClock(read,write){
    // Unwrap the grabbed angle across 12 o'clock and retain its starting
    // offset. A full clockwise revolution advances the dial by twelve hours.
    const {T}=c
    const drag=ray=>{
      g.updateWorldMatrix(true,false)
      const p=new T.Vector3(),u=new T.Vector3(0,0,.072)
      const plane=new T.Plane().setFromNormalAndCoplanarPoint(g.getWorldDirection(new T.Vector3()),g.localToWorld(u))
      const angle=r=>{
         if(!r.intersectPlane(plane,p))return null
         g.worldToLocal(p)
         if(Math.hypot(p.x,p.y)<.037)return null
         return atan2(p.x,p.y)
      }
      let prev=angle(ray),n=read()
      return r=>{
         const q=angle(r)
         if(q==null)return
         if(prev!=null){
            const d=q-prev
            n+=atan2(sin(d),cos(d))*6/PI
            write(round(n))
         }
         prev=q
      }
    }
    g.traverse(o=>{if(o.isMesh){o.userData.drag=drag;o.userData.cursor='grab'}})
 }
 return {g,rotateClock,turn(m){a.rotation.z=-2*PI*mod(m,60)/60;h.rotation.z=-2*PI*mod(m,720)/720}}
}
function meridianArc(c,b,parent,color,size=.013,R=1.575){
 const {T}=c,{group,mesh}=b
 const g=group(0,0,0,parent)
 // Only the selected half-meridian. Do not mark its antipodal longitude.
 const line=mesh(new T.TorusGeometry(R,size,8,110,PI),color,0,0,0,g)
 line.rotation.set(0,-PI/2,-PI/2,'YXZ')
 return g
}
function arm(c,b,parent,radius=.024,col=0xff922a,slices=53){
 const {T}=c
 const tube=b.mesh(new T.BufferGeometry(),col,0,0,0,parent,{emissive:col,emissiveIntensity:.16})
 const verts=new T.BufferAttribute(new Float32Array((slices+1)*8*3),3)
 const n=new T.BufferAttribute(new Float32Array((slices+1)*8*3),3)
 const ix=[]
 for(let i=0;i<slices;i++)for(let j=0;j<8;j++){
    const a=i*8+j,k=i*8+(j+1)%8
    ix.push(a,k,k+8,a,k+8,a+8)
 }
 tube.geometry.setAttribute('position',verts)
 tube.geometry.setAttribute('normal',n)
 tube.geometry.setIndex(ix)
 tube.material.side=T.DoubleSide
 let old=''
 tube.setArc=(sig,fn)=>{
   if(old===sig)return
   old=sig
   const coords=row(slices+1,i=>b.vec(...fn(i/slices)))
   let u=b.vec(0,0,1)
   for(let i=0;i<=slices;i++){
     const d=coords[min(slices,i+1)].clone().sub(coords[max(0,i-1)]).normalize()
     if(abs(u.dot(d))>.99)u.set(0,1,0)
     const v=d.clone().cross(u).normalize();u=v.clone().cross(d).normalize()
     for(let j=0;j<8;j++){
       const a=j*PI/4,normal=u.clone().multiplyScalar(cos(a)).addScaledVector(v,sin(a))
       const p=coords[i].clone().addScaledVector(normal,radius)
       n.setXYZ(i*8+j,...normal.toArray());verts.setXYZ(i*8+j,...p.toArray())
     }
   }
   verts.needsUpdate=n.needsUpdate=true;tube.geometry.computeBoundingSphere()
 }
 return tube
}

export async function observatory(c){
 const {id,root,T,on,apply,next,label,load,seek}=c
 const b=await casework(c,'orrery')
 const {group,piece,box,rod,ball,mesh,pin,change,cursor,vector,imageSurface,vec,segment}=b
 if(id==='sunHeight')return shadowLab(c,b)
 const geo=id==='coord',day=id==='globe',season=id==='seasons',arrival=id==='datelineFlight',clocks=id==='localTime',slope=id==='sunIncline'
 const body=await load('earth.glb')
 const main=group(season?-1.751:0,0,0)
 main.add(body)
 const world=body.getObjectByName('World'),r=1.55,texture=world.material.map,light=vec(0,0,1)
 world.material.dispose()
 const surface=world.material=globeSurface(T,texture,light,id)
 const focus=c.focus
 focus(world,'地球表面','地表影像来自 Natural Earth。太阳光照在地表形成昼半球和夜半球。')
 const plinth=piece('celestial',0,-1.938,0,1,0,main)
 plinth.material.metalness=.198
 const axis=rod([0,-1.74,0],[0,1.774,0],.026,0xd8a554,main,brass)
 const cap=ball(.068,0xfcc064,0,1.775,0,main,brass)
 const support=meridianArc(c,b,main,0xcd943e,.025,1.683)
 support.rotation.y=-2.36
 const equator=mesh(new T.TorusGeometry(1.56,.007,8,168),0xf9f9dc,0,0,0,body)
 equator.rotation.x=PI/2
 const lat=mesh(new T.TorusGeometry(1.57,.011,8,168),0xffdb52,0,0,0,body)
 lat.rotation.x=PI/2;lat.material.emissive.set(0x855409)
 const edge=mesh(new T.TorusGeometry(1.562,.008,8,168),0xffe398,0,0,0,body)
 const merA=meridianArc(c,b,body,arrival?0xeb5832:clocks?0x67e9fc:0xffbe30,arrival?.016:.012)
 const merB=meridianArc(c,b,body,0xff6c21)
 const A=ball(.059,clocks?0x00dcff:0xffb71f,0,0,0,body,{emissive:clocks?0x037197:0xef5111})
 const B=ball(.063,0xfa3911,0,0,0,body,{emissive:0xb32506})
 const a=pin('',[0,0,0],body,clocks?blue:'#a9550e')
 const d=pin('',[0,0,0],body,'#b63b24')
 const north=pin('北极',[0,1.983,0],main,ink)
 const toggle=()=>{manual=!manual;update(...state)}
 const lights=()=>{flat=!flat;update(...state)}
 let manual=false,flat=false,state,additions=()=>{},center=0,hold=null
 const actions=[]
 const api={view:[.013,.174,1],center:[main.position.x,-.114,0],extent:[[-1.791,-2.241,.109],[1.831,2.001,-.342]],fit:1.054}
 const locate=(p,q)=>{
   if(!q)return false
   const lon=atan2(q.x,q.z)/rad,v=asin(clamp(q.y/q.length(),-1,1))/rad
   if(geo)return apply({lon,lat:v})
   if(arrival)return next('dir')
   if(clocks)return apply({b:lon})
   return apply(slope?{a:v}:{lat:v})
 }
 on([world,equator,lat,edge,axis,support],locate,body)
 on([north,cap],()=>clocks?next('hr',1):arrival?next('hours',1):apply(slope?{a:60}:{lat:80}))
 on([plinth],geo||arrival?toggle:lights)
 on([A,a,merA],()=>day?next('start'):clocks?next('hr'):slope?next('a',5):geo?next('lon',15):arrival?next('dir'):next('lat',5))
 on([B,d,merB],()=>clocks?next('b',15):slope?next('k',5):season?next('theta',45):next('s'))
 // Drag a point in the globe's original coordinate frame. Leave free orbit
 // available everywhere else. Recenter only after the gesture is over.
 function dragPoint(point,key){
   point.userData.drag=()=>{
     body.updateWorldMatrix(true,false)
     const matrix=body.matrixWorld.clone().invert(),v=vec(),ray=new T.Ray()
     const sphere=new T.Sphere(vec(),1.599)
     const keep=center
     return r=>{
       ray.copy(r).applyMatrix4(matrix)
       if(!ray.intersectSphere(sphere,v))return
       hold=keep
       try{return key?apply({[key]:atan2(v.x,v.z)/rad}):locate(null,v)}finally{hold=null}
     }
   }
 }
 if(geo||clocks||slope||season)dragPoint(A,clocks?'a':null)
 if(clocks)dragPoint(B,'b')
 const hints={globe:'点球面选纬度，拨动钟面改时间，播放观察昼夜更替',
   coord:'点球面或拖黄点定位，转动地球观察半球分界',
   localTime:'拨左钟改甲地时间，拨右钟改乙地经度。球面蓝、橙点也可拖动',
   seasons:'点轨道上的金点选节气，点地球选纬度。公转方向从北极上空观察',
   datelineFlight:'拖下方航线查看跨线前后，点飞机调转方向。飞行高度已放大',
   sunIncline:'点球面改观测纬度，点太阳改变直射纬度。线段和距离为示意'}

 if(geo){
    const divider=mesh(new T.TorusGeometry(1.574,.009,8,168),0xff8e94,0,0,0,body)
    divider.rotation.y=70*rad
    divider.material.emissive.set(0xaa2452)
    const marker=pin('20°W',pos(-20,-30,1.679),body,'#a42a42')
    const tag=pin('',[0,-1.798,1.34],main,sea)
    const guide=pin('赤道',[0,-.05,0],body,ink)
    const reticle=mesh(new T.TorusGeometry(.128,.012,8,48),0xffffff,0,0,0,body)
    on([divider,marker],()=>apply({lon:state[0].lon===-20?160:-20}))
    on([guide],()=>apply({lat:0}))
    on(reticle,()=>next('lat',5));dragPoint(reticle,null)
    on(tag,()=>next('lon',20))
    actions.push({name:'两半球分界',run:()=>apply({lon:state[0].lon===-20?160:-20})},{name:'零度交点',run:()=>apply({lon:0,lat:0})})
    additions=({p,s})=>{
       const lon=p.lon,latitude=p.lat,name=lon===-20||lon===160?'东西半球分界':lon>-20&&lon<160?'东半球':'西半球'
       change(tag,meridian(lon)+'    '+latName(latitude)+'  ·  '+name)
       const boundary=cos((center+20)*rad)<0?160:-20
       const front=cos((boundary-center)*rad)>.013
       change(marker,meridian(boundary),s&&front,pos(boundary,latitude<0?34:-33,1.677))
       change(guide,'赤道',s,pos(center+46,0,1.65))
       divider.visible=s
       reticle.position.copy(A.position)
       reticle.quaternion.setFromUnitVectors(vec(0,0,1),A.position.clone().normalize())
       change(a,'定位点',s&&abs(latitude)<63,pos(lon,latitude+(latitude>37?-15:13),1.682))
    }
 }else if(clocks){
    const devices=[-1,1].map((k,i)=>{
       const gp=group(k*2.601,-.163,.171)
       piece('telescopeStand',0,-1.251,0,.941,0,gp)
       const {g,turn,rotateClock}=analog(c,b,{x:0,y:0,z:0,k:1.024,color:i?0xd64c20:0x157eac,parent:gp})
       const note=pin('',[0,-1.604,.047],gp,i?orange:blue)
       const name=pin('',[0,1.205,0],gp,i?orange:blue)
       on([gp,note],()=>i?next('b',15):next('hr'))
       on(name,()=>next(i?'b':'a',15))
       if(i)rotateClock(()=>state[0].b/15,x=>apply({b:clamp(x,-11,11)*15}))
       else rotateClock(()=>state[0].hr,x=>apply({hr:mod(x,24)}))
       return {turn,name,note}
    })
    api.view=[0,.117,1]
    const difference=pin('',[0,-1.794,1.271],root,ink)
    const swap=()=>{
      const {a,b,hr}=state[0];apply({a:b,b:a,hr:mod(hr+(b-a)/15,24)})
    }
    on(difference,swap)
    actions.push({name:'对调甲乙',run:swap})
    additions=({p,s})=>{
       const diff=(p.b-p.a)/15,v=p.hr+diff
       devices.forEach(({turn,name,note},i)=>{
          const h=i?v:p.hr
          turn(60*h)
          change(name,(i?'乙地  ':'甲地  ')+meridian(i?p.b:p.a))
          change(note,(i?v>=24?'次日  ':v<0?'前日  ':'同日  ':'当地  ')+hh(h*60))
       })
       change(difference,'乙 − 甲   '+(diff>0?'+':'')+diff+' 小时',s)
       change(a,p.a===p.b?'甲、乙':'甲',s,pos(p.a,10,1.623))
       change(d,'乙',s&&p.a!==p.b,pos(p.b,-10,1.623))
    }
 }else if(arrival){
    // The reference lesson uses four idealized UTC offsets. Keep the
    // timeline's quarter-zone boundaries exactly aligned to its data readout.
    api.view=[0,.158,1]
    api.center=[0,-.189,0]
    const flightPath=u=>pos(165+30*u,22+sin(PI*u)*5,1.663+.302*sin(PI*u))
    const arc=arm(c,b,body,.014,0xfff8ac)
    arc.setArc(1,flightPath)
    const plane=piece('jetliner',0,0,0,.605,0,body);plane.material.side=T.DoubleSide
    const band=[-1,1].map(k=>{
       const g=meridianArc(c,b,body,0xade7e8,.006)
       g.rotation.y=(180+k*7.5)*rad
       ball(.045,k<0?0x66fef2:0xff9934,...flightPath(k<0?0:1),body)
       return g
    })
    const dial=group(0,-1.803,1.666)
    dial.rotation.x=-.213
    const strip=piece('timeRibbon',0,0,-.027,1,0,dial)
    const runway=imageSurface(4.954,.814,0,0,0,dial,1240)
    const selected=box(.047,.163,.037,0xffc339,0,-.151,.033,dial)
    const stop=pin('',[0,-.57,1.614],main,blue)
    const dayTag=pin('',[0,1.361,1.457],root,orange)
    let last=-1
    const at=f=>seek(state[0].dir?1-f:f)
    cursor(runway.face,q=>at(clamp((q.x+1.722)/3.444)))
    for(const o of [selected,strip])Object.assign(o.userData,{pick:runway.face.userData.pick,drag:runway.face.userData.drag,cursor:'ew-resize'})
    on([plane,arc,dayTag,stop,band],()=>next('dir'))
    actions.push({name:'跨线前',run:()=>seek(.487)},{name:'跨线后',run:()=>seek(.513)})
    const zones=['东十一区','东十二区','西十二区','西十一区']
    additions=({p,t,s})=>{
       const u=clamp(t/12),f=p.dir?1-u:u,zone=p.dir?3-floor(3*u+.5):floor(3*u+.5)
       const at=vec(...flightPath(f)),direction=vec(...flightPath(f+.0001)).sub(at).normalize().multiplyScalar(p.dir?-1:1)
       const span=direction.clone().cross(at).normalize(),above=span.clone().cross(direction).normalize()
       plane.position.copy(at)
       // +X is the nose and +Y is the cabin roof.
       plane.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(direction,above,span))
       const m=p.start*60+round(p.hours*60*u)+60*([11,12,-12,-11][zone]-(p.dir?-11:11))
       change(dayTag,'7 月 '+(15+floor(m/1440))+' 日  '+hh(m))
       change(stop,(p.dir?'向西':'向东')+'  ·  '+zones[zone]+(u<.5?'  ·  未跨线':p.dir?'  ·  加一天':'  ·  减一天'),true)
       change(a,'180°',s,pos(180,-43,1.659))
       band.forEach(q=>q.visible=s)
       A.visible=B.visible=false
       selected.position.x=(f-.5)*3.444
       if(last===zone+' '+s)return
       last=zone+' '+s
       runway.paint(({text,rect,line})=>{
          rect(0,0,4.926,.783,.129,'#123d55')
          for(let i=0;i<4;i++){
             const x=(i-1.5)*1.148
             if(i===zone)rect(x,.111,1.105,.362,.069,'#077b82')
             text(s?zones[i]:['+11','+12','−12','−11'][i],x,.098,.174,'#effbfe')
          }
          line([-1.733,-.183],[1.733,-.183],'#83ced9',.026)
          if(s)for(const u of [-1,0,1])line([u*1.148,-.279],[u*1.148,.331],u?'#6397ad':'#ff8063',u?.01:.033)
       })
    }
 }else if(season){
    // A north-polar view of a circular orbit. At summer solstice the
    // northern end of every axis points towards the Sun (+Z on this dial).
    api.view=[.046,.336,1];api.center=[-.021,-.11,0];api.extent=[[-3.543,-2.206,.18],[3.841,1.739,-.25]]
    const mount=group(1.922,-.386,0)
    mount.rotation.x=.686
    const basin=piece('orbit',0,0,0,1.065,0,mount)
    sun(c,b,.314,group(0,.391,0,mount))
    const mini=group(1.115,.368,0,mount)
    mini.rotation.z=23.5*rad
    const gl=world.clone()
    gl.scale.multiplyScalar(.18);mini.add(gl)
    gl.material=globeSurface(T,texture,new T.Vector3(1,0,0),'seasons')
    rod([0,-.428,0],[0,.46,0],.017,0xe5b561,mini)
    ball(.038,0xe97831,0,.455,0,mini)
    const shaft=vector([0,.347,0],[1,.347,0],0xffdf70,mount,.022)
    const current=pin('',[1.96,1.705,.02],root,ink)
    const stops=['春分','夏至','秋分','冬至'].map((name,i)=>{
       const a=i*PI/2
       const point=ball(.082,0xffbc33,1.116*sin(a),.113,1.116*cos(a),mount)
       const title=pin(name,[1.723*sin(a),.184-.276*cos(a),1.86*cos(a)],mount,orange)
       on([title,point],()=>apply({theta:i*90}))
       return title
    })
    on(basin,(p,q)=>apply({theta:mod(atan2(-q.z,q.x)/rad,360)}),mount)
    on([gl,current,shaft],()=>next('theta',45))
    actions.push({name:'下一节气',run:()=>apply({theta:(floor(state[0].theta/90)+1)*90%360})})
    additions=({p,t,dec,s})=>{
       const ang=(p.theta+20*t)*rad
       const x=sin(ang),z=cos(ang)
       mini.position.set(1.116*x,.37,1.116*z)
       gl.material.uniforms.solar.value.set(-x,0,-z).applyAxisAngle(vec(0,0,1),-23.5*rad)
       shaft.set([.348*x,.37,.348*z],[.809*x,.37,.809*z])
       change(current,'直射 '+latName(+fmt(dec,1)),true)
       stops.forEach(o=>o.visible=s)
       change(d,'直射点',s,pos(120,dec-10,1.624))
       change(a,'观察点',s&&abs(p.lat-dec)>14,pos(120,p.lat+(p.lat>55?-11:11),1.621))
    }
 }

 if(day||slope){
    api.view=[.019,.128,1]
    api.center=[slope?-.81:0,-.07,0]
    api.extent=[[-3.636,-2.208,.107],[slope?1.874:3.713,2.084,.023]]
    const solar=sun(c,b,.322,main)
    const rays=row(5,j=>vector([-3,(j-2)*.335,0],[-1.84,(j-2)*.335,0],0xf4aa2a,main,j===2?.026:.017))
    const sol=pin('',[-2.92,.58,0],main,orange)
    const info=pin('',[0,-1.807,1.187],main,ink)
    const sunAction=()=>day?next('s'):next('k',5)
    on([solar,sol,rays],sunAction)
    on(info,()=>day?next('start'):next('a',5))
    if(day)api.extent[0][0]= -3.774
    const watch=day?analog(c,b,{x:2.636,y:-.036,z:.104,k:.952,color:0xcc5211}):null
    const obs=day?pin('',[2.641,1.218,.03],main,ink):null
    const readout=day?pin('',[2.648,-1.616,0],main,blue):null
    if(day){
       const stand=piece('telescopeStand',2.637,-1.312,0,.947)
       on([watch.g,obs,stand,readout],()=>next('start',1))
       watch.rotateClock(()=>state[0].start,x=>apply({start:mod(x,24)}))
    }
    const sunbeam=!day?vector([-2,0,0],[-1.61,0,0],0xff9d17,main,.018):null
    const tangent=!day?rod([0,0,0],[0,1,0],.014,0x2e6e73,main):null
    const alt=!day?arm(c,b,main,.017,0xeb4a28):null
    const angle=!day?pin('',[0,.081,0],main,orange):null
    if(!day){
       main.add(a,d)
       on([sunbeam,alt,angle,tangent],()=>next('a',5))
       actions.push({name:'靠近直射纬线',run:()=>apply({a:round(state[0].k)})})
    }
    additions=({p,s,t,dec,latitude,lon,hour})=>{
       const D=vec(-cos(dec*rad),sin(dec*rad),0)
       const tangentDir=vec(sin(dec*rad),cos(dec*rad),0)
       const source=D.clone().multiplyScalar(3.031)
       solar.position.copy(source)
       change(sol,'直射 '+latName(dec),true,[source.x,source.y+.639,source.z])
       for(let i=0;i<5;i++){
          const off=(i-2)*.344
          const p1=D.clone().multiplyScalar(2.584).addScaledVector(tangentDir,off)
          const p2=D.clone().multiplyScalar(1.746).addScaledVector(tangentDir,off)
          rays[i].set(p1.toArray(),p2.toArray())
          rays[i].visible=day?true:i===2
       }
       if(day){
          const daylight=acos(clamp(-tan(latitude*rad)*tan(dec*rad),-1,1))/rad/7.5
          const hhNow=floor(hour*60+1e-4),lit=abs(mod(hour,24)-12)<daylight/2||daylight===24
          watch.turn(hhNow)
          change(obs,'地方时  '+hh(hhNow))
          change(readout,daylight<.01?'极夜':daylight>23.999?'极昼':lit?'白昼':'夜晚')
          change(info,latName(latitude)+'  ·  昼长 '+fmt(daylight)+' 小时')
          const front=cos((lon-center)*rad)>-.03
          change(a,'120°E',s&&front,pos(lon,latitude+(latitude>46?-11:12),1.674))
          north.visible=s&&latitude<72
       }else{
          const diff=latitude-dec,elev=90-abs(diff),v=latitude*rad
          const observer=vec(-cos(v),sin(v),0).multiplyScalar(1.608)
          const horizontal=vec(sin(v),cos(v),0).multiplyScalar(diff>0?-1:1)
          const from=observer.clone().addScaledVector(D,1.672)
          segment(tangent,observer.clone().addScaledVector(horizontal,-.494).toArray(),observer.clone().addScaledVector(horizontal,.833).toArray())
          sunbeam.set(from.toArray(),observer.clone().addScaledVector(D,.088).toArray())
          const arcPt=(u,r=.46)=>{
             const a=elev*rad*u
             return observer.clone().addScaledVector(horizontal,r*cos(a)).addScaledVector(observer,r*sin(a)/1.608).toArray()
          }
          alt.setArc(latitude+' '+dec,arcPt)
          tangent.visible=alt.visible=s
          change(angle,fmt(elev)+'°',s,arcPt(.5,.908))
          change(a,'当地 '+latName(latitude),true,[observer.x+.717,observer.y-.054,.711])
          change(d,'直射点',s&&abs(diff)>18,[-cos(dec*rad)*1.024,sin(dec*rad)*1.315,.721])
          change(info,'正午高度  '+fmt(elev)+'°')
          north.visible=s&&latitude<=53
       }
    }
 }
 function update(p,t=0,s=true){
    state=[p,t,s]
    const dec=day?[23.5,0,-23.5][p.s]:season?asin(sin(23.5*rad)*sin((p.theta+t*20)*rad))/rad:slope?p.k:0
    const latitude=clocks||arrival?0:slope?p.a:p.lat
    const hour=day?p.start+t*2:clocks?p.hr:12
    const lon=arrival?180:clocks?p.a:geo?p.lon:120
    const sub=lon+(12-hour)*15
    center=hold??(day||slope?sub+90:clocks?p.a+atan2(sin((p.b-p.a)*rad),cos((p.b-p.a)*rad))/rad*.5:arrival?180:geo?lon-16:lon+28)
    body.rotation.y=-center*rad
    light.set(...pos(sub,dec,1))
    edge.quaternion.setFromUnitVectors(vec(0,0,1),light)
    edge.visible=!flat&&!geo&&!arrival
    surface.uniforms.shade.value=edge.visible?1:0
    surface.uniforms.grid.value=Number(!!((geo||day||clocks)?s:0)!==manual)
    lat.visible=!!s&&!arrival&&!clocks&&abs(latitude)>.02
    lat.position.y=sin(latitude*rad)*1.57
    lat.scale.setScalar(cos(latitude*rad))
    merA.visible=geo||arrival||clocks
    merA.rotation.y=lon*rad
    merB.visible=clocks
    merB.rotation.y=clocks?p.b*rad:0
    A.position.set(...pos(lon,latitude,1.604))
    B.position.set(...pos(clocks?p.b:sub,dec,1.598))
    B.visible=slope||season||clocks
    a.visible=d.visible=false
    north.visible=!!s&&latitude<66
    additions({p,t,s,latitude,lon,dec,hour})
 }
 if(!geo&&!clocks&&!day)actions.push({name:'经纬网',run:toggle})
 if(!geo&&!arrival)actions.push({name:'昼夜明暗',run:lights})
 return {...api,actions,hint:hints[id],update,dispose(){texture.dispose();texture.source?.data?.close?.()}}
}


async function shadowLab(c,b){
 const {T,on,apply,next,root}=c
 const {piece,group,rod,ball,segment,pin,change,vec,imageSurface}=b
 const dial=piece('sunDial')
 dial.material.side=T.DoubleSide
 const base=.105
 const plain=group(0,base+.005,0)
 const letters=imageSurface(6.67,6.67,0,.006,0,plain,1220)
 letters.face.rotation.x=-PI/2
 letters.paint(({text})=>{
   for(const [label,x,z,color] of [['北',3.046,0,'#b44121'],['南',-3.046,0,ink],['东',0,-3.046,ink],['西',0,3.046,ink]])text(label,x,z,.325,color)
 })
 const needle=piece('dialPointer',0,base,0)
 const line=rod([0,base+.028,0],[1,base+.028,0],.039,0x1f3441)
 const point=ball(.081,0x243f50,1,base+.033,0)
 const light=rod([0,base+.028,0],[1,2,0],.018,0xfaa72c)
 const arc=arm(c,b,root,.024,0x138277)
 const star=sun(c,b,.296,root)
 const angle=pin('',[0,2.819,0],root,sea)
 const height=pin('',[0,1,0],root,ink)
 const length=pin('',[.27,.035,1.04],root,ink)
 const slope=pin('',[0,3.64,.01],root,orange)
 const changeSeason=()=>next('s')
 on([needle,height,line,point,length],()=>next('h'))
 on([star,light,angle,slope,arc],changeSeason)
 on([dial,letters.face],(p,q)=>apply({lat:80*q.x/3.046}))
 return {view:[.058,.51,1],extent:[[-3.42,-.224,3.45],[3.42,4.341,0]],fit:1.096,center:[0,1.211,.017],
    hint:'北在右，东在前。点表盘换纬度，点杆改高度，点太阳换节气',
    actions:[{name:'更换节气',run:changeSeason},{name:'直射赤道',run:()=>apply({s:1,lat:0})}],
    update(p,t,s){
       const dec=[23.5,0,-23.5][p.s]
       const h=90-abs(p.lat-dec),theta=h*rad,sign=p.lat>=dec?1:-1
       const hasShadow=h>0&&h<90
       const actual=hasShadow?p.h/tan(theta):0
       const unit=min(.804,2.302/max(.001,actual)),y0=base+.023
       const y=p.h*unit+y0,x=sign*actual*unit
       const L=min(1.661,2.581/max(cos(theta),.011))
       needle.scale.y=(y-base)/1.019
       needle.scale.x=needle.scale.z=clamp(unit*1.375,.446,1)
       segment(line,[0,y0,0],[x,y0,0])
       point.position.set(x,y0+.008,0)
       line.visible=point.visible=hasShadow
       star.position.set(-sign*L*cos(theta),y+L*sin(theta),0)
       segment(light,star.position.toArray(),[x,y0,0])
       const reach=min(.68,.88*abs(x)+.271,.327+h*.013)
       const foot=(t,r=reach)=>[x-sign*r*cos(t*theta),y0+r*sin(t*theta),.079]
       if(h>0)arc.setArc(h+' '+p.h+' '+sign,foot)
       else if(!arc.geometry.boundingSphere)arc.setArc('hidden',()=>[.018,y0,0])
       star.visible=light.visible=h>0
       arc.visible=!!s&&h>0
       change(angle,'高度角 '+fmt(h)+'°',s&&h>0,foot(.55,reach+.354))
       change(height,'杆高 '+p.h+' m',true,[sign*(abs(x)>.93?.479:.969),max(.677,y+.269),-.471])
       change(length,hasShadow?(sign>0?'向北  ':'向南  ')+fmt(actual)+' m':h<=0?'无直射阳光':'无影',true,[x*.568,y0,1.663])
       change(slope,h<=0?'太阳在地平线下  '+fmt(h)+'°':latName(p.lat)+'  ·  '+['夏至','春秋分','冬至'][p.s],true,h<=0?[.347,3.381,0]:[star.position.x-sign*.147,star.position.y+.635,0])
    }}
}

export {analog,sun}

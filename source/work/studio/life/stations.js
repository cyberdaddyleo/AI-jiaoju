// Measurement equipment for the climate and hydrology field sites.
// Only the gauges are screen-facing when appropriate. The instrument bodies,
// readings, terrain and animated paths remain in the same 3-D coordinates.
import {casework,ink,blue,sea,orange,fmt} from './cabinet.js'
const {PI,min,max,sin,cos,round,abs}=Math
const clamp=(n,a=0,d=1)=>max(a,min(d,n))
const row=(n,f)=>Array.from({length:n},(_,j)=>f(j))
export function vertical(c,objects,select,options={}){
 const {T}=c
 const parent=options.parent||c.root
 const drag=(ray,hit)=>{
   const up=new T.Vector3(0,1,0).transformDirection(parent.matrixWorld)
   const normal=ray.direction.clone().addScaledVector(up,-up.dot(ray.direction))
   if(normal.lengthSq()<.007)return null
   const plane=new T.Plane().setFromNormalAndCoplanarPoint(normal.normalize(),hit.point)
   const local=parent.worldToLocal(hit.point.clone())
   const pos=options.read?options.read():local.y,v=new T.Vector3()
   return beam=>{
      if(beam.intersectPlane(plane,v))return select(pos+parent.worldToLocal(v).y-local.y)
   }
 }
 for(const object of [objects].flat(Infinity)){
   object.traverse(o=>{if(o.isMesh){o.userData.drag=drag;o.userData.cursor='ns-resize'}})
 }
}
export async function hydrology(c){
 const {root,id,on,next,apply,T}=c
 const b=await casework(c,'instrument')
 const {piece,group,mesh,box,pin,change,ball,imageSurface}=b
 const ground=group(),plate=piece('instrumentDeck',0,-1.331,0,1,0,ground)
 const budget=c.id==='rainBudget'
 if(budget){
   ground.position.set(-1.974,.026,-.032);ground.scale.setScalar(.903)
   ground.rotation.y=-.208
 }
 const anchor=(t,p,k)=>c.label(t,p,{...k,parent:ground})
 const local={...c,root:ground,label:anchor}
 if(!budget){
   const deck=group(0,-1.141,2.217,ground)
   const meter=imageSurface(3.303,.377,0,0,0,deck,950)
   const set=()=>next('q',50)
   on([meter.face,plate],set)
   return {local,update(p){
     const difference=p.rain-p.e-p.q
     meter.paint(({rect,text})=>{
       rect(0,0,3.299,.363,.081,'#183c52')
       text('储水变化',-1.524,0,.179,'#f5fbff','left')
       text((difference>0?'+':'')+difference+' mm',1.456,0,.199,difference===0?'#d4fcff':difference>0?'#83f4c0':'#ffd298','right')
       rect(-.027,0,.964,.078,.031,'#547789')
       rect(-.029,0,.021,.171,0,'#ffefc8')
       if(difference)rect(-.026+difference*.000195,0,abs(difference)*.000391,.082,.033,difference>0?'#42d9ab':'#f8a44c')
     })
   }}
 }
 const stand=group(3.152,-1.007,.238)
 box(4.141,.249,1.462,0x21445b,0,-.144,0,stand)
 box(4.163,.057,1.472,0xd2a564,0,-.064,0,stand)
 const wells=['降水','蒸散发','径流'].map((name,i)=>{
   const gx=(i-1)*1.34
   const rack=group(gx,0,0,stand)
   rack.scale.set(1.14,1.432,1.14)
   piece('collector',0,0,0,1,0,rack)
   const glass=mesh(new T.CylinderGeometry(.361,.361,1.496,48,1,true),0x90d0e9,0,.936,0,rack,{roughness:.135,metalness:.109,transparent:true,opacity:.18,depthWrite:false,side:T.DoubleSide})
   const water=mesh(new T.CylinderGeometry(.325,.325,1,56),[0x1588c5,0xeb9923,0x12968d][i],0,.334,0,rack,{roughness:.201,metalness:.145})
   const rim=mesh(new T.TorusGeometry(.324,.013,6,56),0xf1feff,0,.391,0,rack)
   rim.rotation.x=PI/2
   const tag=pin(name,[(i-1)*1.34,2.969,0],stand,[blue,orange,sea][i])
   const title=imageSurface(1.252,.443,0,-.113,.78,rack,287)
   title.paint(({rect,text})=>{
      rect(0,0,1.108,.352,.057,'#16364b')
      text(name,0,.01,.181,'#fff')
   })
   const key=i===1?'k':'a'
   const click=()=>next(key,i===1?40:100)
   on([rack,tag],click)
   vertical(c,[glass,water,rim],y=>apply({[key]:(y-.195)*1800/1.474+(i===2?current.k:0)}),{parent:rack,read:()=>rim.position.y})
   return {water,rim,tag}
 })
 const eq=pin('',[0,3.779,.041],stand,ink)
 let current
 on(eq,()=>next('a',100))
 return {local,update(p,s){
    current=p
    wells.forEach(({water,rim,tag},i)=>{
       const vol=[p.a,p.k,p.a-p.k][i],h=vol*1.474/1800
       water.scale.y=h;water.visible=rim.visible=h>.0001
       water.position.y=.195+h/2;rim.position.y=.195+h
       change(tag,vol+'',s)
    })
    change(eq,p.a+' − '+p.k+' = '+(p.a-p.k)+' mm',true)
 }}
}


export async function upland(c,land,rain){
 const {T,root,on,apply,next}=c
 const b=await casework(c,'instrument expedition')
 const {piece,group,box,pin,change,rod,ball,segment,imageSurface,cursor}=b
 const {high,summit,X,Z,surface}=land
 piece('instrumentDeck',0,-1.342,0)
 if(rain){
   const winds=[-1,1].map(k=>{
     const x=k*2.859,z=-.133
     const sock=piece('windSock',x,0,z,.711)
     const meter=piece('rainMeter',x+.235*k,0,1.197,.526)
     const label=pin('',[x,.89,-.708],root,sea)
     on([sock,label],()=>next('wind'))
     on(meter,()=>next('base',250))
     return {sock,meter,label}
   })
   const summitGauge=piece('milestone',summit[0],high,summit[2],.412)
   const top=pin('',[summit[0],high+.869,summit[2]],root,ink)
   on([summitGauge,top],()=>next('h',250))
   let value
   vertical(c,summitGauge,y=>apply({h:2500*y/high}),{read:()=>high*value.h/2500})
   return (p,s)=>{
     value=p
     const ratio=p.h/2500
     winds.forEach(({sock,meter,label},i)=>{
       const from=p.wind===i
       sock.rotation.y=p.wind?PI:0
       sock.position.y=surface(sock.position.x,sock.position.z)*ratio
       meter.position.y=surface(meter.position.x,meter.position.z)*ratio
       change(label,from?(p.wind?'东风':'西风'):'雨影',s&&from,[sock.position.x,sock.position.y+1.011,sock.position.z])
     })
     summitGauge.position.y=high*ratio
     change(top,'海拔 '+p.h+' m',s,[summit[0],high*ratio+.809,summit[2]])
   }
 }
 // Survey by cableway. Compute the height of each tower from the sampled
 // ground below it. The observation point, not the roof, is at the chosen altitude.
 const start=[-X+.208,0,1.67]
 const dx=summit[0]-start[0],dz=summit[2]-start[2]
 const scale=.589
 const point=u=>[start[0]+dx*u,high*u,start[2]+dz*u]
 const anchors=[0,.328,.69,1]
 for(let j=0;j<anchors.length;j++){
   const t=anchors[j],q=point(t),h=surface(q[0],q[2]),yb=q[1]+scale
   if(j===0||j===anchors.length-1){
     const terminal=piece('mountainStation',q[0],h-.029,q[2],.528,-.206)
     on(terminal,()=>apply({a:j?5000:0}))
   }else{
     const truss=group(q[0],0,q[2])
     for(let k of [-1,1]){
        rod([0,h-.074,k*.109],[0,yb,k*.037],.026,0x265467,truss)
        rod([0,h,k*.109],[0,yb*.999,-k*.037],.014,0xd7d6b3,truss)
     }
     box(.111,.077,.373,0xcf722d,0,yb,0,truss)
     on(truss,()=>apply({a:t*5000}))
   }
 }
 const cables=[-1,1].map(k=>{
   const a=point(0),d=point(1)
   return rod([a[0],scale,a[2]+k*.092],[d[0],scale+high,d[2]+k*.092],.014,0x34586d)
 })
 const gondola=group()
 piece('cabinLift',0,0,0,.765,.075,gondola)
 const foot=ball(.069,0xffc33d,0,-scale,0,gondola)
 const tag=pin('',[0,.362,.056],gondola,orange)
 const pole=rod([0,0,0],[1,1,1],.018,0xd45319)
 const guide=imageSurface(.761,2.801,2.971,1.23,1.528,root,262)
 guide.face.rotation.x=-.331
 const pos=k=>1.088*k/30
 let current
 const action=()=>next('a',500)
 on([gondola,tag,pole],action)
 vertical(c,[gondola,pole],y=>apply({a:y/high*5000}),{read:()=>high*current.a/5000})
 on(cables,(p,q)=>q&&apply({a:(q.x-start[0])/dx*5000}))
 cursor(guide.face,q=>apply({a:(current.k-q.y/1.088*30)/.006}))
 guide.face.userData.cursor='ns-resize'
 return (p,s)=>{
    const u=p.a/5000,q=point(u)
    const temp=+fmt(p.k-.006*p.a,1)
    const y=q[1]+scale
    gondola.position.set(q[0],y,q[2]+.093)
    const h=surface(q[0],q[2])
    segment(pole,[q[0],h,q[2]+.093],[q[0],q[1],q[2]+.093])
    pole.visible=h<q[1]-.036
    change(tag,p.a+' m   ·   '+temp+' ℃')
    const sig=temp+'/'+p.k
    if(current?.sig===sig)return
    current={...p,sig}
    guide.paint(({line,text,rect})=>{
      rect(0,0,.749,2.786,.086,'#f8fdffff')
      rect(-.216,.012,.071,2.132,.038,'#d1e2eb')
      rect(-.216,pos(temp)/2,.112,max(.026,abs(pos(temp))),.047,temp<0?'#1088bd':'#dc541c')
      for(let k=-30;k<=30;k+=5){
         line([-.119,pos(k)],[k%10?-.051:.025,pos(k)],'#4e7382',.016)
         if(!(k%10))text(String(k),.18,pos(k),.125,ink)
      }
      text('气温 / ℃',0,1.252,.123,ink)
      text(temp+' ℃',0,-1.254,.134,temp<0?blue:orange)
    })
 }
}


export async function coastField(c){
 const {T,on,apply,root,next}=c
 const b=await casework(c,'instrument volcanic expedition')
 const {piece,group,box,mesh,rod,pin,change,ball,imageSurface,segment}=b
 const deck=piece('instrumentDeck',0,-.483,0,[.739,.532,.736])
 const boat=piece('pilot',-2.041,.099,-.671,.495,-.054)
 const vane=piece('windSock',.519,.219,.923,.42)
 const thermometers=['sea','land'].map((key,i)=>{
   const x=(i?1:-1)*2.352
   const v=group(x,i?.205:.108,1.031)
   const h=.998
   const disk=mesh(new T.CylinderGeometry(.232,.253,.108,32),0x264d62,0,.062,0,v)
   const stem=box(.265,h+.233,.106,0xfdf5d2,0,.606,0,v)
   const frame=box(.323,h+.268,.094,0x175577,0,.606,-.041,v)
   const line=rod([-.031,.146,.077],[-.031,1.121,.077],.029,0xcecab8,v)
   const bulb=ball(.086,i?0xed5817:0x007fbd,-.033,.213,.113,v)
   const mercury=rod([-.031,.197,.097],[-.031,1.12,.097],.028,i?0xe94a1a:0x0578af,v)
   const divisions=imageSurface(.243,1.123,0,.631,.112,v,128)
   divisions.paint(({text,line})=>{
     text('℃',-.028,.502,.076,ink)
     for(let j=0;j<=12;j++){
       const y=.072*j-.398
       line([j%2?.064:.034,y],[.119,y],ink,.009)
     }
   })
   const update=()=>next(key,2)
   on(v,update)
   vertical(c,v,y=>apply({[key]:12+24*(y-.233)/.864}),{parent:v})
   return temp=>{
     segment(mercury,[-.03,.19,.129],[-.03,.233+(temp-12)*.036,.129])
   }
 })
 const tag=pin('',[0,2.554,.043],root,ink)
 const equal=()=>apply({land:now.sea})
 let now
 on([boat],()=>next('sea',2))
 on([vane,tag],()=>apply({sea:now.land>now.sea?26:22,land:now.land>now.sea?20:32}))
 on(deck,equal)
 return {equal,update(p,t){
    now=p
    const dir=Math.sign(p.land-p.sea)
    vane.rotation.y=dir>0?0:PI;vane.visible=!!dir
    thermometers[0](p.sea);thermometers[1](p.land)
    boat.position.x=-1.983+.202*sin(t*.481)
    boat.rotation.z=.022*sin(4*t)
    change(tag,dir>0?'海风  ·  海面吹向陆地':dir<0?'陆风  ·  陆地吹向海面':'同温  ·  无热力环流')
 }}
}

export async function hydrometer(c,banks,D){
 const {T,on,apply,next,root}=c
 const b=await casework(c,'instrument expedition')
 const {piece,group,rod,box,ball,pin,change,vec,segment}=b
 const winches=[-1,1].map((k,i)=>piece('aerial',k*.958,.95,-.831,.398,0,banks[i].group))
 const wire=rod([-1,1.312,-.827],[1,1.312,-.827],.012,0x273749)
 const wheel=box(.188,.096,.136,0xd5541f,0,1.327,-.827)
 const lead=rod([0,.3,-.834],[0,1.337,-.834],.012,0x263a50)
 const buoy=piece('buoy',0,0,-.827,.556)
 const gauge=piece('staff',0,0,1.297,[.783,.78,.778])
 const result=pin('',[0,-.711,D+.276],root,ink)
 const site=piece('weatherStation',-1.31,.953,1.252,.341,.081,banks[0].group)
 const read=()=>next('depth',.5),width=()=>next('bottom',2)
 const speed=()=>next('v',.25)
 on([gauge,wheel,buoy,lead],read)
 on([wire,winches],width)
 on([site,result],speed)
 let p0
 vertical(c,[wheel,buoy,lead],y=>apply({depth:y/.156}),{read:()=>p0.depth*.156})
 vertical(c,gauge,y=>apply({depth:y/.156}))
 return (p,s,w,h)=>{
    p0=p
    segment(wire,[-w/2-.958,1.317,-.836],[w/2+.958,1.317,-.836])
    segment(lead,[0,h+.132,-.834],[0,1.299,-.834])
    gauge.position.x=-w*.389
    buoy.position.y=h
    const area=p.depth*(p.bottom+p.depth*2)
    change(result,fmt(area)+' m² × '+p.v+' m/s = '+fmt(area*p.v)+' m³/s',s)
 }
}

export async function synoptic(c){
 const b=await casework(c,'instrument expedition')
 const {T,root,on,apply,next,seek}=c
 const {piece,group,rod,box,ball,pin,change,imageSurface,series}=b
 const station=piece('weatherStation',0,.048,1.062,.488,.047)
 const ground=piece('instrumentDeck',0,-.461,0,[.781,.582,.681])
 const town=piece('camp',1.889,.024,.562,.648,-.052)
 const gauge=piece('windSock',2.466,.089,.856,.414)
 const travel=imageSurface(5.48,.364,0,-.196,1.435,root,1200)
 travel.paint(({rect,text,line})=>{
    rect(0,0,5.477,.353,.061,'#153b54')
    text('西',-2.541,-.011,.154,'#fff')
    text('东',2.513,-.011,.154,'#fff')
    text('行程 / km',-2.054,-.003,.118,'#b6e6fa')
    for(let j=0;j<13;j++){
       const x=(j-6)*.26
       line([x,.045],[x,.142],'#ffcd67',.014)
       if(!(j%2))text(String(j*20),x,-.053,.112,'#effbff')
    }
 })
 const bar=box(.068,.176,.022,0xf0be31,0,-.063,1.465)
 const aim=ball(.064,0xffffff,0,.014,1.451)
 const status=pin('',[0,1.974,-.279],root,ink)
 const flip=()=>next('mode'),slow=()=>next('v',5)
 on([gauge,town,status],slow)
 on([ground],flip)
 const at=()=>seek(now.x/240)
 let now
 b.cursor(travel.face,q=>seek(clamp(q.x/3.12+.5)))
 const where=()=>now
 return {station,at,where,update(p,t){
   now=p
   gauge.rotation.y=0
   bar.position.x=aim.position.x=(t*24-120)*.013
   const elapsed=t*24/p.v,passed=t*24-p.x
   const when=abs(passed)<.05?'正在过境':passed<0?'距测站 '+fmt(-passed,1)+' km':'已过站 '+fmt(passed,1)+' km'
   change(status,fmt(elapsed,1)+' h  ·  '+when,true,[p.mode?-1.134:1.181,1.837,-.072])
 }}
}

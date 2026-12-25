import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
import {terrain} from './glassAtlas.js'
export const kit='district expedition husbandry harbour agriculture survey township'
export function road(d,g,x,y,z,width=6.132,s=.526){
 d.brick(width,.061,s,0x506075,x,y,z,.021,g)
 const marks=ceil(width/.473)
 for(let j=0;j<marks;j++)d.box(width/marks*.489,.014,.026,white,x+((j+.5)/marks-.5)*width,y+.033,z,g)
}
export function rails(d,g,x,y,z,w=6.128,s=1,t=.0,train=true){
 const b=d.rig(x,y,z,1,0,g)
 d.brick(w,.077,.513*s,alloy,0,0,0,.035,b)
 for(let j=0;j<29;j++)d.box(w*.014,.064,.478*s,loam,w*(j/29-.4824),.041,0,b)
 for(let j of [-1,1])d.box(w,.035,.036,steel,0,.091,j*.149*s,b)
 if(train)d.piece('train',t,.103,0,s,0,b)
 return b
}
export function port(d,g,mode='industry'){
 const {rig,piece,box,brick,vector,rod}=d
 const rail=mode==='rail',oil=mode==='oil',pure=mode==='water'
 bed(d,g,6.336,3.857,mode==='oil'?sand:0xa6c083)
 brick(6.347,.139,1.781,0x4dbacb,0,.088,1.046,.036,g)
 for(let j=0;j<45;j++)box(.245+.105*sin(j),.012,.021,j%3?0x8bdae1:white,2.868*sin(j*5.394),.16,1.064+.783*cos(j*2.4),g)
 road(d,g,0,.039,-.193,6.285,.433)
 for(let x of [-1.994,-.827,.165])piece('waterfront',x,.15,.505,.749,1.571,g)
 const ship=piece(oil?'tanker':mode==='unload'?'bulkCarrier':'freighter',.906,.182,1.325,.793,mode==='leave'?PI-.035:.025,g)
 if(oil||pure)piece('tanks',-.515,.061,-1.161,.852,.183,g)
 else piece('foundry',-.691,.039,-1.311,.734,0,g)
 piece(oil?'pump':pure?'metropolis':'workshop',1.389,.033,-1.121,.879,-.082,g)
 if(rail)rails(d,g,0,.181,-.286,6.267,.652,-.79)
 else piece('coolTruck',-2.354,.074,-.199,.684,0,g)
 if(pure||mode==='unload'||mode==='leave'){
    const p=[.48,.854,1.237],b=[-.839,1.291,-.426]
    vector(mode==='leave'?b:p,mode==='leave'?p:b,orange,g,.061)
    if(pure)vector([.162,1.35,-1.036],[.828,1.361,-1.029],blue,g,.047)
 }
}
export function dairy(d,g,phase='pasture',cold=false){
 const {piece,box,rod,vector}=d
 bed(d,g,6.161,3.671,0x91c955)
 const town=phase==='market'||phase==='city',plant=phase==='chill'||phase==='processing'
 if(town||plant){
   road(d,g,0,.047,1.14,6.125,.648)
   piece(plant?'mill':'metropolis',1.691,.048,-.589,plant?1.147:.947,-.136,g)
   piece(cold||plant?'coolTruck':'taxi',.573,.081,1.182,1.069,0,g)
   if(phase==='city'||phase==='chill')vector([-.861,1.064,.299],[.965,1.064,.299],orange,g,.046)
 }else{
   piece('farmstead',1.657,.047,-.732,.964,0,g)
   if(phase==='wet')showers(d,g,-1.442,2.549,0,.947,13)
 }
 for(let j=0;j<2;j++){
   const x=town||plant?-.592-j*1.413:-1.463+j*1.918
   d.piece('dairy',x,.032,town||plant?.127-1.061*j:.673-.901*j,.975-.162*j,-.163*j,g)
 }
 for(let j=0;j<15;j++){
   const x=-2.836+2.663*(j%8)/7
   spray(d,g,x,.046,1.645-3.319*floor(j/8),.431,0x4e9123,5)
 }
}
export function basin(d,g,kind,level=1){
 const {piece,box,vector,rod}=d
 const dry=kind==='nile',drop=kind==='canyon'
 const delta=kind==='delta'||dry,low=kind==='plain'
 const side=z=>.217*sin(z*2.297)
 const H=(x,z)=>.105+max(0,.694-z*.577)*(low?.073:dry?.253:drop?1.386:.572)*(1-.859*hill(x-side(z),0,.594))+.049*rough(x,z)-.237*hill(x-side(z),0,drop?.537:.296)
 const f=relief(d,g,H,{h:3.971,tone:(x,z,y)=>dry?abs(x-side(z))<.707||z>1.104&&abs(x)<(z-.771)*1.439?0x79af36:sand:y>1.298?granite:meadow})
 if(delta)for(let s of [-1,1])f.plot(u=>[side(.811+u*1.13)+s*u*.918,.811+u*1.13],.104,river,31,.097)
 f.plot(u=>[side(f.Y(u)),f.Y(u)],drop?.211:.164,cove,57,.106)
 if(drop){
   for(let j=0;j<level;j++){
     const z=j*1.297-.514
     place(d,g,f,'dam',side(z),z,.637,0)
   }
   vector([-.033,2.053,-1.349],[.037,.868,.261],blue,g,.047)
 }else for(let s of [-1,1]){
   if(kind==='delta'||low){
    for(let t=0;t<3;t++){
     const z=.948*(t-1)
     place(d,g,f,t===1&&level>=1?'camp':'paddy',(t===1?1.212:1.559)*s,z,.589,.043)
    }
    if(level>=2)place(d,g,f,'metropolis',-.892,-.81,.538,.045)
   }else for(let j=0;j<9;j++){
     const z=1.722*(j/4-1)
     const x=side(z)+s*(.493+(j>6?.394:0))
     place(d,g,f,dry&&level>=1&&j%3===0?'camp':dry?'palmTree':'larch',x,z,.297,j)
   }
 }
 if(delta)d.brick(6.12,.172,.857,0x39b5cc,0,.044,2.316,.046,g)
 return f
}
export function pasture(d,g,t,k=0){
 const dry=t==='dry',ice=t==='ice',mowed=t==='cut',wet=t==='rain'
 bed(d,g,6.021,3.516,dry?0xc5aa50:ice?0xd0e7ef:0x90ba4a)
 if(ice){
   d.brick(1.173,.122,3.486,0x7dc3d3,.294,.041,0,.046,g)
   for(let j=0;j<21;j++)d.brick(.151+.17*cos(j)**2,.139,.214,white,.304+.391*sin(j*1.292),.071,1.456*cos(j*2.317),.028,g)
   d.vector([.227,.422,1.306],[.227,.426,-1.36],blue,g,.057)
 }
 for(let j=0;j<21;j++){
   const x=2.576*cos(2.732*j),z=1.429*sin(j*1.626)
   if(ice&&abs(x)<.953)continue
   if(mowed&&x>-.281){
     d.disk(.139,.209,loam,x,.112,z,g)
     d.disk(.104,.02,sand,x,.224,z,g)
   }else if(wet||dry){
      spray(d,g,x,.039,z,.721+.331*cos(j),dry?0xc98c30:lime,7)
   }else d.piece(ice?'larch':j%5===1?'palmTree':'greenTree',x,.048,z,.692+.25*cos(j*.533),j,g)
 }
 if(dry||wet)for(let j=0;j<3;j++){
   const x=1.983*(j-1),z=-.552+.45*cos(j)
   d.piece('bushes',x,.043,z,.936,.141*j,g)
 }
 if(t==='rain'||t==='canopy')showers(d,g,-.103,2.612,0,1.379,23)
 if(dry)solar(d,g,1.214,2.248,0)
}
export function irrigate(d,g,state=0,plains=false){
 const {piece,brick,vector,rod}=d
 const dry=state===0
 bed(d,g,6.151,3.368,plains?meadow:sand)
 for(let j=0;j<2;j++)for(let a=0;a<2;a++){
   const x=1.455*(2*j-1),z=.828*(2*a-1)
   piece(dry?'dryBed':state===1?'paddy':'wheat',x,.02,z,state===2?.758:.983,0,g)
 }
 if(!dry)brick(.358,.193,3.363,0x2aaac5,0,.074,0,.037,g)
 else{solar(d,g,1.572,2.094,-.666);piece('farmstead',-1.536,.136,-.728,.885,.278,g)}
 if(state===1&&plains)showers(d,g,-1.494,2.224,-.598,1.013,18)
 if(state===2)piece('harvester',1.663,.41,.618,.821,.134,g)
}
export function wayTown(d,g,mode='road',length=6.312){
 bed(d,g,length,3.406,0x9ebe60)
 const rail=mode==='rail'
 if(rail)rails(d,g,0,.054,.976,length,.897)
 else road(d,g,0,.025,.896,length,.642)
 if(mode==='road'||mode==='jobs')d.piece('taxi',.36,.083,.936,1.116,0,g)
 if(mode==='cold')d.piece('coolTruck',0,.081,.976,1.321,0,g)
 d.piece(mode==='jobs'?'foundry':'farmstead',-1.818,.038,-.471,.914,.136,g)
 d.piece('metropolis',1.681,.026,-.418,.941,-.089,g)
}

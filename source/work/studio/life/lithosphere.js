// Interactive cutaways of two idealized margins. Time and displacement use
// the prescribed relative speed. Surface detail and fold depths are schematic.
import {casework,ink,sea,blue,orange,fmt} from './cabinet.js'
import {seed,noise} from './landscape.js'
import {sheet,courseLine} from './field.js'
const {sin,cos,PI,abs,max,min,exp,sqrt}=Math
const clamp=(v,l=0,h=1)=>max(l,min(h,v))
const mix=(a,b,k)=>a+(b-a)*k
const row=(n,f)=>Array.from({length:n},(_,j)=>f(j))
const smooth=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u)}
export async function tectonics(c){
 const {T,root,on,next,apply}=c
 const b=await casework(c,'expedition volcanic')
 const {piece,series,box,pin,change,vector,group,rod,ball,tube,segment}=b
 const R=4.208,D=1.746,seaLevel=.527,bottom=-2.226
 const down=group(),growth=group()
 const seaColor=0x238dc4
 // Cross-section mesh with shared surface samples, front, sides and back.
 const strata=(parent,left,right,upper,lower,palette,finish,n=146)=>{
   const x=u=>mix(left,right,u)
   const top=sheet(c,b,n,45,parent)
   const Y=(u,d)=>upper(x(u),d)
   top.rebuild((u,v)=>{
      const a=x(u),z=(2*v-1)*D,y=Y(u,z)
      return [a,y,z,finish(a,y,z),.971+.174*noise(a*9,z*7)]
   })
   for(let side=0;side<4;side++){
     const z=(u)=>side<2?D*(1-side*2):(u*2-1)*D
     const X=u=>side<2?x(u):side===2?left:right
     const N=side<2?n:42,V=palette.length
     sheet(c,b,N,V,parent).rebuild((u,f,i,j)=>{
        const a=X(u),d=z(u),h=upper(a,d),l=lower(a,d)
        const rise=.023*sin(a*4+d*5+f)+.013*cos(7*d+a*10+f)
        const k=f+rise*sin(f*PI)
        return [a,mix(h,l,k),d,palette[min(j,V-1)],(side<2?1:.901)*(.94+.173*noise(a*14+j,d*6+j))]
     })
   }
   sheet(c,b,n,8,parent).rebuild((u,v)=>{
      const z=(2*v-1)*D
      return [x(u),lower(x(u),z),z,palette.at(-1)]
   })
   return top
 }
 const mantlePalette=[0xbe6237,0xd37640,0xe5894d,0xe0783c,0xd56333,0xb84b2f,0xb64025]
 const basalt=[0x8d9ba5,0x536c81,0x2f5062,0x3b4658,0x38465a,0x333d4d,0x304053]
 const earth=[0x755039,0xb78147,0xe1b573,0xc58946,0x975237,0x884735,0x944f30,0x644338,0x593730]
 const leftEdge=-.684
 const y0=(x,z)=>-.076+.018*sin(2.4*x+z*4)-.219*max(0,x+1.636)**1.548+.024*noise(x*7,z*5)
 const ledge=(x,z)=>{
    const coast=smooth(leftEdge,.293,x)
    const rise=.39*smooth(-.414,.82,x)+.141*exp(-((x-1.59)**2))
    return y0(leftEdge,z)*(1-coast)+(.492+rise+.14*noise(2.77*x,2.89*z)+.06*noise(6*x,z*9))*coast
 }
 const seabed=(x,z)=>{
    const r=abs(x)
    return -.496+.796*exp(-r*1.072)-.165*exp(-(r*r/.018))+.067*sin(11.33*r+z*.642)*exp(-r*.351)+.079*noise(4.61*x,5*z)
 }
 const samples=row(2,i=>i?growth:down)
 const bubbles=[],live=[],waterSurfaces=[]
 const wave=(parent,left,right)=>{
    const q=sheet(c,b,123,32,parent,{transparent:true,opacity:.653,roughness:.126,metalness:.098,depthWrite:false})
    q.rebuild((u,v,i,j)=>{
       const x=mix(left,right,u),z=(2*v-1)*D
       return [x,seaLevel+.013*sin(x*6+z*9)+.016*noise(6*x,9*z),z,v>.951?0x45cef2:0x319bd1,.915+.224*noise(x*6,z*11)]
    })
    waterSurfaces.push(q)
    const ripples=group(0,0,0,parent)
    const rand=seed(1291)
    for(let j=0;j<37;j++){
       const x=mix(left+.163,right-.143,rand()),z=(rand()-.5)*D*1.94
       box(.066+rand()*.165,.018,.024,j%2?0x89d9eb:0xc7f6f5,x,seaLevel+.021,z,ripples)
    }
    for(const side of [0,1,2]){
       const tex=sheet(c,b,side===0?119:35,3,parent,{transparent:true,opacity:.454,roughness:.32,depthWrite:false})
       tex.rebuild((u,v,i,j)=>{
          const x=side?side===1?left:right:mix(left,right,u)
          const z=side?(u*2-1)*D:D+.002
          const floor=parent===growth?seabed(x,z):x>leftEdge?min(ledge(x,z),seaLevel):y0(x,z)
          return [x,mix(floor,seaLevel,v),z,[0x1660a9,0x268aca,0x37b4d7,0x90ecf7][j]]
       })
    }
 }
 const slabEnd=1.831
 const floor=(x,z)=>y0(x,z)-.395
 const mantle=(x,z)=>x<leftEdge?floor(x,z):min(-.319,.264-.971*exp(-((x-1.128)**2)/3.01))
 strata(down,-R,R,mantle,()=>bottom,mantlePalette,()=>0xc8692d)
 // Move the tracers down the same dipping surface as the oceanic plate.
 const sub=group(0,0,0,down)
 strata(sub,-R,slabEnd,y0,floor,basalt,()=>0x546a77)
 // Offset the exposed front of the slab from the mantle in the cutaway.
 sub.scale.z=1.012
 const continent=group(0,0,0,down)
 continent.scale.z=1.006
 const underside=(x,z)=>max(mantle(x,z),y0(x,z)+.016)
 strata(continent,leftEdge,R,ledge,underside,earth,(x,y,z)=>y<.654?0xead58d:y>.967?0x7b9148:0x80a84c)
 const volcano=piece('crater',1.643,.942,-.307,.93,0,down)
 const satellite=piece('crater',2.623,.871,-1.011,.561,.114,down)
 const forest=series('larch',53,down),rand=seed(381)
 for(let j=0;j<52;j++){
    const x=mix(.555,4.1,rand()),z=(rand()-.5)*3.218
    if((x-1.628)**2+(z+.308)**2<1.044)continue
    forest.addPart(x,ledge(x,z)-.039,z,.171+.346*rand(),rand()*5)
 }
 forest.build()
 for(let j=0;j<5;j++){
    const x=rand()*.745+3.229,z=rand()*.62-.051
    piece('boulder',x,ledge(x,z),z,.387,rand(),down)
 }
 const cloud=row(7,i=>ball(.094,0x766c66,1.75,2.42,-.31,down,{transparent:true,opacity:.528,depthWrite:false}))
 wave(down,-R,.184)
 const melt=ball(1,0xf45316,1.664,-.237,D+.039,down,{emissive:0x852801})
 melt.scale.set(.416,.238,.086)
 tube([[1.617,-.361,D+.078],[1.562,.162,D+.078],[1.695,.466,D+.063],[1.675,.894,D+.048]],.074,0xf79726,down,{emissive:0x9a2100})
 const magmaArrow=vector([1.26,-.917,D+.098],[1.569,-.445,D+.106],0xffc249,down,.032)
 const slabArrow=vector([.174,-.747,D+.131],[1.121,-1.295,D+.156],0xfbde87,down,.043)
 const trench=pin('海沟',[-.941,.217,1.048],down,ink)
 const cone=pin('火山弧',[1.783,2.892,-.326],down,orange)
 const oceanTag=pin('大洋板块',[-2.663,-.241,D+.117],down,blue)
 const landTag=pin('大陆板块',[3.037,.271,D+.112],down,'#903f22')
 const descending=pin('俯冲带',[.619,-1.457,D+.184],down,ink)
 const vessel=piece('pilot',-2.73,seaLevel-.052,-.257,1.141,.105,down)
 const source=(x,z)=>seabed(x,z)-.473
 strata(growth,-R,R,source,()=>bottom,mantlePalette,()=>0xef9747)
 for(const k of [-1,1]){
   const side=group(0,0,0,growth)
   side.scale.z=1.007
   strata(side,k<0?-R:0,k<0?0:R,seabed,source,basalt,(x,y,z)=>abs(x)<.19?0xcd6928:0x50606e)
   const vent=piece('vent',k*.637,-.145,-.736,.812,k,growth)
   for(let j=0;j<8;j++){
     const bubble=ball(.035,0xccefff,0,0,0,growth,{transparent:true,opacity:.668})
     bubbles.push([bubble,j,k])
   }
   for(let j=0;j<3;j++){
      const x=k*(1.307+j*1.25)
      piece('mafic',x,seabed(x,.412)+.039,.412-.33*j,.922,-.031*j,growth)
   }
   const plate=pin('大洋板块',[k*2.711,-.68,D+.071],growth,blue)
   on(plate,()=>next('rate'))
 }
 const hot=group(0,0,0,growth)
 for(const k of [-1,0,1]){
   const r=ball(1,0xff7723,k*.269,-1.793,D+.037,hot,{emissive:0x812000})
   r.scale.set(.572,.376,.042)
   tube([[k*.276,-1.836,D+.05],[k*.221,-1.031,D+.061],[k*.099,-.205,D+.061],[k*.087,.107,D+.053]],.088,k?0xe14513:0xffc143,hot,{emissive:0xba3002})
 }
 const ridge=pin('洋中脊',[0,.98,-.273],growth,sea)
 const plume=pin('岩浆上涌',[0,-1.837,D+.11],growth,orange)
 wave(growth,-R,R)
 const pilot=piece('pilot',1.978,seaLevel-.047,-.19,1.21,-.216,growth)
 const marks=row(30,i=>ball(.045,0xffe996,0,0,0,root,{emissive:0xad4810}))
 const arrows=[-1,1].map(k=>vector([0,0,0],[1,0,0],0xf18824,root,.051))
 const amount=pin('',[0,-2.496,D+.116],root,ink)
 const swap=()=>next('mode'),faster=()=>next('rate'),later=()=>next('years')
 on([down,growth,amount],swap)
 on([oceanTag,landTag,slabArrow,magmaArrow,arrows,marks],faster)
 on([vessel,pilot,cone,ridge,plume,descending,trench,volcano,satellite],later)
 const extent=[[-4.237,-2.53,D+.117],[4.276,3.22,-1.57]]
 return {view:[.203,.429,1],fit:1.047,center:[0,.271,0],extent,
    actions:[{name:'切换板块边界',run:swap},{name:'增大相对速率',run:faster}],
    hint:'点地层换边界，点箭头改速率，点船改时间。黄色标记随板块移动',
    update(p,t,s){
      const spreading=p.mode===1,progress=p.rate*p.years*t/800
      growth.visible=spreading;down.visible=!spreading
      for(const tag of [trench,cone,oceanTag,landTag,descending,plume,ridge])tag.visible=s
      arrows.forEach((o,i)=>{
        const k=i?1:-1,v=spreading?-k:k,x=(i?2.716:2.345)*k,h=spreading?1.068:i?1.631:.948
        const r=.398+p.rate*.047
        o.set([x+v*r,h,1.18],[x-v*r,h,1.18])
        o.visible=s
      })
      marks.forEach((o,j)=>{
         let x,y
         if(spreading){
           const k=j%2?1:-1
           x=k*((Math.floor(j/2)*.283+.101+progress*1.513)%4.149)
           y=seabed(x,D)-.242
         }else if(j<20){
           x=-R+((j*.304+.198+progress*2.456)%6.046)
           y=y0(x,D)-.226
         }else{
           x=.472+((j-20)*.383+3.795-progress*.571)%3.795
           y=.147+.06*sin(x*3.1)
         }
         o.position.set(x,y,D+.094);o.visible=s&&y>bottom
      })
      cloud.forEach((o,i)=>{
         const f=(t*.437+i/7)%1
         o.position.set(1.728+.379*f+.063*sin(6*i),2.224+.692*f,-.26)
         o.scale.setScalar(.044+f*.169)
         o.material.opacity=.518*(1-f)
      })
      bubbles.forEach(([o,j,k])=>{
         const f=(t*.816+j/8)%1
         o.position.set(.643*k+.112*sin(j+4*f),.201+.342*f,-.752+j*.027)
      })
      slabArrow.visible=magmaArrow.visible=!!s
      change(amount,fmt(p.years*t/8)+' 百万年   ·   相对位移 '+fmt(p.years*t/8*p.rate*10)+' km')
    }}
}

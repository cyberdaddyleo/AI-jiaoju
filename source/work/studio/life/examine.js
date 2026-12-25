import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
export const range=(n,f)=>Array.from({length:n},(_,i)=>f(i))
export function oval(d,g,x,y,z,a,b,e,c,o={}){
 const ob=d.ball(1,c,x,y,z,g,o)
 ob.scale.set(a,b,e);return ob
}
export function spray(d,g,x,y,z,s=1,c=0x7ca72e,n=7){
 const o=d.rig(x,y,z,s,0,g)
 range(n,i=>{
   const a=2.4*i,r=.124+.023*i
   const p=d.rig(.924*r*cos(a),.211+.134*sin(i),r*sin(a),1,-a,o)
   oval(d,p,0,0,0,.082,.305+.109*sin(i),.043,c+(i%3)*0x09100b).rotation.z=-.29-.12*i
 });return o
}
export function flag(d,g,text,x,y,z,w=1.64,col=wet,fill='#f7fcff',h=.438){
 return d.fixed(text,x,y,z,w,h,col,g,fill,721)
}
const profile={medusa:[.356,-.24],carp:[.113,-.238],lizard:[.498,-.37],polliwog:[.427,-.318],frog:[.396,-.633],snail:[.25,-.389],crab:[.54,.302],bee:[.309,-.48],spider:[.962,-.534],hopper:[.251,-.248],grub:[.246,-.355],pupa:[.103,-.472],worm:[.942,.02],roundworm:[.93,.06],butterfly:[.166,-.129],bat:[.291,.033],penguin:[.109,.391],swallow:[.736,-.244],terrier:[.192,-.531],cat:[.247,-.573],wildcat:[.201,-.401],leopard:[.174,-.33],panicle:[.136,.122]}
export function illustrate(d,g,name,x=0,y=0,z=0,w=4.5,h=2.73,pitch,yaw){
 const o=d.rig()
 if(typeof name==='string')d.piece(name,0,0,0,1,0,o);else name(o)
 const [a,b]=profile[name]||[.193,-.181]
 o.rotation.set(pitch??a,yaw??-b,0,'XYZ')
 fitIn(d,o,w,h,4.57,[x,y,z]);g.add(o);return o
}
export function museum(d,script,frames,{size=1,bed=true,...settings}={}){
 const {rig,brick,vector,ghost,rod,hoop,ball,mesh,T}=d
 return showcase(d,script,(g,j)=>{
   const [title,...rows]=frames[j]
   const n=rows.length,dx=6.35/n
   for(let a=0;a<n;a++){
    const [name,txt='',w=1,pitch,yaw,h=1,ink]=rows[a]
    const x=(a-(n-1)/2)*dx
    const k=n===1?1.053:n===2?.914:.81
    const show=rig(x,0,0,k,0,g)
    const o=illustrate(d,show,name,0,.118,0,(dx-.227)*w/k,(n===1?3.044:2.78)*h,pitch,yaw)
    const bounds=new T.Box3().setFromObject(o,true)
    const l=n===1?bounds.min.y/k-.091:n===2?-1.342:-1.062
    if(n>1)o.position.y+=l-bounds.min.y/k+min(.501,.216+.182/(1+bounds.max.y-bounds.min.y))
    if(bed){
      const color=['carp','medusa','polliwog','crab'].includes(name)?0x40bccc:0x79a697
      const r=min((dx-.174)*.5/k,max(.736,(bounds.max.x-bounds.min.x)*.56/k))
      const base=rig(0,l,0,1,0,show)
      base.rotation.x=.201
      const rx=min(1.417,r*.829)/r
      for(const [z,t,c] of [[-.064,.112,0x345674],[0,.049,color],[.034,.027,0xe5f4f6]]){
       d.disk(r,t,c,0,z,0,base).scale.z=r*rx
      }
      oval(d,base,0,.06,0,r*.766,.012,r*rx*.545,navy,ghost(.129))
      if(n===1){
       for(const side of [-1,1])for(let i=0;i<4;i++){
         const q=side*(.313+.18*i)
         rod([(r-.12)*sin(q),.06,(r-.12)*rx*cos(q)],[(r-.053)*sin(q),.06,(r-.053)*rx*cos(q)],.014,steel,base)
       }
      }
    }
    if(txt)flag(d,show,txt,0,l-(bed?.712:.235),1.238,min((dx-.137)/k,.714+.39*txt.length),ink||wet,'#f7fcfe',.47)
    if(a&&n>2){
     const X=x-dx*.5
     vector([X-.181,-.159,.703],[X+.178,-.159,.703],orange,g,.033)
    }
   }
   return {title}
 },{w:6.42*size,h:3.802*size,...settings})
}

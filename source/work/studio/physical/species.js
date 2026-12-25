import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {showcase,fitIn} from '../src/discovery.js'
import species from './species.json'
export const elementColors={C:0x27394e,H:0xcae1f7,O:0xef3731,N:0x2057e0,S:0xffc427,F:0x53dd9c,Br:0x9e452d,Cl:0x2eac43,P:0xff8b19,He:0x73c5e7,Ar:0x9f7ce7,Cu:0xcb7134,Na:0x7058dd,Mg:0x079397,Al:0x69839d,Fe:0x835436,Ag:0x93a5bc,Au:brass,Zn:0x4c859b,Ca:orange,Li:pink,K:0xb549ac,Si:0x8cabe3,Ba:0x2ac7a1}
const names={C:'碳',H:'氢',O:'氧',N:'氮',S:'硫',Cl:'氯',Br:'溴',Cu:'铜',Na:'钠',He:'氦',Ar:'氩',P:'磷',F:'氟',Mg:'镁',Al:'铝',Fe:'铁',Ag:'银',Zn:'锌',Ca:'钙',Li:'锂',K:'钾',Si:'硅'}
export const subdigits=s=>String(s).replace(/[0-9]/g,x=>'₀₁₂₃₄₅₆₇₈₉'[+x])
const special={dioxide:'SO₂',hcl:'HCl',water:'H₂O',ammonia:'NH₃',chlorine:'Cl₂',ethanol:'C₂H₅OH',hydrogen:'H₂',acetate:'CH₃COOC₂H₅',ethanoic:'CH₃COOH',acetaldehyde:'CH₃CHO',methanol:'CH₃OH',ether:'CH₃OCH₃',glycol:'HOCH₂CH₂OH',hydroxide:'OH⁻',sulfate:'SO₄²⁻',nitrate:'NO₃⁻',carbonate:'CO₃²⁻',hydronium:'H₃O⁺',ammonium:'NH₄⁺',sulfide:'H₂S',glycinate:'H₂NCH₂COO⁻',glycinium:'H₃N⁺CH₂COOH',urea:'CO(NH₂)₂'}
export const formula=id=>special[id]||subdigits(species[id]?.formula??id)
export const legend=list=>[...new Set(list)].map(symbol=>[symbol,elementColors[symbol]])
const radii={C:.414,H:.275,N:.415,O:.4,Cl:.513,Br:.533,P:.483}
export function bead(d,symbol,point,g,size=radii[symbol]||.431,selectable=true){
  const color=elementColors[symbol]||steel
  const ball=d.ball(size,color,...point,g,{roughness:.264,metalness:.098})
  if(selectable){
   const label=(names[symbol]||'')+' '+symbol
   ball.userData.tip=label+' · 点按标记'
   ball.userData.pick=()=>{
     if(!g.userData.note) {
       const note=d.plaque('',[0,0,0],hi,g);g.userData.note=note;note.visible=false
     }
     const note=g.userData.note
     if(note.visible&&g.userData.active===ball){note.visible=false;g.userData.active=null}
     else{g.userData.active=ball;note.set(label,[ball.position.x,ball.position.y+size*1.114,ball.position.z]);note.visible=true}
     d.c.refresh()
   }
  }
  return ball
}
export function stick(d,g,a,b,col=steel,r=.09,bonds=1){
 const U=d.vec(...a),V=d.vec(...b),axis=V.clone().sub(U).normalize()
 const direction=d.vec(0,0,1)
 if(abs(axis.z)>.986)direction.set(1,0,0)
 direction.cross(axis).normalize()
 const len=bonds===1.5?1:bonds
 const rods=[]
 for(let j=0;j<len;j++){
   const delta=direction.clone().multiplyScalar((j-(len-1)*.5)*r*2.93)
   const p=U.clone().add(delta),q=V.clone().add(delta)
   rods.push(d.rod(p.toArray(),q.toArray(),r,col,g,{roughness:.374,metalness:.27}))
 }
 return rods
}
// Aromatic pi electrons are delocalised. Mark the ring with a continuous loop.
function ring(d,g,atoms,bonds){
 const ids=[...new Set(bonds.filter(([a,b,w])=>w===1.5).flatMap(([a,b])=>[a,b]))]
 if(ids.length!==6)return
 const vs=ids.map(i=>d.vec(...atoms[i].slice(1)))
 const center=d.vec(0,0,0)
 vs.forEach(v=>center.add(v));center.multiplyScalar(1/6)
 const normal=vs[1].clone().sub(vs[0]).cross(vs[2].clone().sub(vs[0])).normalize()
 const a=d.hoop(.739,.049,amber,...center.toArray(),true,g)
 a.quaternion.setFromUnitVectors(d.vec(0,0,1),normal)
}
export function molecule(d,id,parent,opts={}){
 const g=d.rig(...(opts.xyz||[0,0,0]),opts.size??1,0,parent||d.root)
 if(!species[id])throw Error('缺少分子 '+id)
 const {atoms,bonds}=species[id],nodes=[],links=[]
 const highlight=new Set(opts.highlight||[])
 const ends=new Set(opts.remove||[])
 const radiiScale=opts.volume?1.76:opts.mode==='compact'?.744:1
 const useH=opts.hydrogen!==false
 for(const [i,[el,x,y,z]] of atoms.entries()){
   if(ends.has(i)||el==='H'&&!useH)continue
   const r=radiiScale*(radii[el]||.443)
   const ball=bead(d,el,[x,y,z],g,r,opts.selectable!==false)
   nodes[i]=ball
   if(highlight.has(i))d.ball(r*1.294,amber,x,y,z,g,d.ghost(.246,{emissive:amber,emissiveIntensity:.14}))
 }
 for(const [i,j,w] of bonds){
   if(!nodes[i]||!nodes[j])continue
   const strong=highlight.has(i)&&highlight.has(j)
   const col=strong?orange:opts.sigma?mint:0x8aa4bf
   const count=opts.sigma?1:w
   const bond=stick(d,g,atoms[i].slice(1),atoms[j].slice(1),col,count>1&&count!==1.5?.062:.093,count)
   links.push(bond)
 }
 ring(d,g,atoms,bonds)
 if(opts.rotation)g.rotation.set(...opts.rotation)
 const elements=[...new Set(atoms.filter((a,i)=>nodes[i]).map(a=>a[0]))]
 return {g,nodes,links,atoms,bonds,elements}
}
export function catalogForm(d,g,id,options={}){
 const {width=5.935,height=3.622,at=[0,0,0],...opts}=options
 const object=molecule(d,id,g,opts)
 fitIn(d,object.g,width,height,5.114,at)
 return object
}
export function polymer(d,g,n=8,branch=false){
 const positions=[],atoms=[]
 for(let i=0;i<n;i++)positions.push([1.234*(i-(n-1)/2),.428*(i%2?-1:1),0])
 for(let i=0;i<n;i++){
    const p=positions[i],s=i%2?-1:1
    const edge=[p[0]-1.234,p[1]*-1,0]
    bead(d,'C',p,g);atoms.push(p)
    stick(d,g,i?positions[i-1]:edge,p)
    if(i===n-1)stick(d,g,p,[p[0]+1.234,p[1]*-1,0])
    for(const u of [-1,1]){
     const large=u<0&&branch&&i%2===1
     const a=[p[0],p[1]+s*(large?.941:.61),u*(large?1.181:.884)]
     bead(d,large?'C':'H',a,g);stick(d,g,p,a)
     if(large)for(const t of [-1,0,1]){
       const h=[a[0]+t*.884,a[1]+(t?-.615:.458),a[2]+(t?-.181:-.962)]
       bead(d,'H',h,g);stick(d,g,a,h)
     }
    }
 }
 g.rotation.x=branch?-.369:.219
 return {atoms}
}
export function sugar(d,g,kind='maltose'){
 const simple=kind==='sucrose',long=kind==='starch'
 const rings=long?4:kind==='sugarring'?1:2
 const points=[]
 for(let i=0;i<rings;i++){
   const n=simple&&i===1?5:6,x=(i-(rings-1)*.5)*2.815
   const r=1.082
   const v=Array.from({length:n},(_,j)=>[x+r*cos(j*2*PI/n),r*sin(j*2*PI/n),.136*(j%2?1:-1)])
   points.push(v)
   for(let t=0;t<n;t++){
     const s=t===1?'O':'C'
     bead(d,s,v[t],g,.244)
     stick(d,g,v[t],v[(t+1)%n],t===1||t===0?steel:navy,.068)
   }
   const shape=v.map(([X,Y])=>[X,Y])
   d.poly(shape,.042,n===5?amber:sky,0,0,0,g,d.ghost(.348))
   if(i>0){
     const prev=points[i-1][0],cur=v[floor(n/2)]
     const bridge=between(prev,cur);bridge[1]-=.342
     bead(d,'O',bridge,g,.201)
     for(const p of [cur,prev])stick(d,g,bridge,p,steel,.062)
   }
 }
 return {points}
}

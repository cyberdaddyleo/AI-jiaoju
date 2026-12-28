// Labels belong to the selected mesh. Only their paper tabs may move.
// Rasterise a very small, conservative coverage mask from the points collected
// for camera fitting. No WebGL readback and no layout reads in the solver.
const clamp=(x,l,h)=>Math.max(l,Math.min(h,x))
const sq=x=>x*x
export function outline(){
 let length=0,xy=new Float32Array(4096)
 function vertex(x,y){
  if(length===xy.length){
   const next=new Float32Array(length*2);next.set(xy);xy=next
  }
  xy[length++]=x;xy[length++]=y
 }
 function cost(w,h,camera){
  const nx=Math.min(76,Math.ceil(w/9)),ny=Math.min(64,Math.ceil(h/9)),stride=nx+1
  const mask=new Uint32Array((ny+1)*stride)
  const sx=nx*camera.zoom/(camera.right-camera.left),sy=ny*camera.zoom/(camera.top-camera.bottom)
  for(let i=0;i<length;i+=2){
    const x=(nx*.5+xy[i]*sx)|0,y=(ny*.5-xy[i+1]*sy)|0
    if(x>=0&&x<nx&&y>=0&&y<ny)mask[(y+1)*stride+x+1]=1
  }
  for(let row=1;row<=ny;row++){
   let acc=0
   for(let i=row*stride+1;i<(row+1)*stride;i++){
    acc+=mask[i]
    mask[i]=acc+mask[i-stride]
   }
  }
  const dx=nx/w,dy=ny/h
  return (a,b,r,s)=>{
   const l=clamp(Math.floor((a-2)*dx),0,nx),t=clamp(Math.floor((b-2)*dy),0,ny)*stride
   const j=clamp(Math.ceil((r+2)*dx),0,nx),k=clamp(Math.ceil((s+2)*dy),0,ny)*stride
   return (mask[k+j]+mask[t+l]-mask[t+j]-mask[k+l])/Math.max(1,(j-l)*(k-t)/stride)
  }
 }
 return {vertex,cost,reset:()=>length=0}
}
function crosses(u,v){
 const a=u.x,b=u.y,c=u.ex-a,d=u.ey-b,x=v.x-a,y=v.y-b,f=v.ex-v.x,g=v.ey-v.y
 const det=c*g-d*f
 if(Math.abs(det)<.01)return false
 const p=(x*g-y*f)/det,q=(x*d-y*c)/det
 return p>.015&&p<.985&&q>.015&&q<.985
}
function lineInTab(u,v){
 // Entry/exit against a padded text box, including the end of a short line.
 const dx=u.ex-u.x||.0001,dy=u.ey-u.y||.0001
 let p=(v.a-3-u.x)/dx,q=(v.r+3-u.x)/dx,f=(v.b-3-u.y)/dy,g=(v.s+3-u.y)/dy
 if(dx<0)[p,q]=[q,p]
 if(dy<0)[f,g]=[g,f]
 return Math.max(0,p,f)<Math.min(1,q,g)
}
const collision=(u,v)=>{
 const dx=Math.min(u.r,v.r)-Math.max(u.a,v.a),dy=Math.min(u.s,v.s)-Math.max(u.b,v.b)
 if(dx>-6&&dy>-5)return 3100+(dx+6)*(dy+5)
 return (crosses(u,v)?279:0)+(lineInTab(u,v)||lineInTab(v,u)?238:0)
}
export function layoutPins(w,h,labels,sizes,coverage){
 const n=labels.length,out=new Array(n),closeness=Math.max(54,Math.min(152,.227*Math.min(w,h)))
 const mx=clamp(w*.034,7,40),my=clamp(h*.036,7,38)
 const choices=labels.map((o,index)=>{
  const [x,y]=o.screen,[tw,th]=sizes[index],options=[]
  const left=x<w*.5,dTop=y<h*.5
  function propose(a,b,k){
   // k = 0,1,2,3 indicates left, right, top, bottom
   a=clamp(Math.round(a),5,w-tw-5);b=clamp(Math.round(b),5,h-th-5)
   const r=a+tw,s=b+th
   const ex=k===0?r-2:k===1?a+2:clamp(x,a+tw*.22,r-tw*.22),ey=k===2?s-2:k===3?b+2:clamp(y,b+th*.31,s-th*.31)
   if(k===0&&x<r+6||k===1&&x>a-6||k===2&&y<s+6||k===3&&y>b-6)return
   const distance=Math.hypot(ex-x,ey-y)
   let score=distance/closeness*21+Math.max(0,distance/closeness-1.83)**2*8+Math.max(0,1-distance/38)*23+(k>=2?9:0)
   // Favour continuity during rotation, but never at the cost of a crossing.
   const prior=o.ivSlot
   if(prior&&prior.w===w&&prior.h===h&&sq(x-prior.x)+sq(y-prior.y)<2500){
    score-=Math.max(0,1-Math.hypot(a-prior.a,b-prior.b)/102)*11
   }
   if(o.userData.downward&&ey-y<Math.max(th*.63,.239*distance))score+=88
   const dock=o.userData.dock
   if(dock&&w>547&&k!==(dock<0?0:1))score+=80
   if((k<2&&left!==(k===0))||(k>=2&&dTop!==(k===2)))score+=7
   for(let j=0;j<n;j++){
    const [cx,cy]=labels[j].screen
    if(cx>=a-12&&cx<=r+12&&cy>=b-12&&cy<=s+12)score+=750
    if(j===index)continue
    const gain=((cx-x)*(ex-x)+(cy-y)*(ey-y))/sq(distance)
    if(gain<.07||gain>.99)continue
    const diff=sq(cx-x-gain*(ex-x))+sq(cy-y-gain*(ey-y))
    if(diff<107)score+=82
   }
   const fraction=coverage(a,b,r,s)
   score+=fraction*128+(fraction>.01?8:0)
   options.push({x,y,a,b,r,s,ex,ey,score,w,h,k})
  }
  if(o.element?.classList?.contains('inkPin')){
    // The numbered language tabs remain steady while a bird, boat or
    // turning leaf moves. Keep their leader ends anchored to the real mesh.
    const u=o.ivSlot
    if(u&&u.w===w&&u.h===h&&u.r-u.a===tw&&u.s-u.b===th){
      propose(u.a,u.b,u.k)
      if(options.length)options[0].score-=38
    }
    for(const a of [-1,1]){
      for(const b of [-1,0,1]){
       const span=clamp(w*.065,28,79)
       propose(x+(a<0?-span-tw:span),y-th*.5+b*span,a<0?0:1)
      }
    }
  }
  // Both long edges, followed by the short edges for wide specimens with
  // little free space on either side (leaf sections, chains and cutaways).
  for(const j of [0,1,-1,2,-2,3,-3,4,-4,6,-6]){
    const py=y-th*.5+j*(th+7)
    for(const side of [0,1])propose(side===0?mx:w-tw-mx,py,side)
  }
  if(o.userData.dock&&w>547){
   for(const j of [0,-1,1]){
    const py=y-th*.5+j*(th+9),side=o.userData.dock>0
    propose(x+(side?w*.041:-w*.041-tw),py,side?1:0)
   }
  }
  for(const j of [0,-1,1,-2,2,-3,3]){
    const px=x-tw*.5+j*(tw+8)*.54
    propose(px,my,2);propose(px,h-my-th,3)
  }
  return options.sort((a,b)=>a.score-b.score)
 })
 // Reserve a slot for the most constrained labels first, then reconsider
 // earlier placements using the final neighbours. Ties keep their order.
 const seq=choices.map((v,i)=>i).sort((a,b)=>(choices[b][0]?.score||0)-(choices[a][0]?.score||0))
 for(let sweep=0;sweep<3;sweep++){
  let changed=false
  for(const i of seq){
   let score=Infinity,best=null
   for(const u of choices[i]){
    if(u.score>=score)break
    let e=u.score
    for(let j=0;j<n&&e<score;j++)if(i!==j&&out[j])e+=collision(u,out[j])
    if(e<score){best=u;score=e}
   }
   if(out[i]!==best){out[i]=best;changed=true}
  }
  if(!changed)break
  seq.reverse()
 }
 // Adjacent tabs can be mutually blocked even though a joint move would
 // clear both. For small sets compare a handful of complete arrangements.
 let score=0,difficult=false
 for(let i=0;i<n;i++){
  const a=out[i];if(!a)continue
  score+=a.score;difficult ||= a.score>61
  for(let j=0;j<i;j++)if(out[j]){
   const e=collision(a,out[j]);score+=e;difficult ||= e>0
  }
 }
 if(n<=12&&difficult&&choices.every(v=>v.length)){
  let paths=[{score:0,list:[]}]
  for(const i of seq){
   const next=[]
   let limit=score
   for(const last of paths){
    for(const u of choices[i]){
     if(last.score+u.score>=limit)break
     let sum=last.score+u.score
     for(const a of last.list){sum+=collision(u,a);if(sum>=limit)break}
     if(sum>=limit)continue
     let j=next.length
     while(j>0&&sum<next[j-1].score)j--
     next.splice(j,0,{score:sum,list:last.list.concat(u)})
     if(next.length>13)next.pop()
     if(next.length===13)limit=next[12].score
    }
   }
   paths=next
   if(!paths.length)break
  }
  if(paths.length&&paths[0].list.length===n&&paths[0].score<score){
    seq.forEach((i,j)=>out[i]=paths[0].list[j])
  }
 }
 labels.forEach((o,i)=>o.ivSlot=out[i])
 return out
}


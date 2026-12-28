// Positions in the model source have +Z up and -Y toward the viewer.
// Each track belongs to a real mesh, so selections work throughout a move.
const smooth=x=>{const v=Math.min(1,Math.max(0,x));return v*v*(3-2*v)}
export function storyMotion(T,content,id,set,markers,owner,area,calm){
 let lifted='cue1type6'
 const axes=[new T.Vector3(1,0,0),new T.Vector3(0,0,-1),new T.Vector3(0,1,0)]
 const coord=([x,y,z])=>new T.Vector3(x,z,-y)
 const moves=(set.moves||[]).map(([name,point,axis,frames,pin,drift])=>{
  const target=content.getObjectByName(id+'_'+name)
  if(!target)throw new Error(id+' 缺少场景部件 '+name)
  const wing=name==='cue3rightfan'?1:name==='cue3leftfan'?-1:0
  const shoulder=wing&&coord([wing*.22,.426,2.677]),flap=wing&&new T.Quaternion(),reach=wing&&new T.Vector3()
  const sortType=id==='typeCase'&&/^cue1type\d+$/.test(name)
  const pivot=coord(point),tag=pin>=0?markers[pin]:null,home=tag?.position.clone()
  let state,start,last=0,end
  const apply=(e,phase=0)=>{
   // dx, dy, dz, angle in degrees and scalar magnification about pivot
   state=e
   const [a,b,c,deg,s]=e
   target.visible=s>.001
   target.quaternion.setFromAxisAngle(axes[axis],(deg+(drift?.[4]||0)*phase)*Math.PI/180)
   target.scale.setScalar(Math.max(.00001,s))
   target.position.copy(pivot).negate().multiplyScalar(s).applyQuaternion(target.quaternion).add(pivot)
   target.position.x+=a+phase*(drift?.[1]||0);target.position.y+=c+phase*(drift?.[3]||0);target.position.z-=b+phase*(drift?.[2]||0)
   if(wing){
    const rad=-wing*(.028+.076*phase)
    flap.setFromAxisAngle(axes[1],rad)
    reach.copy(shoulder).applyQuaternion(flap).negate().add(shoulder).multiplyScalar(s).applyQuaternion(target.quaternion)
    target.position.add(reach)
    target.quaternion.multiply(flap)
   }
   target.updateMatrix()
   if(sortType&&name===lifted&&markers[1]){
     if(last===1)markers[1].position.copy(pivot).add(new T.Vector3(.258,.152,-.29)).applyMatrix4(target.matrix)
     else markers[1].position.set(-3.281,.65,-2.082)
   }
   if(tag&&s>.06)tag.position.copy(home).applyMatrix4(target.matrix)
  }
  return {
   set(k,immediate){
    end=sortType&&k===1&&name!==lifted?frames[0]:frames[k]||frames[0];start=state||end;last=k
    if(immediate)apply(end)
   },
   run(t,clock){
    let progress=t
    if(id==='typeCase'&&name.endsWith('imprint'))progress=end[4]>.5?(t-.701)/.299:t/.26
    if(id==='oilSkill'){
     if(name.endsWith('stream'))progress=end[4]>.5?(t-.777)/.223:t/.21
     if(name.endsWith('dipper'))progress=end[0]===0?t/.773:(t-.202)/.798
    }
    const sort=id==='typeCase'&&/type\d+$/.test(name)&&Math.abs(start[0]-end[0])>1
    if(sort){
     const rank=Number(name.match(/(\d+)$/)[1])
     progress=Math.min(1,Math.max(0,(t-.339*(end[0]>start[0]?11-rank:rank)/11)/.661))
    }
    const e=t>=1?end:end.map((v,i)=>start[i]+smooth(progress)*(v-start[i]))
    if(sort)e[2]+=1.358*Math.sin(Math.PI*progress)
    if(name.endsWith('coin')&&t<1){
     const d=Math.min(1,Math.abs(start[0]-end[0]))
     const h=4*smooth(t)*(1-smooth(t))
     e[2]+=1.635*d*h
    }
    const phase=drift&&(drift[5]==null||drift[5]===last)?Math.sin(clock*drift[0]):0
    apply(e,phase)
   },
   moves:()=>!!drift&&!!end[4]&&(drift[5]==null||drift[5]===last)
  }
 })
 let clock=0,transition=1,k=-1,continuous=false
 const poses=set.palettes,dyers=[]
 if(id==='seasonLodge'){
  content.traverse(o=>{
   if(!o.isMesh)return
   const crown=o.name.includes('canopy'),hill=/hills|meadow|boulders/.test(o.name)
   if(!crown&&!hill)return
   const loc=o.geometry.attributes.position
   const a=o.geometry.attributes.color,summer=Array.from({length:a.count},(_,j)=>[a.getX(j),a.getY(j),a.getZ(j)])
   dyers.push(phase=>{
    for(const [j,[r,g,b]]of summer.entries()){
     let col=[r,g,b]
     if(phase===0&&crown)col=[r*.97,g*.858,b*.921]
     if(phase===2&&crown)col=[g*1.56,.074+r*.66,b*.259]
     if(phase===2&&hill)col=[r*1.095,g*.943,b*.957]
     if(phase===3&&hill&&g>r*1.09)col=[r*.58+g*.32,g*.609,.026+b*.921]
     if(phase>=2&&hill){
       const h=loc.getY(j),x=loc.getX(j),l=loc.getZ(j)
       const top=.130*Math.sin(x*13)+.114*Math.sin(l*9.58)
       const frost=smooth((h+top-(phase===2?2.705:2.25))/.348)
       const flat=phase===3&&h>.397&&h<.959?.357*smooth((h+top-.547)*3.798):0
       const f=Math.max(frost,flat)
       col=col.map((b,k)=>b*(1-f)+[.808,.889,1][k]*f)
     }
     a.setXYZ(j,...col.map(f=>Math.min(1,f)))
    }
    a.needsUpdate=true
   })
  })
 }
 function setStep(at){
  const jump=calm||k<0||area.dataset.still==='true'
  k=at
  if(poses){
   owner.dataset.poetry=poses[k]
   owner.closest('main').dataset.story=poses[k]
   for(const dye of dyers)dye(k)
  }
  for(const move of moves)move.set(at,jump)
  continuous=moves.some(g=>g.moves())
  if(moves.length)transition=jump?1:0
 }
 function tick(dt){
  if(calm||(!continuous&&transition>=1))return
  const paused=area.dataset.still==='true'
  if(!paused)clock+=dt
  transition=paused?1:Math.min(1,transition+dt/(set.seconds||.92))
  for(const move of moves)move.run(transition,paused?0:clock)
 }
 function liftPiece(mesh){
  const hit=/cue1type\d+/.exec(mesh)
  if(!hit)return false
  lifted=hit[0]
  if(k===1)setStep(1)
  return true
 }
 return {set:setStep,tick,liftPiece,animated:!!moves.length,running:()=>!calm&&(transition<1||continuous&&area.dataset.still!=='true')}
}

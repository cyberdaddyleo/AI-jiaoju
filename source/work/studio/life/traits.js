import {casework,sea,blue,ink,orange,fmt} from './cabinet.js'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'

// Keep the two parental gametes and their outcome in one line of sight.
// A projected board is painted in the same coordinates as its live hit plane.
export async function crosses(c){
 const {T,root,m,id}=c
 const n=id==='pea'?2:4,small=n===4
 const W=1500,H=1050,x0=171,y0=152,dx=(W-209)/n,dy=(H-193)/n
 const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H
 const ctx=canvas.getContext('2d')
 const texture=new T.CanvasTexture(canvas);texture.anisotropy=5;texture.colorSpace=T.SRGBColorSpace
 const add=(geo,mat,g=root)=>{const o=new T.Mesh(geo,mat);g.add(o);return o}
 const solid=(color,roughness=.46)=>new T.MeshStandardMaterial({color,roughness})
 const back=add(new RoundedBoxGeometry(6.124,4.324,.169,4,.083),solid(0x497694))
 back.position.z=-.13
 const inset=add(new RoundedBoxGeometry(6.047,4.247,.099,4,.047),solid(0xd1e2ec))
 inset.position.z=-.056
 const sheet=add(new T.PlaneGeometry(6,4.2),new T.MeshBasicMaterial({map:texture,toneMapped:false,transparent:true}))
 const rect=(x,y,w,h,r,color)=>{
  ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fillStyle=color;ctx.fill()
 }
 const text=(s,x,y,size,color,b=650)=>{
  ctx.font=b+' '+size+'px system-ui, "PingFang SC","Microsoft YaHei", sans-serif'
  ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=color;ctx.fillText(s,x,y)
 }
 const parents=m.params.slice(0,2).map(d=>new Map(d.options))
 const gametes=x=>n===2?x.split(''):[x[0]+x[2],x[0]+x[3],x[1]+x[2],x[1]+x[3]]
 const row=i=>Math.floor(i/n),col=i=>i%n
 const pick=i=>c.apply({focus:i})
 c.on(sheet,(_p,_q,hit)=>{
  const u=hit?.uv
  if(!u)return false
  const i=Math.floor((u.x*W-x0)/dx),j=Math.floor(((1-u.y)*H-y0)/dy)
  if(i>=0&&i<n&&j>=0&&j<n)return pick(n*j+i)
  if(i>=0&&i<n&&j<0)return c.next('a')
  if(j>=0&&j<n&&i<0)return c.next('b')
  return false
 })
 const tools=await casework(c,'histology fieldMeter peaTray'),{piece,pin,group,imageSurface}=tools
 const bean=(hub,fold=false)=>{
    const o=piece(fold?'foldedPea':'roundPea',0,0,0,1,0,hub)
    o.material.roughness=.347;o.material.userData.kind='wax'
    return o
 }
 const seeds=Array.from({length:n*n},(_,i)=>{
  const hub=group()
  const orb=bean(hub)
  const folded=small?bean(hub,true):null
  c.on(hub,()=>pick(i))
  return {hub,orb,folded}
 })
 for(const i of [-1,1])piece('boardClip',i*2.312,-2.143,.026,.925)
 const board=new T.Group()
 board.add(...root.children.slice());root.add(board)
 const pod=small?null:piece('pod',-3.241,.257,-.046,1.226,-.163)
 if(pod){
   pod.material.side=T.DoubleSide
   c.on(pod,()=>c.next('b'))
 }
 let specimen,stand,dock,display,explain,turn=0
 if(small){
   board.position.x=1.163
   const sample=group(-3.133,.112,.008);sample.rotation.x=.214
   specimen=[bean(sample),bean(sample,true)]
   for(const o of specimen)o.scale.setScalar(.817)
   stand=piece('sampleStand',0,-.313,0,1,0,sample)
   dock=piece('genotypeDock',-3.133,-1.647,.135,1,0,root)
   display=imageSurface(1.682,.436,-3.133,-1.647,.216,root,560)
   explain=pin('黄色圆粒',[-3.133,1.486,.01],root,sea)
   const roll=()=>{turn+=.788;specimen.forEach(o=>o.rotation.y=turn);c.refresh()}
   c.on(specimen,roll)
   c.on([dock,display.face,stand,explain],()=>nextChoice())
 }
 const ratio=small?imageSurface(5.977,.741,0,-2.616,.057,board,1336):imageSurface(2.013,.791,-3.197,-1.775,.19,root,721)
 const desc=small?['黄色圆粒','黄色皱粒','绿色圆粒','绿色皱粒']:['绿色','黄色']
 const peaSet=[]
 if(!small){
    board.position.x=1.143
    for(let j=0;j<4;j++){
      const q=bean(root)
      q.position.set(-2.796+.035*Math.cos(1.517*j),1.065-j*.568,.389)
      q.scale.setScalar(.277)
      c.on(q,()=>pick(j));peaSet.push(q)
    }
 }
 const nextChoice=()=>pick((now.focus+1)%(n*n))
 c.on(ratio.face,nextChoice)
 let now,last=''
 function update(p,_t,show){
  now=p
  const key=[p.a,p.b,p.focus,show].join(',')
  if(last===key)return
  last=key
  ctx.clearRect(0,0,W,H)
  rect(0,0,W,H,17,'#eef6fc')
  const a=gametes(parents[0].get(p.a)),b=gametes(parents[1].get(p.b))
  text('×',x0/2+6,y0/2+8,76,'#607f9d')
  const axis=(g,x,y,w,h,active)=>{
   rect(x+6,y+6,w-12,h-12,22,active?'#13775f':'#daebe9')
   text(g,x+w/2,y+h/2+3,61,active?'#fff':'#145446')
  }
  for(let j=0;j<n;j++){
   axis(a[j],x0+j*dx,21,dx,y0-21,col(p.focus)===j)
   axis(b[j],21,y0+j*dy,x0-21,dy,row(p.focus)===j)
  }
  const counts=desc.map(()=>0)
  seeds.forEach(({hub,orb,folded},i)=>{
   const first=a[col(i)],second=b[row(i)]
   const genotype=Array.from(first,(s,k)=>[s,second[k]].sort().join('')).join('')
   const kind=small?(genotype.includes('A')?0:2)+(genotype.includes('B')?0:1):genotype==='aa'?0:1
   const x=x0+col(i)*dx,y=y0+row(i)*dy,selected=p.focus===i
   rect(x+5,y+5,dx-10,dy-10,24,selected?'#139b80':'#dce8f3')
   rect(x+11,y+11,dx-22,dy-22,20,selected?'#e8faf4':'#ffffff')
   const u=x+dx*(show?(small?.231:.298):.5),v=y+dy*.5
   const r=(small?46:118)*(selected?1.067:.979)
   ctx.save()
   ctx.translate(u+.124*r,v+.16*r);ctx.scale(1,.83)
   const shadow=ctx.createRadialGradient(0,0,r*.1,0,0,1.286*r)
   shadow.addColorStop(0,'#0b224877');shadow.addColorStop(.71,'#102c4029');shadow.addColorStop(1,'#102c4000')
   ctx.fillStyle=shadow;ctx.fillRect(-1.5*r,-1.5*r,3*r,3*r);ctx.restore()
   if(show)text(genotype,x+dx*(small?.636:.719),v+3,small?54:108,selected?'#06775d':'#1a3655')
   hub.position.set((u-W/2)/250,(H/2-v)/250,r/250)
   hub.rotation.z=-.595+.173*Math.sin(i*2.53)
   hub.scale.setScalar(r/250)
   counts[kind]++
   if(!small){
     peaSet[i].scale.setScalar(selected?.296:.236)
     peaSet[i].material.emissive.set(selected?0x654517:0)
     peaSet[i].material.color.setHex(kind?0xffb51c:0x56ac2e)
   }
   const warm=small?kind<2:kind===1
   const color=warm?0xffc427:0x73c22f
   orb.material.color.setHex(color)
   if(small){
     orb.visible=kind%2===0
     folded.visible=!orb.visible;folded.material.color.setHex(color)
     if(selected){
       specimen.forEach((o,j)=>{
         o.visible=j===kind%2
         o.material.color.setHex(color)
         o.rotation.z=-.491;o.rotation.y=turn
       })
       tools.change(explain,desc[kind])
       display.paint(({text})=>text(show?genotype:'第 '+(i+1)+' 格',0,0,.29,ink,'center',650))
     }
   }
  })
  ratio.paint(({text,rect})=>{
     rect(0,0,small?5.969:2.012,small?.725:.787,.108,'#1b4054')
     counts.forEach((value,i)=>{
       const x=(i-(small?1.5:.5))*(small?1.451:.933)
       text(desc[i],x,.151,small?.179:.191,(small?['#ffeb97','#ffd063','#a3ef7b','#baf1c5']:['#a3ef7b','#ffd063'])[i])
       text(small?(value+' / 16'):(value+' / 4'),x,-.154,.223,'#fff')
     })
  })
  texture.needsUpdate=true
 }
 return {view:[.015,.044,1],fit:1.012,hint:small?'A 表示黄色，B 表示圆粒。点格子换样本，点种子转动，点表头换亲本':'点豆荚里的种子核对四种等可能组合，点表头换亲本',
  actions:[{name:'下一组合',run:()=>pick((now.focus+1)%(n*n))}],update}
}


export async function cellSize(c){
 const {PI}=Math,{T,root}=c,b=await casework(c,'v4_cytology')
 const {pin,change,ball,box,mesh,add,rod,segment,group,imageSurface}=b
 const whole=group()
 const single=b.piece('p5_resin',0,0,0,1,0,whole)
 single.geometry=single.geometry.clone().translate(-3.616,0,0)
 single.material.color.set(0x35caa2);single.material.roughness=.26
 const stage=b.piece('p4_enamel')
 stage.geometry=stage.geometry.clone().translate(0,1.849,0)
 const geo=new RoundedBoxGeometry(1,1,1,4,.044)
 const tint=new T.MeshStandardMaterial({color:0xffffff,roughness:.302,metalness:.04})
 const cubes=add(new T.InstancedMesh(geo,tint,64),whole)
 const bracket=b.piece('p9_enamel',0,0,0,1,0,whole)
 bracket.geometry=bracket.geometry.clone().translate(.861,3.312,0)
 bracket.rotation.y=Math.PI
 const section=b.piece('p6_pearl')
 section.geometry=section.geometry.clone().translate(3.604,0,0)
 root.remove(section)
 const faces=add(new T.InstancedMesh(section.geometry,section.material,288),whole)
 const q=group(),ruler=rod([0,0,0],[1,0,0],.014,0x194567,q)
 const ends=[-1,1].map(k=>rod([0,0,0],[0,1,0],.012,0x194567,q))
 const tag=pin('',[0,.287,0],q,blue)
 const status=pin('',[0,-1.884,.071],root,sea)
 const dims=pin('原边长',[0,1.762,-.527],root,ink)
 const handle=pin('',[-1.917,.348,-.377],root,orange)
 const frame=group()
 const rulers=[0,1,2].map(k=>{
   const axis=group(0,0,0,frame)
   if(k===1)axis.rotation.z=PI/2
   if(k===2)axis.rotation.y=PI/2
   const bar=rod([0,0,0],[1,0,0],.008,0x245980,axis)
   const ticks=Array.from({length:25},(_,i)=>rod([0,0,0],[0,1,0],.008,0x245980,axis))
   return {axis,bar,ticks}
 })
 const normals=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]].map(x=>new T.Vector3(...x))
 const forward=new T.Vector3(0,0,1)
 const dummy=new T.Object3D(),color=new T.Color()
 let spread=true,now,labels=true,goal=1,amount=1
 const gap=()=>{
   const {n,a}=now,L=2.251+a*.021,l=L/n
   const pitch=l*(1+.313*amount),last=pitch*(n-1)/2,edge=last+l*.5
   cubes.count=n===1?0:n*n*n;faces.count=0
   single.visible=n===1;single.scale.setScalar(l)
   bracket.visible=n===1; bracket.position.set(edge,edge,edge);bracket.scale.setScalar(edge*1.723)
   stage.scale.setScalar(edge*1.013);stage.position.y=-edge-.105
   for(let i=0;i<cubes.count;i++){
     const j=[i%n,Math.floor(i/n)%n,Math.floor(i/n/n)]
     const x=j.map(f=>f*pitch-last)
     dummy.position.set(...x)
     dummy.rotation.set(0,0,0);dummy.scale.setScalar(l*.991)
     dummy.updateMatrix();cubes.setMatrixAt(i,dummy.matrix)
     cubes.setColorAt(i,color.setHSL(.454+(i%5)*.006,.687,.341+(i%3)*.028))
     if(n===1||amount<.024)continue
     normals.forEach((dir,k)=>{
       if(j[k>>1]===(k%2?0:n-1))return
       dummy.position.set(...x).addScaledVector(dir,l*.498)
       dummy.scale.setScalar(l);dummy.quaternion.setFromUnitVectors(forward,dir)
       dummy.updateMatrix();faces.setMatrixAt(faces.count++,dummy.matrix)
     })
   }
   for(const o of [faces,cubes]){
      o.instanceMatrix.needsUpdate=true;o.boundingBox=o.boundingSphere=null
      o.visible=o.count>0
   }
   if(cubes.instanceColor)cubes.instanceColor.needsUpdate=true
   q.position.set(last,edge+.157,edge)
   segment(ruler,[-l/2,0,0],[l/2,0,0])
   ends.forEach((o,i)=>segment(o,[(i-.5)*l,-.061,0],[(i-.5)*l,.069,0]))
   change(tag,fmt(a/n)+' μm',labels)
   q.visible=labels&&n>1
   const low=-edge-.086
   frame.position.set(low,-edge+.061,edge+.007)
   rulers.forEach(({bar,ticks},k)=>{
      segment(bar,[0,0,0],[edge-low+.073,0,0])
      ticks.forEach((o,i)=>{
        o.visible=i<=a
        const x=.086+2*edge*i/a,d=i%3?.045:.114
        segment(o,[x,0,0],[x,k===1?d:-d,0])
      })
   })
   frame.visible=labels&&n===1
   change(dims,(n===1?'边长  ':'原边长  ')+a+' μm',labels,[-edge+.175,edge+.29,-edge*.526])
   change(status,n**3+' 块  ·  总体积 '+a**3+' μm³',true,[1.194,-edge-.468,edge*.926])
   change(handle,'总表面积 ×'+n,n>1,[-edge-.847,.075,edge+.147])
 }
 const toggle=()=>{if(now.n===1){amount=0;goal=1;c.apply({n:2});return}goal=1-goal;if(matchMedia('(prefers-reduced-motion: reduce)').matches){amount=goal;gap()}c.refresh()}
 c.on([whole,tag,status],()=>c.next('n',1))
 c.on([dims,frame,stage],()=>c.next('a',3))
 c.on(handle,toggle)
 return {view:[.746,.554,1],fit:1.082,center:[0,0,0],extent:[[-1.951,2.033,1.987],[1.951,-1.906,-1.976],[1.951,2.178,1.917],[-1.917,-2.322,1.881]],
   hint:'点立方体等分，点原边长换尺寸，橙色是分离后新增的表面',
   actions:[{name:'分开 / 合拢',run:toggle},{name:'分为 64 块',run:()=>{goal=1;c.apply({n:4})}}],
   update(p,t,s){now=p;labels=s;gap()},
   running:()=>goal!==amount,tick(_,dt){
    if(goal===amount)return
    amount=goal?Math.min(1,amount+dt*3.361):Math.max(0,amount-dt*3.361);gap()
   }}
}

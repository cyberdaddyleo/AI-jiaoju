
const sans='-apple-system, "PingFang SC", "Microsoft YaHei", Arial, sans-serif';
const serif='"Songti SC", STSong, "Noto Serif CJK SC", serif';
function sheet(T,X,Y,w,h,mode='plane'){
 const canvas=document.createElement('canvas');canvas.width=X;canvas.height=Y;
 const c=canvas.getContext('2d'),map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;map.anisotropy=6;
 const sprite=mode==='sprite';
 const opt={map,transparent:true,toneMapped:false,...(sprite?{depthWrite:false}:{side:T.FrontSide})};
 const mesh=sprite?new T.Sprite(new T.SpriteMaterial(opt)):new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial(opt));
 if(sprite)mesh.scale.set(w,h,1);
 function write(s,x,y,size=50,color='#193b55',weight=600,align='left',font=sans,max=undefined){
  c.textBaseline='middle';c.textAlign=align;c.fillStyle=color;c.font=weight+' '+size+'px '+font;
  c.fillText(String(s),x,y,max||X)
 }
 function box(x,y,w,h,r,color){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
 function flow(s,x,y,maxW,maxH,initial,color='#213a4c',font=sans,center=false,weight=500){
  let lines=[],size=initial;
  for(;size>16;size-=2){
   c.font=weight+' '+size+'px '+font;lines=[];let line='';
   for(const w of s.match(/[A-Za-z]+(?:['’\-][A-Za-z]+)*|[0-9]+|./gu)||[]){
    if(line&&!/^[。！、，；：？》”）,.;!?]/.test(w)&&c.measureText(line+w).width>maxW){lines.push(line);line=w.trimStart()}
    else line+=w
   }
   if(line)lines.push(line);
   if(lines.length*size*1.41<=maxH)break;
  }
  for(const [i,l] of lines.entries())write(l,center?x+maxW/2:x,y+(i-(lines.length-1)/2)*size*1.41,size,color,weight,center?'center':'left',font,maxW)
 }
 const paint=fn=>{c.clearRect(0,0,X,Y);fn({c,box,write,flow});map.needsUpdate=true}
 return {mesh,paint}
}
function listenFocus(group,key,focus,a,b){
 group.traverse(x=>{if(x.isMesh&&(x.name.includes('_'+key)||x.parent?.name?.includes('_'+key)))focus(x,a,b)})
}
const pack=['riverSnow','tower','mountain','night','bird','library','direction','teaOrder','invite'];
const scenes={
 riverSnow:{peaks:['千山鸟飞绝','山多而鸟影全无，用数量之多反衬环境之静。'],forest:['万径人踪灭','山路被积雪覆盖，人的踪迹也消失了。'],boat:['孤舟蓑笠翁','把视线由千山万径移到一叶小舟，留意“孤”字。'],water:['独钓寒江雪','“独”与“孤”相应，寂静中留下垂钓这一处动作。']},
 tower:{moon:['白日依山尽','低垂的夕阳贴近山脊，落日有了依靠山峦的姿态。'],pagoda:['更上一层楼','上楼是动作，从站得高写到看得远。'],water:['黄河入海流','眼前的河水不断流向远处，视线也向远处展开。']},
 mountain:{forest:['霜叶红于二月花','“红于”写出了比较，突出霜叶的鲜艳。'],peaks:['远上寒山石径斜','从倾斜向上的山径想象深秋山路的走向。']},
 night:{moon:['月落乌啼霜满天','用视觉中的月落和听觉中的乌啼写深夜的感受。'],boat:['夜半钟声到客船','顺着钟声想象远处寺院与眼前客船的距离。'],forest:['江枫渔火对愁眠','枫树和渔火是旅人失眠时眼前的景物。']},
 bird:{birds:['时鸣春涧中','山鸟偶尔鸣叫，反倒使人注意到山中的宁静。'],moon:['月出惊山鸟','由月光的变化过渡到鸟鸣，写出静夜中的细微变化。']},
 library:{books:['borrow / keep','borrow 表示借入的动作，keep 可以表示保留多长时间。'],shelves:['library','试着用 Could I …? 礼貌地询问能否借阅。']},
 direction:{sign:['Giving directions','先找一个地标，再用 turn left 或 turn right 指路。']},
 teaOrder:{drinks:['Ordering drinks','点单时可以用 I’d like …，再说明杯型或其他要求。']},
 invite:{sign:['Making plans','邀请对方后，再商量双方都方便的时间。']}
};
function activeLine(m,p){
 const rows=m.artRows||m.source?.lines||[],i=Math.min(p.line||0,rows.length-1),[original='',tip='',note='']=rows[i]||[];
 const talk=m.kind==='dialogue';
 const hide=!!(p.variant&&(!talk||i%2===p.variant-1)&&!(p.open&(1<<i)));
 const text=hide?(talk?'Your turn…':p.variant===2?'试着说出这一句':original.replace(/\|([^|]+)\|/g,(_,s)=>/[A-Za-z]/.test(s)?'______':'〇'.repeat(s.length))):original.replace(/\|/g,'');
 return {text,tip,note,i,hide,rows,original}
}
function stepActions(m,params,current){
 const step=d=>{let q=current(),n=m.artRows?.length||m.source?.lines.length||1;params({line:(q.line+n+d)%n})}
 return [{name:'上一句',run:()=>step(-1)},{name:'下一句',run:()=>step(1)},{name:'遮挡 / 揭晓',run:()=>{
  let q=current(),line=q.line,variant=q.variant||1;
  if(m.kind==='dialogue')variant=1+line%2;
  params({variant,open:q.variant===variant?q.open^(1<<line):0})
 }}]
}

function daylight(group,amount=.72){
 const colors=new Set()
 group.traverse(o=>{if(o.isMesh){for(const m of [o.material].flat()){if(m&&!colors.has(m)){m.color.multiplyScalar(amount);m.roughness=.78;colors.add(m)}}}})
}
function cast(T,root){
 let map;
 return (w,d,h,x=0,z=0,opacity=.26,color='#143d58')=>{
  if(!map){
   const c=document.createElement('canvas');c.width=c.height=128
   const g=c.getContext('2d'),grad=g.createRadialGradient(64,64,0,64,64,64)
   grad.addColorStop(0,'rgba(255,255,255,1)');grad.addColorStop(.48,'rgba(255,255,255,.73)');grad.addColorStop(.86,'rgba(255,255,255,.11)');grad.addColorStop(1,'rgba(255,255,255,0)')
   g.fillStyle=grad;g.fillRect(0,0,128,128)
   map=new T.CanvasTexture(c)
  }
  const o=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false,color,opacity}))
  o.rotation.x=-Math.PI/2;o.position.set(x,h,z);o.userData.noFit=true;root.add(o)
 }
}
function floatingShadows(obj,root,T,talk,id){
 const shade=cast(T,root)
 if(talk){
  shade(9.12,6.961,-.457,.229,-.112,.245)
  if(id==='library'){
   shade(1.499,.756,.084,1.088,1.48,.52)
   shade(5.433,1.833,.054,-.3,.486,.37)
   shade(1.342,.913,.041,2.75,-.094,.404)
   shade(1.5,.781,1.116,.068,.478,.445)
   shade(1.281,.682,1.116,-1.945,.482,.381)
  }else if(id==='teaOrder'){
   shade(1.373,.879,.041,.661,1.243,.492)
   shade(6.204,1.983,.046,0,.124,.32)
   shade(1.312,.765,1.126,2.35,0,.44)
   shade(.648,.55,1.126,.055,.215,.51)
  }else {
   for(let j of [-1,1])shade(1.271,.728,id==='direction'?.056:.108,.624*j,.41,.456)
   shade(5.79,1.739,.064,0,-1.18,.247)
  }
 }else{
  shade(9.43,8.742,-.524,.207,-.158,.344)
  shade(6.637,4.281,.006,0,-1.555,.318)
  shade(2.25,4.282,.009,1.948,-.05,.271)
  shade(2.281,4.116,.009,-2.07,.02,.278)
  if(['riverSnow','night','tower'].includes(id))shade(2.824,.817,.024,-.305,1.24,.348)
 }
}

async function theatre({T,id,m,p,load,root,params,focus,explain}){
 const obj=await load(id+'.glb');root.add(obj)
 const talk=m.kind==='dialogue';
 daylight(obj,id==='riverSnow'?.662:.688);floatingShadows(obj,root,T,talk,id)
 let q=p;
 if(talk){
  const hostStarts=id==='teaOrder'
  obj.traverse(item=>{
   if(!item.isMesh)return;
   const name=item.name+' '+item.parent?.name
   if(!/_host|_guest/.test(name))return
   let start=name.includes('_host')===hostStarts?0:1
   item.userData.pick=()=>{
    const index=q.line%2===start?(q.line+2)%m.artRows.length:Math.floor(q.line/2)*2+start
    params({line:index})
   }
  })
 }
 const card=sheet(T,1380,228,talk?5.86:4.91,talk?.966:.81,'sprite')
 card.mesh.position.set(talk?(id==='library'||id==='teaOrder'?-.748:.84):.59,talk?-.13:.031,talk?2.8:3.47);
 card.mesh.material.depthTest=false;card.mesh.renderOrder=20;
 const captions={library:[.05,3.503,-1.151,2.19,.482,'LIBRARY','#304e60'],teaOrder:[1.217,2.014,-1.51,2.345,.522,'LEMON TEA','#0b4b44'],direction:[1.847,2.632,-.457,1.948,.399,'MUSEUM','#ebac48']};
 if(captions[id]){
  let [x,y,z,w,h,title,color]=captions[id]
  let banner=sheet(T,780,173,w,h);
  banner.paint(({box,write})=>{box(0,0,780,173,33,color);box(15,13,750,147,26,'#ffe7a8');box(20,18,740,137,23,color);write(title,390,85,92,id==='direction'?'#183957':'#fff1c8',750,'center',sans,695)});
  banner.mesh.position.set(x,y,z);root.add(banner.mesh)
 }
 root.add(card.mesh);
 for(let [part,[title,info]] of Object.entries(scenes[id]))listenFocus(obj,part,focus,title,info)
 const actions=stepActions(m,params,()=>q)
 const readOrNext=()=>{
  if(activeLine(m,q).hide)params({open:q.open|(1<<q.line)})
  else actions[1].run()
 }
 card.mesh.userData.pick=readOrNext
 const parts={riverSnow:{peaks:0,forest:1,boat:2,water:3,snow:3},tower:{moon:0,peaks:0,water:1,pagoda:3},mountain:{bridge:0,peaks:1,forest:3,moon:2},night:{moon:0,forest:1,pagoda:2,boat:3},bird:{forest:0,peaks:1,moon:2,birds:3}}
 if(!talk){
  obj.traverse(item=>{
   if(!item.isMesh)return
   const name=item.name+' '+item.parent?.name
   const part=Object.keys(parts[id]).find(k=>name.includes('_'+k))
   if(part){
    const line=parts[id][part]
    item.userData.pick=()=>{
     const next={...q,line}
     if(q.line===line&&activeLine(m,q).hide)next.open=q.open|(1<<line)
     const data=activeLine(m,next)
     params({line,open:next.open})
     if(data.hide)explain?.('第 '+(line+1)+' 句','试着说出这一句，再点一次揭晓。')
     else explain?.(data.text,data.note)
    }
   }else item.userData.pick=readOrNext
  })
 }
 let last=''
 return {view:talk?[id==='teaOrder'||id==='library'?-.29:.36,.446,1]:[.19,.371,1],hint:talk?'点按人物切换角色，逐句对话':'点按景物，逐句品读',actions,
 update(next,t,show){
  q=next;const {text,i,rows}=activeLine(m,q),key=text+i;if(last===key)return;last=key;
  card.paint(({box,write,flow})=>{
   box(5,7,1370,209,60,'#233d562d');box(5,0,1370,208,60,'#fffdf6');
   const accent=talk?(i%2?'#ab481b':'#137569'):'#be442e';
   box(37,23,166,162,43,accent)
   write(talk?(i%2?'B':'A'):String(i+1).padStart(2,'0'),120,102,78,'#ffffff',700,'center',sans)
   flow(text,230,101,1114,191,talk?65:91,'#172e41',talk?sans:serif,true,700)
  })
 }}
}
async function openBook({T,id,m,p,load,root,params,focus,subject,base}){
 const obj=await load('reader.glb');root.add(obj)
 daylight(obj,.722)
 const shade=cast(T,root);shade(9.576,2.765,.005,0,0,.295)
 const en=subject==='en',font=en?sans:serif,ink='#182f44',muted='#725844',red='#ad3c25',teal='#0c716f',tile=m.kind==='tiles',task=tile||m.kind==='choice';
 const [l,r]=[-1,1].map(i=>{
  const sheet1=sheet(T,850,1080,3.319,4.229);
  sheet1.mesh.position.set(i*1.682,2.823,.563)
  sheet1.mesh.rotation.y=-i*.117
  root.add(sheet1.mesh)
  return sheet1
 });
 let q=p,last='',regions=[];
 const current=()=>q;
 const advance=()=>{if(task)params({variant:(q.variant+1)%m.presets.length,entry:0,checked:0});else if(activeLine(m,q).hide)params({open:q.open|(1<<q.line)});else params({line:(q.line+1)%m.artRows.length})}
 const undo=()=>params({entry:tile?Math.floor(q.entry/10):0,checked:0})
 const actions=task?[{name:'下一题',run:advance},{name:'撤销',run:undo},{name:'核对',run:()=>{if(q.entry)params({checked:1})}}]:stepActions(m,params,current)
 const order=q=>q.entry?String(q.entry).split('').map(v=>Number(v)-1):[]
 if(task){
  r.mesh.userData.pick=uv=>{
   if(!uv)return false;const y=(1-uv.y)*1080;
   if(y>932){if(q.checked&&q.entry)return advance();if(q.entry)params({checked:1});return !!q.entry}
   const item=regions.find(([top,bot])=>top<=y&&bot>=y)
   if(!item||uv.x<.054||uv.x>.94)return false;const j=item[2]
   if(tile){
    let seq=order(q);if(seq.includes(j))seq=seq.filter(v=>v!==j);else seq.push(j)
    params({entry:Number(seq.map(v=>v+1).join('')),checked:0})
   }else params({entry:j+1,checked:0})
  }
 }else r.mesh.userData.pick=advance
 l.mesh.userData.pick=uv=>{
  if(!task&&uv&&uv.y<.164)return actions[0].run()
  if(task&&tile&&uv&&uv.y<.382&&q.entry)return undo()
  advance()
 }
 obj.traverse(o=>{if(o.isMesh&&[o.name,o.parent?.name].some(t=>t?.includes('_bookmark')))o.userData.pick=advance})
 return {actions,hint:task?'点选右页词条，再核对答案':'点按书页，逐句阅读',view:[.028,.064,1],
 update(next,t,show){
  q=next;const key=JSON.stringify(q)+show;if(last===key)return;last=key;
  const page=task?m.artTasks?.[q.variant]:null
  const {text,tip,note,i,rows,hide}=activeLine(m,q)
  const which=task?q.variant:i
  const num=String(which+1).padStart(2,'0')+' / '+String(task?m.presets.length:rows.length).padStart(2,'0');
  const opts=page?.options||[],seq=order(q)
  const solved=tile?seq.length===opts.length&&seq.every((v,j)=>v===j):q.entry===page?.correct+1
  const status=!q.checked?(task?(q.entry?'点此核对  ✓':'先选，再核对'):hide?'点此揭晓':'下一句  →'):solved?'回答正确 · 下一题  →':'再想一想 · 下一题  →'
  l.paint(({write,box,flow})=>{
   write(base?.material?.title||m.name,72,124,48,red,700,'left',sans,710)
   box(72,185,706,4,2,'#decaa5')
   write(page?.label||('第 '+(i+1)+' 句'),72,253,43,muted)
   const str=page?.prompt||text
   flow(str,72,task?498:567,706,task?329:492,71,ink,font,false,600)
   if(tile){let answer=seq.map(j=>opts[j]).join(en?' ':'');flow(answer||'依次选择右页的词块',72,806,700,248,46,teal,sans)}
   else if(task&&show&&q.checked)flow(page?.why||'',72,810,700,238,42,teal,sans)
   write(task?num+'   ·   下一题 →':'← 上一句    '+num,72,994,36,muted,600)
  })
  r.paint(({write,box,flow})=>{
   write(task?(tile?'排列顺序':'选择答案'):'选文批注',72,124,48,teal,700)
   box(72,185,706,4,2,'#decaa5')
   if(task){
    regions=[]
    const order=opts.map((_,j)=>j);
    if(tile&&order.length>1)order.push(order.shift())
    const H=713/order.length;
    order.forEach((j,n)=>{
     const selected=tile?seq.includes(j):q.entry===j+1;
     let color=selected?(q.checked?(solved?teal:red):teal):muted;
     const y=217+H*n;
     regions.push([y,y+H-15,j])
     box(63,y,715,H-15,26,selected?(color===red?'#fad7ca':'#c7ebdf'):'#eee4ca');
     write(tile?(selected?String(seq.indexOf(j)+1):'·'):String.fromCharCode(65+j),122,y+H/2-9,54,color,700,'center')
     flow(opts[j],186,y+H/2-9,551,H-29,48,selected?color:ink,sans)
    })
   }else{
    write(hide?'遮挡练习':show?tip:'自主阅读',72,279,51,red,700,'left',font,701)
    flow(hide?'先试着回忆原句，再揭晓答案。':show?note:m.question,72,608,706,476,53,ink,serif)
   }
   write(status,765,994,39,q.checked&&!solved?red:teal,700,'right')
  })
 }}
}
export async function create(ctx){
 const {m,id,subject}=ctx;
 if(!m||m.reason||m.unit||id==='customAI')return null
 if(subject==='math')return mathScene(ctx)
 if(!['zh','en'].includes(subject))return null;
 if(pack.includes(id))return theatre(ctx)
 if(m.artRows||m.artTasks)return openBook(ctx)
 return null
}


const maths=['quadratic','linear','inverse','exponential','sinusoid','tangent','pythagoras','triangle','similarity','inscribed','unitCircle','ellipse','numberLine','equation','squareIdentity','linearSystem','inequality','sequence','complexRotation','statistics','frequency','twoDice','binomial','vectorParallelogram','vennExplorer','vertexRoot','absSym','sectorChord','derivativeSlope','geoSum','sampleAtLeast']
async function mathScene({T,m,id,load,root,params,focus,explain,p}){
 if(!maths.includes(id))return null
 const station=await load('gridstand.glb');root.add(station);
 const shade=cast(T,root);for(let j of [-1,1])shade(2.44,2.12,-.007,j*2.99,-.036,.269)
 const plate=sheet(T,1664,1168,8.32,5.84);
 plate.mesh.position.set(0,3.51,.012);plate.mesh.material.transparent=false;plate.mesh.material.side=T.FrontSide
 root.add(plate.mesh);
 const display=new T.Group();root.add(display);
 let q=p,time=0,show=true,expanded=false,grid=true,alt=0,signature='',tap=null,readout=null,handles=[]
 // Read points in the board's coordinates. Capture the mapping on press so replacing
 // a mesh on re-render cannot change a gesture's target or reset its reference plane.
 const target=(x,y)=>{
  if(y<.772||y>5.6||Math.abs(x)>4)return null
  let winner=null,best=Infinity
  for(const handle of handles){
   const d=handle.score(x,y)
   if(d<best&&d<=1){best=d;winner=handle}
  }
  return winner||(!tap?null:{move:tap})
 }
 const point=(ray,depth)=>{
  const local=ray.clone().applyMatrix4(root.matrixWorld.clone().invert())
  if(Math.abs(local.direction.z)<1e-6)return null
  return local.at((depth-local.origin.z)/local.direction.z,new T.Vector3())
 }
 const start=(ray,hit)=>{
  const depth=hit?.point?root.worldToLocal(hit.point.clone()).z:plate.mesh.position.z
  const begin=point(ray,depth)
  if(!begin)return null
  const fn=target(begin.x,begin.y)
  if(!fn)return null
  return next=>{
   const pt=point(next,depth);if(!pt)return
   fn.move(pt.x,pt.y,pt.x-begin.x,pt.y-begin.y)
  }
 }
 const click=(uv,hit)=>{
  const local=hit?.point?root.worldToLocal(hit.point.clone()):uv?{x:(uv.x-.5)*8.32,y:3.51+(uv.y-.5)*5.84}:null
  if(!local)return false
  const fn=target(local.x,local.y)
  if(!fn)return false
  return (fn.click||fn.move)(local.x,local.y,0,0)
 }
 for(const item of [plate.mesh,display]){item.userData.pick=click;item.userData.drag=start}
 const B='#2762d6',D='#194479',A='#f07821',F='#13a692',P='#7953b8',R='#dc4b38',G='#42617b',C='#90b8c8',ink='#142f4f'
 const {sin,cos,PI,abs,min,max,hypot}=Math,rad=PI/180,
  fmt=(n,d=2)=>String(+n.toFixed(d)).replace(/^-/, '−'),
  pair=(x,y)=>'('+fmt(x)+', '+fmt(y)+')',term=x=>x<0?' − '+fmt(-x):x>0?' + '+fmt(x):'',mul=x=>x===1?'':x===-1?'−':fmt(x)
 const colors=new Map()
 const clean=()=>{readout=null;for(let o of display.children){o.geometry.dispose();if(o.material?.map){o.material.map.dispose();o.material.dispose()}}display.clear()}
 const vector=(x,y,z)=>new T.Vector3(x,y,z)
 const add=(geometry,c,z,opacity=1)=>{
  let key=c+'/'+opacity;
  if(!colors.has(key))colors.set(key,new T.MeshStandardMaterial({color:c,roughness:.42,metalness:.08,transparent:opacity!==1,opacity,depthWrite:opacity===1}));
  const obj=new T.Mesh(geometry,colors.get(key));obj.position.z=z;display.add(obj);return obj
 }
 const pin=([x,y],c=A,r=.106,z=.24)=>{
  const o=add(new T.SphereGeometry(r,18,10),c,z);o.position.set(x,y,z);return o
 }
 function stroke(pts,c=B,r=.038,z=.18,smooth=false){
  pts=pts.filter((v,i)=>!i||hypot(v[0]-pts[i-1][0],v[1]-pts[i-1][1])>1e-6)
  if(pts.length<2)return
  if(pts.length>=4&&smooth){
   let geo=new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(([x,y])=>vector(x,y,0))),Math.min(480,pts.length*2),r,8,false)
   return add(geo,c,z)
  }
  for(let i=1;i<pts.length;i++){
   const [x,y]=pts[i-1],[u,v]=pts[i],length=hypot(x-u,y-v)
   const obj=add(new T.CylinderGeometry(r,r,length,9),c,z);
   obj.rotation.z=Math.atan2(v-y,u-x)-PI/2;obj.position.set((x+u)/2,(y+v)/2,z)
  }
 }
 function block(x,y,w,h,c,depth=.25,z=.034){
  const o=add(new T.BoxGeometry(w,max(h,.008),depth),c,z+depth/2)
  o.position.x=x;o.position.y=y;return o
 }
 function poly(pts,c,z=.061,depth=.081,opacity=1){
  let shape=new T.Shape(pts.map(([x,y])=>new T.Vector2(x,y)))
  const o=add(new T.ExtrudeGeometry(shape,{depth,bevelEnabled:false}),c,z,opacity)
  return o
 }
 function ring(x,y,r,c=B,z=.18,ry=r,start=0,end=2*PI){
  if(abs(end-start)<1e-6)return
  const pts=Array.from({length:80},(_,i)=>{let t=start+(end-start)*i/79;return [x+r*cos(t),y+ry*sin(t)]})
  return stroke(pts,c,.034,z,true)
 }
 function arrow(from,to,c,z=.17){
  let [x,y]=from,[u,v]=to,len=hypot(u-x,v-y);
  if(len<.02){pin(from,c,.073,z);return}
  const size=min(.21,len*.46),a=Math.atan2(v-y,u-x)
  stroke([from,[u-size*cos(a),v-size*sin(a)]],c,.04,z)
  const obj=add(new T.ConeGeometry(min(.105,size*.55),size,15),c,z)
  obj.rotation.z=a-PI/2;obj.position.set(u-cos(a)*size/2,v-sin(a)*size/2,z)
 }
 function draw(){
  clean();tap=null;handles=[]
  const delta=expanded?.265:.032
  const z1=.105+delta,z2=z1+.071+delta,z3=z2+.093+delta
  plate.paint(({c,write,box,flow})=>{
   const X=x=>832+200*x,Y=y=>1286-200*y;
   c.fillStyle='#f7fbfb';c.fillRect(0,0,1664,1168)
   c.fillStyle='#eaf3fa';c.fillRect(0,0,1664,152)
   box(49,47,18,63,9,B)
   const txt=(s,x,y,size=38,color=ink,align='center',w=700)=>write(s,X(x),Y(y),size,color,w,align,sans)
   function banner(title,note){
    write(title,103,80,58,ink,690,'left',sans,825)
    write(note,1603,80,48,D,600,'right',sans,645)
   }
   const line2=([x,y],[u,v],col,w=3,dash=false)=>{
    c.beginPath();c.strokeStyle=col;c.lineWidth=w;c.setLineDash(dash?[11,10]:[]);c.moveTo(X(x),Y(y));c.lineTo(X(u),Y(v));c.stroke();c.setLineDash([])
   }
   const patch=(points,col)=>{c.beginPath();for(const [i,[x,y]] of points.entries())i?c.lineTo(X(x),Y(y)):c.moveTo(X(x),Y(y));c.closePath();c.fillStyle=col;c.fill()}
   const note=(s,x,y,col=D)=>{
    let xx=Math.max(-3.47,Math.min(3.47,x)),yy=Math.min(5.42,Math.max(.88,y))
    c.font='600 42px '+sans;let w=min(438,c.measureText(s).width+54)
    let u=max(8,min(1654-w,X(xx)-w/2))
    box(u,Y(yy)-36,w,72,21,'#ffffff')
    write(s,u+w/2,Y(yy),42,col,660,'center',sans,w-16)
   }
   function chart(x0,x1,y0,y1,sx,sy,equal=false,xlabel='x',ylabel='y'){
    const dx=7.28/(x1-x0),dy=4.16/(y1-y0)
    let rx=equal?min(dx,dy):dx,ry=equal?min(dx,dy):dy
    const fx=x=>(x-(x0+x1)/2)*rx,fy=y=>3.174+(y-(y0+y1)/2)*ry
    let a=fx(x0),b=fx(x1),l=fy(y0),h=fy(y1)
    let zero=fx(Math.min(x1,max(x0,0))),axis=fy(Math.min(y1,max(y0,0)))
    const xy=(x,y)=>[fx(x),fy(y)]
    if(grid){
     for(let i=Math.ceil(x0/sx);i<=Math.floor(x1/sx);i++)line2([fx(i*sx),l],[fx(i*sx),h],'#d1e0e9',2)
     for(let i=Math.ceil(y0/sy);i<=Math.floor(y1/sy);i++)line2([a,fy(i*sy)],[b,fy(i*sy)],'#d1e0e9',2)
    }
    line2([a-.05,axis],[b+.113,axis],G,4)
    line2([zero,l-.047],[zero,h+.136],G,4)
    patch([[b+.17,axis],[b+.05,axis-.055],[b+.05,axis+.055]],G)
    patch([[zero,h+.178],[zero-.055,h+.056],[zero+.055,h+.056]],G)
    let stride=Math.ceil((x1-x0)/sx/12)
    for(let i=Math.ceil(x0/sx);i<=Math.floor(x1/sx);i+=stride){
     let x=fx(i*sx);if(abs(x-zero)<.1)continue
     line2([x,axis],[x,axis-.07],G,3)
     txt(fmt(i*sx),x,axis-.196,37,G,'center',560)
    }
    stride=Math.ceil((y1-y0)/sy/8)
    for(let i=Math.ceil(y0/sy);i<=Math.floor(y1/sy);i+=stride){
     let y=fy(i*sy);if(abs(y-axis)<.1)continue
     line2([zero,y],[zero-.061,y],G,3)
     txt(fmt(i*sy),zero-.106,y,37,G,'right',560)
    }
    if(x0<=0&&x1>=0&&y0<=0&&y1>=0)txt('0',zero-.142,axis-.169,36,G,'right')
    txt(xlabel,b+.303,axis-.016,49,ink)
    txt(ylabel,zero+.214,h+.138,45,ink)
    function plot(fn,col=B,start=x0,end=x1,z=z1,width=.055){
     let pts=[]
     const flush=()=>{if(pts.length>1)stroke(pts,col,width,z,true);pts=[]}
     for(let j=0;j<=182;j++){
      let x=start+(end-start)*j/182,y=fn(x)
      if(y>=y0-1e-8&&y<=y1+1e-8)pts.push(xy(x,y));else flush()
     }
     flush()
    }
    function dot(x,y,col=A,z=z3,r=.107){
     if(!Number.isFinite(x)||!Number.isFinite(y)||x<x0||x>x1||y<y0||y>y1)return
     if(show){line2(xy(x,y),[fx(x),axis],col,3,true);line2(xy(x,y),[zero,fy(y)],col,3,true)}
     return pin(xy(x,y),col,r,z)
    }
    return {xy,fx,fy,plot,dot,L:[a,b,l,h],fromX:x=>x/rx+(x0+x1)/2,fromY:y=>(y-3.174)/ry+(y0+y1)/2}
   }
   const setCoord=(patch)=>{let values={};for(let [key,value] of Object.entries(patch)){
    let param=m.params.find(p=>p.key===key)
    if(!param||!Number.isFinite(value))continue
    if(param.options)values[key]=param.options.map(x=>x[0]).reduce((a,b)=>abs(value-a)<=abs(value-b)?a:b)
    else values[key]=+min(param.max,max(param.min,param.min+Math.round((value-param.min)/param.step)*param.step)).toFixed(6)
   }if(Object.entries(values).some(([key,value])=>q[key]!==value)){params(values);return true}
    return false
   }
   const grab=([cx,cy],project,r=.234)=>handles.push({
    score:(x,y)=>hypot(x-cx,y-cy)/r,
    move:(x,y,dx,dy)=>setCoord(project(cx+dx,cy+dy,dx,dy)),
    click:()=>false
   })
   const areaHandle=(score,project,click)=>handles.push({score,move:(x,y,dx,dy)=>setCoord(project(x,y,dx,dy)),click:click||(()=>false)})
   const grip=(pos,color,project,depth=z3,size=.107)=>{
    pin(pos,color,size,depth);grab(pos,project)
   }
   const axisGrab=(ax,pos,project)=>grab(ax.xy(...pos),(x,y,dx,dy)=>project(ax.fromX(x),ax.fromY(y),dx,dy))

   function mapped(chart,project){tap=(x,y)=>setCoord(project(chart.fromX(x),chart.fromY(y)))}
   const {a,b,h,k,u,v,d,w,x,y,r,op,n,N}=q
   switch(id){
    case 'quadratic':case 'vertexRoot':case 'derivativeSlope':case 'absSym':{
     const standard=id==='quadratic',der=id==='derivativeSlope',absFn=id==='absSym'
     const coeff=standard?a:der?3:1,H=standard?h:der?0:1,K=der?-k:k
     let bounds=standard?[-6,6,-4,4,1,1]:der?[-3,3,-12,32,1,5]:absFn?[-6,9,0,20,1,5]:[-3,5,-6,22,1,5]
     const drawGraph=chart(...bounds,standard);
     const {fx,fy,xy,plot,dot}=drawGraph
     const fn=X=>absFn?abs(X+2)+abs(X-k):coeff*(X-H)**2+K;
     if(standard)banner('y = '+mul(a)+(h?'(x'+term(-h)+')':'x')+'²'+term(k),'顶点 '+pair(h,k))
     else if(der)banner('f′(x) = 3x²'+term(-k),'f′('+fmt(a)+') = '+fmt(fn(a)))
     else if(absFn)banner('y = |x + 2| + |x'+term(-k)+'|','最小值 '+fmt(k+2))
     else banner('y = (x − 1)²'+term(k),'动点 '+pair(a,fn(a)))
     if(!absFn&&show)line2(xy(H,bounds[2]),xy(H,bounds[3]),'#8d61b5',4,true)
     if(absFn){
      stroke([xy(-6,fn(-6)),xy(-2,k+2),xy(k,k+2),xy(9,fn(9))],B,.048,z1)
      stroke([xy(-2,k+2),xy(k,k+2)],F,.062,z2)
     }else plot(fn)
     if(!absFn&&-K/coeff>=0&&show){
      let a=Math.sqrt(-K/coeff)
      dot(H-a,0,F,z2,.084)
      if(a>0)dot(H+a,0,F,z2,.084)
     }
     if(standard){
      dot(h,k,A).userData.adjust=['h','k']
      axisGrab(drawGraph,[h,k],(x,y)=>({h:x,k:y}))
      pin(xy(h+1,k+a),P,.093,z3).userData.adjust='a'
      axisGrab(drawGraph,[h+1,k+a],(_,y)=>({a:y-k}))
      mapped(drawGraph,(X,Y)=>({h:X,k:Y}))
     }else{
      dot(a,fn(a))
      axisGrab(drawGraph,[a,fn(a)],X=>({a:X}))
      if(absFn&&abs(k-a)>.4){
       pin(xy(k,fn(k)),F,.091,z3).userData.adjust='k'
       axisGrab(drawGraph,[k,fn(k)],X=>({k:X}))
      }
      mapped(drawGraph,X=>({a:X}))
     }
     break
    }
    case 'linear':case 'linearSystem':{
     const both=id==='linearSystem',m1=both?a:k,c1=b,m2=q.c,den=m1-m2
     const axes=chart(-6,6,-4,4,1,1,true)
     axes.plot(X=>m1*X+c1)
     if(both){
      axes.plot(X=>m2*X+d,A,-6,6,z2,.044)
      for(const [x,mx,off,key,col] of [[-1,m1,b,'b',B],[1,m2,d,'d',A]]){
       const y=x*mx+off
       pin(axes.xy(x,y),col,.109,z3).userData.adjust=key
       axisGrab(axes,[x,y],(_,Y)=>({[key]:Y-mx*x}))
       areaHandle((X,Y)=>abs(axes.fromY(Y)-mx*axes.fromX(X)-off)*3.3,
        (X,Y,dx,dy)=>({[key]:off+axes.fromY(dy)-axes.fromY(0)}))
      }
      const X=(d-c1)/den
      if(den)axes.dot(X,X*m1+c1,F)
      banner('y = '+mul(m1)+'x'+term(b)+'      y = '+mul(q.c)+'x'+term(d),den?'交点 '+pair(X,X*m1+c1):b===d?'两直线重合':'两直线平行')
     }else{
      axes.dot(0,c1).userData.adjust='b'
      axisGrab(axes,[0,c1],(_,y)=>({b:y}))
      const stop=abs(2*k+b)<=4?2:-2
      pin(axes.xy(stop,stop*k+b),P,.107,z3).userData.adjust='k'
      axisGrab(axes,[stop,stop*k+b],(_,y)=>({k:(y-b)/stop}))
      if(m1&&show)axes.dot(-c1/m1,0,F)
      banner('y = '+mul(k)+'x'+term(b),'纵截距  '+fmt(b))
     }
     mapped(axes,(_,Y)=>({b:Y}));break
    }
    case 'inverse':{
     const ax=chart(-7,7,-7,7,1,1,true),X=x*q.sign,Y=k/X
     banner('y = '+fmt(k)+' / x','|xy| = '+fmt(abs(k)))
     ax.plot(X=>k/X,B,-7,-.03)
     ax.plot(X=>k/X,B,.03,7)
     if(show)poly([[0,0],[X,0],[X,Y],[0,Y]].map(t=>ax.xy(...t)),'#efa94d',.025,.056,.53)
     ax.dot(X,Y)
     axisGrab(ax,[X,Y],u=>({x:abs(u),sign:u<0?-1:1}))
     mapped(ax,X=>({sign:X<0?-1:1,x:abs(X)}));break
    }
    case 'exponential':{
     const ax=chart(-3,6,-3,6,1,1,true),Y=a**u
     banner('y = '+fmt(a)+'ˣ   与   y = log'+(a===.5?'₀.₅':['','','₂','₃','₄'][a])+' x','互换坐标 '+pair(u,Y))
     ax.plot(X=>a**X,B)
     ax.plot(X=>Math.log(X)/Math.log(a),F,.012,6,z2)
     if(show)line2(ax.xy(-3,-3),ax.xy(6,6),P,4,true)
     ax.dot(u,Y);ax.dot(Y,u,F)
     axisGrab(ax,[u,Y],x=>({u:x}));axisGrab(ax,[Y,u],(_,y)=>({u:y}))
     mapped(ax,X=>({u:X}));break
    }
    case 'sinusoid':{
     const ax=chart(-7,7,-3,3,1,1)
     const frac=['','π/6','π/3','π/2','2π/3','5π/6','π'][abs(q.p)/30]
     banner('y = '+mul(a)+'sin('+mul(w)+'x'+(q.p?(q.p<0?' − ':' + ')+frac:'')+')','周期约 '+fmt(2*PI/w))
     ax.plot(X=>a*sin(w*X+q.p*rad))
     if(show)for(let v of [-a,a])line2(ax.xy(-7,v),ax.xy(7,v),A,4,true)
     const peak=((PI/2-q.p*rad+3*PI)%(2*PI)-PI)/w
     grip(ax.xy(peak,a),A,(_,Y)=>({a:ax.fromY(Y)}))
     mapped(ax,(X,Y)=>({a:abs(Y)}));break
    }
    case 'tangent':{
     const ax=chart(-4,4,-2,10,1,2),v=u+h
     banner('f(x) = x²    ·    切线斜率 '+fmt(2*u),h?'割线斜率 '+fmt(2*u+h):'两点重合')
     ax.plot(X=>X*X)
     if(show||!h)ax.plot(X=>u*u+(X-u)*2*u,F,-4,4,z2,.032)
     if(h)ax.plot(X=>u*u+(X-u)*(2*u+h),A,-4,4,z2,.035)
     ax.dot(u,u*u,B).userData.adjust='u'
     axisGrab(ax,[u,u*u],x=>({u:x}))
     if(h){
      ax.dot(v,v*v,A).userData.adjust='h'
      axisGrab(ax,[v,v*v],x=>({h:x-u}))
     }
     mapped(ax,X=>({h:X-u}));break
    }


    case 'pythagoras':{
     const scale=min(4.333/(2*b+a),4.356/(2*a+b))
     const X=a/2,Y=b/2
     const xy=(x,y)=>[(x-X)*scale,(y-Y)*scale+3.161]
     const O=xy(0,0),C=xy(a,0),H=xy(0,b)
     poly([O,C,H],D,.024,.102)
     poly([O,H,xy(-b,b),xy(-b,0)],F,.03,.132+delta)
     poly([O,C,xy(a,-a),xy(0,-a)],B,.03,.152+delta)
     poly([C,H,xy(b,b+a),xy(a+b,a)],A,.03,.211+2*delta)
     grip(C,B,(_,__,dx)=>({a:a+2*dx/scale}),z3+.08)
     grip(H,F,(_,__,dx,dy)=>({b:b+2*dy/scale}),z3+.08)
     areaHandle((X,Y)=>X>=O[0]&&Y<=O[1]?.92:2,(_,__,dx,dy)=>({a:a+(dx-dy)/scale}))
     areaHandle((X,Y)=>X<O[0]&&Y>O[1]?.92:2,(_,__,dx,dy)=>({b:b+(dy-dx)/scale}))
     tap=(X,Y)=>setCoord({a:abs(X-O[0])/scale,b:abs(Y-O[1])/scale})
     if(show){
      note('a² = '+fmt(a*a),-2.81,3.18,B)
      note('b² = '+fmt(b*b),-2.81,4.12,F)
      note('c² = '+fmt(a*a+b*b),2.81,3.67,'#b04f0f')
     }
     banner('a² + b² = c²',fmt(a)+'² + '+fmt(b)+'² = '+fmt(a*a+b*b))
     break
    }
    case 'triangle':case 'similarity':{
     const sim=id==='similarity',base=sim?w:10,s=sim?.537:.61,apex=sim?-1.03*s:(x-5)*s
     const L=[-base*s/2,1.23],R=[base*s/2,L[1]],T=[apex,L[1]+s*h]
     poly([L,R,T],'#75b9ed',.052,.107,.73)
     stroke([L,R,T,L],B,.042,z1+.046)
     if(show)stroke([[apex,L[1]],T],D,.023,z2)
     if(sim){
      const E=[apex+k*(L[0]-apex),T[1]-s*k*h],F=[apex+k*(R[0]-apex),E[1]]
      poly([E,F,T],'#ffa448',z1+.065,.074)
      stroke([E,F],A,.055,z2+.065)
      txt('D',E[0]-.235,E[1]+.067);txt('E',F[0]+.238,F[1]+.068)
      banner('DE ∥ BC    ·    k = '+fmt(k),'面积比  '+fmt(k*k,4))
      for(let pt of [E,F])grip(pt,A,(_,y)=>({k:(T[1]-y)/(h*s)}))
      grab(T,(_,y)=>({h:(y-L[1])/s}))
      for(const p of [L,R])grab(p,x=>({w:2*abs(x)/s}))
      tap=(X,Y)=>setCoord({k:(T[1]-Y)/(h*s)})
     }else{
      let al=Math.atan(h/x)/rad,be=Math.atan(h/(10-x))/rad
      banner('∠A + ∠B + ∠C = 180°','∠C = '+fmt(180-al-be,1)+'°')
      grab(T,(x,y)=>({x:x/s+5,h:(y-L[1])/s}));tap=(X,Y)=>setCoord({x:X/s+5,h:(Y-L[1])/s})
     }
     for(const [pt,t,shift] of [[L,sim?'B':'A',-.22],[R,sim?'C':'B',-.22],[T,sim?'A':'C',.222]]){txt(t,pt[0],pt[1]+shift,45);pin(pt,A,.091,z3)}
     break
    }
    case 'inscribed':case 'unitCircle':case 'ellipse':case 'sectorChord':{
     const ell=id==='ellipse',unit=id==='unitCircle',ins=id==='inscribed',Y=3.176,R=ell?min(3.287,1.96*a/b):1.938,S=ell?R*b/a:R
     const pt=t=>[R*cos(t*rad),Y+S*sin(t*rad)]
     const O=[0,Y]
     ring(0,Y,R,B,z1,S)
     pin(O,D,.073,z1)
     if(ins){
      let A1=pt(-90-a/2),B1=pt(-90+a/2),P1=pt(90-u)
      stroke([A1,P1,B1],A,.041,z2)
      if(show)stroke([A1,O,B1],F,.032,z1)
      for(let [point,word] of [[P1,'P'],[A1,'A'],[B1,'B']]){
       pin(point,A,.1,z3);txt(word,point[0]*1.14,Y+(point[1]-Y)*1.13,47)
      }
      banner('∠APB = '+fmt(a/2)+'°','∠AOB = '+fmt(a)+'°')
      const upper=(X,H)=>({u:Math.atan2(X,H-Y)/rad})
      const lower=(X,H)=>({a:2*Math.atan2(abs(X),Y-H)/rad})
      grab(P1,upper);grab(A1,lower);grab(B1,lower)
      tap=(X,H)=>setCoord((H>=Y?upper:lower)(X,H))
     }else if(unit){
      const [X,H]=pt(u)
      line2([-2.46,Y],[2.46,Y],G,4);line2([0,Y-2.31],[0,Y+2.3],G,4)
      txt('x',2.57,Y);txt('y',.23,Y+2.128)
      stroke([O,[X,H]],A,.046,z2)
      if(show){
       stroke([[0,Y],[X,Y]],B,.045,z2)
       stroke([[X,Y],[X,H]],F,.041,z2)
      }
      pin([X,H],A,.104,z3)
      banner('θ = '+(q.mode?fmt(u/180,3)+'π':fmt(u)+'°'),'P '+pair(X/R,(H-Y)/R))
      grab([X,H],(x,y)=>({u:(Math.atan2(y-Y,x)/rad+360)%360}));tap=(X,H)=>setCoord({u:(Math.atan2(H-Y,X)/rad+360)%360})
     }else if(ell){
      const c1=Math.sqrt(a*a-b*b)*R/a,P1=pt(u)
      if(show)stroke([[-c1,Y],P1,[c1,Y]],A,.035,z2)
      for(let j of [-1,1]){pin([c1*j,Y],F,.107,z2);txt(j<0?'F₁':'F₂',c1*j,Y-.26,43)}
      pin(P1,A,.1,z3)
      banner('x² / '+fmt(a*a)+' + y² / '+fmt(b*b)+' = 1','PF₁ + PF₂ = '+fmt(2*a))
      grab(P1,(x,y)=>({u:(Math.atan2((y-Y)/S,x/R)/rad+360)%360}))
      tap=(X,H)=>setCoord({u:(Math.atan2((H-Y)/S,X/R)/rad+360)%360})
     }else{
      const L=pt(90-a/2),H=pt(90+a/2)
      stroke([L,O,H],F,.035,z1)
      if(a)stroke([L,H],A,.052,z2)
      for(let p of [L,H])pin(p,A,.083,z2)
      if(show)line2(O,[0,L[1]],G,3,true)
      banner('θ = '+a+'°    ·    r = '+k+' cm','弦长 '+fmt(2*k*sin(a*rad/2))+' cm')
      for(let pt of [L,H])grab(pt,(x,y)=>({a:2*Math.atan2(abs(x),y-Y)/rad}))
      tap=(X,H)=>setCoord({a:2*Math.atan2(abs(X),H-Y)/rad})
     }
     break
    }
    case 'vectorParallelogram':case 'complexRotation':{
     const vec=id==='vectorParallelogram'
     const ax=chart(...(vec?[-8,8,-6,6,2,2]:[-5,5,-5,5,1,1]),true,vec?'x':'Re',vec?'y':'Im'),O=ax.xy(0,0)
     if(vec){
      const S=ax.xy(a+u,q.c+v),U=ax.xy(a,q.c),V=ax.xy(u,v)
      if(show){line2(U,S,G,4,true);line2(V,S,G,4,true)}
      arrow(O,U,B,z1);arrow(O,V,A,z1);arrow(O,S,F,z2)
      const origC=q.c
      const left=(X,Y)=>({a:ax.fromX(X),c:ax.fromY(Y)})
      const right=(X,Y)=>({u:ax.fromX(X),v:ax.fromY(Y)})
      grab(U,left,.281);grab(V,right,.281)
      grab(S,(X,Y)=>({u:ax.fromX(X)-a,v:ax.fromY(Y)-origC}),.21)
      const ux=U[0]-O[0],uy=U[1]-O[1],vx=V[0]-O[0],vy=V[1]-O[1]
      for(let [x,y,pt,f] of [[ux,uy,U,left],[vx,vy,V,right]])areaHandle(
       (X,Y)=>{let t=max(0,min(1,((X-O[0])*x+(Y-O[1])*y)/(x*x+y*y||1)));return hypot(X-O[0]-t*x,Y-O[1]-t*y)*7+.1},
       (_,__,dx,dy)=>f(pt[0]+dx,pt[1]+dy))
      banner('u = '+pair(a,q.c)+'    v = '+pair(u,v),'u + v = '+pair(a+u,q.c+v))
      mapped(ax,(X,Y)=>({u:X,v:Y}))
     }else{
      const [U,V]=[[x,-y],[-y,x],[-x,-y],[y,-x]][op]
      arrow(O,ax.xy(x,y),B,z1);arrow(O,ax.xy(U,V),A,z2)
      axisGrab(ax,[x,y],(x,y)=>({x,y}))
      axisGrab(ax,[U,V],(u,v)=>[{x:u,y:-v},{x:v,y:-u},{x:-u,y:-v},{x:-v,y:u}][op])
      if(show)line2(ax.xy(x,y),ax.xy(U,V),F,4,true)
      banner(['共轭','逆时针旋转 90°','旋转 180°','顺时针旋转 90°'][op],pair(x,y)+' → '+pair(U,V))
      mapped(ax,(X,Y)=>({x:X,y:Y}))
     }
     break
    }
    case 'squareIdentity':{
     const s=3.946/(a+b),L=-1.973,H=1.191
     block(L+a*s/2,H+a*s/2,a*s,a*s,B,.117+delta)
     block(L+(a+b/2)*s,H+(a+b/2)*s,b*s,b*s,A,.187+delta)
     block(L+(a+b/2)*s,H+a*s/2,b*s,a*s,F,.138+2*delta)
     block(L+a*s/2,H+(a+b/2)*s,a*s,b*s,F,.138+2*delta)
     const split=X=>{const t=max(.01,min(.99,(X-L)/3.946));return {a:b*t/(1-t)}}
     grip([L+a*s,H+a*s],D,X=>split(X),z3+.175,.122)
     tap=X=>setCoord(split(X))
     const area=[['a² = '+fmt(a*a),B],['2ab = '+fmt(2*a*b),F],['b² = '+fmt(b*b),'#b04f0f']]
     if(show)area.forEach(([t,c],i)=>note(t,2.94,4.13-i*.819,c))
     txt(fmt(a),L+a*s/2,H-.208,43);txt(fmt(b),L+(a+b/2)*s,H-.208,43)
     txt(fmt(a),L-.246,H+a*s/2,43);txt(fmt(b),L-.246,H+(a+b/2)*s,43)
     banner('(a + b)² = a² + 2ab + b²','总面积 '+fmt((a+b)**2));break
    }
    case 'equation':{
     const left=a*x+b,right=q.c,T=3.059,slope=Math.atan2(right-left,right+left)*.47,side=2.384*cos(slope)
     const X=[-side,T-2.384*sin(slope)],Y=[side,T+2.384*sin(slope)]
     poly([[-.811,1.02],[.811,1.02],[0,T]],D,.055,.24)
     stroke([X,Y],B,.103,z2+.216);pin([0,T],A,.188,z3+.226)
     for(let [j,[u,v],t,c] of [[-1,X,fmt(left),B],[1,Y,fmt(right),A]]){
      block(u,v+.172,1.795,.108,c,.381,z1)
      const count=j<0?a:1
      for(let i=0;i<count;i++)block(u+(i-(count-1)/2)*1.49/count,v+.459,1.274/count,.441,c,.364,z2)
      txt(t,u,v+1.016,57,c)
     }
     const slider=X=>({x:(X+3.15)*12/6.3})
     stroke([[-3.15,.882],[3.15,.882]],C,.035,z1)
     grip([-3.15+x*6.3/12,.882],A,X=>slider(X))
     txt(0,-3.392,.882);txt(12,3.452,.882)
     const balance=()=>setCoord({x:(right-b)/a})
     areaHandle((X,Y)=>Y>1.27?.98:2,(X,Y,dx,dy)=>({x:x+(abs(dy)>abs(dx)?(X<0?-dy:dy):dx)*2}),balance)
     tap=X=>setCoord(slider(X))
     banner(mul(a)+'x'+term(b)+' = '+right,'x = '+fmt(x)+'　'+(left===right?'平衡':left>right?'左侧较重':'右侧较重'))
     break
    }
    case 'inequality':case 'numberLine':{
     const plus=id==='numberLine',M=plus?12:8,X=v=>v*3.52/M
     let Y=3.136
     stroke([[-3.744,Y],[3.744,Y]],D,.024,z1)
     for(let i=-M;i<=M;i++){
      line2([X(i),Y],[X(i),Y-.116],G,4);if(i%2===0)txt(fmt(i),X(i),Y-.3,43)
     }
     if(plus){
      arrow([0,Y+.47],[X(a),Y+.47],B,z2);arrow([X(a),Y+.942],[X(a+b),Y+.942],A,z2)
      for(let i of [0,a,a+b])line2([X(i),Y],[X(i),Y+.987],G,3,true)
      pin([X(a+b),Y],F,.113,z2)
      banner('从 0 出发，分两次移动',fmt(a)+term(b)+' = '+fmt(a+b))
      grab([X(a),Y+.47],x=>({a:x*M/3.52}))
      grab([X(a+b),Y+.942],x=>({b:x*M/3.52-a}))
      areaHandle((x,y)=>abs(y-Y-.47)/.203,(x,y)=>({a:x*M/3.52}),(x,y)=>setCoord({a:x*M/3.52}))
      tap=(u,v)=>setCoord({b:u*M/3.52-a})
     }else{
      const sign=a<0?(q.s+2)%4:q.s,op=['<','≤','>','≥'],L=q.c/a
      const valid=[x<L,x<=L,x>L,x>=L][sign]
      arrow([X(L),Y+.5],[sign<2?-3.765:3.765,Y+.5],B,z2)
      if(sign%2)pin([X(L),Y+.5],B,.102,z2)
      else ring(X(L),Y+.5,.096,B,z2)
      line2([X(L),Y],[X(L),Y+.5],D,3,true);pin([X(x),Y],valid?F:A,.109,z2)
      note('x = '+fmt(x)+'  '+(valid?'满足':'不满足'),X(x),Y-.977)
      banner(mul(a)+'x '+op[q.s]+' '+fmt(q.c),'x '+op[sign]+' '+(Number.isInteger(L)?fmt(L):fmt(q.c*Math.sign(a))+'/'+Math.abs(a)))
      grab([X(L),Y+.5],x=>({c:x*M*a/3.52}))
      tap=(u,v)=>setCoord({x:u*M/3.52})
     }
     break
    }
    case 'twoDice':{
     let count=0
     for(let i=1;i<=6;i++){
      txt(i,-2.041+(i-1)*.806,5.357,40,B)
      txt(i,-2.84,4.822-(i-1)*.681,42,'#bb5013')
      for(let j=1;j<=6;j++){
       let s=i+j,pass=[s===q.sum,s>=q.sum,s<=q.sum][q.mode]
       if(pass)count++;
       let x=-2.041+(i-1)*.806,y=4.822-(j-1)*.681
       const cube=block(x,y,.726,.605,pass?F:'#d5e3ea',pass?.397+delta:.083,.037)
       cube.userData.pick=()=>params({sum:s})
       let face=sheet(T,115,91,.635,.499)
       face.paint(({write})=>write(s,57,46,52,pass?'#ffffff':ink,700,'center'))
       face.mesh.position.set(x,y,cube.position.z*2-.025)
       display.add(face.mesh)
      }
     }
     tap=(x,y)=>{
      const i=Math.round((x+2.041)/.806),j=Math.round((4.822-y)/.681)
      return i>=0&&i<6&&j>=0&&j<6&&setCoord({sum:i+j+2})
     }
     banner('点数和 '+['=','≥','≤'][q.mode]+' '+q.sum,'有利结果 '+count+' / 36')
     break
    }
    case 'vennExplorer':{
     const A0=171,B0=171+q.dx,scale=.0174,X=x=>(x-247)*scale,Y=y=>3.118-(y-190)*scale
     ring(X(A0),Y(190),108*scale,B,z1);ring(X(B0),Y(190),r*scale,A,z2)
     let cnt=0
     for(let i=0;i<15;i++){
      const x=75+86*(i%5),y=130+60*Math.floor(i/5),a=hypot(x-A0,y-190)<=108,b=hypot(x-B0,y-190)<=r
      const on=[a&&b,a||b,a&&!b,!b][op];cnt+=+on
      pin([X(x)-.174,Y(y)],on?F:C,on?.114:.067,z2);txt(i+1,X(x)+.136,Y(y),44,on?ink:G)
     }
     banner(['交集  A ∩ B','并集  A ∪ B','差集  A ∖ B','补集  ∁ᵤ B'][op],'选中 '+cnt+' 个元素')
     const mid=[X(B0),Y(190)],distance=q.dx
     grip(mid,A,(x,y,dx)=>({dx:distance+dx/scale}))
     grip([mid[0],mid[1]-r*scale],F,(x,y)=>({r:hypot(x-mid[0],y-mid[1])/scale}))
     areaHandle((x,y)=>abs(hypot(x-mid[0],y-mid[1])-r*scale)/.137,(_,__,dx)=>({dx:distance+dx/scale}))
     tap=(x,y)=>setCoord({dx:x/scale+247-171});break
    }
    case 'frequency':{
     // Retain the entire trial path on the GPU. Playback only advances drawRange.
     let state=q.seed*12347+34159,count=0,series=[],counts=[]
     const ax=chart(0,N,0,1,N/5,.2,false,'n','f')
     mapped(ax,(_,Y)=>({prob:Y}))
     if(show)grip(ax.xy(N*.78,q.prob),A,(_,y)=>({prob:ax.fromY(y)}))
     for(let i=1;i<=N;i++){
      state=(Math.imul(state,1664525)+1013904223)>>>0
      if(state/4294967296<q.prob)count++
      counts.push(count);series.push(ax.xy(i,count/i))
     }
     if(show)stroke([ax.xy(0,q.prob),ax.xy(N,q.prob)],A,.024,z1)
     const pts=[],idx=[]
     for(let j=0;j<N;j++){
      const [x,y]=series[j],[x0,y0]=series[max(j-1,0)],[x1,y1]=series[min(j+1,N-1)]
      const a=Math.atan2(y1-y0,x1-x0)
      for(let k=0;k<6;k++){
       const d=k*PI/3
       pts.push(x-.026*cos(d)*sin(a),y+.026*cos(d)*cos(a),.026*sin(d))
       if(j>0){const i=j*6+k,u=j*6+(k+1)%6;idx.push(i-6,u-6,i,i,u-6,u)}
      }
     }
     const geo=new T.BufferGeometry()
     geo.setAttribute('position',new T.Float32BufferAttribute(pts,3));geo.setIndex(idx);geo.computeVertexNormals()
     add(geo,B,z2)
     const point=pin(series[0],F,.085,z3),caption=sheet(T,760,104,3.44,.48)
     caption.mesh.position.set(1.961,6.012,.028);display.add(caption.mesh)
     banner('正面概率 '+fmt(q.prob),'')
     let last=-1
     readout=t=>{
      const j=min(N,max(1,Math.round(N*t/8)))
      if(j===last)return;last=j
      geo.setDrawRange(0,(j-1)*36);point.position.set(...series[j-1],z3)
      caption.paint(({write})=>write('频率 '+counts[j-1]+' / '+j+' ≈ '+fmt(counts[j-1]/j,4),756,49,52,D,630,'right',sans,748))
     }
     readout(time)
     break
    }
    case 'binomial':case 'statistics':case 'sequence':case 'sampleAtLeast':case 'geoSum':{
     let values=[],labels=[],accent=-1,percent=false,avg=null
     if(id==='binomial'){
      let coeff=1
      for(let j=0;j<=N;j++){values.push(100*coeff*q.q**j*(1-q.q)**(N-j));labels.push(j);coeff*=(N-j)/(j+1)}
      banner('成功次数 k = '+k,'P(X = '+k+') = '+fmt(values[k]??0,3)+'%')
      percent=true;accent=k
     }else if(id==='statistics'){
      values=[a,b,q.c,d];labels=['A','B','C','D'];avg=(a+b+q.c+d)/4
      banner('四组观测值','平均数 '+fmt(avg))
     }else if(id==='sequence'){
      for(let j=0;j<8;j++){values.push(q.q?a*d**j:a+j*d);labels.push(j+1)}
      banner(q.q?'等比数列':'等差数列','前 '+n+' 项和 '+fmt(values.slice(0,n).reduce((v,u)=>v+u,0),4))
      accent=n-1
     }else{
      percent=id==='sampleAtLeast'
      for(let i=1;i<=(percent?16:11);i++){labels.push(i);values.push(percent?100*(1-(1-k/100)**i):k===1?i:(1-k**i)/(1-k))}
      accent=a-1
      banner(percent?'至少一次成功   ·   n = '+a:'等比数列   ·   公比 '+fmt(k),percent?'概率 '+fmt(values[accent],3)+'%':'S'+String(a).replace(/[0-9]/g,d=>'₀₁₂₃₄₅₆₇₈₉'[+d])+' = '+fmt(values[accent],4))
     }
     const stride=6.692/values.length,base=min(0,...values),cap=id==='statistics'?20:max(1,...values),Y=y=>1.41+(y-base)*3.47/(cap-base)
     const index=x=>min(values.length-1,max(0,Math.floor((x+3.346)/stride)))
     const select=(x,y)=>{
      const j=index(x)
      if(id==='statistics')return {['abcd'[j]]:20*(y-1.41)/3.47}
      if(id==='sequence')return {n:j+1}
      if(id==='binomial')return {k:j}
      return {a:j+1}
     }
     tap=(x,y)=>setCoord(select(x,y))
     line2([-3.537,Y(0)],[3.537,Y(0)],G,4)
     for(let [j,value] of values.entries()){
      let x=-3.346+(j+.5)*stride,y=Y(value),z=Y(0)
      let o=block(x,(y+z)/2,min(.94,stride*.678),abs(y-z),j===accent?A:id==='sequence'&&j>accent?C:value<0?P:B,(j===accent?.337:.193)+delta)
      if(id==='statistics'){
       const key='abcd'[j]
       grip([x,y],A,(_,y)=>({[key]:20*(y-1.41)/3.47}),z3+.064,.092)
       areaHandle((X,Y)=>abs(X-x)<stride/2?.974:2,(_,__,dx,dy)=>({[key]:value+20*dy/3.47}),(X,Y)=>setCoord(select(X,Y)))
      }
      if(id==='binomial')o.userData.pick=()=>params({k:j})
      if(['sampleAtLeast','geoSum'].includes(id))o.userData.pick=()=>params({a:j+1})
      txt(labels[j],x,.917,39,D)
      if(show&&values.length<=9)txt(fmt(value,values.length<=4?2:1)+(percent?'%':''),x,y+(value<0?-.196:.203),values.length<=4?48:36,G)
     }
     if(show&&avg!==null)stroke([[-3.519,Y(avg)],[3.519,Y(avg)]],A,.03,z3+.229)
     break
    }
   }
  })
 }

 listenFocus(station,'stand',focus,m.name,m.conclusion)
 const actions=[{name:'切换示例',run:()=>{let k=m.presets.findIndex(([n,r])=>Object.entries(r).every(([key,v])=>q[key]===v));alt=((k<0?alt:k)+1)%m.presets.length;params({...m.presets[alt][1]})}},{name:'展开 / 收合',run:()=>{expanded=!expanded;draw()}}]
 return {
  view:[.025,.045,1],actions:[...actions,{name:'核心公式',run:()=>explain('核心公式',[m.formula,m.conclusion||m.question].filter(Boolean).join('　'))}],
  hint:({quadratic:'拖动橙点平移，紫点调开口',linear:'拖动橙点改截距，紫点改斜率',linearSystem:'上下拖动蓝线或橙线',vectorParallelogram:'拖动蓝色或橙色箭头',inscribed:'拖动圆周上的 A、B 或 P',equation:'拖动滑块试值，点天平调平',sequence:'点按或滑过柱形选择项数',twoDice:'点按方格，滑动改变点数和',statistics:'上下拖动柱顶改变数据',vennExplorer:'拖圆心移动，拖绿点改变半径',frequency:'上下拖动改变正面概率',pythagoras:'横拖蓝点，竖拖绿点',tangent:'拖动蓝点或橙点观察斜率'})[id]||'点按或拖动图形改变参数',
  update(next,t=0,visible=true){
   q=next;show=visible;time=t
   const sig=JSON.stringify(q)+visible
   if(sig===signature){readout?.(t);return}signature=sig;draw()
  },
  dispose(){for(let col of colors.values())col.dispose()}
 }
}


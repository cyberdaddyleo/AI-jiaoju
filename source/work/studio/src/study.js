// A bound 3D flashcard. The front is an active answer surface, the back holds the reasoning.
export async function board({T,m,base,load,root,params,refresh,subject,explain,p}){
 const body=await load('card.glb');root.add(body)
 const w=1800,h=924,ink='#122c50',blue='#145ce0',muted='#516e95',font='"PingFang SC","Microsoft YaHei",Arial,sans-serif'
 const state=()=>document.getElementById('reasonStage')?.state
 let qnum=0,choice=-1,flip=false,boxes=[],viewed=false
 const rows=m.reviewRows
 const sets=rows?.map((row,j)=>{
  const opts=rows.map(r=>r[1]),off=(j+1)%opts.length,choices=opts.slice(off).concat(opts.slice(0,off))
  return {question:row[0],choices,answer:choices.indexOf(row[1]),why:row[2]}
 })||[base.ai?.quiz||{question:m.question,choices:[m.yes,m.no],answer:0,why:m.why||m.conclusion}]
 if(!m.reason&&!rows&&!base.ai){
  const [question,choices,answer,why]=base.quiz||m.quiz;sets[0]={question,choices,answer,why}
 }
 const fromReason=()=>{let s=state();if(!s)return;sets[0]={question:base.ask||m.question,choices:s.flip?[m.no,m.yes]:[m.yes,m.no],answer:+s.flip,why:m.why};choice=s.choice}
 let active=p
 function fromUnit(q){
  if(!rows)return
  if(active.line!==q.line||active.variant!==q.variant||active.round!==q.round){viewed=false;flip=false;cancelAnimationFrame(tween);body.rotation.y=0}
  active={...q};qnum=q.line
  const order=m.reviewOrder(q),v=+(q.variant===1)
  sets[qnum]={question:rows[qnum][v],choices:order.map(i=>rows[i][1-v]),answer:order.indexOf(qnum),why:rows[qnum][2],order}
  choice=order.indexOf(q['r'+qnum]-1)
 }
 fromReason()
 const panels=[false,true].map(b=>{
  const canvas=document.createElement('canvas');const density=Math.max(.63,Math.min(1,innerWidth*devicePixelRatio/1650));canvas.width=Math.round(w*density);canvas.height=Math.round(h*density)
  const texture=new T.CanvasTexture(canvas);texture.colorSpace=T.SRGBColorSpace;texture.anisotropy=4
  const mesh=new T.Mesh(new T.PlaneGeometry(7.69,3.948),new T.MeshBasicMaterial({map:texture}))
  mesh.position.set(0,-.152,b?-.348:.348);if(b)mesh.rotation.y=Math.PI
  body.add(mesh)
  mesh.userData.pick=uv=>{
   if(b){turn(false);return}
   const a=boxes.findIndex(([lo,hi])=>(1-uv.y)*h>lo&&(1-uv.y)*h<hi)
   if(a<0){turn(true);return}
   choice=a;viewed=false
   if(rows){
    const picked=sets[qnum].order[a]+1
    params({['r'+qnum]:picked===active['r'+qnum]?0:picked,reveal:0});return
   }
   if(m.reason)document.querySelector('[data-reason="pick'+a+'"]')?.click()
   paint();refresh()
  }
  const c=canvas.getContext('2d');c.scale(canvas.width/w,canvas.height/h);return {mesh,texture,c}
 })
 function paint(){
  const item=sets[qnum],n=item.choices.length
  panels.forEach(({c,texture},back)=>{
   function text(s,x,y,size,color=ink,weight=520){c.fillStyle=color;c.font=weight+' '+size+'px '+font;c.textBaseline='middle';c.fillText(s,x,y)}
   function rect(x,y,a,b,r,color){c.fillStyle=color;c.beginPath();c.roundRect(x,y,a,b,r);c.fill()}
   function fit(s,x,y,width,height,max,col=ink,weight=600){
    let lines=[],size=max;s=String(s||'')
    for(;size>12;size-=2){c.font=weight+' '+size+'px '+font;let str='';lines=[]
     for(const ch of s){if(ch==='\n'||(str&&c.measureText(str+ch).width>width)){lines.push(str);str=''}if(ch!=='\n')str+=ch}
     lines.push(str);if(lines.length*size*1.4<=height)break}
    lines.forEach((v,i)=>text(v,x,y+height/2+size*1.4*(i-(lines.length-1)/2),size,col,weight))
   }
   const inkWash=c.createLinearGradient(0,0,0,h)
   inkWash.addColorStop(0,'#eff6ff');inkWash.addColorStop(.22,'#fbfdff');inkWash.addColorStop(.82,'#ffffff');inkWash.addColorStop(1,'#f3f8ff')
   c.fillStyle=inkWash;c.fillRect(0,0,w,h)
   const page=sets.length>1?(qnum+1)+' / '+sets.length:back?'反面':'正面'
   rect(47,23,232,68,20,back?'#ddf3ec':'#dfedff')
   text(back?'参考解析':m.reason?'课堂辨析':m.unit?'知识配对':'随堂自测',82,57,40,back?'#066b53':blue,670)
   fit(m.name,318,9,1134,94,40,muted,540)
   c.textAlign='right';text(page,1740,57,38,muted,560);c.textAlign='left'
   rect(49,114,1698,3,1,'#d5e3f3')
   if(sets.length>1)rect(49,113,1698*(qnum+1)/sets.length,6,3,blue)
   if(back){
    const ok=choice===item.answer
    const hue=ok||choice<0?'#087455':'#ad4818'
    rect(49,153,1698,237,26,ok||choice<0?'#e8f8f2':'#fff3e9')
    text(choice<0?'参考答案':ok?'判断正确':'再看一看',91,207,42,hue,660)
    fit(String.fromCharCode(65+item.answer)+'    '+item.choices[item.answer],88,234,1620,140,61,ink,660)
    const note=(item.why||m.conclusion||'')+(m.transfer?'\n\n再想一想　'+m.transfer:'')
    fit(note,58,404,1676,395,51,'#253e60',490)
    text('点击卡片返回题目',56,866,37,muted,520)
   }else{
    boxes=[];const top=n>3?306:n===3?352:390
    fit(item.question,58,133,1684,top-153,65)
    const step=(826-top)/n
    item.choices.forEach((v,i)=>{
     const off=top+step*i,on=i===choice,ok=viewed&&item.answer===i
     const shade=ok?'#108262':on?blue:'#d7e5f5',y=off+(step-18)/2,r=Math.min(40,(step-34)*.49)
     boxes.push([off,off+step])
     rect(49,off,1698,step-18,27,shade)
     rect(53,off+4,1690,step-26,23,ok?'#effcf6':on?'#edf5ff':'#fff')
     rect(135-r,y-r,r*2,r*2,r,ok||on?shade:'#e7f1ff')
     c.textAlign='center';text(String.fromCharCode(65+i),135,y+2,Math.min(43,r*1.31),on||ok?'white':blue,680);c.textAlign='left'
     fit(v,211,off+6,1480,step-30,50,ok?'#075d41':on?'#104db2':ink,560)
    })
    text(choice<0?'点击选项作答，翻面查看解析':'已选 '+String.fromCharCode(65+choice)+'　·　翻面查看解析',56,867,37,muted,510)
   }
   // Page-turn cue on the free edge. It remains part of the same UV surface.
   for(let i=0;i<3;i++)rect(1607+i*48,857,30,10,5,back?['#b3c9e1','#7da8e9','#327deb'][2-i]:['#b3c9e1','#7da8e9','#327deb'][i])
   texture.needsUpdate=true
  })
 }
 let tween=0
 function turn(b){
  cancelAnimationFrame(tween);flip=b;if(b)viewed=true;paint()
  const start=performance.now(),orig=body.rotation.y,goal=flip?Math.PI:0
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){body.rotation.y=goal;refresh();return}
  const f=()=>{const t=Math.min(1,(performance.now()-start)/460);body.rotation.y=orig+(goal-orig)*(1-Math.pow(1-t,3));refresh();if(t<1)tween=requestAnimationFrame(f)}
  f()
 }
 function next(){params({line:(qnum+1)%sets.length,reveal:0})}
 return {view:[0,.033,1],hint:'点击选项作答，翻面查看解析',update(q){fromReason();fromUnit(q);paint()},dispose(){cancelAnimationFrame(tween)},actions:[{name:'翻转题卡',run:()=>turn(!flip)},...(sets.length>1?[{name:'下一题',run:next}]:[])]}
}

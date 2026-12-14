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
   c.fillStyle='#fdfdfc';c.fillRect(0,0,w,h)
   rect(42,23,12,45,6,blue);text(back?'参考解析':m.reason?'课堂辨析':m.unit?'知识配对':'随堂自测',78,46,40,blue,650)
   fit(m.name,373,1,1030,90,38,muted,500)
   text(back?'反面':sets.length>1?(qnum+1)+' / '+sets.length:'正面',1574,48,37,muted)
   rect(42,99,1708,3,1,'#d1deeb')
   if(back){
    const ok=choice===item.answer
    text(choice<0?'参考答案':ok?'判断正确':'再看一看',50,168,45,ok||choice<0?'#068569':'#b85411',680)
    fit(' '+String.fromCharCode(65+item.answer)+'   '+item.choices[item.answer],50,212,1670,180,64)
    const note=(item.why||m.conclusion||'')+(m.transfer?'\n\n再想一想　'+m.transfer:'')
    fit(note,55,416,1670,364,50,'#304c70',470)
    text('点击卡片返回题目',52,862,38,muted,500)
   }else{
    boxes=[];let top=n>3?318:n===3?362:403
    fit(item.question,46,129,1700,top-152,66)
    const step=(835-top)/n
    item.choices.forEach((v,i)=>{
     const off=top+step*i,on=i===choice,ok=viewed&&item.answer===i
     boxes.push([off,off+step]);rect(38,off,1712,step-20,26,ok?'#d6f6eb':on?'#d8eaff':'#ecf2fb')
     const y=off+(step-20)/2;rect(76,y-36,72,72,36,ok?'#07815e':on?blue:'white')
     text('ABCD'[i],97,y+2,42,on||ok?'white':blue,660)
     fit(v,187,off+6,1515,step-32,50,ok?'#075d41':on?'#104db2':ink,550)
    })
    text(choice<0?'点击选项作答，翻面查看解析':'已选 '+('ABCD'[choice])+'　·　翻面查看解析',52,873,36,muted)
   }
   texture.needsUpdate=true
  })
 }
 let tween=0
 function turn(b){
  cancelAnimationFrame(tween);flip=b;if(b)viewed=true;paint()
  const start=performance.now(),orig=body.rotation.y,goal=flip?Math.PI:0
  const f=()=>{const t=Math.min(1,(performance.now()-start)/460);body.rotation.y=orig+(goal-orig)*(1-Math.pow(1-t,3));refresh();if(t<1)tween=requestAnimationFrame(f)}
  f()
 }
 function next(){params({line:(qnum+1)%sets.length,reveal:0})}
 return {view:[0,.033,1],hint:'点击选项作答，翻面查看解析',update(q){fromReason();fromUnit(q);paint()},dispose(){cancelAnimationFrame(tween)},actions:[{name:'翻转题卡',run:()=>turn(!flip)},...(sets.length>1?[{name:'下一题',run:next}]:[])]}
}

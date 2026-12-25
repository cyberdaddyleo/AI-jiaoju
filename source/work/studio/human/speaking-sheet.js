// Reuse the visible classroom's choices. The student print DOM contains no
// hidden answer key or translation. A separate teacher sheet is rendered on request.
function dialogueSheet(){
 document.querySelector('main')?.reader?.stop()
 const spec=m.dialog,cards=m.artRows,check=base.quiz||m.quiz
 const photo=JSON.parse(document.getElementById('thumbAtlas')?.textContent||'{}')[m.id]
 const letter=j=>String.fromCharCode(65+j)
 const badge=('0'+spec.number).slice(-2)
 const sheet=(key)=>{
  const options=(words,solution,cls='')=>'<div class="spChoices '+cls+'">'+words.map((w,j)=>{
   const marked=key&&j===solution
   return '<span class="'+(marked?'rightWord':'')+'"><i>'+letter(j)+'</i>'+esc(w)+'</span>'
  }).join('')+'</div>'
  const lines=cards.map(([raw,,translation],i)=>{
   const [head,word,tail]=raw.split('|'),answer=spec.choices[i].indexOf(word)
   return '<li><div class="spSpeaker"><span>'+(i+1)+'</span><b>'+letter(i%2)+'</b></div>'+
    '<div lang="en"><div class="spPhrase">'+esc(head)+(key?'<strong>'+esc(word)+'</strong>':'<span class="spBlank"></span>')+esc(tail)+'</div>'+options(spec.choices[i],answer)+(key?'<p class="spGloss" lang="zh-CN">'+esc(translation)+'</p>':'')+'</div></li>'
  }).join('')
  const reply=key?'<div class="spReply" lang="en"><p><b>A</b>'+esc(spec.task[1])+'</p><p><b>B</b>'+esc(spec.task[2])+'</p></div>':'<div class="spReply"><p><b>A</b></p><p><b>B</b></p></div>'
  const title='<div class="sheetLabel"><b>赛博老爸AI教具 · 英语　 /　 '+esc(m.level)+' · 听说</b><span>'+badge+'　'+esc(m.group)+'　'+(key?'教师核对版':'学生练习单')+'</span></div>'
  const who='<div class="spTitle"><div><h1>'+esc(base.title||m.name)+'<small lang="en">'+esc(spec.en)+'</small></h1>'+
   '<div class="sheetNames"><span>班级</span><span>姓名</span><span>日期</span></div></div>'+
   (photo?'<img alt="" width="96" height="78" src="'+photo+'">':'')+'</div>'
  return '<div class="paperSheet speakingSheet'+(key?' spTeacher':'')+'">'+title+who+
   '<h3>01　听音辨词<small>'+(key?'加粗为正确表达':'听每句原声，圈出听到的表达')+'</small></h3><ol class="spRows">'+lines+'</ol>'+
   '<h3>02　听懂细节<small>'+(key?'核对答案并说出依据':'再听一遍，选出正确答案')+'</small></h3>'+
   '<div class="spDetail"><div class="spPhrase">'+esc(check[0])+'</div>'+options(check[1],+check[2],'detailAnswers')+'</div>'+
   (key?'<div class="spReason">'+esc(check[3]||'')+'</div>':'<div class="spEvidence">我听到的线索</div>')+
   '<h3>03　换个情境接着说<small>A '+esc(spec.roles[0])+'　 B '+esc(spec.roles[1])+'</small></h3>'+
   '<div class="spMission">'+esc(spec.task[0])+'</div>'+reply+
   (key?'':'<h3>04　同伴互评<small>两人表演一遍，再交换角色</small></h3>'+
    '<div class="spPeer"><span>完成了情境任务</span><span>能接住对方的话</span><span>关键信息听得清</span></div>'+
    '<div class="spEvidence">我还想再练的一句</div>')+
   '<div class="sheetCredit">'+credit+'</div></div>'
 }
 let teacher=false
 modal('学生探究单',sheet(false),'<button type="button" class="btn" id="speakingVersion" aria-pressed="false">教师核对版</button>'+btn('close','','关闭')+btn('printSheet','Printer','打印 / 存为 PDF','primary'),'sheetPreview')
 const toggle=dialog.querySelector('#speakingVersion')
 toggle.onclick=()=>{
  teacher=!teacher
  const box=dialog.querySelector('.modalBody')
  box.innerHTML=sheet(teacher);box.scrollTop=0
  dialog.querySelector('.modalHead h2').textContent=teacher?'教师核对版':'学生探究单'
  toggle.setAttribute('aria-pressed',String(teacher))
  toggle.textContent=teacher?'返回学生版':'教师核对版'
 }
}

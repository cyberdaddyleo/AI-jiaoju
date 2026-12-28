import {zones} from './plate-zones.js'
const atlases={
 bio:{name:'叶肉细胞',lesson:'cellMap',prompt:'图中的叶肉细胞有哪些结构？点击结构或数字，观察位置与形态。',pts:[
 [23.5,32,'细胞核','图中紫色的球形结构。细胞核储存遗传信息，参与调控细胞的生命活动。'],
 [41,15,'叶绿体','绿色椭球内有层层堆叠的类囊体。叶绿体是绿色植物进行光合作用的主要场所。'],
 [58,50,'中央液泡','大液泡内含细胞液。水分充足时，液泡参与维持细胞的膨压。'],
 [79,80,'线粒体','观察橙色结构内的褶皱。线粒体内膜向内折叠形成嵴，线粒体是有氧呼吸的主要场所。'],
 [94,48,'细胞壁','细胞最外侧较厚的一层，主要起支持和保护作用。注意区分紧贴其内侧的细胞膜。'],
 [34,41,'内质网','细胞核周围的膜性网络，参与蛋白质的合成、加工以及脂质的合成。'],
 [60,87,'细胞膜','紧贴细胞壁内侧，控制物质进出细胞。'],
 [30.5,77,'细胞质','细胞膜以内、细胞核以外的部分。许多代谢活动在细胞质基质中进行。']
 ]},
 geo:{name:'地形雨与雨影',lesson:'rainSlope',prompt:'假设湿润气流从左侧海面吹向山地。沿气流方向，点击图中不同位置，比较两侧的水汽和植被。',pts:[
 [6,51,'水汽来源','气流从海洋一侧吹来，携带水汽。形成降水还需要合适的抬升和冷却条件。'],
 [25,44,'迎风坡','气流遇山脉阻挡被迫抬升，随高度增加而膨胀冷却。达到饱和后，水汽可凝结成云。'],
 [20,19,'云和降水','云中水滴或冰晶增长到一定程度后形成降水。迎风坡降水较多，植被往往更茂密。'],
 [61,38,'背风坡','越过山脊后，空气沿背风坡下沉增温，相对湿度降低，通常不利于降水。'],
 [83,55,'雨影区','山地背风一侧可能出现相对干燥的区域。若盛行风向改变，迎风坡与背风坡的位置也会改变。']
 ]}
}
export function illustrate(k,mod){
 const a=atlases[k],image=document.getElementById('plateImage')
 if(!a||!image)return
 const el=document.createElement('dialog')
 el.className='platePopup';el.setAttribute('aria-label',a.name+'观察图解')
 el.innerHTML=`<div class="plateTop"><strong>${a.name}</strong><span>交互图解</span><button class="uBtn" id="endPlate" title="关闭图解">${ico('X',21)}</button></div><div class="plateArt"><img alt="${a.name}结构示意图">${a.pts.map(([x,y],i)=>`<button title="观察第${i+1}处" aria-pressed="false" data-pin="${i}" style="left:${x}%;top:${y}%">${i+1}</button>`).join('')}</div><div class="plateText" role="status"><p>${a.prompt}</p></div><div class="plateEnd"><small>AI 辅助绘制 · 比例有简化</small><button class="uBtn" id="plateLocate" hidden>在模型中定位</button><button class="uBtn" id="plateHints">显示名称</button></div>`
 el.querySelector('img').src='data:image/'+(image.dataset.format==='webp'?'webp':'png')+';base64,'+image.textContent
 document.body.append(el)
 const buttons=[...el.querySelectorAll('[data-pin]')],status=el.querySelector('.plateText')
 const highlight=zones(k,el.querySelector('.plateArt'),buttons)
 const locate=el.querySelector('#plateLocate')
 const canLocate=k==='bio'&&(mod.id==='waterCell'||mod.id==='cellMap'&&p.type===0&&show)
 for(const b of buttons)b.onclick=()=>{
  const i=+b.dataset.pin
  highlight(i)
  if(canLocate){
   locate.hidden=false
   locate.onclick=()=>{el.close();change({focus:[0,6,5,2,4,7,1,3][i]})}
  }
  const [x,y,title,body]=a.pts[b.dataset.pin];status.innerHTML=`<p><strong>${title}</strong>　${body}</p>`
  for(let bl of buttons)bl.setAttribute('aria-pressed',bl===b)
 }
 el.querySelector('#plateHints').onclick=ev=>{
  let yes=el.classList.toggle('named')
  ev.currentTarget.textContent=yes?'隐藏名称':'显示名称'
  buttons.forEach((b,i)=>{b.textContent=yes?a.pts[i][2]:i+1;b.title=yes?a.pts[i][2]:'观察第'+(i+1)+'处'})
 }
 el.querySelector('#endPlate').onclick=()=>el.close()
 el.addEventListener('close',()=>{el.remove();window.StudyRoom?.active()?.pause(!document.querySelector('.mode3'))})
 if(running){stop();draw()}window.StudyRoom?.active()?.pause(true)
 el.showModal()
}

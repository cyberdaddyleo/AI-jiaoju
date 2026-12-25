/* Exercise room regression suite. Run after python3 make.py --single. No network.
   W=390 H=844 node foliocheck.cjs zh math phy chem bio geo */
const {chromium}=require('playwright'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url'),path=require('node:path')
const {W=1440,H=900,HTML='test.html',SAMPLE,NOIMAGE}=process.env
;(async()=>{
 const browser=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 const result=[]
 try{
  const p=await browser.newPage({offline:true,viewport:{width:+W,height:+H}})
  const errors=[]
  p.on('pageerror',e=>errors.push(e.stack.slice(0,650)))
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,250))})
  await p.goto(pathToFileURL(path.resolve(HTML)).href)
  const keys=process.argv.length>2?process.argv.slice(2):['zh','math','phy','chem','bio','geo']
  for(const k of keys){
   await p.evaluate(key=>campus.enter(key),k)
   const f=p.frame({name:k})
   await f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
   const out=await f.evaluate(async arg=>{
    const seen=new Set(),album=JSON.parse(document.getElementById('thumbAtlas').textContent)
    const items=library().filter(x=>x.unit||x.reason)
    const one=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s))
    const test=(v,text)=>{if(!v)throw Error(text)}
    const b=s=>one(s)?.getBoundingClientRect()
    const stats={total:0,checked:0,layers:0,scroll:0,maxScroll:0,problems:[],firstScroll:[]}
    const inside=(A,B,t=1)=>A.left>=B.left-t&&A.right<=B.right+t&&A.bottom<=B.bottom+t&&A.top>=B.top-t
    const delay=()=>new Promise(r=>setTimeout(r,12))
    const bb=s=>b(s)||{}
    for(const it of items){
     const type=it.unit?'unit':'vote'
     if(arg.sample&&seen.has(type))continue
     try{
      go(it.id)
      const t=performance.now()
      while(!StudyRoom.active()?.ready){test(performance.now()-t<4600,'load');await delay()}
      const w=one('.vWorld.folio'),topics=all('.caseTopics button')
      test(w&&topics.length>=2,'missing scene or point')
      test(!one('.vActions button'),'duplicated controls')
      if(!arg.noimage)test(album[it.id]?.startsWith('data:image/webp'),'missing thumbnail')
      test(b('.vFrame').height>56&&b('.vFrame').width>130,'model dimension')
      test(inside(b('.casePanel'),b('.vWorld'),3),'panel out of bounds')
      test(!((b('.uHead').right>b('.casePanel').left+3&&b('.uHead').bottom>b('.casePanel').top+3)),'title overlaps')
      const hint=one('.caseHint')
      test(hint.textContent.trim().length>1,'missing cue')
      for(const [i,node] of topics.entries()){
       node.click()
       test(node.getAttribute('aria-pressed')==='true'&&hint.textContent,'cue activation')
       stats.layers++
      }
      const nav=one('.caseToggle');nav.click()
      test(!b('.casePanel').width,'panel collapse');nav.click()
      test(!!b('.casePanel').width,'panel expand')
      const n=it.unit?it.reviewRows.length:1
      let needScroll=false
      for(let j=0;j<n;j++){
       if(it.unit)all('.caseProgress button')[j].click()
       const choices=all('.caseOptions button')
       test(choices.length===(it.unit?n:2),'choice count')
       const page=one('.casePage')
       if(page.scrollHeight>page.clientHeight+3){
        const overflow=page.scrollHeight-page.clientHeight
        if(stats.firstScroll.length<4)stats.firstScroll.push(it.id+'#'+j+' '+overflow)
        needScroll=true;stats.maxScroll=Math.max(overflow,stats.maxScroll)
       }
       test(page.scrollWidth<=page.clientWidth+3,'question width')
       let correct=it.unit?it.reviewOrder(p).indexOf(j):+one('#reasonStage').state.flip
       choices[(correct+1)%choices.length].click()
       const chosen=one('.caseOptions button[aria-pressed=true]')
       test(chosen===choices[(correct+1)%choices.length],'selection')
       one('.caseCheck').click()
       test(!!one('.caseResult.miss'),'wrong choice')
       test(one('.caseResult strong').textContent.includes(choices[correct].querySelector('span').textContent),'correct answer')
       test(one('.caseWhy').textContent.length>=2,'missing why')
       test(page.scrollWidth<=page.clientWidth+3,'explanation width')
       one('.caseCheck').click()
       all('.caseOptions button')[correct].click()
       one('.caseCheck').click()
       test(!!one('.caseResult:not(.miss)')&&one('.caseResult small').textContent.includes('正确'),'correct result')
       if(it.reason){
        const state=one('#reasonStage').state
        test(state.open&&state.choice===correct,'discussion state')
        one('[data-reason=plus0]').click()
        one('.caseAgain').click()
        test(state.counts[0]===1&&state.choice===-1&&one('.caseOptions'),'vote retained')
       }else{
        test(!!p.reveal&&p.line===j&&p['r'+j]===j+1,'stored answer')
        one('.caseNext').click()
        test(p.line===(j+1)%n&&!p.reveal,'next case')
       }
       stats.checked++
      }
      if(needScroll)stats.scroll++
      if(!seen.has(type)){
       one('[data-ui=activity]').click()
       test(!!one('dialog.uActivity[open]'),'activity')
       one('dialog.uActivity').close()
       seen.add(type)
      }
      test(document.documentElement.scrollWidth<=innerWidth+1,'window width')
      stats.total++
     }catch(e){stats.problems.push(it.id+' '+e.message);if(stats.problems.length>4)break}
    }
    return stats
   },{sample:!!SAMPLE,noimage:!!NOIMAGE})
   console.log(k,JSON.stringify(out))
   result.push(...out.problems)
  }
  assert.deepEqual(errors.slice(0,4),[])
  assert.deepEqual(result,[])
 }finally{await browser.close()}
})()

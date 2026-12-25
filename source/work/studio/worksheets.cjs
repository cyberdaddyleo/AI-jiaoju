// Export and check both classroom handouts in the same browser print layout.
// Only writes individual PDFs if an explicit PDFDIR has been supplied.
const {chromium}=require('playwright'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url'),path=require('node:path'),fs=require('node:fs')
const {HTML='qa/en.html',PDFDIR,TOPIC,W=1440,H=900,PROOF}=process.env
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{
  const page=await b.newPage({offline:true,viewport:{width:+W,height:+H}})
  const info=[],errors=[]
  if(PDFDIR)fs.mkdirSync(PDFDIR,{recursive:true})
  page.on('pageerror',e=>errors.push(e.message))
  page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url().slice(0,50))})
  page.setDefaultTimeout(7035)
  await page.goto(pathToFileURL(path.resolve(HTML)).href)
  const suite=await page.evaluate(()=>!!window.campus)
  if(suite)await page.evaluate(()=>campus.enter('en','library'))
  const p=suite?page.frame({name:'en'}):page.mainFrame()
  if(suite&&PDFDIR)throw Error('Select the English standalone version to generate the complete print run.')
  await p.waitForFunction(()=>window.StudyRoom?.active()?.ready)
  await p.evaluate(()=>{window.print=()=>window.testPrinted=true})
  const ids=await p.evaluate(()=>library().map(m=>m.id))
  for(const id of TOPIC?TOPIC.split(','):ids){
    await p.evaluate(id=>go(id),id)
    await p.waitForFunction(id=>m.id===id&&StudyRoom.active()?.ready,id)
    await p.evaluate(()=>{
     document.querySelector('[data-ui=more]').click()
     document.querySelector('[data-act=sheet]').click()
    })
    await p.waitForSelector('#speakingVersion:visible')
    const item=await p.evaluate(()=>({id:m.id,title:m.name,number:m.dialog.number,group:m.group,name:m.dialog.en}))
    for(const kind of ['student','teacher']){
     if(kind==='teacher')await p.evaluate(()=>document.querySelector('#speakingVersion').click())
     const inspect=await p.evaluate(async()=>{
      const host=document.querySelector('dialog[open] .paperSheet')
      await document.fonts.ready;await host.querySelector('img')?.decode()
      const sets=[...host.querySelectorAll('.spRows .spChoices')].map(row=>[...row.querySelectorAll('span')].map(c=>c.lastChild.data))
      return [host.querySelectorAll('.spRows li').length,host.querySelectorAll('.rightWord').length,
       host.querySelectorAll('.spBlank').length,host.querySelector('.sheetCredit').textContent.trim(),
       JSON.stringify(sets)===JSON.stringify(m.dialog.choices),host.scrollWidth-host.clientWidth,
       host.querySelector('img')?.naturalWidth||0,host.querySelector('.spReply').textContent.includes(m.dialog.task[2])]
     })
     const key=kind==='teacher'
     assert.deepEqual(inspect.slice(0,5),[6,key?7:0,key?0:6,'Developed by @赛博老爸',true],id)
     assert(inspect[5]<2&&inspect[6]>0&&key===inspect[7],id+' sheet layout '+inspect)
     if(PROOF&&(ids.indexOf(id)===0||id==='train'))await page.screenshot({path:path.resolve(PROOF+'-'+id+'-'+kind+'-'+W+'.jpg'),quality:94})
     await p.evaluate(()=>{window.testPrinted=false;document.querySelector('[data-act=printSheet]').click()})
     const didPrint=await p.evaluate(()=>testPrinted&&document.querySelector('body>.toPrint')?.classList.contains('speakingSheet'))
     assert.equal(didPrint,true)
     if(PDFDIR){
      await p.evaluate(async()=>{await document.fonts.ready;await document.querySelector('.toPrint img')?.decode()})
      const buffer=await page.pdf({format:'A4',preferCSSPageSize:true,printBackground:true,tagged:true})
      fs.writeFileSync(path.resolve(PDFDIR,kind+'-'+String(item.number).padStart(2,'0')+'.pdf'),buffer)
     }
     await p.evaluate(()=>dispatchEvent(new Event('afterprint')))
    }
    await p.evaluate(()=>{
     document.querySelector('#speakingVersion').click()
     if(document.querySelector('.spTeacher'))throw Error('student version did not return')
     document.querySelector('dialog[open] [data-act=close]').click()
    })
    info.push(item)
  }
  if(PDFDIR)fs.writeFileSync(path.join(PDFDIR,'index.json'),JSON.stringify(info,null,2))
  assert.deepEqual(errors,[])
  console.log(W,H,info.length,'student sheets and teacher keys use the same classroom options. No network requests.')
 }finally{await b.close()}
})()

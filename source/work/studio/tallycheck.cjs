const {chromium}=require('playwright'),path=require('path'),url=require('url'),assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{
  const errors=[],pg=await b.newPage({offline:true,viewport:{width:1500,height:905}})
  pg.on('pageerror',err=>errors.push(String(err)))
  await pg.goto(url.pathToFileURL(path.resolve('qa/chem.html')).href)
  await pg.waitForFunction(()=>StudyRoom.active()?.ready)
  await pg.evaluate(()=>go('balance'))
  await pg.waitForFunction(()=>StudyRoom.active()?.ready)
  const results=await pg.evaluate(async()=>{
    const failed=[];let total=0,balanced=0
    for(let eq=0;eq<3;eq++)for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)for(let c=1;c<=6;c++){
      change({eq,a,b,c})
      const counts=[[a,2*c,2*b,3*c],[2*a,c,2*b,3*c],[a,c,2*b,c]][eq]
      const table=document.querySelector('.atlasTally')
      const arr=[...table.querySelectorAll('b')].map(x=>Number(x.textContent))
      const equals=table.querySelectorAll('[data-equal=yes]').length
      const num=+(counts[0]===counts[1])+ +(counts[2]===counts[3])
      if(arr.join(',')!==counts.join(',')||num!==equals||table.hidden)failed.push([eq,a,b,c,arr,counts,equals,num])
      if(num===2)balanced++
      total++
    }
    return {total,balanced,failed:failed.slice(0,3)}
  })
  console.log(results)
  assert.equal(results.total,648);assert.deepEqual(results.failed,[]);assert.deepEqual(errors,[])
 }finally{await b.close()}
})()

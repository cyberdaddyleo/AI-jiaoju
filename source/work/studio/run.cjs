const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=f=>url.pathToFileURL(path.resolve(f)).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:+process.env.W||1440,height:+process.env.H||900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,358)));p.on('console',m=>{if(['warning','error'].includes(m.type()))console.log('console',m.text().slice(0,182))});
p.setDefaultTimeout(3500);await p.goto(file(process.env.HTML||'test.html'))

p.on('request',r=>{if(/^http/.test(r.url()))console.log('NETWORK',r.url().slice(0,50))})
const ready=f=>f.waitForFunction(()=>window.StudyRoom?.active()?.ready)
for(const k of process.argv.slice(2)){
 await p.evaluate(k=>campus.enter(k),k);let f=p.frame({name:k});await ready(f)
 let quick=!!process.env.QUICK
 let result=await f.evaluate(async ({k,quick})=>{
 let a={n:0,demo:0,board:0,orbit:0,unit:0,vote:0,falls:[],bad:[],ms:0},begin=performance.now(),group=library()
 const seen=new Set()
 for(const item of group){
 const kind=item.reason?'reason':item.unit?'unit':'demo'
 if(quick&&seen.has(kind)&&kind!=='demo')continue;seen.add(kind)
 try{
 go(item.id)
 let world=document.querySelector('.vWorld')
 const status=await new Promise(res=>{
 if(world.dataset.ready==='true')res('done')
 else{let mo=new MutationObserver(()=>{if(world.dataset.ready==='true'){mo.disconnect();clearTimeout(tid);res('done')}}),tid=setTimeout(()=>{mo.disconnect();res('timeout')},3500)
 mo.observe(world,{attributes:true})}})
 if(status!=='done')throw Error('3d load failed')
 const ctrl=StudyRoom.active(),stats=ctrl.info(),spin=world.querySelector('[data-ui=spin]')
 const shelf=document.querySelector('.rail').getBoundingClientRect()
 const main=document.querySelector('main.uMain').getBoundingClientRect()
 if(innerWidth>=960&&(shelf.width<150||shelf.right>main.left+.8||shelf.left<-.5))throw Error('rail overlap')
 if(document.querySelector('.uModes,[data-ui=normal],[data-ui=model3]'))throw Error('old mode switch')
 if(world.dataset.orbit!==String(stats.rotatable)||!!spin!==stats.rotatable)throw Error('camera control')
 if(!spin&&/拖动旋转|旋转到背面|切回光路图|见原演示|旋转赏景|左右拖动卡片/.test(world.textContent))throw Error('bad hint')
 if(spin){
   a.orbit++
   if(kind==='demo'?!['bio','chem','geo'].includes(k):!['math','chem','geo','bio'].includes(k))throw Error('unexpected orbit')
 }else{
   ctrl.command('spin')
   world.querySelector('canvas').dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight'}))
   if(Math.abs(stats.azimuth-ctrl.info().azimuth)>.00001)throw Error('keyboard rotated fixed lesson')
 }
 if(kind==='unit')a.unit++
 if(kind==='reason')a.vote++
 if(kind==='demo'){
 a.demo++
 if(world.dataset.kind!=='model')a.falls.push(item.id)
 await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
 let info=StudyRoom.active().info()
 if(!info.triangles||!Number.isFinite(info.azimuth))throw Error('missing geometry')
 if(item.presets.length>1){change({...item.presets.at(-1)[1]})}
 const foot=document.querySelector('.uDock')
 if(foot.scrollWidth>foot.clientWidth+2)throw Error('dock clipped '+foot.scrollWidth+'/'+foot.clientWidth)
 const a1=world.querySelector('.vTools').getBoundingClientRect(),a2=world.querySelector('.vActions').getBoundingClientRect()
 if(a2.width&&a1.right>a2.left+1&&a1.top<a2.bottom-2&&a2.top<a1.bottom-2)throw Error('tool overlap')
 
 }else{a.board++;if(world.dataset.kind!=='card')throw Error('3D board missing')}
 if(item.id!==m.id)throw Error('lesson selection mismatch')
 if(!LessonQuiz.fixed()?.length)throw Error('missing quiz')
 if(!document.querySelector('.uDock'))throw Error('missing dock')
 if(!document.querySelector('.uHead h1').textContent.includes(item.readingSet?.title||item.name))throw Error('wrong title')
 if(document.documentElement.scrollWidth>innerWidth+2)throw Error('overflow')
 a.n++
 }catch(e){a.bad.push(item.id+' '+e.stack.slice(0,288));if(a.bad.length>=12)break}
 }
 a.ms=Math.round(performance.now()-begin);return a},{k,quick})
 console.log(k,JSON.stringify(result))
 if(result.bad.length||result.falls.length)process.exitCode=1
}
}finally{await b.close()}})()


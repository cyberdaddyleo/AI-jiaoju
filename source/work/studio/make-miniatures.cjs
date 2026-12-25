/** Offline thumbnail pass. Builds a non-shipping temporary page with a scoped
 * renderer callback, and writes only the illustrated WebP data to art/.
 * POSTER=1 stores language sets and their projected click targets for
 * classrooms where GPU rendering is disabled by the administrator. */
const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),exec=require('child_process').execFileSync
const posters=!!process.env.POSTER
const root=__dirname,drills=!!process.env.PRACTICE,folder=path.join(root,'art',posters?'sceneprints':drills?'examples':'mini')
const text=n=>fs.readFileSync(path.join(root,n),'utf8')
const getUrl=f=>url.pathToFileURL(path.resolve(f)).href
async function render(k,b){
 const group={zh:'human',math:'human',en:'human',phy:'physical',chem:'physical',geo:'life',bio:'life'}[k]
 const code=text('src/engine.js').replaceAll('__GROUP__',group).replace('live=true;update();findFit()',`window.captureObject=(name)=>{
   const w=area.clientWidth,h=area.clientHeight;
   const parts=[];let cell,original;
   if(name){
    for(const a of root.children){
     a.traverse(x=>{if(x.isMesh){parts.push([x,x.visible]);x.visible=name===x.name;if(x.visible)cell=x}})
    }
    if(!cell)throw Error('part '+name)
   }
   // Multiple instances of the same organelle share a single draw call.
   // Frame one actual structure for the inspector, without its neighbours.
   const crop={pPart9:[1.011,-1.192,.277],pPart6:[-1.29,-.952,.48],pPart2:[1.194,-.765,.565],aPart2:[.05,-1.184,.48],aPart6:[1.11,-.063,.314]}[name]
   if(crop){
    const [u,v,r]=crop,valid=[],g=original=cell.geometry,pos=g.attributes.position,idx=g.index.array
    const included=i=>(pos.getX(i)-u)**2+(pos.getY(i)-v)**2<r*r
    for(let i=0;i<idx.length;i+=3)if(included(idx[i])&&included(idx[i+1])&&included(idx[i+2]))valid.push(idx[i],idx[i+1],idx[i+2])
    if(valid.length<20)throw Error('Missing close-up '+name)
    const temp=new T.BufferGeometry();temp.setIndex(valid)
    for(const a in g.attributes)temp.setAttribute(a,g.attributes[a])
    const isolated=temp.toNonIndexed();temp.dispose()
    cell.geometry=isolated
   }
   const cam=camera.clone()
   if(name){
     const bounds=new T.Box3().setFromObject(cell),to=bounds.getCenter(new T.Vector3()),d=bounds.getSize(new T.Vector3()).length()*.56
     cam.position.copy(to).add(new T.Vector3(-.07,name==="pPart6"?-1.05:-.75,1).normalize().multiplyScalar(13))
     cam.lookAt(to);cam.left=-d*w/h;cam.right=d*w/h;cam.top=d;cam.bottom=-d;cam.updateProjectionMatrix()
   }
   renderer.render(scene,cam)
   window.pinPoints=labels.map(o=>{
    const p=o.getWorldPosition(new T.Vector3()).project(cam)
    return [(p.x+1)*can.width/2,(1-p.y)*can.height/2]
   })
   const copy=document.createElement('canvas');copy.width=can.width;copy.height=can.height;
   const ctx=copy.getContext('2d',{willReadFrequently:true});ctx.drawImage(can,0,0)
   if(original){cell.geometry.dispose();cell.geometry=original}
   for(const [a,v] of parts)a.visible=v
   return copy
  };live=true;update();findFit()`)
 const temp='qa/mini.engine.js',inc='qa/mini.source.js',file='qa/mini.html'
 const neutral=k==='en'?code.replace('subject:sub,id:mod.id,','quietSigns:true,subject:sub,id:mod.id,'):code
 if(k==='en'&&neutral===code)throw Error('Missing listening scene flag')
 fs.writeFileSync(temp,neutral.replaceAll("from './","from '../src/"))
 fs.writeFileSync(inc,text('src/studio.js').replace("from './engine.js'","from './mini.engine.js'").replaceAll("from './","from '../src/").replace('../src/mini.engine.js','./mini.engine.js'))
 const js=exec(process.env.ESBUILD||'./node_modules/.bin/esbuild',[inc,'--bundle','--format=iife','--target=es2020','--minify','--log-level=error'],{maxBuffer:4000000}).toString()
 const html=text('qa/'+k+'.html').replace(/<script data-studio id="stage3">[\s\S]*?<\/script>/,()=>'<script data-studio id="stage3">'+js+'</script>')
 fs.writeFileSync(file,html)
 const p=await b.newPage({offline:true,viewport:posters?{width:1570,height:1050}:{width:1190,height:756},deviceScaleFactor:posters?1.65:1,...(posters?{reducedMotion:'reduce'}:{})})
 p.on('pageerror',e=>console.log('ERR',String(e).slice(0,160)))
 await p.goto(getUrl(file))
 await p.waitForFunction(()=>window.captureObject&&StudyRoom.active()?.ready,null,{timeout:8000})
 const data=await p.evaluate(async ({k,drills,posters})=>{
  const mini={}
  function snap(id,part){
   const src=captureObject(part)
   const w=src.width,h=src.height,d=src.getContext('2d').getImageData(0,0,w,h).data
   let l=w,t=h,r=0,b=0
   for(let y=0;y<h;y+=2)for(let x=0;x<w;x+=2){
    if(d[(y*w+x)*4+3]<54)continue
    l=Math.min(x,l);t=Math.min(y,t);r=Math.max(x,r);b=Math.max(y,b)
   }
   if(r<=l||b<=t)throw Error(id+' empty')
   const out=document.createElement('canvas'),scale=Math.min(1.05,(posters?1072:part?520:drills?131:160)/Math.max(r-l,b-t))
   out.width=Math.ceil((r-l+6)*scale);out.height=Math.ceil((b-t+6)*scale)
   let ctx=out.getContext('2d');ctx.imageSmoothingQuality='high'
   ctx.drawImage(src,l-3,t-3,r-l+6,b-t+6,0,0,out.width,out.height)
   if(posters){
    const pins=pinPoints.map(([x,y])=>[+((x-l+3)/(r-l+6)).toFixed(5),+((y-t+3)/(b-t+6)).toFixed(5)])
    const item=library().find(x=>x.id===id)
    if(pins.length!==(k==='en'?2:item.readingSet.pins.length))throw Error('Missing targets '+id)
    mini[id]={pins,w:out.width,h:out.height,src:out.toDataURL('image/webp',.825)}
   }else mini[id]=out.toDataURL('image/webp',part?.93:drills?.82:.86)
  }
  for(const a of library().filter(x=>!!(x.reason||x.unit)===drills)){
   go(a.id)
   let waited=0
   while(!StudyRoom.active()?.ready){await new Promise(r=>setTimeout(r,13));if(++waited>375)throw Error(a.id)}
   if(drills&&!document.querySelector('.vWorld.folio'))throw Error('Exercise missing '+a.id)
   if(!drills)await new Promise(requestAnimationFrame);snap(a.id)
   if(k==='bio'&&a.id==='cellMap'){
    for(let j=0;j<2;j++){
     change({type:j})
     for(let i=0;i<(j?7:10);i++){let sub=(j?'a':'p')+'Part'+i;snap(sub,sub)}
    }
   }
  }
  return mini
 },{k,drills,posters})
 fs.writeFileSync(path.join(folder,k+'.json'),JSON.stringify(data))
 console.log(k,Object.keys(data).length,JSON.stringify(data).length)
 await p.close()
 for(const f of [temp,inc,file])fs.unlinkSync(f)
}
;(async()=>{
 fs.mkdirSync(folder,{recursive:true})
 const b=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']})
 try{
  const keys=process.argv.length>2?process.argv.slice(2):posters?['en','zh']:['bio','geo','phy','math','en','zh','chem']
  for(const k of keys){
   if(posters&&(drills||!['en','zh'].includes(k)))throw Error('POSTER applies to en and zh scenes')
   await render(k,b)
  }
 }finally{await b.close()}
})()

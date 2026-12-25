// Verify the actual exported meshes and their poses against all 180 clips.
// This test is local. It neither plays nor downloads anything.
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const read=p=>JSON.parse(fs.readFileSync(path.join(__dirname,'human',p+'.json')))
;(async()=>{
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')).href)
 const T=require('three')
 const {speak}=await import('data:text/javascript;base64,'+fs.readFileSync(path.join(__dirname,'human/speakers.js')).toString('base64'))
 const radar=read('cadence'),loader=new GLTFLoader()
 const calm={matches:false}
 globalThis.matchMedia=()=>calm
 let lines=0,frames=0
 for(const [id,sequence] of Object.entries(radar.lines)){
  const bytes=fs.readFileSync(path.resolve(__dirname,'human/'+id+'.glb'))
  const {scene}=await loader.parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'')
  const model={id,dialog:{voice:read('voices/'+id).map((v,i)=>({...v,rate:radar.rate,level:sequence[i]}))}}
  let play=null
  const area={closest:()=>({reader:{playhead:()=>play}})}
  const rig=speak(T,scene,area,model)
  function by(role){
   let result={}
   for(const part of ['head','eyes','smile','voice','arm','hand']){
    const name=id+'_'+role+'_'+part
    result[part]=scene.getObjectByName(name)
    assert(result[part]?.isMesh,name)
   }
   assert.equal(result.hand.parent,result.arm)
   assert.equal(result.eyes.parent,result.head)
   assert.equal(result.voice.parent,result.head)
   result.home=result.head.quaternion.clone()
   return result
  }
  const sides=['host','guest'].map(by)
  assert(!rig.running())
  for(const [i,clip] of model.dialog.voice.entries()){
   const active=sides[i%2],other=sides[1-i%2]
   const track=Buffer.from(clip.level,'base64')
   assert(Math.abs(track.length/clip.rate-clip.ms*.001)<.144,id)
   let open=0,closed=0,nod=false,bend=false,first
   for(const [j,value] of track.entries()){
    play=[i,(j+.5)/clip.rate];rig.tick()
    assert(!other.voice.visible&&other.smile.visible,id+' other speaker')
    assert.notEqual(active.smile.visible,active.voice.visible)
    assert.equal(active.voice.visible,value/255>.054)
    if(active.voice.visible){open++;if(!first)first=play}else closed++
    if(active.head.quaternion.angleTo(active.home)>.03)nod=true
    if(Math.abs(active.hand.rotation.x)>.06)bend=true
    frames++
   }
   assert(closed>0&&open>0&&bend&&nod,id+' line '+i)
   play=first;rig.tick();assert(rig.running()&&active.voice.visible)
   calm.matches=true;rig.tick();assert(!rig.running()&&!active.voice.visible)
   calm.matches=false;rig.tick();assert(active.voice.visible)
   play=null;rig.tick()
   for(const role of sides){
    assert(!role.voice.visible&&role.smile.visible)
    assert.equal(Math.abs(role.hand.rotation.x),0)
    assert(role.head.quaternion.angleTo(role.home)<.001)
   }
   lines++
  }
 }
 assert.equal(lines,180)
 console.log('PASS',lines,'lines,',Object.keys(radar.lines).length*2,'actors,',frames,'samples. Role alternation, seeks, speech rests and reduced motion.')
})()

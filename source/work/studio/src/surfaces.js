// One shared studio rig. Silky highlights are evaluated analytically, so the
// lessons need neither an external HDR file nor a full-screen post-process.
const protectedShaders=new Set(['cellMap','waterCell','globe','coord','localTime','seasons','sunIncline','datelineFlight','waterBalance','rainBudget','rainSlope','snowLine'])
export function studio(T,renderer,scene,root,key,hem,rim,subject,id,card,example){
 const specialty=protectedShaders.has(id),instrument=subject==='phy'||subject==='chem',paper=subject==='zh'||subject==='en'
 const still=paper&&!card
 const display=!card&&('front seaBreeze discharge climate cyclone plates flood meander profile chinaSteps contour sunHeight scaleMap mapTravel farmChoice farmProfit rent age depRatio population urbanization pea independent mitosis meiosis cellRatio strandRatio diffusionFlux carrierSat digestion nephronRoutes breath ventilation heartVolume bloodLoop stimulus reflex retinalFocus pyramid trophicLoss alleles heterozygote enzymeLoad feedbackLoop leafCarbon lightBalance seedling seedRate deer speciesCurve predatorCycle growthRate carbon'.split(' ').includes(id))
 const shadeObjects=example||still||display||subject==='math'&&!card||instrument&&!card&&!['gravity','molecule','emTravel','sound','standing','acSin','superpose','medium','beatsAir','waveSpeed'].includes(id)||(!card&&['lever','web','bloodLoop','heartVolume','seedling','flowerFruit','stoma','nephronRoutes','scopeArea','cellMap','waterCell'].includes(id))
 const seen=new WeakSet()
 function finish(mat){
  if(!mat?.isMeshStandardMaterial||seen.has(mat)||mat.map||specialty)return mat
  seen.add(mat)
  if(mat.roughness>.55)mat.roughness=paper?.623:.49
  if(mat.metalness>.18)mat.roughness=Math.max(.21,mat.roughness*.892)
  mat.onBeforeCompile=shader=>{
   shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
     vec3 air=normalize(vViewPosition);
     vec3 reflected=reflect(-air,normal);
     float velvet=1.-max(0.,dot(air,normal));
     float gloss=1.-clamp(roughnessFactor,0.,1.);
     float rimlight=velvet*velvet*(.037+.12*gloss);
     float softbox=pow(max(0.,dot(reflected,normalize(vec3(-.61,.621,.577)))),18.);
     float strip=pow(max(0.,dot(reflected,normalize(vec3(.81,.31,.419)))),62.);
     float sliver=smoothstep(.94,.986,1.-abs(reflected.x+.574))*max(0.,reflected.z)*smoothstep(-.65,.1,reflected.y);
     vec3 gleam=vec3(.94,.972,1.)*(.24*softbox+.23*strip+.098*sliver);
     outgoingLight+=(gloss*gloss)*gleam+rimlight*vec3(.628,.776,.95);
     #ifdef USE_TRANSMISSION
     #else
      if(opacity<.86){
        diffuseColor.a=min(1.,diffuseColor.a*(1.+1.665*velvet*velvet)+min(.175,sliver*.097));
        outgoingLight+=.32*velvet*velvet*vec3(.59,.86,1.);
      }
     #endif
     #include <opaque_fragment>`)
  }
  mat.customProgramCacheKey=()=> 'classroom-satin'
  return mat
 }
 renderer.shadowMap.enabled=shadeObjects
 renderer.shadowMap.type=T.PCFShadowMap
 if(card){
   hem.intensity=1.52;key.intensity=1.72;rim.intensity=1.18;scene.environmentIntensity=.32
 }else if(still||display){
   hem.intensity=1.29;key.intensity=2.45;rim.intensity=1.45;scene.environmentIntensity=.325
   key.position.set(-4.94,7.64,4.95);rim.position.set(2.76,4.33,-6.5)
   key.color.set(0xfff4dd);hem.color.set(0xf7fcff);hem.groundColor.set(0xd9e5ff)
   if(['night','bird','paperBoat'].includes(id)){
    hem.intensity=.89;hem.color.set(0xb8dbff);hem.groundColor.set(0x93b0cf)
    key.color.set(id==='paperBoat'?0xd7e5f9:0x9fcafa);key.intensity=1.53
    rim.color.set(0xc7e6ff);rim.intensity=2.05;scene.environmentIntensity=.178
   }
   if(['mountain','tower','towerYue','punct'].includes(id)){
    key.color.set(0xffe4b8);rim.color.set(0xffd994);key.position.set(-3.776,4.61,5.44)
   }
 }else if(subject==='math'){
   hem.intensity=1.336;key.intensity=2.32;rim.intensity=1.64;scene.environmentIntensity=.352
   key.position.set(-3.668,5.753,7.737);rim.position.set(3.9,5.61,-4.77)
   key.color.set(0xfffcf1);hem.color.set(0xffffff);hem.groundColor.set(0xd5eaff)
 }else if(instrument){
   hem.intensity=1.225;key.intensity=2.42;rim.intensity=1.46;scene.environmentIntensity=.335
   key.position.set(-5.711,7.19,5.13);rim.position.set(3.2,2.66,-4.26)
 }else if(!specialty){
   hem.intensity=1.313;key.intensity=2.168;rim.intensity=1.345;scene.environmentIntensity=.31
 }else if(id==='cellMap'||id==='waterCell'){
   hem.intensity=1.43;key.position.set(-4.5,5.84,7.1);key.intensity=2.19;rim.intensity=1.37
   scene.environmentIntensity=.334
 }
 const configure=()=>{
  root.traverse(o=>{
   if(!o.isMesh||o.userData.template||o.userData.noFit)return
   const mats=Array.isArray(o.material)?o.material:[o.material]
   for(const m of mats)finish(m)
   if(shadeObjects&&mats.every(m=>m?.isMeshStandardMaterial&&!m.transparent))o.receiveShadow=o.castShadow=true
  })
  if(!shadeObjects)return
  const bound=new T.Box3().setFromObject(root),target=bound.getCenter(new T.Vector3())
  const r=Math.max(.7,.548*bound.getSize(new T.Vector3()).length())
  const edge=innerWidth<720?768:instrument?1024:1536
  key.shadow.mapSize.set(edge,edge)
  key.target.position.copy(target)
  key.position.normalize().multiplyScalar(r*3).add(target)
  scene.add(key.target)
  Object.assign(key.shadow.camera,{near:.05,far:r*6,left:-r,right:r,top:r,bottom:-r})
  key.shadow.camera.updateProjectionMatrix();key.castShadow=true
  key.shadow.intensity=still?.64:subject==='math'?.78:instrument?.693:.506;key.shadow.bias=-.00036;key.shadow.normalBias=.0048*r
  key.shadow.radius=2.89;key.shadow.autoUpdate=!still;key.shadow.needsUpdate=true
 }
 return {configure,finish,dispose(){if(shadeObjects)key.shadow.dispose()}}
}

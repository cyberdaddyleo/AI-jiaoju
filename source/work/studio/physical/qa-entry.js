import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {create} from './scenes.js';
window.phTest=async(subject,modelList,data,shots)=>{
 const gltf=new GLTFLoader(),models=[];
 const canvas=document.createElement('canvas');let renderer,scene,camera,dom;
 if(shots){renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});renderer.setSize(376,262);renderer.setClearColor(0xf0f7ff);scene=new T.Scene();camera=new T.OrthographicCamera(-1,1,1,-1,.001,1000);let k=new T.DirectionalLight(0xfff8ee,1.96),r=new T.DirectionalLight(0xe6f6ff,1.18);k.position.set(-4,7,4);r.position.set(3,2,-3);scene.add(new T.HemisphereLight(0xfffbf8,0xd5e4ff,1.87),k,r);dom=document.createElement('div');dom.style='position:absolute;left:0;top:0;background:white;z-index:99999;width:1504px;display:grid;grid-template-columns:repeat(4,1fr);gap:2px';document.body.replaceChildren(dom);}
 for(const m of modelList){
  const id=m.id,root=new T.Group(),p=m.presets[0][1],fail=[],modes=[...m.presets.map(x=>x[1])];
  for(let direction of [0,1])modes.push(Object.fromEntries(m.params.map(q=>[q.key,q.options?q.options.at(-direction)?.[0]:(direction?q.max:q.min)])))
  let total=0,calls=0,maxtris=0,fitDiff=1;
  try{
   const api=await create({T,subject,id,m,p,base:{},root,load:async name=>(await gltf.parseAsync(Uint8Array.from(atob(data[name]),v=>v.charCodeAt(0)).buffer,'')).scene,label:(s,pos,{parent})=>{let o=new T.Object3D();o.position.set(...pos);o.element={textContent:s};parent.add(o);return o},refresh(){},params(){},focus(){}});
   if(!api)throw Error('missing '+id)
   let ref=0,drawn=false;
   for(let state of modes){
     let max=m.duration?.(state)||0;
     for(let t of max?[0,max*.5,max]:[0]){
       total++;api.update(state,t,true);root.updateMatrixWorld(true);
       let bb=new T.Box3(),count=0,tris=0;
       root.traverseVisible(o=>{if(!o.isMesh)return;count++;
         if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();
         bb.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld));tris+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3
       });let size=bb.getSize(new T.Vector3());
       if(!Number.isFinite(size.length())||size.length()<.07)throw Error("bad geometry "+JSON.stringify(state)+JSON.stringify(bb));
       calls=Math.max(calls,count);maxtris=Math.max(maxtris,tris);
       if(!ref)ref=size.length();else fitDiff=Math.max(fitDiff,size.length()/ref);
       if(shots&&!drawn){drawn=true;scene.add(root);const center=bb.getCenter(new T.Vector3());camera.position.set(...(api.view||[.4,.3,1])).normalize().multiplyScalar(10*size.length()).add(center);camera.lookAt(center);camera.updateMatrixWorld(true);
        const bx=new T.Box3(),v=new T.Vector3(),mat=new T.Matrix4();
        root.traverseVisible(o=>{if(o.isMesh){
          mat.multiplyMatrices(camera.matrixWorldInverse,o.matrixWorld);const pos=o.geometry.attributes.position;
          for(let j=0;j<pos.count;j++)bx.expandByPoint(v.fromBufferAttribute(pos,j).applyMatrix4(mat))
        }});
        let h=Math.max(Math.abs(bx.max.x)/1.436,Math.abs(bx.min.x)/1.436,Math.abs(bx.max.y),Math.abs(bx.min.y))*1.11*(api.fit||1);
        camera.top=h;camera.right=h*1.436;camera.left=-camera.right;camera.bottom=-camera.top;camera.updateProjectionMatrix();renderer.render(scene,camera);
        let d=document.createElement('div');d.style="position:relative;";let img=document.createElement('img');img.src=canvas.toDataURL();d.append(img);let nm=document.createElement("span");nm.innerText=id;nm.style="position:absolute;left:2px;top:2px;color:#003;font:11px sans-serif";d.append(nm);dom.append(d);scene.remove(root)
       }
     }
   }
   for(let item of api.actions||[]){item.run();api.update(p,0,true)}
   api.dispose?.()
  }catch(err){fail.push(err.stack?.slice(0,360))}
  models.push({id,total,fail,calls,maxtris:Math.round(maxtris),fit:+fitDiff.toFixed(2)})
 }
 return models
}


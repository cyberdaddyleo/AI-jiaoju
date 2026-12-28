// Local interactive exhibits. World coordinates are Y-up. The field notebook is a
// mesh only where the coordinates themselves are selectable quantitative data.
const {sin,cos,min,max,PI,sqrt,abs}=Math
const clamp=(x,a=0,b=1)=>max(a,min(b,x))
export const ink='#173752',sea='#037d71',blue='#2169cc',orange='#c35a19'
export const fmt=(x,n=2)=>Number(x.toFixed(n)).toString()
const loaded=new WeakMap()
async function pieces(load,key){
  if(!loaded.has(load))loaded.set(load,new Map())
  const shelf=loaded.get(load)
  if(!shelf.has(key)){
    const request=load(key+'.glb').then(group=>{
      const items={}
      group.traverse(item=>{
        if(!item.isMesh)return
        items[item.name.slice(key.length+1)]=item.geometry
        item.material.dispose()
      })
      return items
    })
    shelf.set(key,request)
    request.catch(()=>shelf.delete(key))
  }
  return shelf.get(key)
}
export async function casework(c,kit=''){
 const {root,T,load,label}=c
 const parts=Object.assign({},...await Promise.all(kit.split(' ').filter(Boolean).map(key=>pieces(load,key))))
 const add=(ob,parent=root)=>{parent.add(ob);return ob}
 const group=(x=0,y=0,z=0,parent)=>{const g=add(new T.Group(),parent);g.position.set(x,y,z);return g}
 const vec=(...v)=>new T.Vector3(...v)
 const mat=(color,o)=>new T.MeshStandardMaterial({color,roughness:.42,metalness:.025,...o})
 const mesh=(shape,col,x,y,z,parent,o)=>{
   const item=new T.Mesh(shape,mat(col,o));item.position.set(x,y,z);return add(item,parent)
 }
 function piece(name,x=0,y=0,z=0,size=1,turn=0,parent){
   if(!parts[name])throw new Error('展品缺少组件 '+kit+'/'+name)
   const item=mesh(parts[name],0xffffff,x,y,z,parent,{roughness:.534,vertexColors:true})
   item.name=name
   const tags=kit.split(' ')
   item.material.userData.kind= /^(carp|medusa|polliwog|frog|lizard|bee|butterfly|crab|biconcave|synapse|nucleus|slipper|bacterium)/.test(name)?'pearl':/^(penguin|swallow|wildcat|cat|terrier|bat|leopard|rabbit|fox|hawk|deer|mouse|owl)/.test(name)?'coat':/^(pine|leaf|grass|flower|pollen|stoma|bloom|birch|herb|sprout|tree|buds|twig|root|blade|row|foliage)/.test(name)?'wax':tags.some(x=>/^(organs|sensory|thorax|pathway|vision|botany|botanicals|histology|pondlife|organelle|wetlands|tissues)$/.test(x))?'resin':tags.some(x=>/^(habitat|reserve|bugs|wildlife|herbs)$/.test(x))?'wax':'enamel'
   item.material.roughness=({pearl:.289,coat:.453,resin:.363,wax:.411,enamel:.454})[item.material.userData.kind]||.424
   item.rotation.y=turn
   if(typeof size==='number')item.scale.setScalar(size);else item.scale.set(...size)
   return item
 }
 function series(name,capacity,parent){
   if(!parts[name])throw new Error(kit+' / '+name)
   const batch=add(new T.InstancedMesh(parts[name],mat(0xffffff,{vertexColors:true}),capacity),parent)
   batch.name=name;batch.count=0;batch.frustumCulled=false
   const dummy=new T.Object3D()
   batch.addPart=(x,y,z,size=1,yaw=0)=>{
      if(batch.count>=capacity)throw new Error('标本数量超过展示上限')
      dummy.position.set(x,y,z);dummy.scale.setScalar(size);dummy.rotation.set(0,yaw,0);dummy.updateMatrix()
      batch.setMatrixAt(batch.count++,dummy.matrix)
   }
   batch.build=()=>{batch.instanceMatrix.needsUpdate=true;batch.boundingSphere=batch.boundingBox=null;batch.visible=batch.count>0}
   return batch
 }
 const simple=new Map()
 const geom=(k,fn)=>{if(!simple.has(k))simple.set(k,fn());return simple.get(k)}
 const box=(w,h,d,col,x=0,y=0,z=0,parent,ops={})=>{
   const o=mesh(geom('box',()=>new T.BoxGeometry(1,1,1)),col,x,y,z,parent,ops)
   o.scale.set(w,h,d);return o
 }
 const ball=(r,col,x=0,y=0,z=0,parent,ops={})=>{
   const o=mesh(geom('round',()=>new T.SphereGeometry(1,28,17)),col,x,y,z,parent,ops)
   o.scale.setScalar(r);return o
 }
 const pin=(txt,xyz,parent=root,color=sea,help)=>label(txt,xyz,{parent,color,...help})
 const change=(tag,txt,visible=true,xyz=null)=>{
   tag.visible=visible
   if(tag.element&&tag.element.textContent!==txt)tag.element.textContent=txt
   if(xyz)tag.position.fromArray(xyz)
 }
 const rod=(a,b,r,color,parent,op={})=>{
   const t=mesh(geom('stick',()=>new T.CylinderGeometry(1,1,1,18)),color,0,0,0,parent,op)
   t.scale.set(r,1,r);return segment(t,a,b)
 }
 const segment=(o,a,b)=>{
   const va=vec(...a),vb=vec(...b)
   o.position.copy(va).lerp(vb,.5);o.scale.y=max(.0001,va.distanceTo(vb))
   o.quaternion.setFromUnitVectors(vec(0,1,0),vb.sub(va).normalize())
   return o
 }
 const tube=(coords,r,col,parent,options={},n=40)=>{
   const spline=new T.CatmullRomCurve3(coords.map(p=>vec(...p)))
   return mesh(new T.TubeGeometry(spline,n,r,10,false),col,0,0,0,parent,options)
 }
 function vector(a,b,col,parent,r=.027){
   const g=group(0,0,0,parent),tip=mesh(geom('cone',()=>new T.ConeGeometry(1,1,24)),col,0,0,0,g),shaft=rod(a,b,r,col,g)
   const place=(a,b)=>{
     const va=vec(...a),vb=vec(...b),len=va.distanceTo(vb),w=min(.47,len?6*r/len:.5),k=vb.clone().lerp(va,w)
     segment(tip,k.toArray(),b);tip.scale.x=tip.scale.z=r*2.667
     segment(shaft,a,k.toArray());g.visible=len>.001
   }
   place(a,b);return Object.assign(g,{set:place})
 }
 function cursor(obj,fn){
    const action=point=>fn(obj.worldToLocal(point.clone()))
    obj.userData.pick=(_,hit)=>hit&&action(hit.point)
    obj.userData.drag=()=>{
      obj.updateWorldMatrix(true,false)
      const plane=new T.Plane().setFromNormalAndCoplanarPoint(obj.getWorldDirection(vec()),obj.getWorldPosition(vec()))
      const temp=vec()
      return ray=>{if(ray.intersectPlane(plane,temp))action(temp)}
    }
    obj.userData.cursor='ew-resize'
    return obj
 }
 function imageSurface(w,h,x,y,z,parent,width=1040){
   const canvas=document.createElement('canvas');canvas.width=width;canvas.height=Math.round(width*h/w)
   const ctx=canvas.getContext('2d'),tex=new T.CanvasTexture(canvas)
   tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
   const face=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex,transparent:true,alphaTest:.02,toneMapped:false}))
   face.position.set(x,y,z);add(face,parent)
   face.renderOrder=3
   const sx=width/w,sy=canvas.height/h
   const paint=fn=>{
     ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,width,canvas.height)
     ctx.setTransform(sx,0,0,sy,width/2,canvas.height/2)
     const text=(s,x,y,size,color=ink,align='center',weight=600,limit=w)=>{
       ctx.save();ctx.fillStyle=color;ctx.textAlign=align;ctx.textBaseline='middle'
       ctx.scale(.01,.01);ctx.font=weight+' '+size*100+'px -apple-system, "PingFang SC", "Microsoft YaHei", Arial, sans-serif'
       ctx.fillText(s,x*100,-y*100,limit*100);ctx.restore()
     }
     const line=(a,b,col=ink,r=.012)=>{ctx.beginPath();ctx.moveTo(a[0],-a[1]);ctx.lineTo(b[0],-b[1]);ctx.lineWidth=r;ctx.strokeStyle=col;ctx.stroke()}
     const rect=(x,y,w,h,r,c)=>{ctx.fillStyle=c;ctx.beginPath();ctx.roundRect(x-w/2,-y-h/2,w,h,r);ctx.fill()}
     ctx.save();fn({text,line,rect,ctx});ctx.restore();tex.needsUpdate=true
   }
   return {paint,face}
 }
 return {piece,series,box,ball,rod,segment,vector,tube,mesh,group,vec,add,pin,change,cursor,imageSurface}
}

// A live readout that shares the same sampled function as its model. Only the
// cursor moves on animation frames. Rasterisation is limited to new datasets.
export function chart(c,b,options={}){
 const {T}=c,{group,mesh,box,pin,change,imageSurface,ball,rod,cursor}=b
 const {x=2.724,y=1.079,z=.034,w=3.97,h=3.16,tilt=.35,minX=0,maxX=100,select,
   color=sea,second=orange,third=blue,unit='',title='',intervals=4}=options
 const g=group(x,y,z,options.parent)
 g.rotation.x=-Math.atan(tilt)
 const hw=w/2,hh=h/2
 const left=-hw+.57,bottom=-hh+.56,right=hw-.256,top=hh-.674
 const W=right-left,H=top-bottom
 const X=u=>left+(u-minX)/(maxX-minX)*W
 const surround=b.piece('labSurround',0,0,0,[w/4,h/3.4,1],0,g)
 const rider=b.piece('labRider',0,hh+.013,.061,1,0,g)
 const {paint,face}=imageSurface(w,h,0,0,.011,g)
 let sig=null,low=0,high=100,series=[]
 const mark=box(.021,H,.007,0xff9e21,0,(bottom+top)/2,.026,g)
 const points=[color,second,...(options.third?[third]:[])].map((t,i)=>{
   const o=ball(.086,t,0,0,.09,g,{emissive:t,emissiveIntensity:.155})
   o.raycast=()=>{}
   const outline=ball(.097,0xffffff,0,0,.069,g)
   outline.raycast=()=>{}
   return [o,outline]
 })
 mark.raycast=()=>{}
 const status=pin('',[0,hh+.414,.124],g,ink)
 const Y=v=>bottom+clamp((v-low)/(high-low))*H
 function update(dataset,position,values,caption,show=true){
   if(dataset.key!==sig){
    sig=dataset.key
    low=dataset.min??0;high=max(dataset.max,low+.0001);series=dataset.lines
    const N=dataset.steps||102
    paint(({ctx,line,rect,text})=>{
      rect(0,0,w,h,.135,'#fcfeff')
      text(dataset.title||title,-hw+.189,hh-.289,.222,ink,'left',660,w-1.764)
      text(dataset.unit||unit,hw-.176,hh-.296,.16,'#496478','right',550,1.548)
      line([-hw+.157,hh-.491],[hw-.157,hh-.491],'#dbe7ec',.009)
      const zero=Y(0),steps=dataset.yTicks||[low,(low+high)*.5,high]
      for(const n of steps){
        line([left,Y(n)],[right,Y(n)],n===0?'#a2b9c6':'#ccdde6',.011)
        text(fmt(n,2),left-.092,Y(n),.158,'#446185','right',550,.416)
      }
      if(low<0&&!steps.includes(0))line([left,zero],[right,zero],'#759ca9',.009)
      for(let j=0;j<=intervals;j++){
        const xx=left+W*j/intervals
        line([xx,bottom],[xx,top],'#d7e4ed',.007)
        text(fmt(minX+(maxX-minX)*j/intervals,1),xx,bottom-.219,.162,'#456584','center',580,.452)
      }
      line([left,bottom],[right,bottom],'#89aabb',.016)
      line([left,bottom],[left,top],'#89aabb',.016)
      if(dataset.ref!=null&&dataset.ref>=low&&dataset.ref<=high){
        ctx.save();ctx.setLineDash([.062,.056])
        line([left,Y(dataset.ref)],[right,Y(dataset.ref)],orange,.016);ctx.restore()
      }
      const palette=[color,second,third]
      series.forEach((fn,j)=>{
        if(!fn)return
        const path=new Path2D()
        for(let i=0;i<=N;i++){
          const a=minX+i*(maxX-minX)/N,b=fn(a)
          if(!i)path.moveTo(X(a),-Y(b));else path.lineTo(X(a),-Y(b))
        }
        if(series.length===1&&!dataset.discrete){
          path.lineTo(right,-zero);path.lineTo(left,-zero);path.closePath()
          ctx.fillStyle=color+'16';ctx.fill(path)
        }
        ctx.beginPath()
        for(let i=0;i<=N;i++){
          const a=minX+i*(maxX-minX)/N,b=fn(a)
          if(!i)ctx.moveTo(X(a),-Y(b));else ctx.lineTo(X(a),-Y(b))
        }
        ctx.lineJoin='round';ctx.lineCap='round'
        ctx.lineWidth=.036;ctx.strokeStyle=palette[j];ctx.stroke()
        if(dataset.discrete)for(let i=0;i<=N;i++){
           const u=minX+i*(maxX-minX)/N
           ctx.fillStyle=palette[j];ctx.beginPath();ctx.arc(X(u),-Y(fn(u)),.057,0,PI*2);ctx.fill()
        }
      })
      if(dataset.legend)dataset.legend.forEach((name,i)=>{
        const x=(i-(dataset.legend.length-1)/2)*Math.min(1.625,w*.342)
        rect(x-.352,-hh+.122,.151,.038,.019,palette[i])
        text(name,x+.097,-hh+.129,.148,ink,'center',550,.713)
      })
      else if(dataset.footer)text(dataset.footer,.088,-hh+.126,.145,'#477080','center',550,w-.361)
    })
   }
   mark.position.x=rider.position.x=X(position);mark.visible=rider.visible=show
   points.forEach((group,j)=>group.forEach(o=>{
     o.visible=j<values.length
     if(o.visible){o.position.x=X(position);o.position.y=Y(values[j])}
   }))
   change(status,caption,show)
 }
 if(select){
   cursor(face,pt=>select(minX+clamp((pt.x-left)/W)*(maxX-minX)))
   for(const o of [surround,rider])Object.assign(o.userData,{pick:face.userData.pick,drag:face.userData.drag,cursor:face.userData.cursor})
 }
 return {update,face,mark,points,g,X,Y}
}

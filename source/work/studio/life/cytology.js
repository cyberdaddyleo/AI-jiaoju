import {casework,chart,fmt,sea,blue,ink,orange} from './cabinet.js'
const {abs,PI,ceil,max,min,cos,sin,round,floor}=Math
const row=(n,f)=>Array.from({length:n},(_,i)=>f(i))
export async function transport(c){
 const {on,id,apply,next,root,T}=c,carrier=id==='carrierSat'
 const b=await casework(c,'histology fieldMeter')
 const {piece,series,group,ball,pin,change,vector,rod,mesh,add,vec}=b
 const base=group(-2.222,.051,.091)
 const lipids=[]
 for(let sign of [-1,1]){
    const layer=series('lipid',64,base)
    if(sign<0)layer.rotation.x=PI
    for(let i=0;i<14;i++)for(let j=0;j<4;j++){
       const x=(i-6.5)*.261,z=(j-1.5)*.261
       if(carrier&&abs(x)<.507&&abs(z)<.501)continue
       layer.addPart(x,.031*sin(i*2.267+j*1.256),z,.974+.045*sin(i*3.97+j),j+i*2.197)
    }
    layer.build()
    lipids.push(layer)
 }
 const sugar=piece('glycan',-1.343,0,-.183,1.04,.687,base)
 const right=piece('glycan',1.429,0,-.365,.801,.145,base)
 const sides=carrier?[-1,1].map(q=>piece('port',q*.299,0,.166,1.149,q===1?PI:0,base)):[]
 const dots=row(31,i=>{
    const o=ball(.067,0xea8515,0,0,0,base,{emissive:0x983807,emissiveIntensity:.131})
    ball(.033/.067,0xffcc64,.394,.293,.411,o)
    return o
 })
 const arrows=carrier?[vector([.045,1.32,.825],[.045,-1.376,.816],sea,base,.027)]:[-1,1].map(k=>vector([k*.302,.89,.855],[k*.302,-.89,.855],k>0?orange:sea,base,.029))
 arrows.forEach((a,i)=>{
   a.traverse(o=>{if(o.isMesh){o.material.transparent=true;o.material.opacity=.774}})
 })
 const tracking=row(carrier?1:2,i=>ball(.093,i?0xffb437:0xf5730b,0,0,0,base,{emissive:0xff7c28,emissiveIntensity:.53}))
 const upper=pin('',[-.264,1.937,.06],base,blue),lower=pin('',[-.194,-1.871,.068],base,sea)
 const layerNote=pin(carrier?'载体蛋白':'磷脂双分子层',[-1.361,-.996,.062],base,ink)
 const alt=()=>next('k',carrier?1:.1)
 on([lipids,sugar,right],()=>next('a',carrier?2:1))
 on([sides,layerNote],alt)
 on([upper,dots],()=>next('a',carrier?2:1))
 on([arrows,lower,tracking],p=>apply({a:carrier?2:-p.a}))
 const plot=chart(c,b,{x:2.168,y:.102,tilt:.231,w:3.997,h:3.392,minX:carrier?0:-5,maxX:carrier?20:5,
    intervals:carrier?4:5,title:carrier?'运输速率':'净通量',unit:carrier?'外侧浓度':'浓度差',color:carrier?'#6f48be':sea,select:v=>apply({a:v})})
 let paused=matchMedia('(prefers-reduced-motion: reduce)').matches,now,phase=0
 function flow(dt){
    const {a,k}=now
    const v=carrier?k*a/(2+a):k*a
    phase+=dt
    for(let i=0;i<tracking.length;i++){
      const u=carrier?(phase*(.135+.048*v))%1:(phase*(.288+max(0,(i?-1:1)*v)*.044)+.139)%1
      const x=carrier?0:(i?.302:-.302)
      const y=(.5-u)*2.495*(i?-1:1)
      tracking[i].position.set(x,y,carrier?.142:.726)
      tracking[i].visible=!carrier||a>0
      if(carrier)for(let j=0;j<2;j++){
        sides[j].rotation.z=(j?1:-1)*.174*sin(u*PI*2)
        sides[j].position.x=(j?1:-1)*(.297+.104*sin(u*PI)**2)
      }
    }
 }
 return {view:[.033,.248,1],fit:1.093,extent:[[-4.115,-2.041,.125],[4.177,2.192,.129]],center:[0,.088,.033],
    hint:carrier?'点紫色载体调上限，点小球增加外侧浓度，拖动曲线核对速率':'点分子调浓度差，点箭头反向，拖动曲线观察双向移动',
    actions:[{name:carrier?'半最大速率':'动态平衡',run:()=>apply({a:carrier?2:0})},{name:paused?'播放示意':'暂停示意',run:btn=>{
       paused=!paused;btn.textContent=paused?'播放示意':'暂停示意';c.refresh()
    }}],
    update(p,t,s){
      now=p
      const {a,k}=p
      const fn=carrier?x=>k*x/(2+x):x=>x*k
      const v=fn(a)
      const top=carrier?ceil(a):round(10+1.771*a)
      const n=carrier?top+4:20
      dots.forEach((o,i)=>{
        const j=i<top?i:i-top
        o.visible=i<n
        const u=i<top?1:-1
        o.position.set((j%7-3)*.468+.13*sin(3.14*j),u*(.791+floor(j/7)*.344+.116*sin(i*2.61)),.18+.257*sin(2.14*i))
      })
      arrows.forEach((o,i)=>{
        o.visible=s&&(!carrier||a>0)
        const f=carrier?v/12:max(0,(i?-1:1)*v)/10
        const h=.848+.422*f
        const x=carrier?.699:i?.302:-.302
        const dir=i?-1:1
        o.set([x,h*dir,.81],[x,-h*dir,.81])
        o.children.forEach(part=>part.scale.x=part.scale.z=(part.geometry.type==='ConeGeometry'?2.69:1)*(.022+.047*f))
      })
      change(layerNote,carrier?'载体蛋白':'磷脂双分子层',s,carrier?[-1.313,-1.453,0]:[-1.112,-1.678,0])
      change(upper,carrier?'膜外浓度  '+a:'膜外   ·   浓度差 '+(a>0?'+':'')+a,s)
      change(lower,carrier?'膜内':'膜内   ·   '+(a===0?'动态平衡':a>0?'净移入':'净移出'),s,[.551,-1.871,.068])
      plot.update({key:k,min:carrier?0:-10,max:carrier?12:10,lines:[fn],ref:carrier?k:0,
       footer:carrier?'速率上限  '+k:'通透系数  '+k+'  ·  向内为正'},a,[v],(carrier?'运输速率  ':'净通量  ')+fmt(v,2),true)
      flow(0)
    },running:()=>!paused,tick(_,dt){if(!paused)flow(dt)}
  }
}

export async function chromosome(c){
 const {T,id,root,on,apply,next}=c
 const b=await casework(c,'histology fieldMeter')
 const {piece,series,group,ball,pin,change,vector,rod,mesh,add,vec,segment,imageSurface}=b
 const g=group(),letter='ATGC',names=['腺嘌呤','胸腺嘧啶','鸟嘌呤','胞嘧啶']
 const pigments=[0xf7ac24,0xdf4664,0x7e51cb,0x20a569]
 const rounded=(r,h,n=1)=>new T.CapsuleGeometry(r,h,5,16)
 const baseShape=[rounded(.068,.316),rounded(.068,.185)]
 const frame=group(0,0,0,g)
 const bases=group(0,0,0,g)
 const phosphate=series('helixUnit',40,frame)
 const y=i=>(i-9.5)*.198
 const locate=(i,j,u=1)=>[(j?1:-1)*.884*cos(.602*i*u),y(i),(j?-1:1)*.884*sin(.602*i*u)]
 const links=[0,1].map(k=>row(19,i=>rod(locate(i,k),locate(i+1,k),.063,k?0x0d8277:0x3276bf,frame)))
 const spacer=row(20,i=>{
   const cross=group(0,y(i),0,bases)
   const units=[0,1].map(j=>{
      const item=mesh(baseShape[0],pigments[j],0,0,0,cross)
      item.rotation.z=PI*.5
      const strut=rod([.59,0,0],[.884,0,0],.041,j?0x0e7c6c:0x206da4,cross)
      return {item,strut}
   })
   const h=row(3,j=>rod([0,0,0],[0,.1,0],.009,0x4d819a,cross))
   on(cross,()=>apply({a:(20-i)*5},'选中碱基对到顶端设为 G–C。模型取 20 对近似展示，标注按设定总对数精确计算。'))
   return {cross,units,h}
 })
 const letters=imageSurface(1.472,4.01,0,0,.081,bases,654)
 letters.face.raycast=()=>{}
 const at=pin('A–T',[.43,-.89,.146],g,orange),gc=pin('G–C',[-.43,.892,.146],g,'#693cad')
 const total=pin('碱基数',[0,2.216,.191],g,ink)
 c.identify(frame,'双链骨架','每条链外侧由脱氧核糖与磷酸交替连接。两条链的碱基在内侧互补配对。',null,['调节总对数','k'])
 on(at,p=>apply({a:p.a<=0?100:max(0,p.a-5)}))
 on(gc,()=>next('a',5))
 on(total,()=>next('k',100))
 let targets=1,u=1,only=false,now,show=true,signature='',boneControl
 const pose=()=>{
    g.rotation.z=-u*.687
    phosphate.count=0
    for(let k=0;k<2;k++){
      links[k].forEach((o,i)=>segment(o,locate(i,k,u),locate(i+1,k,u)))
      spacer.forEach(({cross},i)=>{
         const a=.602*i*u
         cross.rotation.y=a
         phosphate.addPart(...locate(i,k,u),.393,a)
      })
    }
    phosphate.build()
    letters.face.visible=show&&u<.002
 }
 const layout=(p,t,s)=>{
   now=p;show=s
   const n=round(p.a/5)
   change(total,p.k+' 对  ·  G+C '+p.a+'%',s)
   change(at,'A = T = '+(p.k-p.k*p.a/100),s&&!only,[-.69,y(4),.039])
   change(gc,'G = C = '+(p.k*p.a/100),s&&!only,[.69,y(15),.024])
   bases.visible=!only;letters.face.visible=s&&u<.002
   if(signature===String(n))return
   signature=String(n)
   letters.paint(({text})=>{
     for(let i=0;i<20;i++){
       const {cross,units,h}=spacer[i],isGC=i>=20-n
       units.forEach(({item,strut},j)=>{
         const idx=(isGC?2:0)+(j===i%2?0:1)
         const side=j?1:-1
         item.geometry=baseShape[idx%2]
         item.material.color.setHex(pigments[idx])
         item.position.x=side*(idx%2?.419:.359)
         segment(strut,[side*.537,0,0],[side*.869,0,0])
         c.identify(item,names[idx]+' · '+letter[idx],isGC?'G 与 C 互补配对，两者之间形成三个氢键。':'A 与 T 互补配对，两者之间形成两个氢键。',null,['调节配对比例','a'])
         text(letter[idx],item.position.x,y(i),.116,'#fff','center',780)
       })
       const [l,r]=units.map(({item},j)=>item.position.x+(j?-1:1)*(item.geometry===baseShape[0]?.218:.148))
       h.forEach((o,j)=>{
          o.visible=isGC||j!==1;segment(o,[l,(j-1)*.043,0],[r,(j-1)*.043,0])
       })
     }
   })
 }
 pose()
 return {view:[.018,.012,1],fit:1.066,center:[0,0,0],extent:[[-2.124,-2.315,.122],[2.122,2.36,.122]],
  hint:'点碱基辨认 · 点读数调比例 · 示意 20 对',
  actions:[{name:'展开双链',run:btn=>{
    targets=1-targets
    if(!targets){c.area.closest('.vWorld')?.querySelector('[data-ui="restore"]')?.click();only=false;if(boneControl)boneControl.textContent='仅看骨架';layout(now,0,show)}
    btn.textContent=targets?'展开双链':'卷成螺旋'
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){u=targets;pose()}
    c.refresh()
  }},{name:'仅看骨架',run:btn=>{boneControl=btn;only=!only;btn.textContent=only?'显示碱基':'仅看骨架';layout(now,0,show)}}],
  update:layout,running:()=>u!==targets,tick(_,dt){
    if(u===targets)return
    u=targets?min(targets,u+dt*1.382):max(targets,u-dt*1.382)
    pose()
  }}
}

// All moving stages share the board's calibrated XY. The physical handles accept
// absolute taps and relative drags, so neither zoom nor viewing angle offsets a reading.
const B='#0570de',P='#8853c8',F='#049d89',D='#224568',A='#ee731b',slate='#688eaa'
const {hypot,min,max,atan2,abs,cos,sin,PI}=Math
export function plotter({id,m,q,T,kit,add,sheet,display,setCoord,areaHandle,txt,note,fmt,stroke,poly,line2,arrow,ring,show,pin,rig,z1,z2,z3}){
 const part=kit.part
 function legend(text,x,y,z,w=.98,h=.231,color='#143c5e',weight=700){
   const label=sheet(T,Math.ceil(326*w),Math.ceil(326*h),w,h)
   label.paint(({write})=>write(text,Math.ceil(326*w)/2,Math.ceil(326*h)*.5,Math.floor(h*258),color,weight,'center',undefined,Math.ceil(326*w)-3))
   label.mesh.position.set(x,y,z);label.mesh.raycast=()=>{};label.mesh.renderOrder=4;display.add(label.mesh)
   return label.mesh
 }
 function screen(x,y,title,s,color,scale=1){
   part('readGuide',[x,y,.034],scale)
   legend(title,x,y+.137*scale,.24,.994*scale,.216*scale,color)
   legend(s,x,y-.121*scale,.24,1.163*scale,.271*scale,'#f4fcff')
 }
 function stylus([x,y],c,r=.105,z=.265){
   if(r<.089)return part('zeroSeal',[x,y,z*.554],r/.091)
   const s=r/.103
   kit.post(x,y,.049*s,z-.044,'#9ebdd4',.019)
   const body=part('traceCursor',[x,y,z-.024],s)
   part('pilotMark',[x,y,z-.024],s,c)
   return body
 }
 function radius(p,t,c,z,w=1){
   const x=t[0]-p[0],y=t[1]-p[1],r=hypot(x,y)
   if(r>.018)part('radialGuide',[...p,z],[r,w,w],c,atan2(y,x))
 }
 function arm(p,t,c,z,w=1){
   const dx=t[0]-p[0],dy=t[1]-p[1],len=hypot(dx,dy)
   if(len<.02)return
   const a=atan2(dy,dx),e=min(w,len/.548),l=len-.253*e
   part('slideBody',[...p,z],[l,e,e],c,a)
   if(len>.227)part('slideIndents',[...p,z],[l,e,e],0xffffff,a)
   part('vectorPointer',[...t,z+.019],e,c,a)
 }
 function cursor(x,key,name,c){
   // Calibrated scale. A discrete key (including negative coefficients)
   // advances through the allowed values, without an invalid zero stop.
   const opt=m.params.find(p=>p.key===key)
   if(!opt)return
   const choices=opt.options?.map(a=>a[0]),i=choices?(choices.indexOf(q[key])/(choices.length-1)):(q[key]-opt.min)/(opt.max-opt.min),y=1.569+i*3.218
   const at=y=>{
     const a=min(1,max(0,(y-1.569)/3.218))
     return {[key]:choices?choices[Math.round((choices.length-1)*a)]:opt.min+(opt.max-opt.min)*a}
   }
   part('scaleBacking',[x,3.178,.027])
   const right=x>0
   const k=right?-1:1
   for(let j=0;j<=8;j++)line2([x+k*.121,1.569+j*.40225],[x+k*(j%4===0?.296:.211),1.569+j*.40225],slate,j%4?3:4)
   part('guideSlide',[x,y,.119],.835,c)
   txt(name,x,5.23,51,c,'center',720)
   txt(fmt(q[key]),x,1.134,42,D,'center',740)
   const test=(X,Y)=>max(abs(x-X)/.326,abs(Y-3.174)/1.921)
   areaHandle(test,(u,v,dx,dy)=>at(y+dy),(u,v)=>setCoord(at(v)))
 }
 function die(i,x,y,c){
   // Put the specified face squarely on the outward axis of the die.
   part('cubeTray',[x,y,.033],.926)
   const turns=[[0,0],[0,-PI/2],[PI/2,0],[-PI/2,0],[0,PI/2],[0,PI]][i-1]
   for(const [key,col] of [['royalCube',c],['dieDivots',0xffffff]]){
    const obj=part(key,[x,y,.374],.862,col)
    obj.rotation.set(turns[0],turns[1],0)
   }
 }
 function coin(){
   const x=2.936,y=4.141
   part('tossStation',[x,y,.124],1.056)
   txt('点硬币换样本',x,2.946,41,D)
   const token=part('tossDisc',[x,y,.938],1.023)
   return token
 }
 function tally(){
   const x=2.936,y=1.923
   part('readGuide',[x,y,.016],1.218)
   legend('正面 / 次数',x,y+.165,.291,1.309,.224,'#9adffe')
   const face=sheet(T,360,94,1.229,.319)
   face.mesh.position.set(x,y-.151,.291);face.mesh.raycast=()=>{};display.add(face.mesh)
   return (n,count)=>face.paint(({write})=>write(n+' / '+count,180,47,73,'#ffffff',670,'center'))
 }
 function vector(O,U,V,S){
   const area=(U[0]-O[0])*(V[1]-O[1])-(U[1]-O[1])*(V[0]-O[0])
   if(show&&abs(area)>.003){
     poly([O,U,S,V],'#66c9da',.043,.038,.28)
     line2(U,S,A,5,true);line2(V,S,B,5,true)
   }
   arm(O,U,B,z1,.945)
   arm(O,V,A,z1+.092,.945)
   arm(O,S,F,z2+.167,1.013)
   part('plotTrunnion',[...O,z2+.19],.715)
   if(show){
    for(const [p,name,c] of [[U,'u',B],[V,'v',A],[S,'u + v',F]]){
      const [x,y]=p
      if(hypot(x-O[0],y-O[1])<.04)continue
      let dx=p===U?.204:p===V?-.24:.19,dy=p===S?.228:p===U?-.286:.243
      if(y>5.044)dy=-.309
      if(x>2.45)dx=-.321
      if(x< -2.45)dx=.321
      legend(name,x+dx,y+dy,z3+.148,name==='u + v'?.626:.209,.246,c)
    }
   }
 }
 function rotor(O,U,V,u,v){
   const L=hypot(U[0]-O[0],U[1]-O[1])
   if(show){
     if(L>.02){
       // The orbit is clipped outside the Cartesian grid only at its corners.
       const alpha=atan2(U[1]-O[1],U[0]-O[0])
       if(q.op===0){
        line2(U,V,F,5,true)
        if(abs(q.x)>.01&&abs(q.y)>.01){
         const x=U[0],y=O[1]
         stroke([[x+.118,y],[x+.118,y+.118],[x,y+.118]],D,.012,z1)
        }
       }else{
        const sweep=[0,PI/2,PI,-PI/2][q.op],r=min(2.209,L)
        const pos=a=>[O[0]+r*cos(a),O[1]+r*sin(a)]
        const pts=Array.from({length:53},(_,j)=>pos(alpha+sweep*j/52))
        stroke(pts,F,.029,.121,true)
        const a=alpha+.583*sweep,jump=min(.301,.225/r)
        arrow(pos(a-jump*Math.sign(sweep)),pos(a),F,z3+.097)
       }
     }
     screen(3.159,4.159,'原坐标','('+fmt(q.x)+', '+fmt(q.y)+')','#80cbff',1.011)
     screen(3.159,2.173,'新坐标','('+fmt(u)+', '+fmt(v)+')','#ffc986',1.011)
   }
   const x=-3.129,y=3.211
   part('turnSelector',[x,y,.036])
   part('selectorRotor',[x,y,.181],1,0xffffff,q.op*-PI*.5)
   txt('变换',x,4.202,43,D)
   txt(['共轭','× i','× (−1)','× (−i)'][q.op],x,2.204,53,P)
   legend(String(q.op+1),x,y,.564,.247,.333,'#ccf5ff')
   areaHandle((px,py)=>hypot(px-x,py-y)/.747,(px,py,dx,dy)=>({op:(q.op+Math.round((dx-dy)/.43)+40)%4}),()=>setCoord({op:(q.op+1)%4}))
   arm(O,U,B,z1);arm(O,V,A,z2+.062)
   part('plotTrunnion',[...O,z2+.097],.693)
 }
 function controls(){
   const map={
    quadratic:['a','a','k','k'],linear:['k','k','b','b'],linearSystem:['a','a','c','c'],
    inverse:['k','k','x','|x|'],exponential:['a','a','u','x'],
    vectorParallelogram:['c','uᵧ','v','vᵧ']
   }
   const a=map[id]
   if(a){cursor(-3.675,a[0],a[1],id==='vectorParallelogram'?B:P);cursor(3.655,a[2],a[3],A)}
 }
 return {legend,stylus,radius,rotor,vector,controls,screen,arm,cursor,die,coin,tally}
}

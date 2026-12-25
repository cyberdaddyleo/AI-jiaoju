import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {linePlot} from './motion.js'
export function cluster(d,n,z,r,g,dist=.77){
 const points=[]
 for(let i=0;i<n;i++){
   const a=i*2.4,u=1-2*(i+.5)/n,s=sqrt(1-u*u)
   const p=[cos(a)*s*dist,u*dist,s*sin(a)*dist]
   const part=d.piece(floor(z*(i+1)/n)>floor(z*i/n)?'proton':'neutron',...p,r,0,g)
   points.push(part)
 }
 return points
}
export async function nuclei(c,k){
 const d=await desk(c,'electric atomworks hardware photon')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===151){
   piece('photoPad',0,-1.238,0);brick(4.614,.087,1.755,brass,0,-1.239,0)
   fixed('W = 2.0 eV',0,-1.582,1.202,1.857,.322,'#c0fff3')
   const emit=rig(),visible=rig(),photons=[]
   for(let j=-1;j<=1;j++){
    const x=j*1.473,top=[x-.763,1.143,.206],foot=[x,-1.146,.206]
    const lens=rig(...top,.784);lens.rotation.z=atan2(-2.289,.763)
    rod([-.845,0,0],[-.107,0,0],.303,navy,lens)
    for(let i=0;i<4;i++)rod([-.798+i*.139,0,0],[-.748+i*.139,0,0],.318,steel,lens)
    rod([-.128,0,0],[0,0,0],.276,brass,lens)
    rod(top,foot,.089,violet,emit,ghost(.297))
    tube(Array.from({length:86},(_,u)=>[x-.763+.763*u/85+.093*sin(10*PI*u/85),1.143-2.289*u/85,.206]),.019,violet,emit,{},86)
    vector([x,-1.109,.203],[x+.596,.412,.204],blue,visible,.028)
    const e=piece('electron',x,-.944,.206,.158)
    photons.push([e,x])
   }
   const note=plaque('光电效应',[0,2.522,0],hi)
   return steps('金属板 电子离开金属表面至少需要 2.0 eV。|单色光 每个入射光子的能量是 3.5 eV。|逸出 扣除逸出功，剩余能量转化为动能。',i=>{
    note.set(['光电效应','单个光子 3.5 eV','最大初动能 = hν − W'][i])
    emit.visible=i!==0;visible.visible=i===2
   },{view:[.224,.321,1],extent:[[0,3.064,0]],tween(i,f,t){const a=(i===2?t:0)+(f===2?1-t:0);for(const [e,x]of photons)e.position.set(x+.67*a,-.988+1.625*a,.217)}})
 }
 if(k===153){
   const gold=rig()
   brick(.13,4.006,2.129,0xf7b938,0,0,0,.044,gold,ghost(.42))
   for(let j of [-1,1])brick(.138,.131,2.155,brass,0,2*j,0,.04,gold)
   for(let j of [-1,1])brick(.126,4,.086,brass,0,0,1.061*j,.035,gold)
   const beam=rig(-3.754,0,0)
   for(let s of [-1,1])brick(1.06,.657,1.262,navy,0,s*1.585,0,.073,beam)
   brick(.707,2.868,1.212,steel,-.192,0,0,.072,beam)
   const particles=[]
   for(let j=-4;j<=4;j++){
     const y=j*.276,big=j===0
     const point=u=>[u<=.424?-3.505+u*7.573:-.294+(u-.424)*(big?-3.805:6.72),y+max(0,u-.394)**2*(big?-6.036:.15/y),.032]
     const path=tube(Array.from({length:89},(_,i)=>point(i/88)),.018,big?red:steel,root,{},99)
     const spot=ball(.084,big?red:orange,-3.497,y,0)
     particles.push({j,spot,path,point})
   }
   const kernel=piece('proton',0,0,.125,.22)
   const caption=plaque('α 粒子束',[0,2.814,0],hi)
   return steps('穿透 大多数入射粒子几乎沿原方向通过金箔。|少量偏转 放大局部，观察极少发生的大角度散射。|推断 红色中心示意正电荷的集中区域。',i=>{
     particles.forEach(({j,spot,path})=>{spot.visible=path.visible=j!==0||i>0})
     kernel.visible=i===2;caption.set(['α 粒子束','大角度散射','原子核  ·  局部示意'][i])
   },{view:[.314,.229,1],extent:[[0,3.468,0]],ms:1.114,tween(i,f,t){
     for(const {j,spot,point}of particles)spot.position.fromArray(point(t*(1-abs(j)*.026)))
   }})
 }
 if(k===156){
   const base=piece('dotPlate',-2.267,0,0)
   const beads=[]
   for(let i=0;i<64;i++)beads.push(ball(.184,blue,-2.267+(i%8-3.5)*.454,(floor(i/8)-3.5)*.454,.08))
   const p=linePlot(d,2.1,0,-.162,3.931,3.857)
   p.sheet([[0,0],[1/3,3],[2/3,6],[1,9]],[[0,0],[.25,25],[.5,50],[.75,75],[1,100]],'天','%')
   const fn=x=>2**(-3*x),mark=p.cursor(fn)
   tube(Array.from({length:71},(_,i)=>[p.X(i/70),p.Y(fn(i/70)),.053]),.033,blue,p.g,{},75)
   const head=plaque('',[0,2.845,0],hi)
   const stamp=i=>[0,1/3,1][i]
   return steps('初始 蓝色球表示尚未衰变的母核，按比例示意。|三天 经过一个半衰期，期望剩余比例减半。|九天 已过几个半衰期？沿图线查看变化。',i=>head.set(['初始母核','3 天','9 天'][i]),{view:[.093,.184,1],extent:[[0,3.404,0]],ms:.937,tween(i,f,t){
     const at=stamp(i)*t+stamp(f)*(1-t)
     mark(at)
     beads.forEach((o,j)=>o.material.color.set((j*27+5)%64<round(fn(at)*64)?blue:0xc7d4e0))
   }})
 }
 if(k===159){
   const base=piece('spectralBox',0,0,0,1.585)
   const spec=imageSurface(6.081,2.254,0,.497,.127)
   const lines=[[.11,'#6c7ffc'],[.22,'#169bff'],[.29,'#4dcfff'],[.433,'#60cc67'],[.693,'#fcbe34'],[.806,'#ff624d']]
   const note=plaque('实验室光谱',[0,2.661,0],hi)
   const plot=offset=>spec.paint(({text,rect,line})=>{
     rect(0,0,6.081,2.254,.059,'#0b1e35')
     for(let j of [0,1]){
       if(j&&offset===null)continue
       const y=.576-1.106*j
       text(j?'星系':'地面',-2.641,y,.246,'#efffff')
       rect(.373,y,5.071,.91,.023,'#102a44')
       for(const [x,col]of lines){
         const u=-2.183+5.056*(x*(1+j*offset)+.08*offset*j)
         for(let [w,opacity]of [[.211,'19'],[.105,'64'],[.037,'ff']])rect(u,y,w,.883,.013,col+opacity)
         if(j&&offset>.05)line([u-5.056*offset*(x+.08),.128],[u,-.088],'#a7cae3',.013)
       }
     }
   })
   fixed('短波   ←       波长       →   长波',0,-1.226,.119,4.979,.348,'#ddfaff')
   return steps('地面 记录实验室同一种元素的特征谱线。|遥远星系 比较星系与地面的同组谱线。|看偏移 关注整组位置向哪一侧移动。',n=>note.set(['实验室光谱','比较两组谱线','谱线偏移'][n]),{extent:[[0,3.208,0]],view:[.141,.127,1],tween(i,f,t){plot(i===0?null:((i===2?.203:.117)*t+(f===0?0:f===2?.203:.117)*(1-t)))}})
 }
 if(k===157){
   const beam=piece('footplate',0,-1.842,0,[1.828,.953,1.317])
   const bar=rig(0,-1.17,0)
   brick(5.897,.189,.321,navy,0,0,0,.087,bar)
   for(let s of [-1,1]){
    disk(.775,.171,steel,s*1.972,.134,0,bar)
    disk(.752,.079,brass,s*1.972,.245,0,bar)
   }
   poly([[-.628,-1.782],[.628,-1.782],[0,-1.01]],.683,steel)
   disk(.207,.533,brass,0,-1.176,.263,root,true)
   const inputs=rig(-1.994,.037,0,1,0,bar)
   const outputs=rig(1.994,.037,0,1,0,bar)
   for(let j=0;j<4;j++)brick(1.129,.347,.838,blue,0,.485+j*.36,0,.06,inputs)
   for(let j=0;j<3;j++)brick(1.129,.347,.838,mint,0,.485+j*.36,0,.06,outputs)
   const delta=brick(1.129,.347,.838,orange,0,1.568,0,.06,outputs)
   const h=plaque('Δm',[1.983,1.193,.048],warm)
   for(let s of [-1,1])fixed(s<0?'反应物':'生成物',s*2.092,-1.584,1.018,1.351,.364,hi,root,'#f1f8ff')
   const cap=plaque('静质量之和',[0,2.126,0],hi)
   return steps('比较 以反应前的总静质量作为参照。|质量差 橙色部分示意生成物减少的静质量。|释放能量 用真空中的光速联系质量差与能量。',i=>{h.visible=i>0;cap.set(['静质量之和','质量亏损','质能关系'][i]);delta.material.color.set(i?orange:mint)},{extent:[[0,2.549,0]],view:[.198,.291,1],tween(i,f,t){const v=min(1,i)*t+min(1,f)*(1-t);bar.rotation.z=v*.109;delta.position.set(-v*.936,1.567+.964*v,0);h.position.set(2.405,1.593,.253);h.visible=v>.499}})
 }
 const alpha=k===155
 const centre=rig(alpha?-1.576:0,0,0)
 const components=cluster(d,18,8,.421,centre,.923)
 const apart=rig()
 const note=plaque('',[0,2.294,0],hi)
 if(alpha){
   cluster(d,4,2,.392,apart,.416)
   const marker=vector([.086,0,0],[1.221,0,0],orange,root,.04)
   const hint=plaque('α 粒子',[2.037,1.116,.186],warm)
   return steps('母核 红球是质子，浅色球是中子。|发射 α 粒子由两个质子和两个中子组成。|守恒 依照核子数与电荷数守恒比较。',i=>{marker.visible=hint.visible=i>0;note.set(['母核示意','发射 α 粒子','质量数与核电荷数'][i])},{view:[.273,.281,1],extent:[[0,2.927,0],[3.142,0,0]],ms:.726,tween(i,f,t){const v=(i*t+f*(1-t))*.5;apart.position.set(-.372+3.015*v,1.427*sin(PI*v),0);apart.rotation.y=v*.902}})
 }
 const hull=ball(1.532,blue,0,0,0,root,ghost(.139))
 const strong=[]
 for(let j=0;j<6;j++){
    const a=j*PI/3
    strong.push(vector([2.204*cos(a),2.204*sin(a),0],[1.484*cos(a),1.484*sin(a),0],mint,root,.038))
 }
 return steps('原子核 观察质子和中子的分布。|静电斥力 同号电荷之间存在静电排斥。|短程作用 核子间还存在很强的短程相互作用。',i=>{
    hull.visible=i===2;note.set(['核子','质子相互排斥','核力的来源'][i])
    strong.forEach((o,j)=>{o.visible=i===2||i===1&&j%3===0;o.children.forEach(m=>m.material.color.set(i===1?orange:mint))
      const x=cos(j*PI/3),y=sin(j*PI/3),a=i===1?1.499:2.171,b=i===1?2.673:1.487;o.set([x*a,y*a,0],[x*b,y*b,0]);o.visible=i===2||i===1&&j%3===0})
 },{view:[.187,.249,1],extent:[[-2.885,0,0],[2.88,0,0],[0,2.961,0],[0,-2.327,0]]})
}

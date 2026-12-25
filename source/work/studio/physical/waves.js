import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
// Two laboratory channels share the same time scale. Period, amplitude and shape
// can be compared independently, without sampling the screen or an audio stream.
export function oscilloscope(d){
 const {fixed,piece,brick,root,rig,rod,mesh,ball,vector,T}=d
 const base=piece('scope',-.436,0,0)
 function path(f,c,off,h=1){
   const points=Array.from({length:205},(_,i)=>[6*i/204-3.44,off+h*f(i/204),.042])
   return d.tube(points,.027,c,root,{emissive:c,emissiveIntensity:.39},345)
 }
 const green=0x2cdbb4,yellow=0xffc947
 function info(s,y,col='#a4fbee'){return fixed(s,-3.022,y,.085,1.083,.244,col,root,'#102634')}
 const left=fixed('',3.293,1.503,.066,.962,.312,textInk)
 const right=fixed('',3.293,-1.511,.066,.962,.312,textInk)
 return {path,info,green,yellow,left,right}
}
export async function waves(c,k){
 const d=await desk(c,'hardware kinetics acoustic traffic')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===30){
   piece('footplate',0,0,0,[1.707,1.018,1.77])
   const bell=rig(-.981,.247,0)
   disk(1.438,.207,navy,-.981,.112,0)
   disk(1.381,.132,steel,-.981,.299,0)
   const dome=new T.LatheGeometry([[1.309,0],[1.321,2.703],[1.26,3],[1.149,3.212],[.866,3.433],[.426,3.616],[.05,3.653]].map(p=>new T.Vector2(...p)),48)
   mesh(dome,0x7bafd8,0,.096,0,bell,ghost(.196,{side:T.DoubleSide}))
   hoop(1.321,.031,alloy,0,2.794,0,false,bell);disk(.223,.267,steel,0,3.816,0,bell)
   rod([0,.079,-.316],[0,2.379,-.316],.076,steel,bell)
   const cap=ball(.817,brass,0,2.223,0,bell,{metalness:.428})
   cap.scale.z=.396;disk(.14,.136,navy,0,2.234,.388,bell,true)
   const striker=rig(-.661,.593,0,1,0,bell)
   rod([0,0,0],[0,.927,0],.038,steel,striker)
   ball(.138,red,0,.94,0,striker)
   brick(1.641,.53,.841,navy,0,.376,0,.093,bell)
   coil([-.596,.63,0],[.461,.63,0],.126,orange,16,.022,bell)
   piece('mic',2.408,1.534,.176,1.291);rod([2.408,0,.176],[2.408,1.096,.176],.052,steel);piece('bearing',2.408,.025,.176)
   const arcs=[.346,.573,.796].map((x,i)=>tube(Array.from({length:23},(_,j)=>[x+.423*cos((j-11)*.092),2.204+.729*sin((j-11)*.092),.225]),.038,blue))
   const gas=Array.from({length:46},(_,i)=>ball(.043,sky,-1+cos(i*4.416)*(i%7*.099+.517),.691+2.391*(i%13)/13,sin(i*4.416)*(i%7*.099+.517)))
   const label=plaque('有空气',[-.903,4.761,.076],hi)
   return steps('电铃 罩内电铃在振动。|抽气 空气减少，比较罩外接收的声音。|理想真空 保持振动，考虑声波依靠什么传播。',i=>{
     label.set(['有空气','抽出部分空气','理想真空'][i])
     arcs.forEach((o,j)=>o.visible=j<[3,1,0][i]);gas.forEach((o,j)=>o.visible=j<[46,9,0][i])
   },{extent:[[0,5.169,.08]],tween(i,f,t){striker.rotation.z=.215*sin(t*10*PI)-.104}})
 }
 if(k===32){
   // The water column is a side section, distance shown along the vertical.
   const {basin}=await import('./fluids.js')
   basin(d,5.764,3.446,1.758)
   piece('tug',0,3.444,0,.934)
   for(let i=0;i<23;i++){
    const peb=ball(.183+i%4*.024,i%2?tan:steel,-2.734+i*.245,.059,sin(i*3.66)*.387);peb.scale.y*=.603
   }
   const out=vector([-.224,3.027,.096],[-.224,.285,.096],blue,root,.047)
   const back=vector([.213,.303,.085],[.213,3.006,.085],orange,root,.047)
   const wave=hoop(.292,.049,orange,0,2.824,0)
   const mark=plaque('发射',[1.556,2.118,.108],hi)
   return steps('发射 声呐脉冲从船底开始向下传播。|反射 脉冲触及海底后反向传播。|接收 计时包含去和回两段路程。',i=>{
    back.visible=i===2;mark.set(['0 s','海底反射','0.40 s'][i])
   },{view:[.243,.267,1],ms:.818,tween(i,f,t){wave.position.y=.307+2.62*abs(i*t+f*(1-t)-1)}})
 }
 if(k===33||k===133){
   const tunnel=k===133
   if(!tunnel){
     piece('track',-.008,0,-1.346,[.893,1,.91])
     piece('express',1.151,.186,-1.346,.897)
     piece('footplate',.046,-.084,0,[1.804,1.176,2.722])
     const fence=rig(0,0,.188)
     for(let j=-2;j<=2;j++)rod([1.376*j,-.046,0],[1.376*j,2.204,0],.059,navy,fence)
     for(let j=0;j<6;j++)brick(5.459,.332,.072,j<2?alloy:sky,0,.157+j*.351,0,.026,fence,ghost(.66))
     const school=rig(-1.275,.008,1.862)
     brick(2.17,.924,.949,white,0,.466,0,.03,school)
     for(let i=0;i<5;i++)brick(.231,.418,.066,blue,(i-2)*.4,.527,.485,.031,school)
     poly([[-1.203,.953],[0,1.525],[1.203,.953]],1.151,red,0,0,0,school)
     const info=plaque('铁路',[0,2.549,-1.351],hi)
     return steps('声源 找出产生噪声的物体。|屏障 观察隔音屏障相对铁路和建筑的位置。|接收者 屏障改变的是哪一段传播过程？',n=>{
       fence.visible=n>0;info.set(['列车','隔音屏障','接收位置'][n],[[0,2.197,-1.499],[0,2.714,.254],[-1.26,2.024,1.949]][n])
     },{view:[.801,.72,1],extent:[[0,2.964,-.513]]})
   }
   piece('monitor',-3.441,0,0,.76,-.322)
   for(const y of [-1,1])brick(.217,1.849,.483,steel,-.768,y*1.407,0,.036)
   const bands=[]
   for(const i of [0,1]){
     const team=rig()
     for(let x=-2.871;x<-.943;x+=i?.334:.789)rod([x,-1.69,0],[x,1.69,0],.029,i?blue:mint,team)
     for(let r=i?.396:.784;r<4.2;r+=i?.357:.758){
       const theta=i?.147:min(1.339,Math.asin(min(1,2.156/r)))
       tube(Array.from({length:23},(_,j)=>{const a=(j-11)*theta/11;return [-.82+cos(a)*r,sin(a)*r,0]}),.029,i?blue:mint,team)
     }
     bands.push(team)
   }
   const label=plaque('较长波长',[1.635,2.62,.16],hi)
   return steps('低频 波速相同时，频率越低，波长越长。|高频 门洞不变，比较门后波面展开的角度。|绕射 波长与开口尺度接近，衍射更明显。',i=>{
     bands.forEach((b,n)=>b.visible=n===i%2);label.set(['低频 · 长波','高频 · 短波','衍射更明显'][i])
   },{view:[.229,.169,1],extent:[[0,2.969,0]]})
 }
 if(k===34){
   piece('monitor',-3.194,.023,0,1,-.326)
   const tags=['次声','常见听觉范围','超声'],u=[-1.32,.537,2.642],w=[1.276,2.374,1.747]
   const ticks=tags.map((s,i)=>{
     const x=u[i],t=w[i]
     brick(t,.352,.524,[lilacTone,blue,orange][i],x,-.817,0)
     fixed(s,x,-1.479,.251,t+.076,.365,textInk)
     const g=rig(x,0,0)
     tube(Array.from({length:139},(_,n)=>[t*(n/138-.5),.663*sin(n*PI*[1.5,8,18][i]/138)+.589,0]),.026,[lilacTone,blue,orange][i],g,{},137)
     return g
   })
   const label=plaque('40 kHz',[2.586,1.858,0],warm)
   fixed('20 Hz',-.636,-.453,.266,1.393,.323,hi);fixed('20 kHz',1.738,-.453,.266,1.395,.32,hi)
   return steps('频段 比较 40 kHz 和 20 kHz。|听觉范围 以 20 Hz 到 20 kHz 为常见范围。|波形 右侧频率更高，波形密度仅作示意。',n=>ticks.forEach((g,i)=>g.visible=!n||n===i),{view:[.108,.18,1],extent:[[0,2.239,0]]})
 }
 if(k===127){
   piece('deck');brick(.276,1.776,1.11,blue,-3.342,.863,0)
   const spring=coil([0,0,0],[4.716,0,0],.231,brass,17,.041)
   spring.position.set(-3.224,.496,0)
   const block=brick(.906,.968,1.171,orange,0,.529,0,.07)
   const zero=broken([0,.056,0],[0,2.167,0],navy)
   const force=vector([1,.89,.116],[0,.89,.116],red,root,.046)
   const label=plaque('平衡位置',[0,2.669,0],hi)
   return steps('平衡位置 回复力为零时，速度大小怎样？|向右运动 回复力始终指向平衡位置。|最右端 开始反向的一瞬间，观察速度与加速度。',i=>label.set(['平衡位置','向右运动','即将反向'][i]),{view:[.14,.245,1],extent:[[0,3.121,0]],tween(i,f,t){
    const x=2.24*sin((i*t+f*(1-t))*PI/4);block.position.x=x;spring.scale.x=(x+2.78)/4.716
    force.set([x,1.543,.076],[0,1.543,.076]);force.visible=x>.01
   }})
 }
 const o=oscilloscope(d)
 const {path,info,green,yellow,left,right}=o
 let nav,labels=[],layers=[]
 if(k===31){
   path(t=>(sin(t*PI*6)+.393*sin(t*PI*12)+.14*sin(t*PI*18))*.806,green,.752,.556)
   path(t=>(sin(t*PI*6)+.441*sin(t*PI*18)+.373*sin(t*PI*24)+.226*sin(t*PI*30))*.715,yellow,-.783,.609)
   left.set('钢琴');right.set('小提琴')
   const marks=[.0,1/3,2/3,1].map(t=>broken([6*t-3.44,-1.397,.067],[6*t-3.44,1.398,.067],white))
   layers.push(i=>marks.forEach(v=>v.visible=i===1))
   nav='比声音 相同音调和响度，屏上给出两种示意波形。|看周期 两列波有相同的重复间隔。|比形状 一个周期内的细节体现音色的不同。'
   labels=['波形示意','对齐周期','比较谐波成分']
 }else if(k===129||k===132||k===150||k===152){
   const force=k===129,opposite=k===132
   const freq=force?[2.5,4]:opposite?[3,3]:[3,6]
   const y=(j,t)=>sin(freq[j]*2*PI*t+(j&&opposite?PI:0))
   const traces=[0,1].map(n=>path(t=>y(n,t),n===0?green:yellow,n===0?.789:-.748,.52))
   if(force){
     left.set('0.5 Hz');right.set('0.8 Hz')
     nav='固有频率 上方为无外力时的固有振动。|驱动频率 下方为周期性驱动力。|稳定后 忽略过渡过程，对比稳态响应与驱动的频率。'
     labels=['固有振动与驱动','时间窗 5 s','稳态振动与驱动']
     const forced=path(t=>sin(8*PI*t-2.13),green,.788,.511)
     layers.push(i=>{forced.visible=i===2;traces[0].visible=i!==2;left.set(i===2?'响应':'0.5 Hz')})
   }else if(opposite){
     left.set('波 1');right.set('波 2')
     nav='两列波 两波源同频同相，传播的路程不同。|算路程差 把路程差与波长相除。|比相位 半波长的奇数倍对应反相，发生减弱。'
     labels=['λ = 0.40 m','Δs = 0.60 m','到达时相位相反']
     const guides=[.083,.25,.417,.584,.751,.918].map(t=>broken([6*t-3.44,-1.413,.107],[6*t-3.44,1.415,.107],white))
     layers.push(i=>guides.forEach(o=>o.visible=i===2))
   }else{
     const matter=k===152
     left.set(matter?'p':'f');right.set(matter?'2p':'2f')
     nav=matter?'原状态 同一段长度内观察波形。|动量加倍 对比相同宽度上完整周期的个数。|波长 德布罗意关系中，动量在分母。':'基准 取相同的时间窗比较两束光。|频率加倍 对照下方波形的周期数。|光子能量 代入普朗克关系，比较单个光子的能量。'
     labels=matter?['相同空间长度','动量变为两倍','λ = h / p']:['相同时间窗','频率 1 ∶ 2','E = h f']
     layers.push(i=>traces[1].visible=i>0)
   }
 }else{
   const x0=-3.44,P=.5
   const w=[0,.0625,.125].map(p=>path(t=>sin(4*PI*(t-p)),green,0,1.035))
   const particle=ball(.087,orange,x0+3,0,.121)
   const marks=[.125,.625].map(t=>broken([6*t+x0,-1.224,.069],[6*t+x0,1.365,.069],white))
   const h=vector([x0+.75,1.202,.091],[x0+3.75,1.202,.091],amber)
   if(k===130){
     left.set('4 m');right.set('0.5 s')
     nav='测波长 找出相邻的两个波峰。|看周期 一个质点全振动一次需要 0.5 秒。|波速 波形前进一个波长，用去一个周期。'
     labels=['波峰间距 4 m','振动周期 0.5 s','v = λ / T']
   }else{
     left.set('＋x');right.set('P')
     nav='看斜坡 P 在沿 x 方向上升的这一段波形上。|右移 波形整体向右平移一小段。|跟踪点 固定横坐标，比较橙色质点的高度变化。'
     labels=['初始位置','右移后','固定 P 的横坐标']
   }
   const sweep=vector([x0+3.021,0,.129],[x0+3.021,1,.129],orange,root,.037)
   const v=vector([x0+3,0,.157],[x0+3,-1.133,.157],orange)
   layers.push(i=>{
    const r=k===130?0:i
    w.forEach((o,j)=>o.visible=j===r);marks.forEach(o=>o.visible=k===130);h.visible=k===131||i!==1;sweep.visible=k===130&&i===1
    particle.position.y=-1.035*sin(4*PI*[0,.0625,.125][r])
    v.visible=k===131&&i===2
   })
 }
 const tag=plaque('',[-.151,2.628,.061],hi)
 return steps(nav,n=>{tag.set(labels[n]);layers.forEach(fn=>fn(n))},{view:[.092,.135,1],extent:[[0,3.008,0]]})
}
const lilacTone=0x8267da

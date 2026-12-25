import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {weigh} from './scales.js'
export function trolley(d,x,y,z,k=1,col=blue,parent=d.root){
 const g=d.rig(x,y,z,k,0,parent)
 d.piece('cart',0,0,0,1,0,g)
 d.piece('cartCover',0,.295,0,[1,.193,1],0,g).material.color.set(col)
 d.piece('cartTop',0,.494,0,1,0,g)
 const wheels=[]
 for(const u of [-1,1])for(const v of [-1,1]){
   const o=d.piece('wheel',u*.325,.148,v*.346,1,v===1?0:PI,g)
   wheels.push(o)
 }
 g.roll=xx=>{g.position.x=xx;for(const [j,w] of wheels.entries())w.rotation.z=(j%2?1:-1)*(x-xx)/(.148*k)}
 return g
}
export function figure(d,x,y,z,k=1,parent=d.root,color=blue){
 const g=d.rig(x,y,z,k,0,parent)
 const {ball,rod,brick}=d
 for(const j of [-1,1]){
   brick(.306,.174,.193,black,.054,.095,j*.146,.039,g)
   rod([0,.129,j*.146],[0,.779,j*.146],.089,navy,g)
   rod([0,1.155,j*.239],[.109,.812,j*.279],.083,color,g)
   ball(.082,0xe2a16d,.109,.789,j*.279,g)
 }
 brick(.375,.66,.539,color,0,.973,0,.144,g)
 ball(.213,0xd49665,.038,1.526,0,g)
 ball(.222,black,-.041,1.638,0,g).scale.y=.151
 for(let j of [-1,1])ball(.027,black,.213,1.536,j*.116,g)
 return g
}
export function railcar(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const compact=k===33
 const train=rig(0,.188,.093,compact?.74:1)
 piece('track')
 piece('express',0,0,0,1,0,train)
 const station=rig(1.735,0,-1.17)
 piece('marker',0,0,0,1,0,station)
 fixed('中 央 站',0,1.672,.107,1.547,.481,textInk,station)
 const point=ball(.216,orange,.077,1.017,.218)
 const motion=vector([-1.751,2.236,0],[.17,2.236,0],orange,root,.045)
 const legend=plaque('站台为参考',[.117,2.876,.115],hi)
 return steps(k===8?'站台 以车站为参照，列车向右进站。|车厢 把列车的位置固定，观察站牌相对谁移动。|对照 速度方向和大小都需要指定参照物。':'保留形状 研究过桥时间时不能忽略车长。|缩为一点 路线远大于车长时，可只跟踪列车位置。|再比较 判断车身尺寸是否影响所研究的问题。',i=>{
   const dot=k===74&&i===1
   point.visible=dot;train.visible=!dot;motion.visible=k===8
   legend.set((k===8?['站台为参照','坐在车上','站台为参照']:['火车长度','质点模型','实际车身'])[i])
   const switchTo=i===1
   const a=(k===8&&switchTo)?1:-1
   motion.set([a*1.231,2.286,-.331],[-a*1.231,2.286,-.331]);motion.visible=k===8
 },{view:[.184,.316,1],extent:[[-3.821,0,0],[3.821,3.317,-.781]],tween(i,f,t){
    const X=k===8?[-1.602,-1.602,1.385]:[-1.32,.174,1.135],Z=[1.735,-1.953,1.735]
    train.position.x=X[f]*(1-t)+X[i]*t
    point.position.x=train.position.x
    station.position.x=k===8?Z[f]*(1-t)+Z[i]*t:1.74
 }})
}
export function linePlot(d,x,y,z,w=6,h=3,ox=0,oy=0,turn=0){
 const g=d.rig(x,y,z,1,turn),u=w/2,v=h/2
 d.brick(w+.327,h+.317,.142,navy,0,0,-.134,.051,g)
 d.brick(w+.21,h+.202,.08,alloy,0,0,-.057,.031,g)
 const paper=d.imageSurface(w,h,0,0,0,g,894)
 const X=n=>n*(w-.932)-u+.559,Y=n=>n*(h-.843)-v+.441
 function sheet(xmarks,ymarks,nameX='t',nameY='s'){
   paper.paint(({rect,text,line})=>{
    rect(0,0,w,h,.046,'#f8fcff')
    const draw=(a,z)=>line(a,z,'#b1cde2',.013)
    for(const [f,v]of xmarks) {draw([X(f),Y(0)],[X(f),Y(1)]);text(v,X(f),Y(0)-.208,.223,textInk)}
    for(const [f,v]of ymarks) {draw([X(0),Y(f)],[X(1),Y(f)]);text(v,X(0)-.278,Y(f),.222,textInk)}
    line([X(0),Y(oy)],[X(1)+.149,Y(oy)],textInk,.028)
    line([X(ox),Y(0)],[X(ox),Y(1)+.098],textInk,.028)
    text(nameX,X(1)+.184,Y(0)+.184,.195,hi,'center',620,.301)
    text(nameY,X(0)-.146,Y(1)+.22,.214,hi,'center',620,.686)
   })
 }
 function trace(points,col=blue,s=.039){return d.wire(points.map(([i,j])=>[X(i),Y(j),.074]),s,col,g)}
 function cursor(y,col=orange){
   const v=d.rod([X(0),Y(0),.052],[X(0),Y(1),.052],.017,col,g)
   const knob=d.disk(.093,.082,col,0,0,.135,g,true)
   return f=>{v.position.x=knob.position.x=X(f);knob.position.y=Y(y(f))}
 }
 return {g,X,Y,sheet,trace,cursor}
}
export async function motion(c,k){
 const d=await desk(c,'kinetics hardware metrology traffic'+(k===86?' wetlab':''))
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===8||k===74)return railcar(d,k)
 if([9,10,76,77,79].includes(k)){
   const travel=k===9,meet=k===76,reverse=k===77,stop=k===79
   const T=travel||reverse?4:k===10?5:6,V=stop?24:reverse?8:12
   const Y=t=>travel?(t<=3?2*t:6+6*(t-3)):meet?2*t:reverse?8-2*t:stop?12*min(t,4)-1.5*min(t,4)**2:min(8,4*t)
   const plot=linePlot(d,0,2.278,-.74,5.773,3.07,0,reverse?.5:0)
   const {g,X:A,Y:B,cursor,trace,sheet}=plot
   sheet(Array.from({length:T+1},(_,i)=>[i/T,i]),Array.from({length:5},(_,i)=>[i/4,(i-(reverse?2:0))*V/4]),'s',reverse?'v / m·s⁻¹':meet?'x / m':'s / m')
   const probe=cursor(f=>Y(T*f)/V)
   const ps=Array.from({length:31},(_,i)=>[i/30,Y(i*T/30)/V])
   if(travel)trace([[0,0],[.75,.5],[1,1]])
   else if(!stop)trace(k===10?[[0,0],[2/T,8/V],[5/T,8/V]]:[[0,Y(0)/V],[1,Y(T)/V]])
   else trace(ps)
   const q=meet?cursor(f=>1-f*.5,orange):null
   if(meet)trace([[0,1],[1,.5]],orange)
   if(reverse){
     poly([[A(0),B(1)],[A(.5),B(.5)],[A(0),B(.5)]],.017,0x8bd2fa,0,0,.028,g)
     poly([[A(1),B(0)],[A(.5),B(.5)],[A(1),B(.5)]],.018,0xffab4a,0,0,.028,g)
   }
   piece('deck',0,0,.388)
   const cart=trolley(d,-2.511,.046,.398,.865),other=meet?trolley(d,2.511,.025,-.12,.801,orange):null
   if(meet){cart.position.z=.85;other.position.z=-.113}
   for(let j of [-1,1])rod([j*2.163,0,-.868],[j*2.163,1.775,-.868],.064,steel)
   const label=plaque('',[0,4.196,0],hi)
   const sec=travel?[0,3,4]:meet?[0,4,6]:reverse?[0,2,4]:stop?[0,4,6]:[2,3.5,5]
   const desc=travel?'出发 读图中两段路程和对应时间。|第一段 标出 3 秒时的位置。|全程 应用总路程除以总时间。':meet?'起点 两车沿同一直线相向运动。|相遇 图线交点对应同一时刻的相同位置。|错开 继续前行，比较两车的位置。':reverse?'正向 蓝色部分所对应的速度为正。|折返 比较横轴上下两块三角形。|位移 速度和时间图像围成的面积要带正负号。':stop?'刹车 速度减小，路程仍在增加。|停下 速度为零后，图线斜率变为零。|六秒末 静止阶段还会继续增加路程吗？':'两秒末 读出小车在 2 秒时的路程。|中途 水平线表示路程没有变化。|五秒末 比较同一水平线两端读数。'
   function set(t){
     const a=Y(t),x=reverse?2*t*(4-t):a
     probe(t/T);cart.roll(-2.475+4.95*x/V)
     if(meet){q(t/T);other.roll(2.475-4.95*t/V)}
     label.set(dig(t,1)+' s  ·  '+(meet?'甲 '+dig(a,1)+' m    乙 '+dig(12-t,1)+' m':reverse?'v = '+dig(a-4,1)+' m/s':'s = '+dig(a,1)+' m'))
   }
   d.cursor(g.children.find(o=>o.isMesh&&o.material.map),p=>set(T*clamp((p.x-A(0))/(A(1)-A(0)))))
   return steps(desc,()=>{},{view:[.077,.112,1],extent:[[0,4.578,0]],tween(i,f,u){set((1-u)*sec[f]+u*sec[i])}})
 }
 if(k===12){
   const L=2.741,theta=.576
   piece('deck',0,0,0)
   const plane=rig(-3.492+L*cos(theta)*.5,L*sin(theta)*.5-.038,0)
   plane.rotation.z=-theta;piece('slope',0,0,0,[L/5.95,.707,.91],0,plane)
   const cart=trolley(d,-2.941,.132,0,1.002)
   const x0=-3.492+L*cos(theta)
   const arrows=[0,1].map((_,i)=>vector([x0,.83+.374*i,0],[i?2.358:.544,.83+.374*i,0],i?mint:orange,root,.043))
   const tag=plaque('',[1.361,2.118,0],hi)
   const roll=l=>{const s=min(0,l)
    cart.roll(x0+s*cos(theta));cart.position.x+=max(0,l)
    cart.rotation.z=s<0?-theta:0;cart.position.y=.047-s*sin(theta)
   }
   return steps('同高度 两次从同一位置静止释放。|阻力较大 比较进入水平面后的滑行距离。|阻力较小 阻力减小时，速度减小得更慢。',i=>{
    arrows.forEach((a,j)=>a.visible=i>j);tag.set(['同一释放点','粗糙表面','更光滑的表面'][i])
   },{view:[.125,.189,1],extent:[[0,2.774,0]],ms:.88,tween(i,f,t){const p=[-2.067,.544-x0,2.358-x0];roll(p[f]*(1-t)+p[i]*t)}})
 }
 if([13,14,15,24,85,95].includes(k)){
   const books=k===13||k===24,dual=k===85,staticF=k===15,slant=k===95
   const deck=piece('footplate',0,0,0,[1.76,1.019,1.092])
   const body=rig(dual?-.819:0,.03,0,1.067)
   const load=piece(books?'textbooks':'oakBox',0,0,0,1,0,body)
   if(dual){piece('oakBox',1.583,0,0,[1,1.483,1],0,body).material.color.set(0xa7deff)
    fixed('2 kg',0,.394,.603,.979,.354,textInk,body,'#fff7df')
    fixed('3 kg',1.594,.563,.603,.979,.354,textInk,body,'#f2fbff')}
   const up=vector([0,.326,0],[0,2.121,0],blue,body,.047)
   const down=vector([0,.326,0],[0,-1.469,0],orange,body,.047)
   const right=vector([.78,.413,0],[2.784,.413,0],blue,body,.047)
   const left=vector([-.782,.413,0],[-2.786,.413,0],red,body,.047)
   const w=piece('massGram',0,.765,0,1,0,body)
   const text=plaque('',[0,2.986,0],hi)
   const notes={13:'研究对象 把书作为研究对象。|重力 箭头从书的重心竖直向下。|支持力 同一物体受大小相等、方向相反的两个力。',14:'控制变量 保持接触面的材料和粗糙程度相同。|增大压力 在木块上放砝码，只改变压力。|拉力 水平匀速拉动，读数等于滑动摩擦力大小。',15:'推力 推力向右，箱子仍静止。|摩擦力 在水平方向找另一个力。|平衡 两个箭头大小相同、方向相反。',24:'托书 手的作用力方向竖直向上。|水平走 注意书的高度有没有变化。|比方向 看位移在力的方向上有没有分量。',85:'整体法 两个物块一起加速，先求共同的加速度。|隔离乙 推力只直接作用在甲上。|接触力 甲给乙的水平力使乙产生共同的加速度。',95:'拉力 找出拉力与位移方向的夹角。|投影 分解出沿水平方向的分力。|位移 做功只用到沿位移方向的分量。'}
   const pulls=slant?broken([1.693,.432,.573],[1.693,2.008,.573],steel,body):null
   return steps(notes[k],n=>{
     const flag=k===13||k===24
     up.visible=k===24||k===13&&n===2
     down.visible=k===13&&n>0
     left.visible=(staticF&&n>0)||k===14&&n===2||dual&&n===2
     right.visible=!books||k===24&&n===2
     w.visible=k===14&&n>0
     const x=k===24?[-1.368,0,1.376][n]:slant?[0,0,.924][n]:0
     body.position.x=dual?-.84:x
     if(dual){
       right.set([-2.456,.461,0],[-.764,.461,0]);right.visible=n!==1
       left.set([.757,.962,.64],[1.767,.962,.64])
       load.material.color.set(n===1?0x8b96a3:0xffffff)
     }
     if(slant){
       right.set([.76,.435,.58],[1.693,2.049,.58])
       left.set([.76,.435,.58],[1.693,.435,.58]);left.visible=pulls.visible=n>0
     }
     if(flag){
       down.set([0,.345,.926],[0,-1.368,.926]);up.set([0,.345,.932],[0,2.058,.932])
       right.set([0,.345,.941],[1.806,.345,.941]);right.children.forEach(o=>o.material.color.set(orange))
     }
     if(flag){up.visible=k===24||n===2;down.visible=k===13&&n>0;right.visible=k===24&&n===2}
     text.set(({13:['书静止','重力 G','支持力 N'],14:['匀速拉动','增大压力','拉力与摩擦力'],15:['水平推力 3 N','静摩擦力','水平合力为零'],24:['竖直向上','水平位移 5 m','夹角 90°'],85:['外力 10 N','观察乙','乙的合外力'],95:['20 N  ·  60°','水平分力','水平移动 3 m']})[k][n])
   },{view:[.082,.206,1],extent:[[0,3.369,0],[0,k===13?-1.603:-.573,0]]})
 }
 if(k===16){
   brick(6.873,.338,2.622,0xc0e3fb,0,-.141,0,.122)
   brick(6.586,.15,2.586,white,0,-.046,0,.072)
   piece('skis',0,.013,0)
   const skier=figure(d,0,.202,.008,1.427,root,orange)
   const pressure=vector([0,3.06,0],[0,.029,0],red,root,.058)
   const surface=plaque('0.30 m²',[1.989,.54,0],hi)
   const indicated=[-1,1].map(s=>brick(4.94,.057,.536,orange,0,.025,s*.432))
   return steps('两块雪板 总压力包括人和雪板的重力。|接触面 使用两块板与雪地接触的总面积。|平均压强 把 600 N 均匀分摊在 0.30 平方米上。',n=>{
    skier.visible=n===0;pressure.visible=n===2
    surface.set(['600 N','总面积 0.30 m²','F / S'][n]);indicated.forEach(v=>v.visible=n>0)
   },{view:[.341,.54,1],extent:[[0,3.145,0]]})
 }

 if(k===25){
   piece('footplate',0,0,0,[1.694,1,1])
   const groups=[]
   for(const [x,col,m,t]of [[-1.628,blue,300,5],[1.628,mint,400,8]]){
     piece('bearing',x,.023,-.389)
     rod([x,.188,-.389],[x,4.017,-.389],.069,steel)
     rod([x-.354,3.851,-.389],[x+.354,3.851,-.389],.064,steel)
     const g=rig(x,.106,.088)
     brick(1.54,.751,.951,col,0,.418,0,.091,g)
     fixed(m+' J',0,.413,.481,1.164,.414,'white',g)
     const thread=rod([x,3.845,.07],[x,.918,.07],.024,tan)
     const label=plaque(t+' s',[x,4.311,0],hi)
     groups.push(q=>{g.position.y=.106+min(q/t,1)*2.684;segment(thread,[x,3.845,.07],[x,g.position.y+.778,.07]);label.set(dig(min(q,t),1)+' s')})
   }
   fixed('甲',-1.679,-.118,1.067,.445,.256,'white')
   fixed('乙',1.679,-.118,1.067,.445,.256,'white')
   return steps('总功 先分别记录做功的大小和总时间。|五秒 甲已完成，乙按匀速示意仍在上升。|八秒 用各自的功除以完成时间，比较平均功率。',()=>{},{extent:[[0,4.837,0]],tween(i,f,t){const a=[0,5,8];groups.forEach(fn=>fn(a[f]*(1-t)+a[i]*t))}})
 }
 if(k===26){
   piece('deck',-.675,-.861,0,[.769,1,1])
   poly([[-.64,-.861],[.64,-.861],[.091,1.026],[-.091,1.026]],.629,steel,-1.183,0,0)
   const A=[-1.183,1.027,.321],Q=[1.87,1.027,.321],B=[2.198,3.915,.321]
   brick(5.237,.185,.524,brass,-.54,1.022,0,.06)
   disk(.17,.13,navy,...A,root,true)
   const col=[cos(1.077),sin(1.077),0]
   const offset=(p,n)=>p.map((x,i)=>x+col[i]*n)
   vector(Q,offset(Q,2.318),red,root,.048)
   const X=offset(Q,-(Q[0]-A[0])*col[0]),arm=vector(A,X,blue,root,.039)
   const extended=broken(offset(Q,-2.082),Q,red,root,.174,.021)
   plaque('支点',[-1.46,1.484,0],hi)
   const r=rig(...X)
   const t=atan2(A[1]-X[1],A[0]-X[0]);r.rotation.z=t
   wire([[.28,0,.042],[.28,-.28,.042],[0,-.28,.042]],.024,blue,r)
   const tag=plaque('力臂',[-.329,.133,.55],hi)
   return steps('支点 先找到转动中心和斜拉力的方向。|作用线 沿拉力方向的反向延长作用线。|垂线 从支点向作用线作垂线，标出直角。',i=>{extended.visible=i>0;tag.visible=r.visible=arm.visible=i===2},{view:[.019,.049,1],extent:[[0,-1.214,0],[0,3.683,0]]})
 }
 if(k===28||k===83){
   const theta=PI/6,co=cos(theta),so=.5
   const pivot=rig(-.162,1.668,0)
   piece('deck',0,.018,0);piece('slope',0,0,0,1,0,pivot)
   pivot.rotation.z=theta
   const pole=2.771
   rod([pole*co-.162,.073,-.043],[pole*co-.162,3.058,-.043],.093,steel)
   const body=rig(0,.115,0,.932,0,pivot);piece('oakBox',0,0,0,1,0,body)
   const pull=vector([.83,.374,.004],[2.358,.374,.004],blue,body,.048)
   const G=vector([0,.42,.727],[-1.076,.42-2.152*co,.727],orange,body,.046)
   const comp=vector([0,.42,.727],[-1.076,.42,.727],red,body,.046)
   const perp=vector([0,.42,.727],[0,.42-2.152*co,.727],red,body,.046)
   const fuse=[broken([-1.076,.42,.727],[-1.076,.42-2.152*co,.727],red,body),broken([0,.42-2.152*co,.727],[-1.076,.42-2.152*co,.727],red,body)]
   if(k===83)pull.set([0,.42,.727],[1.076,.42,.727])
   const desc=plaque(k===83?'20 N':'40 N',[-1.934,3.41,.21],hi)
   plaque('30°',[-1.927,.34,.877],warm)
   return steps(k===28?'沿斜面 货物重 60 N，拉力沿斜面向上。|算总功 拉力作用的距离是斜面长 2 m。|算有用功 重力势能只取决于竖直升高的 1 m。':'画重力 把 20 N 的重力竖直向下画出。|沿斜面 把重力分解到平行、垂直斜面的方向。|静摩擦 沿斜面的合力为零，摩擦力阻止下滑。',i=>{
     body.position.x=k===83?0:[-1.621,-.731,.716][i]
     G.visible=k===83||i===2;pull.visible=k===28||i===2
     for(const o of [comp,perp,...fuse])o.visible=k===83&&i>0
     desc.set(k===28?['40 N ↗','沿面 2 m','升高 1 m'][i]:['重力 20 N','平行分量','静摩擦力'][i])
   },{view:[.098,.154,1],extent:[[-3.91,4.297,0],[3.67,-.323,.01]]})
 }
 if(k===29){
   piece('deck',0,.011,0)
   const start=-2.99
   const y=x=>.112+2.57*clamp(-x/2.936)**2
   for(const z of [-.207,.207])tube(Array.from({length:35},(_,i)=>{const x=start+6.176*i/34;return [x,y(x),z]}),.053,alloy,root,{},80)
   for(let i=0;i<6;i++)rod([start+i*.43,.041,0],[start+i*.43,y(start+i*.43),0],.051,navy)
   brick(.133,1.34,1.18,blue,3.19,.681,0)
   const spring=coil([0,0,0],[1,0,0],.277,brass,11,.039)
   spring.rotation.z=PI;spring.position.set(3.093,.448,0)
   const bead=ball(.397,orange,0,1,0,root,{metalness:.301})
   const label=plaque('重力势能',[-1.15,3.062,.172],warm)
   const seat=brick(.093,.799,.796,steel,1,.499,0)
   return steps('高处 从静止开始时，小球具有重力势能。|最低处 在水平面接触弹簧前，速度最大。|最大压缩 弹簧被压缩，小球速度减为零。',i=>label.set(['重力势能','动能','弹性势能'][i]),{view:[.21,.247,1],extent:[[-3.611,3.753,.193]],ms:.916,tween(i,f,u){
     const stops=[-2.599,.31,1.929],x=stops[i]*u+stops[f]*(1-u)
     bead.position.set(x,y(x)+.414,0)
     seat.position.x=max(.733,x+.437)
     spring.scale.x=3.079-seat.position.x
   }})
 }
 return chase(d,k)
}


function chase(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===75){
   piece('deck')
   const person=figure(d,-2.657,.017,.312,1.328)
   const first=vector([-2.657,.324,.645],[2.548,.324,.645],blue,root,.041)
   const last=vector([2.548,.64,.645],[.813,.64,.645],orange,root,.041)
   const total=vector([-2.657,1.217,.645],[.813,1.217,.645],mint,root,.048)
   const txt=plaque('向东 30 m',[0,2.986,0],hi)
   return steps('向东 标出初末位置，取向东为正。|返回 第二段位移为 −10 米。|总位移 算平均速度时，位移与路程有区别。',i=>{
    total.visible=i===2;last.visible=i===1;first.visible=i<2
    person.position.x=[2.548,.813,.813][i];person.rotation.y=i?PI:0;txt.set(['向东 30 m','向西 10 m','用时 20 s'][i])
   },{extent:[[0,3.389,0],[-3.591,-.143,0],[3.559,0,0]]})
 }
 if(k===78||k===97){
   const time=k===78
   piece('footplate',-.393,-.764,0,[1.741,1.072,1.036])
   const g=rig(0,1.237,0)
   for(let s of [-1,1])rod([s*2.612,.161,-.157],[s*2.612,-1.937,-.157],.074,steel,g)
   brick(6.547,1.056,.094,0xf4dba2,0,0,0,.024,g)
   brick(6.651,.762,.058,0xffeed6,0,0,.083,.02,g)
   const points=time?[-2.346,-.635,2.346]:Array.from({length:9},(_,i)=>-3+.302*i+.055*i*i)
   const pieces=points.map((x,i)=>disk(.065,.044,navy,x,.068,.135,g,true))
   for(const [i,x]of points.entries())if(time||i===2||i===6)fixed(time?'ABC'[i]:i===2?'P':'Q',x,-.178,.146,.352,.328,hi,g)
   const marker=rig(0,1.113,.243)
   const notes=plaque('',[0,-.062,.217],hi)
   const range=(low,high,col=blue)=>{
    const x=points[low],z=points[high]
    const q=rig(0,0,0,1,0,g)
    rod([x,.893,.101],[z,.893,.101],.023,col,q)
    for(const v of [x,z])wire([[v,.155,.141],[v,.971,.152]],.018,col,q)
    return q
   }
   const a=time?range(0,1):range(1,3),b=time?range(1,2,orange):range(5,7,orange)
   if(time)fixed('AC = 16 cm',0,1.247,.124,1.776,.417,hi,g)
   else fixed('相同时间间隔',0,1.246,.151,2.464,.448,hi,g)
   return steps(time?'找中点 B 在时间上正好位于 A、C 中间。|合时间 两个相邻间隔合计 0.20 秒。|用平均 在匀变速运动中，用 AC 的平均速度代表 B 点速度。':'第一点 选取 P 点前、后等时的两个点。|第二点 用相同方法估计 Q 点的瞬时速度。|做比较 速度都来自实测纸带，避免拿待验关系反推。',n=>{
    a.visible=time||n!==1;b.visible=n>0;notes.set(time?['Δt = 0.10 s','2Δt = 0.20 s','v = AC / (2Δt)'][n]:['取 P 两侧','取 Q 两侧','比较实际间距'][n])
   },{view:[.092,.166,1],extent:[[0,2.731,0]]})
 }
 if(k===80||k===88){
   const arc=k===88
   piece('deck')
   const a=-2.471
   rod([a,0,-.758],[a,4.03,-.758],.074,navy)
   const P=(v,t)=>arc?[a+v*t,3.8-3.537*t*t,0]:[0,.242+3.63*4*t*(1-t),0]
   const speeds=arc?[2.612,5.186]:[0]
   const balls=speeds.map((v,j)=>{
     if(arc)tube(Array.from({length:30},(_,i)=>P(v,i/29)),.023,j?orange:blue)
     else broken([0,.179,0],[0,4.09,0],navy)
     for(let t=0;t<=1;t+=.125)ball(.054,j?orange:blue,...P(v,t))
     return ball(.213,j?orange:blue,...P(v,0))
   })
   const line=rod(P(0,0),P(1,0),.017,steel)
   const grav=vector([1.219,2,0],[1.219,1,0],red,root,.049)
   const tag=plaque(arc?'相同高度':'初速 20 m/s',[0,4.628,.072],hi)
   const reader=plaque('g',[2.12,1.69,0],warm)
   return steps(arc?'同高起抛 两个小球的水平初速度不同。|同一时刻 它们的竖直初速度和加速度是否相同？|落地 比较高度和水平射程。':'向上 速度向上，重力加速度向下。|最高点 瞬时速度为零，重力仍然存在。|下落 比较重力加速度在全过程中的方向。',i=>{
    line.visible=arc;grav.visible=reader.visible=!arc
    tag.set((arc?['同时起抛','同一时刻','相同落地时间']:['初速 20 m/s','寻找最高点','向下运动'])[i])
   },{extent:[[0,5.064,0],[0,-.733,0]],view:[.094,.094,1],ms:.858,tween(i,f,u){
    const t=.5*(i*u+f*(1-u))
    balls.forEach((o,j)=>o.position.fromArray(P(speeds[j],t)))
    if(arc)segment(line,[a,P(0,t)[1],0],[2.924,P(0,t)[1],0])
    else{
     const y=P(0,t)[1]
     tag.set(abs(t-.5)<.00001?'最高点  v = 0':'v = '+dig(20-40*t,1)+' m/s')
     grav.set([.871,y,.075],[.871,y-1.056,.075])
     reader.position.y=y-.419
     reader.set('g = 10 m/s²')
    }
   }})
 }
 if(k===81||k===82){
   piece('deck')
   rod([-2.918,0,0],[-2.918,2.219,0],.071,steel)
   piece('cleat',-2.918,1.158,0)
   const q=k===81,L=-2.742
   const material=q?coil([0,0,0],[4.175,0,0],.221,brass,17,.043):rod([0,0,0],[1,0,0],.037,red)
   material.position.set(q?L:L+.517,1.155,0)
   const tip=hoop(.126,.044,navy,0,1.159,0,true)
   const force=vector([0,1.158,0],[1.602,1.158,0],orange,root,.044)
   const arrows=[1,-1].map(i=>vector([0,1.158,0],[2.439,1.158+i*1.225,0],blue,root,.045))
   const label=plaque('10 cm',[-.514,2.839,.143],hi)
   if(q){
     const ruler=piece('ruler',-.178,.414,.19,.835);ruler.scale.y=.63
     for(let i=0;i<8;i++)fixed(2*i,(i-3.5)*.835-.178,.289,.271,.398,.271,textInk)
   }else rod([L,1.158,0],[L+.61,1.158,0],.026,navy)
   const mark=broken([.341,.181,.037],[.341,2.538,.037])
   return steps(q?'原长 在零刻度对齐时读取末端。|拉伸 施加 4 N 拉力，读末端刻度变化。|形变量 劲度系数用力除以伸长量，注意换成米。':'两力合拉 两根细绳把结点拉到 O。|作标记 记录 O 的准确位置。|改用一力 让橡皮条的结点回到相同位置。',i=>{
     const x=q?-.178-3.5*.835+(i?6:5)*.835:.341
     if(q){material.position.x=-.178-3.5*.835;material.scale.x=(x-material.position.x)/4.175}
     else segment(material,[L,1.158,0],[x,1.158,0])
     tip.position.x=x
     force.set([x,1.158,0],[q?3.31:2.8,1.158,0])
     force.visible=q?i>0:i===2;mark.visible=!q&&i>0;arrows.forEach((o,j)=>{o.set([x,1.158,0],[2.451,1.158+(j?-1:1)*1.19,0]);o.visible=!q&&i<2})
     label.set(q?['原长 10 cm','4 N · 12 cm','伸长 2 cm'][i]:['两根细绳','结点 O','等效拉力'][i])
   },{extent:[[-3.474,3.342,0],[3.46,-.473,0]],view:[.046,.109,1]})
 }
 if([84,96,98,99].includes(k)){
   piece('deck')
   const ballCase=k===98,hit=k===99
   const cart=ballCase?ball(.41,orange,-2,.491,0):trolley(d,-2.349,.034,.137,1.256)
   const obstacle=hit?trolley(d,0,.034,.137,1.256,orange):brick(.431,2.872,1.278,steel,2.83,1.429,0,.071)
   obstacle.visible=hit||ballCase
   const weight=piece('massGram',0,.734,0,1,0,cart)
   const velocity=vector([-2,1,0],[0,1,0],orange,root,.061)
   const label=plaque('',[0,2.719,0],hi)
   const guide=broken([0,0,0],[0,2.227,0],steel)
   return steps(({84:'同一合力 橙色箭头表示水平合力，保持不变。|加质量 增加一个砝码，比较加速度。|作图 对照 a = F / m，寻找成正比的两个量。',96:'初态 质量为 2 千克，初速度为 3 米每秒。|末态 比较速度变化时的动能。|做功 合力做功等于动能的变化量。',98:'入射 确立向右为正方向。|碰撞 受到的合力冲量使动量发生变化。|反弹 末速度需要带负号。',99:'碰撞前 等质量滑块，右边的一辆静止。|相碰 两车相碰后粘在一起。|共同运动 总质量加倍，总动量不变。'})[k],n=>{
    weight.visible=k===84&&n>0;guide.visible=hit
    label.set(({84:['合力不变','质量增大','a = F · (1/m)'],96:['2 kg · 3 m/s','2 kg · 5 m/s','W = ΔEₖ'],98:['＋5 m/s','碰撞','−3 m/s'],99:['2 m/s','粘连','共同速度']})[k][n])
   },{view:[.114,.217,1],extent:[[-3.728,3.15,0],[3.716,-.8,0]],ms:.678,tween(i,f,t){
     const n=i*t+f*(1-t)
     const x=hit?n<1?-2.687+n*1.42:-1.267+(n-1)*1.814:ballCase?n<=1?-2.511+n*4.715:2.204-(n-1)*3.02:k===96?-2.335+min(1,n)*2.777:-.826
     if(ballCase)cart.position.x=x;else cart.roll(x)
     if(hit)obstacle.roll(max(0,x+1.267))
     const length=k===84?1.913:k===96?1.205+.804*min(1,n):ballCase?(n<1?1.87:-1.122):n<1?1.695:.848
     velocity.set([x,1.556,0],[x+length,1.556,0])
     velocity.visible=!(hit||ballCase)||abs(n-1)>.042
   }})
 }
 if(k===86){
   const frame=rig(0,.103,0)
   for(const j of [-1,1])rod([1.608*j,.028,-1.677],[1.608*j,5.457,-1.677],.087,steel)
   const scale=weigh(d,0,.623,0,.798,frame)
   const actor=figure(d,0,.627,0,1.613,frame)
   const speed=vector([-2.411,3.316,0],[-2.411,1.534,0],blue)
   const push=vector([2.32,1.129,0],[2.32,2.996,0],orange)
   const note=plaque('电梯下行',[0,5.453,0],hi)
   brick(3.251,.19,3.019,navy,0,.098,0,.048,frame)
   return steps('运动方向 电梯仍向下运动。|减速 注意加速度与速度方向相反。|视重 考虑支持力与重力的合力方向。',i=>{
    frame.position.y=[1.316,.476,.124][i]
    speed.set([-2.411,3.652,0],[-2.411,1.138+i*.941,0]);push.visible=i>0;note.set(['向下运动','加速度向上','支持力增大'][i])
    scale.display.set(['v ↓','a ↑','N > mg'][i])
   },{view:[.184,.183,1],extent:[[-2.976,5.916,0],[2.971,0,.25]]})
 }
 if(k===89){
   const G=[-1.413,1.776,1.325],H=[1.863,1.776,.6625],sinB=(G[2]-H[2])/(H[0]-G[0]),cosB=sqrt(1-sinB*sinB)
   piece('deck')
   const ax=[G,H].map(([x,y,r],j)=>{
     rod([x,0,-.385],[x,y,-.385],.123,navy)
     const g=rig(x,y,0)
     piece('rotor',0,0,-.017,[r,r,1],0,g)
     rod([0,0,.139],[0,.927*r,.139],.049,j?orange:blue,g)
     fixed(j?'r':'2r',x+.383*r,y-.302,.146,.411,.312,textInk)
     return g
   })
   for(let h of [-1,1])rod([G[0]+G[2]*sinB,G[1]+G[2]*cosB*h,0],[H[0]+H[2]*sinB,H[1]+H[2]*cosB*h,0],.057,black)
   const stop=acosSafe(sinB)
   for(const [j,[x,y,r]]of [G,H].entries()){
    const pts=Array.from({length:38},(_,i)=>{const a=j?-stop+i*2*stop/37:stop+(2*PI-2*stop)*i/37;return [x+r*cos(a),y+r*sin(a),0]})
    tube(pts,.056,black)
   }
   const label=plaque('皮带不打滑',[.116,3.732,0],hi)
   return steps('半径 比较两个轮子的大小。|转一段 观察蓝针和橙针转过的角度。|线速度 轮缘速度相同，角速度与半径成反比。',()=>{},{view:[.152,.201,1],extent:[[0,4.176,0]],tween(i,f,t){
     const v=(i*t+f*(1-t))*PI*.5;ax[0].rotation.z=-v;ax[1].rotation.z=-2*v
   }})
 }
 if(k===91){
   const track=hoop(2.186,.357,steel,0,0,0,true)
   track.scale.z=.201;hoop(2.182,.017,white,0,0,.137,true)
   const car=trolley(d,2.186,0,.196,.905,orange)
   const vel=vector([0,0,0],[1,1,0],orange,root,.042),force=vector([0,0,0],[1,1,0],blue,root,.039)
   const legend=plaque('弯道俯视',[-.121,.137,.071],hi)
   return steps('转弯 蓝色箭头指向圆心，橙色箭头沿切线。|提速 相同弯道，所需向心力增大。|打滑 若最大静摩擦力不足，车辆偏离原轨迹。',n=>{
     const a=n===0?0:n===1?.923:1.59,r=n===2?2.819:2.263
     const x=r*cos(a),y=r*sin(a)
     car.position.set(x,y,.214);
     car.rotation.set(PI*.5,0,a+PI/2,'ZXY')
     vel.set([x,y,.879],[x-(n?1.851:1.148)*sin(a),y+(n?1.851:1.148)*cos(a),.879])
     force.set([x,y,.879],[.274*x,.274*y,.879]);legend.set(['水平弯道','所需向心力','偏离轨迹'][n])
   },{view:[.129,.146,1],extent:[[-3.388,3.747,0],[3.38,-2.719,.156]]})
 }
 if(k===92||k===93||k===94){
   if(k===94){
    const craft=rig(-1.531,.649,0,1.716)
    piece('moonlet',0,0,0,1,.511,craft)
    const pulse=ball(.147,amber,0,.647,0)
    const beam=vector([-.994,.658,.001],[3.053,.658,.001],orange,root,.036)
    const direction=vector([-2.777,-.472,.072],[-.613,-.472,.072],blue)
    const text=plaque('飞船参考系',[0,2.137,0],hi)
    fixed('v',-1.55,-.931,0,.416,.474,hi)
    return steps('飞船 光源沿前进方向发出光脉冲。|地面 不同惯性参考系分别测量真空光速。|比速度 光速不能用经典速度相加来求。',n=>{
     pulse.position.x=[-.66,1.061,2.581][n]
     text.set(['光脉冲','地面观察者','真空光速 c'][n]);beam.visible=n>0
    },{extent:[[-3.521,2.691,0],[3.463,-1.711,0]]})
   }
   const A=3.218,B=2.372,F=sqrt(A*A-B*B)
   if(k===92){
    const track=hoop(1,.012,steel,0,0,0,true)
    track.scale.set(A,B,1)
    const planet=ball(.238,blue,A,0,0)
    ball(.426,amber,F,0,0,root,{emissive:0x904409,emissiveIntensity:.611})
    const arrow=vector([A,0,0],[A,1.5,0],orange,root,.044),ray=rod([F,0,0],[A,0,0],.024,tan)
    const label=plaque('太阳 · 焦点',[F,.792,.257],warm)
    const pos=plaque('近日点',[0,0,0],hi)
    return steps('近日点 太阳在一个焦点上，比较两端的距离。|远日点 箭头表示轨道切线方向上的速度。|比较 同一行星越靠近太阳，运行速度越大。',n=>{
     const s=n===1?-1:1
     planet.position.x=s*A;segment(ray,[F,0,0],[s*A,0,0])
     arrow.set([s*A,0,0],[s*A,s===1?1.865:-1.865*(A-F)/(A+F),0])
     pos.set(n===1?'远日点':n===2?'运行较快':'近日点',[s*2.89,s===1?-.748:.684,.214])
    },{view:[.129,.252,1],extent:[[-3.917,-2.635,0],[3.917,2.638,0]]})
   }
   return earthOrbits(d)
 }
}
const acosSafe=x=>Math.acos(clamp(x,-1,1))
async function earthOrbits(d){
 const earth=await d.c.load('earth.glb')
 earth.scale.setScalar(.279);d.root.add(earth)
 const v=[]
 for(const [i,R]of [.799,3.196].entries()){
   d.hoop(R,.019,i?blue:mint,0,0,0,false)
   const y=i?-1:1
   const satellite=d.piece('moonlet',R*y,0,0,i?1.038:.686,.318)
   const a=d.vector([R*y,0,0],[R*y,0,-y*(i?.972:1.944)],orange,d.root,.052)
   v.push(a)
 }
 const note=d.plaque('内轨道 r',[0,1.787,0],hi)
 return d.steps('内轨道 标出从地心量得的轨道半径。|外轨道 外层半径是内层的四倍。|速率比较 圆轨道速率与轨道半径平方根成反比。',n=>{
    note.set(['内轨道 r','外轨道 4r','比较箭头长度'][n]);v.forEach((o,j)=>o.visible=n===2||n===j)
 },{view:[.188,.775,1]})
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

import {linePlot} from './motion.js'
import {gases} from './changes.js'
import {token} from './ions.js'
export const graphCases=[21,22,23,24,25,28,29,30,71,86,101,105,106,107,123,124,125,126,127,129,130,133,134,179,180,184]
const cue={
 21:'氢气 反应式中两份氢气参与反应。|氧气 氧气分子数是氢气分子数的一半。|产物 比较氢气和生成水的质量比。',
 22:'有效成分 把总质量按有效成分比例分开。|看杂质 杂质质量等于总质量减去有效成分。|换样品 用有效成分质量除以样品总质量。',
 23:'半摩尔 用题设条件下的气体摩尔体积换算。|两倍体积 把气体体积除以气体摩尔体积。|等温等压 比较单位体积内粒子的数目。',
 24:'第一组 观察反应一组后剩下哪些原料。|第二组 反应物的量除以各自计量数，再比较。|第三组 两种反应物能否恰好消耗完？',
 25:'逆反应 反写反应式，能量变化的方向也相反。|加倍 反应物和产物同时加倍，比较焓变大小。|分步 考虑两个能量变化的正负号后相加。',
 28:'消耗 A 反应速率的绝对值之比等于计量数之比。|生成 C 反应经过相同时间，观察生成物一侧。|相互比较 比较两条变化线斜率的绝对值。',
 29:'小于 平衡时反应商与平衡常数相等。|大于 观察反应商向平衡值的移动方向。|相等 宏观浓度稳定时微观反应仍在进行。',
 30:'压缩 气体分子数少的一侧更有利。|升温 把正反应放出的热量看作条件。|催化剂 同时改变正逆反应速率，比较平衡位置。',
 71:'起始 横坐标是时间，纵坐标是总质量。|前两分钟 记录这一段质量减少了多少。|后两分钟 时间相等，比较两个阶段的质量差。',
 86:'原有粒子 数清两种粒子的初始个数。|试配组 每次配组都需要两个 A 和一个 B。|余量 看剩下的粒子还能否再配成一组。',
 101:'矿石总量 样品中只有一部分是氧化铁。|选有效成分 先扣除不含铁的杂质。|取铁元素 只对氧化铁部分取铁元素的百分比。',
 105:'甲的排放 甲供能 100 MJ，排放 6 kg。|乙的排放 热量和总排放量都在增大。|统一基准 将两组排放量都折算到同样的能量。',
 106:'反应物 先读出甲烷质量和待求的氧气质量。|生成物 分别记录二氧化碳和水的质量。|总质量 反应前后各物质的总质量守恒。',
 107:'方案甲 从全部原料中扣除相同的产品量。|方案乙 对照两种方案的投料量。|废物量 注意两种方案的产品质量完全相同。',
 123:'正反应 观察反应物和生成物的能量差。|反写 反写方程式时，焓变的符号怎样改变？|加倍 分析反应物的量加倍后焓变大小。',
 124:'断键 断开反应物的键需要吸收能量。|成键 形成生成物的键会释放能量。|净变化 从总吸收中减去总释放。',
 125:'反应物 读取反应前的能量。|峰顶 确定曲线的最高点。|逆反应 从产物能量出发，测量到峰顶的能量差。',
 126:'焓变 先把两个能量项的单位统一。|温度项 用绝对温度乘熵变。|自由能 从焓变中减去温度项，比较正负。',
 127:'起始 确认浓度轴的单位与起始值。|十秒后 从图中读出反应物浓度减小量。|生成速率 先除以时间，再比较计量数。',
 129:'正方向 每消耗两份 A，生成一份 B。|逆方向 逆向每消耗一份 B，生成两份 A。|同一物质 比较同一种物质两个方向的速率。',
 130:'反应式 找到每种物质的化学计量数。|平衡值 确认题目给出的是平衡浓度。|列式 反应物的方次与计量数有何关系？',
 133:'初始 只有一摩尔 A，没有 B。|平衡 每生成一份 B 消耗两份 A。|转化率 转化的量要与原来的量比较。',
 134:'低温 观察平衡常数的初始值。|升温 比较升温后常数变大还是变小。|方向 升高温度有利于吸热方向。',
 179:'最简式 最简式的式量是各原子相对质量之和。|分子离子峰 读出单电荷分子离子峰对应的质荷比。|倍数 用分子相对质量除以最简式的式量。',
 180:'看谱带 羟基的吸收可提示某一类结构。|一种可能 乙醇分子中有羟基。|另一可能 比较同样含羟基的另一种物质。',
 184:'理论产量 先区分目标产物和副产物。|实际产量 实际收集的是哪一种产物？|产率分母 求产率应与目标产物的理论量比较。'
}
function energy(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const setups={
  25:[[[0,80],'逆向 · kJ/mol'],[[160,0],'系数加倍 · kJ/mol'],[[80,0,30],'两步合成 · kJ/mol']],
  123:[[[80,0],'A → 2B'],[[0,80],'2B → A'],[[0,160],'4B → 2A']],
  124:[[[0,600],'断键 · kJ'],[[600,-130],'成键 · kJ'],[[0,600,-130],'能量差 · kJ']],
  126:[[[0,20],'ΔH · kJ/mol'],[[0,30],'TΔS · kJ/mol'],[[0,20,-10],'ΔH − TΔS · kJ/mol']]
 }
 if(k!==125){
   return station(d,cue[k],(g,i)=>{
     const [values,title]=setups[k][i]
     const a=min(...values),range=max(...values)-a
     const step=values.length>2?2.308:3.947
     piece('island',0,-.409,0,1,0,g)
     const height=val=>.346+2.182*(val-a)/range
     const X=j=>step*(j-(values.length-1)*.5)
     for(const [j,v]of values.entries()){
       const x=X(j),y=height(v)
       brick(1.631,.199,1.444,j===0?blue:j===values.length-1?mint:orange,x,y,0,.069,g)
       for(let s of [-1,1])rod([x+s*.592,-.37,0],[x+s*.592,y,0],.063,alloy,g)
       if(j===0)continue
       const from=values[j-1],xx=x-step*.5,h=height(from),delta=v-from
       for(const s of [-1,1])broken([s<0?X(j-1):x,s<0?h:y,0],[xx,s<0?h:y,0],steel,g)
       vector([xx,h,.024],[xx,y,.024],delta>0?orange:blue,g,.041)
       fixed((delta>0?'+':'−')+abs(delta),xx+.112,(h+y)/2,.307,1.19,.469,delta>0?warm:hi,g,'#f6fbff')
     }
     return title
   },{pitch:.226,yaw:-.173})
 }
 const {g,X,Y,sheet}=linePlot(d,0,0,0,6.157,3.869)
 sheet([[.095,'反应物'],[.5,'峰顶'],[.907,'产物']],[[0,0],[.2,20],[.5,50],[1,100]],'','kJ/mol')
 const values=x=>x<.5?.2+.8*(.5+.5*cos(PI*clamp((.5-x)/.291))):.5+.5*(.5+.5*cos(PI*clamp((x-.5)/.291)))
 tube(Array.from({length:138},(_,i)=>[X(i/137),Y(values(i/137)),.056]),.042,blue,g,{},147)
 const marker=ball(.113,orange,0,0,.083,g)
 const arrow=vector([X(.866),Y(.5),.084],[X(.866),Y(1),.084],orange,g,.031)
 const notes=plaque('反应物',[0,2.781,0],hi)
 return steps(cue[k],n=>{
   arrow.visible=n===2
   const x=[.095,.5,.905][n];marker.position.set(X(x),Y(values(x)),.082)
   notes.set(['20 kJ/mol','100 kJ/mol','从 50 到 100'][n])
 },{view:[.071,.112,1],extent:[[0,3.297,0]]})
}
function plots(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if([25,123,124,125,126].includes(k))return energy(d,k)
 if(k===179||k===180){
   const IR=k===180
   return station(d,cue[k],(g,i)=>{
     if(IR&&i){
      const ethanol=i===1
      const mol=molecule(d,ethanol?'ethanol':'methanol',g,{highlight:ethanol?[2,8]:[1,5],selectable:false})
      return {title:ethanol?'CH₃CH₂OH':'CH₃OH',legend:legend(['O','C','H'])}
     }
     piece('spectrometer',0,0,0,1,0,g)
     const display=imageSurface(4.722,2.418,-.231,1.709,.746,g,848)
     display.paint(({text,line,rect})=>{
       rect(0,0,4.719,2.412,.03,'#f1f9ff')
       line([-1.839,-.743],[2.109,-.743],textInk,.019);line([-1.839,-.743],[-1.839,1.037],textInk,.019)
       const X=q=>-1.826+q*3.83
       for(let j=0;j<5;j++){
         const v=j/4
         text(IR?4000-j*750:j*20,X(v),-.937,.161,textInk)
       }
       if(!IR){
         text('m/z',1.984,-.502,.171,textInk)
         line([X(.75),-.747],[X(.75),.673],warm,.068)
         text('60',X(.75),.86,.227,warm)
         text('仅示分子离子峰',-.719,.763,.219,hi)
       }else{
         text('O—H',X(.199),.823,.225,warm)
         text('波数 / cm⁻¹',1.201,-.341,.185,hi)
         const Y=v=>.637-.976*exp(-((v-.194)**2)/.0046)
         for(let t=0;t<110;t++)line([X(t/110),Y(t/110)],[X((t+1)/110),Y((t+1)/110)],hi,.032)
       }
     })
     return (IR?['红外 · 局部示意']:['CH₂O · 式量 30','质荷比 60','60 ÷ 30'])[i]
   },{pitch:.106,yaw:-.127})
 }
 const mass=k===71,conc=k===127,eq=k===134
 const {g,X,Y,sheet,trace,cursor}=linePlot(d,0,0,0,6.324,3.542)
 let fn=x=>x
 if(mass){
   sheet([[0,0],[.5,2],[1,4]],[[0,92],[.25,94],[.5,96],[.75,98],[1,100]],'min','g')
   fn=x=>x<=.5?1-x:.75-.5*x
   trace([[0,1],[.5,.5],[1,.25]])
 }else if(conc){
   sheet([[0,0],[1,10]],Array.from({length:6},(_,j)=>[j/5,dig(j*.2)]),'s','mol/L')
   fn=x=>.8-.4*x
   broken([X(0),Y(.8),.063],[X(1),Y(.4),.063],blue,g,.147,.026)
 }else if(eq){
   sheet([[.19,'较低温度'],[.816,'较高温度']],Array.from({length:5},(_,j)=>[j/4,j*5]),'','K')
   fn=x=>x<.5?1:.25
   for(const [x,y] of [[.19,1],[.816,.25]])brick(.542,Y(y)-Y(0),.083,x<.5?blue:orange,X(x),(Y(0)+Y(y))/2,.063,.013,g)
 }else{
   sheet([[0,'始'],[1,'末']],[[1,'多'],[0,'少']],'t','c')
   for(let j=0;j<3;j++){
      const y0=[.874,.931,.021][j],y1=[.364,.676,.786][j]
      const col=[blue,orange,mint][j]
      trace([[0,y0],[1,y1]],col)
      fixed('ABC'[j],X([.674,.498,.467][j]),Y((y1-y0)*[.674,.498,.467][j]+y0)+[.135,.164,-.158][j],.129,.388,.359,textInk,g,'#fff')
   }
   fn=x=>.874-.51*x
 }
 const mark=cursor(fn)
 const head=plaque('',[0,2.558,0],hi)
 return steps(cue[k],i=>{
    mark(eq?i?.816:.19:conc?i?1:0:i*.5)
    head.set((mass?['100 g','96 g','94 g']:eq?['K = 20','K = 5','温度升高']:conc?['0.80 mol/L','0.40 mol/L','2A → B']:['2A + B → 3C','相同时间','相对浓度示意'])[i])
 },{extent:[[0,3.067,0]],view:[.111,.122,1]})
}

export async function chemgraphs(c,k){
 const d=await desk(c,'hardware wetlab analyst')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if([25,28,71,123,124,125,126,127,134,179,180].includes(k))return plots(d,k)
 return station(d,cue[k],(g,i,L)=>{
   const {dish,beaker,granules}=L
   const P=(id,x=0,y=0,z=0,size=1)=>piece(id,x,y,z,size,0,g)
   const board=(w=1)=>P('island',0,0,0,[w,1,1])
   const cap=(s,x,y,z=.226,w=1.787,col=textInk)=>fixed(s,x,y,z,w,.396,col,g,'#f3f9fe')
   const B=(s,x,y,r=.46,col=blue)=>token(d,g,s,x,y,0,r,col)
   const arrow=(x,y,X,Y,col=orange,r=.039)=>vector([x,y,.193],[X,Y,.193],col,g,r)
   if(k===21||k===106){
     board()
     const ch4=k===106
     const doses=ch4?['methane','oxygen','carbon','water']:['hydrogen','oxygen','water']
     const labels=ch4?['16 g','?','44 g','36 g']:['2H₂','O₂','2H₂O']
     for(const [j,id]of doses.entries()){
       const x=(j-(doses.length-1)*.5)*(ch4?1.624:2.216)
       const n=ch4?j===1||j===3?2:1:j===1?1:2
       for(let h=0;h<n;h++)molecule(d,id,g,{xyz:[x,.951+1.344*h,0],size:id==='carbon'?.39:id==='hydrogen'?.883:.56,selectable:false})
       const mark=(ch4?i===2||floor(j/2)===i:i===j)
       cap(labels[j],x,.214,.252,1.28,mark?warm:textInk)
       if(mark)hoop(ch4?.703:.831,.035,orange,x,.081,0,false,g)
     }
     return (ch4?['CH₄ + 2O₂','CO₂ + 2H₂O','反应物 → 生成物']:['氢气与水','氧气与水','4 : 32 : 36'])[i]
   }
   if(k===22||k===101||k===184){
     const percent=k===22?[.8,.8,.75][i]:k===184?[.8,.6,.6][i]:[1,.8,.56][i]
     const N=k===101?100:20,n=round(percent*N)
     const M=k===101?10:5,unit=k===101?.371:.664
     const wall=rig(-1.417,1.794,0,1,0,g)
     brick(M*unit+.226,unit*N/M+.24,.205,navy,0,0,-.174,.116,wall)
     for(let j=0;j<N;j++)brick(unit*.937,unit*.937,.238,j<n?mint:k===184&&j<.8*N?orange:alloy,(j%M-(M-1)/2)*unit,((N/M-1)/2-floor(j/M))*unit,0,.042,wall)
     const x=1.911
     const dishSize=k===101?1.139:1.029
     const pan=dish(g,x,.383,0,dishSize)
     granules(pan,52,.775,.527,.112,k===101?iron:chalk,'chip')
     const title=k===22?['50 g × 80%','50 g − 40 g','60 g / 80 g']:k===101?['100 t 矿石','80% Fe₂O₃','氧化铁中 70% 为铁']:['理论 80 g','实际 60 g','产率 = 实际 / 理论']
     const sub=k===22?['有效成分','杂质','求纯度']:k===101?['矿石','氧化铁','铁元素']:['80 g','60 g','60 ÷ 80']
     cap(sub[i],x,2.056,.036,2.382,wet)
     return title[i]
   }
   if(k===23){
     board()
     const n=[3,12,6][i]
     gases(d,g,L,-1.613,0,i?'nitrogen':'oxygen',n,i?'N₂':'O₂',.754+n*.231)
     gases(d,g,L,1.613,0,'oxygen',6,'1 mol',.754+6*.231)
     cap(['0.50 mol','44.8 L','22.4 L'][i],-1.611,1.721+n*.233,0,1.948,hi)
     return '标准状况 · 22.4 L/mol'
   }
   if(k===24||k===86){
     const excess=k===86
     const A=excess?7:i===0?1:2,Bcount=excess?4:i===2?4:3
     if(!excess){
       for(let j=0;j<2;j++){
        const y=(.5-j)*1.739
        brick(5.721,1.453,.238,navy,0,y,-.231,.072,g)
        if(j<A)B('A',-1.701,y,.484)
        if(j*2<Bcount)B('B',.303,y,.491,orange)
        if(j*2+1<Bcount)B('B',1.703,y,.491,orange)
       }
       return ['1 A + 3 B','2 A + 3 B','2 A + 4 B'][i]
     }
     for(let j=0;j<3;j++){
       const x=j*2.097-2.089
       brick(1.909,2.169,.205,!i?alloy:navy,x,.352,-.191,.092,g)
       B('A',x-.399,-.062,.358);B('A',x+.399,-.062,.358);B('B',x,.834,.363,orange)
     }
     B('A',-.525,-1.346,.364);B('B',.525,-1.346,.364,orange)
     if(i===2)hoop(1.018,.041,orange,0,-1.357,-.056,true,g).scale.y=.507
     return ['7 A 与 4 B','2 A + 1 B','剩余粒子'][i]
   }
   if(k===29||k===130||k===129||k===133||k===30){
     if(k===29){
       const x=[-2.133,2.133,0][i]
       brick(6.021,.213,.372,navy,0,0,0,.073,g)
       for(let j=-10;j<=10;j++)box(.039,j%5?.179:.307,.062,steel,j*.271,.143,.031,g)
       B('K',0,-.656,.453,mint)
       B('Q',x,.776,.471,blue)
       if(i!==2)arrow(x*.755,.765,0,.765,orange)
       else{arrow(-1.926,1.442,1.821,1.442,mint);arrow(1.821,-1.386,-1.926,-1.386,mint)}
       cap('较小',-2.211,-.727);cap('较大',2.211,-.727)
       return ['Q ＜ K','Q ＞ K','Q = K'][i]
     }
     const start=k===133&&i===0
     const a=k===129?['消耗 0.6','生成 0.6','A 的速率相等']:k===130?['反应物','0.5 mol/L','[A]²']:k===30?['2 份气体','升温 · 逆向','正反应加快']:['1 mol A','剩余 A','转换 A 的量']
     const b=k===129?['生成 0.3','消耗 0.3','B 的速率相等']:k===130?['生成物','0.2 mol/L','[B]']:k===30?['1 份气体','少量转回 A','逆反应加快']:['0 mol B','生成 0.3 mol B','生成 B 的量']
     const first=k===30?i!==1:k===129?i!==1:true,second=start?false:k===30?i>0:k===129?i!==0:true
     B('A',-2.204,.766,.574);B('A',-2.204,-.628,.574)
     if(!start)B('B',2.191,.071,.737,mint)
     if(first)arrow(-1.169,.369,1.189,.369,orange)
     if(second)arrow(1.189,-.278,-1.169,-.278,blue)
     cap(a[i],-2.198,-1.603,.06,2.569,hi);cap(b[i],2.191,-1.603,.046,2.557,wet)
     return k===30?['体积减小 · 以 2A ⇌ B 为例','升温 · 正反应放热','催化剂降低活化能'][i]:'2A ⇌ B · 计量关系'
   }
   // Compare schemes on the same scale even when their gross totals differ.
   const energy=k===105
   board()
   for(let s of [-1,1]){
      const x=1.588*s
      const inQ=s<0?energy?100:125:150,outQ=s<0?6:7.5
      const h=energy?(i===2?1.899*outQ*100/(6*inQ):outQ*.322):2.523*inQ/150
      const low=energy?0:2.523*100/150
      if(low)brick(1.313,low,1.033,mint,x,low/2,0,.064,g)
      brick(1.313,h-low,1.033,energy?blue:orange,x,(h+low)/2,0,.052,g)
      cap(energy?(i===2?(outQ*100/inQ)+' kg':outQ+' kg'):inQ+' kg',x,h+.426,.111,1.831)
      cap(s<0?'甲':'乙',x,.553,.61,.82)
      if(i===2||s===2*i-1)hoop(1.018,.038,orange,x,.073,0,false,g)
   }
   return (energy?['供能 100 MJ','供能 150 MJ','按 100 MJ 折算']:['产品 100 kg','产品 100 kg','橙色部分为废物'])[i]
 },{pitch:.168,yaw:-.154})
}

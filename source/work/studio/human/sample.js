import {arc,blue,orange,teal,sand,red,lilac,ink,clamp,hue,rad} from './easel.js'
import {rack,digits,notes} from './algebra.js'
const {min,max,sqrt,cos,sin,abs,round,PI,floor,ceil}=Math
export const statistics=[48,49,50,51,52,53,54,62,118,119,120,121,122,123,124,176,177,178,181,182,183,184,185,186,188,189,190,191,192,194]
const letters='甲乙丙丁戊'
const cold=0xb5c6de
export function sample(d,j,id){
 const {b,layers,txt,brick,line,dash,script,surface,tile,touch,change,region,arrow,rivet,path,disc}=d
 const {rail,live,interval,bar,knot}=rack(d)
 const title=live(0,1.981,7.42,.587,.4)
 const explain=live(0,-1.96,7.43,.511,.336)
 const arrowLine=(a,z,color=ink,stage=0)=>d.line(a,z,color,.027,.091,layers[stage])
 if(id===188){
   const box=[],numbers=[420,360,300]
   for(let i=0;i<3;i++){
    const x=(i-1)*2.516,k=numbers[i]/60,col=[blue,teal,orange][i]
    txt(['高一','高二','高三'][i]+'   '+numbers[i],x,1.29,col,.292)
    for(let n=0;n<k;n++)for(let m=0;m<2;m++)box.push([bar(x+(m-.5)*.966,.795-n*.331,.91,.268,col),col,n])
   }
   change(n=>{
    title(n?'等比例抽样    90 / 1080':'三个年级    共 1080 人')
    for(const [q,c] of box)q.scale.x=n===2?1/12:1
    explain(['每块表示 30 人，高一有 14 块','先求总样本人数占总人数的比例','高一抽取人数  420 × 90 / 1080'][n],teal)
   })
   return notes('分层','同色块表示来自同一年级。','求比例','各年级使用同一个抽样比例。','看缩放','各块宽度都按相同比例缩小。')
 }
 if([48,120,49,189].includes(id)&&!(id===189||id===49&&j===2)){
   const dots=[],layout=id===120?6:8,cc=id===120?12:10,mark=id===49?(j?20:12):5
   for(let n=0;n<layout;n++)for(let i=0;i<cc;i++){
    const x= (i-(cc-1)/2)*(cc===10?.525:.52),y=((layout-1)/2-n)*(cc===10?.393:.445)
    const dot=disc(.145,.142,blue,x,y,.056)
    dots.push([dot,n*cc+i,n])
   }
   change(n=>{
    for(const [dot,i,row] of dots){
     let shade=blue
     if(id===120)shade=(n===0?row===0:n===1?row===2:i%12===row||i%12===11-row)?orange:[0x7db8fc,0x4ca499,0x8465d9][floor(row/2)]
     else if(id===49)shade=i<mark?orange:n===2?cold:blue
     else shade=n===2?![6,14,31,46,63].includes(i)?cold:orange:[16,23,44,59,72].includes(i)?orange:blue
     dot.material.color.set(shade)
    }
    title(id===120?'分布示意    每两行代表一个年级':id===49?'80 人   ·   每点代表 1 人':'全校 800 人   ·   每点代表 10 人')
    explain((id===120?['只在校队里选取','只在一个班级里选取','跨年级随机选取，兼顾不同人群']:id===48?['研究对象是全校所有人的身高','橙色标出了样本所代表的 50 次测量','另一次抽样，同样有 50 个数据']:['橙色表示目标组','观察每行 10 人，共有 8 行',j?'组内人数 = 80 × 25%':'这一组所占比例 = 12 / 80'])[n],teal)
   })
   if(id===120)return notes('校队','先只向常参加训练的人提问。','一个班','仅限一个班级会漏掉哪些人？','分层选','从不同年级中随机抽取。')
   if(id===48)return notes('总体','每个点代表 10 人的身高记录。','样本','注意区分测量值与记录个数。','再抽一次','抽到的人可以改变，样本容量保持不变。')
   return notes('频数','点的数量代表调查人数。','数一数','先数完整的行，再数余下的点。','频率','把组内人数与总人数相比。')
 }
 if(id===189||id===49){
   const K=id===189
   title(K?'频率密度 × 组距':'频数密度 × 组距')
   const x0=-2.214,w=.755,h=.446,y0=-1.336
   arrow([x0-.241,y0],[2.96,y0],ink,.03);arrow([x0,y0-.184],[x0,1.575],ink,.03)
   for(let n=0;n<=6;n++){
    txt(K?digits(n/100):n,x0-.561,y0+n*h,ink,.258)
    if(n<6)txt(n,x0+n*w,y0-.291,ink,.248)
   }
   region([[x0,y0],[x0+5*w,y0],[x0+5*w,y0+6*h],[x0,y0+6*h]],0x70b9fa,.026,.064)
   path([[x0,y0+6*h],[x0+5*w,y0+6*h],[x0+5*w,y0]],blue,.046)
   for(let n=1;n<5;n++)dash([x0+w*n,y0],[x0+w*n,y0+6*h],teal,.022,1)
   for(let n=1;n<6;n++)dash([x0,y0+h*n],[x0+5*w,y0+h*n],teal,.022,1)
   d.print(K?'5 × 0.06':'5 × 6',x0+2.5*w,0,blue,2.13,2,.351)
   explain(K?'矩形面积表示频率    样本数 200':'矩形面积表示这一组的频数',teal)
   return notes('读轴','横轴用本组左端点为起点量出组距。','分格','同一矩形内，每小格面积相等。','算面积','注意纵轴表示密度，面积才表示相应数量。')
 }
 if(id===50||id===54||id===184||id===183){
   const average=id===50,single=id===54
   const vals=average?[80,90]:id===184?[0,1,2]:id===183?['甲班','乙班']:j===0?[1,2,3]:j===1?[6,0,0,0]:[0,2,4]
   const weights=average?[[.5,.5],[.3,.7],[.8,.2]][j]:id===184?[.2,.5,.3]:id===183?[.6,.4]:j===0?[1/3,1/3,1/3]:j===1?[.25,.25,.25,.25]:[.04,.32,.64]
   const colors=[blue,teal,orange,lilac],size=6.695/vals.length
   let left=-3.365
   for(const [i,value]of vals.entries()){
     const x=(i-(vals.length-1)*.5)*size
     tile(value+(typeof value==='number'&&id!==184?' 分':''),x,1.051,.062,min(1.966,size-.194),.801,colors[i],.38)
     const s=id===54&&j===0?'1/3':id===184&&i===1?'p':digits(weights[i]*100,4)+'%'
     txt(s,x,.276,colors[i],.364)
     if(id===183){
       const wh=[.3,.5][i]
       const width=weights[i]*6.73
       bar(left+width/2,-.818,width-.054,.955,colors[i])
       tile(digits(wh*100)+'%',left+width*wh*.5,-.814,.24,width*wh-.05,.935,orange,.348,layers[1],.083)
       left+=width
     }else if(id!==184){
       const width=weights[i]*6.73
       bar(left+width/2,-.818,width-.034,.935,colors[i])
       arrow([x,.004],[left+width/2,-.301],colors[i],.035,1)
       left+=width
     }else if(id===184){
       const w=6.681*.1
       for(let u=0;u<round(weights[i]*10);u++)bar(left+w*(u+.5),-.762,w-.04,.854,i===1?0x8a98b1:colors[i],i===1?layers[2]:surface)
       left+=w*round(weights[i]*10)
     }
   }
   change(i=>{
    title(id===183?'先按班级分，再看模型占比':id===184?'概率总和为 1':average?'总评分    两项占比':j===2?'两次独立答题的总分':'每张卡片的分值')
    explain((id===184?['可能取值  0、1、2','用 1 减去已知的概率','每格占 0.1，数一数中间的方块']:id===183?['蓝与绿的宽度按 6 ∶ 4 分配','橙色比例以所在班的展品为基数','0.6 × 0.3 ＋ 0.4 × 0.5']:average?['色条宽度表示各自的权重','同一个分数，权重越大贡献越大','80 × '+digits(weights[0])+' ＋ 90 × '+digits(weights[1])]:['每一段的宽度等于对应概率','逐一计算得分和概率的乘积',j===2?'0 × 0.04 ＋ 2 × 0.32 ＋ 4 × 0.64':'所有卡片的得分之和 ÷ 卡片张数'])[i],teal)
   })
   if(average)return notes('分数','分数相同，改动权重后总评会不同吗？','看权重','比较两种颜色各占多少。','列式','各项得分乘对应权重，再相加。')
   if(id===184)return notes('分布列','列出所有可能的结果和相应概率。','补空','两边已知概率对应多少格？','验总和','补齐后检查每个数非负，且总和为 1。')
   if(id===183)return notes('分班','按来源把展品分成两类。','模型','橙色块表示各班作品中的模型。','合计','两个来源互斥，可以把两部分贡献相加。')
   return notes('取值','列出每个可能得分。','权重','同一颜色对应同一种结果。','求期望','按概率加权，再把所有部分相加。')
 }
 if(id===52||id===182){
   const pips=[[[0,0]],[[-1,-1],[1,1]],[[-1,-1],[0,0],[1,1]],[[-1,-1],[1,1],[1,-1],[-1,1]],[[-1,-1],[1,1],[1,-1],[-1,1],[0,0]],[[-1,-1],[1,1],[1,-1],[-1,1],[1,0],[-1,0]]]
   const dice=pips.map((dots,i)=>{
     const x=(i%3-1)*1.834,y=.753-floor(i/3)*1.512,g=b.group(x,y,.087,surface)
     const cube=brick(1.326,1.327,.371,blue,0,0,.167,.124,g)
     for(const [dx,dy]of dots)disc(.115,.046,0xffffff,dx*.333,dy*.333,.34,g)
     return cube
   })
   function set(i){
     let list=id===182?[[1,2],[1],[2]][i]:[2,4,6]
     if(id===52)list=i?[[2,4,6],[5,6],[1,3,5]][j]:[1,2,3,4,5,6]
     for(const [n,die]of dice.entries())die.material.color.set(list.includes(n+1)?(id===52&&i===2&&n===5||id===182&&n===1?orange:blue):cold)
     title(id===182?'一次投掷，六个等可能结果':i===0?'完整样本空间':['只保留偶数','只保留大于 4 的数','只保留奇数'][j])
     explain(id===182?['蓝色为 A，橙色为 B','已知 A 发生，还能同时出现 2 吗？','P(B) = 1/6，比较 P(B | A)'][i]:['每一个面对应一个基本结果','还剩 '+list.length+' 种等可能结果','找一找 6 是否在剩下的结果中'][i],teal)
   }
   change(set)
   if(id===182)return notes('两个事件','每次掷骰子只能出现一个点数。','已知 A','事件 A 发生后，再判断事件 B 的概率。','比较','检验知道 A 与否会不会改变 B 的概率。')
   return notes('全部结果','先列出投掷骰子的全部可能。','筛选','灰色表示不符合条件的结果。','找目标','把 6 出现的情况与保留的结果数相比。')
 }
 if([62,181,123,124].includes(id)){
   const dual=id===181||id===62&&j!==2,subset=id===123
   function loop(x,y,r,c){path(arc([x,y],r),c,.049,.096)}
   function disk(x,y,r,c,layer,z){region(arc([x,y],r,0,360,80),c,z,.014,layers[layer],.6)}
   if(dual){
     for(const sign of [-1,1]){
       const col=sign<0?blue:teal
       loop(1.11*sign,0,1.599,col);disk(1.11*sign,0,1.588,col,1,.016)
       txt(sign<0?'A':'B',sign*1.393,1.174,col,.413)
     }
     const a=id===181?['0.3','0.2','0.2']:['1','2','3']
     const caps=a.map((t,i)=>tile(t,(i-1)*1.539,0,.139,i===1?.814:.885,.734,[blue,orange,teal][i],.363,i===1&&id===181?surface:id===181?layers[2]:surface))
     title(id===181?'A 音乐   ·   B 美术':'A = { 1, 2 }    B = { 2, 3 }')
     change(n=>{
       for(const [i,tag]of caps.entries())tag.scale.setScalar(i===1&&n===1?1.067:1)
       explain((id===181?['0.5 和 0.4 都包含了交集','橙色部分只应算一次','把三个互不重叠的概率相加']:j===0?['哪一个元素同时出现？','两圈重叠处表示交集','交集只取两边共有的元素']:['统计落在任意一个圈内的元素','两个集合的全部元素合在一起','相同元素只保留一次'])[n],teal)
     })
   }else if(id===124){
     title('A = { a, a² }      B = { 2, 4 }')
     for(const [i,n]of [2,4].entries()){
       const x=i*3.435-1.716
       loop(x,0,1.428,i?teal:blue)
       txt('a = '+n,x,.786,ink,.366)
       tile(n,x-.44,-.207,.089,.733,.818,blue,.399)
       tile(n*n,x+.44,-.207,.089,.733,.818,i?red:teal,.399,layers[i+1])
     }
     explain('依次检验候选元素以及它的平方',teal)
   }else{
     loop(subset?0:-1,0,1.532,blue);title(subset?'A = { 1, 2 }':'U = { 1, 2, 3, 4 }')
     for(let i=0;i<(subset?2:4);i++){
       const x=(i-.5)*1.267+(subset?0:-1)
       tile(i+1,x,0,.076,.829,.82,i<2?blue:orange,.433)
       if(subset&&i===0)path(arc([x,0],.631),orange,.053,.24,layers[1])
       if(i===0)txt('A',x+.633,1.085,blue,.396)
     }
     disk(subset?0:-1,0,1.49,teal,2,.019)
     change(n=>explain((subset?['单个数字 1 是集合 A 的元素','橙色小圈本身是一个集合','{1} 中的元素都在 A 中']:['蓝色区域中的元素属于 A','在全集中找出不在 A 内的点','橙色两个点都位于圈外'])[n],teal))
   }
   if(id===123)return notes('元素','先看数字 1 的位置。','小集合','用一个圈表示只含 1 的集合。','大集合','观察两个圈的包含关系。')
   if(id===124)return notes('列候选','a 自身也是集合的一个元素。','试 2','把 2 和它的平方放在同一集合。','试 4','另一种选择得到的集合相同吗？')
   return notes('看范围','先找出属于各个集合的对象。','看区域','观察圈内、圈外和交叠位置。','去重复','每个独立区域里的对象只统计一次。')
 }

 if([51,177,178,185,186].includes(id)){
   const count=[178,186].includes(id)?4:5
   const pick=id===51&&j===2?3:2
   const labels=id===185?['红 1','红 2','红 3','蓝 1','蓝 2']:id===186?['对','对','对','错']:Array.from(letters)
   const span=1.364,x=i=>(i-(count-1)/2)*span
   const all=[],all2=[]
   for(let i=0;i<count;i++){
     const color=id===185?i<3?red:blue:id===186?i===3?orange:teal:i<2?blue:teal
     const token=tile(labels[i],x(i),.837,.037,1.128,1.056,color,.371)
     all.push(token)
     if(id===186)continue
     const piece=tile(labels[i],x(i),-.736,.074,1.068,1.022,color,.37,id===178?surface:layers[1])
     all2.push(piece)
   }
   if(id===177)bar(x(.5),.84,2.713,1.376,0xf8bd55,layers[1],.05)
   if(id===178)for(const v of [.5,2.5])bar(x(v),-.739,2.585,1.291,v===.5?0x86bcfc:0xffbc70,layers[1],.061)
   const combo=id===178?[[0,1,2,3],[0,2,1,3],[0,3,1,2]]:id===185?[[0,1],[0,4],[1,3]]:id===177?[[0,1,2,3,4],[2,0,1,3,4],[2,1,0,3,4]]:id===186?[[0,1,2,3],[0,1,3,2],[0,3,1,2],[3,0,1,2]]:[[0,1,2],[2,1,0],[1,2,0]]
   if(id===186||id===177)for(let i=0;i<count;i++)txt(i+1,x(i),.034,ink,.22)
   if(id===186)txt('0.8 × 0.8 × 0.8 × 0.2',0,-.937,teal,.412,1)
   function set(n){
     if(id===186){
       for(const [i,num] of combo[n].entries())all[num].position.x=x(i)
     }else{
       for(let i=0;i<count;i++)all2[i].visible=false
       for(let i=0;i<(id===51||id===185?pick:count);i++){
         const s=all2[combo[n][i]]
         s.visible=true;s.position.x=(i-((id===51||id===185?pick:count)-1)/2)*span
       }
     }
     title(id===177?'甲乙作为整体移动':id===178?'甲的搭档有几种选择？':id===185?'五张不同的卡':id===186?'四次答题    拖动改变错题位置':j===0?'两人共同值日':j===1?'班长与副班长':'三个不同项目')
     explain((id===177?['五个人，甲乙相邻','把相邻的两人当作一个整体','组内两种顺序都要计算']:id===178?['先让甲和乙同组','换一个搭档，余下两人自动成组','两组整体对换，不产生新的分组']:id===185?['取两张，不区分先后左右','红卡和蓝卡各取一张','红卡有 3 种选法，蓝卡有 2 种']:id===186?Array(4).fill('只有错的那一次需要选位置'):['从 5 个人中选出 '+pick+' 人','把选出的人放进对应位置',j?'交换前两人，任务也会改变':'两人互换，值日名单没有改变'])[n],teal)
   }
   change(set)
   if(id===186)touch(x=>set(3-clamp(round(x/span+1.5),0,3)))
   if(id===186)return notes('错一次','拖动改变唯一一次答错的位置。','算一次','每个顺序的概率是否相同？','再换位','把所有符合要求的顺序计入。')
   if(id===177)return notes('相邻','先找出必须排在一起的两人。','捆绑','连同其余三人，共有几个对象？','调换','相邻两人内部还可以交换位置。')
   return notes('列对象','同名或同色的对象也按题意区分。','一种选法','观察从对象到一组结果的对应。','再选一次','判断新结果是否应另计一次。')
 }
 if([53,121,176].includes(id)){
   if(id===176){
     title('从 A 到 B 的两类走法')
     const links=(a,z,n,c,stage,delta)=>{
       const [x,y]=a,[X,Y]=z
       for(let i=0;i<n;i++){
         const curve=Array.from({length:33},(_,j)=>{
           const t=j/32
           return [x*(1-t)+X*t,y*(1-t)+Y*t+(i-(n-1)*.5)*delta*sin(t*PI)]
         })
         path(curve,c,.033,.092,layers[stage])
         arrow(curve[14],curve[19],c,.042,stage)
       }
     }
     const A=[-3.181,-.41],B=[3.181,-.41],C=[0,1.19]
     links(A,B,2,blue,0,.597);links(A,C,3,teal,0,.559);links(C,B,4,orange,0,.451)
     for(const [pt,s]of [[A,'A'],[B,'B'],[C,'C']])tile(s,...pt,.114,.632,.628,ink,.325)
     change(n=>explain(['蓝色直达，另一类需要经过 C','经 C 的路线分成两段，先选 3 条中的一条','直达 2 条，加上经 C 的 3 × 4 条'][n],teal))
     return notes('分类','从 A 出发，按是否经过 C 分类。','分步','选择第一段之后，还有几种第二段？','合计','每类内部按步骤乘，再把两类相加。')
   }
   const balls=id===121
   const end=balls?[['红','白'],['红','白'],['红','红']]:[['中','失'],['中','失']]
   title(balls?'每一次取出后，袋中少一个球':'第一投                    第二投')
   const ok=([i,r])=>balls?i<2&&r===0:j===0?i+r===0:j===1?i+r<2:i+r===1
   const origin=[-3.271,0]
   tile(balls?'袋':'投',...origin,.101,.754,.677,ink,.362)
   for(const [i,items] of end.entries()){
    const y=((end.length-1)*.5-i)*(balls?1.173:1.683)
    const node=[-1.054,y],clr=balls?i===2?0x68819f:red:i?orange:blue
    arrowLine(origin,node,clr)
    tile(balls?['红₁','红₂','白'][i]:i?'失':'中',...node,.144,.721,.544,clr,.303)
    d.print(balls?'1/3':i?'0.4':'0.6',-2.162,y*.522,ink,.689,0,.24)
    for(const [r,word] of items.entries()){
     const y2=y+(r===0?1:-1)*(balls?.275:.416),last=[1.207,y2]
     const col=balls?word==='白'?0x68819f:red:r===0?blue:orange
     arrowLine(node,last,col,1)
     tile(word,...last,.126,.557,.473,col,.295,layers[1])
     txt(balls?'1/2':r?'0.4':'0.6',2.027,y2,ink,.263,1)
     if(ok([i,r]))tile('✓',2.996,y2,.054,.673,.428,teal,.266,layers[2])
    }
   }
   explain(balls?'第一层 3 种可能，第二层各有 2 种':'一次投篮的命中与未中概率之和为 1',teal)
   return notes('第一步','先列出第一次可能的结果。','第二步','从每一个分支出发，再列第二次的结果。','选路径','同一路径上的概率相乘，符合的路径再相加。')
 }
 if(id===122){
   const O=[-1.462,.031],R=1.743
   for(let i=0;i<5;i++){
     const start=i*72+18
     const slice=arc(O,R,start,start+72,39)
     region([O,...slice],i===0?orange:blue,.035,.077)
     line(O,slice[0],0xf9fafc,.026,.124,layers[i===0||i===1?0:1])
   }
   path(arc(O,.632,18,90,31),0xffffff,.024,.134)
   txt('72°',-.896,.882,ink,.364)
   txt('全体 300 人',2.053,.994,blue,.425)
   txt('360° ÷ 72°',2.053,0,ink,.395,1)
   txt('300 × 72° / 360°',2.053,-.933,teal,.36,2,3.119)
   explain('橙色扇形表示选择音乐课的人数占比',teal)
   return notes('圆心角','音乐课对应的扇形在整圆中占多大？','等分','试着用相同大小的扇形分完整圆。','人数','总人数乘扇形所占比例。')
 }
 if([118,119,190,191].includes(id)){
   const outlier=id===118,scaled=id===191,quart=id===119
   const [l,r]=outlier?[0,40]:scaled?[0,24]:quart?[1,8]:[1,10]
   const X=rail(-1.124,l,r,outlier?5:scaled?3:1)
   if(quart){
     const Y=.314,x=X(2.5),z=X(6.5)
     title('从中间分成两半，每半 4 个数')
     for(let i=1;i<=8;i++)tile(i,X(i),1.238,.066,.615,.606,i<=4?blue:teal,.313)
     for(const v of [2.5,4.5,6.5])dash([X(v),-.986],[X(v),.849],orange,.023,1)
     line([X(1),Y],[X(8),Y],ink,.03,.088,layers[2])
     for(const v of [1,8])line([X(v),Y-.277],[X(v),Y+.277],ink,.034,.088,layers[2])
     bar((x+z)/2,Y,z-x,.736,0x63bcff,layers[2],.036)
     line([X(4.5),Y-.361],[X(4.5),Y+.361],red,.045,.16,layers[2])
     explain('四分位距等于箱体的宽度',teal)
     return notes('排序','排序后从样本的中间切分。','找中位数','分别取两半数据的中位数。','箱线图','箱体左、右边界对应下、上四分位数。')
   }
   if(id===190){
     const pins=[]
     for(let i=1;i<=10;i++)pins.push(tile(i,X(i),.466,.047,.605,.747,blue,.391))
     function set(n){
       title('样本数 10     百分比 '+n+'%')
       const k=n/10
       for(const [i,chip] of pins.entries())chip.children[0].material.color.set(ceil(k)===i+1||k===i?orange:blue)
       explain('np = '+digits(k)+(k%1?'，向上取整':'，取相邻两项的均值'),teal)
     }
     touch(x=>set(clamp(round((x+3.42)/6.84*100),1,99)));change(i=>set([80,76,80][i]))
     return notes('定位','左右拖动改变百分比，按本题约定取值。','非整数','排序后取向上取整的位置。','整数','查看该位置和它后面一个位置的值。')
   }
   const vals=outlier?[2,3,3,4,28]:[4,8]
   const points=vals.map((v,i)=>knot(X(v),-.592+i*.39,blue,.145))
   const avg=line([0,-.989],[0,1.42],orange,.038)
   function arrange(v){
     const a=outlier?[2,3,3,4,v]:v===0?[4,8]:v===1?[12,24]:[10,22]
     const mean=a.reduce((a,b)=>a+b)/a.length
     avg.position.x=X(mean)
     for(const [i,marker]of points.entries()){
       const y=!outlier?.271:i===2?.062:i===4?1.083:-.307
       marker.position.set(X(a[i]),y,.124)
     }
     title(outlier?'2    3    3    4    '+v+'    分钟':['示例    4 和 8','每一个数乘 3','再把每一个数减 2'][v])
     explain(outlier?'平均数 '+digits(mean)+'      中位数 '+3:'均值 '+mean+'      方差 '+(a[1]-mean)**2,teal)
   }
   if(outlier)touch(x=>arrange(clamp(round((x+3.42)/6.84*40),5,40)))
   change(i=>arrange(outlier?[28,38,9][i]:i))
   return outlier?notes('原数据','拖动改变最大值，橙线表示均值。','极端值','把 28 改成 38，观察橙线。','再比较','中间位置的数是否改变？'):notes('示例','取两个等权数据 4 和 8，橙色为均值。','放大','离均差乘以 3，平方会怎样变化？','平移','整体平移对离均差有什么影响？')
 }
 if(id===192){
   title('比较两组数据偏离直线的程度')
   for(let n=0;n<2;n++){
     const x=(n-.5)*3.773,r=n?.36:-.92
     const points=Array.from({length:17},(_,i)=>[(i-8)/8,cos((i-8)*PI*.561)])
     const mean=points.reduce((v,p)=>v+p[1],0)/17,sd=sqrt(points.reduce((v,p)=>v+p[0]**2,0)/points.reduce((v,p)=>v+(p[1]-mean)**2,0))
     const F=(a,g)=>[x+1.368*a,g*1.024]
     arrow([x-1.493,-1.353],[x+1.711,-1.353],ink,.018);arrow([x-1.495,-1.353],[x-1.495,1.59],ink,.018)
     for(const [a,e]of points)disc(.072,.131,n?teal:blue,...F(a,r*a+sqrt(1-r*r)*(e-mean)*sd),.037)
     line(F(-1,-r),F(1,r),orange,.032,.142,layers[n+1])
     txt('r = '+(r>0?'+':'')+digits(r),x,-1.835,n?teal:blue,.342)
   }
   return notes('散点','两组示意数据按题目给出的相关系数构造。','负相关','直线斜向下表示相关方向。','正相关','比较绝对值时不区分正负。')
 }
 if(id===194){
   const X=rail(-.919,0,7)
   // The rejection region does not depend on the unreported degrees of freedom.
   title('右尾检验    显著性水平 0.05')
   region([[X(3.841),-.899],[X(7),-.899],[X(7),.212],[X(3.841),.212]],0xffbc70,.057,.045)
   line([X(3.841),-.918],[X(3.841),.709],red,.036)
   txt('3.841',X(3.841),.979,red,.332)
   const marker=knot(X(5.2),-.92,blue,.124)
   const t=live(0,-1.989,7.31,.522,.359)
   txt('拒绝域',X(5.5),-.336,ink,.334)
   function set(v){marker.position.x=X(v);t('统计量   '+digits(v)+'     '+(v>=3.841?'落入':'未落入')+'右尾拒绝域',teal)}
   touch(x=>set(round(clamp((x+3.42)/6.84)*700)/100))
   change(i=>set([5.2,3.18,5.2][i]))
   return notes('临界值','橙色标出临界值右侧的拒绝域。','试移点','拖动蓝点，观察另一侧会如何判断。','本题','将统计量 5.2 与临界值比较。')
 }
}

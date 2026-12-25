import {blue,orange,teal,sand,red,lilac,ink,clamp,hue,arc} from './easel.js'
const {min,max,abs,round,pow,sqrt,PI}=Math
export const numeric=[28,41,44,46,47,63,66,67,74,76,77,78,80,83,125,127,146,147,148,149,150,151]
export const digits=(x,n=2)=>String(+x.toFixed(n)).replace('-','−')
export const notes=(a,b,c,d,e,f)=>[[a,b],[c,d],[e,f]]
export function rack(d){
 const {arrow,txt,disc,rivet,line,script,brick,b,surface,layers}=d
 function live(x,y,w=6.88,h=.58,size=.358,group=surface,z=.428){
   const face=b.imageSurface(w,h,x,y,z,group,Math.ceil(w*145))
   let prior=''
   return (value,col=ink)=>{
     const t=value+'|'+col
     if(t!==prior)face.paint(p=>p.text(value,0,0,size,hue(col),'center',655,w-.03))
     prior=t
   }
 }
 function rail(y,a,c,step=1,left=-3.42,right=3.42,number=true){
   const X=v=>left+(right-left)*(v-a)/(c-a)
   arrow([left-.212,y],[right+.276,y],0x456281,.026)
   for(let i=a;i<=c+.0001;i+=step){
     script(p=>p.line([X(i),y],[X(i),y+.126],'#284668',.025))
     if(number)txt(digits(i,3),X(i),y-.29,ink,.274,0,(right-left)*step/(c-a)+.025)
   }
   return X
 }
 const interval=(a,z,y,col,open,start=0)=>{
  if(z<a)return
  const K=layers[start]
  line([a,y],[z,y],col,.052,.105,K)
  for(const [i,mode] of open.split('').entries()){
   const p=i?z:a
   if(mode==='>')arrow([p-.347,y],[p+.152,y],col,.056,start)
   else if(mode==='<')arrow([p+.347,y],[p-.152,y],col,.056,start)
   else{disc(.118,.053,col,p,y,.133,K);if(mode==='o')disc(.07,.025,0xffffff,p,y,.193,K)}
  }
 }
 const bar=(x,y,w,h,col,base,amount=.163)=>brick(w,h,amount,col,x,y,.098,.068,base)
 const knot=(x,y,col,r=.198)=>{const g=b.group(x,y,.047,surface);rivet(0,0,col,r,.079,g);return g}
 return {rail,live,interval,bar,knot}
}
export function model(d,j,id){
 const {b,layers,txt,brick,line,dash,script,surface,tile,touch,change,region,arrow,rivet,path,disc}=d
 const {rail,live,interval,bar,knot}=rack(d)
 if(id===28||id===66||id===67){
   const pos=id===28?(j===2?-.8:-.75):id===66?2:7
   const [low,hi,step]=id===28?[-2,2,.5]:id===66?[-4,8,1]:[7,7.2,.02]
   const X=rail(-.61,low,hi,step),l=X(pos)
   const from=id===67?7.1:pos,to=id===67?sqrt(50):id===66?7:j===1?-4/3:-pos
   const cap=[['−3/4','−3/4','−4/5'][j],'2','7.10'][id===28?0:id===66?1:2]
   const piv=id===67?7:0,orangeMark=knot(X(from),-.61,orange,.135)
   if(id===28||id===66)rivet(X(pos),-.61,blue,.116,.146)
   if(id===67||id===28)rivet(X(piv),-.61,blue,.116,.146)
   const ind=live(0,1.893,7,.561,.405)
   const amount=live(0,-1.672,7,.532,.345)
   const pointer=b.vector([l,.515,.122],[X(from),.515,.122],orange,surface,.054)
   const tip=line([X(from),-.506],[X(from),.542],orange,.017)
   function set(v){
     const x=X(v)
     orangeMark.position.x=x
     b.segment(tip,[x,-.49,.125],[x,.566,.125])
     pointer.set([id===28?X(0):l,.537,.121],[x,.537,.121])
     ind(id===67?'x = '+digits(v,4)+'     x² ≈ '+digits(v*v,4):id===66?'x = '+digits(v)+'       | x − 2 | = '+digits(abs(v-2)):'a = '+cap+'       x = '+digits(v,3),ink)
     amount(id===67?(v*v<49.9999?'x² ＜ 50':v*v>50.0001?'x² ＞ 50':'x² ≈ 50'):id===66?'2 ＋ ( '+digits(v-2)+' ) = '+digits(v):j===1?'a × x = '+digits(pos*v,3):j===0?'a ＋ x = '+digits(pos+v,3):'到原点的距离   '+digits(abs(v)),teal)
   }
   const vals=id===66?[5,-3,7]:id===67?[7.1,7,to]:[from,0,to]
   touch(x=>set(low+round(clamp((x+3.42)/6.84)*(hi-low)*(id===67?1000:id===66?2:60))/(id===67?1000:id===66?2:60)))
   change(i=>set(vals[i]))
   if(id===66)return notes('量距离','拖动橙色点，观察它到 2 的距离。','向左','沿数轴向左移动 5 格。','向右','同样的距离还可以向右量取。')
   if(id===67)return notes('估算','拖动橙色点，比较它的平方与 50。','下界','7 的平方和 50 相差多少？','定位','试着在 7 和 7.1 之间找到这个正平方根。')
   return notes('定位','拖动橙色点，观察它与蓝色标记的关系。','过零点','比较两侧的数与原点的距离。','检验','从数值与符号两方面检验。')
 }
 if([41,63,125].includes(id)){
   const E=id===125,xs=[-1,5]
   const X=rail(-1.565,...xs),xx=touchX=>round(clamp((touchX+3.42)/6.84)*24)/4-1
   for(let i=0;i<6;i++)dash([X(i),-1.53],[X(i),1.693],0xb2c6d6,.018,0)
   const tracer=knot(X(.5),-1.57,orange,.125),probe=line([0,-1.48],[0,1.443],orange,.015)
   const note=live(0,2.038,7,.554,.357)
   if(E){
    interval(X(1),X(3),.225,teal,'oc')
    txt('B',-3.64,.233,teal)
    txt('A',-3.64,1.168,blue)
    const part=line([X(1),1.163],[X(2.5),1.163],blue,.048)
    const rings=[1,2].map(()=>{const g=b.group(0,1.163,.029,surface);disc(.122,.052,blue,0,0,.091,g);disc(.073,.052,0xffffff,0,0,.149,g);return g})
    function switchTo(n){
     rings[0].position.x=X(1);rings[1].position.x=probe.position.x=tracer.position.x=X(n)
     b.segment(part,[X(1),1.163,.11],[X(n),1.163,.11])
     rings[0].visible=rings[1].visible=part.visible=n>1
     note('a = '+digits(n)+'       '+(n<=1?'A 为空集':n<=3?'A 中的点都在 B 中':'存在超出 B 的点'),n<=3?teal:red)
    }
    touch(x=>switchTo(xx(x)));change(i=>switchTo([2.5,.5,3.5][i]))
    return notes('移上界','拖动橙色点改变 a 的位置。','空集','上界不超过 1 时，还有满足条件的点吗？','越界','检查 a 超过 3 后新增的区间。')
   }
   const all=id===63
   const Q=(all?[
    [[2,5,'o>','x＞2'],[0,5,'o>','x＞0']],
    [[0,5,'o>','x＞0'],[2,5,'o>','x＞2']],
    [[0,0,'cc','x²＝0'],[0,0,'cc','x＝0']]]:
    [[[1,5,'o>','x＞1'],[-1,4,'<c','x≤4']],
     [[1,5,'o>','x＞1'],[4,5,'c>','x≥4']],
     [[-1,1,'<o','x＜1'],[1,5,'c>','x≥1']]])[j]
   Q.forEach(([l,r,o,text],i)=>{
    const y=i?.214:1.16,col=i?teal:blue
    interval(X(l),X(r),y,col,o)
    d.print(text,X(l>0||l===r?-0.33:4.54),y,col,1.589,0,.32)
   })
   if(!all){
     if(j===2)txt('∅',X(1),-.682,red,.462,2)
     else interval(X(j?4:1),X(j?5:4),-.68,orange,j?'c>':'oc',2)
   }else txt(j===0?'A ⊂ B':j===1?'B ⊂ A':'A ＝ B',.38,-.69,teal,.41,2)
   const update=v=>{
     probe.position.x=tracer.position.x=X(v)
     const test=([l,r,o])=>(o[0]==='c'?v>=l:o[0]==='<'||v>l)&&(o[1]==='c'?v<=r:o[1]==='>'||v<r)
     note('x = '+digits(v)+'        A '+(test(Q[0])?'✓':'×')+'        B '+(test(Q[1])?'✓':'×'))
   }
   txt('A',-3.692,1.621,blue,.262)
   txt('B',-3.692,.666,teal,.262)
   change(i=>update((all?[3,1,0]:[2,1,4])[i]))
   touch(x=>update(xx(x)))
   return notes('读数轴','两行条件分别记为 A、B。拖动橙色点试值。','验边界','空心端点不含，实心端点包含。','比范围',all?'注意条件的方向，哪一个集合包含另一个？':'同时满足两个条件的位置才属于解集。')
 }
 if(id===44||id===127){
   const sum=id===44&&j===1,admit=id===127?3:1,prod=id===127?4:j===2?16:9
   const v=sum?9:8,upper=sum?10:id===127?10:prod
   const X=rail(-1.656,admit,v),y=y=>-1.102+y*2.429/upper
   for(let i=0;i<8;i++)dash([-3.5,y(i*upper/7)],[3.5,y(i*upper/7)],0xd0dfeb,.014,0)
   const read=live(0,1.939,7,.56,.398)
   const pin=knot(X(admit),-1.658,orange,.127)
   const rect=b.box(1,1,.124,0x9dd3fb,0,0,.074,surface)
   const side0=line([0,0],[1,0],blue,.055),side1=line([0,0],[0,1],orange,.055)
   function set(x){
     const t=sum?10-x:prod/x,k=min(6.42/x,2.53/t,sum?.61:id===127?.85:.78),w=k*x,h=k*t
     const left=-w*.5,bottom=.067-h*.5
     rect.position.set(0,.067,.075);rect.scale.set(w,h,.131)
     b.segment(side0,[left,bottom,.172],[w*.5,bottom,.172]);b.segment(side1,[left,bottom,.172],[left,bottom+h,.172])
     pin.position.x=X(x)
     read('x = '+digits(x)+'      y ≈ '+digits(t)+'        '+(sum?'xy = '+digits(x*t):'x＋y ≈ '+digits(x+t)))
   }
   change(n=>set([sum?2:id===127?5:2,sum?7:id===127?4:6,sum?5:id===127?3:sqrt(prod)][n]))
   touch(x=>set(admit+round((v-admit)*clamp((x+3.42)/6.84)*10)/10))
   return notes('调边长','拖动数轴上的橙色点，改变矩形的边长。','比形状','观察长与宽接近时，目标值如何变化。','查范围','使两边相等的取值满足题设吗？')
 }
 if(id===46){
   const black=j===1?3:2
   for(let i=0;i<=5;i++){
     const Y=1.885-i*.661
     let v=1
     for(let n=0;n<=i;n++){
       if(n)v*= (i-n+1)/n
       const x=(n-i/2)*1.022
       const vtx=tile(String(round(v)),x,Y,.051,.864,.542,i===5?(n===black?orange:teal):blue,.359)
       if(i===5&&n===black){
         path(arc([x,Y],.501),orange,.03,.09,layers[1])
         const str=j===1?'(−1)³':j===2?'2²':'1²'
         txt('C(5,'+black+') × '+str,0,-2.083,ink,.359,2)
       }
     }
   }
   for(let n=0;n<6;n++)txt('n = '+n,-3.446,1.885-n*.661,ink,.257,0,.969)
   return notes('杨辉三角','同一行从左到右对应 x 的次数依次增加。','定位','先确定需要选出多少个含 x 的因子。','看系数','还要乘上 x 前面系数的相应次幂。')
 }
 if(id===47){
   const a=j===1?2:1,s=j===2?2:1
   for(let n=0;n<3;n++){
     const y=1.676-n*1.185,f=a+s*n,g=f+s
     tile('1 / ('+f+' × '+g+')',-2.499,y,.05,2.283,.887,blue,.342)
     arrow([-1.18,y],[-.553,y],ink,.031)
     if(j===2){txt('½ (',-.14,y,ink,.337,1);txt(')',3.593,y,ink,.337,1)}
     const x=.791
     tile('1/'+f,x,y,.043,1.022,.729,n?teal:orange,.338,layers[1])
     txt('−',x+1.04,y,ink,.418,1)
     tile('1/'+g,x+2.096,y,.043,1.022,.729,n<2?teal:orange,.338,layers[1])
     if(n<2)arrow([x+2.096,y-.44],[x,y-.735],teal,.034,2)
   }
   txt(j===2?'½ (1 − 1/7)':'1/'+a+' − 1/'+(a+3),0,-1.901,teal,.411,2)
   return notes('分母','观察每组分母里的两个数相差多少。','裂项','把每项写成两个倒数之差的倍数。','首尾','沿箭头寻找一正一负的相同分数。')
 }

 if(id===74){
   const groups=[]
   for(let i=0;i<6;i++){
     const g=b.group(0,0,0,surface),x=-3.147+i*1.049,y=.158,c=i?teal:blue
     for(const yy of [y,y+1.038])bar(x+.521,yy,.988,.137,c,g)
     bar(x+1.041,y+.518,.139,.955,c,g)
     if(!i)bar(x,y+.518,.139,.955,c,g)
     for(const a of [x,x+1.041])for(const z of [y,y+1.038])disc(.081,.123,sand,a,z,.073,g)
     tile(i?'+3':'4',x+.515,-.603,.057,.786,.584,c,.317,g)
     groups.push(g)
   }
   const title=live(0,1.904),formula=live(0,-1.672)
   function set(n){for(const [i,g]of groups.entries())g.visible=i<n;title(n+' 个正方形    '+(n-1)+' 条共用边');formula('4 ＋ 3 × '+(n-1)+' ＝ '+(3*n+1)+' 根',teal)}
   touch(x=>set(clamp(1+Math.floor((x+3.147)/1.049),1,6)));change(i=>set([3,1,6][i]))
   return notes('共用边','左右拖动，增减正方形。','第一格','第一格的四条边都需要小棒。','再加一格','每多排一格，左边那根已经在了。')
 }
 if([76,77,78,80,83].includes(id)){
   const job=id===77,car=id===80,run=id===76,grow=id===83,reduction=id===78
   const names=job?['甲','乙','合作']:car?[]:run?['甲','乙']:grow?['起初','一年后','两年后']:['成本','标价','售价']
   const ytitle=live(0,2.014,7,.533,.385),ybase=live(0,-2.025,7,.518,.353)
   const seats=[],xs=[],items=[],colors=[blue,teal,orange],maxVal=job?1:run?225:grow?179:120
   if(car){
     for(let i=0;i<6;i++){
       const g=b.group(-2.954+1.185*i,.054,.057,surface)
       brick(1.068,2.749,.143,0xabc6de,0,0,.066,.088,g)
       for(let m=0;m<18;m++){
        const col=m+18*i>=97?0x8a9eb5:i%2?teal:blue
        brick(.237,.287,.15,col,(m%3-1)*.304,1.016-Math.floor(m/3)*.393,.216,.064,g)
       }
       seats.push(g)
     }
   }else for(let i=0;i<names.length;i++){
     const y=run?.589-i*1.252:1.055-i*1.078
     const x=-2.743
     txt(names[i],-3.317,y,ink,.303,0,1.018)
     bar(x+2.548,y,5.143,.57,0xb7cbdc,surface,.051)
     const barObj=b.box(.82,.474,.134,colors[i],0,y,.14,surface)
     const amount=live(2.994,y,1.294,.603,.32)
     if(run){
       const p=b.group(x,y,.223,surface)
       const col=colors[i]
       disc(.151,.075,col,0,.225,.025,p);const body=line([0,.018],[-.131,-.157],col,.063,.076,p)
       line([-.131,-.157],[.179,-.201],col,.043,.075,p);line([.179,-.201],[.2,-.363],col,.043,.075,p)
       line([-.12,-.14],[-.34,-.302],col,.044,.074,p);line([-.059,-.049],[.155,.049],col,.044,.069,p)
       xs.push(p)
     }
     items.push(value=>{const w=5.052*value/maxVal;barObj.scale.x=max(.005,w);barObj.position.x=x+w/2;amount(job?digits(value*100)+'%':digits(value,1),colors[i]);if(run)xs[i].position.x=x+w})
   }
   function show(n){
     if(car){
      ytitle(n+' 辆车        每辆 18 人');ybase(n*18+' 个座位   '+(n*18<97?'还缺 '+(97-n*18)+' 个':'空余 '+(n*18-97)+' 个'),n<6?red:teal)
      seats.forEach((g,i)=>g.visible=i<n)
      return
     }
     const values=run?[60+4*n,6*n]:job?[n/6,n/3,n/2]:grow?[100,100+n,100*pow(1+n/100,2)]:[80,120,n*1.2]
     const gap=values[0]-values[1]
     ytitle(run?n+' 秒    路程标记 / m':job?n+' 天    已完成工作量':grow?'年增长率  '+n+'%':'售价为标价的  '+n+'%')
     ybase(run?abs(gap)<.01?'两人并肩':(gap>0?'甲':'乙')+'领先 '+digits(abs(gap))+' m':job?'甲做 1/6，乙做 1/3   （每天）':grow?'人数按同一比例增长 · 理论值':'利润  '+digits(values[2]-80)+' 元    成本  80 元',teal)
     items.forEach((fn,i)=>fn(values[i]))
   }
   const preset=run?[0,15,30]:job?[1,.5,2]:grow?[5,10,21]:car?[5,4,6]:[80,100,70]
   change(i=>show(preset[i]))
   touch(x=>{const r=clamp((x+2.95)/5.9);show(run?round(r*36):job?round(r*8)/4:grow?round(r*30):car?clamp(1+Math.floor(clamp((x+3.515)/7.09)*6),1,6):round(r*10)*5+50)})
   if(car)return notes('排座位','拖动改变车辆数，观察是否还有人需要座位。','座位数','每辆车可供 18 人乘坐。','坐满了吗','最后一辆未坐满时，仍要计一辆。')
   if(run)return notes('起跑','拖动时间，甲起点在乙前方 60 米。','追赶','同向运动中，每秒缩小的间隔是多少？','相遇','两人标记对齐时读出所用时间。')
   if(job)return notes('一天','拖动进度，观察两人各自完成的比例。','半天','同样时间内，乙做的工作量是甲的几倍？','合作','两条进度相加，何时达到 100%？')
   if(grow)return notes('试增长率','拖动调整年增长率，观察两次增长。','逐年乘','第二年的基数是第一年增长后的人数。','对比','两年合计增长比例能否直接当年增长率？')
   return notes('折扣','拖动试不同折扣，比较售价与成本。','原价','利润等于售价减成本。','利润率','用利润除以成本，注意分母的选择。')
 }
 if(id>=146&&id<=151){
   if(id===149){
    const tokens=['1','2·2¹','3·2²','…','n·2ⁿ⁻¹'],below=['1·2¹','2·2²','…','(n−1)·2ⁿ⁻¹','n·2ⁿ']
    for(let i=0;i<5;i++){
      const x=-2.872+i*1.163
      tile(tokens[i],x,1.041,.052,1.12,.722,blue,.319)
      tile(below[i],x+1.163,-.261,.052,1.12,.722,teal,.295,layers[1])
      if(i<4)arrow([x+1.163,.65],[x+1.163,.18],orange,.032,2)
    }
    txt('S',-3.691,1.041,blue,.27)
    txt('2S',-3.457,-.261,teal,.291,1)
    txt('2S − S',0,-1.608,ink,.486,2)
    return notes('原式','注意每个系数所对应的 2 的幂次。','乘公比','把第二行向右错开一格。','相减','同一列中相同的幂次就可以合并。')
   }
   const n=[5,6,5,0,6,9][id-146]
   const values=Array.from({length:n},(_,i)=>id===146?(i+1)**2+2:id===147?(i+1)**2:id===148?4*2**i-3:id===150?5:10-2*i)
   const span=6.423/n,step=id===151?.192:2.44/(max(...values)+3),base=id===151?-.64:-1.122
   const active=[],chips=[],title=live(0,2.096),annotation=live(0,-2.033,7.32,.467,.33)
   line([-3.555,base],[3.555,base],ink,.017)
   for(const [i,v]of values.entries()){
     const x=(i-(n-1)*.5)*span
     const item=bar(x,base+step*v*.5,span*.691,Math.max(.058,step*abs(v)),v<0?red:v===0?orange:blue)
     active.push(item)
     txt(v,x,base+step*v+(v>=0?.284:-.253),ink,.286)
     if(id!==151)txt(i+1,x,-1.502,teal,.249)
   }
   function set(n){
    for(const [i,g]of active.entries())g.material.color.set(i===n?orange:values[i]<0?red:blue)
    const v=values[n],diff=n?v-values[n-1]:v
    title((id===146?'前项和  S':'第 '+(n+1)+' 项    a')+'('+ (n+1) +') = '+v)
    annotation(id===146?(n?'本项  '+v+' − '+values[n-1]+' ＝ '+diff:'首项直接取 S(1)'):id===147?(n?'相邻两项之差   '+diff+' ＝ 2 × '+n+' ＋ 1':'第一项为 1'):id===148?'a('+(n+1)+') ＋ 3 = '+(v+3):'前 '+(n+1)+' 项和  '+values.slice(0,n+1).reduce((a,b)=>a+b,0),teal)
   }
   touch(x=>set(clamp(Math.floor((x+3.2115)/span),0,n-1)))
   change(i=>set((id===151?[2,4,5]:[0,1,n-1])[i]))
   if(id===146)return notes('第一项','左右拖动查看前 n 项和。','做差','从第二项开始才有前一项可减。','核对','从第二项得到的规律要单独核对首项。')
   if(id===147)return notes('初值','拖动查看序列中的各项。','相邻差','从第 1 项到第 2 项只加一次。','累加','从第一项到第十项，要加多少个差？')
   if(id===148)return notes('首项','给原数列每一项都加上同一个常数。','新数列','拖动比较相邻两个新数的倍数。','验证','这个倍数是否始终保持为 2？')
   if(id===150)return notes('首项','拖动选择项数，查看对应的前项和。','公比','公比等于 1，每一项都与首项相同。','累加','把 5 连加 n 次即可。')
   return notes('正负','拖动查看前项和。红柱表示负数。','最后正项','正数项会使前项和持续增加。','零项','继续加零，比较相邻两次的和。')
 }
}

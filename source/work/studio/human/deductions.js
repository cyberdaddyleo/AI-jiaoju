import {row,blue,orange,teal,sand,red,lilac,ink,clamp,rad,hue,arc,norm,between} from './easel.js'
const {min,max,cos,sin,abs,sqrt,PI,atan2,tan}=Math
const fills=[0xbadfff,0xffdcaf,0x97e1d5,0xd7d4fe]
const hues=[blue,orange,teal,lilac]
const at=(x,y,r,a)=>[x+r*cos(a*rad),y+r*sin(a*rad)]
const mix=(p,q)=>between(p,q,.5)
export const planar=[11,12,13,15,16,17,18,19,20,21,22,23,89,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,112,113,116,117,140,144,145]
export function deduction(d,j,id){
 const {T,b,txt,print,script,dash,arrow,rivet,line,path,region,surface,change,reflect,touch,layers}=d
 const dot=(p,k=0,col=orange,r=.078)=>rivet(...p,col,r,.146,layers[k])
 const rule=(p,q,k=0,col=blue,r=.038)=>line(p,q,col,r,.113+.035*k,layers[k])
 const ring=(p,r,col=teal,k=0)=>path(arc(p,r),col,.036,.092+.018*k,layers[k])
 const segment=(p,r,u,v,col=orange,k=0)=>path(arc(p,r,u,v,51),col,.026,.139+.018*k,layers[k])
 const cap=(s,[x,y],u=0,v=.265,k=0,col=ink,size=.32)=>txt(s,x+u,y+v,col,size,k,1.78)
 const edge=(p,q,txt,u=0,v=.284,k=0,col=ink)=>cap(txt,mix(p,q),u,v,k,col)
 const panel=(list,mode=0,k=0)=>{
  region(list,fills[mode],.017+k*.019,.047,layers[k])
  for(const [i,p] of list.entries())rule(p,list[(i+1)%list.length],k,hues[mode])
 }
 function right(P,A,B,k=1,r=.255){
  const a=between(P,A,r/norm(P,A)),b=between(P,B,r/norm(P,B)),x=[a[0]+b[0]-P[0],a[1]+b[1]-P[1]]
  rule(a,x,k,teal,.027);rule(x,b,k,teal,.027)
 }
 const tag=(p,name,c=[0,.281],k=0)=>{dot(p,k);cap(name,p,...c,k)}
 function vertex(ps,str,offset,k=0){
  for(let n=0;n<ps.length;n++)if(str[n]&&str[n]!=='_')tag(ps[n],str[n],offset?.[n]||[0,.28],k)
 }
 function same(p,q,n=1,k=1,col=teal){
  const angle=atan2(q[1]-p[1],q[0]-p[0])/rad+90
  for(let i=0;i<n;i++){
   const a=between(p,q,.5+(i-(n-1)*.5)*.103/norm(p,q))
   rule(at(...a,.122,angle),at(...a,-.122,angle),k,col,.021)
  }
 }
 const O=[0,0],L=[0,-.312],xp=2.986,xy=-1.529
 const base=[[-2.71,xy],[2.71,xy]]
 let hints=['读图','找出已知的点、线和角。','辅助线','想一想构造这条线的目的。','看关系','结合题设，说明哪些条件决定了结论。']
 if([11,93,103].includes(id)){
  const a=(id===11?(j===2?64:52):id===93?68:43),delta=id===11&&j===0?0:.864
  const top=at(0,0,2.176/sin(a*rad),a)
  rule(top,top.map(x=>-x),0,teal)
  for(const y of delta?[-delta,delta]:[0])rule([-3.42,y],[3.427,y])
  const p=[delta/tan(a*rad),delta],q=p.map(v=>-v)
  const qSide=id===93||id===11&&j===1
  segment(q,.643,0,a);dot(q)
  if(id!==103)cap(a+'°',q,.951,.344)
  segment(p,.602,qSide?a-180:delta?0:180,qSide?0:delta?a:180+a,lilac,1)
  if(delta){dot(p,1);same([-3.232,delta],[-1.71,delta],1,2);same([-3.232,-delta],[-1.71,-delta],1,2)}
  else{segment(q,.823,a,180,teal,2);segment(q,.823,180+a,360,teal,2)}
  if(id===103)segment(p,.642,0,a,lilac,2)
  hints=['已知角','先确定两边和顶点。','比较角','辨认同位、内错、同旁或对顶关系。','核条件','题目已知平行，还是需要证明平行？']
 }else if([12,96,108].includes(id)){
  const rightAng=id===96
  for(const sign of [-1,1]){
   const x=1.899*sign,g=sign===-1?0:1
   const p=[x+(rightAng?1.406:.492)*sign,1.322],q=[x-1.407,-1.293],r=[x+1.407,-1.293]
   panel([p,q,r],g)
   vertex([p,q,r],g?(id===108?'DEF':'DFE'):'ABC',[[0,.288],[0,-.314],[0,-.314]])
   const s=sign===-1?q:r,t=sign===-1?r:q
   if(rightAng){right(s,p,t,0);same(p,t,2,1);same(s,p,1,2)}
   else if(id===108||j===2){
    segment(s,.48,sign<0?0:118,sign<0?62:180,orange,1)
    segment(p,.48,sign<0?251:225,sign<0?306:289,lilac,2)
    same(s,p,1,2)
   }else{
    same(s,p,2);same(s,t,1)
    if(j===1)segment(s,.45,sign<0?0:118,sign<0?62:180,red,2)
    else same(t,p,3,2)
   }
  }
  hints=['对照','转动或翻折图形时，边长和角度会改变吗？','找对应','先认出第一组相等的边或角。','再比较','按对应顺序写出两组三角形。']
 }else if([13,22,23,94,95,97,98,99,106,109,110,144,145].includes(id)){
  let A=[-.849,1.812],B=base[0],C=base[1]
  if(id===13){let half=(j===0?22:46)*rad,r=3.32*tan(half);A=[0,1.76];B=[-r,-1.56];C=[r,-1.56]}
  if(id===22){A=[2.163,1.613];B=[-2.163,-1.631];C=[2.163,-1.631]}
  if(id===23||id===145){
   const ang=id===145?60:[30,60,120][j],u=id===145?6:j?5:8*cos(ang*rad),v=id===145?4:j?3:8
   const x=min(v*cos(ang*rad),0),w=u-x,r=min(5.8/w,3.189/(v*sin(ang*rad)))
   A=[(-w/2-x)*r,-1.429];B=at(...A,v*r,ang);C=[A[0]+u*r,A[1]]
  }
  if(id===144){
   // A = 30°, AC = √3, BC = 1. B lies on the ray from A meeting the circle twice.
   const s=1.819
   A=[-1.77,-.297];C=[A[0]+sqrt(3)*s,A[1]];B=at(...A,s,30)
   const D=at(...A,2*s,30)
   rule(A,C);rule(A,D);ring(C,s,teal,1);rule(C,B,2,orange);rule(C,D,2,orange)
   vertex([A,C],'AC',[[-.26,-.084],[0,-.307]])
   tag(B,'B₁',[-.111,.287],2);tag(D,'B₂',[.215,.256],2)
   segment(A,.683,0,30);cap('30°',A,1.054,.261)
   return [['定射线','固定已知边与已知角。'],['画圆','另一个顶点到 C 的距离是定值。'],['数交点','只保留射线上能够构成三角形的交点。']]
  }
  if(id===94){
   B=[-2.866,-1.202];C=[2.866,-1.202];A=at(...B,5.732*3/7,66)
   panel([A,B,C])
   segment(B,5.732*3/7,0,120,teal,1)
   const g=b.group(0,0,0,layers[2]);for(const a of[20,97]){const P=at(...B,5.732*3/7,a);dash(P,C,orange,2);dash(P,B,teal,2)}
   edge(A,B,'3',-.231,.146);edge(B,C,'7',0,-.329);cap('?',mix(A,C),.063,.291)
   return [['三边','固定长度为 7 的边。'],['定长','另一个端点到左端距离固定为 3。'],['比较','第三边能否刚好和另两边的差一样长？']]
  }
  if(id===95){
   const u=3.347
   B=[-2.801,-1.433];C=[B[0]+u,-1.433]
   A=at(...B,u*sin(55*rad)/sin(50*rad),75);A[1]>.0&&(A[1]=B[1]+(A[1]-B[1])*.922)
   const h=3.178;A=[B[0]+h/tan(75*rad),B[1]+h];C=[A[0]+h/tan(55*rad),B[1]]
  }
  if(id===99){B=[-3.127,-.857];C=[3.127,-.857];A=[3.127,-.857+6.254*7/24]}
  if(id===106){B=[-2.157,-1.627];C=[2.157,-1.627];A=[-2.157,1.608]}
  if(id===109){A=[-3.187,-1.433];B=[3.187,-1.433];C=[A[0]+6.374*4/13,A[1]+6.374*6/13]}
  if(id===110){A=[3.24,.832];B=[-3.24,-.788];C=[3.24,-.788]}
  panel([A,B,C])
  const points=[A,B,C]
  for(const [i,p] of points.entries())tag(p,'ABC'[i],p[1]<0?[0,-.318]:[0,.294])
  if(id===13){
   const M=mix(B,C);same(A,B,1,0);same(A,C,1,0);rule(A,M,1,teal);right(M,A,B,2)
   same(B,M,2,2);same(M,C,2,2)
   const deg=j===0?22:46
   segment(A,.715,270-deg,270+deg,orange)
   if(!j)cap('44°',A,0,-1.036)
   else{segment(B,.615,0,44,orange);cap('44°',B,.931,.293)}
   hints=['等腰','先看哪两条边相等。','作中线','从顶点连到底边中点。','三线合一','这条线还兼有哪两种作用？']
  }
  if(id===22||id===99||id===110){
   const sides=id===22?(j===2?['8 m','?']:['4','3']):id===110?['12 m','?']:['24','7']
   edge(B,C,sides[0],0,-.33);edge(C,A,sides[1],.314,0)
   if(id===99)edge(A,B,'25',0,.286)
   right(C,A,B,id===99?2:0)
   rule(C,B,1,orange,.058);rule(C,A,2,teal,.058);segment(B,.754,0,atan2(A[1]-B[1],A[0]-B[0])/rad,lilac,1)
   hints=['三条边','先辨认最长的边和所研究的角。','水平边','把与这个角相邻的直角边标出来。','竖直边','这条边与水平边是什么数量关系？']
  }
  if(id===23||id===145){
   const ang=id===145?60:[30,60,120][j]
   segment(A,.558,0,ang,orange)
   if(ang>45)cap(ang+'°',A,.71,.277)
   if(id===145||j){edge(A,C,id===145?'6':'5',0,-.331);edge(A,B,id===145?'4':'3',-.268,.046)}
   else edge(C,B,'4',.319,0)
   const M=[B[0],C[1]];dash(B,M,teal,1);right(M,B,norm(M,C)<.01?A:C,2)
   if(M[0]<A[0])dash(A,M,teal,1)
   rule(C,B,2,orange)
   hints=['已知量','先找角的对边与两条邻边。','作高','从顶点向底边所在直线作垂线。','看对边','用已知的边角关系选择合适的定理。']
  }
  if(id===95){
   const D=[2.796,C[1]];rule(C,D);tag(D,'D',[0,-.295]);segment(C,.704,0,125);cap('125°',C,.889,.682)
   segment(A,.771,255,305,orange);cap('50°',A,.177,-1.02)
   segment(C,.545,125,180,lilac,1);segment(B,.699,0,75,teal,2)
  }
  if(id===97){const D=mix(B,C);tag(D,'D',[0,-.331]);rule(A,D,0,teal);same(B,D);same(D,C);dash(A,[A[0],B[1]],teal,2);right([A[0],B[1]],A,C,2)}
  if(id===98){
   const D=mix(A,B),E=mix(A,C)
   tag(D,'D',[-.244,.054]);tag(E,'E',[.171,.19]);rule(D,E,0,orange);edge(B,C,'12',0,-.351)
   for(const t of[B,C]){const m=mix(A,t);same(m,t,t===B?1:2,1);same(A,m,t===B?1:2,1)}
   rule(B,C,2,orange,.054)
  }
  if(id===106){
   const P=[B[0]+1.0785,B[1]+1.0785];ring(P,1.0785,teal)
   tag(P,'I',[.175,.202]);for(const p of[A,B,C])rule(p,P,1,orange,.021)
   for(const y of[[B[0],P[1]],[P[0],B[1]],[P[0]+.6471,P[1]+.8628]])rule(P,y,2,teal,.027)
   hints=['内切圆','图中选用周长 12、面积 6 的直角三角形。','分割','连接内心与三个顶点。','半径','三个小三角形向原来三边作的高有什么共同点？']
  }
  if(id===109){
   const D=[C[0],A[1]];tag(D,'D',[0,-.305]);rule(C,D,0,teal);right(D,C,B,0);right(C,A,B,1);edge(A,D,'4',0,-.297);edge(D,B,'9',0,-.297)
   segment(A,.502,0,atan2(6,4)/rad,orange,1)
   segment(C,.527,270,360-atan2(6,9)/rad,orange,2)
  }

 }else if([16,17,89,100,101].includes(id)){
   let ps=[[-2,1.476],[3.115,1.476],[2,-1.476],[-3.115,-1.476]]
   if(id===17||id===101||id===89){
    const w=id===17&&j===2?1.726:2.928,h=id===17&&j===2?1.726:1.479
    ps=id===17&&j===1?[[-3.039,0],[0,1.79],[3.039,0],[0,-1.79]]:[[-w,h],[w,h],[w,-h],[-w,-h]]
   }
   if(id===100)ps=[[-1.384,1.431],[1.384,1.431],[2.987,-1.431],[-2.987,-1.431]]
   if(id===16&&j===2)ps=[[-2.144,1.46],[2.927,1.46],[2.144,-1.46],[-2.927,-1.46]]
   if(id===16&&j===0)ps=[[-1.44,1.28],[3.36,1.28],[1.44,-1.28],[-3.36,-1.28]]
   let [A,B,C,D]=ps
   if(id===89){
    // Display scale .279 world units per metre. Three sides total 20 m.
    A=[-1.674,1.479];B=[1.674,1.479];C=[1.674,.363];D=[-1.674,.363];ps=[A,B,C,D]
    const wall=rule([-3.64,A[1]],[3.64,A[1]],0,ink,.081)
    const sides=[[A,D],[D,C],[C,B]].map(([p,q])=>rule(p,q,0,blue,.061))
    const pegs=ps.map(p=>dot(p)),graph=region(ps,fills[0],.017,.047)
    txt('墙',0,1.876);txt('三边围栏共 20 m',0,-2.12,ink,.292)
    touch((x,y)=>{
      const a=clamp(Math.round((1.479-y)/.279*10)/10,1.4,9.4),w=(10-a)*.279,g=[[ -w,1.479],[w,1.479],[w,1.479-a*.279],[-w,1.479-a*.279]]
      for(const [i,idx]of[[0,0],[1,3],[2,2]])b.segment(sides[i],[...g[idx],.128],[...g[(idx+3)%4],.128])
      pegs.forEach((o,i)=>o.position.set(...g[i],.135))
      graph.scale.set(w/1.674,a*.279/1.116,1);graph.position.y=1.479*(1-graph.scale.y)
      return '垂直边 '+a.toFixed(1)+' m     另一边 '+(20-2*a).toFixed(1)+' m'
    })
    return [['拖动','上下拖动改变边长，墙的一侧不计入围栏。'],['设未知数','若垂直墙的边为 x，平行墙的边怎样表示？'],['比较','面积是关于 x 的什么函数？']]
   }
   panel(ps)
   for(const [i,p]of ps.entries())tag(p,'ABCD'[i],[0,p[1]>=0?.283:-.287])
   if(id===101){
    const mids=ps.map((p,i)=>mix(p,ps[(i+1)%4]));panel(mids,2,1)
    for(let i=0;i<2;i++)rule(ps[i],ps[i+2],2,orange)
   }else if(id===100){
    same(A,D);same(B,C)
    for(const [p,q]of[[A,B],[D,C]])rule(p,q,2,orange,.063)
   }else{
    rule(A,C,1,orange);rule(B,D,2,teal);dot(O,2,teal)
    if(id===16&&j===0)edge(A,D,'6',-.316,.006)
    if(id===16&&j===2)segment(D,.544,0,75,orange)
   }
   hints=id===100?['看图','只画出题目给定的条件。','等边','同一组对边相等。','平行','注意看，两组标记是否落在同一组对边上？']:['四边形','观察边与角的特征。','连接','先添一组线段观察。','比较','从长度、平行和垂直关系描述图形。']
 }else if(id===18){
   const n=[5,6,8][j],ps=Array.from({length:n},(_,i)=>at(0,0,1.97,90+i*360/n))
   panel(ps)
   for(let i=2;i<n-1;i++)rule(ps[0],ps[i],1,teal,.022)
   for(const [i,p]of ps.entries())dot(p,0,orange,.068)
   const P=ps[1],q=between(ps[0],P,1.29)
   rule(P,q,2,orange);segment(P,.384,180+180/n,180+540/n,orange,2)
   hints=['正多边形','先数清有几条边。','分割','从同一顶点出发，分成了几个三角形？','外角','延长一条边，观察外角和内角的关系。']
 }else if([19,20,21,104,105,107,140].includes(id)){
   if(id===21||id===107||id===140){
    const a=id===140?120:id===107?216:j===2?90:60
    const p=[-.417,-.128],ray=arc(p,2.068,90-a/2,90+a/2)
    region([p,...ray],fills[0]);dot(p);tag(p,'O',[0,-.319])
    for(const v of[ray[0],ray.at(-1)])rule(p,v)
    path(ray,orange,.053)
    ring(p,2.068,teal,1);segment(p,.627,90-a/2,90+a/2,red,2)
    txt(id===107?'母线 5':id===140?'r = 4':'r = 6',2.626,.316,ink,.317)
    if(id!==107&&(id===140||j!==2))txt(a+'°',2.623,-.309,orange)
    hints=['扇形','先指出半径和弧。','补全圆','这段弧占整圆的几分之几？','圆心角','先确定题目用的是角度还是弧度。']
   }else if(id===104){
    const p=[-1.811,-.171],P=[p[0]+13*.383,p[1]],r=5*.383
    const R=[p[0]+25*.383/13,p[1]+60*.383/13]
    ring(p,r);tag(p,'O',[-.163,-.221]);tag(P,'P',[.227,0]);tag(R,'T',[0,.296])
    rule(P,R);rule(p,P,0,teal);rule(p,R,1,orange);right(R,p,P,2)
    edge(p,P,'13',0,-.31);edge(p,R,'5',-.18,.081,1)
    hints=['切线','找出切点和圆外一点。','连半径','连接圆心和切点。','直角','认出直角三角形后，哪条是斜边？']
   }else if(id===105){
    ring(O,1.873)
    const ps=[180,75,0,-69].map(a=>at(0,0,1.873,a))
    for(const [i,p] of ps.entries()){
      rule(p,ps[(i+1)%4])
      tag(p,'ABCD'[i],[p[0]*.158,p[1]*.149]);if(i%2===1)rule(O,p,1,teal,.027)
    }
    segment(ps[0],.573,-34.5,37.5)
    segment(ps[2],.557,127.5,235.5,lilac,2)
    txt('72°',-.872,0,orange)
   }else{
    const r=id===19?1.951:1.592
    const v=id===19?[.6,.8,12/13][j]:[.75,1,1.25][j]
    const h=r*v,x=sqrt(max(0,r*r-h*h)),A=[-x,h],B=[x,h],M=[0,h]
    ring(O,r,blue);tag(O,'O',[0,-.302]);rule(id===19?A:[-3.31,h],id===19?B:[3.31,h],0,orange)
    if(h<=r){tag(A,'A',[-.171,.246]);if(x>.058)tag(B,'B',[.176,.245]);rule(A,O,2,teal)}
    if(id===20)rule(O,[-r,0],2,blue,.043)
    rule(O,M,1,teal);right(M,O,[3.31,h],1)
    hints=id===19?['弦','先明确已知量是弦长还是半弦长。','作垂线','从圆心向弦作垂线。','连半径','观察半径、弦心距和半弦组成的三角形。']:['直线','先估计直线与圆有几个公共点。','距离','从圆心向直线作垂线。','半径','比较半径与圆心到直线的距离。']
   }
 }else if([15,102,113].includes(id)){
   const p=[-1.349,0],q=[1.349,0]
   if(id===113){
    const A=[-1.761,1.71],B=[1.761,1.71],C=[-1.761,-1.71]
    tag(A,'A');tag(B,'B');tag(C,'A′',[0,-.29],1)
    rule([-3.61,0],[3.61,0],0,ink,.022)
    const v=[.916,0],obj=dot(v),rods=[A,B,C].map((p,i)=>rule(p,v,i===2?1:0,i===2?teal:blue))
    dash(C,A,teal,1);rule(C,B,2,orange,.027)
    touch(x=>{
     x=clamp(x,-3.57,3.57);obj.position.x=x
     for(const [i,p]of[A,B,C].entries())b.segment(rods[i],[...p,.116],[x,0,.116])
     return 'P  ('+Number(((x+1.761)*2/1.761).toFixed(2))+', 0)'
    })
    hints=['移动点','拖动橙色点，比较两段之和。','对称','把 A 关于横轴对称，改变的是哪一段？','最短路','让绿色线段与右侧蓝色线段在同一直线上。']
   }else if(id===15&&j===1){
    const v=[-2.094,-1.572],a=[2.906,-1.572],z=at(...v,4.37,53),P=at(...v,3.529,26.5)
    rule(v,a);rule(v,z);tag(P,'P')
    const t=at(...v,3.529*cos(26.5*rad),53)
    dash(P,t,teal,1);dash(P,[P[0],v[1]],teal,1);rule(v,P,2,orange)
   }else if(id===15&&j===2){
    const pts=[34,160,241].map(t=>at(0,0,1.924,t))
    panel(pts);for(const p of pts)rule(p,O,1,teal);tag(O,'O');ring(O,1.924,lilac,2)
   }else{
    rule(p,q);tag(p,'A',[0,-.291]);tag(q,'B',[0,-.291])
    for(const v of[p,q])ring(v,2.067,teal,id===102?0:1)
    for(const h of[-1,1])dot([0,h*sqrt(2.067**2-1.349**2)],1)
    rule([0,-2.079],[0,2.079],2,lilac)
   }
   if(id!==113)hints=['看条件','先找出距离相等的对象。','作辅助线','把相等的长度标出来。','找轨迹','检查得到的点或线是否满足条件。']
 }else if(id===91||id===112||id===116){
   const o=[-1.232,.017],P=[1.207,0]
   if(id===91){
    const pos=i=>[-1.486+i*.698,.098]
    rule([-3.533,.098],[3.562,.098],0,ink,.021);tag(pos(0),'A');tag(pos(6),'B');tag(pos(2),'C₁',[0,.274],1);tag(pos(-2),'C₂',[0,.274],2)
    segment(pos(0),1.396,0,180,orange,2);edge(pos(0),pos(6),'6',0,-.356)
    hints=['直线','先固定 A 和 B。','同侧','若 C 在 AB 之间，和谁更近？','异侧','保持 AC 不变，换到 A 的另一侧。']
   }else{
    const a=id===112?[-3,1.5]:[-2.4,1.6],z=id===112?[1,-.5]:[2.4,-1.6],m=id===112?O:mix(a,z)
    rule([-3.64,0],[3.64,0],0,ink,.021);rule([0,2.06],[0,-2.06],0,ink,.021)
    tag(m,id===112?'O':'C',[.183,.267],id===112?0:1)
    tag(z,id===112?'A':'B',[0,.312]);tag(a,id===112?'A′':'A',[0,.29],id===112?2:0)
    rule(z,m,1,blue);rule(m,a,2,orange)
    if(id===116){same(m,a,1,2);same(m,z,1,2)}
   }
 }else if(id===92||id===117){
   const side=2.965,ox=id===117?-.861:-1.437,oy=-1.44,z=[ox,oy],ang=id===117?60:37.75
   arrow(z,[ox+3.53,oy],ink);arrow(z,[ox,1.935],ink)
   const M=at(...z,3.541,ang);rule(z,M);dot(M)
   cap(id===117?'北':'', [ox,1.958]);cap(id===117?'东':'',[ox+3.53,oy],.242,.025)
   segment(z,.88,id===117?ang:0,id===117?90:ang,orange,0)
   if(id===117){cap('车站',z,0,-.371);cap('学校',M,.54,0);cap('30°',z,.405,1.226);edge(z,M,'4 cm',.622,-.108,2)}
   else{cap('37°45′',z,1.529,.44);segment(z,1.272,ang,90,lilac,2)}
   right(z,[ox,1.954],[ox+2,oy],1)
   hints=id===92?['已知角','度和分之间采用什么进制？','直角','用哪一个总角度做减法？','余角','如果分不够减，怎样向度借一位？']:['定方向','从正北出发，向东转过指定的角。','方位','对照正北与正东的夹角。','距离','用比例尺换算长度，注意厘米和千米。']
 }
 return [[hints[0],hints[1]],[hints[2],hints[3]],[hints[4],hints[5]]]
}

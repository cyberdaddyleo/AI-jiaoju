import {row,blue,orange,teal,sand,red,lilac,ink,clamp,rad,hue,arc} from './easel.js'
const {min,max,cos,sin,abs,sqrt,PI,round,ceil,exp,pow,floor,log,tan}=Math
const compact=n=>Number.isFinite(n)?String(+n.toFixed(2)).replace('-','−'):'—'
const combine=(a,b)=>a.map((v,i)=>v+b[i])
const notes=(a,b,c,d,e,f)=>[[a,b],[c,d],[e,f]]
const move='沿水平方向拖动标记，观察图像的变化。'
export const relations=[0,1,2,3,4,5,6,7,8,9,10,14,24,25,26,27,39,40,42,43,45,55,56,57,85,86,87,88,90,111,128,130,131,132,133,134,135,136,137,138,139,141,142,143,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,187,193]
export function plot(d,j,id){
 const {T,b,txt,print,script,dash,arrow,rivet,line,path,region,surface,change,reflect,touch,layers}=d
 let xl=-5,xu=5,yl=-3,yu=3,dx=1,dy=1,banner='',axisX='x',axisY='y'
 let px=null,lim=x=>x,trace=null
 const frame=(a,b,c,d,s=1,t=s)=>{xl=a;xu=b;yl=c;yu=d;dx=s;dy=t}
 const X=x=>-3.558+7.116*(x-xl)/(xu-xl),Y=y=>-1.99+3.98*(y-yl)/(yu-yl)
 const invX=x=>xl+(x+3.558)*(xu-xl)/7.116
 const xy=(x,y)=>[X(x),Y(y)]
 const to=q=>xy(...q)
 const ok=(x,y)=>Number.isFinite(x+y)&&xl-1e-6<=x&&x<=xu+1e-6&&yl-1e-6<=y&&y<=yu+1e-6
 function setAxes(){
  const ox=X(clamp(0,xl,xu)),oy=Y(clamp(0,yl,yu))
  script(({text,line:p})=>{
   const axis='#284864',grid='#c6d7e8',fine='#3c5a77'
   for(let i=ceil(xl/dx);i<=xu/dx+.0005;i++){
    const x=X(i*dx);p([x,-2.012],[x,2.02],grid,.013)
    p([x,oy-.064],[x,oy+.066],axis,.021)
    if(i&&abs(x-ox)>.157&&x<3.659)text(compact(i*dx),x,oy-.248,.234,fine,'center',550,.62)
   }
   for(let i=ceil(yl/dy);i<=yu/dy+.0005;i++){
    const y=Y(i*dy);p([-3.569,y],[3.621,y],grid,.013)
    p([ox-.062,y],[ox+.057,y],axis,.021)
    if(axisY&&i&&abs(y-oy)>.163&&y<1.936)text(compact(i*dy),ox-.118,y,.227,fine,'right',550,.492)
   }
   const head=(a,b)=>p(a,b,axis,.027)
   head([-3.615,oy],[3.735,oy]);head([3.735,oy],[3.607,oy+.062]);head([3.735,oy],[3.607,oy-.062])
   head([ox,-2.076],[ox,2.187]);head([ox,2.187],[ox-.074,2.011]);head([ox,2.187],[ox+.074,2.011])
   if(xl<=0&&xu>=0&&yl<=0&&yu>=0)text('O',ox-.128,oy-.187,.219,axis)
   text(axisX,3.828,oy+.176,.246,axis,'center',650,.33);text(axisY,ox+.216,2.265,.238,axis,'center',650,.456)
  },0,true)
 }
 function branch(f,col=blue,k=0,t0=xl,t1=xu,n=264,w=.039,point=(x,y)=>[x,y]){
   const raw=row(t0,t1,t=>point(t,f(t)),n)
   let p=[]
   const flush=()=>{if(p.length>=2)path(p,col,w,.089+.012*k,layers[k]);p=[]}
   for(const v of raw){
    if(!ok(...v)){flush();continue}
    const r=to(v),last=p.at(-1)
    if(last&&Math.abs(r[1]-last[1])>2.2)flush()
    p.push(r)
   }
   flush()
 }
 function stroke(a,z,col=teal,k=1,w=.026){
  const x=z[0]-a[0],y=z[1]-a[1]
  const ext=[0,1]
  for(const [v,h,l,u]of[[a[0],x,xl,xu],[a[1],y,yl,yu]]){
    if(h===0){if(v<l||v>u)return;continue}
    const l0=(l-v)/h,l1=(u-v)/h
    ext[0]=max(ext[0],min(l0,l1));ext[1]=min(ext[1],max(l0,l1))
  }
  if(ext[0]>=ext[1])return
  const v=ext.map(t=>[a[0]+t*x,a[1]+t*y])
  line(to(v[0]),to(v[1]),col,w,.114+k*.023,layers[k])
 }
 const circle=(x,y,r,col=blue,k=0,rv=r)=>branch(s=>s,col,k,0,2*PI,142,.036,a=>[x+r*cos(a),y+rv*sin(a)])
 const point=(a,col=orange,k=0,size=.083)=>rivet(...to(a),col,size,.148,layers[k])
 const aux=(p,q,col=teal,k=1)=>dash(to(p),to(q),col,.023,k)
 const vector=(a,q,col=blue,k=0)=>arrow(to(a),to(q),col,.034,k)
 const caption=(s,p,hx=.16,hy=.255,col=ink,k=0,sz=.298)=>txt(s,clamp(X(p[0])+hx,-3.754,3.739),clamp(Y(p[1])+hy,-2.201,2.296),col,sz,k,1.54)
 const vert=(x,col=teal,k=1)=>aux([x,yl],[x,yu],col,k)
 const hor=(y,col=orange,k=1)=>aux([xl,y],[xu,y],col,k)
 function slider(f,start=1,from=xl,to=xu,step=0){
   trace=f;px=start;lim=t=>clamp(step?round(t/step)*step:t,from,to)
 }
 function track(){
   if(px===null)return
   const handle=rivet(0,0,orange,.112,.184,surface)
   const vertical=b.rod([0,0,0],[0,1,0],.017,0xe99536,surface)
   const base=Y(clamp(0,yl,yu))
   function set(x){
     px=lim(x)
     const y=trace(px),valid=ok(px,y)
     vertical.visible=handle.visible=valid&&Number.isFinite(y)
     if(valid){
      handle.position.set(X(px),Y(y),.184)
      b.segment(vertical,[X(px),base,.067],[X(px),Y(y),.067])
     }
     return valid?(axisX+' = '+compact(px)+(axisY?'     '+axisY+' ≈ '+compact(y):'')):'当前横坐标的点不在图示范围内'
   }
   touch(x=>set(invX(x)))
   set(px)
 }
 let tags=['看图',move,'添辅助线','注意图中的交点、转折点和边界。','比一比','从不同位置取值，重新检查条件。']

 const title=s=>{banner=s}
 const O=[0,0]
 let f
 if(id===0){
   if(j===0){frame(-1,9,-1,4.6,1);f=x=>sqrt(x-2);title('y = √(x − 2)');branch(f,blue,0,2);point([2,0]);slider(f,5,2,9);vert(2);stroke([2,0],[9,0],teal,2)}
   if(j===1){frame(-3,7,-2.8,2.8);f=x=>1/(x-2);title('y = 1 / (x − 2)');branch(f);slider(f,3.25);vert(2);hor(0,teal,2)}
   if(j===2){frame(-1,7,-2,10,1,2);f=x=>x*(6-x);title('面积随边长变化');branch(f,blue,0,.02,5.98);slider(f,2,.05,5.95);vert(6);vert(0,teal,2)
    for(const x of[0,6]){const handle=point([x,0],teal,1);b.rod([X(x),Y(0),.212],[X(x),Y(0),.261],.065,0xffffff,layers[1])}}
   tags=['看图','拖动橙色标记，观察哪些位置能取到值。','找边界','注意边界本身能否取到。','验条件','把分母、根号里的数或实际长度代回检查。']
 }else if(id===1){
   frame(-.5,7,-2,25,1,5);title('寄件费用');axisX='kg';axisY='元'
   f=x=>8+max(0,x-2)*3;branch(f,blue,0,0);slider(f,[1,5,6][j],1,7,1);vert(2);point([2,8],teal,1)
   if(j===2)branch(x=>3*x,orange,2,0);else vert([1,5,6][j],orange,2)
   tags=['计费线','逐千克拖动标记，观察价格怎么变。','首重','在分界点两侧，增加一千克的费用相同吗？','比较','把题目指定的重量标在线上，再比较。']
 }else if([2,3,5,9,10,39,40,45].includes(id)){
   const sets={
    2:[['x³ − x',x=>x**3-x],['x² + 1',x=>x*x+1],['x² + x',x=>x*x+x]],
    3:Array(3).fill(['x²',x=>x*x]),
    5:[['x³',x=>x**3],['x⁻²',x=>1/(x*x)],['√x',Math.sqrt]],
    9:[['x³ − 2x',x=>x**3-2*x],['x sin x',x=>x*sin(x)],['(2x + 1)³',x=>(2*x+1)**3]],
    10:[['−x²',x=>-x*x],['x²',x=>x*x],['x³',x=>x**3]],
    39:[['x² − 5x + 6',x=>x*x-5*x+6],['x² − 4x + 4',x=>(x-2)**2],['x² + x + 1',x=>x*x+x+1]],
    40:[...Array(2).fill(['2x² − 5x + 2',x=>2*x*x-5*x+2]),['x² − 5x + 6',x=>x*x-5*x+6]],
    45:[...Array(2).fill(['(x − 1)(x − 3)',x=>(x-1)*(x-3)]),['(x − 2)²',x=>(x-2)**2]]
   }
   const [name,fn]=sets[id][j];f=fn;title('y = '+name)
   frame(-3.5,3.5,-4,5)
   if(id===3)frame(-4,4,-1.6,10,1,2)
   if(id===5&&j===2)frame(-3,6,-1.3,3.8)
   if(id>=39)frame(-2,6,-2.3,5)
   const left=id===3&&j===0?0:id===3?-3:id===5&&j===2?0:xl,right=id===3&&j===1?0:id===3?3:xu
   branch(f,blue,0,left,right)
   const starter=clamp(id>=39?1.5:id===3&&j===1?-1.35:id===9&&j===2?-.02:1,left,right)
   slider(f,starter,left,right)
   if(id===9||id===10){
    const q=id===9?.31:0,slope=(f(q+.0001)-f(q-.0001))/.0002
    point([q,f(q)],teal,1);branch(x=>f(q)+slope*(x-q),teal,1)
    vert(q,orange,2)
    tags=['函数','从左向右观察图像的变化。','切线','图中示范点的切线斜率有什么意义？','两侧','看切点左右，函数的变化方向是否相同？']
   }else if(id>=39){
    hor(0,orange);const q=id===39?[2.5,2,-.5][j]:id===40?(j===2?2.5:1.25):2
    vert(q,teal,2);point([q,f(q)],teal,2)
    tags=['抛物线','先辨认开口方向。','横轴','观察图像在哪些位置接触或穿过横轴。','对称轴','对照顶点和横轴的相对位置。']
   }else if(id===2||id===5){
    vert(0);branch(x=>f(-x),teal,1,xl,xu,294,.024);branch(x=>-f(-x),orange,2,xl,xu,294,.021)
    tags=['原图','先检查函数允许取值的范围。','左右镜像','绿色表示左右镜像，观察与原图能否重合。','绕原点','橙色是原图绕原点旋转半周的结果。']
   }else{vert(left);vert(right);point([left,f(left)],teal,2);point([right,f(right)],teal,2);tags=['区间','从左向右沿着图像拖动。','端点','先确认这个区间的两端。','比较','对照区间两端和内部的函数值。']}
 }else if(id===4){
   frame(-3.5,6,-3,8,1,2);title('指数与对数')
   f=x=>2**x;branch(f);branch(x=>Math.log2(x),teal,1,.032,xu)
   stroke([-3,-3],[6,6],orange,2);slider(f,1.5,-2,3)
   tags=['指数','拖动橙色点，观察底数为 2 的指数函数。','对数','把同一对数值交换横、纵坐标。','对称','想想指数与对数为何可以互相转化。']
 }else if(id===6){
   frame(-.05,2.55,-3.4,4.3,.5,1)
   f=[x=>x*x-2,x=>x*x-3,x=>2*x-3][j]
   title(['y = x² − 2','y = x² − 3','y = 2x − 3'][j]);branch(f)
   for(const x of [1,2]){point([x,f(x)]);vert(x,teal,1)}
   vert(1.5,orange,2);slider(f,1.5,1,2)
   tags=['图像','拖动标记，寻找函数值变号的位置。','端点','对比两个端点的函数值。','取中点','中点的函数值若为零，还需要继续二分吗？']

 }else if([7,8,14,42,43,56,57,111,152,153,154,155,156,157,158].includes(id)){
   frame(-5.34,5.34,-3,3);let a=[1,2],q=[2,-1]
   if(id===7||id===8||id===153){
    frame(-2.4,2.4,-1.35,1.35,.5,.5)
    const angle=(id===7?Math.atan2(3,-4):id===8?[75,15,60][j]*rad:PI/2)
    const p=[cos(angle),sin(angle)]
    circle(0,0,1,teal)
    vector(O,p);point(p)
    aux(p,[p[0],0]);aux(p,[0,p[1]])
    if(id===153){
      axisX='Re';axisY='Im'
      for(let i=0;i<4;i++){
       const z=[cos(i*PI/2),sin(i*PI/2)]
       point(z,orange,1);caption(['1','i','−1','−i'][i],z,.21,.22,lilac,2)
      }
      tags=['单位圆','从正实轴看起，每乘一个 i 转过直角。','四点','按逆时针数一周需要几步。','标记','用指数除以 4 的余数定位。']
    }else{
     if(id===8)vector(O,[cos(([45,45,30][j])*rad),sin(([45,45,30][j])*rad)],orange,2)
     else vector(O,[-p[0],p[1]],teal,2)
     path(arc(O,.32,0,angle/rad).map(to),orange,.023,.109)
     title('单位圆');tags=['角','先看终边落在哪一个象限。','投影','余弦与正弦分别对应哪一个坐标？','对照','比较两条半径的方向。']
    }
   }else if(id===14||id===111){
    frame(-8.91,8.91,-5,5,2,1)
    a=id===111?[-3,4]:[2,3];q=id===111?[0,4]:[[-2,3],[2,-3],[-3,2]][j]
    point(a);caption('P',a,.268,.184)
    aux(a,[0,a[1]]);aux(a,[a[0],0])
    if(id===14){stroke(a,q,teal,2);point(q,teal,2);caption('P′',q,.246,.184,teal,2)}
    else{stroke(a,q,teal,2)}
    tags=['点位','先读横坐标，再读纵坐标。','投影','分别向横、纵轴作垂线。','对照','比较点到坐标轴的水平、竖直距离。']
   }else if(id===158){
    frame(-1.38,7.53,-.77,4.23)
    const vs=[O,[6,0],[0,3]]
    for(const [i,p] of vs.entries()){
     stroke(p,vs[(i+1)%3],blue,0);point(p)
     const mid=combine(vs[(i+1)%3],vs[(i+2)%3]).map(x=>x*.5)
     aux(p,mid,teal,1);point(mid,orange,1,.063)
    }
    point([2,1],lilac,2);caption('G',[2,1],.24,.209,lilac,2)
    tags=['三角形','先标出三个顶点。','中线','将顶点与对边中点相连。','重心','比较重心到顶点与到相应中点的距离。']
   }else if(id===154||id===152){
    axisX='Re';axisY='Im'
    if(id===154){
     const p=[0,2];point(p);point([1,0],teal);point([-1,0],teal)
     aux(p,[1,0]);aux(p,[-1,0]);vert(0,lilac,2)
     tags=['复平面','把两个模分别看作两段距离。','连线','到两个定点等距的点在哪里？','轨迹','沿垂直平分线选择两点，检查距离。']
    }else{
     title('实部与虚部');vert(0,teal,1);point([0,0],red,2)
     for(const y of[1.45,-1.45])point([0,y],orange)
     tags=['实虚轴','先明确两个方向的含义。','虚轴','纯虚数的实部有什么要求？','原点','当虚部也为零时还满足题意吗？']
    }
   }else{
    let complex=[42,43].includes(id)
    if(complex){axisX='Re';axisY='Im'}
    if(id===42&&j===2)a=[1,1],q=[1,-1]
    if(id===43)frame(-9,9,-5.06,5.06,2,1),a=[3,-4],q=[3,4]
    if(id===56){frame(-6.39,6.39,-3.59,3.59,2,1);q=[3,-1]}
    if(id===57)q=[[2,-1],[2,1],[-2,-1]][j]
    if(id===155){frame(-11.58,11.58,-5.764,7.25,2,2);a=[2,-3];q=[-4,6]}
    if(id===156){frame(-6.912,6.912,-2.22,5.54);a=[3,4];q=[2,0]}
    if(id===157)a=[1,1],q=[1,-1]
    vector(O,a);caption(complex?'z':id===56||id===57?'u':'a',a,.196,.214,blue)
    if(id!==43&&id!==155){vector(O,q,orange);caption(complex?'w':id===56||id===57?'v':'b',q,.15,-.241,orange)}
    else vector(O,q,orange,1)
    if(id===156){
     aux(a,[a[0],0]);vector(O,[a[0],0],lilac,2)
    }else if(id===157){
     vector(O,[4,2],lilac,1);aux([3,3],[4,2],teal,2);aux(q,[4,2],teal,2)
    }else if(id===43||id===155){
     aux(a,q,teal,1);aux(a,[0,a[1]],teal,2);aux(q,[0,q[1]],teal,2)
    }else if(id===56||id===42&&j===0){
     const r=id===56&&j===2?[2,4]:a,s=id===56&&j===1?[-3,1]:q


     if(r[1]<=yu){aux(r,combine(r,s));aux(s,combine(r,s));vector(O,combine(r,s),teal,2)}
     else{aux(a,combine(a,q));aux(combine(a,q),combine(r,q));vector(O,combine(r,q),teal,2)}
    }else{aux(a,q);aux(a,[a[0],0],teal,2);aux(q,[q[0],0],teal,2)}
    tags=complex?['复平面','横向读实部，纵向读虚部。','连线','从坐标关系检查代数运算。','对照','比较位置与模长，最后回到题目中验算。']:['向量','把起点移到原点进行比较。','辅助线','结合方向和长度看图。','关系','用坐标式检查图中向量的关系。']
   }
 }else if([24,85,86,87,88,90,159,160,193].includes(id)){
   if(id===24){
    frame(-6.72,6.72,-2,5.55,2,1);branch(x=>2*x)
    point([1,3]);caption('P',[1,3],-.211,.194)
    if(j===2)vert(1);else branch(j===0?x=>2*x+1:x=>3-.5*(x-1),teal,1)
    aux([0,3],[1,3],orange,2);aux([1,3],[1,0],orange,2)
    title('过点 (1, 3)')
   }else if(id===85||id===193){
    frame(-1,6,-2,13,1,2)
    f=x=>2*x+(id===85?3:2)
    for(const p of(id===85?[[1,5],[3,9]]:[[3,8]])){point(p);caption(id===85?p[0]===1?'A':'B':'M',p,-.164,.261)}
    branch(f,blue,id===193?1:0);slider(f,2,-1,5.5);if(id===85)vert(1);point([0,f(0)],teal,2)
   }else if(id===159){
    frame(-6,8,-1.6,6.269);point([2,1]);point([2,5]);stroke([2,yl],[2,yu],blue,0)
    hor(1,teal);hor(5,teal);aux([2,1],[2,5],orange,2)
   }else if(id===160){
    f=x=>(10-3*x)/4;branch(f);point(O)
    stroke(O,[1.2,1.6],orange,1);point([1.2,1.6],teal,2)
   }else if(id===86){
    frame(-3,6,-2,8)
    f=x=>2*x-1;branch(f);branch(x=>5-x,orange);point([2,3],teal,1);vert(2,teal,1);slider(f,1,-.5,4.5);hor(3,teal,2)
   }else if(id===87){
    frame(-5.5,5.5,-5,5,1,2);title('y = 6 / x');f=x=>6/x;branch(f)
    point([-2,-3],orange,1);point([3,2],orange,1);hor(-3,teal,2);hor(2,teal,2);slider(f,2.41)
   }else if(id===88){
    frame(-1,7,-10,14,1,4);f=x=>2*(x-1)*(x-5);branch(f)
    for(const p of [[1,0],[5,0],[0,10]])point(p)
    vert(3);point([3,-8],teal,2);slider(f,2,0,6)
   }else{
    frame(-2.66,2.66,-1.49,1.49,1,.5);circle(0,0,1);vert(.5)
    for(const sign of [-1,1])point([.5,sqrt(.75)*sign],orange,2)
   }
   tags=id===90?['看圆','固定一个横坐标。','竖线','画一条平行于纵轴的直线。','交点','同一横坐标能得到几个不同的纵坐标？']:['看条件','把题中的点或直线放到坐标系里。','辅助线','标出题目涉及的特殊位置。','核查','比较交点与投影，再用数量关系检验。']
 }else if([25,26,27,161,162,163,164,165,166].includes(id)){
   if(id===25||id===161){
    const [x,y,r]=id===161?[2,-2,5]:[[2,-1,3],[-2,1,3],[3,4,5]][j]
    frame(x-2.2*r,x+2.2*r,y-1.235*r,y+1.235*r,r>3?2:1,r>3?2:1)
    circle(x,y,r);point([x,y],teal,1);caption('C',[x,y],-.154,.259,teal,1)
    if(id===161){hor(1,orange,0);stroke([x,y],[6,1],orange,2);stroke([x,y],[2,1],teal,2)}
    else stroke([x,y],[x+r,y],orange,2)
   }else if(id===162){
    frame(-8,14,-6.173,6.173,2,2);circle(0,0,5);circle(6,0,5,teal)
    point([3,4],orange,1);point([3,-4],orange,1);vert(3,orange,2)
   }else if(id===26){
    frame(-11,11,-6.167,6.167,2,2)
    for(const sign of[-1,1]){
     branch(y=>3*sign*sqrt(1+y*y/16),blue,0,yl,yu,160,.039,(y,x)=>[x,y])
     branch(x=>sign*x*4/3,teal,1);point([sign*5,0],orange,2)
    }
   }else if(id===27||id===164||id===166){
    const s=id===27&&j===1?-1:1,p=id===166?1:2,v=id===27&&j===2
    frame(-8.49,8.49,-4.75,4.75,2,1)
    branch(t=>s*t*t/(4*p),blue,0,v?xl:yl,v?xu:yu,184,.035,(t,y)=>v?[t,y]:[y,t])
    const focus=v?[0,p]:[s*p,0]
    if(id===166){branch(x=>x+1,orange,1);point([1,2],teal,2)}
    else{
     point(focus,orange,1)
     if(v)hor(-p,teal,2);else vert(-p*s,teal,2)
     if(id===164){point([2,4]);stroke(focus,[2,4],orange,1);stroke([2,4],[-2,4],teal,2)}
    }
   }else{
    const s=id===163?5:2,r=id===163?3:1
    frame(-s*1.346,s*1.346,-s*.754,s*.754,id===163?2:1,1)
    circle(0,0,s,blue,0,r)
    if(id===163){for(const sign of[-1,1]){point([sign*4,0],teal,2);stroke(O,[s*sign,0],orange,1);stroke(O,[0,r*sign],teal,1)}}
    else{point([1,.5],orange,1);stroke([0,1],[2,0],teal,2)}
   }
   tags=['曲线','先从题目中确定曲线的位置和方向。','定位','找出关键点或关联直线。','图形关系','结合图像，用方程检查这些位置。']

 }else if(id===55||id===187){
   const mu=id===55?60:50,s=id===55?10.054:3
   frame(mu-3.55*s,mu+3.55*s,-.14,1.214,id===55?10:3,.5);axisY='';title('正态曲线示意')
   f=x=>exp(-.5*((x-mu)/s)**2);branch(f);vert(mu)
   const l=id===187?56:j===2?50:j===1?70:60,u=id===187?xu:j===2?70:xu
   const pts=[xy(l,0),...row(l,u,x=>xy(x,f(x)),96),xy(u,0)]
   region(pts,0x95e0db,.026,.023,layers[2])
   slider(f,mu-s)
   tags=['钟形曲线','拖动标记，看均值两边的变化。','均值','识别中心位置，对照左右对称的两部分。','区间','关注题目中的横坐标，概率用区域面积表示。']
 }else if(id===128){
   frame(-6,6,-6,6,2,2);f=x=>(x-1)/(x+2);title('示例  (x − 1) / (x + 2)')
   branch(f);vert(-2,red,1);vert(1,teal,2);slider(f,2)
   tags=['示例','用示例练习判断符号，再换成题中的式子。','分母','先排除让分母为零的值。','分子','找出零点，按各个区间取值验证。']
 }else if([130,131,132,133,134,135,136,137,138,139,141,142,143].includes(id)){
   if(id===130){f=x=>sqrt(x*x-1);title('√(x² − 1)');vert(-1);vert(1,teal,2)}
   if(id===131){frame(-3,3,-1.1,5);f=x=>x*x;branch(f,blue,0,0,2);point(O);point([2,4]);vert(0);branch(f,orange,2,-2,0);slider(f,1.54,0,2);f=null;title('0 ≤ x ≤ 2')}
   if(id===132){frame(-1,11,-3,3,2,1);for(let i=0;i<4;i++){point([1+i*3,2*(-1)**i],i%2?orange:blue,i===0?0:i===3?2:1);vert(1+i*3,teal,1)}title('f(x + 3) = −f(x)')}
   if(id===133){frame(-1,6,-.29,1.24,1,.25);f=x=>.5**x;hor(.125,teal,1);point([3,.125],orange,2);title('y = (1/2)ˣ')}
   if(id===134){frame(-1,7,-4,4);f=x=>-Math.log2(x-1);vert(1,orange);hor(-1,teal,2);title('y = log₁⁄₂(x − 1)')}
   if(id===135){frame(-.55,2.55,-1.6,1.6,.5,.5);branch(x=>x-1,blue,0,0,2);branch(x=>x-1+.8*sin(PI*x),orange,1,0,2)
     point([0,-1]);point([2,1]);hor(0,teal,2)
   }
   if(id===136){frame(.2,6.8,-50,1400,1,250);for(let i=1;i<=6;i++){const h=500*1.2**(i-1);stroke([i,0],[i,h],blue,(i>3?1:0),.088);point([i,h],orange,i>3?1:0)}vert(4,teal,2);title('每天增长 20%')}
   if(id===137){frame(-2,4,-8,19,1,4);f=x=>x**3;point([2,8]);branch(x=>12*x-16,teal,1);vert(2,orange,2);title('y = x³')}
   if(id===138){frame(-2.7,3.7,-5,20,1,5);f=x=>x**3-3*x;branch(f,blue,0,-2,3);slider(f,1,-2,3);for(const n of[-2,-1,1,3])point([n,f(n)],Math.abs(n)===1?teal:orange,Math.abs(n)===1?1:2);f=null;title('−2 ≤ x ≤ 3')}
   if(id===139){frame(-1,6,-.5,4);f=x=>x-1-log(x);vert(1,teal);point([1,0],orange,2);title('F(x) = x − 1 − ln x')}
   if(id===141){frame(-4,4,-1.72,1.72,1,.5);f=x=>sin(2*x);branch(x=>sin(2*(x+PI/6)),teal,1);vert(-PI/6,orange,2);title('y = sin(2x)')}
   if(id===142){frame(-.21,1.76,-6,6,.25,2);f=x=>tan(2*x);branch(f,blue,0,.001,PI/2-.001);slider(f,.364,.001,PI/2-.001);vert(PI/4);vert(PI/2,orange,2);f=null;title('y = tan(2x)')}
   if(id===143){frame(-6,6,-6,6,2,2);f=x=>3*sin(x)+4*cos(x);branch(x=>3*sin(x),teal,1);branch(x=>4*cos(x),orange,2);title('3sin x + 4cos x')}
   if(f){branch(f);slider(f,id===130?1.5:id===134?2.56:id===137?2:1)}
   const cue={
    130:['内层','先看复合函数中开平方的量。','左侧','在哪些区间根号内的值为负？','右侧','检查两端的边界能否取到。'],
    131:['原图','看清题目实际规定的区间。','对称轴','若取某个正数，它的相反数也在区间内吗？','假想镜像','橙色只表示镜像，不属于原函数。'],
    132:['初值','从已知横坐标出发。','递推','横坐标每增加 3，纵坐标如何变化？','末项','数清平移次数，再看符号。'],
    135:['一种可能','先看一条连接任意两端点的直线。','另一种可能','端点不变，能否画出形状不同的连续曲线？','对照','比较不同曲线与横轴的交点个数。'],
    136:['逐日增长','第一天是初值，第二天开始增长。','延伸','比较相邻两天的高度比。','第四天','从第一天到第四天，实际增长了几次？'],
    137:['切点','读出题目指定点的横坐标。','切线','斜率与这一点的导数有什么联系？','验算','切线是否经过题目给定的点？'],
    138:['区间','只比较指定区间内的函数值。','驻点','导数为零的点都是最大值点吗？','端点','不要漏掉两端的函数值。'],
    141:['原图','先找原图经过原点的位置。','平移','绿色曲线向左，函数内的自变量如何改写？','对照','对齐同一段波形的两个起点。'],
    143:['合成','先看两项相加得到的曲线。','正弦项','一项达到最大值时，另一项是多少？','余弦项','比较两个峰值对应的横坐标。']
   }
   tags=cue[id]||['曲线','拖动标记，观察自变量和函数值。','参考线','先看题目中给出的特殊位置。','取值范围','检查边界、交点和函数的变化方向。']
 }
 if(!tags.every(Boolean))throw Error('图像注释不完整')
 setAxes();track();d.caption(banner)
 return notes(...tags)
}

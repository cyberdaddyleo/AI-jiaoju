import {casework} from '../life/cabinet.js'
import {paintModel,blue,sky,orange,teal,ink,red,lilac,rad,hue,clamp,between} from './easel.js'
const {min,max,sqrt,PI,sin,cos,atan}=Math
import {spatialCases} from './spatial.js'
export {spatialCases}
export async function solids(c,id){
 const {T,root}=c,b=await casework(c)
 const {brick}=paintModel(c,b,root)
 const O=[0,0,0],kit=[],sections=[[],[],[]]
 let view=[.56,.361,1],active=0,stage=0,caption
 const cap=(a,b,c,d,e,f)=>[[a,b],[c,d],[e,f]]
 for(let j=0;j<(c.m.unit?3:1);j++){
  const g=b.group(),parts=sections.map(group=>{const o=b.group(0,0,0,g);group.push(o);return o})
  const wire=(a,d,k=0,col=blue,r=.04)=>b.rod(a,d,r,col,parts[k],{metalness:.16})
  const glue=(list,k=0,col=blue,r=.041)=>list.forEach((x,i)=>wire(x,list[(i+1)%list.length],k,col,r))
  const bead=(p,k=0,col=orange,r=.091)=>b.ball(r,col,...p,parts[k],{metalness:.18})
  const label=(s,p,k=0,col=blue)=>b.pin(s,p,parts[k],hue(col))
  const tint=(opacity=.38)=>({transparent:true,opacity,depthWrite:false,side:T.DoubleSide,roughness:.333})
  const facets=(ps,k=0,color=sky,alpha=.456)=>{
   const shape=new T.BufferGeometry()
   const indices=[]
   for(let i=1;i<ps.length-1;i++)indices.push(0,i,i+1)
   shape.setAttribute('position',new T.Float32BufferAttribute(ps.flat(),3))
   shape.setIndex(indices);shape.computeVertexNormals()
   return b.mesh(shape,color,0,0,0,parts[k],tint(alpha))
  }
  const hoop=(r,y,k=0,col=blue,w=.029)=>{
   const o=b.mesh(new T.TorusGeometry(r,w,10,88),col,0,y,0,parts[k]);o.rotation.x=PI*.5;return o
  }
  let alter=null
  if([58,59,115,175].includes(id)){
   const r=id===115?12/(2*PI):id===58?2:3,cone=id===175||id!==115&&j===1,sphere=id!==115&&id!==175&&j===2
   const h=id===115?8:id===58?(cone?sqrt(5):3):6
   view=id===115?[.186,.257,1]:[.454,.365,1]
   const center=sphere?O:[0,-h/2,0],edge=[r,center[1],0]
   b.mesh(sphere?new T.SphereGeometry(r,64,36):new T.CylinderGeometry(cone?0:r,r,h,80),0x67b8ff,0,0,0,parts[0],tint(.46))
   hoop(r,center[1]);bead(center,0,teal);wire(center,edge,0,orange,.058)
   if(id===58||id===59)label('r = '+r,[r*.59,center[1]-.188,.481*r],0,orange)
   if(!sphere){
    if(!cone)hoop(r,h*.5)
    wire(edge,[cone?0:r,h*.5,0],0,teal,.046);wire(center,[0,h*.5,0],1,lilac,.047)
    if(!cone||id!==58)label('高 '+(id===175?'h':h),[-r*.09,.098,.064],1,lilac)
    else label('母线 3',[1.264,.132,-.15],0,teal)
    if(id===175){
      hoop(1.5,0,2,red,.054)
      b.mesh(new T.CylinderGeometry(1.5,1.5,.07,56),orange,0,0,0,parts[2],tint(.788))
      b.mesh(new T.CylinderGeometry(0,1.5,3,56),orange,0,1.5,0,parts[2],tint(.321))
    }else if(id===115){
      const coords=Array.from({length:88},(_,i)=>[-r*cos(i*PI/87),-4+8*i/87,r*sin(i*PI/87)])
      b.tube(coords,.069,orange,parts[1],{},76);bead(coords[0],0,orange,.138);bead(coords.at(-1),0,orange,.138)
      label('起点',coords[0],0,orange);label('终点',coords.at(-1),0,orange)
      const points=[[-3,-4,0],[3,-4,0],[3,4,0],[-3,4,0]]
      facets(points,2,0x74befa,.387);glue(points,2,blue,.047);wire(points[0],points[2],2,orange,.064)
      label('6 cm',[0,-4,0],2);label('8 cm',[3,0,0],2)
      alter=k=>{parts[0].visible=k!==2;parts[1].visible=k===1}
    }else{
     const rSlice=cone?r*.5:r
     hoop(rSlice,0,2,red,.053)
     b.mesh(new T.CylinderGeometry(rSlice,rSlice,.058,52),orange,0,0,0,parts[2],tint(.54))
    }
   }else{
    hoop(r,0,1,teal,.046).rotation.x=0;hoop(r,0,2,orange,.038).rotation.y=PI/2
    label('球心',[0,.22,0],1)
   }
   caption=id===115?cap('圆柱','找出相隔半圈的两个端点。','沿侧面','观察从起点到终点沿侧面的路线。','展开','把半圈侧面铺平，比较长方形的对角线。'):id===175?cap('圆锥','观察底面与顶点的位置。','高度','沿高取中点。','截面','截面半径和原底面半径的比是多少？'):cap('外形','确认半径、轴线和曲面的位置。','中轴','先看过中心的剖面或轴线。','截面','观察水平截面与最大圆面之间的关系。')
  }else if(id===114){
   const units=[]
   for(const [i,count]of[1,3,2,2].entries()){
    const x=(i%2-.5)*1.228,z=(i>1?-.5:.5)*1.228
    for(let a=0;a<count;a++){
      const o=brick(1.204,1.204,1.204,[blue,orange,teal,lilac][i],x,a*1.225,z,.072,parts[0])
      units.push([o,a,i,x,z])
    }
    label(count+' 层',[x,1.225*(count-.25),z],1,[blue,orange,teal,lilac][i])
   }
   view=[.677,.636,1]
   alter=k=>{
    parts[1].visible=k===1
    for(const [o,a,i,x,z] of units){
     o.position.set(k===2?(i-1.5)*1.338:x,a*1.224,k===2?0:z)
     o.material.color.setHex(k===2?[0x246fda,0x139978,0xf59c24][a]:[blue,orange,teal,lilac][i])
    }
   }
   caption=cap('拼搭','数一数从上面可以看见几个位置。','标高度','观察每个位置有几层。','排开','拆成单列，逐层或逐列数一遍。')
  }else if([167,168,173,174].includes(id)){
   const a=id===173?3:id===174?3:2.011,w=id===173?1.5:2.011,h=id===173?1:id===174?1.5:2.011
   const frustum=id===167,tri=id===174
   const layer=(k,t)=>[[-a*k,t,w*k],[a*k,t,w*k],[a*k,t,-w*k],[-a*k,t,-w*k]]
   let lo=layer(1,-h),hi=layer(frustum?.496:1,h)
   if(tri){
    lo=[[-3,-1.5,2],[3,-1.5,2],[-2,-1.5,-2]]
    hi=[[-1,1.5,2]]
    const [B,C,D]=lo,A=hi[0]
    facets(lo,0,sky);glue(lo)
    for(const [i,q] of lo.entries()){wire(A,q);bead(q);label('BCD'[i],q)}
    bead(A);label('A',A)
    wire(A,[-1,-1.5,2],1,red,.063);facets([A,B,C],2,teal,.462)
    wire(D,[-2,-1.5,2],2,orange,.069)
    caption=cap('三棱锥','同一个几何体能用不止一种底面。','原底面','先用 BCD 和 A 到底面的高表示体积。','换底','改用 ABC 作底，橙色线段是什么？')
   }else{
    glue(lo);glue(hi,0,frustum?0x80b2d5:teal);if(frustum)glue(hi,1,teal,.05)
    facets(lo);facets(hi,frustum?1:0,0x69ceb8,.352)
    for(let i=0;i<4;i++){
     const s=(i+1)%4
     if(frustum)wire(lo[i],hi[i],0,0x75abdb,.036)
     wire(lo[i],hi[i],frustum?2:0,frustum?orange:blue,.042)
     bead(lo[i]);bead(hi[i],0,teal)
    }
    if(id===173){
     b.mesh(new T.SphereGeometry(3.5,46,32),0x75b5fb,0,0,0,parts[0],tint(.144))
     wire(lo[0],hi[2],1,orange,.068);bead(O,2,lilac,.145);wire(O,hi[2],2,red,.082)
     caption=cap('八个顶点','所有顶点都落在同一个球面上。','体对角线','连接两个相对的顶点。','半径','标出长方体的中心，再看它与顶点的距离。')
    }else if(id===168){
     wire(lo[0],lo[1],0,orange,.075);wire(lo[1],hi[2],0,orange,.073)
     label('A',lo[0]);label('B',lo[1]);label('C₁',hi[2])
     facets([lo[1],lo[2],hi[2],hi[1]],1,teal,.279)
     for(const i of [1,2])wire(lo[1],i===1?hi[1]:lo[2],2,teal,.065)
     caption=cap('两条线','确认橙色线段的公共端点。','侧面','看第二条直线位于哪个面内。','判定','第一条线与这个面内两条相交边是什么关系？')
    }else caption=cap('下底','按下底、上底、侧棱分类，避免重复。','上底','比较两底的边数。','侧棱','每个上底顶点连接几条侧棱？')
   }
  }else{
   const plane=(height,k=0,col=0x7eceff,z=2.071)=>{
     const ps=[[-3,height,z],[3,height,z],[3,height,-z],[-3,height,-z]]
     facets(ps,k,col,.469);glue(ps,k,0x568ec9,.024)
   }
   if(id===172){
    const p=(a,k,col)=>{
      const corners=[[-2.337,-2.14,0],[2.337,-2.14,0],[2.337,2.14,0],[-2.337,2.14,0]].map(([x,y])=>[x*cos(a),y,-x*sin(a)])
      facets(corners,0,col,.383);glue(corners,0,col,.027)
      b.vector(O,[3*sin(a),0,3*cos(a)],col,parts[1],.047)
    }
    p(0,1,blue);p(PI/4,1,orange);wire([0,-2.429,0],[0,2.429,0],0,teal)
    b.tube(Array.from({length:21},(_,i)=>[1.318*sin(i*PI/80),0,1.318*cos(i*PI/80)]),.044,lilac,parts[2])
    view=[-.483,.461,1]
    caption=cap('相交面','沿两个面的交线观察。','法向量','分别作垂直于两个面的向量。','夹角','比较法向量夹角与二面角的关系。')
   }else if(id===61){
    const P=new T.Vector3(1,2,3),N=[new T.Vector3(0,0,1),new T.Vector3(1,2,2),new T.Vector3(1,1,-1)][j]
    const tr=P.dot(N)-[1,2,0][j],length=tr/N.length(),x=.38
    plane(-.728);const pos=[x,length-.728,.28],foot=[x,-.728,.28]
    bead(pos);label('P',pos);wire(pos,foot,1,orange,.057);bead(foot,1,teal)
    b.vector([-1.724,-.728,.654],[-1.724,1.241,.654],lilac,parts[2],.043)
    label('法向量',[-1.724,1.517,.654],2,lilac)
    caption=cap('换视角','将题设平面转至水平，位置关系保持不变。','作垂线','比较 P 和它在平面上的投影。','法向量','沿单位法向量计算投影长度。')
   }else{
    plane(-.358)
    if(id===60){
     const a=[-2.518,j===0?1.592:-.358,.336],q=[2.52,a[1],.335]
     if(j===2){wire([0,-1.36,0],[0,2.52,0],0,orange,.059);wire([-2.4,-.358,0],[2.4,-.358,0],1);wire([0,-.358,1.824],[0,-.358,-1.824],2,teal)}
     else{wire(a,q,0,orange,.062);wire([-2.434,-.358,-.43],[2.529,-.358,-.43],1);bead(a,2,teal);bead(q,2,teal)}
    }else if(id===169){
     wire([0,-.358,-2.867],[0,-.358,2.671],0,orange,.067)
     for(const j of[-1,1])wire([-2.468,-.358,j],[2.468,-.358,j],1)
     wire([0,-.358,0],[0,2.529,0],2,teal,.055)
    }else if(id===170){
     plane(1.353,0,0x6cc9ba)
     wire([-2.56,1.387,0],[2.56,1.387,0],1,orange,.063);wire([-1.433,1.387,-1.818],[1.434,1.387,1.818],2,lilac,.059)
    }else{
     const p=[-1.32,-.358,0],q=[1.32,2.282,0]
     b.vector(p,q,orange,parts[0],.067);wire(p,[1.32,-.358,0],1,blue,.048);wire([1.32,-.358,0],q,1,teal,.037)
     b.vector(p,[-1.32,2.44,0],lilac,parts[2],.053)
    }
    caption=id===169?cap('面内线','橙色线在平面内。','平行线','两条蓝线都与橙色线垂直。','反例','绿色才是垂直于平面的方向。'):cap('看空间','先找出要研究的线和平面。','辅助线','观察图中新增的线段或投影。','对照','找出所有与判定条件有关的关系。')
   }
  }
  kit.push({g,parts,alter})
 }
 function sync(){
  for(const [i,{g,parts,alter}]of kit.entries()){
   if(!(g.visible=i===active))continue
   parts.forEach((x,n)=>x.visible=n<=stage);alter?.(stage)
  }
  c.refresh()
 }
 return {view,fit:.989,spots:caption.map(([s,t],i)=>[sections[i],s,t]),select(k){stage=k;sync();c.reframe()},update(p){const diff=active!==(p.line||0);active=p.line||0;sync();if(diff)c.reframe()}}
}

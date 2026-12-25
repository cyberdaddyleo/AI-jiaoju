import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {sphere,halfMoon,ll} from './sphere.js'
import {sun,analog} from './observatory.js'
const titles={
 0:'地月系 以地球和月球之间的引力关系为线索。|太阳系 示意轨道中，地球排第三。|银河系 太阳是银河系中的一颗恒星。',
 1:'10°N 热带的直射机会随纬度而异。|45°N 中纬度没有太阳直射与极昼极夜。|75°S 南极圈内，夏季可出现极昼。',
 2:'日照 太阳辐射到达地面，光伏板将光能转为电能。|太阳表面 比较光球上两块区域的相对亮度。|高纬夜空 观察磁极附近高层大气中的发光现象。',
 3:'东八区与零时区 向西八个时区，钟面时间减 8 小时。|东八区与西五区 向西十三个时区，日期怎样变？|向西过日界线 理想日界线上忽略航时，日期加一天。',
 4:'北极上空 视线从北极上空看向地心。|南极上空 观察视角改变，自转方向并没有改变。|北半球 面向北方的气流，向运动方向的右侧偏转。',
 58:'对齐 月球经过地球阴影时可能发生月食。|进入本影 观察月面与本影相交的轮廓。|移出本影 不同方向的影子边缘都呈圆弧。',
 59:'赤道 纬线圈中半径最大的一个。|60°N 半径是赤道半径乘以 cos 60°。|俯视 小圈长度约为赤道的一半。',
 60:'分界 20°W 和 160°E 两条经线共同分界。|定位 10°W 在 20°W 的东侧。|东半球 从 20°W 向东至 160°E 为东半球。',
 61:'已知 75°E 位于本初子午线以东。|补成圆 另一半经线与它正好相差 180°。|核对 75°E 与 105°W 连接两极。',
 63:'同方向 从地球看月球靠近太阳方向。|成直角 从地球能看到一半被照亮的月面。|相反方向 看见接近完整的亮面，示意忽略月食。',
 67:'太平洋 面向太平洋，比较海洋与陆地的范围。|大陆 面向亚欧大陆，看到的比例会改变。|全表面 要根据全球面积比例判断，不只看一个视角。',
 103:'起点 一个地点正对太阳。|恒星日 近似平行的恒星方向不变。|太阳日 地球还需再转过一小段角度才再次正对太阳。',
 105:'日出前 地点处于夜半球。|日出 地表随自转越过晨线。|日出后 地点由夜半球进入昼半球。',
 106:'地方正午 以当地正午 12 时为中心。|平分白昼 日出到正午为 7 小时。|日出 忽略均时差，12 时减去 7 小时。',
 107:'定位 当地在 10°N，直射点在 20°N。|正午 阳光从当地正北方向斜射。|杆影 影子指向阳光来向的反方向。',
 108:'一月初 地球位于近日点附近。|七月初 地球位于远日点附近。|同一段时间 日地连线扫过相等面积。',
 131:'日月同向 日、月引潮力造成的潮差效应叠加。|日月垂直 两种潮差效应部分抵消。|日月相对 日、地、月再次近似共线。'
}
export async function astronomy(c,k){
 const d=await desk(c,k===3?'orrery':'')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const skybox=[3,58,106,108].includes(k)?{}:await sphere(d)
 const {globe,mark,latCircle,meridian}=skybox
 const solar=(g,r,x=0,y=0,z=0)=>{
   const a=sun(c,d,r,g);a.position.set(x,y,z);return a
 }
 const glow={emissive:0xf47407,emissiveIntensity:.497}
 const curve=(g,r,from,to,col=orange,w=.043,z=0)=>{
   const p=u=>[r*cos(u),r*sin(u),z]
   tube(range(46,j=>p(from+(to-from)*j/45)),w,col,g,{},72)
   vector(p(to),p(to+.165*Math.sign(to-from)),col,g,w*1.368)
 }
 return showcase(d,titles[k],(g,i)=>{
  if(k===0){
    if(!i){
      const orbit=rig(0,0,0,1,0,g)
      orbit.rotation.x=.46
      hoop(2.751,.018,steel,0,0,0,false,orbit)
      globe(g,98,21,1.56)
      halfMoon(d,orbit,2.327,0,1.468,.401,-.639)
    }else if(i===1){
      const plane=rig(0,0,0,1,0,g)
      plane.rotation.x=.497
      solar(plane,.446)
      for(let j=0;j<8;j++){
        const r=.807+.329*j,a=[.472,2.18,.86,3.19,-1.019,4.056,2.52,5.87][j]
        const x=r*cos(a),z=r*sin(a)
        hoop(r,j===2?.022:.009,j===2?blue:alloy,0,0,0,false,plane)
        const ob=j===2?globe(plane,101,0,.161,x,0,z):ball([.061,.091,.113,.082,.224,.184,.171,.151][j],[tan,amber,blue,0xc55225,0xeb9656,brass,sky,blue][j],x,0,z,plane)
        if(j===5)hoop(.298,.024,amber,x,0,z,false,plane).rotation.z=.289
      }
    }else{
      const spiral=rig(0,0,0,1,.263,g);spiral.rotation.x=.621
      const pts=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),new T.MeshBasicMaterial({color:0xffffff}),6000)
      const a=new T.Object3D()
      for(let h=0;h<6000;h++){
        const t=(1+floor(h/4))/1500,r=2.949*t,u=(1-t)*5.06+PI*.5*(h%4)+.06*cos(91*h),angle=h*2.39842
        a.position.set(r*cos(u)+.128*cos(angle),.14*sin(angle*7),r*sin(u)+.162*sin(angle))
        a.scale.setScalar(.014+.021*cos(angle*9)**2);a.updateMatrix();pts.setMatrixAt(h,a.matrix)
        pts.setColorAt(h,new T.Color(h%3?0xb5e2f9:h%2?0x408ad5:0xffc883))
      }
      spiral.add(pts)
      oval(d,spiral,0,0,0,.626,.238,.488,amber,glow)
      const f=.561
      const dust=imageSurface(6.641,6.641,0,-.027,0,spiral,782)
      dust.paint(({ctx})=>{const q=ctx.createRadialGradient(0,0,0,0,0,3.30);for(let [a,b]of [[0,'#fcf3cc'],[.18,'#729fda'],[.4,'#35548f'],[.68,'#203467d8'],[1,'#4c6ab100']])q.addColorStop(a,b);ctx.fillStyle=q;ctx.fillRect(-3.32,-3.32,6.64,6.64)})
      dust.face.rotation.x=-PI/2;dust.face.material.depthWrite=false;dust.face.renderOrder=-2
      solar(spiral,.162,2.949*f*cos((1-f)*5.06+PI),.146,2.949*f*sin((1-f)*5.06+PI))
    }
    return {title:['地月系 · 距离与大小示意','太阳系 · 第三条轨道','银河系 · 太阳位置示意'][i]}
  }
  if(k===1){
    const v=[10,45,-75][i],a=globe(g,96,v*.536,1.785)
    for(let h of [-66.5,-23.5,23.5,66.5])latCircle(a,h,white,.011)
    latCircle(a,v,0xffb71f,.028);mark(a,96,v,orange)
    return {title:['10°N · 南北回归线之间','45°N · 北回归线与北极圈之间','75°S · 南极圈以南'][i]}
  }
  if(k===2){
    if(!i){
      const roof=rig(.779,-.451,.013,1,-.237,g)
      for(let s of [-1,1])for(let j of [-1,1])rod([1.58*s,-1.108,j*.519],[1.58*s,-j*.69,j*.519],.065,steel,roof)
      const panel=rig(0,0,0,1,0,roof);panel.rotation.x=-.632
      brick(4.542,2.122,.184,alloy,0,0,0,.092,panel)
      for(let j=0;j<7;j++)for(let t=0;t<4;t++)
       brick(.596,.481,.084,[blue,0x174692,0x2960ba][(t+j)%3],.627*(j-3),(t-1.5)*.502,.092,.058,panel)
      solar(g,.632,-1.931,1.56,0)
      for(let j=0;j<3;j++)vector([-1.325+.226*j,1.273+.232*j,.34],[-.447+.472*j,.298,.38],amber,g,.036)
    }else if(i===1){
      solar(g,1.684)
      for(let j=0;j<11;j++){
        const x=(j>5?-.868:.593)+.289*cos(j*1.912),y=(j>5?.381:-.789)+.143*sin(j*1.931)
        ball(.089+.036*cos(j),0x723718,x,y,sqrt(1.684**2-x*x-y*y)-.027,g)
      }
    }else{
      const a=globe(g,39,58,1.694,0,-.048,0,[.25,-1,-.41])
      const p=t=>ll(t,68+4*sin(t*degree*6),1.681)
      for(let j=0;j<142;j++){
        const s=p(j*360/142)
        rod(s,s.map(y=>y*(1.117+.034*cos(j*.694))),.031,j%3?0x1ad59d:0x42cadd,a,ghost(.69,{emissive:0x15cc9c,emissiveIntensity:.903}))
      }
    }
    return {title:['辐射 · 光伏板','太阳光球 · 黑子示意','极区上空 · 极光带'][i]}
  }
  if(k===3){
   for(let j=0;j<2;j++){
     const x=1.633*(2*j-1),hour=j?[2,21,10][i]:10
     const clock=analog(c,d,{parent:g,x,y:0,z:0,k:1.461,color:j?mint:blue})
     clock.turn(hour*60);clock.g.rotation.x=0
     flag(d,g,(j?['零时区','西五区','向西过线后'][i]:i===2?'过线前':'东八区'),x,1.646,0,2.336)
     flag(d,g,(j?['周二','周一','周三'][i]:'周二')+'  '+String(hour).padStart(2,'0')+':00',x,-1.576,0,2.548,j?warm:hi)
   }
   return {title:i===2?'向西越过理想日界线':'同一时刻 · 区时'}
  }
  if(k===4){
    if(i<2){
      const a=globe(g,62,i?-90:90,1.596,0,0,0,null,true)
      mark(a,0,i?-90:90)
      for(let s of [0,PI])curve(g,1.923,s+(i?2.722:.27),s+(i?.27:2.722))
    }else{
      const a=globe(g,112,41,1.83)
      vector([0,-.996,1.921],[0,1.249,1.921],white,g,.048)
      vector([0,.153,1.945],[1.193,.153,1.945],amber,g,.062)
    }
    return {title:['北极上空 · 逆时针','南极上空 · 顺时针','北半球 · 视线朝地面，图上为北'][i]}
  }
  if(k===58){
    if(!i){
     solar(g,.777,-2.588)
     ball(.527,blue,.251,0,0,g)
     for(let s of [-1,1]){
       rod([-2.588,s*.777,0],[3.56,s*.235,0],.018,amber,g)
     }
     poly([[.251,-.527],[.251,.527],[3.562,.235],[3.562,-.235]],.014,navy,0,0,-.048,g,ghost(.238))
     halfMoon(d,g,2.694,.165,0,.197,-1.57)
     flag(d,g,'本影',1.763,-.829,.031,1.483)
    }else{
      const s=i===1?1:-1
      const moon=halfMoon(d,g,0,0,0,1.643,0)
      moon.material.fragmentShader=moon.material.fragmentShader.replace('gl_FragColor=',`col=mix(col,vec3(.076,.027,.039)+.087*stone,1.-smoothstep(3.28,3.41,length(p.xy-vec2(${3.156*s},.315))));gl_FragColor=`)
    }
    return {title:['太阳、地球、月球 · 示意','月面 · 本影边缘','移出时的月面'][i]}
  }
  if([59,60,61].includes(k)){
    const lon=k===60?[-5,-10,70][i]:k===61?[75,18,-105][i]:128
    const a=globe(g,lon,k===59?[21,51,90][i]:k===61&&i===1?88:16,1.85,0,0,0,null,true)
    if(k===59){
      if(i!==1)latCircle(a,0,amber,.026)
      if(i!==0)latCircle(a,60,0x88ffb7,.029)
    }else if(k===60){
      meridian(a,-20,amber,.025);meridian(a,160,amber,.025)
      if(i){mark(a,-10,12,red);meridian(a,-10,white,.014)}
    }else{
      meridian(a,75,amber,.023)
      if(i)meridian(a,-105,0xff7955,.023)
    }
    return {title:({59:['赤道','60°N','北极上空 · 两条纬线圈'],60:['20°W','白线 · 10°W','东半球 · 中央经线为 70°E'],61:['75°E','从北极上空看经线圈','105°W']})[k][i]}
  }
  if(k===63||k===131){
    const tides=k===131
    const o=rig(tides?.597:0,0,0,1,0,g)
    solar(o,.535,-2.664)
    const a=globe(o,90,90,.543,0,0,0,ll(0,0,1))
    const f=PI+i*PI/2,r=tides?1.667:1.379,x=r*cos(f),y=r*sin(f)
    hoop(r,.013,alloy,0,0,0,true,o)
    halfMoon(d,o,x,y,0,.203,-PI*.5)
    for(let j of [-1,1])vector([-1.867,j*.46,0],[-1.273,j*.46,0],amber,o,.028)
    if(!tides){
       halfMoon(d,o,2.483,0,0,.737,[PI,PI*.5,0][i])
       flag(d,o,'地面所见',2.481,-1.099,0,1.776)
    }else{
       const swell=hoop(.85,.064,sky,0,0,.175,true,o,ghost(.606))
       swell.scale.set(i===1?.745:1.363,i===1?.871:.74,1)
       oval(d,o,0,0,0,i===1?.642:1.171,i===1?.715:.637,.347,sky,ghost(.376))
    }
    return {title:(tides?['朔 · 大潮示意','上弦 · 小潮示意','望 · 大潮示意']:['朔 · 新月','上弦月','望 · 满月'])[i]}
  }
  if(k===67){
    if(i<2)globe(g,i?63:-151,i?31:0,1.856)
    else{
     for(let j=0;j<2;j++)globe(g,17+180*j,0,1.439,(j*2-1)*1.591,.256)
     brick(4.26,.416,.174,0x287cbf,-.87,-1.623,0,.04,g)
     brick(1.74,.416,.174,0x74964b,2.13,-1.623,0,.04,g)
     fixed('海洋 约 71%',-.869,-1.623,.097,3.19,.362,'#fff',g)
     fixed('陆地 29%',2.133,-1.623,.097,1.561,.342,'#fff',g)
    }
    return {title:['太平洋半球','陆地集中的一侧','全球表面积构成 · 约数'][i]}
  }
  if(k===103){
    const offset=.645
    const cx=-2.383,r=4.323
    solar(g,.617,cx,-1.026)
    const p=t=>[cx+r*cos(t),-1.026+r*sin(t),0]
    tube(range(41,j=>p(-.12+.0251*j)),.021,alloy,g)
    const [x,y]=p(i?offset:0)
    globe(g,84,84,.588,x,y)
    broken([x,y,.192],[cx,-1.026,.192],amber,g)
    if(i)hoop(.59,.024,alloy,...p(0),true,g)
    const place=t=>[x-.712*cos(t),y-.712*sin(t),.432]
    ball(.088,red,...place(i===2?offset:0),g)
    vector([x-.526,y,.651],[cx,y,.651],steel,g,.026)
    if(i===2)vector(place(offset),[cx,-1.026,.432],orange,g,.032)
    flag(d,g,'指向远方恒星',-.747,y+.507,.713,2.554)
    return {title:['某地正午 · 轨道角度夸大','约 23 时 56 分 · 恒星日','平均约 24 小时 · 太阳日'][i]}
  }
  if(k===105){
    const hr=[4,6,8][i],sub=120+(12-hr)*15
    const a=globe(g,sub-90,7,1.744,-.33,0,0,ll(sub,0))
    mark(a,120,1,orange,.072)
    const edge=hoop(1.559,.011,white,0,0,0,true,a)
    edge.quaternion.setFromUnitVectors(d.vec(0,0,1),d.vec(...ll(sub,0,1)))
    for(let j=0;j<5;j++)vector([2.986,(j-2)*.472,0],[1.669,(j-2)*.472,0],amber,g,.037)
    return {title:['地方时 04:00 · 春分日示意','地方时 06:00 · 晨线','地方时 08:00 · 白昼'][i]}
  }
  if(k===106){
    const p=t=>[1.694*sin(t*PI/12),-1.694*cos(t*PI/12),0]
    for(let j=0;j<24;j++){
     const t=j*PI/12-PI/2,shade=j>=5&&j<19
     mesh(new T.RingGeometry(1.362,1.635,9,1,t+.012,PI/12-.024),shade?amber:navy,0,0,0,g,{side:T.DoubleSide})
     if(j%6===0||i>0&&(j===5||j===19)){
      const [x,y]=p(j)
      fixed(j+'',1.156*x,1.156*y,.124,.483,.39,j===5?warm:textInk,g)
     }
    }
    if(i===1){
     mesh(new T.RingGeometry(1.129,1.243,46,1,-PI/12,7*PI/12),orange,0,0,0,g,{side:T.DoubleSide})
    }
    const [x,y]=p(i<2?12:5)
    vector([0,0,0],[x*.814,y*.814,0],orange,g,.042)
    disk(.126,.109,navy,0,0,.024,g,true)
    return {title:['24 小时 · 正午在上方','白昼 14 小时','日出 05:00 · 日落 19:00'][i],legend:[['昼',amber],['夜',navy]]}
  }
  if(k===107){
    if(i===0){
      const a=globe(g,122,14,1.841,0,0,0,null,true)
      for(const v of [10,20]){
        latCircle(a,v,v===20?amber:white,.021);mark(a,122,v,v===20?red:blue)
      }
    }else{
      const floor=rig(0,-1.358,0,1,-.216,g)
      brick(5.757,.217,2.326,0xd9e4a6,0,-.071,0,.101,floor)
      rod([0,0,0],[0,2.392,0],.063,navy,floor);ball(.103,red,0,2.37,0,floor)
      for(let j=0;j<3;j++)vector([-1.158+.48*j,3.668,0],[-.735+.48*j,1.275,0],amber,floor,.034)
      if(i===2)vector([0,.069,0],[.437,.069,0],navy,floor,.044)
      for(let s of [-1,1])flag(d,floor,s===1?'南':'北',s*2.074,.456,.146,.962)
      floor.rotation.x=.286
    }
    return {title:['白线 10°N  ·  黄线 20°N','太阳高度约 80°','影子向南 · 水平地面'][i]}
  }
  // Exact equal-time sweep on an intentionally exaggerated ellipse.
  const a=2.975,b=1.887,e=sqrt(1-(b/a)**2),f=a*e
  const point=u=>[a*cos(u),b*sin(u),0]
  tube(range(87,j=>point(2*PI*j/86)),.023,steel,g,{},112)
  solar(g,.28,f,0,0)
  for(const j of (i===2?[0,1]:[i])){
    const t=PI*j,s=j?-1:1,x=a*s
    if(i!==2){
      ball(.188,blue,x,0,0,g)
      vector([x,.29*s,0],[x,(j?.969:1.756)*s,0],orange,g,.052)
    }else{
      const loop=[[f,0]]
      for(let l=-17;l<=17;l++){
        const M=t+l*.009
        let E=M
        for(let h=0;h<7;h++)E-=(E-e*sin(E)-M)/(1-e*cos(E))
        loop.push(point(E).slice(0,2))
      }
      poly(loop,.071,j?blue:orange,0,0,0,g,{},0)
      ball(.11,blue,x,0,.047,g)
    }
  }
  return {title:['近日点 · 速度较快','远日点 · 速度较慢','等时扫过的面积 · 偏心率已夸大'][i]}
 })
}

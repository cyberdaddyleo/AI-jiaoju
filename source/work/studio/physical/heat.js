import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
export function heater(d,x,y,z,s=1,g=d.root){
 const base=d.rig(x,y,z,s,0,g)
 d.piece('stir',0,0,0,1,0,base)
 const display=d.fixed('0 W',0,-.407,1.548,1.017,.239,'#a2fff5',base,'#132e44')
 const rings=[.773,1.017].map(r=>d.hoop(r,.045,orange,0,.03,.013,false,base,{emissive:0xff4819,emissiveIntensity:.872}))
 const set=s=>{display.set(s||'0 W');rings.forEach(o=>o.visible=!!s)}
 set(null)
 return {base,set}
}
export function probe(d,x,y,z,h=3,group=d.root){
 const g=d.rig(x,y,z,1,0,group)
 d.rod([0,.034,0],[0,h,0],.047,steel,g)
 d.disk(.071,.309,alloy,0,.164,0,g)
 d.brick(.917,.567,.317,navy,0,h+.116,0,.068,g)
 const label=d.fixed('20 °C',0,h+.109,.177,.816,.428,'#c2fff2',g,'#127576')
 return {g,set:t=>label.set(t)}
}
export async function heat(c,k){
 const d=await desk(c,'hardware metrology wetlab thermal')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===44){
   piece('footplate',0,0,0,[1.436,.914,1.434])
   piece('retort',-2.05,.19,0,[1.065,1.359,1])
   piece('boss',-2.05,4.165,0)
   rod([-2.05,4.135,-.04],[-.419,4.135,-.04],.059,steel)
   vial(-.596,.061,0,1.206,2.446,.796)
   const Hg=rig(-.595,.561,0)
   disk(.198,3.899,0xe1eef9,0,2.155,0,Hg,false,ghost(.53))
   ball(.204,red,0,.191,0,Hg);disk(.047,2.402,red,0,1.274,.099,Hg)
   for(let n=0;n<35;n++)rod([.054,.608+n*.081,.156],[.286-(n%5?.09:0),.608+n*.081,.156],.013,navy,Hg)
   const eye=rig(2.015,3.061,.077)
   const sclera=ball(.498,0xb1c3db,0,0,0,eye);sclera.scale.y=.373
   ball(.228,blue,-.376,0,.029,eye);ball(.136,black,-.514,0,.086,eye)
   const ray=broken([-1,0,.015],[1,0,.015],orange)
   const tag=plaque('读数位置',[1.464,4.937,0],hi)
   return steps('浸没 液泡浸没，避免接触容器底和壁。|俯视 视线倾斜时，读数会有视差。|平视 示数稳定后，视线与液柱上端保持水平。',n=>{
      const y=n===1?4.111:3.033
      eye.position.y=y;eye.visible=ray.visible=n>0
      ray.position.set(.401,(y+3.033)/2,.136);ray.rotation.z=atan2(y-3.033,2.092);ray.scale.x=hypot(y-3.033,2.095)/2
      tag.set(['感温泡在水中','俯视','视线水平'][n])
   },{view:[.069,.12,1],extent:[[0,5.371,0]]})
 }
 if(k===46||k===47||k===50||k===52){
   const evaporation=k===46,pressure=k===47,dye=k===50,cal=k===52
   const units=[]
   piece('footplate',0,-.042,0,[1.773,1,1.361])
   const items=[-1,1].map((v,i)=>{
    const x=1.708*v,r=evaporation?(i===0?1.416:.803):1.046
    const base=pressure||cal?.728:.02,h=evaporation?(i===0?1.071:2.56):2.258
    const q=evaporation?1.234/r**2/h:.739
    const plate=pressure||cal?heater(d,x,.695,0,.969):null
    const cup=vial(x,base,0,r,h,q,sky,root)
    const meter=cal||pressure?probe(d,x+.14,.962,.059,2.538):null
    if(meter)meter.set(pressure?i?'山脚':'山顶':i?'乙':'甲')
    const pts=Array.from({length:44},(_,j)=>{
     const a=j*2.39,u=sqrt((j+.35)/44)*r*.87
     const t=j*23.152%1
     const bead=ball(dye?.061:.046,dye?0xda3e7c:sky,x+cos(a)*u,base+h*q+.074+1.61*t,sin(a)*u,root,dye?{}:ghost(.77))
     return {a,u,bead,t}
    })
    const label=plaque('',[x,pressure||cal?4.297:3.263,0],i===0?hi:warm)
    return n=>{
     if(cal){
       label.set(n?i?'乙升温 10 ℃':'甲升温 5 ℃':i?'乙 · 同质量':'甲 · 同质量')
       meter.set(n?i?'30 °C':'25 °C':'20 °C');plate.set(n?'同功率':'')
     }else if(pressure){
       label.set(n===0?i?'山脚':'山顶':i?'气压较高':'气压较低')
       meter.set(n===0?'加热前':n===1?i?'未沸腾':'已沸腾':'沸腾');plate.set(n?'加热':'')
     }else label.set(evaporation?i?'窄杯':'宽盘':i?'温水':'冷水')
     for(const [j,{a,u,bead,t}]of pts.entries()){
       if(cal)bead.visible=false
       else if(dye){
        const spread=[.123,.44,.594][n]*(i?1.659:1)
        bead.position.set(x+u*cos(a)*spread,base+.145+(h*q-.279)*(.5+spread*(t-.5)),u*sin(a)*spread)
       }else if(pressure){
        bead.visible=i===0?n>0:n===2
        bead.position.y=base+.124+t*(h*q-.06)
        bead.material.color.set(0xe3f2ff);bead.scale.setScalar(.039+.053*t)
       }else bead.visible=j<[0,8,13][n]*(i?1:3)
     }
    }
   })
   const nav=evaporation?'等体积 水量、温度、湿度和通风条件相同。|液面 观察液体与空气接触的面积。|蒸发 比较相同时间内离开液面的分子示意。':pressure?'两地 山顶处的大气压比山脚低。|同一温度 观察哪杯水先达到沸腾状态。|比较 气压不同，水沸腾所需的温度也不同。':dye?'同时加入 用等量色素，保持水静置。|同一时刻 在不发生对流的条件下观察扩散。|再观察 比较色素分布范围和温度的关系。':'等质量 两杯液体以相同初温为例。|同样加热 功率和加热时间相同，忽略热损失。|比温升 对比吸收相同热量时的升温幅度。'
   return steps(nav,n=>items.forEach(fn=>fn(n)),{view:[.152,.309,1],extent:[[0,cal||pressure?4.745:3.648,0]]})
 }
 if(k===48||k===49){
   const grass=k===49
   piece('footplate',0,-.028,0,[1.457,.977,1.349])
   const bits=[]
   if(grass){
    disk(1.614,.246,tan,0,.119,0)
    for(let j=0;j<14;j++){
      const a=(j-6.5)*.167,r=1.324*sin(a),h=2.305+.776*cos(a)*cos(j*3.771)
      const base=rig(r*.771,.264,(j%3-1)*.511,1,0)
      base.rotation.z=-a*.451
      poly([[-.089,0],[-.133,h*.6],[0,h],[.131,h*.51],[.066,0]],.089,j%2?0x5aaa41:0x247e45,0,0,0,base)
      for(let t=0;t<5;t++){
       const y=h*(.582+t*.072),z=.103,g=rig(.053,y,z,.738,0,base)
       for(let i=0;i<3;i++){
        const a=i*PI/3
        rod([-.134*cos(a),-.134*sin(a),0],[.134*cos(a),.134*sin(a),0],.031,0xc4e2fa,g)
       }
       bits.push(g)
      }
    }
   }else{
    vial(0,.011,0,1.294,3.416,.817,sky)
    for(let j=0;j<5;j++){
      const node=brick(.698,.676,.738,0xb1ddff,.651*cos(j*1.244),2.679+(j%2)*.107,.644*sin(j*1.244),.091)
      node.rotation.set(.322,j,.16)
    }
    disk(1.337,.164,blue,0,3.516,0)
    for(let i=0;i<71;i++){
     const a=i*2.391,r=1.314
     const drop=ball(.043+.049*(i%5)/4,0x269de3,r*cos(a),.152+((i*1.973+.413*sin(i*i))%3.25),r*sin(a))
     drop.scale.y*=1.164;bits.push(drop)
    }
   }
   const flag=plaque('水蒸气',[0,4.281,0],hi)
   const vapor=Array.from({length:19},(_,j)=>ball(.046,sky,(j%2?-1:1)*(1.863+(j%7)*.136),.526+2.647*(j*.337%1),.076))
   return steps(grass?'水蒸气 空气中有看不见的水蒸气，小点为示意。|降温 草叶表面温度很低。|结霜 注意水从气态直接变成了什么状态。':'密封杯 水蒸气在杯子的外面。|冷却 靠近冰杯的空气温度下降。|杯外小滴 观察杯壁外的液滴从哪里来。',i=>{
     bits.forEach((o,j)=>o.visible=j<[0,21,100][i]);vapor.forEach((o,j)=>o.visible=j<[19,13,3][i])
     flag.set((grass?['空气中的水蒸气','低温草叶','冰晶']:['密封的杯子','杯外降温','液态小水滴'])[i])
   },{extent:[[0,4.656,0]],view:[.17,.283,1]})
 }
 if(k===51||k===54){
   const thermal=k===54
   piece('footplate',0,0,0,[1.372,1,1.391])
   const container=rig(thermal?-1.398:1.29,.026,0)
   piece('thermos',0,0,0,1,thermal?-.387:0,container)
   piece('thermosCap',0,2.616,0,1,0,container)
   if(thermal){
     const left=brick(.134,2.819,1.394,alloy,.468,1.598,0)
     const right=brick(.134,2.819,1.394,steel,2.023,1.598,0)
     const particles=Array.from({length:53},(_,j)=>ball(.051,sky,.667+.153*(j%8),.421+2.408*((j*.611)%1),.531*sin(j)))
     const radiation=tube(Array.from({length:121},(_,i)=>[.56+.012*i,1.49+.273*sin(i*.237),.823]),.024,orange,root,{},121)
     const label=plaque('夹层空气',[1.283,3.647,0],hi)
     return steps('夹层 观察气体分子所在的空间。|抽气 近似真空令气体传导和对流都明显减弱。|辐射 观察不依赖介质的传热途径。',i=>{
       label.set(['夹层气体','近似真空','热辐射'][i]);radiation.visible=i===2
       particles.forEach((p,j)=>p.visible=i===0||j===0)
     },{view:[.313,.248,1],extent:[[0,4.02,0]]})
   }
   const palms=[-1,1].map(j=>{
    const g=rig(-.933,1.006+.312*j,0)
    brick(1.41,.283,1.266,0xdf9d65,0,0,0,.127,g)
    for(let f=0;f<4;f++)brick(.807+.107*sin(f),.218,.236,0xe9a975,j*.944,0,f*.288-.405,.089,g)
    brick(.777,.233,.269,0xe8a16a,j*.274,.028,.676,.096,g).rotation.y=-.43*j
    brick(.803,.582,1.349,j>0?blue:mint,j*-.987,0,0,.149,g)
    return g
   })
   const arrows=[vector([-2.291,2.664,0],[-.042,2.664,0],orange,root,.043),vector([-.043,.381,0],[-2.29,.381,0],orange,root,.043)]
   const name=plaque('手掌相互摩擦',[-1.285,3.222,0],warm)
   return steps('摩擦 比较手掌发生相对运动的过程。|接触暖杯 手接触温度较高的物体。|区分 一个涉及摩擦做功，一个涉及温度差。',i=>{
     const warmth=i===1
     arrows.forEach(o=>o.visible=!warmth);palms[1].visible=!warmth
     palms[0].position.x=warmth?-.843:-.933
     palms[0].rotation.z=warmth?PI:0;name.set(warmth?'热传递':'摩擦做功')
   },{view:[.423,.49,1]})
 }
 if(k===53){
   piece('diesel',-1.755,1.264,0,1.171)
   const y=1.739,x=1.68
   piece('gasBed',x,.415,0,.864)
   disk(.969,2.81,sky,x,y,0,root,false,ghost(.231))
   const piston=piece('gasSeal',x,2.34,0,.833)
   const gas=disk(.931,1.829,orange,x,1.416,0,root,false,ghost(.602))
   const active=plaque('1 个循环',[0,4.125,0],warm)
   const info=fixed('',-1.443,3.091,0,3.075,.318,hi)
   return steps('曲轴一圈 活塞往复一次，经历两个冲程。|曲轴两圈 四个冲程组成一个工作循环。|连续四圈 每个完整循环中有一个做功冲程。',i=>{
     active.set(['曲轴一圈','曲轴两圈','曲轴四圈'][i]);info.set(['吸气 · 压缩','做功 · 排气','再完成一个循环'][i])
   },{view:[.21,.294,1],extent:[[0,4.586,0]],ms:1.12,tween(i,f,t){
    const u=(1-cos(t*PI*2*(i===2?2:1)))/2
    piston.position.y=.982+u*1.593;gas.position.y=(piston.position.y+.5)/2;gas.scale.y=piston.position.y-.5
    gas.material.color.set(i===0?sky:orange)
   }})
 }
 if(k===55){
   heater(d,-1.634,.772,0,1.057).set('120 kJ')
   vial(-1.627,.834,0,1.133,2.518,.726,sky,root,25)
   const sensor=probe(d,-1.55,.962,0,2.952)
   const total=brick(.717,3.515,.594,orange,.713,1.833,0)
   const gain=brick(.707,2.461,.584,blue,2.27,1.303,0)
   const tops=[plaque('120 kJ',[.735,4.059,0],warm),plaque('吸收热量',[2.292,3.213,0],hi)]
   return steps('放热 计算效率时，燃料总放热量作分母。|吸热 用水的质量、比热容和温升计算热量。|效率 注意千焦与焦耳的换算。',i=>{
    gain.visible=i>0;tops[1].visible=i>0;sensor.set(i?'升 10°C':'2 kg');tops[1].set(i===2?'84 kJ':'水吸收')
   },{view:[.186,.216,1],extent:[[0,4.991,0],[2.836,0,.841]]})
 }
 return thermal(d,k)
}

function thermal(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===139||k===140||k===141||k===142){
   if(k===139){
     const n=9
     brick(5.211,.791,3.819,sky,-.086,-.425,0,.178,root,ghost(.631))
     const oil=[]
     for(let j=0;j<n;j++)for(let i=0;i<6;i++){
      const x=(j-4)*.529,y=.263,z=(i-2.5)*.544,o=ball(.261,amber,x,y,z)
      oil.push(o)
     }
     const line=vector([2.786,.009,1.113],[2.786,.546,1.113],blue)
     const note=plaque('单层分子',[0,1.473,-.755],warm)
     return steps('平铺 把纯油酸看作均匀的单层。|面积 看分子覆盖的整块面积。|厚度 把分子的直径近似看作薄膜厚度。',n=>{
      line.visible=n>0;note.set(['单层分子','覆盖面积 0.03 m²','膜厚约为 V / S'][n])
      oil.forEach((v,j)=>v.material.color.set(n===2&&j%6===5?orange:amber))
     },{view:[.543,.697,1],extent:[[0,2.013,-.635]]})
   }
   if(k===140){
     disk(2.416,.214,navy,0,0,0,root,true)
     disk(2.319,.154,alloy,0,0,.089,root,true)
     disk(2.195,.12,0x9cd3ea,0,0,.174,root,true)
     const dot=ball(.185,blue,0,0,.321)
     const pts=Array.from({length:79},(_,i)=>[-1.592+.039*i+.167*sin(i*2.193),.574*sin(i*1.218)+.607*sin(i*.173)+.313*cos(i*.394),.285])
     const track=wire(pts,.015,navy)
     const molecules=[]
     for(let i=0;i<136;i++){
      const a=i*2.397,r=sqrt(i/136)*2.127
      molecules.push(ball(.032,mint,r*cos(a),r*sin(a),.278))
     }
     const note=plaque('悬浮颗粒',[0,2.781,.107],hi)
     return steps('显微视野 蓝点表示能观察到的悬浮颗粒。|追踪 线条连接颗粒先后出现的位置。|微观解释 小点为分子示意，显微镜下没有直接看到它们。',i=>{
       track.visible=i>0;note.set(['悬浮颗粒','位置记录','分子碰撞示意'][i]);molecules.forEach(m=>m.visible=i===2)
     },{view:[.169,.196,1],extent:[[0,3.284,0]],tween(i,f,u){dot.position.fromArray(pts[round(8+(i*u+f*(1-u))*35)])}})
   }
   if(k===141){
     piece('deck')
     const left=ball(.832,blue,-1.517,1.218,0),right=ball(.832,orange,1.517,1.218,0)
     const x0=vector([-1.643,1.27,.093],[-3.032,1.27,.093],red,root,.064)
     const x1=vector([1.643,1.27,.093],[3.032,1.27,.093],red,root,.064)
     const label=plaque('平衡间距',[0,2.781,0],hi)
     for(let i of [-1,1])broken([1.511*i,.049,-.721],[1.511*i,2.184,-.721],steel)
     return steps('平衡点 分子间合力为零，势能最低。|靠近 看分子间合力如何阻碍继续靠近。|再靠近 缓慢压近时，外力对系统做正功。',i=>{
       const p=1.514-i*.308;left.position.x=-p;right.position.x=p
       x0.set([-p,1.218,.868],[-p-i*.946,1.218,.868]);x1.set([p,1.218,.868],[p+i*.946,1.218,.866])
       label.set(['平衡间距','合力表现为斥力','势能升高'][i])
     },{extent:[[-3.416,3.454,0],[3.368,0,0]]})
   }
   const regions=[]
   for(let n=0;n<6;n++){
     const g=rig((n%3-1)*2.069,1.055-floor(n/3)*2.056,0,.78,n*.483)
     g.rotation.x=n*.616
     for(let i=0;i<27;i++){
      const x=(i%3-1)*.642,y=(floor(i/3)%3-1)*.642,z=(floor(i/9)-1)*.642
      ball(.148,n%2?mint:blue,x,y,z,g)
      if(i%3!==2)rod([x,y,z],[x+.642,y,z],.038,navy,g)
      if(floor(i/3)%3!==2)rod([x,y,z],[x,y+.642,z],.038,steel,g)
      if(i<18)rod([x,y,z],[x,y,z+.642],.032,steel,g)
     }
     regions.push(g)
   }
   const note=plaque('多个晶粒',[0,2.861,.188],hi)
   return steps('看晶粒 每个晶粒内部具有规则排列。|看取向 不同晶粒的晶格方向可以不同。|宏观 许多随机取向的晶粒整体可近似各向同性。',i=>{
    note.set(['多个晶粒','不同取向','宏观综合效果'][i]);regions.forEach((o,j)=>o.rotation.z=i?.611*j:0)
   },{view:[.201,.307,1],extent:[[0,3.36,0]]})
 }
 if(k===144){
   const air=vial(0,0,0,1.674,3.446,0)
   disk(1.721,.131,navy,0,3.48,0);disk(1.737,.161,steel,0,-.012,0)
   const specks=Array.from({length:60},(_,i)=>ball(.076,i<36?blue:orange,1.219*cos(i*2.398),.298+(i*.513%2.973),1.214*sin(i*2.398)))
   const marks=Array.from({length:10},(_,i)=>brick(.594,.269,.311,i<6?blue:orange,2.524,.254+i*.312,0))
   const txt=plaque('实际 1.2 kPa',[0,4.118,0],hi)
   return steps('实际压强 蓝色表示空气中已有的水蒸气。|同温饱和 加上橙色部分，得到饱和时的示意。|相对湿度 用实际水汽压与同温饱和水汽压相比。',n=>{
     for(let i=36;i<60;i++)specks[i].visible=n>0
     for(let i=6;i<10;i++)marks[i].visible=n>0
     txt.set(['实际 1.2 kPa','饱和 2.0 kPa','1.2 / 2.0'][n])
   },{view:[.225,.274,1],extent:[[0,4.515,0],[2.947,0,0]]})
 }
 if(k===148){
   piece('footplate',0,0,0,[1.677,1,1])
   const cab=brick(2.154,3.677,1.457,alloy,-1.602,1.838,0,.152)
   for(let s of [-1,1]){
    const y=1.834+s*.893
    brick(2.078,1.728,.23,white,-1.6,y,.804,.081)
    brick(.111,.608,.113,navy,-.843,y-s*.432,.97,.031)
   }
   fixed('4 °C',-1.597,2.994,.958,.944,.351,'white',root,'#13789e')
   piece('heatSink',1.718,1.032,0,1.05)
   for(let m of [0,1,2])tube(Array.from({length:49},(_,i)=>[1.423+.17*m+.115*sin(i*.366),2+i*.029,0]),.031,orange)
   const q=vector([-.332,2.025,0],[1.082,2.025,0],orange,root,.051)
   const p=vector([.324,.247,0],[.324,1.652,0],blue,root,.05)
   const label=plaque('室内',[1.497,3.894,.195],warm)
   return steps('冷藏室 需要把热量从较冷的一侧移出。|输入功 蓝色箭头表示外界供给的电能。|向外放热 比较有无外界做功时热传递的方向。',i=>{
    p.visible=i>0;q.visible=i>1;label.set(['温度较高','外界供电','向室内放热'][i])
   },{view:[.334,.236,1],extent:[[0,4.416,0]]})
 }
 if([145,146,147,149].includes(k)){
   const iso=k===145,work=k===147,open=iso||work
   const g=rig(-1.142,0,0)
   piece('gasBed',0,0,0,1,0,g)
   piece('gasCover',0,3.197,0,1,0,g)
   disk(1.207,3.247,sky,0,1.652,0,g,false,ghost(.124))
   const piston=piece('gasSeal',0,2.61,0,1,0,g)
   const handle=piece('press',0,4.116,0,1,0,g)
   const spindle=rod([0,2.61,0],[0,4.331,0],.144,steel,g)
   const gas=Array.from({length:41},(_,i)=>{
     const col=blue,rad=sqrt((i+.5)/41)*1.023
     return ball(.077,col,rad*cos(i*2.444),1,rad*sin(i*2.444),g)
   })
   const tmp=fixed('',0,-.236,1.439,1.161,.253,'#a4fffb',g,'#173043')
   const labels=[0,1,2].map((u,i)=>plaque('',[1.868,3.326-i*1.246,0],[hi,warm,wet][i]))
   const impact=k===149?[.67,1.713,2.629].map(y=>vector([1.025,y,0],[1.562,y,0],orange,g,.042)):[]
   const stage=iso?'初态 一定质量的气体，体积为 60 毫升。|压缩 保持温度不变，比较压强变化。|末态 体积减小到 40 毫升，检查压强和体积的乘积。':work?'初态 柱塞下气体保持恒定压强。|膨胀 观察气体膨胀对外做功。|能量账 吸收的热量减去对外做的功，才是内能增量。':'升温前 封闭容器的体积和气体质量保持不变。|加热 用热力学温标比较不同温度。|升温后 观察分子的运动和气体压强。'
   return steps(stage,i=>{
    const v=iso?60-i*10:work?4+i:6
    const ha=iso?.04*v+.088:work?.407*v:3.032
    const t=iso?300:i*50+300
    const py=3.716+.429*ha
    handle.position.y=py;handle.visible=spindle.visible=piston.visible=open
    segment(spindle,[0,ha,0],[0,py,0]);piston.position.y=ha
    const hue=new T.Color(blue).lerp(new T.Color(red),open?0:i*.5)
    for(let j=0;j<gas.length;j++){
      const o=gas[j]
      o.material.color.copy(hue);o.position.y=.171+(j*.622+i*.161)%1*(ha-.267)
    }
    for(const a of impact)a.set([.817,a.children[0].position.y,.237],[1.41+.377*i,a.children[0].position.y,.237])
    tmp.set(work?'恒压':t+' K')
    const copy=iso?[v+' mL',dig(6000/v)+' kPa','温度不变']:work?['100 kPa','ΔV = '+i+' L','吸热 '+i*250+' J']:[(t-273)+' ℃',t+' K','体积不变']
    labels.forEach((o,i)=>o.set(copy[i]))
   },{view:[.265,.281,1],extent:[[0,open?5.136:3.988,0],[3.778,-.643,0]]})
 }
}

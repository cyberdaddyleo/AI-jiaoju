import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {linePlot} from './motion.js'
export function luminous(d,x,y,z,k=1,base=d.root){
 const {T,piece,mesh,ghost,rig,rod,coil,ball,hoop}=d
 const root=rig(x,y,z,k,0,base);piece('lampCap',0,.122,0,1,0,root)
 const curve=new T.SplineCurve([[.271,.554],[.27,.722],[.301,.793],[.452,.937],[.546,1.134],[.537,1.414],[.41,1.639],[.233,1.764],[.015,1.826],[0,1.826]].map(pt=>new T.Vector2(...pt)))
 const shade=mesh(new T.LatheGeometry(curve.getPoints(43),48),sky,0,.12,0,root,ghost(.376,{side:T.DoubleSide}))
 const light=ball(.501,amber,0,1.369,0,root,ghost(.461,{emissive:0xffac19,emissiveIntensity:.83}))
 const filament=coil([-.232,1.326,0],[.232,1.326,0],.063,orange,9,.021,root)
 for(const v of [-1,1])rod([.132*v,.666,0],[.233*v,1.335,0],.026,navy,root)
 const rays=Array.from({length:9},(_,j)=>{const a=j*PI/8;return rod([.729*cos(a),1.36+.729*sin(a),0],[.888*cos(a),1.36+.888*sin(a),0],.026,orange,root)})
 const set=n=>{
    filament.material.color.set(n?0xff9b0c:steel)
    filament.material.emissive.set(n?0xff8006:0);filament.material.emissiveIntensity=n*1.18
    rays.forEach(o=>o.visible=n>.613);light.visible=n>0;light.material.opacity=n*.517
    shade.material.color.set(n?amber:sky)
 }
 set(0)
 return {g:root,set}
}
function lighting(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const units=k===65,load=k===67
 piece('circuitBoard')
 if(units||load){
   const panel=[]
   if(units)for(let i=0;i<10;i++)panel.push(luminous(d,(i%5-2)*1.133,.124-floor(i/5)*1.838,0,.759))
   else for(let i of [-1,1]){
     const X=1.619*i
     brick(2.629,2.314,.331,navy,X,.335,-.131,.113)
     brick(2.48,2.128,.16,steel,X,.335,.088,.103)
     const loop=Array.from({length:186},(_,j)=>{const a=j*8*PI/185,r=.049+.739*j/185;return [X+r*cos(a),.338+r*sin(a),.253]})
     const obj=tube(loop,.043,orange,root,{},188)
     panel.push({set:t=>{obj.material.color.set(t?orange:black);obj.material.emissive.set(t?0xff5710:0);obj.material.emissiveIntensity=i===1?.679:.259}})
     fixed(i>0?'2200 W':'1100 W',X,-1.452,.029,1.753,.487,textInk)
   }
   const caption=plaque(units?'20 W / 盏':'220 V',[0,2.873,0],hi)
   return steps(units?'单盏灯 每盏灯标注的功率是 20 瓦。|十盏灯 合计功率用千瓦表示。|使用时长 每天 5 小时，累计 30 天。':'一台设备 同一电压下，比较两台用电器的功率。|同时工作 同时工作时把两个功率相加。|求电流 纯电阻负载的总电流等于总功率除以电压。',i=>{
    panel.forEach((p,j)=>p.set(i>0||j===0?1:0));caption.set((units?['20 W / 盏','10 盏 × 20 W','5 h × 30 天']:['220 V','两台纯电阻负载','I = P / U'])[i])
   },{view:[.117,.186,1],extent:[[0,3.355,0]]})
 }
 const parallel=k===58,brokenLamp=k===60,multi=parallel||brokenLamp
 const lab=plaque('',[0,2.764,0],hi)
 const left=-2.799,y0=-1.521,right=-left,y=brokenLamp?-.181:k===59?-.778:-.556
 const source=piece('supply',0,y0,0)
 const voltage=fixed('电源',0,y0,.376,.852,.263,'#e5fcff')
 for(const j of [-1,1]){
   const x=j*right,clr=j<0?navy:red
   rod([j*.87,y0,0],[x,y0,0],.048,clr)
   const h=parallel?.717:y
   rod([x,y0,0],[x,h,0],.048,clr)
   piece('socket',x,y0,0)
   piece('socket',x,h,0)
 }
 function pair(x,y,col,w){
   for(const s of [-1,1])rod([x+s*.604*w,y,0],[x+s*col,y,0],.047,s<0?navy:red)
 }
 const bulbs=[]
 if(parallel){
   for(const v of [.717,-.718]){
    pair(0,v,2.799,.601)
    const g=luminous(d,0,v,0,.583)
    bulbs.push(g)
   }
   fixed('甲',-.745,1.095,.115,.421,.322)
   fixed('乙',-.745,-.356,.115,.421,.322)
 }else if(multi){
   const xx=[-1.377,1.382]
   for(const x of xx)bulbs.push(luminous(d,x,-.181,0,.697))
   for(const i of [-1,1])rod([i*1.821,-.181,0],[i*right,-.181,0],.048,i<0?navy:red)
   rod([-1,-.181,0],[.986,-.181,0],.053,navy)
   fixed('甲',-1.396,-.741,.106,.573,.347);fixed('乙',1.396,-.741,.137,.569,.347)
 }else{
   const size=k===59?.729:.949;pair(0,y,2.815,size);bulbs.push(luminous(d,0,y,0,size))
 }
 const traces=[]
 let meter=null
 if(k===59||brokenLamp){
   const v=brokenLamp?-1.42:0,H=1.471,w=brokenLamp?1.13:1.845
   meter=rig(v,H,0,.852)
   piece('galvanometer',0,0,0,1,0,meter)
   fixed('V',0,-.143,.153,.307,.188,textInk,meter)
   fixed(brokenLamp?'U':'V',0,-.298,.153,.592,.168,'#93fede',meter)
   rod([0,.05,.183],[.27,.44,.183],.023,red,meter)
   for(const s of [-1,1]){
    const lead=wire([[v+s*w,brokenLamp?-.179:y,0],[v+s*w,H,.014],[v+.546*s,H,.014]],.052,s===1?red:navy)
    traces.push(lead)
    piece('socket',v+s*w,brokenLamp?-.179:y,0)
   }
 }else if(k===57){
   for(let x of [-1.89,1.829]){
     const a=vector([x+.486,y+.244,.213],[x-.486,y+.244,.213],red,root,.037)
     const b=vector([x-.486,y-.239,.207],[x+.486,y-.239,.207],blue,root,.037)
     traces.push(a,b)
   }
 }
 const crack=brokenLamp?brick(.126,.199,.082,red,-1.38,.781,.396):null
 let measure
 if(k===63||k===64){
   measure=[-1,1].map(i=>{const x=i*1.859
     brick(1.471,.719,.307,navy,x,.938,-.056)
     return fixed('',x,.949,.119,1.316,.512,'#98fddd')})
 }
 const flow=({57:'电源 注意电源的正、负极。|常规电流 红箭头给出外电路中电流方向。|自由电子 金属导线中，自由电子带负电。',58:'两条支路 两个灯泡是否跨接在相同的两个接点之间？|取下甲 观察第二条支路能否继续工作。|装回甲 对照两盏灯之间的连接关系。',59:'测量对象 先确定灯泡的两端。|电压表 表笔分别接在待测元件两边。|看支路 电压表和灯泡连接在同一对节点。',60:'故障 两盏灯都不亮，先观察电流路径。|跨接甲 电压表读数等于电源电压。|找断点 哪里承受了全部电源电压？',63:'第一次 在 1 V 时记录对应电流。|第二次 在 3 V 时重新读出电流。|比灯丝 电压和温度改变时，两次 U/I 是否相同？',64:'额定值 区分铭牌与实际工作状态。|实测 用实际电压和对应电流。|算功率 两个相乘的量必须属于同一状态。'})[k]
 return steps(flow,n=>{
   if(multi){
     bulbs[0].g.visible=!(parallel&&n===1)
     bulbs[0].set(parallel?1:0);bulbs[1].set(parallel?1:0)
   }else bulbs[0].set(k===63?n?.992:.198:k===64?n?.652:1:1)
   if(crack)crack.visible=n===2
   if(meter)meter.visible=n>0
   traces.forEach((v,i)=>v.visible=k===57?n>(i%2):n>0)
   if(measure){const a=k===63?n===0?[1,.2]:[3,.3]:n?[2,.26]:[2.5,.3]
    measure[0].set(a[0]+' V');measure[1].set(a[1]+' A');voltage.set(a[0]+' V')}
   lab.set(({57:['闭合电路','电流方向','电子移动方向'],58:['两个支路','取下甲灯','装回甲灯'],59:['待测灯泡','跨接两端','并联支路'],60:['无电流','甲两端电压 U','断路点'],63:['低电压','改变电压','对照 U / I'],64:['额定状态','实际状态','P = UI']})[k][n])
 },{view:[.131,.172,1],extent:[[0,3.277,0]]})
}
export async function current(c,k){
 const d=await desk(c,'hardware electric atomworks kinetics')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if([57,58,59,60,63,64,65,67].includes(k))return lighting(d,k)
 if(k===56||k===102){
   const mid=k===102
   piece('footplate',0,-.062,0,[1.76,.915,1])
   if(mid){
    for(let i of [-1,1]){
     piece('chargePost',i*2.381,.006,0,1.054)
     piece('proton',i*2.381,1.176,0,.507)
    }
    const pt=ball(.069,navy,0,1.176,0)
    const arrows=[1,-1].map(i=>vector([0,1.176,.241],[i*1.718,1.176,.241],i>0?blue:orange,root,.049))
    const legend=plaque('中点',[0,2.224,0],hi)
    return steps('中点 该点到两个等量正点电荷的距离相同。|左电荷 单看左电荷在中点产生的场强方向。|右电荷 两个场强大小相同，比较方向。',n=>{
      arrows.forEach((a,j)=>a.visible=n>j)
    },{view:[.123,.217,1],extent:[[0,2.788,0]]})
   }
   const carriers=[]
   for(const i of [-1,1]){
    const x=i*1.633
    brick(2.457,1.693,.467,i===1?0x89b3e0:0xe8b676,x,1.018,0,.128)
    for(let j=0;j<3;j++){
     const a=x+(j-1)*.772
     piece('proton',a,1.426,.289,.22)
     const e=piece('electron',a,.657,.305,.214)
     if(i<0&&j>0)carriers.push([e,a])
    }
   }
   const note=plaque('等量正负电荷',[0,3.195,0],hi)
   fixed('甲',-1.671,2.334,0,.611,.464);fixed('乙',1.67,2.334,0,.611,.464)
   return steps('摩擦前 两种材料原本都不带电。|电子转移 蓝色小球表示从甲转移到乙的电子。|看净电荷 数一数甲材料内的正负电荷。',n=>note.set(['原本都不带电','电子移动','正负电荷的数量差'][n]),{extent:[[0,3.559,0]],tween(i,f,t){
    const u=(f*(1-t)+i*t)*.5
    for(const [j,[e,x]] of carriers.entries())e.position.set(x*(1-u)+(1.233+j*.772)*u,.66+.387*u+.539*sin(PI*u),.328)
   }})
 }
 if(k===61||k===108){
   const error=k===108
   piece('footplate',0,0,0,[1.769,.978,1.063])
   const wireSize=.234
   for(let j=0;j<2;j++){
     const x=-2.556,y=2.592-j*1.677,h=error?5.043:j===0?5.043:2.521,r=wireSize*(error?j?1.1:1:j?1:sqrt(2))
     rod([x,y,0],[x+h,y,0],r,j?blue:brass)
     for(const u of [x,x+h]){
       rod([u,y,0],[u,.086,-.554],.041,steel)
       disk(.166,.107,navy,u,y,-.535)
     }
     fixed(j?'乙':'甲',x-.537,y,.261,.353,.372)
   }
   const vals=[plaque('',[-.115,3.688,.208],hi),plaque('',[.361,1.734,.355],warm)]
   return steps(error?'直径 对比实际直径和偏大的示值。|平方 直径进入截面积时要平方。|比值 长度和电阻不变，观察截面积比值。':'材料 温度与材料一致，电阻率相同。|长度 只看长度增大会带来怎样的影响。|截面积 再考虑加粗导线后截面积的变化。',i=>{
    const labels=error?[['实际 d','读数 1.1d'],['d²','(1.1d)²'],['实际面积 S','测得 1.21S']]:[['长度 2L','长度 L'],['2L','L'],['2L  ·  2S','L  ·  S']]
    vals.forEach((v,j)=>v.set(labels[i][j]))
   },{view:[.426,.286,1],extent:[[0,4.171,0]]})
 }
 if(k===69){
   piece('footplate',0,0,0,[1.561,1,1.874])
   const compass=piece('direction',0,.281,0,2.37);compass.rotation.x=-PI*.5
   const needle=rig(0,.668,0)
   const makeNeedle=(sg,c)=>{const a=poly([[-.134,0],[.134,0],[0,sg*1.091]],.078,c,0,0,0,needle);a.rotation.x=-PI*.5}
   makeNeedle(1,red);makeNeedle(-1,blue)
   disk(.118,.137,brass,0,.727,0)
   for(const s of [-1,1])rod([.051,0,s*1.788],[.051,1.483,s*1.788],.08,steel)
   rod([.051,1.481,-1.773],[.051,1.481,1.773],.051,tan)
   const flow=vector([.04,1.489,.981],[.04,1.489,-.964],orange,root,.048)
   const tip=plaque('北',[0,.372,-2.324],hi)
   const side=plaque('东',[2.497,.282,0],warm)
   return steps('未通电 磁针原来按南北方向放置。|通电 观察磁针北极向东偏转。|反向 电流反向时，导线周围的磁场也反向。',n=>{
     const side=n===1?1:-1
     needle.rotation.y=n?-side*.673:0
     flow.set([.05,1.599,-.861*side],[.05,1.599,.861*side]);flow.visible=!!n
   },{view:[.266,1.736,.913],extent:[[0,.512,-2.884],[0,.272,2.24]]})
 }
 return electric(d,k)
}


function generator(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const motor=k===112
 piece('footplate',0,-1.602,0,[1.889,.938,1.496])
 const centre=-1.411,device=rig(centre,0,0,.688)
 for(const s of [-1,1]){
    const pole=piece('magnetShoe',2.351*s,0,0,1,s<0?0:PI,device)
    brick(.252,1.923,2.064,s<0?red:blue,s*1.677,0,0,.045,device)
    fixed(s<0?'N':'S',2.279*s,0,1.098,.654,.586,'#fff',device,s<0?'#dd3d30':'#1266c5')
    brick(1.636,.546,2.593,steel,2.351*s,-1.841,0,.1,device)
 }
 const armature=rig(0,0,0,1,0,device)
 for(let j=0;j<8;j++){
    const x=(j-3.5)*.281
    wire([[x,-.9,-.862],[x,.9,-.862],[x,.9,.862],[x,-.9,.862],[x,-.9,-.862]],.058,j%2?tan:brass,armature)
 }
 rod([0,0,-1.534],[0,0,1.866],.103,alloy,device)
 piece('collector',0,0,1.224,.997,0,armature)
 for(const s of [-1,1])brick(.428,1.406,.678,steel,0,-1.485,s*1.508,.114,device)
 const crank=rig(0,0,1.929,1,0,armature)
 if(motor){
   for(let a=0;a<3;a++){const g=rig(0,0,0,1,0,crank);g.rotation.z=a*PI*2/3
    const blade=ball(.452,sky,0,.713,0,g)
    blade.scale.set(.238,.572,.065);blade.rotation.y=.518}
 }else{
   brick(.186,1.177,.131,brass,0,.511,0,.033,crank)
   rod([0,1.066,0],[0,1.066,.618],.134,orange,crank)
 }
 disk(.226,.172,navy,0,0,.033,crank,true)
 for(const s of [-1,1]){
   const x=2.188+.657*s,z=s*.823
   tube([[centre+.217*s,0,1.027],[centre+.288*s,-1.096,1.17],[centre+1.103,-1.337,1.391+z*.253],[x,-1.389,1.457+z*.296],[x,-.931,.042]],.053,s>0?red:navy)
 }
 let light,display
 if(motor){
   piece('supply',2.138,-.87,.067)
   fixed('6 V',2.167,-.882,.413,.629,.271,'#ffffff')
   brick(2.168,1.487,.436,navy,2.202,.485,-.204,.12)
   brick(.181,1.512,.186,alloy,2.201,-.62,-.362)
   fixed('1 A   ·   2 Ω',2.2,.876,.063,1.956,.389,'#e4faff')
   display=fixed('UI',2.2,.294,.06,1.868,.478,'#9dfff2')
 }else{
   piece('photoPad',2.186,-.941,0,[.475,.677,.804])
   light=luminous(d,2.186,-.974,0,1.144)
 }
 const label=plaque('',[.27,2.004,0],hi)
 return steps(motor?'输入 端电压和电流决定输入总功率。|发热 线圈的热功率为电流平方乘电阻。|输出 从总功率中减去线圈的发热功率。':'静止 先看灯泡和发电机的连接。|摇手柄 转动线圈，观察灯泡亮度。|停止 停下手柄，灯泡有什么变化？',i=>{
   if(light)light.set(i===1?1:0)
   display?.set(['UI','I²R','UI − I²R'][i])
   label.set((motor?['输入功率','线圈发热','机械输出']:['发电机','手柄转动','停转'])[i])
 },{view:[.472,.292,1],extent:[[0,2.56,0]],tween(i,f,t){armature.rotation.z=.447+4*PI*t+(i*(t)+f*(1-t))*1.316},ms:1.24})
}
function electric(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if([71,112].includes(k))return generator(d,k)
 if(k===72){
   const earth=rig(2.582,0,0),moon=rig(-2.76,0,0)
   ball(1.083,0x257bd8,0,0,0,earth)
   for(let j=0;j<21;j++){
    const loc=rig(0,0,0,1,(j*2.391)%6.28,earth)
    const a=(j*.671%2.52)-1.26
    const m=ball(.272,0x67b175,.017,1.012*sin(a),1.012*cos(a),loc)
    m.scale.set(.393,.298,.109);m.rotation.x=-a
   }
   ball(.792,alloy,0,0,0,moon)
   for(let j=0;j<14;j++){
    const loc=rig(0,0,0,1,j*2.536,moon)
    loc.rotation.order='YXZ';loc.rotation.x=-1.167+(j*.985)%2.311
    const r=j%3?.126:.086
    hoop(r,.019,steel,0,0,.78,true,loc)
    disk(r,.042,0x879bb0,0,0,.766,loc,true)
   }
   piece('radio',-2.55,1.443,0,.423)
   const sat=piece('moonlet',1.964,1.675,.1,1.392,.438);sat.rotation.z=-.49
   const p=plaque('月球',[-2.78,-1.326,.1],textInk),q=plaque('地球',[2.699,-1.505,0],hi)
   const signal=rig()
   tube(Array.from({length:160},(_,j)=>[-2.485+.0272*j,1.564+.283*sin(j*10*PI/159),.143]),.031,orange,signal,{},159)
   const air=rig()
   for(let j=0;j<4;j++){const r=.341+j*.218
     tube(Array.from({length:24},(_,i)=>[-2.429+r*cos((i-11.5)*.059),1.49+r*sin((i-11.5)*.059),.078]),.028,steel,air)}
   const hint=fixed('真空',-.226,-.402,.33,1.833,.393,hi)
   return steps('地月之间 月球和地球之间大部分区域没有空气。|试传声 声波的传播需要介质。|发信号 对比无线电波在真空中的传播。',n=>{air.visible=n===1;signal.visible=n===2;hint.set(['真空','缺少介质','无线电波'][n])},{view:[.121,.184,1],extent:[[0,-2.21,0]]})
 }
 if(k===73){
   piece('footplate',0,-.471,0,[1.86,.86,1.287])
   const solar=rig(-.935,1.235,0)
   solar.rotation.x=-.727
   brick(4.304,2.872,.238,navy,0,0,0,.063,solar)
   brick(4.26,2.831,.134,alloy,0,0,.11,.054,solar)
   const cells=[]
   for(let i=0;i<5;i++){
     const x=(i-2)*.838,g=rig(x,0,.147,1,0,solar)
     for(let j=-2;j<3;j++){
      const y=j*.547
      brick(.806,.526,.066,0x114381,0,y,0,.035,g)
      for(let s of [-1,1])box(.009,.487,.017,alloy,s*.186,y,.036,g)
     }
     cells.push(vector([x-1.753,3.578,-.85],[x-.949,1.845,-.165],amber,root,.034))
   }
   for(let i of [-1,1])rod([i*1.662-.944,-.409,-.256],[i*1.662-.944,1.214,-.225],.117,steel)
   wire([[.606,1.09,-.263],[1.585,1.09,0],[1.584,.042,0],[2.101,.042,0]],.056,navy)
   brick(1.272,1.871,.851,steel,2.32,.628,0,.105)
   brick(1.287,.264,.857,navy,2.32,1.507,0,.087)
   for(let s of [-1,1])disk(.105,.197,s<0?red:black,2.32+s*.362,1.692,0)
   fixed('电能',2.32,.983,.442,1.087,.347,textInk,root,'#effbff')
   const power=fixed('',2.32,.351,.442,1.095,.542,wet,root,'#c6fff3')
   const cap=plaque('5 kW·h',[-1.287,4.014,0],warm)
   return steps('接收 五个箭头各代表 1 千瓦时的入射能量。|输出 查看得到的电能。|求效率 输出电能与输入的太阳能相比。',i=>{power.set(i?'1 kW·h':'—');cells.forEach((o,j)=>o.children.forEach(m=>m.material?.color.set(i===2?j===4?mint:alloy:amber)));cap.set(i===2?'1 / 5':'5 kW·h')},{view:[.233,.29,1],extent:[[0,4.585,0]]})
 }
 if(k===103||k===104){
   const move=k===103
   piece('footplate',0,-2.056,0,[1.967,.948,1.775])
   for(const s of [-1,1]){
    const x=s*2.559
    brick(.178,3.86,2.27,alloy,x,0,0,.054)
    brick(.079,3.734,2.186,s<0?red:blue,x-s*.107,0,0)
    for(let y=-1;y<=1;y++)map(s<0?'+':'−',[x+.041*s,1.424*y,1.227],s<0?red:blue,.414)
    fixed(move?s<0?'5 V':'2 V':s<0?'120 V':'0 V',x-s*.383,2.455,0,1.194,.439,s<0?oxide:hi)
   }
   const field=rig()
   for(let i of [-2,-1,0,1,2])vector([-2.381,i*.637,0],[2.359,i*.637,0],steel,field)
   const label=plaque('',[0,2.408,0],hi),dmark=rig()
   let e
   if(move){
     e=piece('electron',-1.922,0,.516,.363)
     vector([1.767,-.73,.986],[-1.803,-.73,.986],orange,dmark,.044)
   }else{
     for(const i of [-1,1])vector([0,.049,.586],[2.433*i,.049,.586],orange,dmark,.044)
   }
   return steps(move?'起点 粒子带负电，起点电势为 5 V。|移到终点 观察电势下降时，粒子的电势能变化。|电场力 负电荷受到的电场力与电场反向。':'电压 两极板间的电势差是 120 V。|板间距 计算前先把厘米换为米。|电场强度 匀强电场中 E 等于 U 除以 d。',n=>{
    field.visible=move||n!==1;dmark.visible=move?n===2:n===1
    label.set((move?['q = −2 μC','Δφ = −3 V','电场力方向']:['电势差','d = 3 cm','E = U/d'])[n])
   },{view:[.268,.203,1],tween(i,f,t){if(e)e.position.x=-2.077+4.154*(min(i,1)*t+min(f,1)*(1-t))},extent:[[0,2.881,0]]})
 }
 return measurements(d,k)
}

function measurements(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===107){
   const x0=-2.148,step=.471,edge=x0+4.73*step
   tube([[-3.654,0,-.011],[-3.642,-1.584,0],[-2.205,-2.153,0],[-.996,-1.604,0],[-.96,-.374,0]],.301,navy)
   brick(2.367,.504,.615,0x147ea6,-2.29,-2.097,.017,.115)
   fixed('0 – 25 mm',-2.246,-2.069,.348,2.153,.427,'#e5f9ff')
   rod([-4.073,0,0],[-3.545,0,0],.292,steel)
   rod([-2.848,0,0],[.773,0,0],.252,steel)
   rod([-3.548,0,0],[-2.848,0,0],.396,brass)
   for(const x of [-3.612,-2.807])rod([x-.056,0,0],[x+.056,0,0],.306,navy)
   rod([-2.523,0,0],[.837,0,0],.727,alloy)
   const a=imageSurface(2.756,1.362,-1.163,0,.76,root,756)
   a.paint(({text,line,rect})=>{
     rect(0,0,2.756,1.36,.049,'#dfedf8')
     line([-1.284,0],[1.357,0],textInk,.026)
     for(let i=0;i<10;i++){const x=x0+1.163+i*.5*step
       line([x,0],[x,i%2?-.315:.319],textInk,.025)
       if(i%2===0)text(i/2,x,.48,.222,hi)
     }
   })
   rod([edge,0,0],[.969,0,0],.972,alloy)
   rod([.969,0,0],[2.788,0,0],1.005,steel)
   for(let j=-9;j<=9;j++){
     const f=j*.145
     rod([[1.069,1.625,1.751][abs(j)%3],sin(f)*1.013,cos(f)*1.013],[2.728,sin(f)*1.013,cos(f)*1.013],.031,alloy)
   }
   rod([2.778,0,0],[3.603,0,0],.519,navy)
   rod([3.603,0,0],[3.884,0,0],.514,brass)
   const drum=imageSurface(1.116,1.87,edge+.557,0,1.029,root,471)
   drum.paint(({text,rect,line})=>{
    rect(0,0,1.116,1.87,.029,'#f4fcfc')
    for(let j=-3;j<=3;j++){
      const n=23+j,y=.254*j
      line([-.551,y],[n%5?-.198:.034,y],j===0?warm:textInk,j===0?.051:.024)
      text(n,.26,y,.201,j===0?warm:textInk)
    }
   })
   const fix=vector([x0+4.5*step,-1.433,.863],[x0+4.5*step,-.413,.863],orange,root,.037)
   const handle=vector([1.988,0,1.158],[1.093,0,1.158],orange,root,.038)
   const value=plaque('',[-.741,1.854,0],hi)
   return steps('固定刻度 注意最后露出的半毫米刻度。|可动刻度 刻度线与基准线在第 23.0 格对齐。|合读数 读数相加并保留到千分之一毫米。',i=>{fix.visible=i!==1;handle.visible=i!==0;value.set(['4.5 mm','23.0 × 0.01 mm','4.5 mm + 0.230 mm'][i])},{view:[0,.028,1],extent:[[0,2.502,0]],links:[a.face,drum.face]})
 }
 if(k===110){
   brick(4.668,4.737,.942,navy,-.733,0,-.378,.225)
   brick(4.54,4.624,.318,steel,-.733,0,.164,.118)
   brick(4.139,2.044,.096,black,-.733,1.042,.337,.053)
   const dial=imageSurface(4.001,1.899,-.733,1.042,.39)
   dial.paint(({rect,text,line})=>{
    rect(0,0,4.001,1.899,.047,'#f7fffc')
    for(let j=0;j<41;j++){
      const f=(j-20)*.0465,x=sin(f),y=cos(f)
      line([1.72*x,1.72*y-.98],[(j%5===0?1.479:1.607)*x,(j%5===0?1.479:1.607)*y-.98],textInk,j%5===0?.025:.017)
      if(j%5===0)text(['∞',100,50,30,15,8,4,2,0][j/5],1.919*x,1.877*y-1.047,.181,j===20?oxide:hi)
    }
    text('Ω',-.536,-.447,.314)
   })
   const needle=rig(-.733,.077,.456)
   rod([0,0,0],[0,1.758,0],.023,red,needle)
   disk(.16,.113,navy,-.733,.114,.447,root,true)
   const dial2=rig(-.829,-1.089,.444)
   disk(.754,.266,navy,0,0,0,dial2,true)
   disk(.596,.318,black,0,0,.05,dial2,true)
   brick(.213,1.004,.236,alloy,0,0,.259,.049,dial2)
   brick(.169,.229,.075,amber,0,.35,.385,.014,dial2)
   fixed('×100',-.861,-.131,.391,.842,.323,'#ffe8ac')
   for(let i of [-1,1]){
    const x=2.639+i*.311,y=i*.919
    tube([[i*.942-.737,-1.538,.588],[i*.998,-2.461,.862],[x,-2.139,.623],[x,-.033,.369]],.048,i<0?navy:red)
    rod([x,-.039,.327],[x,1.26,.327],.122,i<0?navy:red)
    rod([x,1.232,.321],[x,1.872,.321],.046,alloy)
    disk(.22,.067,i<0?black:red,x,1.041,.321)
    disk(.151,.213,i<0?navy:red,i*.942-.737,-1.538,.37,root,true)
   }
   const val=plaque('',[-.62,2.957,0],hi)
   return steps('调零 选择倍率，并在测量前调零。|读表盘 观察指针在电阻刻度上的位置。|乘倍率 看清旋钮所选挡位的倍率。',i=>val.set(['调零','示值 15','15 × 100 Ω'][i]),{tween(i,f,t){needle.rotation.z=-.93*((f?0:1)*(1-t)+(i?0:1)*t)},view:[.112,.154,1],extent:[[0,3.563,0]]})
 }
 if(k===126){
   piece('circuitBoard')
   const out=fixed('6 V',0,-1.379,.359,.788,.292,'#fff')
   piece('supply',0,-1.381,0)
   const sensor=piece('ohmic',-1.384,.056,0,1.163)
   const fixedR=piece('ohmic',1.354,.056,0,1.163)
   const band=rod([-1.786,-.351,.369],[-.975,.456,.369],.039,navy)
   fixed('NTC',-1.391,-.589,.3,.948,.349,hi)
   fixed('10 kΩ',1.351,-.583,.3,1.297,.341)
   for(const i of [-1,1]){
     const x=2.672*i
     wire([[i*.776,-1.381,-.008],[x,-1.381,-.008],[x,.056,-.008],[i*2.212,.056,-.008]],.046,i<0?navy:red)
   }
   rod([-.551,.056,0],[.519,.056,0],.051,navy)
   const U=plaque('输出',[1.31,1.317,0],hi)
   for(const s of [-1,1]){
    wire([[1.352+s*1.033,.061,0],[1.352+s*1.033,1.313,0],[1.355+s*.703,1.313,0]],.034,blue)
    piece('socket',1.352+s*1.032,.061,0)
   }
   const wave=[-1,0,1].map(j=>tube(Array.from({length:21},(_,i)=>[-1.354+j*.356+.058*sin(.387*i),.597+.041*i,.143]),.027,orange))
   const cond=plaque('分压实验',[0,2.814,0],hi)
   return steps('常温 观察取样电压跨接的元件。|加热 热敏电阻的阻值随温度升高而减小。|看分压 电源电压恒定，观察定值电阻的分压。',n=>{
     sensor.material.color.set(n?0xff6925:0xa1e7ed)
     wave.forEach(o=>o.visible=n>0);cond.set(['分压实验','总电阻减小','输出 U = I × 10 kΩ'][n])
   },{view:[.122,.187,1],extent:[[0,3.4,0]]})
 }
 const rc=k===106,v=k===111,ind=k===118,ac=k===121
 const plot=linePlot(d,0,0,0,6.775,3.672,0,ac?.5:0)
 const {g,X,Y,sheet,cursor,trace}=plot
 const FN=x=>rc?.984*exp(-4*x):v?1-.8*x:ind?1-.6*x:.5+.47140452*sin(x*PI*4)
 const xs=Array.from({length:5},(_,j)=>[j/4,ac?j*10:ind?dig(.05*j):v?j*.5:j?'':'0'])
 const ys=Array.from({length:ac?5:6},(_,j)=>[j/(ac?4:5),ac?(j-2)*1.5:ind?j*2:v?dig(j*.3):j?'':''])
 sheet(xs,ys,ac?'ms':v?'A':'s',ind?'Φ / mWb':v?'U / V':'i / A')
 if(rc||ac){
   tube(Array.from({length:129},(_,j)=>[X(j/128),Y(FN(j/128)),.062]),.034,blue,g,{},129)
 }else trace([[0,FN(0)],[1,FN(1)]])
 const mark=cursor(FN)
 const info=plaque('',[0,2.536,0],hi)
 const bars=rc?Array.from({length:42},(_,j)=>{
   const h=Y(FN((j+.5)/42))-Y(0)
   return box((X(1)-X(0))/45,h,.028,j%2?sky:mint,X((j+.5)/42),Y(0)+h*.5,.014,g,ghost(.68))
 }):[]
 const dx=ac?broken([X(0),Y(5/6),.044],[X(1),Y(5/6),.044],orange):rc?null:rod([X(0),Y(FN(1)),.036],[X(1),Y(FN(1)),.036],.019,orange)
 const dy=ac||rc?null:rod([X(0),Y(1),.032],[X(0),Y(FN(1)),.032],.027,orange)
 const script=rc?'充电初始 开始充电时电流较大。|一小段时间 每条色带的面积约为该时刻电流乘时间间隔。|累积 把各小段的面积累加起来。':v?'开路 找到电流为零时的电压。|带负荷 取两个工作点比较电压和电流。|求内阻 从两点读出电压差与电流差。':ind?'初始磁通 线圈共 100 匝，图中为每匝的磁通量。|变化过程 磁通量随时间均匀减少。|末态 注意换算毫韦伯和韦伯。':'看波形 注意纵轴的正负和横轴的单位。|读峰值 比较峰值与有效值。|等效发热 取一个周期，比较电流平方的平均值。'
 const copy=rc?['i − t','Δq ≈ iΔt','Σ iΔt']:v?['I = 0 A','I = 1 A','|ΔU/ΔI|']:ind?['10 mWb','100 匝','4 mWb']:['T = 20 ms','峰值 2√2 A','有效值参考线']
 const at=i=>ac?[0,.125,.5][i]:i/2
 return steps(script,i=>{
  info.set(copy[i]);if(dx)dx.visible=i===2;if(dy)dy.visible=i===2
  bars.forEach((b,j)=>b.visible=i===2||i===1&&j===20)
 },{tween(i,f,t){mark(at(i)*t+at(f)*(1-t))},view:[.079,.129,1],extent:[[0,3.132,0]]})
}

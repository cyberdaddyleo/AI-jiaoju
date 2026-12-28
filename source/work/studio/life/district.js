import {casework,chart,ink,sea,blue,orange,fmt} from './cabinet.js'
const {floor,ceil,round,abs,PI,sin,cos,min,max}=Math
const row=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const clamp=x=>min(1,max(0,x))

// Coordinates are taken on the horizontal terrain, even if a tall handle is
// grabbed. Preserve the grab offset to avoid the model jumping on first drag.
export function track(c,objects,{left,right,ground=0,parent=c.root,read,select}){
 const {T}=c
 const fraction=x=>clamp((x-left)/(right-left))
 const drag=initialRay=>{
    const origin=parent.localToWorld(new T.Vector3(0,ground,0))
    const axis=new T.Vector3(0,1,0).transformDirection(parent.matrixWorld)
    const plane=new T.Plane().setFromNormalAndCoplanarPoint(axis,origin)
    const v=new T.Vector3()
    let bias=0
    if(read&&initialRay?.intersectPlane(plane,v))bias=read()-(parent.worldToLocal(v).x-left)/(right-left)
    return ray=>{
       if(!ray.intersectPlane(plane,v))return
       const local=parent.worldToLocal(v)
       const x=(local.x-left)/(right-left)
       return select(clamp(x+bias))
    }
 }
 c.on(objects,(p,q)=>q&&select(fraction(q.x)),parent)
 for(const ob of [objects].flat(Infinity))ob.traverse(o=>{
    if(o.isMesh){o.userData.drag=drag;o.userData.cursor='ew-resize'}
 })
}
export async function residents(c){
 const {T,id,root,on,apply,next}=c
 const b=await casework(c,'district fieldMeter')
 const {piece,series,group,box,add,vec,rod,segment,ball,pin,change,vector,cursor,imageSurface}=b
 if(id==='age'){
    const pools=['junior','adult','elder'].map(k=>series(k,100))
    const stands=row(10,i=>{
       const g=group(0,.257*(9-i),.537*(i-4.5))
       const step=piece('tier',0,0,0,1,0,g)
       if(i<9)box(5.752,.172,.509,0x427682,0,-.187,0,g)
       on(g,()=>next(i<4?'child':'old',5))
       return g
    })
    const moreAdult=p=>p.old>5?apply({old:p.old-5}):p.child>10?apply({child:p.child-5}):apply({child:25,old:15})
    const colors=['#ad570e',sea,'#954773']
    const tags=['0–14 岁','15–64 岁','65 岁及以上'].map((k,i)=>{
       const o=pin(k,[(i-1)*2.19,-.037,3.116],root,colors[i])
       on([o,pools[i]],i===1?moreAdult:()=>next(i?'old':'child',5))
       return o
    })
    const head=group(.003,3.359,-2.492)
    head.rotation.x=-.498
    const {face,paint}=imageSurface(5.939,.667,0,0,0,head,1160)
    on(face,()=>apply({child:20,old:15}))
    return {view:[.025,.619,1],fit:1.073,extent:[[-3.305,-.224,3.379],[3.263,3.885,-2.631]],center:[0,1.608,.178],
      hint:'每人代表 1%，点黄色或玫红色小人增加该组占比，点绿色增加中间组',
      actions:[{name:'增加少儿',run:()=>next('child',5)},{name:'增加老年',run:()=>next('old',5)}],
      update(p,t,s){
        const parts=[p.child,100-p.child-p.old,p.old]
        pools.forEach(x=>x.count=0)
        for(let i=0;i<100;i++){
           const a=i<parts[0]?0:i>=100-p.old?2:1
           const j=floor(i/10)
           pools[a].addPart((i%10-4.5)*.567,.041+.257*(9-j),.537*(j-4.5),.718,.041*sin(i*2.38))
        }
        pools.forEach((o,i)=>{
          o.build()
          change(tags[i],['少儿','劳动年龄','老年'][i]+' '+parts[i]+'%',true)
        })
        paint(({text,rect})=>{
           rect(0,0,5.934,.647,.136,'#173b54')
           const dep=(p.child+p.old)*100/parts[1]
           text(s?'总抚养比  '+fmt(dep,1)+'%':'每人代表 1%',-2.73,0,.234,'#f5fffc','left')
           let x=-.39
           parts.forEach((n,i)=>{
             const h=.0314*n
             rect(x+h*.5,0,h-.011,.23,.031,['#fbac46','#36c2bd','#da8dbd'][i]);x+=h
           })
        })
      }}
 }
 if(id==='depRatio'){
   const g=group(-2.181,.02,.075)
   const labels=[]
   for(let i=0;i<2;i++){
     const x=1.004*(i?1:-1)
     const platform=piece('plinth',x,-1.015,0,.926,0,g)
     const person=piece(i?'elder':'adult',x,-.975,.037,2.692,i?-.198:.162,g)
     const tag=pin('',[x,-1.512,.302],g,i?'#954773':sea)
     labels.push(tag)
     on([person,platform,tag],()=>next(i?'k':'a',i?1:5))
   }
   const above=pin('',[0,1.913,-.042],g,ink)
   const plot=chart(c,b,{x:2.129,y:.076,tilt:.221,w:3.967,h:3.351,minX:20,maxX:120,title:'老年抚养比 / %',unit:'劳动年龄 / 万',intervals:5,select:x=>apply({a:x})})
   const preset=()=>apply({a:100})
   on(above,preset)
   return {view:[.074,.223,1],fit:1.137,extent:[[-4.067,-1.772,.138],[4.141,2.189,-.065]],hint:'点人物调人口数量，拖动曲线改变分母。人物大小只区分年龄组',
    actions:[{name:'劳动年龄 100 万',run:preset}],
    update(p,t,s){
      const fn=x=>100*p.k/x
      change(labels[0],'劳动年龄 '+p.a+' 万',true)
      change(labels[1],'老年 '+p.k+' 万',true)
      change(above,'每 100 名劳动年龄人口对应 '+fmt(fn(p.a),1)+' 名老年人',s)
      plot.update({key:p.k,max:ceil(fn(20)/10)*10,lines:[fn],footer:'老年人口固定在 '+p.k+' 万'},p.a,[fn(p.a)],'老年抚养比  '+fmt(fn(p.a),2)+'%',true)
    }}
 }
 if(id==='population'){
   const station=piece('station')
   const train=piece('train',.119,.101,1.113,.951)
   const crowd=series('passenger',21)
   const rear=box(5.257,.273,.317,0x9aafb1,0,.567,.2)
   const direction=vector([-1.618,1.333,1.268],[1.618,1.333,1.268],0x126ea4,root,.041)
   const birth=pin('',[-2.358,2.338,-.414],root,sea)
   const death=pin('',[2.179,2.394,-.322],root,orange)
   const migration=pin('',[.101,2.864,.979],root,blue)
   const total=pin('',[0,-.514,2.048],root,ink)
   const turn=p=>apply({net:-p.net||5})
   track(c,train,{left:-.811,right:.811,ground:.539,read:()=>.5+now.net/40,select:f=>apply({net:f*40-20})})
   on([train,crowd,migration],()=>next('net',5))
   on([station],(p,q)=>next(q.x<0?'birth':'death'))
   on(birth,()=>next('birth'));on(death,()=>next('death'))
   on([direction,total],turn)
   const signs=n=>(n>0?'+':'')+n
   let now
   return {view:[.115,.652,1],fit:1.149,extent:[[-3.46,-.823,2.274],[3.328,2.934,-1.156]],center:[0,.791,.193],
    hint:'拖车厢改变净迁移，点箭头调方向。每名旅客代表 1 千人',
    actions:[{name:'反向迁移',run:()=>turn(now)},{name:'无净迁移',run:()=>apply({net:0})}],
    update(p,t,s){
      now=p
      const n=p.net,orient=n>=0?1:-1,growth=p.birth-p.death+n
      train.position.x=.811*orient*abs(n)/20
      direction.set([-orient*1.132,2.318,1.176],[orient*1.132,2.318,1.176]);direction.visible=n!==0
      rear.visible=abs(n)>10
      crowd.count=0
      for(let i=0;i<abs(n);i++){
        const j=floor(i/10)
        crowd.addPart((i%10-4.5)*.516,.435+j*.272,.632-j*.435,.563,orient*.397)
      }
      crowd.build()
      change(birth,'出生 '+p.birth+'‰',true);change(death,'死亡 '+p.death+'‰',true)
      change(migration,'净迁移 '+signs(n)+'‰',true)
      change(total,'100 万 → '+fmt(100+growth/10,1)+' 万   ·   总增长率 '+signs(growth)+'‰',s)
    }}
 }
 const ground=piece('riverside')
 const farm=piece('farmstead',-2.438,.061,-.437,1.012),town=piece('metropolis',2.418,.039,-.378,.998)
 const rural=pin('',[-2.39,1.941,-.419],root,sea),city=pin('',[2.431,2.917,-.356],root,blue)
 const arrow=vector([-1.118,1.438,-.14],[1.112,1.438,-.14],0xd66b1e,root,.052)
 const traffic=group(0,0,.918)
 const cars=series('taxi',6,traffic)
 const scale=pin('',[0,2.151,.217],root,orange)
 const result=pin('',[.021,-.579,2.31],root,ink)
 const more=()=>next('move',5)
 on([farm,rural],()=>next('rural',5))
 on([town,city],()=>next('town',5))
 on([arrow,scale,result],more)
 track(c,ground,{left:-3.19,right:3.19,select:f=>apply({move:f*30})})
 on(cars,more)
 return {view:[.116,.574,1],fit:1.136,center:[0,.934,.015],extent:[[-4.014,-.672,2.721],[4.161,3.171,-1.15]],
    hint:'点村庄或城市调原人口，拖公路调迁移量，一辆车表示 5 万人',
    actions:[{name:'迁入 5 万人',run:more},{name:'回到迁移前',run:()=>apply({move:0})}],
    update(p,t,s){
       const n=p.move/5,k=p.rural+p.town
       cars.count=0
       for(let i=0;i<n;i++)cars.addPart(2.851-i*1.122,.091,.002,.943,0)
       cars.build();arrow.visible=n>0
       change(rural,'乡村  '+(p.rural-p.move)+' 万人',true);change(city,'城镇  '+(p.town+p.move)+' 万人',true)
       change(scale,'迁移 '+p.move+' 万人',true)
       change(result,'城镇化率  '+(s?fmt(100*p.town/k,1)+'% → ':'')+fmt(100*(p.town+p.move)/k,1)+'%',true)
    }}
}

export async function zoning(c){
 const {root,on,apply,next}=c
 const b=await casework(c,'district fieldMeter'),{piece,box,pin,change,group}=b
 const platform=piece('boulevard')
 for(let k of [-1,1])box(.127,1.852,.187,0x366874,k*3.788,.937,-1.283)
 const blocks=['metropolis','neighbourhood','foundry'].map((k,i)=>piece(k,0,.071,-.524,.735))
 const surface=['#c85c30','#2568b6','#248570'].map(t=>box(1,.037,.163,t,0,.101,.429))
 const ground=.076,left=-3.661,right=3.661
 const taxi=piece('taxi',left,.091,.926,.894)
 const gauge=piece('flag',left,.094,.416,.773)
 const x=n=>left+(right-left)*n/12
 const chart3=chart(c,b,{x:-.157,y:3.365,z:-.328,w:right-left+.826,h:2.92,tilt:.367,color:'#c85c30',second:'#2568b6',third:'#248570',
    maxX:12,intervals:6,title:'商业、住宅、工业的竞租指数',unit:'距中心 / km',select:value=>apply({x:value})})
 const result=pin('',[0,-.632,1.893],root,ink)
 let current
 const select=f=>apply({x:f*12})
 track(c,[platform,surface],{ground,left,right,select})
 track(c,[taxi,gauge],{ground,left,right,select,read:()=>current.x/12})
 on(blocks[0],()=>next('c'))
 on(blocks[1],()=>apply({x:7.5}))
 on(blocks[2],()=>apply({x:11}))
 on(result,()=>next('x',1))
 return {view:[.006,.367,1],fit:1.082,center:[0,2.006,-.194],extent:[[-4.074,-.838,2.051],[4.114,5.45,-.078]],
  hint:'拖汽车或图中竖线选距离，点高楼改变商业竞租。彩色条带表示分区',
  actions:[{name:'市中心',run:()=>apply({x:0})},{name:'住宅与工业交界',run:()=>apply({x:8})}],
  update(p,t,s){
     current=p
     const f=[v=>max(0,p.c-12*v),v=>max(0,64-5*v),v=>max(0,36-1.5*v)]
     const vals=f.map(k=>k(p.x)),peak=max(...vals)
     const boundary=[0,(p.c-64)/7,8,12].map(x)
     const optimal=[]
     blocks.forEach((node,i)=>{
       const w=boundary[i+1]-boundary[i],mid=boundary[i]+w/2
       const selected=abs(vals[i]-peak)<1e-4
       if(selected)optimal.push(['商业','住宅','工业'][i])
       surface[i].position.x=mid;surface[i].scale.x=w-.014;surface[i].visible=s
       node.position.x=mid
       const z=min([.782,.839,.812][i],w/[2.52,2.547,2.29][i])
       node.scale.setScalar(max(.163,z))
       node.material.color.setScalar(s&&!selected?.781:1);node.material.emissive.set(s&&selected?0x291800:0)
     })
     gauge.position.x=taxi.position.x=x(p.x)
     chart3.update({key:p.c,lines:f,max:120,yTicks:[0,40,80,120],steps:240,legend:['商业','住宅','工业']},p.x,vals,'距离 '+p.x+' km   ·   '+optimal.join('、')+(optimal.length===1?'占优':'交界'),s)
     change(result,'商业 '+fmt(vals[0],2)+'    住宅 '+fmt(vals[1],2)+'    工业 '+fmt(vals[2],2),true)
  }}
}

export async function farms(c){
 const {root,id,on,apply,next}=c
 const b=await casework(c,'district agriculture fieldMeter'),{piece,group,box,pin,change,imageSurface}=b
 const truck=piece('pickup')
 let current
 if(id==='farmProfit'){
    const base=piece('marketBase',-2.741,.023,.076)
    const silo=piece('silo',-4.619,.095,-.727,.873)
    const barn=piece('farmstead',-3.868,.095,-.41,.597)
    const market=piece('market',-1.282,.098,-.486,.878)
    const fare=pin('',[-1.321,1.716,-.395],root,blue)
    const distance=pin('',[-2.646,-.514,2.009],root,orange)
    const plot=chart(c,b,{x:2.528,y:.601,w:4.644,h:3.646,tilt:.531,minX:0,maxX:300,
       title:'每吨收益 / 元',unit:'运输距离 / km',intervals:5,select:a=>apply({a})})
    const ground=.088,left=-4.58,right=-.884
    const select=f=>apply({a:300*f})
    track(c,base,{ground,left,right,select})
    track(c,truck,{ground,left,right,select,read:()=>current.a/300})
    on([market,fare],()=>next('k',.2))
    const equal=()=>apply({a:300/current.k},'已取最接近盈亏平衡点的整千米。')
    on([barn,silo],()=>apply({a:0}))
    on(distance,equal)
    return {view:[.078,.523,1],fit:1.054,center:[-.178,.533,.136],extent:[[-5.464,-.662,1.942],[4.963,2.936,-.834]],
      hint:'拖货车改变运输距离，点市场调单位运费，点农舍回到起点',actions:[{name:'盈亏平衡点附近',run:equal}],
      update(p,t,s){
         current=p
         truck.position.set(left+(right-left)*p.a/300,.139,.951)
         const fn=x=>300-p.k*x,value=fn(p.a)
         const low=min(-50,-50*ceil((p.k*300-300)/50))
         plot.update({key:p.k,min:low,max:300,yTicks:[low,0,300],ref:0,lines:[fn],footer:'盈亏平衡距离约 '+fmt(300/p.k,1)+' km'},p.a,[value],(abs(value)<1e-6?'收支相抵':value>0?'盈利 '+fmt(value)+' 元/吨':'亏损 '+fmt(-value)+' 元/吨'),true)
         change(fare,'运费  '+p.k+' 元/(t·km)',s)
         change(distance,'距离 '+p.a+' km   ·   总运费 '+fmt(p.a*p.k)+' 元/吨',true)
      }}
 }
 const base=piece('nursery')
 const gauge=piece('fieldGauge',-3.692,.079,.342,.883)
 const water=pin('',[-3.639,1.345,.194],root,blue)
 const rows=['wheat','cabbages','bouquets'].map((key,i)=>{
    const x=(i-1)*2.465
    const node=piece(key,x,.078,-.428)
    const panel=group(x,1.472,-1.354)
    panel.rotation.x=-.504
    const {paint,face}=imageSurface(2.347,1.392,0,0,.032,panel,596)
    const select=()=>i===2?next('price',10):apply({water:[100,250][i]})
    on([node,face],select)
    return {node,paint,face}
 })
 const ground=.084,left=-3.156,right=3.16
 const distance=pin('',[0,-.667,2.562],root,ink)
 const select=f=>apply({d:200*f})
 track(c,base,{ground,left,right,select})
 track(c,truck,{ground,left,right,select,read:()=>current.d/200})
 const addWater=()=>next('water',50)
 on([gauge,water],addWater)
 on(distance,()=>next('d',10))
 return {view:[.067,.651,1],fit:1.084,center:[0,.69,-.077],extent:[[-4.396,-.703,2.485],[4.376,2.553,-1.839]],
  hint:'拖货车调距离，点水箱调供水，点鲜花调售价。先查供水，再比较净收益',
  actions:[{name:'改变灌溉量',run:addWater},{name:'改变花价',run:()=>next('price',10)}],
  update(p,t,s){
     current=p
     truck.position.set(left+(right-left)*p.d/200,.095,1.376)
     const crops=[['小麦',100,1800,900,1],['蔬菜',250,3500,1600,7],['鲜花',400,65*p.price,3400,15]]
     const forecasts=crops.map(([name,w,sale,cost,fee])=>w<=p.water?sale-cost-fee*p.d:-Infinity)
     const best=max(...forecasts)
     rows.forEach(({node,paint,face},i)=>{
       const [name,w,sale,cost,fee]=crops[i],ok=forecasts[i]!==-Infinity,choice=forecasts[i]===best
       node.material.color.setScalar(ok?1:.419)
       node.material.emissive.set(choice?0x2b2207:0)
       face.scale.y=s?1:.874
       paint(({text,rect})=>{
          const tone=choice?'#006e5f':ok?'#20425c':'#555e68'
          rect(0,0,2.324,1.355,.122,tone)
          rect(0,-.221,2.284,.88,.087,'#f7fcff')
          text(name,-.991,.438,.234,'#fff','left')
          text(choice?'最优':ok?'可种植':'供水不足',.986,.447,.177,choice?'#fff3a6':'#dceaf2','right')
          text(ok?forecasts[i]+' 元/亩':'缺水 '+(w-p.water)+' m³/亩',0,s?-.002:-.081,.212,ok?sea:orange)
          text('需水 '+w+' m³/亩',0,s?-.254:-.39,.164,ink)
          if(s)text(sale+' − '+cost+' − '+fee*p.d,0,-.486,.168,'#426483')
       })
     })
     change(water,p.water+' m³/亩',true)
     change(distance,'距市场 '+p.d+' km   ·   花价 '+p.price+'%',true)
  }}
}

export async function measure(c){
 const {T,id,on,apply,next,root}=c
 const b=await casework(c,'cartography')
 const {piece,box,pin,change,imageSurface,group,rod,ball,segment}=b
 const marine=id==='mapTravel',key=marine?'a':'d'
 const field=piece(marine?'archipelago':'townMap')
 const ruler=piece('brassRuler',0,0,2.155)
 const compass=piece('northStar',3.473,.139,-1.799,1.132)
 compass.material.side=T.DoubleSide
 const north=pin('北',[3.483,.579,-2.323],root,ink)
 const cm=imageSurface(7.642,.257,0,.258,2.258,root,1540)
 cm.face.rotation.x=-PI/2
 cm.paint(({text})=>{
    for(let j=0;j<=10;j++)text(String(j),(j-5)*.73,.008,.224,'#382514')
    text('cm',.356,.012,.178,'#814214')
 })
 const left=-3.65,right=3.65,ground=marine?.332:.203
 const start=group(left,ground,.131)
 rod([0,0,0],[0,.498,0],.044,0x34506b,start)
 rod([0,-.015,0],[0,.087,0],.138,0x245881,start)
 ball(.164,0x1477bf,0,.436,0,start)
 const first=pin('A',[left,ground+1.038,.131],root,blue)
 const finish=piece('magnet',right,ground,.131,1.117)
 const cursorMark=box(.047,.018,.433,0xdb491e,0,.267,2.026)
 const anchor=ball(.074,0xee5b18,0,.275,1.853)
 const end=pin('B',[right,ground+1.042,.131],root,orange)
 const line=rod([left,ground+.211,.131],[right,ground+.211,.131],.031,0xffcf24)
 const broad=rod([left,ground+.176,.131],[right,ground+.176,.131],.044,0x284754)
 const guides=row(7,j=>box(.032,.023,.139,0xf65428,0,ground+.134-.016*j,.347+.224*j))
 const scale=pin('',[-.272,1.696,-1.709],root,ink)
 const result=pin('',[.013,-.548,2.894],root,sea)
 let now
 const value=f=>apply({[key]:f*10})
 track(c,[ruler,cm.face,field,line,broad],{left,right,ground:.235,select:value})
 track(c,[finish,cursorMark,anchor,guides],{left,right,ground,select:value,read:()=>now[key]/10})
 const resize=()=>next('k',marine?10:null)
 on([north,compass,scale],resize)
 on([first,start],()=>value(0))
 on([end,result],()=>next(key,marine?.5:1))
 return {view:[.082,1.053,1],fit:1.093,center:[0,.302,.134],extent:[[-4.273,-.62,2.936],[4.274,1.96,-2.496]],
    hint:'拖 B 点或点黄铜尺读图上距离，点指南针换比例尺。地形属示意',
    actions:[{name:'改变比例尺',run:resize},{name:'量取 5 cm',run:()=>value(.5)}],
    update(p,t,s){
       now=p
       const d=p[key],div=p.k*(marine?10000:1000),km=d*div/100000
       const x=left+d*.73
       finish.position.x=cursorMark.position.x=anchor.position.x=x
       start.visible=d>.42
       guides.forEach(g=>g.position.x=x)
       for(const o of [line,broad]){
          o.visible=d>.1
          const y=o===line?ground+.211:ground+.176
          segment(o,[left,y,.131],[x,y,.131])
       }
       change(first,'A',s&&d>=2.1)
       change(end,(d?'B  ':'A = B  ')+d+' cm',true,[x,ground+1.055,.13])
       change(scale,'1 ∶ '+String(div).replace(/\B(?=(\d{3})+(?!\d))/g,' ')+'   ·   1 cm 对应 '+fmt(div/100000,3)+' km',true)
       change(result,d+' cm'+(s?' × '+fmt(div/100000,3)+' km/cm':'')+'  =  '+fmt(km,3)+' km',true)
    }}
}

import {casework,chart,ink,blue,orange,sea,fmt} from './cabinet.js'
const {abs,PI,max,min,sin,cos,sqrt,exp,round}=Math
const tau=2*PI
export async function habitat(c){
 const {T,id,m,root,on,apply,next}=c,b=await casework(c,'habitat fieldMeter')
 const {piece,group,box,rod,ball,segment,tube,vec,vector,pin,change}=b
 if(id==='carbon'){
    const soil=piece('woodLot',0,0,0),plants=piece('oak',-2.082,.007,.277,1.06),small=piece('fir',-2.841,.022,-.025,.841)
    const industrial=piece('mill',2.139,.016,.303,.91)
    const mushroom=piece('litter',-.579,.064,1.254,1.177)
    const deer=piece('doe',.216,.033,.446,.721,PI-.553)
    const sky=[piece('cloudy',-.476,3.687,-.439,1.27),piece('cloudy',.778,3.722,-.33,.763)]
    const atmosphere=pin('大气中的 CO₂',[0,4.419,-.18],root,ink)
    const haze=Array.from({length:7},(_,i)=>ball(.142,'#8d9ba1',2.706,2.014+.159*i,.297,root,{transparent:true,opacity:.386,depthWrite:false}))
    const flows=[
      {key:'in',name:'光合吸收',targets:[plants,small],pos:[-2.621,2.838,0],from:[-1.168,3.633,-.097],to:[-2.192,2.109,.157]},
      {key:'resp',name:'呼吸',targets:[deer],pos:[.799,2.311,.89],from:[.175,1.404,.453],to:[.293,3.264,-.068]},
      {key:'soil',name:'分解',targets:[soil,mushroom],pos:[-1.044,.852,1.572],from:[-.713,.626,1.174],to:[-.717,3.365,.039]},
      {key:'fuel',name:'燃烧',targets:[industrial,haze],pos:[2.329,2.783,.362],from:[1.718,2.019,.295],to:[.966,3.396,.017]}
    ]
    const colours=[0x17764c,0xd57b25,0xa36446,0xc95b36]
    flows.forEach(({key,name,targets,pos,from,to},i)=>{
       const tag=pin(name,pos,root,i?orange:sea)
       const arr=vector(from,to,colours[i],root,.047)
       Object.assign(flows[i],{tag,arr})
       on([targets,tag,arr],()=>next(key,5))
    })
    on([sky,atmosphere],()=>apply({in:60,resp:30,soil:20,fuel:10},'此时大气碳收支平衡。'))
    return {view:[.192,.401,1],fit:1.133,hint:'点树木、鹿、分解者或工厂调碳通量，点云层恢复平衡',update(p,t,s){
      flows.forEach(({tag,arr,key,name},i)=>{
         change(tag,name+' '+p[key],s)
         arr.visible=p[key]>0
         for(let m of arr.children){m.scale.x=m.scale.z=(m.geometry.type==='ConeGeometry'?2.633:1)*(.029+.000547*p[key])}
      })
      const net=p.resp+p.soil+p.fuel-p.in
      change(atmosphere,'大气碳净变化  '+(net>0?'+':'')+net,s)
      haze.forEach((o,i)=>{
       o.visible=p.fuel>0
       o.position.x=2.704+.046*i
       o.position.y=1.986+.126*i
       o.scale.setScalar((.087+.018*i)*sqrt(p.fuel/16))
      })
    }}
 }
 const predator=id==='predatorCycle',field=id==='speciesCurve',growth=id==='growthRate'
 const tilt=field?.796:.417
 const plot=chart(c,b,{
   x:2.763,y:field?.845:1.042,w:4.047,h:3.353,z:.024,tilt,
   title:predator?'种群数量指数':field?'累积物种数':growth?'种群增长速率':'种群数量',
   maxX:predator?16:field?100:growth?1000:24,
   unit:predator?'相对时间':field?'取样面积':growth?'数量 / 只':'时间 / 年',
   intervals:predator||field||!growth?4:5,
   select:value=>predator?c.seek(value/16):apply({[id==='deer'?'time':'a']:value})
 })
 const base=group(-2.082,0,0)
 base.rotation.y=.143
 if(field){
    base.scale.setScalar(1.074)
    const flora=piece('survey',0,0,0,1,0,base)
    const pins=[],corners=[]
    const border=Array.from({length:4},(_,i)=>{
      pins.push(piece('transectPeg',0,.013,0,1,0,base))
      corners.push([i===0||i===3?-1:1,i<2?-1:1])
      return rod([0,.441,0],[1,.441,0],.019,0xe5711c,base)
    })
    const label=pin('',[0,.588,1.62],base,ink)
    on([flora,pins,border,label],()=>next('a',10))
    return {view:[.061,tilt,1],hint:'点植被扩大样方，沿曲线拖动选择取样面积',actions:[{name:'扩大样方',run:()=>next('a',10)}],
     update(p,t,s){
       const r=1.955*sqrt(p.a/100)
       change(label,'取样面积  '+p.a,s,[0,.714,r+.209])
       corners.forEach(([x,z],i)=>{
         const [u,v]=corners[(i+1)%4]
         pins[i].position.set(x*r,.016,z*r)
         segment(border[i],[x*r,.486,z*r],[u*r,.486,v*r])
         border[i].visible=p.a>0
       })
       const f=x=>80*x/(x+p.k)
       plot.update({key:p.k,max:80,lines:[f],yTicks:[0,20,40,60,80],footer:'样方边长随面积的平方根变化'},p.a,[f(p.a)],'累积 '+fmt(f(p.a),1)+' 种',s)
     }}
 }
 if(predator){
    base.scale.setScalar(.972)
    const floor=piece('meadowBank',0,0,0,1,0,base)
    const rabbits=[[-1.265,.872,.741,.414],[-.657,-.097,.482,.139],[-1.503,-.246,.387,-.77]].map(([x,z,k,a])=>piece('rabbit',x,.043,z,k,a,base))
    const fox=piece('fox',1.437,.073,.291,.877,PI+.236,base)
    const bunny=pin('',[-1.207,1.633,.946],base,sea),kit=pin('',[1.183,1.729,.687],base,orange)
    on([bunny,rabbits],()=>next('hare',5))
    on([kit,fox],()=>next('fox',5))
    on(floor,()=>c.seek(0))
    const Y=(p,t)=>m.read(p,t).slice(0,2).map(row=>+row[1])
    return {view:[.074,tilt,1],fit:1.114,hint:'点动物调初始指数，拖曲线找出波峰的先后',update(p,t,s){
       const [hare,vulpes]=Y(p,t)
       change(bunny,'野兔  '+hare,true);change(kit,'狐狸  '+vulpes,true)
       rabbits.forEach((o,i)=>{o.position.y=.047+.121*max(0,sin(t*3.36+i*1.87))**3})
       fox.position.x=1.423-.164*sin(t*1.12)
       fox.rotation.y=PI+.237+sin(t)*.08
       plot.update({key:p.hare+'/'+p.fox+'/'+s,lines:s?[t=>Y(p,t)[0],t=>Y(p,t)[1]]:[],max:200,steps:160,yTicks:[0,50,100,150,200],legend:['野兔','狐狸'],ref:100},t,[hare,vulpes],'相对时间  '+fmt(t,1),s)
    }}
 }
 let stateData
 const floor=piece(growth?'meadowBank':'forestFloor',0,0,0,growth?.943:1,0,base)
 const herd=(growth?[[1.13,.502,.776,PI+.184],[-.853,.231,.568,-.24],[-.921,1.127,.378,.103],[.32,.396,.376,-.36]]:[[.837,.166,.918,PI+.159],[-1.316,.42,.702,-.449],[-.047,-.542,.498,-.418],[1.562,.786,.427,PI+.211]]).map(([x,z,k,a],i)=>piece(i===0?'stag':'doe',x,.04,z,k,a,base))
 const title=pin('',[.043,2.69,0],base,ink)
 const step=()=>next(growth?'a':'time',growth?100:2)
 on([herd,title],step)
 on(floor,()=>next(growth?'k':'K',100))
 return {view:[.075,tilt,1],fit:1.117,hint:'点鹿群调数量或年份，点林地调 K，曲线可直接拖动',
   actions:[{name:'定位 K/2',run:()=>{
      const p=stateData
      if(!p)return
      apply(growth?{a:p.k/2}:{time:Math.log(p.K/p.start-1)/.36})
   }}],update(p,t,s){
     stateData=p
     const K=growth?p.k:p.K
     const f=x=>growth?.2*x*(1-x/K):K/(1+(K/p.start-1)*exp(-.36*x))
     const v=growth?p.a:p.time,N=growth?v:f(v),fraction=N/K
     herd.forEach((a,j)=>{a.visible=fraction>[0,.183,.489,.813][j]})
     change(title,'N ≈ '+round(N)+'  /  K = '+K,true)
     plot.update({key:K+'/'+p.start+'/'+s,lines:[f],steps:100,
        min:growth?min(0,f(1000)):0,max:growth?K*.06:K*1.073,
        yTicks:growth?(K===1000?[0,K*.025,K*.05]:[f(1000),0,K*.05]):[0,K/2,K],ref:s?(growth?0:K/2):undefined,
        footer:growth?'N 超过 K 时增长速率为负':s?'虚线标示增长最快的种群数量':'林中鹿只表示数量趋势',color:sea
      },v,[f(v)],growth?'增长速率  '+fmt(f(v),2):fmt(v,1)+' 年  ·  '+round(N)+' 只',s)
   }}
}

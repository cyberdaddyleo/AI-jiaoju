import {casework,ink,blue,sea,orange} from './cabinet.js'
import {courseLine} from './field.js'
const {PI,sin,cos,max,min,round}=Math
const row=(n,fn)=>Array.from({length:n},(_,i)=>fn(i))
const clamp=(v,a=0,b=1)=>max(a,min(b,v))

 const data=[
  ['冬冷夏雨',[-4,-1,6,15,21,25,27,26,21,14,5,-2],[3,5,9,21,34,76,188,160,51,24,8,3]],
  ['夏干冬雨',[10,11,13,16,20,25,28,28,24,20,15,11],[85,70,53,42,20,8,3,7,37,75,96,101]],
  ['全年高温多雨',[26,26,27,27,28,28,27,27,27,27,26,26],[228,165,181,178,171,149,166,182,161,193,230,241]]
 ];

export async function weatherDesk(c){
 const b=await casework(c,'weatherkit expedition')
 if(c.id==='cyclone')return cyclone(c,b)
 const {T,root,apply,next,on}=c
 const {piece,box,group,rod,ball,pin,change,segment,imageSurface,cursor}=b
 const left=-2.536,Y=.456
 const world=group(left,-.231,.015)
 const scenery=['orchards','riviera','canopy','winterVale'].map(name=>piece(name,0,.051,0,name==='canopy'?.876:.966,.092,world))
 const sun=ball(.283,0xffbd3d,1.362,2.426,-.796,world,{emissive:0xd16d14})
 const clouds=[piece('raincloud',-.744,2.07,-.728,1,0,world),piece('raincloud',.34,2.279,-.873,.68,.453,world)]
 const showers=row(25,i=>{
   const x=-1.779+((i*13)%25)/10.99,y=1.088+(i%4)*.177
   return rod([x,y,-.111],[x+.047,y+.105,-.111],.015,0x2177a8,world)
 })
 const title=pin('',[left,2.822,-.634],root,sea)
 const alt=pin('',[left,-.994,1.695],root,blue)
 const stand=group(2.281,Y,0)
 stand.rotation.x=-Math.atan(.44)
 const w=5.021,h=3.853
 const panel=imageSurface(w,h,0,0,.001,stand,1324)
 box(w-.086,h-.052,.135,0x20516c,0,0,-.081,stand)
 for(const k of [-1,1])box(.392,.064,.418,0x16445d,k*1.797,-h/2,-.107,stand)
 const l=-1.986,step=.329,x=i=>l+step*(i+.5),base=-1.372,range=2.689
 const temperature=t=>base+(t+10)*range/50
 const top=pin('',[2.283,2.741,-.728],root,ink)
 const curve=row(11,i=>rod([0,0,0],[1,0,0],.023,0xe84c1d,stand,{emissive:0x8e2e0b}))
 const points=row(12,i=>ball(.053,0xdb3a1e,x(i),0,.168,stand,{emissive:0x802505}))
 const columns=row(12,i=>box(.212,.98,.076,0x50a6d4,x(i),0,.055,stand))
 const cursorLine=box(.022,range+.094,.011,0xe89819,0,base+range/2,.11,stand)
 const select=q=>apply({i:1+Math.floor((q.x-l)/step)})
 cursor(panel.face,select)
 for(const o of [...curve,...points,...columns,cursorLine])o.raycast=()=>{}
 const climate=()=>next('k'),flip=()=>next('s'),advance=()=>next('i')
 on([world,title],climate);on([sun,clouds,alt],flip);on(top,advance)
 panel.paint(({text,rect,line})=>{
   rect(0,0,w-.007,h-.013,.107,'#ffffff')
   const red='#b23c23',marine='#0468a9'
   text('气温 / ℃',-2.287,1.646,.207,red,'left')
   text('降水量 / mm',2.279,1.646,.199,marine,'right')
   for(let j=0;j<=5;j++){
      const y=base+range*j/5
      line([l,y],[l+step*12,y],j===1?'#91afc2':'#d5e1e7',j===1?.023:.014)
      text(String(10*j-10),l-.086,y,.16,red,'right')
      text(String(50*j),l+12*step+.086,y,.154,marine,'left')
   }
   for(const alt of [l,l+12*step])line([alt,base],[alt,base+range],'#83a1ac',.019)
   for(let i=0;i<12;i++){
      text(String(i+1),x(i),base-.224,.178,ink)
      line([l+step*i,base],[l+step*i,base-.083],'#65859b')
   }
   text('月',l+12*step+.169,base-.226,.146,ink)
 })
 let previous=''
 return {view:[.008,.44,1],fit:1.066,center:[.003,.514,.002],extent:[[-4.914,-1.325,1.764],[4.883,2.987,-.724]],
   hint:'拖图选月份，左轴读红色气温曲线，右轴读蓝色降水柱。点景观换气候',
   actions:[{name:'下一月',run:advance},{name:'错开或还原半年',run:flip},{name:'切换气候',run:climate}],
   update(p,t,s){
      const [name,temp,rain]=data[p.k],j=(p.i-1+6*p.s)%12
      const value=temp[j],fall=rain[j]
      const active=p.k===0&&value<=0?3:p.k
      scenery.forEach((o,i)=>o.visible=active===i)
      clouds.forEach((o,i)=>{
         o.visible=fall>7||active===3||i===0&&fall>4
         o.material.color.setScalar(1-.42*fall/250)
         o.scale.setScalar((i?.584:.827)*(.672+fall/241*.699))
      })
      sun.visible=fall<150
      for(let k=0;k<showers.length;k++)showers[k].visible=fall>45&&k<fall/8
      cursorLine.visible=!!s;cursorLine.position.x=x(p.i-1)
      const sig=[p.k,p.s,p.i,s].join()
      if(previous===sig)return
      previous=sig
      columns.forEach((o,i)=>{
        const a=(i+6*p.s)%12,high=range*rain[a]/250,selected=s&&i===p.i-1
        o.position.y=base+high*.5;o.scale.y=high
        o.material.color.set(selected?0x086fc6:0x52b2d6)
        points[i].scale.setScalar(selected?.092:.054)
        points[i].position.y=temperature(temp[a])
        if(i)segment(curve[i-1],points[i-1].position.toArray(),points[i].position.toArray())
      })
      change(title,['温带季风','地中海气候','热带雨林'][p.k]+'  ·  '+(p.s?'错开半年':name))
      change(alt,'年较差 '+(max(...temp)-min(...temp))+' ℃   ·   全年 '+rain.reduce((a,b)=>a+b,0)+' mm',true)
      change(top,p.i+' 月   '+value+' ℃    '+fall+' mm',s)
   }}
}

function cyclone(c,b){
 const {root,T,on,apply,next}=c
 const {group,piece,mesh,ball,rod,pin,change,imageSurface,vector}=b
 const floor=piece('isobar')
 const city=imageSurface(7.25,7.25,0,.126,0,root,1252)
 city.face.rotation.x=-PI/2
 city.face.raycast=()=>{}
 city.paint(({text})=>{
    text('北',0,3.338,.282,'#343f49')
    text('南',0,-3.338,.282,'#343f49')
 })
 const pressure=row(3,i=>{
    const g=group(0,.538,0)
    const radius=.941*(i+1)
    const ring=mesh(new T.TorusGeometry(radius,.022,8,160),0xf2fffc,0,0,0,g,{emissive:0xd4f5ff,emissiveIntensity:.468})
    ring.rotation.x=PI/2
    const x=radius*.624,z=-radius*.781
    const tag=pin('',[x,.247,z],g,ink)
    on([ring,tag],()=>next('dp'))
    return {g,tag}
 })
 const hub=mesh(new T.CylinderGeometry(.469,.578,.323,64),0x016991,0,.431,0)
 const core=pin('',[-.075,.764,.173],root,ink)
 const v=vector([0,.583,0],[0,2.621,0],0xf28223,root,.06)
 const status=pin('',[-.316,2.612,-.243],root,orange)
 const paths=row(5,j=>{
   const tail=courseLine(c,b,76,root,.037,0x025570)
   const tip=vector([0,0,0],[1,0,0],0xffc249,root,.05)
   return {tail,tip}
 })
 const halo=group(0,2.292,0)
 const sky=piece('raincloud',-.237,.309,.076,.692,.232,halo)
 const sun=ball(.336,0xffb932,0,.234,0,halo,{emissive:0xbb4415})
 const legend=pin('',[0,-.481,3.852],root,ink)
 const hemisphere=()=>next('hemi'),invert=()=>next('low'),dp=()=>next('dp')
 on([floor,legend],hemisphere)
 on([v,hub,core,sky,sun,status],invert)
 on(paths.flatMap(({tail,tip})=>[tail,tip]),hemisphere)
 let previous=''
 return {view:[.084,1.461,1],center:[0,.27,.015],fit:1.079,extent:[[-3.83,-.534,3.926],[3.863,1.157,-3.814]],
   hint:'点底盘换半球，点中心换高低压，点白圈改变等压距。沿箭头观察风向',
   actions:[{name:'切换半球',run:hemisphere},{name:'切换高低压',run:invert},{name:'更改等压距',run:dp}],
   update(p,t,s){
     const low=p.low===0,ccw=p.hemi===p.low,P=low?996:1024
     hub.material.color.set(low?0x06729e:0xd26927)
     sky.visible=low;sun.visible=!low
     v.set([0,low?.661:2.314,0],[0,low?2.314:.661,0])
     change(core,(low?'低压 ':'高压 ')+P+' hPa')
     change(status,low?'辐合上升':'辐散下沉',true,[-1.261,2.524,-.216])
     pressure.forEach(({g,tag},i)=>{
       g.visible=!!s
       change(tag,String(P+(i+1)*p.dp*(low?1:-1)))
     })
     const sig=p.hemi+' '+p.low
     paths.forEach(({tail,tip},j)=>{
        function pt(f){
          const r=low?3.206-2.536*f:.67+2.536*f
          const a=j*PI*2/5+(ccw?-1:1)*f*2.283
          return [r*cos(a),.633,r*sin(a)]
        }
        if(previous!==sig)tail.rebuild(pt)
        const u=(t/4+.284+j*.207)%1
        const left=u*.834,right=left+.132
        const start=pt(left),end=pt(right)
        start[1]=end[1]=.727
        tip.set(start,end)
     })
     previous=sig
     change(legend,(p.hemi?'南半球':'北半球')+'   ·   '+(ccw?'逆时针':'顺时针')+'   ·   等压距 '+p.dp+' hPa')
   }}
}

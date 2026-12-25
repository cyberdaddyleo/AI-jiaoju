import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
export async function measurement(c,k){
 const d=await desk(c)
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script={
  101:'含量 按同样的食物质量比较两种成分的含量。|每克能量 两种营养物质的单位质量供能不同。|总量 含量乘以单位质量供能，比较两个结果。',
  103:'大油滴 先看未分散的大油滴。|小油滴 消化记录中只出现物理分散。|表面积 总体积不变，更多的小油滴有更大表面积。',
  106:'吸入气 先看吸入气中氧气所占比例。|呼出气 比较呼出气中氧气与二氧化碳的比例。|同一比例尺 两者相差多少个百分点？',
  116:'三个测量点 三次记录都在同一个月份。|第一年 用第二次读数减第一次读数。|第二年 比较相同时间段内的身高增加量。',
  120:'每百毫升 比较相同体积的饮料中的含糖量。|整瓶容量 两瓶饮料的总容量不同。|整瓶糖量 每百毫升含量乘以整瓶的份数。',
  178:'初始 两份模型液的起始 pH 相同。|同量酸 比较同样条件下的 pH 下降幅度。|缓冲能力 降幅越小，表示抵抗变化的能力越强。'
 }[k]
 return showcase(d,script,(g,i)=>{
   if(k===103){
    const n=i===0?1:i===1?2:3
    const h=2.693/n
    for(let j=0;j<n**3;j++){
     const x=(j%n-(n-1)*.5)*h,y=(floor(j/n)%n-(n-1)*.5)*h,z=(floor(j/n/n)-(n-1)*.5)*h
     ball(1/n,0xf6a512,x,y,z,g,{roughness:.114})
    }
    const a=rig(0,0,0,1,0,g)
    flag(d,g,['一滴','8 滴','27 滴'][i],0,-1.962,.395,2.09,warm)
    return {title:'乳化 · 脂肪分子本身未被切断'}
   }
   if(k===120){
    for(let s of [-1,1]){
     const x=1.317*s,n=s<0?3:2,vol=i?n:1
     disk(.592,vol*.756,sky,x,vol*.378,0,g,false,ghost(.397))
     for(let j=0;j<=vol;j++)hoop(.601,.039,steel,x,.756*j,0,false,g)
     const dots=s===-1?6:8
     for(let j=0;j<(i===1?0:vol*dots);j++)brick(.145,.145,.145,white,x+((j%4)-1.536)*.195,.186+.245*(floor((j%dots)/4))+.756*floor(j/dots),.137,.021,g)
     flag(d,g,(s<0?'甲  ':'乙  ')+(i===1?n*100+' mL':dots*vol+' g'),x,-.616,0,2.143)
    }
    return {title:['每 100 mL 的含糖量','每层代表 100 mL','每块代表 1 g 糖'][i]}
   }
   if(k===178){
    for(let t=0;t<2;t++){
     const x=(t-.5)*2.701,amt=i?[7.3,6.4][t]:7.4
     vial(x,-1.262,0,.706,2.284,.693,t===0?sky:amber,g,10)
     flag(d,g,'pH '+amt,x,1.567,.136,1.729,hi)
     flag(d,g,(t===0?'甲':'乙')+(i===2?' 下降 '+(t===0?'0.1':'1.0'):''),x,-1.783,0,1.994)
     if(i===1)vector([x,.918,.791],[x,.352,.791],orange,g,.034)
    }
    return {title:'读数对比 · 颜色仅区分两组'}
   }
   const height=k===116,air=k===106
   const amounts=height?[147,156,161]:air?(i?[16,4]:[21]):[[20,10],[17,38],[340,380]][i]
   let labels=height?['第 1 次','第 2 次','第 3 次']:air?['氧气','二氧化碳']:['糖类','脂肪']
   const X=j=>(j-(amounts.length-1)*.5)*(height?1.917:2.415)
   const Y=v=>(v-(height?140:0))/(height?21:max(...amounts))*2.699
   for(const [j,v]of amounts.entries()){
     const color=height&&i!==0&&![i-1,i].includes(j)?alloy:[blue,orange,mint][j],x=X(j),h=Y(v)
     brick(1.013,h,.52,color,x,h/2,.027,.074,g)
     flag(d,g,labels[j],x,-.531,.188,1.868)
     flag(d,g,v+(height?' cm':air?'%':[' g',' kJ/g',' kJ'][i]),x,h+.394,0,1.922,j===1?warm:hi)
   }
   if(height){
    flag(d,g,'140 cm',-3.61,.038,0,1.373)
    if(i){
     const y=Y(amounts[i-1]),x=X(i)-.876
     vector([x,y,0],[x,Y(amounts[i]),0],mint,g,.026)
     flag(d,g,i===1?'+9':'+5',x,y-.34,.218,.764)
    }
   }
   if(air&&i===2)flag(d,g,'12 个百分点',.644,2.151,0,2.786,warm)
   rod([X(0)-.964,0,.035],[X(amounts.length-1)+.964,0,.035],.026,steel,g)
   return {title:height?'同月测量 · 纵轴起点 140 cm':air?(i?'呼出气的气体组成':'吸入气中的氧气'):['每 100 g 食物','每克供能','总供能'][i]}
 },{pitch:k===103?.314:.127,yaw:k===103?.447:.12})
}

import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
import {relief,bed,section,north,hill,rough,ridge,place,flood,geoInk,cove,river,granite,meadow,sand,loam} from './relief.js'
import {showers,solar} from './atmosphere.js'
import {sphere,ll} from './sphere.js'
import {terrain} from './glassAtlas.js'
import {kit,port,dairy,wayTown,rails,road,pasture,basin,irrigate} from './locality.js'
const pages={
 23:'甲县 每个人偶代表 10 万居民。|乙县 人口相同，面积增加到甲县的两倍。|丙县 面积与甲县相同，人口是甲县两倍。',
 24:'谷地 河谷与道路影响村庄的延伸方向。|南方民居 看居住层与潮湿地面的距离。|黄土地区 看房间怎样嵌入深厚的黄土层。',
 25:'推力 失去收入促使家庭离开原住地。|拉力 就业机会吸引外来人口。|阻力 迁移成本也会影响人们的决定。',
 26:'供水上限 看最先达到资源上限的因素。|节约用水 总量不变，每人需要的水更少。|合理容量 还应考虑环境稳定和生活质量。',
 51:'社区商店 商品购买频繁，需要靠近居民。|会展中心 大型活动需要便捷的对外交通。|专科医院 服务范围广，同类机构数量较少。',
 136:'原来 比较老年人口与总人口。|人口增加 老年人口和总人口以相同比例增加。|看占比 两组年龄构成相同，数量不同。',
 137:'资源总量 条件不变，可用资源总量不变。|人均需要 为维持目标生活水平，人均需求增加。|估计规模 相同资源能支持的合理人口规模降低。',
 138:'便利店 观察住宅区和商店的距离。|医院 综合性大医院可以吸引更远的就诊者。|服务范围 比较两种设施的覆盖范围。',
 139:'原来 看城镇人口在总人口中的占比。|后来 比较分子和分母各增加了多少。|求比值 两期都以当期总人口为分母。',
 140:'居住地 从中心城区迁到邻近的郊区。|就业地 工作地点仍在中心城区。|通勤 居住空间外扩，保持与中心城区的联系。',
 141:'硬质地面 雨水不易穿过硬质铺装。|透水地面 更多雨水通过孔隙进入土壤。|同样降雨 透水面下渗增加，地面径流通常减少。',
 142:'居住层 居住层明显高于地表。|底层 看支柱之间是否有实体墙。|通风防潮 架空构造有助于空气流通与防潮。'
}
export async function communities(c,k){
 const d=await desk(c,kit)
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const script=pages[k]
 if([26,136,137,139].includes(k))return indicators(d,k,script)
 if(k===23)return showcase(d,script,(g,i)=>{
   const count=i===2?12:6,w=i===1?5.978:2.989
   bed(d,g,w,3.209)
   for(let j=0;j<count;j++){
     const rows=i===2?4:2,x=w/3*(j%3-1),z=2.587*(floor(j/3)-(rows-1)*.5)/rows
     piece('adult',x,.046,z,.796,.246,g)
   }
   flag(d,g,(count*10)+' 万人',0,1.671,-.897,2.083).rotation.x=-.433
   flag(d,g,(i===1?'6 000':'3 000')+' km²',0,-.329,2.066,2.459).rotation.x=-.517
   return {title:['甲县 · 每个人偶代表 10 万人','乙县 · 面积加倍','丙县 · 人口加倍'][i]}
 },{pitch:.597,yaw:.166})
 if(k===24||k===142)return showcase(d,script,(g,i)=>{
    if(k===24&&!i){
      const H=(x,z)=>(z<0?1.071:.283)*(1-ridge(z,1.036,.115))-.209*hill(z-.609,0,.196)+.155+.226*abs(cos(.921*x))*max(0,abs(z)-.806)
      const f=relief(d,g,H)
      f.plot(t=>[f.X(t),.623],.137,river)
      road(d,g,0,.193,.084,5.704,.245)
      for(let j=0;j<5;j++)place(d,g,f,'camp',(j-2)*1.101,-.429,.596,.063)
    }else if(k===24&&i===2){
       bed(d,g,5.769,3.328,sand)
       piece('caves',0,.056,-.271,1.259,0,g)
       piece('bushes',-2.28,.081,.967,.828,0,g)
    }else{
       bed(d,g,5.237,3.292,0xa6ba64)
       piece('stilt',0,.011,0,1.337,0,g)
       piece('palmTree',-1.933,.036,-.436,1.038,0,g)
       if(k===142&&i===0)vector([2.039,.112,.296],[2.039,1.376,.296],orange,g,.047)
       if(k===142&&i===2){
         for(let j=0;j<3;j++)vector([-2.291,.37+.303*j,.762],[2.153,.37+.303*j,.762],sky,g,.036)
       }
    }
    return {title:(k===24?['谷底 · 带状聚落','干栏式民居','窑洞 · 崖面']:['高于地面的居住层','架空层 · 支柱','通风路径示意'])[i]}
 },{pitch:k===142?.149:.644,yaw:k===142?-.364:.236})
 if(k===25||k===140)return showcase(d,script,(g,i)=>{
   const home=k===140
   wayTown(d,g,home?'road':'jobs')
   const shift=home&&!i
   vector([shift?1.711:-1.79,1.462,1.022],[i===2&&!home?-.561:shift?-1.819:1.811,1.462,1.022],!home&&!i?orange:mint,g,.055)
   if(!home&&i===2){
     box(.152,.928,.194,red,0,1.401,1.061,g)
     flag(d,g,'搬迁成本',0,2.226,1.218,2.082,warm)
   }
   if(!home&&!i){
    for(let s of [-1,1])rod([-2.232,1.424+.368*s,.392],[-1.361,1.414-.368*s,.392],.073,red,g)
   }
   if(home){
     flag(d,g,'郊区',-1.904,1.527,-.72,1.338)
     flag(d,g,'城区',1.941,2.823,0,1.219)
   }else piece('adult',i===1?.812:-.821,.041,.342,.863,0,g)
   return {title:(home?['迁居方向','通勤方向','居住在郊区，工作在中心城区']:['工厂关闭','岗位吸引','中间阻碍'])[i]}
 },{pitch:.332})
 if(k===141)return downpour(d,script)
 return showcase(d,script,(g,i)=>{
   if(k===51&&i===1){
     piece('station',0,0,0,.839,.105,g)
     piece('train',.042,.122,.975,.858,.105,g)
   }else if(k===51&&!i){
     bed(d,g,6.131,3.271)
     road(d,g,0,.029,.892,6.096)
     piece('shop',.022,.031,-.27,1.207,0,g)
     for(let s of [-1,1])piece('farmstead',s*2.118,.04,-.573,.674,0,g)
     piece('adult',-1.112,.048,.431,.787,0,g)
   }else{
     bed(d,g,6.115,4.188)
     const both=k===138&&i===2
     for(const [j,s] of (both?[-1,1]:[0]).entries()){
       const x=s*1.49,large=both?j>0:k===51||i===1
       const radius=large?both?1.417:1.889:.919
       const color=large?blue:orange
       disk(radius,.021,color,x,.018,0,g,false,ghost(.225))
       hoop(radius,.029,color,x,.051,0,false,g)
       piece(large?'clinic':'shop',x,.041,0,.794,0,g)
       if(!both||large)for(let j=0;j<6;j++){
         const t=PI*j/3,a=x+(both?1.31:2.234)*cos(t),b=1.526*sin(t)
         piece('camp',a,.036,b,.459,0,g)
       }
     }
   }
   return {title:(k===51?['社区便利店','铁路枢纽','地区医疗中心 · 服务范围']:['社区商店','综合性医院','服务范围对照 · 示意'])[i]}
 },{pitch:k===138?.796:.444,yaw:-.096})
}
function indicators(d,k,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
    if(k===26||k===137){
     const people=k===26?[4,6,3][i]:i?3:6
     const unit=k===26?[3,2,3][i]:i?4:2
     for(let j=0;j<12;j++){
       const used=j<unit*people
       const a=floor(j/unit)%2===0
       brick(.404,.651,.378,used?a?blue:mint:alloy,(j-5.5)*.453,.173,0,.061,g)
     }
     for(let j=0;j<people;j++){
       const x=(unit*(j+.5)-6)*.453
       piece('adult',x,.732,0,.792,0,g)
     }
     flag(d,g,'总资源  12 份',0,-.592,.027,2.711)
     const n=k===26&&i===2?'预留生态用量 3 份':'人均 '+unit+' 份'
     return {title:n+' · 示意'}
    }
    const old=k===136
    for(let j=0;j<2;j++){
      const a=old?[20,24][j]:[50,54][j],b=j?120:100
      const x=(j*2-1)*1.477
      const dx=i===2?2.627/b:2.627/120
      brick(1.103,a*dx,.733,blue,x,a*dx*.5,0,.046,g)
      brick(1.103,(b-a)*dx,.733,0xa4c6d3,x,(b+a)*dx*.5,0,.046,g)
      if(i===j||i===2){
       flag(d,g,i===2?dig(a/b*100)+'%':a+' / '+b,x,b*dx+.431,.068,2.063,hi)
      }
      flag(d,g,j?'后来':'原来',x,-.403,.147,1.484)
    }
    return {title:i===2?'统一为百分比':old?'人口举例 · 万人':'单位 · 万人',legend:[[old?'老年':'城镇',blue],['其余',0xa4c6d3]]}
 },{pitch:.141,yaw:.119})
}
export function downpour(d,s){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 return showcase(d,s,(g,i)=>{
   for(let t of (i===2?[0,1]:[i])){
     const base=rig(i===2?(t*2-1)*1.601:0,0,0,1,0,g)
     brick(3.081,1.393,2.217,loam,0,-.75,0,.067,base)
     for(let j=0;j<7;j++)for(let l=0;l<5;l++){
       brick(t?.361:.439,.202,.429,t?alloy:steel,.44*(j-3),0,.43*(l-2),.021,base)
     }
     showers(d,base,0,1.967,0,1.173,19)
     if(t)for(let j=0;j<6;j++)vector([.441*(j-2.5),.092,1.144],[.441*(j-2.5),-1.127,1.144],sky,base,.036)
     if(!t){
       brick(3.112,.084,2.21,river,0,.146,0,.021,base,ghost(.43))
       for(let z of [-.614,0,.614])vector([-1.272,.241,z],[1.378,.241,z],blue,base,.039)
     }
     flag(d,base,t?'透水':'硬质',0,-1.714,1.076,1.537).rotation.x=-.173
   }
   return {title:['地表径流','下渗','同一次降水 · 示意'][i]}
 },{pitch:.377,yaw:.129})
}

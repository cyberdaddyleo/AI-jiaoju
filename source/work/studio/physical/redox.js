import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {clear,cupric,acid,alkali,purple,lemon,chalk,iron,joinShape,chemistryDesk,station} from './assay.js'
import {bead,stick,molecule,formula,legend,elementColors} from './species.js'

export const cellCases=[26,27,142,143,144,145,146]
const scripts={
 26:'锌片 观察电子离开哪一片金属。|铜片 观察哪一侧得到电子。|外电路 沿着金属导线追踪电子的流动。',
 27:'阳极 连接电源正极的一端发生氧化反应。|阴极 外电源把电子送到另一电极。|能量 判断是电源带动反应，还是反应产生电流。',
 142:'锌半电池 负极附近的锌离子浓度增大。|盐桥 找出维持电中性的离子迁移方向。|另一侧 正极附近铜离子不断减少。',
 143:'电极反应 铜离子还原为铜所需电子数是多少？|转移电量 观察 0.20 mol 电子对应的铜的量。|换算质量 由物质的量和摩尔质量得到铜的质量。',
 144:'水膜 钢铁表面的水膜提供离子迁移条件。|电子转移 观察失去电子的铁及电子流动方向。|微小电池 对照金属中的电子流和水膜中的离子。',
 145:'放电 放电时右侧电极得到电子。|充电 电池中化学反应方向与放电时相反。|判别 只看待测电极的得失电子情况。',
 146:'额定容量 电池按 3000 毫安时计算。|持续用电 每过一小时消耗 500 毫安时。|比较单位 用毫安时除以毫安得到小时数。'
}
export async function redox(c,k){
 const d=await desk(c,'hardware wetlab electric atomworks analyst')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const L=chemistryDesk(d)
 if(k===146){
   piece('footplate',0,-1.115,0,[1.654,.916,1.118])
   brick(5.791,1.888,1.413,navy,0,-.053,0,.163)
   brick(.277,.81,.863,brass,2.992,-.066,0,.097)
   brick(5.491,1.553,.114,steel,0,-.04,.684,.062)
   const bars=[]
   for(let i=0;i<6;i++){
     const x=(i-2.5)*.889
     bars.push(brick(.79,1.327,.088,mint,x,-.04,.775,.036))
     fixed('500',x,-.031,.832,.729,.363,'#fff')
   }
   const caption=plaque('3000 mA·h',[0,2.184,0],hi)
   const extra=fixed('',0,1.323,0,3.771,.499,hi)
   return steps(scripts[k],i=>{
      caption.set(['3000 mA·h','500 mA × 1 h','3000 mA·h ÷ 500 mA'][i])
      extra.set(['初始电量','经过 1 小时','每格 500 mA·h'][i])
      bars.forEach((a,j)=>a.material.color.set(i===1&&j===5?steel:i===2?j%2?blue:mint:mint))
   },{view:[.262,.273,1],extent:[[0,2.674,0]]})
 }
 if(k===144){
   piece('island',0,-.936,0)
   brick(5.899,.841,1.881,steel,0,-.444,0,.061)
   brick(2.171,.864,1.89,navy,1.664,-.442,0,.071)
   const droplet=ball(1.001,0x58c1e4,0,.016,0,root,ghost(.355))
   droplet.scale.set(2.641,1.419,.873)
   fixed('铁',-1.661,-.453,1.011,.925,.37,'#fff')
   fixed('碳',1.629,-.451,1.013,.898,.37,'#fff')
   const arrow=vector([-.993,-.459,.989],[1.011,-.459,.989],orange,root,.039)
   const e=piece('electron',0,-.467,1.032,.127)
   const ox=molecule(d,'oxygen',root,{xyz:[1.463,2.027,0],size:.591})
   const ion=fixed('Fe²⁺',-1.504,.661,.081,.914,.386,oxide,root,'#fff')
   const oh=fixed('OH⁻',1.356,.68,.079,1.046,.388,hi,root,'#fff')
   const arr=vector([1.486,1.712,0],[1.392,1.044,0],blue)
   const note=plaque('水膜覆盖',[0,2.943,0],hi)
   return steps(scripts[k],i=>{
     ion.visible=arrow.visible=e.visible=i>0;arr.visible=oh.visible=i===2
     note.set(['水膜覆盖','Fe → Fe²⁺ + 2e⁻','吸氧腐蚀'][i])
   },{extent:[[0,3.442,0]],view:[.246,.228,1],tween(i,f,u){e.position.x=-.934+1.657*u}})
 }
 const electro=k===27||k===143,recharge=k===145
 const x=1.92
 piece('island',0,-.036,0)
 const caps=[]
 for(let v of [-1,1]){
   const right=v===1,a=v*x
   const vessel=L.beaker(root,a,0,0,1.019,2.102,.743,right?cupric:electro?cupric:clear,'',6)
   piece('cellCaddy',a,-.195,0,1.095)
   const electrode=brick(.512,2.417,.158,recharge?right?tan:steel:right||electro?0xb9643a:alloy,a,1.593,.058,.036)

   piece('leadClip',a,2.532,.053)
   const s=electro?right?'−':'+':right?'+':'−'
   map(s,[a+.545*v,2.541,.047],s==='+'?red:blue,.412)
   const name=recharge?right?'待测电极':'对电极':electro?right?'铜片':'铜片':right?'铜片':'锌片'
   fixed(name,a,.714,1.109,1.558,.356,textInk,root,'#f5fcff')
   caps.push(hoop(1.095,.036,orange,a,.179,0))
   wire([[a,2.979,.045],[a,3.745,.045],[v*.638,3.745,.045]],.041,s==='+'?red:navy)
 }
 if(!electro){
   const brg=[[-1.483,1.246,.341],[-1.48,2.542,.329],[-1.207,2.914,.31],[1.207,2.914,.31],[1.483,2.54,.327],[1.483,1.239,.341]]
   tube(brg,.143,sky,root,ghost(.442))
   tube(brg,.085,0x8fe2c1)
 }else{
   brick(1.948,.685,.746,0xa4d8ea,0,1.103,-.038,.071,root,ghost(.655))
   brick(.174,.764,.762,0x9abec8,0,1.102,-.038)
 }

 const meter=piece('galvanometer',0,3.737,.03,.906)
 const needle=rod([0,3.779,.202],[.193,4.089,.202],.019,red)
 const val=fixed('A',0,3.458,.214,.431,.138,'#88ffe8')
 const supply=rig(0,3.735,0)
 brick(1.51,.672,.531,navy,0,0,0,.073,supply)
 fixed(electro?'+   直流   −':'−   充电   +',0,0,.291,1.451,.373,'#fff',supply)

 const e1=piece('electron',-1.921,3.536,.167,.118)
 const e2=piece('electron',1.919,3.536,.167,.118)
 const arrows=[-1,1].map(s=>vector([-1,0,0],[1,0,0],blue,root,.032))
 const ions=rig()
 const path=vector([.996,2.333,.728],[-.846,2.333,.728],orange,ions,.036)
 fixed('阴离子',0,1.938,.254,1.415,.355,warm,ions,'#fdf9eb')
 const copper=L.granules(root,38,.286,.148,.015,0xbd6a3f,'grain');copper.position.set(1.921,.952,.162);copper.rotation.x=PI*.5
 const title=plaque('',[0,5.037,0],hi)
 let dir=1
 return steps(scripts[k],i=>{
   const charge=recharge&&i>0
   dir=charge?-1:1
   meter.visible=needle.visible=val.visible=!electro&&!charge
   supply.visible=electro||charge
   caps.forEach((o,j)=>o.visible=recharge||k===143?j===1:k===142?i===j*2:i===j)
   for(let s of [-1,1]){
     const x=1.216*s
     arrows[s<0?0:1].set([x-.419*dir,4.048,.413],[x+.419*dir,4.048,.413])
   }
   ions.visible=k===142&&i===1
   copper.visible=k===143&&i>0
   title.set(({26:['锌失电子','铜离子得电子','外电路 · 电子流向'],27:['电源正极','电源负极','直流电源供电'],142:['Zn → Zn²⁺ + 2e⁻','盐桥中的阴离子','Cu²⁺ + 2e⁻ → Cu'],143:['Cu²⁺ + 2e⁻ → Cu','0.20 mol 电子','M(Cu) = 64 g/mol'],145:['放电','充电','右侧电极失电子']})[k][i])
 },{view:[.223,.219,1],extent:[[0,5.651,0]],ms:.894,tween(i,f,u){
   e1.position.set(-1.921,max(2.937,min(3.732,3.337+dir*(u-.5)*1.072)),.236)
   e2.position.set(1.921,min(3.732,max(2.937,3.337-dir*(u-.5)*1.072)),.236)
 }})
}

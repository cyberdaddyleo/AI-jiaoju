import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
import {fitIn,showcase} from '../src/discovery.js'
import {museum,illustrate,oval,spray,flag,range} from './examine.js'
export async function zoology(c,k){
 const d=await desk(c,'wetlands bugs wildlife habitat')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const egg=o=>{const m=oval(d,o,0,.12,0,.7,.084,.421,lime);m.rotation.z=-.133
   for(let a=0;a<8;a++)oval(d,o,.37*cos(a*2.43)*sqrt(a/9),.233-.045*cos(a*2.43),.221*sin(a*2.43),.071,.101,.072,0xffeec1)}
 const eggs=o=>{for(let a=0;a<16;a++){const v=a*2.42,r=sqrt(a)*.169,x=r*cos(v),y=r*sin(v)
   ball(.152,sky,x,y,0,o,ghost(.336));ball(.092,black,x,y,.042,o)}}
 const web=o=>{const p=(i,r)=>[r*cos(i*PI/5),r*sin(i*PI/5),0]
  range(10,i=>{rod(p(i,.105),p(i,1.795),.012,steel,o);range(6,j=>rod(p(i,.333+j*.242),p(i+1,.333+j*.242),.011,0x76b3ce,o))})
  piece('spider',.024,0,.127,.538,-.361,o).rotation.x=1.41}
 const pup=o=>{piece('terrier',.21,0,0,1,.571,o)
   disk(.428,.221,red,-1.34,.111,1.26,o);hoop(.412,.043,white,-1.34,.219,1.26,false,o)
   range(12,i=>ball(.103,brass,-1.34+.247*cos(2.41*i),.225+.09*sin(i*.279),1.26+.237*sin(2.41*i),o))}
 const bees=o=>{for(let i=-2;i<=2;i++)for(let j=-1;j<=1;j++){
    const x=i*.519,y=j*.597+(i%2?.292:0)
    poly(range(6,l=>[.322*cos(l*PI/3),.322*sin(l*PI/3)]),.191,0xeb9130,x,y,0,o)
    poly(range(6,l=>[.271*cos(l*PI/3),.271*sin(l*PI/3)]),.198,(j+i)%2?0xa5541a:0xfaca54,x,y,.009,o)
    if((i+j)%3===0)oval(d,o,x,y,.106,.108,.171,.099,0xe0c29b)
  }
  for(const [x,y,s,v] of [[-1.177,.415,.532,-.608],[.708,.686,.459,.24],[.277,-.533,.501,-.323]])piece('bee',x,y,.733,s,v,o)}
 const lamp=o=>{disk(.42,.104,steel,0,.053,0,o);disk(.062,2.051,navy,0,1.036,0,o)
  ball(.363,0xffe8a1,0,2.072,0,o,{emissive:amber,emissiveIntensity:.66})
  disk(.418,.121,navy,0,2.409,0,o)
  for(let j=0;j<7;j++)piece('butterfly',(1.13+.221*sin(j))*cos(j*2.52),1.81+.887*sin(j*2.52),.336*sin(j*.65),.16+.07*(j%2),.489*j,o).rotation.z=.562*sin(j*2)}
 const A=(script,rows,opts)=>museum(d,script,rows,opts)
 if(k===43)return A('一个种 以家猫为例，观察同种个体的共同特征。|近缘种 对照同属的两种猫科动物。|共同上级 猫属和豹属又能合到哪一级？',[
  ['生物分类 · 从小到大',['cat','家猫']],['猫属 Felis',['cat','家猫'],['wildcat','丛林猫']],['猫科 Felidae',['cat','猫属 · 家猫'],['leopard','豹属 · 豹']]])
 if(k===47)return A('体节 旋转观察连续的环状体节。|腹足 观察螺旋外壳下伸出的柔软身体。|附肢 找到成对的螯足和分节的步足。',[
  ['蚯蚓 · 身体由相似环节组成',['worm']],['蜗牛 · 腹足与贝壳',['snail']],['螃蟹 · 步足和螯足',['crab']]])
 if(k===48)return A('鳞与鳍 鲫鱼的鳃藏在鳃盖下。|幼体与成体 比较蝌蚪与成蛙的呼吸和运动。|陆生 蜥蜴覆盖角质鳞片。',[
  ['鲫鱼 · 鳃盖与成对的鳍',['carp']],['变态发育',['polliwog','蝌蚪'],['frog','成蛙']],['蜥蜴 · 角质鳞片与四肢',['lizard']]])
 if(k===49)return A('企鹅 不能飞，但仍有羽毛和翼。|蝙蝠 前肢形成翼膜，体表有毛。|共性 能否凭恒定体温把两者分开？',[
  ['南极企鹅 · 前肢特化成鳍状翼',['penguin']],['蝙蝠 · 翼膜由延长的指骨支撑',['bat']],['两个类群 · 都是恒温动物',['penguin','企鹅'],['bat','蝙蝠']]])
 if(k===50)return A('蝴蝶 观察幼虫与成虫之间的蛹期。|蝗虫 若虫没有发育完全的翅。|青蛙 比较不同阶段的尾和四肢。',[
  ['蝴蝶的发育顺序',[egg,'卵',.718],['grub','幼虫',.816],['pupa','蛹',.691,0,0,.594],['butterfly','成虫',.95]],
  ['蝗虫的发育顺序',[o=>range(6,i=>oval(d,o,i*.086,i%2*.04,0,.042,.186,.042,amber)),'卵',.512],['nymph','若虫',.672,.276,-.264],['hopper','成虫']],
  ['青蛙的发育顺序',[eggs,'受精卵',.628],['polliwog','蝌蚪',.851],['frog','成蛙']]])
 if(k===51)return A('结网 初次结网前，幼蛛有过模仿吗？|铃声 小狗的反应来自过去的生活经验。|蜂群 从个体行为转向观察群体内的分工。',[
  ['蜘蛛结网 · 观察行为的来源',[web]],['小狗听到铃声跑向食盆',[pup]],['蜂巢 · 育幼与采食',[bees]]])
 if(k===77)return A('外形 先观察蝙蝠的身体结构，再按检索表分类。|脊柱 蝙蝠与鸟的体内均有脊柱。|被覆物 比较翼膜和覆盖羽毛的翼。',[
  ['检索对象 · 蝙蝠',['bat']],['第一处分支 · 有无脊柱',['bat','有脊柱'],['butterfly','无脊柱']],['第二处分支 · 有无羽毛',['bat','翼膜'],['swallow','羽翼']]])
 if(k===78)return A('水稻 双名法中，第一个词是属名。|共同部分 比较两个学名开头相同的部分。|不同部分 种加词不同，能否断定两者同种？',[
  ['水稻 · Oryza sativa',['panicle','栽培稻']],['学名中的属名',['panicle','Oryza'],['panicle','Oryza',.884,.17,-.667]],['属名相同，种加词不同',['panicle','sativa'],['panicle','rufipogon',.865,.16,-.669]]])
 if(k===81)return A('伞状体 旋转查看围绕中央轴分布的触手。|左右两侧 找出明显的头、尾、背、腹。|对比 从上方观察两种身体的对称方式。',[
  ['甲 · 水母',['medusa']],['乙 · 蜥蜴',['lizard']],['俯视比较',['medusa','甲',1,1.46,0],['lizard','乙',1,1.421,0]]])
 if(k===82)return A('表面光滑 观察圆柱形身体两端和体表。|体节 看相似的环状体节是否重复排列。|对比 细长的外形与分节是两个不同特征。',[
  ['甲 · 两端较细，体表不分节',['roundworm']],['乙 · 有环带，分节明显',['worm']],['俯看两种体表',['roundworm','甲'],['worm','乙']]])
 if(k===83)return A('三对足 旋转到腹面，观察足着生的位置。|四对足 从头胸部两侧分别数步足。|对照 蜘蛛和蝗虫的步足数有什么不同？',[
  ['甲 · 蝗虫',['hopper','',1,.824,.189]],['乙 · 蜘蛛',['spider']],['俯视比较',['hopper','甲',1,1.265,-.381],['spider','乙',1,1.264,-.456]]])
 if(k===129)return A('聚集 这些昆虫都被灯光吸引。|分工 观察工蜂取食和照顾幼虫。|组织 两群动物中，哪一群有明确分工？',[
  ['夜晚 · 昆虫趋光',[lamp]],['蜂群 · 共同育幼',[bees]],['观察组织形式',[lamp,'共同刺激'],[bees,'成员分工']]])
 return detail(d,k)
}
function detail(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const label=(g,t,x,y,z,w,col)=>flag(d,g,t,x,y,z,w,col)
 if(k===84||k===85){
   const bird=k===84
   return showcase(d,bird?'外形 持续飞行时需要充足的氧气。|肺与气囊 观察相通的气道与两类结构。|交换面 肺内空气与毛细血管接近。':'整体 呼吸时水从口流进，从鳃盖后缘流出。|鳃丝 鳃弓两侧排列着细长的鳃丝。|氧的方向 比较水和血液中氧浓度的差异。',(g,i)=>{
    if(!i){
      illustrate(d,g,bird?'swallow':'carp',0,.124,0,5.019,3.66)
      if(!bird)vector([-3.467,-.274,1.11],[-2.41,-.202,1.11],sky,g,.043)
      return {title:bird?'燕 · 翼与尾羽':'鲫鱼 · 从口到鳃盖后缘'}
    }
    if(i===1&&bird){
      rod([0,2.282,0],[0,.523,0],.166,0xebaa95,g)
      for(let q=0;q<10;q++)hoop(.166,.026,0xf6e2cb,0,.761+.15*q,0,false,g)
      for(let s of [-1,1]){
       tube([[0,.641,0],[s*.627,.218,0],[s*.877,-.857,0],[s*1.246,-1.412,0]],.103,0xd98976,g)
       for(const [u,v,rx,ry] of [[.726,.981,.566,.414],[1.68,.361,.546,.681],[1.719,-.692,.481,.473],[1.152,-1.485,.584,.593]]){
         rod([s*.773,min(.241,v),0],[s*u,v,0],.094,sky,g)
         oval(d,g,s*u,v,0,rx,ry,.356,sky,ghost(.722))
       }
       oval(d,g,s*.813,-.283,.268,.458,.767,.381,red).rotation.z=-s*.149
       for(let a=-2;a<=2;a++)tube([[s*.542,.319,.642],[s*(.896+.088*a),-.082,.666],[s*(.859+.088*a),-.772,.593]],.017,0xffc4a0,g)
      }
      return {title:'呼吸结构示意',legend:[['气囊',sky],['肺',red]]}
    }
    if(i===1){
     const u=t=>[-.786-.725*cos(t),1.939*sin(t),0]
     tube(range(16,j=>u(-1.41+j*.19)),.182,0xe6b17d,g)
     range(27,j=>{
      const t=-1.387+.104*j,p=u(t),l=2.864-.69*t*t
      for(const s of [-1,1]){
       const f=(t*.132+.064)*l
       rod(p,[p[0]+l,p[1]+f,s*.466],.069,s<0?0xd44845:0xec6a64,g)
      }
     })
     for(const a of [-1,0,1])vector([-2.822,1.329*a,.796],[-1.774,1.329*a,1.082],sky,g,.046)
     return {title:'一片鳃 · 鳃弓与鳃丝',legend:[['水流',sky]]}
    }
    const va=[[-2.84,-.52,0],[-1.319,-.674,.084],[.966,-.566,.114],[2.858,-.56,.13]]
    tube(va,.412,0xd07b73,g,ghost(.438))
    range(14,j=>{const x=-2.66+.414*j
       oval(d,g,x,-.555-.095*sin(j*.251),.111,.22,.124,.261,j>6?red:0xa43f46).rotation.z=.281*sin(j*2)})
    for(let j=0;j<32;j++)ball(.103,blue,2.673*cos(2.405*j),1.041+.456*sin(j*6.07),.243*cos(j*1.391),g)
    for(let j=-2;j<=2;j++)vector([j*.952,.406,.223],[j*.952,-.363,.353],blue,g,.029)
    brick(5.991,.093,.92,0xf5b490,0,.12,0,.045,g)
    label(g,'毛细血管',0,-1.28,.033,1.777,oxide)
    return {title:bird?'肺内气体交换 · 局部放大':'鳃丝内外 · 局部放大',legend:[[bird?'空气中的氧':'水中的氧',blue],['红细胞',red]]}
   })
 }
 if(k===88||k===89){
   const sym=k===89
   return showcase(d,sym?'地衣 岩石表面的一片地衣。|藻细胞 藻类通过光合作用提供有机物。|菌丝 真菌形成保护层并帮助保水。':'倒木 蘑菇吸收的有机物来自哪里？|菌丝 伸入木材的菌丝参与分解。|去向 物质分解后能重新参与循环。',(g,i)=>{
    if(!sym){
      const o=rig(0,0,0,1,-.268,g);o.rotation.x=.327
      if(!i)piece('log',0,0,0,1,0,o)
      else{
       brick(3.351,.984,1.528,tan,0,.517,0,.16,o)
       range(24,j=>{const x=1.518*sin(1.71*j)
        tube([[.244*cos(j),1.026,0],[.586*x,.878,.756],[.931*x,.571,.797],[x,.182+.175*sin(j*3.72),.817]],.012,0xfff1d0,o)})
      }
      piece('fungi',0,.986,0,1,0,o)
      if(i===2)for(let a=-1;a<=1;a++){
       vector([.693*a,-.093,.02],[1.211*a,-.513,.064],mint,o,.018)
       for(let j=0;j<4;j++)ball(.051,lime,1.211*a+.099*sin(j*2),-.684+.115*cos(j*2),.01,o)
      }
      return {title:['倒木上的蘑菇','菌丝 · 剖开一段木材','分解产生无机物'][i]}
    }
    if(i===0){
      const rock=mesh(new T.DodecahedronGeometry(1.265,1),steel,0,-.091,0,g,{flatShading:true});rock.scale.set(1.593,.698,.92)
      range(131,a=>{const u=sqrt(a/133),t=a*2.4
       oval(d,g,u*1.726*cos(t),.859*cos(1.027*u)-.036,.947*u*sin(t),.145+.04*sin(a),.053,.186,[0xccbb38,0x879e4a,0xa7bc35][a%3])})
      g.rotation.x=.421
    }else{
     for(let j=0;j<26;j++){
      const q=j%2?1:-1
      tube(range(10,n=>[-2.61+n*.579,q*(.877+.137*sin(j+n)*cos(j))+.082*cos(j*2),.385*cos(1.24*j+n*.554)]),.059,i===2?tan:0xd9aa67,g)
     }
     for(let n=0;n<11;n++){
       const x=-2.41+n*.479,y=.21*sin(n*2.71)
       ball(.286,lime,x,y,0,g);ball(.177,0x237642,x,y,.153,g)
       tube([[x-.173,.864,.116],[x-.133,.425,.224],[x+.187,.053,.266],[x+.014,-.828,.156]],.038,0xffd79a,g)
       if(i===2)ball(.059,blue,x+.014,.633,.34,g)
     }
    }
    return {title:['岩石表面 · 地衣','光合作用的伙伴','菌丝网络中的水分'][i],legend:i?[['藻类',lime],['真菌',tan]]:[]}
   })
 }
 return field(d,k)
}

function field(d,k){
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 if(k===128){
  return showcase(d,'地上部分 观察分枝上狭小的叶片。|地下部分 根系延伸较远，扩大吸收范围。|蒸腾面 大小叶片的蒸腾总面积不同。',(g,i)=>{
    const o=rig(0,0,0,1,-.202,g);o.rotation.x=.186
    if(i<2){
     brick(3.265,i?1.299:.183,1.98,0xbf8050,0,i?-.659:-.124,0,.127,o)
     brick(3.346,.103,2.046,0xe6b363,0,-.034,0,.053,o)
     piece('drybush',0,0,.208,1.12,.581,o)
     if(!i){
      for(let j=0;j<8;j++){
       const x=1.314*sin(2.417*j)
       oval(d,o,x,.074,.835*sin(.873*j),.181,.126,.125,0xbd8445)
      }
     }else{
      const r=rig(0,0,1.047,1,0,o)
      rod([0,0,0],[0,-1.226,0],.045,0xffdd9b,r)
      for(let j=-5;j<6;j++)tube([[0,-.112,0],[j*.13,-.461,.026],[j*.185,-.637,.017],[j*.296,-1.114+.162*sin(j*2.41),0]],.016,0xffe3aa,r)
     }
    }else{
     for(let s of [-1,1]){
      const x=1.351*s
      oval(d,o,x,0,0,s===1?.289:1.117,1.177,.124,lime).rotation.z=.339*s
      rod([x+.473*s,-1.387,.139],[x-.353*s,1.071,.138],.032,0xffefae,o)
      range(s>0?1:6,j=>{const t=s>0?0:j*.305-.846;vector([x+t,.912-.319*t*t,.129],[x+t,1.62-.319*t*t,.156],blue,o,.031)})
      labelHere(d,o,'叶片'+(s===1?'较小':'较大'),x,-1.612,.013)
     }
    }
    return {title:['旱生植物 · 小叶片','侧面剖视 · 发达根系','条件相同，比较蒸腾面积'][i]}
  })
 }
 if(k===175)return showcase(d,'原种群 观察同一个种群中的多个个体。|地理阻隔 山谷将种群分开，减少彼此联系。|再次接触 看两个种群能否产生可育后代。',(g,i)=>{
   const t=rig(0,0,0,1,.048,g);t.rotation.x=.273
   for(let s of [-1,1]){
    let x=s*(i?1.994:1.36)
    brick(2.713,.634,2.194,tan,x,-.333,0,.204,t)
    brick(2.769,.202,2.243,0x94b535,x,.028,0,.106,t)
    piece('fir',x+s*.621,.091,-.549,1.084,.742,t)
    spray(d,t,x,.076,.701,.687)
    piece('swallow',i===2?.656*s:x-.421*s,i===2?2.148:1.407,.884,.566,s===-1?2.639:.484,t)
    piece('swallow',x+.27*s,.901,.21,.27,3.121-s*.14,t)
   }
   if(i)brick(1.891,.104,2.213,sky,0,-.563,0,.047,t)
   if(i===1)for(let s of [-1,1])vector([s*.144,1.261,.538],[s*.801,1.261,.538],orange,t,.033)
   if(i===2)hoop(1.383,.044,amber,0,2.16,.217,true,t).scale.y=.575
   return {title:['相同的生活区域','山谷两侧 · 地理隔离','观察交配与后代育性'][i]}
 })
 return showcase(d,'花管 观察细长的花冠筒与底部的花蜜。|口器 观察昆虫头前方伸出的长口器。|相互影响 花管与口器的长度如何互相影响？',(g,i)=>{
  const o=rig(0,0,0,1,-.108,g);o.rotation.x=.243
  if(i!==1){
   rod([-1.29,-1.629,0],[-1.076,-.87,0],.064,mint,o)
   oval(d,o,-1.401,-1.199,0,.208,.524,.107,lime).rotation.z=.711
   const h=rig(-1.011,-.882,0,1,0,o);h.rotation.z=-.619
   disk(.243,1.416,red,0,.692,0,h,false,ghost(.424))
   range(6,j=>{const a=j*PI/3
    const p=rig(.242*cos(a),1.467,.242*sin(a),1,-a,h)
    oval(d,p,.189,.212,0,.523,.132,.254,j%2?red:pink).rotation.z=.53
   })
   ball(.161,amber,0,.213,0,h)
   if(i===0)vector([-.416,-.892,.342],[-1.027,-.722,.249],orange,o,.027)
  }
  if(i)piece('bee',i===1?0:1.063,.117,0,1,0,o)
  if(i===2)rod([-.601,.39,0],[-.914,-.659,0],.036,0x753621,o)
  return {title:['长花管 · 蜜在深处','传粉昆虫 · 长口器','相互选择 · 示意模型'][i]}
 })
}
function labelHere(d,o,txt,x,y,z){flag(d,o,txt,x,y,z,1.457,wet)}

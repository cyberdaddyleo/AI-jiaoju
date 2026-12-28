import {casework,chart,ink,blue,orange,sea,fmt} from './cabinet.js'
const {sin,cos,PI,min,max,round,ceil,sqrt}=Math
export async function sprouts(c,instanceParts){
 const {T,id,m,root,on,apply,next}=c
 const b=await casework(c,'botany fieldMeter'),{piece,pin,change,add,group,vector,series,imageSurface}=b
 const seed=add(await c.load('seed.glb'))
 const roots=seed.getObjectByName('Radicle'),shoot=seed.getObjectByName('Shoot'),pod=seed.getObjectByName('SeedPod')
 instanceParts(T,roots)
 const leaves=[seed.getObjectByName('Leaf-1'),seed.getObjectByName('Leaf1')]
 if(id==='seedling'){
   const soil=piece('rootWindow',0,0,0),coat=piece('beanCoat',0,.257,.016,1.043,-.452)
   const anchor=pin('种子',[.7,.558,.121],root,orange)
   const probes=[pin('根',[-.389,-.701,.271]),pin('芽',[.408,1.617,.222]),pin('子叶',[-.488,.672,.332],root,orange)]
   seed.position.set(0,.82,.016)
   const explain=['胚根最早突破种皮，随后形成根系。','胚芽发育成茎和叶。','子叶储存的有机物在萌发初期为胚提供养分。']
   const progress=()=>next('phase')
   on(soil,progress)
   const phase=['选择萌发阶段','phase']
   c.identify([anchor,coat],'种子','条件适宜时，种子吸收水分，种皮逐渐裂开，胚开始生长。',null,phase)
   for(const [i,part] of [roots,shoot,pod].entries()){
     c.identify([probes[i],part],()=>probes[i].element.textContent,explain[i],()=>apply({part:i}),phase)
   }
   return {view:[.367,.326,1],extent:[[-1.81,-1.28,-1.736],[1.691,2.473,.231]],center:[0,.428,-.237],fit:1.133,
    actions:[{name:'下一阶段',run:progress}],hint:'点植株追踪结构 · 点土壤切换阶段',update(p,t,s){
      const k=p.phase
      coat.visible=k===0;seed.visible=k>0;roots.visible=k>0;shoot.visible=k>1
      seed.position.y=[.82,.852,.974,1.141][k]
      roots.scale.setScalar([0,.571,1.091,1.389][k])
      pod.scale.setScalar([1,1,.798,.496][k]);pod.position.y=-.72*(1-pod.scale.y)
      shoot.scale.setScalar(k===2?.464:1);shoot.position.y=-.61
      leaves.forEach((o,i)=>{o.scale.setScalar(k<3?.36:1);o.rotation.z=(i?1:-1)*(k<3?.694:0)})
      change(anchor,k===1?'种皮裂开':'种子',s&&k===0)
      change(probes[0],k===1?'胚根':'根',s&&k>0,[-.419,k===1?-.295:-.638,.243])
      change(probes[1],k===2?'胚芽':'茎和叶',s&&k>1,[.441,k===2?1.221:2.206,.265])
      change(probes[2],'子叶',s&&k>0,[-.749,k===1?.452:.531,.184])
      for(const [i,o] of [roots,shoot,pod].entries()){
         o.traverse(a=>{if(a.isMesh)a.material.emissive.set(i===p.part?'#633a15':'#000000')})
         probes[i].element?.classList.toggle('activeSpecimen',i===p.part)
      }
    }}
 }
 if(id==='seedRate'){
    const tray=group(-1.32,0,0)
    const rows=Array.from({length:10},(_,i)=>piece('trial',0,0,(i-4.5)*.461,1,0,tray))
    const good=series('sprouted',100,tray),bad=series('dormant',100,tray)
    const label=pin('',[0,.385,-2.521],tray,sea),fail=pin('',[0,.289,2.524],tray,orange)
    seed.position.set(2.426,.524,.146);seed.scale.setScalar(1.135);seed.rotation.z=-.861
    const big=pin('萌发样本',[2.233,.189,1.812])
    const changeBad=p=>apply({a:min(20,p.a+1)})
    on([rows,label],()=>next('k',5));on([good,seed,big],changeBad)
    on([bad,fail],p=>apply({a:max(0,p.a-1)}))
    return {view:[.012,1.251,1],fit:1.125,center:[.122,.25,0],extent:[[-3.72,-.38,-2.281],[3.894,1.402,2.469]],
    hint:'点萌发粒改为未萌发，点棕色种子恢复，点托盘增加样本',actions:[{name:'增加 5 粒',run:()=>next('k',5)}],update(p,t,s){
       const n=ceil(p.k/10)
       rows.forEach((o,i)=>{o.visible=i<n;o.position.z=(i-(n-1)/2)*.461})
       good.count=bad.count=0
       for(let i=0;i<p.k;i++){
         const x=(i%10-4.5)*.416,z=(Math.floor(i/10)-(n-1)/2)*.461
         const viable=i<p.k-p.a
         ;(viable?good:bad).addPart(x,.108,z,1,.49*sin(i*3.96))
       }
       good.build();bad.build()
       change(label,'供试 '+p.k+' 粒  ·  萌发 '+(p.k-p.a)+' 粒',s,[0,.389,-n*.23-.369])
       change(fail,'未萌发 '+p.a+' 粒',s,[0,.147,n*.23+.312])
       change(big,'发芽率 '+fmt(100*(p.k-p.a)/p.k,1)+'%',true)
       seed.visible=p.a!==p.k
    }}
 }
 const basic=id==='leafCarbon',key=basic?'light':'a'
 const pot=piece('planter',-1.934,-.206,-.076,1.172)
 seed.position.set(-1.934,1.691,-.082);roots.visible=pod.visible=false
 const lamp=piece('sun',-3.612,3.367,-.143,1.057)
 const ray=vector([-3.361,2.935,-.112],[-2.935,2.491,-.053],0xeaa126,root,.043)
 const arrow=vector([-.234,1.589,.116],[-.779,1.945,.088],0x0c9c81,root,.039)
 const tag=pin('光照',[-3.65,4.216,0],root,orange),exchange=pin('',[-.497,1.154,.011],root,sea)
 const react=()=>next(key,10)
 on([pot,seed,lamp,tag,ray],react)
 on([arrow,exchange],()=>next(basic?'resp':'k',1))
 const plot=chart(c,b,{x:2.768,y:1.651,w:4.382,h:3.43,tilt:.244,title:'净光合速率',unit:'相对光强',intervals:5,select:value=>apply({[key]:value})})
 let point
 return {view:[.049,.237,1],fit:1.094,hint:'点叶片调光强，点气体流向调呼吸速率，曲线可拖动',
  actions:[{name:'光补偿点',run:()=>{
     if(point!=null)apply({[key]:point},'取滑块最接近补偿点的光强，实际读数受刻度间隔影响。')
  }}],
  update(p,t,s){
    const cap=basic?p.cap:24,k=basic?25:20,resp=basic?p.resp:p.k,L=p[key]
    const total=l=>cap*l/(k+l),net=l=>total(l)-resp
    const v=net(L)
    point=resp*k/(cap-resp)
    lamp.material.color.setScalar(.249+L*.0104)
    ray.visible=L>0
    if(v>0)arrow.set([.136,1.462,.116],[-.793,1.967,.129])
    else arrow.set([-.795,1.952,.129],[.126,1.476,.116])
    arrow.visible=Math.abs(v)>.001
    arrow.children.forEach(o=>o.material.color.set(v>0?0x047f6b:0xeb852d))
    change(tag,'光强 '+L+(basic?'%':''),s)
    change(exchange,Math.abs(v)<.001?'CO₂ 进出平衡':v>0?'净吸收 CO₂':'净释放 CO₂',s)
    plot.update({key:cap+' '+resp+' '+s,min:-resp-1,max:Math.ceil(total(100)),yTicks:[-resp,0,Math.ceil(total(100))],
      lines:s?[net,total]:[net],legend:s?['净光合','总光合']:null,ref:0,
      footer:'光补偿点 ≈ '+fmt(point,1)},L,s?[v,total(L)]:[v],'净光合速率  '+fmt(v,2),true)
  }}
}


// The trays count individuals, while the lower strip counts allele copies.
export async function heredity(c){
 const {T,id,root,on,apply,next}=c
 const b=await casework(c,'botany fieldMeter')
 const {piece,pin,change,group,ball,series,box,rod,segment,cursor,imageSurface}=b
 if(id==='alleles'){
   const trays=['AA','Aa','aa'].map((key,i)=>{
      const x=(i-1)*2.128
      const rack=piece('alleleRack',x)
      const beads=[series('pair'+key[0]+'L',20),series('pair'+key[1]+'R',20)]
      const tag=pin(key,[x,.203,-1.967],root,i===0?sea:i===1?ink:orange)
      const add=()=>next(key,1)
      on([rack,tag],add)
      on(beads,p=>apply({[key]:p[key]-1}))
      return {key,rack,beads,tag,x}
   })
   const dial=group(0,.008,2.142)
   dial.rotation.x=-1.212
   const {face,paint}=imageSurface(6.03,.723,0,0,0,dial,1320)
   const reset=()=>apply({AA:5,Aa:10,aa:5})
   on(face,reset)
   return {view:[.023,1.632,1],fit:1.096,hint:'点空位增加个体，点配对珠减少，点下方比例条恢复等频',
    actions:[{name:'A 和 a 各半',run:reset}],
    update(p,t,s){
      const n=(p.AA+p.Aa+p.aa)*2,copies=2*p.AA+p.Aa,f=copies/n
      for(const {tag,key,beads,x} of trays){
        change(tag,key+'   × '+p[key],true)
        beads.forEach(o=>{
          o.count=0
          for(let j=0;j<p[key];j++)o.addPart(x+(j%4-1.5)*.419,.071,(Math.floor(j/4)-2)*.494-.016)
          o.build()
        })
      }
      paint(({rect,text})=>{
        rect(0,0,6.03,.717,.122,'#183a4b')
        text('A    '+copies+' / '+n+(s?'  ·  '+fmt(f*100,1)+'%':''),-2.833,.119,.224,'#b7ffec','left')
        text('a    '+(n-copies)+' / '+n+(s?'  ·  '+fmt(100*(1-f),1)+'%':''),2.833,.119,.224,'#ffe2b8','right')
        rect(0,-.164,5.683,.139,.065,'#ffab46')
        rect(5.683*(f-1)/2,-.164,5.683*f,.139,.053,'#29d8b3')
      })
    }}
 }
 const cross=id==='heterozygote',loop=id==='feedbackLoop'
 const plot=chart(c,b,{x:2.392,y:1.105,w:4.252,h:3.772,tilt:.212,color:cross?blue:sea,
   maxX:cross?100:loop?10:20,intervals:cross||loop?5:4,
   title:cross?'Aa 期望个体数':loop?'剩余偏差':'反应初速',unit:cross?'A 频率 / %':loop?'轮次':'底物浓度',
   select:v=>apply({a:v})})
 const stage=group(-2.071,1.212,.026)
 if(cross){
    stage.rotation.x=-.205
    const d=3.556
    const {face,paint}=imageSurface(4.074,4.081,0,0,.188,stage)
    const xy=(pt)=>apply({a:100*((pt.x-.137)/d+.5)})
    cursor(face,xy)
    box(3.69,3.69,.263,0x275067,.137,-.119,-.048,stage)
    const squares=['#10b496','#5394da','#5394da','#ffa338'].map(col=>{
      const tile=piece('slidingTile',0,0,.157,1,0,stage)
      tile.material.color.set(col)
      tile.raycast=()=>{}
      return tile
    })
    const joint=piece('tileKnuckle',0,0,.204,1,0,stage)
    Object.assign(joint.userData,{pick:face.userData.pick,drag:face.userData.drag,cursor:face.userData.cursor})
    for(const sign of [-1,1]){
      const clip=piece('boardClip',.137+sign*1.21,-1.953,.215,1,0,stage)
      on(clip,()=>next('k',100))
    }
    const label=pin('配子组合',[.137,2.334,.11],stage,ink)
    const peak=()=>apply({a:50})
    on(label,peak)
    return {view:[.028,.212,1],fit:1.097,hint:'拖动黄钮调节频率，蓝色两格合计为 Aa 比例。点下方卡扣换样本数',
      actions:[{name:'杂合子比例最高',run:peak}],update(p,t,s){
       const f=p.a/100,w=[d*f,d*(1-f)],g=[f,1-f]
       const pct=x=>fmt(x*100,1)+'%'
       change(label,'配子  A '+p.a+'%   ·   a '+(100-p.a)+'%',true)
       const left=-d/2+.137,top=d/2-.119
       joint.position.x=left+w[0];joint.position.y=top-w[0]
       joint.scale.setScalar(.751+.241*Math.min(w[0],w[1],1))
       paint(({rect,text,line})=>{
         for(let j=0;j<2;j++){
           const cy=top-(j?w[0]:0)-w[j]/2
           if(w[j]>.195)text(j?'a':'A',left-.232,cy,.268,ink)
           for(let k=0;k<2;k++){
             const i=j*2+k,center=left+(k?w[0]:0)+w[k]/2,o=squares[i]
             o.visible=w[j]>.008&&w[k]>.008
             o.position.x=center;o.position.y=cy
             o.scale.x=max(.012,w[k]-.013);o.scale.y=max(.012,w[j]-.013)
             if(!j&&w[k]>.195)text(k?'a':'A',center,top+.232,.266,ink)
             if(min(w[k],w[j])<.361)continue
             const big=min(w[j],w[k])>.686
             const gene=['AA','Aa','Aa','aa'][i]
             text(gene,center,cy+(big&&s?.163:0),big?.329:.226,'#fff','center',710)
             if(big&&s)text(pct(g[j]*g[k]),center,cy-.177,.229,'#fff','center',550,w[k]-.054)
           }
         }
         if(f>0&&f<1){
           line([left+w[0],top],[left+w[0],top-d],'#e3faff',.028)
           line([left,top-w[0]],[left+d,top-w[0]],'#e3faff',.028)
         }
       })
       const fn=x=>p.k*2*x*(100-x)/10000
       plot.update({key:p.k,max:p.k/2,lines:[fn],footer:'子代 '+p.k+' 个 · 峰值 '+(p.k/2)},p.a,[fn(p.a)],'Aa  '+fmt(fn(p.a))+'  ·  '+pct(2*f*(1-f)),s)
      }}
 }
 if(loop){
   stage.scale.setScalar(1.268);stage.rotation.x=-.178
   const dial=piece('meterFace',0,0,0,1,0,stage)
   const needle=rod([0,0,.119],[0,1,.119],.034,0xd64b34,stage)
   const {face,paint}=imageSurface(2.426,2.492,0,0,.093,stage,860)
   face.raycast=()=>{}
   const first=()=>apply({a:0})
   const caption=pin('',[0,1.722,.216],stage)
   on([dial,needle],()=>next('a'))
   on(caption,()=>next('k'))
   const angle=y=>(1.265-1.53*y/10)*PI
   return {view:[.028,.198,1],fit:1.127,hint:'点表盘推进一轮，点上方纠偏比例改变反馈强度，拖动曲线选轮次',actions:[{name:'初始偏差',run:first}],update(p,t,s){
     change(caption,'每轮纠偏 '+p.k+'%',true)
     const fn=x=>10*(1-p.k/100)**x,y=fn(p.a),u=angle(y)
     segment(needle,[0,0,.127],[1.093*cos(u),1.093*sin(u),.127])
     paint(({rect,text})=>{
        for(let i=0;i<=10;i++){
           const a=angle(i)
           text(String(i),.946*cos(a),.946*sin(a),.147,i>5?orange:sea)
        }
        rect(0,-.78,1.041,.389,.075,'#14324a')
        text('第 '+p.a+' 轮',0,-.777,.175,'#eefffe')
        text('偏差',0,-.413,.14,ink)
     })
     const label=y<.001?'< 0.001':fmt(y,3)
     plot.update({key:p.k,max:10,lines:[fn],steps:10,discrete:true,footer:'目标偏差为 0'},p.a,[y],'剩余偏差  '+label,s)
   }}
 }
 stage.scale.setScalar(1.08)
 const enzyme=piece('folded',0,-.385,0,1,0,stage)
 const site=piece('substrate',0,.586,0,1,0,stage)
 const ambient=series('substrate',20,stage)
 const top=pin('底物',[.329,2.405,.172],stage,orange)
 const marker=pin('活性部位',[-1.591,1.393,0],stage)
 const guide=rod([-1.426,1.235,.019],[-.343,.229,.512],.011,0x1d7591,stage)
 const bottom=pin('酶',[.01,-1.764,.614],stage)
 const half=p=>apply({a:p.k})
 let cached
 on([enzyme,bottom],()=>next('k'))
 on([site,marker,guide],half)
 on([ambient,top],()=>next('a',2))
 return {view:[.042,.332,1],fit:1.155,hint:'点酶改变半饱和常数，点黄色底物增加浓度，曲线可拖动',actions:[{name:'半最大初速',run:()=>half(cached)}],update(p,t,s){
   cached=p
   const fn=x=>12*x/(p.k+x)
   const v=fn(p.a)
   change(top,'底物浓度  '+p.a,true)
   change(bottom,'酶  ·  K = '+p.k,s)
   change(marker,'活性部位',s);guide.visible=s
   site.visible=p.a>0
   site.position.y=.548+(1-v/12)*.506
   ambient.count=0
   for(let j=1;j<ceil(p.a);j++)ambient.addPart(.741*(j%5-1.456)+.133*sin(j*2.38),1.00+Math.floor(j/5)*.271+.103*sin(j*1.68),.796*cos(j*3.74),.392+.049*sin(j),j*1.34)
   ambient.build()
   plot.update({key:p.k,max:12,lines:[fn],ref:6,footer:'最大初速 12  ·  半最大初速 6'},p.a,[v],'初速  '+fmt(v),s)
 }}
}

export async function energy(c){
 const {T,id,root,on,apply,next}=c,pyramid=id==='pyramid'
 const b=await casework(c,'botany fieldMeter'),{piece,group,box,mesh,pin,change,rod,vector,imageSurface,cursor}=b
 const layers=pyramid?4:6
 const key=pyramid?'level':'a'
 const rate=pyramid?'r':'k'
 const choose=i=>apply({[key]:pyramid?i:i+1})
 const advance=()=>next(key),more=()=>next(rate)
 const models=pyramid?await c.load('meadow.glb'):null
 const colors=['#217452','#629935','#a47a1b','#bd5426','#c14641','#914968']
 const names=['草','蝗虫','蛙','蛇']
 const tiers=Array.from({length:layers},(_,i)=>{
    const w=pyramid?5.786-i*1.063:5.063-i*.639
    const g=group(pyramid?-.062:-1.726,i*(pyramid?1.184:.658),0)
    const display=group(0,0,0,g)
    const deck=piece('foodShelf',0,0,0,[w/4.331,pyramid?1:1.153,.627],0,display)
    const paintCol=colors[i]
    if(pyramid){
        const prototype=models.getObjectByName('node'+i)
        const s=[.556,.494,.688,.638][i]
        const count=[5,3,2,1][i]
        for(let m=0;m<count;m++){
           const animal=prototype.clone()
           display.add(animal)
           animal.rotation.y=-.31+.127*sin(m*1.718)
           animal.scale.setScalar(s*(1-.1*sin(m*1.589)))
           animal.position.set(0,0,0)
           animal.updateWorldMatrix(true,true)
           animal.position.set((m-(count-1)/2)*w/(count+.366),.066-(new T.Box3().setFromObject(animal).min.y-g.position.y),.068*sin(m*2.56))
        }
        if(i>0)for(let dir of [-1,1])rod([dir*(w/2-.08),-1.13,-.374],[dir*(w/2-.08),-.246,-.374],.059,0x8dabb8,g)
    }else{
        const tray=mesh(new T.CylinderGeometry((w-.508)*.706,w*.706,.499,4).rotateY(PI/4),paintCol,0,.228,0,display)
        tray.scale.z=1.11/w
    }
    const label=pin('',pyramid?[w*.5+.429,.426,.427]:[-w*.5-.632,.112,.337],g,paintCol)
    const nmTag=pyramid?pin(names[i],[-w*.5-.454,.311,.477],g,sea):null
    const amount=imageSurface(pyramid?w-.222:w-.282,pyramid?.257:.423,0,pyramid?-.097:.198,pyramid?.624:.603,display,968)
    amount.face.rotation.x=-.129
    const select=()=>choose(i)
    on([display,label,nmTag],select)
    return {g,w,display,deck,label,nmTag,amount}
 })
 const pointer=vector([0,0,1],[.357,0,1],'#e88918',root,.039)
 on(pointer,advance)
 const knob=pin('',[0,-.824,.509],root,ink)
 on(knob,more)
 let board=null
 if(!pyramid){
    const front=group(2.917,1.469,.081)
    front.rotation.x=-.182
    piece('alleleRack',0,0,.153,[1.876,1.19,1.061],0,front).rotation.x=PI/2
    const {face,paint}=imageSurface(3.44,3.85,0,0,.276,front)
    board=paint
    on([front,face],more)
 }
 return {view:[.062,pyramid?.159:.191,1],fit:1.207,extent:pyramid?[[-3.954,-.815,.045],[3.931,4.46,.172]]:[[-4.53,-.762,.02],[4.764,4.041,.147]],
   hint:pyramid?'点生物或层板查看同化量，点效率切换数值。层板宽度只示意层级':'点任意层查看能量，点百格盘改变传递效率。层宽只示意层级',
   actions:[{name:'下一营养级',run:advance},{name:'提高效率',run:more}],
   update(p,t,s){
      const n=pyramid?p.level:p.a-1,r=p[rate],first=pyramid?p.first:1000
      const value=i=>Number((first*(r/100)**i).toPrecision(5))
      tiers.forEach(({g,w,display,deck,amount,label,nmTag},i)=>{
        const selected=n===i
        display.position.z=selected?.281:.007
        deck.material.emissive.set(selected?'#674315':'#000000')
        const name='第 '+(i+1)+' 级'
        if(nmTag)change(nmTag,names[i],s)
        change(label,name,selected||s)
        amount.paint(({rect,text})=>{
           const ww=w-(pyramid?.222:.282),h=pyramid?.254:.419
           rect(0,0,ww,h,.047,selected?'#ffe6a4':colors[i])
           text(String(value(i))+(pyramid?' kJ':''),0,-.004,pyramid?.201:.25,selected?'#7d3c10':'#ffffff','center',660,ww-.074)
        })
      })
      const tgt=tiers[n],xx=(pyramid?1:-1)*(tgt.w/2+.064)+tgt.g.position.x,y=tgt.g.position.y+(pyramid?-.071:.167)
      pointer.set([xx+(pyramid?.489:-.292),y,1.124],[xx,y,1.124])
      change(knob,'传递效率 '+r+'%   ·   传递 '+n+' 次',true,[pyramid?0:-1.673,-.776,.595])
      if(board)board(({ctx,text,rect})=>{
        rect(0,0,3.413,3.813,.156,'#f7fbfe')
        text('相邻两级的能量传递',0,1.607,.224,ink)
        for(let j=0;j<100;j++){
          const x=(j%10-4.5)*.248,y=(4.5-Math.floor(j/10))*.248+.078
          rect(x,y,.206,.206,.046,j<r?'#10a879':'#d9e6ed')
        }
        text('每 100 份中有 '+r+' 份传给下一级',0,-1.364,.181,sea)
        text('其余 '+(100-r)+' 份未传入下一级',0,-1.657,.16,'#537288')
      })
   }}
}

// Curriculum shared by the sidebar, projection, worksheets and offline decks.
function computeTriangleFocus(p){
 const a=1.68,x=p.apexX,h=p.apexY,b=Math.hypot(x+a,h),c=Math.hypot(x-a,h)
 if(p.which===0)return {x:x/3,y:h/3}
 if(p.which===1){const P=2*a+b+c,r=2*a*h/P;return {x:(a*(b-c)+2*a*x)/P,y:r,radius:r}}
 if(p.which===2){const k=(x*x+h*h-a*a)/(2*h);return {x:0,y:k,radius:Math.hypot(a,k)}}
 return {x,y:(a*a-x*x)/h}
}
function scatterTrial(key){
 const cache=scatterTrial.cache??=new Map()
 if(cache.has(key))return cache.get(key)
 const out=[]
 let v=55871+key*797173
 const random=()=>{v=(Math.imul(1664525,v)+1013904223)>>>0;return v/2147483648-1}
 let n=0
 for(let j=0;j<3000;j++){
  const x=random(),y=random(),hit=x*x+y*y<=1
  if(hit)n++
  out.push({x,y,hit,n})
 }
 cache.set(key,out)
 return out
}
function addDemonstration(g){
 const {id,name,group,level,parts,question,formula,conclusion,steps,quiz,tags,poster}=g
 const prior=models[id]
 const opt=(key,label,choices)=>({key,label,options:choices.map((title,i)=>[i,title])})
 const params=[opt('part','观察位置',parts.map(x=>x.title))]
 const settings=g.controls||[]
 for(const field of settings)params.push(field.items?opt(field.key,field.label,field.items):field)
 if(g.layers!==false)params.push({key:'layer',label:g.layerName||'分层距离',unit:'%',min:0,max:100,step:1,start:g.open||0})
 const initial=Object.fromEntries(params.map(f=>[f.key,f.key==='part'?g.first||0:f.start??f.min??0]))
 for(const field of settings)if(field.start!=null)initial[field.key]=field.start
 const presets=[[g.defaultTitle||'整体观察',initial]]
 for(const [label,vals] of (g.presets||[]))presets.push([label,{...initial,...vals}])
 if(g.layers!==false)presets.push([g.splitTitle||'分层观察',{...initial,layer:100,part:g.splitPart??1}])
 if(presets.length===1)presets.push(['局部观察',{...initial,part:1}])
 for(const [,state] of presets)exhibitSync(id,state)
 const showField=(f,p)=>f.items?f.items[p[f.key]]:String(Number(p[f.key].toFixed(4)))+(f.unit?' '+f.unit:'')
 const round=(v,d=2)=>+v.toFixed(d)
 const read=(p,t)=>{
  const a=parts[p.part]||parts[0],rows=[]
  if(typeof exhibitReadout==='function')rows.push(...exhibitReadout(id,p,t,round,g))
  if(!rows.length)for(const f of settings)rows.push([f.label,showField(f,p),''])
  if(g.layers!==false&&rows.length<2)rows.push([g.layerName||'分层距离',p.layer,'%'])
  if(g.facts&&rows.length<2)rows.push(...g.facts.map(([title,value])=>[title,value,'']))
  rows.unshift(['观察部位',a.title,''])
  return rows
 }
 const draw=(p,t,show)=>{
  const obj=parts[p.part]||parts[0]
  const pic=poster||JSON.parse(document.getElementById('thumbAtlas')?.textContent||'{}')[id]
  const img=pic?'<image x="65" y="6" width="630" height="286" preserveAspectRatio="xMidYMid meet" href="'+pic+'"/>':''
  const rows=[...obj.note].reduce((s,l,i)=>{if(!(i%36))s.push('');s[s.length-1]+=l;return s},[])
  return img+'<text x="380" y="305" fill="#17385a" text-anchor="middle" font-size="22" font-weight="700">'+esc(show?obj.title:'观察模型')+'</text>'+(show?rows.map((row,i)=>'<text x="380" y="'+(336+23*i)+'" text-anchor="middle" font-size="18" fill="#30496a">'+esc(row)+'</text>').join(''):'')
 }
 register({id,name,level,group,simulatePoints:id==='scatterBalls'?scatterTrial:undefined,centroidCalc:id==='triangleCenters'?computeTriangleFocus:undefined,question,formula,steps,conclusion,quiz,tags:tags+' '+parts.map(x=>x.title).join(' '),
  gallery:g,params,presets,read,draw:prior?.draw||draw,extraQuiz:prior?.extraQuiz,icon:'Layers',toggle:'显示标注',hint:g.hint||'点选部件查看说明，双击单独观察',status:p=>[parts[p.part]?.title||name,'ok']})
 icons[id]=icons.Layers||icons.Atom
}


function exhibitReadout(id,p,t,R,g){
 if(g.journey){
  const J=g.journey,at=p[J.key||'miles'],ix=J.names.reduce((b,v,k)=>Math.abs(v[0]-at)<Math.abs(J.names[b][0]-at)?k:b,0)
  return [['所在区域',J.names[ix][1],''],['观察重点',J.names[ix][2],'']]
 }
 if(g.organic){
  const v=g.variants[p.compound]
  return [['当前模型',v.name,''],['分子式',v.formula,''],['观察提示',v.text,'']]
 }
 switch(id){
  case 'islandStrait':return [['陆桥',p.seaI<=0?'相接':'被淹没',''],['地面通行',p.seaI<=0?'可能':'受阻',''],['形成新物种','证据不足','']]
  case 'pondRoles':return [['生产者','睡莲、香蒲',''],['消费者','鱼、苍鹭',''],['分解者','腐生真菌','']]
  case 'forestLayers':return [['观察范围',['完整群落','林下','地表'][p.viewF],''],['空间结构','垂直、水平',''],['季相示意',p.fallF>59?'秋季':p.fallF<25?'夏季':'夏秋之间','']]
  case 'conePea':return [['松树','种鳞着生种子',''],['豌豆','果皮包被种子','']]
  case 'newShoots':return [['草莓','匍匐茎',''],['落地生根','叶缘芽','']]
  case 'windSeeds':return [['冠毛、翅','风力传播',''],['钩刺','附着传播','']]
  case 'earthwormBody':return [['体壁肌肉','环形肌和纵肌',''],['环带位置','靠近前端','']]
  case 'gardenSnail':return [['长触角',1,'对'],['短触角',1,'对'],['运动器官','腹足','']]
  case 'bigCats':return [['三个种','家猫、狮、虎',''],['两个属','猫属、豹属',''],['同一科','猫科','']]
  case 'birdBreath':{const k=Math.min(3,Math.max(0,Math.ceil(p.airQ*.04)-1));return [['通气阶段',['第一次吸气','第一次呼气','第二次吸气','第二次呼气'][k],''],['气流去向',['后气囊','肺','前气囊','外界'][k],''],['交换场所','肺','']]}
  case 'wingOrigin':return [['左翼','蝙蝠 · 翼膜',''],['右翼','鸟类 · 飞羽',''],['共同结构','前肢骨','']]
  case 'iceSwimmers':return [['企鹅','鸟类 · 羽毛',''],['海豹','哺乳动物 · 体毛','']]
  case 'monarchCycle':return [['阶段顺序',p.butterStep,'/4'],['已展示至',['卵','幼虫','蛹','成虫'][p.butterStep-1],'']]
  case 'walkPairs':return [['瓢虫',3,'对足'],['跳蛛',4,'对步足'],['相差',2,'条步足']]
  case 'queenColony':return [['蜂群成员','蜂王、工蜂、雄蜂',''],['蜂房截面','六边形','']]
  case 'reefPartners':return [['小丑鱼','得到庇护',''],['海葵','获得保护',''],['种间关系','互利','']]
  case 'tidalVertebrates':{const i=p.animalView?p.animalView-1:p.part;return [['对照对象',['鲤鱼','成蛙','龟'][i],''],['类别',['鱼类','两栖动物','爬行动物'][i],''],['主要呼吸结构',['鳃','肺、皮肤辅助','肺'][i],'']]}
  case 'medusaBell':return [['对称方式','辐射对称',''],['口腕',4,'条'],['参考面',p.planeJ?p.cutJ+'°':'隐藏','']]
  case 'spineColumn':return [['颈椎',7,'块'],['胸椎',12,'块'],['腰椎',5,'块']]
  case 'elbowPair':return [['肘关节屈曲角',p.armA,'°'],['前臂状态',p.armA<50?'接近伸直':p.armA<98?'部分屈曲':'屈曲','']]
  case 'handBones':return [['腕骨',8,'块'],['掌骨',5,'块'],['指骨',p.jointF?2+(p.jointF>1):14,'块'],['整手合计',27,'块']]
  case 'chestCage':return [['膈顶部',p.breathD===0?'高位':p.breathD===100?'低位':'中间位置',''],['左右肺叶数','左 2 · 右 3',''],['肋骨','12','对']]
  case 'heartRooms':return [['房室瓣',p.valveR>0?'开放':'关闭',''],['心室',p.valveR>0?'充盈期示意':'射血期示意',''],['体循环起点','左心室','']]
  case 'waterSignal':{const d=['减少','基准','增加'];return [['激素释放',d[p.waterV],''],['水重吸收',d[p.waterV],''],['尿量趋势',d[2-p.waterV],'']]}
  case 'pelvicSection':return [['观察区域',p.alongU<9?'卵巢旁':p.alongU<23?'伞端':p.alongU<83?'输卵管':'子宫腔附近','']]
  case 'hearingCells':return [['毛束示意',p.cycleH%180?p.cycleH<180?'向外侧偏转':'向内侧偏转':'回到中位',''],['毛细胞排列','内 1 列 · 外 3 列','']]
  case 'visualRelay':return [['在视交叉',p.crossE?'保留在同侧':'交叉到对侧',''],['示意终点',p.eyeE===p.crossE?'图中下方':'图中上方','']]
  case 'brainLayers':return [['观察方向',p.openB>31?'大脑半球内侧':'整体外形',''],['神经中枢','脑与脊髓','']]
  case 'shoreDuo':return [['左侧 · 海水','大型褐藻',''],['右侧 · 淡水','睡莲','']]
  case 'forestFungi':return [['伞形部分','子实体',''],['吸收养分','菌丝体','']]
  case 'airwayCilia':return [['方向','气管 → 咽部',''],['输送示意',p.sweepT,'%']]
  case 'bloodFilm':return [['红细胞外形','双面凹圆盘',''],['白细胞示例','中性粒细胞',''],['血小板','细胞碎片','']]
  case 'neuronTree':return [['传递区域',p.signalV<15?'接收端':p.signalV<28?'胞体附近':p.signalV<84?'轴突':'轴突末梢',''],['髓鞘间隔','郎飞结','']]
  case 'cellFamilies':return [['酵母菌','有膜包围的细胞核',''],['细菌','无核膜包围的核','']]
  case 'vesicleTraffic':return [['追踪位置',p.routeC<17?'粗面内质网':p.routeC<37?'运输囊泡':p.routeC<66?'高尔基体':p.routeC<87?'分泌囊泡':p.routeC<94?'膜融合处':'细胞外','']]
  case 'nuclearWindow':return [['运输位置',p.poreF<35?'核外侧':p.poreF<66?'核孔附近':'核内侧',''],['膜的层数',2,'层']]
  case 'membraneRoute':return [['标记物',p.gateM<24?'膜外':p.gateM<78?'跨膜中':'膜内',''],['直接耗能','右侧转运泵','']]
  case 'ciliateBody':return [['食物泡',p.cycleQ<18?'口沟附近':p.cycleQ<78?'在胞内移动':'靠近体表',''],['水分调节','伸缩泡收集、排出','']]
  case 'inductionRow':{const k=p.startI?Math.min(p.breakI?5:12,Math.ceil(p.stageI*.155)):0;return [['起始条件',p.startI?'具备':'缺少',''],['传递条件',p.breakI?'第六块断开':'逐块连接',''],['已带动',k,'块']]}
  case 'spherePath':{const f=Math.cos(p.latS*Math.PI/180),a=64*Math.PI/180,d=12742*f*a,l=12742*Math.asin(f*Math.sin(a));return [['沿纬线',R(d,1),'km'],['大圆短弧',R(l,1),'km'],['缩短',R(d-l,1),'km']]}
  case 'mirrorFlower':{const n=p.mirrorK*2+4;return [['每个扇区',360/n,'°'],['完整扇区数',n,'个'],['合成旋转角',720/n,'°']]}
  case 'racingCurves':{const a=Math.sqrt((Math.PI**2+4)/9.8),b=Math.PI/Math.sqrt(9.8),u=p.clockR;return [['蓝珠 · 直线',u<a?'下滑中':R(a,3)+' s',''],['橙珠 · 摆线',u<b?'下滑中':R(b,3)+' s',''],['两段路程',R(Math.hypot(Math.PI,2),3)+' / 4','m'],['用时之差',R(a-b,3),'s']]}
  case 'tangentWheels':{const d=p.gapX,k=d>5?4:d===5?3:d>1?2:d===1?1:0;return [['位置关系',['内含','内切','相交','外切','外离'][k],''],['公共点',[0,1,2,1,0][k],'个'],['公切线',k,'条']]}
  case 'dandelinPair':{const [k,h,m,b,a,x0,u0,z0,w0,u1,z1,w1]=g.ellD,t=p.orbitD*Math.PI/180,x=x0+a*Math.cos(t),y=b*Math.sin(t),z=h+m*x,A=Math.hypot(x-u0,y,z-z0),B=Math.hypot(x-u1,y,z-z1);return [['PF₁',R(A,3),''],['PF₂',R(B,3),''],['两段之和',R(A+B,3),''],['母线段长',R((w1-w0)*Math.hypot(1,k),3),'']]}
  case 'hyperbolaTrack':{const y=p.yPos,x=(p.sideY?-.9:.9)*Math.hypot(1,y/1.2),u=Math.hypot(x+1.5,y),v=Math.hypot(x-1.5,y);return [['动点横坐标',R(x,3),''],['到左焦点',R(u,3),''],['到右焦点',R(v,3),''],['距离差绝对值',R(Math.abs(u-v),3),'']]}
  case 'hanoiBench':{const free=p.manualH!==81,s=free?p.countH:Math.floor(p.stepH),done=free?p.manualH===80:s===15;return [['当前状态',p.banH===2?'不能压在小盘上':p.banH?'空柱无盘':p.handH?'已选 '+'ABC'[p.handH-1]+' 柱':done?'全部移到 C 柱':free?'自由操作':'最短解演示',''],['已完成',s,'步'],['最少移动',15,'步']]}
  case 'chanceDrum':{const a=3-p.firstB,b=3-p.secondB-(!p.returnB&&p.firstB===p.secondB?1:0),d=4+p.returnB;return [['第一次',a+'/5',''],['第二次 · 已知首球',b+'/'+d,''],['指定路径概率',R(a*b*20/d,2),'%']]}
  case 'scatterBalls':{const series=scatterTrial(p.seedP),i=p.throwsP,a=series[i-1].n;return [['圆内点数',a+' / '+i,''],['估计值',R(4*a/i,5),''],['绝对误差',R(Math.abs(4*a/i-Math.PI),5),'']]}
  case 'logRule':return [['log₁₀ a',R(Math.log10(p.facA),4),''],['log₁₀ b',R(Math.log10(p.facB),4),''],['乘积',p.shadeB?R(p.facA*p.facB,2):'请读下尺','']]
  case 'fibonacciTrace':{const i=Math.min(7,Math.floor(p.arcF/100)),v=g.fibonacci.map(x=>x[4]);return [['当前数项','第 '+(i+1)+' 项',''],['边长',i>1?v[i-2]+' + '+v[i-1]+' = '+v[i]:1,''],['与前项之比',i?R(v[i]/v[i-1],5):'—',''],['黄金比参考值',1.61803,'']]}
  case 'fractionDial':{const [a,b,c,d]=g.pairQ[p.setQ],gcd=(a,b)=>b?gcd(b,a%b):a,n=b*d/gcd(b,d),s=a*n/b+c*n/d,u=gcd(s,n);return [['共同单位','1/'+n,''],['通分后',a*n/b+'/'+n+' + '+c*n/d+'/'+n,''],['和',s===n?'1':s/u+'/'+n/u,'']]}
  case 'euclidTile':{const seq=g.tiling[p.heightT],k=Math.min(p.divideT,seq.length),[a,d,q,m]=seq[k-1];return [['当前轮次',k+' / '+seq.length,''],['本轮等式',a+' = '+d+' × '+q+' + '+m,''],[m?'下一轮边长':'最大公因数',m||d,'']]}
  case 'countingFrame':{const d=10**Math.max(0,p.part-2),v=Math.floor(p.shu/d)%10;return [p.shutterQ?['盘面数值',p.shu,'']:['数窗','已盖住',''],...(p.part>=2?[['靠梁上珠',Math.floor(v/5),'颗'],['靠梁下珠',v%5,'颗']]:[])]}
  case 'coneRatio':{const k=p.sliceK*.01;return [['长度比 k',p.sliceK,'%'],['面积比 k²',R(k*k*100,3),'%'],['体积比 k³',R(k*k*k*100,4),'%']]}
  case 'prismMorph':{const n=[3,4,6][p.sidesU],tip=p.scaleU===0;return [['形体',tip?'棱锥':p.scaleU===100?'棱柱':'棱台',''],['顶点',tip?n+1:2*n,'个'],['棱数',tip?2*n:3*n,'条'],['面数',tip?n+1:n+2,'个']]}
  case 'boxSphere':{const d=Math.hypot(p.edgeX,p.edgeY,p.edgeZ);return [['底面对角线',R(Math.hypot(p.edgeX,p.edgeY),3),''],['体对角线',R(d,3),''],['球半径',R(d/2,3),'']]}
  case 'tetraBase':{const b=p.baseTurn>45;return [['选择底面',p.baseTurn%90?'转动中':b?'橙色面':'绿色面',''],[p.baseTurn%90?'绿色面 · 面积 × 高':'底面积',p.baseTurn%90?'12 × 3':b?9:12,p.baseTurn%90?'':'cm²'],[p.baseTurn%90?'橙色面 · 面积 × 高':'对应高度',p.baseTurn%90?'9 × 4':b?4:3,p.baseTurn%90?'':'cm'],['体积',12,'cm³']]}
  case 'skewStick':return [['方向角差',p.yawV,'°'],['异面直线夹角',Math.min(p.yawV,180-p.yawV),'°'],['副本位置',p.lowerV===100?'已落在底面':'可沿虚线下移','']]
  case 'parallelLift':{const a=p.levelB*Math.PI/180,q=p.elevB+.069*Math.cos(a),s=1.742*Math.sin(a);return [['左端垂距',R(q-s,3),''],['右端垂距',R(q+s,3),''],['两面关系',p.levelB?'相交':'平行','']]}
  case 'dihedralDial':return [['平面角',p.foldA,'°'],['邻补角',180-p.foldA,'°'],['角的类型',p.foldA===90?'直二面角':p.foldA<90?'锐二面角':'钝二面角','']]
  case 'normalCompass':return [['与蓝杆的角',90,'°'],['与绿杆的角',p.pairN?90:90-Math.abs(p.offN),'°'],['检验杆与平面',p.offN?'倾斜':'垂直','']]
  case 'projectionAngle':return [['斜线段长',10,'cm'],['正射影长',R(10*Math.cos(p.inclineV*Math.PI/180),3),'cm'],['垂直高度',R(10*Math.sin(p.inclineV*Math.PI/180),3),'cm']]
  case 'footVector':{const d=(4*p.coordVZ-3*p.coordVX)/5;return [['有向投影',R(d,3),''],['点面距离',R(Math.abs(d),3),''],['垂足坐标','('+R(p.coordVX+.6*d,2)+', −1, '+R(p.coordVZ-.8*d,2)+')','']]}
  case 'beamPlane':{const a=p.tiltP*Math.PI/180,x=a?-p.riseP/Math.tan(a):0;return [['位置关系',a?'相交':p.riseP?'平行':'直线在面内',''],['公共点',a?'1 个':p.riseP?'0 个':'无数个',''],['交点横坐标',a?R(x,3):'—','']]}
  case 'projectionBox':{const h=Array.from({length:9},(_,j)=>p['pile'+j]),max=(axis)=>[0,1,2].map(i=>Math.max(...[0,1,2].map(j=>h[axis?i*3+j:j*3+i]))).join(' · ');return [['总积木',h.reduce((t,v)=>t+v,0),'块'],[p.part<3?'俯视占格':'选列高度',p.part<3?h.filter(Boolean).length:h[p.part-3],p.part<3?'格':'块'],['主视左 → 右',max(0),''],['左视前 → 后',max(1),'']]}
  case 'coneSheet':return [['扇形圆心角','144°',''],['侧面积','10π','cm²'],['底面积','4π','cm²'],['总表面积','14π','cm²']]
  case 'cylinderRoute':{const s=p.arcP/30,d=Math.hypot(8,s);return [['短弧长',R(s,3),'cm'],['高度差',8,'cm'],['最短路线',R(d,3),'cm'],['已行进',R(d*p.walkP*.01,3),'cm']]}
  case 'routeCost':{const [a,b]=g.routes.map(r=>r.length),price=a+2.78*(p.bridgeC-1);return [['直线 · 桥长 2.78 km',R(a,2),'km'],['绕行 · 普通路段',R(b,2),'km'],['两线造价指数',R(price,2)+' / '+R(b,2),''],['较低成本线',price<b?'直达桥线':'绕行公路','']]}
  case 'shoalMesh':{const n=[1,2,4][p.meshF];return [['方孔边长',[26,46,75][p.meshF],'单位'],['可通过',n,'条'],['会被拦下',4-n,'条']]}
  case 'supplyLinks':return [['观察线路',['三路对照','架空输电线','输气管道','输水干渠'][p.streamG],''],['方向','供给侧 → 接收侧','']]
  case 'freightModes':{const dist=v=>p.tripHours*v>=600?'已到达':R(v*p.tripHours,1)+' km';return [['飞机 · 600 km/h',dist(600),''],['卡车 · 60 km/h',dist(60),''],['货轮 · 25 km/h',dist(25),'']]}
  case 'gardenGate':{const n=Math.min(4,Math.floor(p.irrigate/p.perRow));return [['已满足',n,'行'],['仍需补水',Math.max(0,4*p.perRow-p.irrigate),'份'],[n===4?'剩余水量':'下一行已分到',p.irrigate-n*p.perRow,'份']]}
  case 'savannaRains':return [['左侧植被','雨林',''],['右侧时段',p.rainF?'湿季':'干季',''],['水洼范围',p.pondF>62?'较大':p.pondF>30?'中等':'较小','']]
  case 'dryCoast':return [['每日进水',100,'份'],['每日淡水',p.freshYield,'份'],['每日浓水',100-p.freshYield,'份']]
  case 'northFarms':return [['西岸','海洋影响较强',''],['北亚河流',p.winterF?'冰封示意':'暖季通航','']]
  case 'plateauYaks':return [['区域特征','高寒',''],['牧草地','畜牧业',''],['较低河谷','种植业','']]
  case 'landCover':{const d=p.growing-p.cattleN;return [['消耗量',p.cattleN,'份/日'],['净变化',d>0?'+'+d:d,'份/日'],['草量趋势',d>0?'有结余':!d?'收支相抵':'入不敷出','']]}
  case 'loessCourt':return [['地形','黄土崖壁',''],['屋顶',p.liftSoil===100?'已揭开':p.liftSoil?'悬起示意':'上覆土层',''],['洞室','向里延伸','']]
  case 'floodExposure':{const n=(p.stageFlood>=0?p.villageN:0)+(p.stageFlood>=45?8:0);return [['低滩房屋',p.villageN,'栋'],['高台房屋',8,'栋'],['达到地面水位',n,'栋'],['预警指示',p.warnFlood&&p.stageFlood>=0?'亮起':'未亮','']]}
  case 'habitatBands':{const n=p.transectX<35?0:p.transectX<71?1:2;return [['纬度剖面',['较低纬度','针叶林区','低矮植被'][n],''],['海陆剖面',['较湿润','草原','较干旱'][n],''],['垂直剖面',['山麓','山腰','高处'][n],'']]}
  case 'lakeBalance':{const q=p.qin-p.qout;return [['蓄水状态',q>0?'蓄水':q<0?'放水':'收支平衡',''],['蓄水量变化',R(q*p.hours*.36,3),'万 m³'],['水位变化',R(q*p.hours*.0036,4),'m']]}
  case 'riverSources':return [['主要来源',['季节性积雪','冰川融水','降雨'][p.feed],''],['常见变化期',['春季','盛夏','雨季'][p.feed],''],['水流方向','向低处汇流','']]
  case 'coldPool':return [['低处示例气温',p.poolTime?14:2,'°C'],['上方示例气温',p.poolTime?10:7,'°C'],['垂直混合',p.poolTime?'增强':'受抑制','']]
  case 'backRadiation':return [['当地太阳辐射',p.isNight?'夜间无直接日照':'到达地表',''],['地面长波','持续向上',''],['大气逆辐射',p.isCloud&&p.isNight?'有云夜间增强':'向下','']]
  case 'surveyOrbit':return [['影像获取','遥感',''],['确定位置','卫星定位',''],['图层状态',!p.gisView?'已隐藏':p.gisApart?'分层对照':'叠加分析','']]
  case 'polarBench':return [['北极上空','逆时针',''],['南极上空','顺时针',''],['水平运动偏转',p.polarGuide?'北右南左':'观察轨迹','']]
  case 'solarWeather':return [['空间环境',p.spaceStorm?'扰动示意':'平静示意',''],['高纬光幕',p.spaceStorm?'增强':'未标出',''],['太阳辐射','持续','']]
  case 'isotopeArc':return [['²⁰Ne⁺ 相对半径',R(2000/p.fieldMag,2),''],['²²Ne⁺ 相对半径',R(2200/p.fieldMag,2),''],['半径之比','约 10∶11','']]
  case 'poreAdsorb':return [['已吸附的示意粒子',Math.max(0,Math.min(30,Math.floor(p.loadedCarbon*.3315-4.149)+1)),'颗'],['色素位置','溶液 → 孔壁','']]
  case 'rubberNetwork':return [['夹具间距',(1+.01*p.strainR).toFixed(2),'倍'],['交联桥',p.linkR?'已标出':'已隐藏','']]
  case 'micelleCut':return [['亲水头部','朝外',''],['疏水尾部','朝内',''],['内区油性分子',p.cargoMicelle?'有':'无','']]
  case 'alloyCell':return [['左侧银色原子','置换位置',''],['右侧小绿球','间隙位置',''],['图示间隙的配位数',6,'']]
  case 'silicaCorner':return [['每个硅周围的氧',4,'个'],['图中相邻四面体',p.neighbors,'个'],['平均每个硅对应的氧',2,'个']]
  case 'saltLamp':return [['当前液体',['蒸馏水','蔗糖水','食盐水'][p.fluidChoice],''],['探头',p.heightProbe<86?'浸入':'离开液体',''],['指示灯',p.heightProbe<86&&p.fluidChoice===2?'明显发亮':'无明显光','']]
  case 'buretteScale':return [['初读数',p.checkMl?p.startMl.toFixed(2):'—','mL'],['终读数',p.checkMl?p.endMl.toFixed(2):'—','mL'],['已放出',p.checkMl?(p.endMl-p.startMl).toFixed(2):'—','mL']]
  case 'cylinderEye':return [['视线方向',p.tiltEye===0?'平视':p.tiltEye>0?'俯视':'仰视',''],['示意读数',p.checkMl?(p.fillMl+p.tiltEye).toFixed(1):'—','mL'],['读数偏差',p.checkMl?((p.tiltEye>0?'+':'')+p.tiltEye.toFixed(1)):'—','mL']]
  case 'emberPair':return [['左室气体','空气',''],['右室气体',p.atmos?'氧气':'空气',''],['右侧燃烧情况',p.atmos?'更旺':'与左室相近','']]
  case 'sulfurValence':return [['SO₂ 中的硫',p.revealValence?'+4':'待推算',''],['SO₄²⁻ 中的硫',p.revealValence?'+6':'待推算',''],['两种微粒的电荷','0 / −2','']]
  case 'hexoseBridge':case 'cyclicHexoses':{const s=g.variants[p.compound];return [['当前结构',s.name,''],['分子式',s.formula,''],['环原子数',s.rings.join(' + '),''],['辨认提示',s.text,'']]}
  case 'glassCloth':return [['基体','树脂',''],['增强体','玻璃纤维',''],['示意组织','平纹交织','']]
  case 'fiberCable':return [['纤芯基材','SiO₂',''],['包层折射率','较低',''],['可见段进度',R(p.signal,1),'%']]
  case 'waferDie':return [['晶圆衬底','Si',''],['引线','金属',''],['两图比例','分别放大','']]
  case 'alloyRack':return [['黄铜','铜锌合金',''],['钢','铁基合金',''],['铜丝','金属单质','']]
  case 'dispersionPair':return [['原子数',2,'个'],['每个原子的净电荷',0,''],['示意偏向',p.phaseD>0?'右侧':p.phaseD<0?'左侧':'对称','']]
  case 'waterBridge':return [['水分子',2,'个'],['分子内的 O—H 键',4,'条'],['分子间氢键',p.apart>=88?'已分开':p.apart<15?'靠近':'逐渐减弱','']]
  case 'bondGallery':return [['NaCl','离子晶体',''],['H₂','非极性共价键',''],['HCl','极性共价键','']]
  case 'spectrograph':{const l=[656.3,486.1,434.0,410.2][p.balmer],r=p.zShift;return [['参考波长',l.toFixed(1),'nm'],['观测波长',(l*(1+r)).toFixed(1),'nm'],['波长变化',(l*r).toFixed(1),'nm'],['方向',r>0?'红移':r<0?'蓝移':'对齐','']]}
  case 'crystalHeat':return [['玻璃片',p.warm?'近似圆形':'未熔化',''],['云母片',p.warm?'近似椭圆':'未熔化',''],['云母方向',p.axisDeg,'°']]
  case 'waveTank':{const x=p.aperture/p.lambda0;return [['缝宽与波长比',R(x,2),''],['波面展开',x>=4?'较窄':x>=1.5?'向两侧扩展':'明显',''],['缝后波长',p.lambda0,'cm']]}
  case 'wattHour':{const w=1000*p.heater+200*p.bulb+50*p.fanOn,e=w*p.useSec/3.6e6;return [['总功率',w,'W'],['通电时间',R(p.useSec/60,2),'min'],['耗电量',R(e,5),'kW·h'],['转过',R(600*e,2),'圈']]}
  case 'perceivedColor':{const j=p.lampHue,m=[7,1,2,4,3,6,5][j];return [['苹果表面',m&1?'红':'近黑',''],['梨的表面',m&2?'绿':'近黑',''],['蓝瓷釉面',m&4?'蓝':'近黑',''],['白杯',['白','红','绿','蓝','黄','青','品红'][j],'']]}
  case 'noiseGate':return [['声源',p.quiet?'机械减振':'普通运行',''],['直达路径',p.barrier>=1?'被挡住':'未被挡住',''],['接收端',p.protect?'佩戴耳罩':'未戴耳罩',''],['试听','强弱示意音','']]
  case 'alpinePressure':{const s=p.contact*.002;return [['两板总面积',R(s,3),'m²'],['总压力',p.loadN,'N'],['平均压强',R(p.loadN/s,1),'Pa']]}
  case 'trainPair':{const v=[0,p.blueV,p.orangeV][p.refer],f=x=>x===v?'静止':(x>v?'向右 ':'向左 ')+Math.abs(x-v)+' m/s';return [['蓝车',f(p.blueV),''],['橙车',f(p.orangeV),''],['站台',f(0),''],['沿轨道的距离差',R(Math.abs(p.blueV-p.orangeV)*p.travel,2),'m']]}
  case 'riderScale':{const q=p.w50*50+p.w20*20+p.w10*10+p.w5*5,delta=R([36.4,72.8,57.6][p.sample]-q-p.rider,1);return [['指针',delta>0?'偏左':delta<0?'偏右':'平衡',''],['砝码质量',q,'g'],['游码示值',p.rider.toFixed(1),'g'],['样品质量',delta?'待调平':(q+p.rider).toFixed(1),delta?'':'g']]}
  case 'stopwatchBench':{const n=[1,5,10,20][p.runs],ideal=2*Math.PI*Math.sqrt(p.cord/980),done=p.fraction>=100;return [['理论周期',R(ideal,3),'s'],['完整往返',Math.floor(p.fraction*n/100+1e-7),'次'],['实测周期',done?R(ideal+p.biasMs/1000/n,3):'计时未完',done?'s':''],['单次偏差',R(p.biasMs/n,1),'ms']]}
  case 'scaleReader':return [['分度值',1,'mm'],['左端',p.showScale?p.fromCm.toFixed(2):'？','cm'],['右端',p.showScale?(p.sizeCm+p.fromCm).toFixed(2):'？','cm'],['实际长度',p.showScale?p.sizeCm.toFixed(2):'？','cm']]
  case 'triangleCenters':{const q=computeTriangleFocus(p);return [['中心',['重心','内心','外心','垂心'][p.which]],['横坐标',R(q.x,3),''],['纵坐标',R(q.y,3),''],...(q.radius?[['半径',R(q.radius,3),'']]:[])]}
  case 'parabolaMirror':return [['焦距 p',1.351,''],['入射半径',p.heightRay,''],['交点轴向坐标',R(p.heightRay**2/(4*1.351),3),'']]
  case 'sierpinskiSolid':return [['小四面体',4**p.levelN,'个'],['棱长比例','1 / '+2**p.levelN,''],['保留体积',100/(2**p.levelN),'%']]
  case 'pascalPlate':{const [n,k,z]=g.coins[p.token-1],prev=n*(n-1)/2+k;return [['行号 / 项次','第 '+n+' 行 · 第 '+(k+1)+' 项',''],['系数',!k||k===n?'1':g.coins[prev-1][2]+' + '+g.coins[prev][2]+' = '+z,''],['行和',2**n,'']]}
  case 'cubeNets':return [['展开图',p.netIndex+1,' / 11'],['折叠角度',p.close,'°'],['相对点数',6-p.part,'点']]
  case 'mobiusWalk':return [['已绕行',R(p.march/360,2),'圈'],['相对扭转',R(p.march/2,1),'°'],['边界数',1,'条']]
  case 'cavalieri':return [['左右截面','4π = 4π',''],['柱体高度',6,''],['每个体积','24π','']]
  case 'ruledTower':return [['相对偏转',p.twist,'°'],['腰圆半径',R(2*Math.cos(p.twist*Math.PI/360),3),''],['上下圆半径',2,'']]
  case 'rollingWheel':{const a=p.roll*Math.PI/180;return [['圆心位移',R(a,3),'r'],['红点 x',R(a-Math.sin(a),3),'r'],['红点 y',R(1-Math.cos(a),3),'r']]}
  case 'squareProof':return [['外框面积',49,''],['四个三角形',24,''],['剩余面积',p.shift<=16?'5² = 25':p.shift>=84?'9 + 16 = 25':'25','']]
  case 'circleComb':{const n=8<<p.cuts;return [['扇形数量',n,'块'],['每块圆心角',360/n,'°'],['上沿各弦总长',R(n*Math.sin(Math.PI/n),4),'r']]}
  case 'trammel':return [['笔尖 x',R(5*Math.cos(p.turn*Math.PI/180),2),''],['笔尖 y',R(p.minor*Math.sin(p.turn*Math.PI/180),2),''],['滑块距离',R(5-p.minor,1),'']]
  case 'oceanFloor':{const [x,z,i]=g.track[p.survey];return [['船下地形',g.parts[i].title,''],['相对水深',R((1.067-z)/(1.067-Math.min(...g.track.map(t=>t[1])))*100,1),'%']]}
  case 'mountainRail':return [['行程',p.journey,'%'],['位置',p.journey<34?'出隧道':p.journey>66?'进隧道':'跨越河谷','']]
  case 'mangroveTide':return [['潮位',p.surge<26?'低潮':p.surge<75?'中间潮位':'高潮',''],['滩面出露',p.surge<26?'较多':p.surge<75?'部分':'较少','']]
  case 'lunarClock':{const a=p.phase,n=a%360,desc=!n?'新月':n<90?'蛾眉月':n===90?'上弦月':n<180?'盈凸月':n===180?'满月':n<270?'亏凸月':n===270?'下弦月':'残月';return [['月相',desc,''],['亮面比例',R((1-Math.cos(a*Math.PI/180))*50,1),'%'],['参考月龄',R(29.53059*a/360,1),'天']]}
  case 'atoll':return [['地貌阶段',p.sink<19?'岸礁':p.sink<87?'堡礁':'环礁',''],['相对下沉',p.sink,'%']]
  case 'riceSteps':return [['稻田时期',p.crop<24?'插秧期':p.crop<48?'返青生长':p.crop<83?'生长旺盛':'渐入成熟',''],['供水路径','顺坡引水','']]
  case 'raisedBed':return [['床面相对高度',p.deposit===34?'接近地面':p.deposit<34?'低于地面':'高于地面',''],['相对水深',p.depth,'%']]
  case 'loessGully':return [['相对淤积量',p.deposits,'%'],['位置','坝体上游','']]
  case 'butterflyBody':return [['抬起角度',p.fold,'°'],['胸部','三对足、两对翅','']]
  case 'stemDuo':return [['向日葵','环状排列',''],['玉米','散生排列','']]
  case 'fernStudy':return [['羽片',p.flip<=65?'叶背':p.flip>=115?'正面':'侧面',''],['翻转角度',p.flip,'°']]
  case 'rootApex':return [['根毛伸展',p.hair,'%'],['吸收面积',p.hair<20?'较小':p.hair>72?'较大':'适中','']]
  case 'kneeHinge':return [['屈膝角度',p.flex,'°'],['观察方向','屈伸示意','']]
  case 'sarcomereSlide':{const d=2.72-.0072*p.overlap;return [['肌节长度',R(d,3),'μm'],['A 带宽',1.6,'μm'],['H 带宽',R(d-2,3),'μm']]}
  case 'vesselWalls':return [['静脉瓣',!p.valve?'闭合':p.valve>=92?'打开':'开合中',''],['中间标本','毛细血管另行放大','']]
  case 'skinPlate':return [['浅层血管',p.heat<=30?'较收缩':p.heat>=70?'较舒张':'中间状态',''],['排汗',p.heat<=30?'较少':p.heat>=70?'较多':'适中','']]
  case 'eyeGlobe':return [['晶状体',p.near>=65?'较凸':p.near<35?'较扁':'调节中',''],['瞳孔',p.light>=65?'较小':p.light<35?'较大':'适中','']]
  case 'echoSounder':{const h=60+p.distance*.2;return [['往返路程',2*h,'m'],['时间差',R(2000*h/p.velocity,2),'ms'],['探测深度',h,'m']]}
  case 'thermalStrip':{const t=p.temp-20;return [['黄铜自由伸长',R(.0095*t,4),'mm'],['钢自由伸长',R(.006*t,4),'mm'],['弯向',t===0?'不弯曲':t>0?'钢片一侧':'黄铜一侧','']]}
  case 'liftDynamometer':{const t=p.elapsed,d=p.travel?-1:1,a=(t===0||t>=6?0:t<1.5?2:t<4.5?0:-2)*d;return [['速度（向上为正）',R(d*Math.min(2*t,3,12-2*t)),'m/s'],['加速度',a,'m/s²'],['测力台读数',p.load*(10+a),'N'],['视重',a>0?'超重':a<0?'失重':'等于重力','']]}
  case 'lightMix':{const a=[p.red,p.green,p.blue],m=Math.max(...a),k=+!!a[0]+2*!!a[1]+4*!!a[2];return [['中心混色',a.every(v=>v===0||v===m)?['无光','红','绿','黄','蓝','品红','青','白'][k]:'非等强叠加',''],['光强比例',a.join(' ∶ '),'']]}
  case 'damSection':{const input=9.8*p.flow*p.head;return [['水流功率',R(input),'kW'],['输出功率',R(input*.8,2),'kW'],['连续一小时发电',R(input*.8,2),'kW·h']]}
  case 'acDynamo':{const top=Math.PI*p.speed/60;return [['频率',R(p.speed/60,3),'Hz'],['电动势峰值',R(top,3),'V'],['此刻电动势',R(top*Math.sin(p.angle*Math.PI/180),3),'V']]}
  case 'solarBench':{const a=Math.cos(p.tilt*Math.PI/180)*1.5;return [['等效受光面积',R(a,3),'m²'],['入射功率',R(a*p.sun,1),'W'],['输出功率',R(.2*a*p.sun,1),'W']]}
  case 'beltBench':return [['大轮转角',R(p.angle/2,1),'°'],['大轮转速',p.speed/2,'转/分'],['带速',R(Math.PI*p.speed/300,3),'m/s']]
  case 'screwGauge':{const v=Math.round(p.length*100),a=Math.floor(v/50),b=v-50*a;return [['固定套筒',(a*.5).toFixed(2),'mm'],['微分筒',b,'格'],['示值',p.length.toFixed(2),'mm']]}
  case 'forkSympathy':return [['左叉频率',440,'Hz'],['频差',Math.abs(440-p.freq),'Hz'],['受迫响应',p.freq===440?'同频共振':Math.abs(440-p.freq)<10?'接近共振':'弱于同频','']]
  case 'newtonCradle':{const c=Math.cos(p.swing*Math.PI/180),h=.25*(1-c);return [['摆起高度',R(h*100,2),'cm'],['最低点速率',R(Math.sqrt(19.6*h),3),'m/s'],['初始机械能',R(.98*h*(1+p.balls),4),'J']]}
  case 'bellVacuum':return [['罩内气压',p.air,'kPa'],['空气传声',p.air===0?'理想真空，不传播':p.air<37?'明显减弱':'可传播','']]
  case 'cargoShip':{const m=1000+p.cargo*180,v=m*1000/[1000,1025,1200][p.water];return [['总质量',m,'t'],['排水体积',R(v,1),'m³'],['吃水深度',R(v/500,3),'m'],['浮力',R(m*.01),'MN']]}
  case 'pressureJar':{const d=800+p.liquid*200;return [['液体密度',d,'kg/m³'],['液体压强',R(d*p.depth/10),'Pa'],['两液面高度差',R(d*p.depth/1000),'cm']]}
  case 'lunarScope':return [['物镜焦距',500,'mm'],['角放大率绝对值',10*2**p.eyepiece,'倍'],['镜间距',500+50/2**p.eyepiece,'mm']]
  case 'compoundScope':{const M=[4,10,40][p.objective]*(p.ocular?15:10);return [['总放大倍数',M,'倍'],['相对视野直径',R(100/M,3),'（基准 100×）'],['玻片移动',p.slide>0?'向右，物像向左':p.slide<0?'向左，物像向右':'居中','']]}
  case 'steelDrop':return [['金属中','电子移动',''],['水膜中','离子迁移','']]
  case 'acidCurve':{const d=(10*(p.ca+1)-p.v)*.1/(20+p.v),h=Math.hypot(d,2e-7);return [['混合液 pH',(d>=0?-Math.log10((d+h)/2):14+Math.log10((h-d)/2)).toFixed(2),''],['总体积',R(20+p.v,1),'mL'],['计量点',10*(p.ca+1),'mL']]}
  case 'crystalSeed':return [['晶体','CuSO₄·5H₂O',''],['生长示意',p.grow,'%']]
  case 'cubicCell':return [['顶点分摊',1,'个'],['内部与面心',[0,1,3][p.lattice],'个'],['晶胞总计',[1,2,4][p.lattice],'个']]
  case 'atomicOrbitals':{const v=g.variants[p.orb];return [['同能级轨道',v.level,'个'],['最多容纳电子',2*v.level,'个'],['角节点数',v.nodes,'个']]}
  case 'iceHex':return [['中心环',6,'个水分子'],['完整晶体中近邻数',4,'个']]
  case 'alkenePair':return [['分子式','C₄H₈',''],['顺式','甲基同侧',''],['反式','甲基异侧','']]
  case 'leftRight':return [['分子式','CHBrClF',''],['手性碳',1,'个'],['空间关系',p.rotate%360===0&&p.merge===100?'Cl 与 Br 错位':'互为对映体','']]
  case 'buckminster':return [['碳原子',60,'个'],['五边形 / 六边形','12 / 20',''],['连接边',90,'条']]
  case 'lightPath':return [['透射光斑',p.lit?'两侧都有':'无',''],['明显光路',p.lit?'右杯 · 胶体':'无','']]
  case 'phaseTap':return [['水相流出',p.drained,'%'],['油相留存',100,'%']]
  case 'sandFilter':return [['上层剩余',100-p.passage,'%'],['下方收集',p.passage,'%']]
  case 'paperBands':return [['溶剂前沿',p.front,'cm'],['蓝色中心',R(p.front*.25,3),'cm'],['紫红中心',R(p.front*.5,3),'cm'],['黄色中心',R(p.front*.81,3),'cm']]
  case 'daniellCell':return [['负极','锌 · 氧化',''],['正极','铜 · 还原',''],['外电路电子',p.circuit?'Zn → Cu':'无持续流动','']]
  case 'waterTable':return [['补给方向',p.head>0?'河水补给地下水':p.head<0?'地下水补给河流':'水位相同','']]
  case 'portLink':return [['当前位置',p.transfer===0?'船上':p.transfer<25?'起升':p.transfer<=75?'横移':p.transfer<100?'下降':'铁路平车','']]
  case 'weatherDeck':return [['风速',p.speed,'m/s'],['风向',p.speed?g.controls[0].items[p.wind]:'静风',''],['空气流向',p.speed?['南','西南','西','西北','北','东北','东','东南'][p.wind]:'无','']]
  case 'distillation':return [['阶段',p.progress===0?'观察装置':p.progress<9?'加热':p.progress<29?'蒸气冷凝':'收集馏出液',''],['左侧','盐水',''],['右侧',p.progress>28?'水':'待接收','']]
  case 'hydrationShell':return [['中心离子',p.ion?'Cl⁻':'Na⁺',''],['朝向离子',p.ion?'氢端':'氧端','']]
  case 'benzeneRing':return [['碳碳键',6,'条'],['共面原子',12,'个']]
  case 'isomerPair':return [['分子式','C₂H₆O',''],['乙醇','C—O—H',''],['二甲醚','C—O—C','']]
  case 'molecularShape':{const a=g.variants[p.form];return [['构型',a.shape,''],['键角',a.angle,'°'],['中心孤电子对',a.lone,'对']]}
  case 'graphiteStack':return [['显示层数',p.count+1,'层'],['层内最近邻',3,'个']]
  case 'diamondWeb':return [['直接成键',4,'个'],['键角','约 109.5','°']]
  case 'saltCell':return p.level===3?[['Na⁺',4,'个'],['Cl⁻',4,'个'],['个数比','1 ∶ 1','']]:[['最近邻',6,'个'],['配位形状','正八面体','']]
  case 'platonicDual':{const a=g.variants[p.solid];return [['原体顶点 / 棱 / 面',[a.v,a.e,a.f].join(' / '),''],['对偶体',a.dual,'']]}
  case 'galtonBoard':{
   const out=g.runs[p.right][p.batch].slice(0,p.balls).map(n=>n.toString(2).replace(/0/g,'').length)
   return [['向右次数均值',out.length?R(out.reduce((a,b)=>a+b,0)/out.length):'—','次'],['理论期望',2*(1+p.right),'次'],['中间槽',out.filter(k=>k===4).length,'颗']]
  }
  case 'archimedesSet':{const u=p.fill*.01,row=(name,q)=>[name+'液体',q?R(q,2)+'π':0,'cm³'];return [row('圆锥',18*(1-(1-u)**3)),row('球',36*u*u*(3-2*u)),row('圆柱',54*u)]}
  case 'pyramidDivide':return [['正方体体积',p.edge**3,'cm³'],['每个四棱锥',p.edge**3%3===0?p.edge**3/3:p.edge**3+'/3','cm³'],['占比','1 / 3','']]
  case 'cylinderNet':return [['底面周长','6π','cm'],['侧面积',6*p.height+'π','cm²'],['表面积',18+6*p.height+'π','cm²']]
  case 'sphereSection':{const a=25-p.alt*p.alt;return [['截面半径',R(Math.sqrt(a),3),'cm'],['截面面积',R(a)+'π','cm²'],['球半径',5,'cm']]}
  case 'cubeSlice':{const six=Math.abs(p.cut-50)<100/6;return [['截面形状',p.cut===50?'正六边形':six?'六边形':'等边三角形',''],['交点个数',six?6:3,'个']]}
  case 'windRotor':{const wind=2.4*Math.PI*p.wind**3;return [['风功率',R(wind,1),'W'],['估算电功率',R(.3*wind,1),'W'],['总效率',30,'%']]}
  case 'vernierGauge':{const n=Math.round(10*p.scale);return [['主尺',Math.floor(n/10),'mm'],['对齐序号',p.aid?n%10:'？',''],['读数',p.aid?p.scale.toFixed(1):'？','mm']]}
  case 'speakerMotion':return [['频率',p.frequency,'Hz'],['估算波长',p.amp?R(340/p.frequency,3):'—',p.amp?'m':''],['振幅',p.amp,'%']]
  case 'periscopeRay':return [['上镜偏转',p.tilt,'°'],['出射方向偏转',p.tilt===0?0:-2*p.tilt,'°']]
  case 'relayCut':return [['控制电路',p.switchOn?'接通':'断开',''],['衔铁',p.switchOn?'吸合':'抬起',''],['灯泡',p.switchOn?'点亮':'熄灭','']]
  case 'fourStroke':{const s=Math.min(3,Math.floor(p.crank/180));return [['当前冲程',['吸气','压缩','做功','排气'][s],''],['进气门',s===0&&p.crank%180!==0?'开启':'关闭',''],['排气门',s===3&&p.crank%180!==0?'开启':'关闭','']]}
  case 'hydraulicPress':return [['输出力',R(4*p.force),'N'],['上升距离',R(p.stroke/4,3),'cm'],['压强增量',R(p.force*2.5),'kPa']]
  case 'gearTrain':return [['主动轮转角',p.angle,'°'],['反向转角',R(p.angle/2),'°'],['转速比','2 ∶ 1','']]
 }
 return []
}

// Picking a hidden component restores only its prerequisites. Moving a slider
// takes priority over the old selection, including on the last animation frame.
function exhibitSync(id,p,patch={}){
 const journey=models[id]?.gallery?.journey
 if(journey){
  const key=journey.key||'miles'
  if(Object.hasOwn(patch,key)&&!Object.hasOwn(patch,'part')){
    const at=p[key]
    const k=journey.names.reduce((b,v,k)=>Math.abs(v[0]-at)<Math.abs(journey.names[b][0]-at)?k:b,0)
    if(p.part!==journey.focus[k]){p.part=journey.focus[k];return true}
  }else if(Object.hasOwn(patch,'part')&&!Object.hasOwn(patch,key)){
    const k=journey.focus.indexOf(p.part)
    if(k>=0&&p[key]!==journey.names[k][0]){p[key]=journey.names[k][0];return true}
  }
 }
 const i=p.part,explicit=Object.hasOwn(patch,'part')&&Number(patch.part)===i
 function need(ok,settings,fallback=0){
  if(ok)return false
  if(explicit&&!Object.keys(settings).some(k=>Object.hasOwn(patch,k)))Object.assign(p,settings)
  else p.part=fallback
  return true
 }
 switch(id){
  case 'hanoiBench':
   if('stepH' in patch&&!('manualH' in patch)&&(p.manualH!==81||p.handH||p.banH)){
     Object.assign(p,{manualH:81,handH:0,banH:0,countH:0});return true
   }
   break
  case 'sulfurValence':
   if(i===4)return need(p.layer<3&&p.guideShape,{layer:0,guideShape:1},3)
   if(i===5)return need(p.revealValence,{revealValence:1},2)
   break
  case 'saltLamp':
   if(i===4||i===5)return need(p.particles&&p.fluidChoice===2,{particles:1,fluidChoice:2},1)
   if(i===6)return need(p.particles&&p.fluidChoice===1,{particles:1,fluidChoice:1},1)
   break
  case 'silicaCorner':
   if(i===2)return need(p.facesSi,{facesSi:1},0)
   if(i>=3)return need(p.neighbors>=i-2,{neighbors:i-2},1)
   break
  case 'alloyCell':if(i===8)return need(p.connectSix,{connectSix:1},5);break
  case 'micelleCut':
   if(i===2)return need(p.cargoMicelle&&p.cutMicelle>=55,{cargoMicelle:1,cutMicelle:100},p.cutMicelle<55?0:1)
   if(i===1)return need(p.cutMicelle>=55,{cutMicelle:100},0)
   if(i===3)return need(p.cutMicelle<100,{cutMicelle:59},0)
   if(i===4)return need(p.waterMicelle,{waterMicelle:1})
   break
  case 'rubberNetwork':if(i===3)return need(p.linkR,{linkR:1},1);break
  case 'poreAdsorb':if(i===3)return need(p.showPore,{showPore:1},1);break
  case 'isotopeArc':if(i===2||i===5)return need(p.guideArc,{guideArc:1},8);break
  case 'solarWeather':
   if([1,2,6].includes(i))return need(p.spaceStorm,{spaceStorm:1},0)
   if(i===5)return need(p.magnetic,{magnetic:1},7)
   break
  case 'polarBench':if(i===2||i===6)return need(p.polarGuide,{polarGuide:1},i+1);break
  case 'surveyOrbit':if(i===5)return need(p.gisView,{gisView:1},4);break
  case 'backRadiation':
   if(i===1)return need(!p.isNight,{isNight:0},0)
   if(i===6)return need(p.isNight,{isNight:1},0)
   if(i===4)return need(p.isCloud,{isCloud:1},3)
   if(i===5)return need(p.isNight&&p.isCloud,{isNight:1,isCloud:1},3)
   break
  case 'coldPool':
   if(i===1||i===2)return need(!p.poolTime&&p.layerAir,{poolTime:0,layerAir:45},4)
   if(i===3)return need(!p.poolTime,{poolTime:0},4)
   break
  case 'loessCourt':
   if(i===0||i===1)return need(p.liftSoil<100,{liftSoil:0},3)
   if(i===2)return need(!p.sectionCourt,{sectionCourt:0},p.liftSoil===100?3:1)
   if(i===3&&explicit&&p.liftSoil===0&&!('liftSoil'in patch)){p.liftSoil=100;return true}
   break
  case 'northFarms':
   if(i===4)return need(p.winterF,{winterF:1},3)
   if(i===5)return need(!p.winterF,{winterF:0},3)
   break
  case 'savannaRains':
   if('rainF'in patch&&!('pondF'in patch))p.pondF=p.rainF?89:7
   if(i===4)return need(p.rainF,{rainF:1,pondF:89},2)
   break
  case 'supplyLinks':
   if((i>=1&&i<=3)||i>=5){
    const j=i>=5?i-4:i
    return need(!p.streamG||p.streamG===j,{streamG:j},p.streamG||0)
   }
   break
  case 'coneSheet':if(i===1)return need(p.showFoot,{showFoot:1});break
  case 'beamPlane':
   if(i===2){const a=p.tiltP*Math.PI/180,k=Math.min(1,(2.391-Math.abs(p.riseP))/Math.max(.01,Math.abs(2.87*Math.sin(a))))
    return need(!!a&&Math.abs(p.riseP/Math.tan(a))<=Math.min(2.488,k*2.85*Math.cos(a)),{riseP:.48,tiltP:31},1)}
   break
  case 'footVector':if(i===4)return need(Math.abs(4*p.coordVZ-3*p.coordVX)>.001,{coordVX:-1,coordVZ:3},2);break
  case 'projectionAngle':
   if(i===3)return need(p.inclineV<90,{inclineV:45},2)
   if(i===4||i===6)return need(p.inclineV>0,{inclineV:45},2)
   break
  case 'normalCompass':if(i===4)return need(!p.offN&&!p.pairN,{offN:0,pairN:0},3);break
  case 'skewStick':if(i===4)return need(p.lowerV>=98,{lowerV:100},3);break
  case 'boxSphere':if(i===0)return need(p.globeOn,{globeOn:1},3);break
  case 'chestCage':
   if(i===6)return need(p.ribView===1,{ribView:1},5)
   if(i===2||i===3)return need(p.ribView!==2,{ribView:0},1)
   break
  case 'medusaBell':if(i===4)return need(p.planeJ,{planeJ:1},1);break
  case 'tidalVertebrates':if(p.animalView&&i!==p.animalView-1)return need(false,{animalView:i+1},p.animalView-1);break
  case 'walkPairs':if(i!==3&&i!==7)return need(!p.legsOnly,{legsOnly:0},i<5?3:7);break
  case 'monarchCycle':if(i>=p.butterStep)return need(false,{butterStep:i+1},p.butterStep-1);break
  case 'wingOrigin':if(i===3||i===5)return need(!p.bonesWing,{bonesWing:0},i-1);break
  case 'bigCats':
   if(i===4)return need(p.rankCat>=1,{rankCat:1},1)
   if(i===3)return need(p.rankCat===2,{rankCat:2},0)
   break
  case 'conePea':if(i===4)return need(p.podG>25,{podG:96},5);break
  case 'forestLayers':
   if(i===1)return need(!p.viewF,{viewF:0},3)
   if(i===2)return need(p.viewF!==2,{viewF:1},3)
   break
  case 'pondRoles':if(i===6)return need(p.seeP!==2,{seeP:0},1);break
  case 'islandStrait':if(i===2)return need(p.seaI<=0,{seaI:-46},1);break
  case 'hexoseBridge':
  case 'cyclicHexoses':
   if(i===4)return need(p.sugarView===2,{sugarView:2},2)
   if(i===3)return need(p.sugarView>0,{sugarView:1},2)
   break
  case 'glassCloth':if(i===2)return need(p.matrix>0,{matrix:55},0);break
  case 'bondGallery':
   if(i===4||i===5)return need(p.densityView!==(5-i),{densityView:2},3)
   break
  case 'waterBridge':
   if(i===4)return need(p.apart<88,{apart:0},3)
   if(i===5)return need(p.pairs,{pairs:1},3)
   if(i===6)return need(p.envelope,{envelope:1},1)
   break
  case 'triangleCenters':if(i===6)return need([1,2].includes(p.which),{which:2},5);break
  case 'sierpinskiSolid':if(i===4)return need(p.centerCut,{centerCut:1},3);break
  case 'pascalPlate':if(i===2){const n=Math.floor((Math.sqrt(8*(p.token-1)+1)-1)/2),j=p.token-1-n*(n+1)/2;return need(j>0&&j<n,{token:25},3)}break
  case 'cavalieri':if(i<=1)return need(!p.peel||p.slice>0,{peel:0},i+2);break
  case 'ruledTower':if(i===2||i===3)return need(!p.family||p.family===i-1,{family:0},p.family+1);break
  case 'squareProof':
   if(i===5)return need(p.shift<14,{shift:0},1)
   if(i>=6)return need(p.shift>86,{shift:100},3)
   break
  case 'atoll':
   if(i===0)return need(p.sink<82||p.under,{under:1},1)
   if(i===3)return need(p.sink>=38||p.under,{sink:63},1)
   break
  case 'fernStudy':if(i===5)return need(p.flip<=104,{flip:0},4);break
  case 'periscopeRay':if(i>=2&&i<=4)return need(p.phase>=i-1,{phase:i-1},p.phase?p.phase+1:0);break
  case 'speakerMotion':if(i===4)return need(p.amp>0,{amp:58},2);break
  case 'vernierGauge':
   if(i===4)return need(p.aid,{aid:1},2)
   if(i===5)return need(p.scale>0,{scale:18.7},2)
   break
  case 'screwGauge':if(i===5)return need(p.length>0,{length:5.72},1);break
  case 'waterTable':if(i===4||i===5)return need(p.head!==0,{head:56},3);break
  case 'sphereSection':if(i===2||i===5)return need(i===5?p.alt*2.037>.85:p.alt>0,{alt:3},1);break
  case 'conicBench':if(i===2)return need(p.plane,{plane:1},3);break
  case 'platonicDual':return need(p.dual===1||(p.dual===0)===(i<3),{dual:1},i<3?i+3:i-3)
  case 'saltCell':
   if([2,3,5].includes(i))return need(p.level===0||p.level===3,{level:0},0)
   if(i===4)return need(p.level!==3,{level:0},1)
   if(i===6)return need(p.level===2,{level:2},0)
   break
  case 'diamondWeb':
   if(i===3)return need(p.shells>0,{shells:2},2)
   if(i===4)return need(p.frame,{frame:1},2)
   break
  case 'graphiteStack':
   if(i===1||i===2)return need(p.count>=i,{count:i})
   if(i===3)return need(!p.glide&&p.count===2,{count:2,glide:0})
   break
  case 'molecularShape':if(i===4)return need(p.cloud,{cloud:1},3);break
  case 'isomerPair':if(i===5)return need(p.rack,{rack:1});break
  case 'benzeneRing':
   if(i===3||i===4)return need(p.orbitals===5-i,{orbitals:5-i},[2,4,3][p.orbitals])
   if(i===5)return need(p.plane,{plane:1},2)
   break
  case 'hydrationShell':if(i===4)return need(p.lines,{lines:1},3);break
  case 'distillation':if(i===7)return need(p.progress>28,{progress:65},6);break
  case 'daniellCell':if(i===7)return need(p.circuit,{circuit:1},8);break
  case 'sandFilter':
   if(i===5)return need(p.passage<100,{passage:54},4)
   if(i===7)return need(p.passage>0,{passage:54},6)
   break
  case 'phaseTap':
   if(i===2)return need(p.drained<100,{drained:48},5)
   if(i===5)return need(p.drained>0,{drained:48},2)
   break
  case 'lightPath':if(i===3)return need(p.lit,{lit:1},5);break
  case 'buckminster':if(i===3||i===4)return need([1,i-1,4].includes(p.faces),{faces:i-1},1);break
  case 'leftRight':if(i===5)return need(p.mirror&&p.merge===0,{mirror:1,merge:0});break
  case 'alkenePair':if(i===6)return need(p.flat,{flat:1});break
  case 'iceHex':
   if([1,3,6].includes(i))return need(p.extent>0,{extent:1})
   if(i===4)return need(p.extent>1,{extent:2})
   if(i===5)return need(p.hollow,{hollow:1})
   break
  case 'atomicOrbitals':
   if(i===1)return need(p.axes,{axes:1},2)
   if(i===3||i===4)return need(p.orb>0&&(i!==4||p.node),{orb:p.orb||1,...(i===4?{node:1}:{})},2)
   break
  case 'cubicCell':
   if(i===2||i===3)return need(p.lattice===i-1,{lattice:i-1},p.lattice+1)
   break
  case 'steelDrop':
   if(i===1)return need(p.cover,{cover:1})
   if(i===5)return need(p.rust>15,{rust:48})
   break
 }
 return false
}


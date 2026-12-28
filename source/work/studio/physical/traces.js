// Calibrated plotting face of the portable recorder. The readout is a texture on a
// physical panel. Reuse it throughout an experiment, including all animation frames.
export function tracer(T,host){
 let panel,g,tex,key
 const alb='#e8f3ff',cold='#66caff',warm='#ffb351',mint='#68edc4',label='#bdd7e9'
 function text(s,x,y,c=alb,size=29,align='left'){
  g.font='600 '+size+'px system-ui,"PingFang SC",sans-serif'
  g.textAlign=align;g.textBaseline='middle';g.fillStyle=c;g.fillText(String(s),x,y)
 }
 function line(x1,y1,x2,y2,c,w=2){
  g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()
 }
 const val=(x,n=2)=>(+x.toFixed(n))+''
 function plot(xmax,ymin,ymax,current,f,c,xUnit,yUnit,negative=false){
   const X=x=>124+617*x/xmax,Y=y=>359-251*(y-ymin)/(ymax-ymin)
   for(let i=0;i<=4;i++)line(X(xmax*i/4),107,X(xmax*i/4),359,'#2e485d')
   for(let i=0;i<=4;i++)line(124,359-62.75*i,741,359-62.75*i,'#2e485d')
   for(let i of [0,2,4]){
    const x=xmax*i/4,y=ymin+(ymax-ymin)*i/4
    text(val(x),X(x),394,label,26,'center')
    text(val(y,1),104,Y(y),label,26,'right')
   }
   text(xUnit,xUnit.length>5?823:827,xUnit.length>5?424:390,alb,25,'right')
   text(yUnit,100,78,alb,27)
   if(negative&&ymin<0)line(124,Y(0),755,Y(0),'#7396a4',2.2)
   line(124,102,124,360,'#9bbbcf',3)
   line(124,359,755,359,'#9bbbcf',3)
   function stroke(k,w,colour){
     const n=Math.max(1,Math.ceil(278*k/xmax))
     g.beginPath();g.strokeStyle=colour;g.lineWidth=w
     for(let i=0;i<=n;i++){
      const x=k*i/n
      const y=f(x); if(Number.isFinite(y))g.lineTo(X(x),Y(y))
     }
     g.stroke()
   }
   g.save();g.beginPath();g.rect(121,103,626,263);g.clip()
   stroke(xmax,4,c+'7f');stroke(current,6,c)
   g.restore()
   const x=X(current),y=Y(f(current))
   g.setLineDash([9,7]);line(x,359,x,y,c,3);line(124,y,x,y,c,3);g.setLineDash([])
   g.fillStyle=warm;g.beginPath();g.arc(x,y,11,0,2*Math.PI);g.fill()
   g.strokeStyle='#fff6d8';g.lineWidth=3;g.stroke()
 }
 function processes(id,p,t,guide){
   const dynamic=id==='dynamicEquilibrium',shift=id==='equilibriumShift'
   const ratio=p.K/(1+p.K),factor=p.mult
   const A0=.5,B0=.5*p.K,d=p.percent/100*(p.act<2?1:-1)
   const ai=A0*(p.act%2?1:1+d),bi=B0*(p.act%2?1+d:1)
   const af=(ai+bi)/(1+p.K),bf=p.K*af
   function value(u,i){
    if(dynamic){
      const b=p.total*(ratio+(p.b/100-ratio)*Math.exp(-.8*u))
      return i?.8*(1-ratio)*b:.8*ratio*(p.total-b)
    }
    if(shift){
      if(u<p.event)return i?B0:A0
      const a=af+(ai-af)*Math.exp(-.8*(u-p.event))
      return i?ai+bi-a:a
    }
    return ratio*(1-Math.exp(-.5*(i?factor:1)*u))
   }
   const limit=dynamic?.8*p.total:shift?Math.max(A0,ai,bi,af,bf,B0):1,peak=Math.ceil(limit*5)/5
   const cols=[cold,warm]
   const legends=dynamic?['正向速率','逆向速率']:shift?['A 浓度','B 浓度']:['无催化剂','有催化剂']
   const X=u=>115+643*u/12,Y=a=>355-228*a/peak
   const sec=Math.max(0,Math.min(t,12))
   for(const j of [0,1]){
     text(legends[j]+'   '+val(value(sec,j),3),56+390*j,41,cols[j],34)
   }
   text(dynamic?'mol/(L·s)':shift?'mol/L':'c(B)   mol/L',91,89,label,27)
   text('t = '+val(sec,1)+' s',783,89,mint,28,'right')
   for(let i=0;i<=4;i++){
    const u=i*3,a=peak*i/4
    line(X(u),128,X(u),355,'#375166');line(X(0),Y(a),X(12),Y(a),'#375166')
    text(u,X(u),389,label,25,'center')
    if(i%2===0)text(val(a),97,Y(a),label,25,'right')
   }
   line(X(0),121,X(0),358,label,3)
   line(X(0),355,X(12)+12,355,label,3)
   text('s',815,382,label,26,'right')
   if(shift){
     g.setLineDash([9,8])
     line(X(p.event),110,X(p.event),352,mint,3)
     if(guide)for(let i=0;i<2;i++)line(X(p.event),Y(i?bf:af),X(12),Y(i?bf:af),cols[i],2)
     g.setLineDash([])
   }else if(!dynamic&&guide){
     g.setLineDash([12,9]);line(X(0),Y(ratio),X(12),Y(ratio),mint,3);g.setLineDash([])
   }
   for(let i=0;i<2;i++){
    const col=cols[i]
    g.beginPath();g.lineJoin='round';g.lineCap='round'
    const n=Math.ceil(25*sec)
    for(let j=0;j<=n;j++){
      const u=Math.min(j/25,sec)
      if(shift&&u===p.event)g.lineTo(X(u),Y(value(u-1e-4,i)))
      g.lineTo(X(u),Y(value(u,i)))
    }
    // A dashed second trace keeps equal, simultaneous rates visible.
    if(dynamic&&i===1)g.setLineDash([13,12])
    g.lineWidth=i===0?7:5;g.strokeStyle=col;g.stroke();g.setLineDash([])
    const pt=value(sec,i)
    g.beginPath();g.arc(X(sec),Y(pt),i?7:12,0,2*Math.PI);g.fillStyle=col;g.fill()
   }
   g.lineCap='butt'
 }
 function render(id,p,t,m,guide){
   g.fillStyle='#0e2538';g.fillRect(0,0,848,450)
   const head=(l,s)=>{text(l,21,36,cold,33);text(s,824,36,mint,34,'right')}
   if(id==='catalysis'||id==='equilibriumShift'||id==='dynamicEquilibrium'){
     processes(id,p,t,guide)
   }else if(id==='rateCurve'){
     const f=u=>1/(1+u*p.k)
     head('平均消耗速率',p.a?val((1-f(p.a))/p.a,3)+' mol/(L·min)':'先移动时间刻度')
     if(guide&&p.a>0){
       g.setLineDash([11,8])
       line(124,108,124+617*p.a/10,359-251*f(p.a),warm,4);g.setLineDash([])
       text('虚线为割线',815,72,warm,24,'right')
     }
     plot(10,0,1,p.a,f,cold,'min','c / (mol/L)')
   }else if(id==='crystals'){
     const sol=20+.5*p.temp,load=p.load*100/p.water
     head('溶解度曲线', (load>sol?'有晶体':load===sol?'恰好饱和':'未饱和')+'    '+val(sol)+' g')
     if(guide){
      g.setLineDash([16,6]);line(124,359-251*load/80,741,359-251*load/80,warm,4);g.setLineDash([])
      text('投料折算   '+val(load)+' g / 100 g 水',815,75,warm,26,'right')
     }
     plot(80,0,80,p.temp,u=>20+u*.5,cold,'°C','S / g')
   }else if(id==='solutionDrop'){
     const solid=(x,k)=>Math.max(0,20-k*(100-x)/100)
     head('蒸发与析晶','刚好饱和时蒸发   '+val(100-2000/p.k,1)+' g')
     if(guide){
      g.setLineDash([12,8]);line(124,359,124+617*50/90,359,label,4)
      line(124+617*50/90,359,741,359-251*16/20,label,4);g.setLineDash([])
      text('虚线   S = 40 g',811,77,label,26,'right')
     }
     plot(90,0,20,p.a,u=>solid(u,p.k),mint,'g','晶体 / g')
     text('蒸发水量',803,422,alb,23,'right')
   }else if(id==='molarity'){
     const f=(name,x,i,clr)=>{let y=116+i*85;text(name,36,y,label,32);text(x,801,y,clr,39,'right');if(i<3)line(31,y+43,812,y+43,'#2d5269')}
     head('溶液换算',p.i?'氯化钠':'葡萄糖')
     f('溶质',p.amount+' mol',0,warm)
     f('体积',p.V+' mL   =   '+p.V/1000+' L',1,cold)
     f('比值',p.amount+' mol   ÷   '+p.V/1000+' L',2,alb)
     f('浓度',val(p.amount*1000/p.V,4)+' mol/L',3,mint)
   }else if(id==='noise'){
     head('声级与距离','降低  '+val(20*Math.log10(p.d),1)+' dB')
     plot(16,30,100,p.d,u=>u<1?NaN:p.ref-20*Math.log10(u),cold,'d / m','L / dB')
   }else if(id==='efficiency'){
     const W=p.load*p.h,Q=p.basket*p.h,E=W+Q
     head('功的分配',val(100*W/E,1)+'%')
     const w=793*W/E
     g.fillStyle='#179b8e';g.fillRect(26,119,w,86)
     g.fillStyle='#ea9032';g.fillRect(26+w,119,793-w,86)
     text('有用功   '+W+' J',26,269,mint,34)
     text('额外功   '+Q+' J',818,269,warm,34,'right')
     line(27,312,822,312,'#548396')
     text('总功   '+E+' J',26,377,alb,33)
     text('平均功率   '+val(E/p.time,1)+' W',818,377,cold,33,'right')
   }else if(id==='newton'){
     const a=p.f/p.m
     head('速度与时间','a = '+val(a)+' m/s²')
     plot(3,0,24,t,u=>a*u,cold,'t / s','v / (m·s⁻¹)')
   }else if(id==='spring'){
     head('拉力与伸长量','k = '+p.k+' N/m')
     plot(20,0,10,100*p.force/p.k,u=>p.k*u/100,cold,'ΔL / cm','F / N')
   }else if(id==='fall'){
     const tm=m.duration(p)
     head('速度与时间',val(t,2)+' s    '+val(p.v+t*p.g)+' m/s')
     plot(tm,0,Math.ceil((p.v+tm*p.g)/5)*5,t,u=>p.v+p.g*u,mint,'t / s','v / (m·s⁻¹)')
   }else if(id==='pendulum'){
     head('摆角与时间',val(t,2)+' s')
     plot(m.duration(p),-10,10,t,u=>p.amp*Math.cos(u*Math.sqrt(p.g/p.len)),cold,'t / s','θ / °',true)
   }else if(id==='collision'){
     const hit=t>=4/p.v,total=p.a*p.v
     const p1=hit?total*(p.a-p.e*p.b)/(p.a+p.b):total
     const values=[p1,total-p1,total],peak=Math.max(total*1.28,...values)
     head(hit?p.e?'弹性碰撞后':'碰后粘连':'碰撞前','动量   kg·m/s')
     for(let j=0;j<3;j++){
       const y=134+110*j,v=values[j],c=[cold,warm,mint][j]
       text(['甲车','乙车','总计'][j],22,y,c,35)
       g.fillStyle='#173449';g.fillRect(126,y-27,553,54)
       const w=252*v/peak
       if(Math.abs(w)>.01){g.fillStyle=c;g.fillRect(355,y-21,w,42)}
       text(val(v),827,y,c,36,'right')
     }
     line(355,89,355,397,'#e6f6ff',3);text('0',355,413,label,23,'center')
     text('←  负',125,414,label,23);text('正  →',675,414,label,23,'right')
   }else if(id==='impulsePlot'){
     const F=p.k/p.a
     head('平均合力与时间','F = '+val(F)+' N')
     // The impulse rectangle has area F × Δt, including at the endpoints.
     const mx=1.1
     const h=274*F/200,w=605*p.a/mx
     for(let i=0;i<=4;i++)line(122,361-i*68.5,727,361-i*68.5,'#2e495a')
     g.fillStyle='#286989';g.fillRect(122,361-h,w,h)
     line(122,361-h,122+w,361-h,warm,6)
     line(122+w,361-h,122+w,361,cold,4)
     line(122,361,122,82,alb,3);line(122,361,745,361,alb,3)
     text('200',102,94,label,27,'right');text('0',103,360,label,27,'right')
     text('F / N',114,61,label,23)
     text(val(p.a)+' s',122+w,401,cold,32,'center')
     text('面积  '+p.k+' N·s',816,118,mint,32,'right')
   }else if(id==='resistance'){
     head('摩擦力与压力','μ = '+val(p.k))
     plot(20,0,16,p.a,u=>p.k*u,cold,'F / N','f / N')
   }else if(id==='elasticWave'){
     head('回复力与位移','k = '+p.k+' N/m')
     line(94,248,751,248,label,3);line(422,79,422,413,label,3)
     const x=u=>422+u*29.9,y=u=>248+u*p.k*.14
     line(x(-10),y(-10),x(10),y(10),cold,7)
     g.setLineDash([9,6]);line(x(p.a),y(p.a),422,y(p.a),warm,3);line(x(p.a),y(p.a),x(p.a),248,warm,3);g.setLineDash([])
     g.fillStyle=warm;g.beginPath();g.arc(x(p.a),y(p.a),12,0,2*Math.PI);g.fill()
     text('F / N',381,86,label,26,'right')
     text('x / cm',831,251,label,26,'right')
     text('−10',x(-10),282,label,26,'center');text('10',x(10),282,label,26,'center')
     text('10',401,109,label,26,'right');text('−10',401,389,label,26,'right')
     text('0',393,277,label,24,'right')
   }
   tex.needsUpdate=true
 }
 function locate(x,y,z,s,id,p,t,m,guide){
  if(!panel){
    const face=document.createElement('canvas');face.width=848;face.height=450
    g=face.getContext('2d',{alpha:false})
    tex=new T.CanvasTexture(face);tex.anisotropy=4;tex.colorSpace=T.SRGBColorSpace
    const mat=new T.MeshBasicMaterial({map:tex})
    panel=new T.Mesh(new T.PlaneGeometry(3.802,2.02),mat);panel.raycast=()=>{};host.add(panel)
  }
  panel.visible=true
  panel.position.set(x-.142*s,y+1.676*s,z+.341*s);panel.scale.setScalar(s)
  const token=(guide?'a':'b')+JSON.stringify(p)+'_'+Math.round(t*45)
  if(key!==token){render(id,p,t,m,guide);key=token}
 }
 return {locate,hide(){if(panel)panel.visible=false},dispose(){tex?.dispose()}}
}

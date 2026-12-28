/** Enlarged, calibrated reading windows, attached to 3D frames. */
export function face(g,w,h){
 const rect=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)}
 const line=(x,y,X,Y,c,d=2)=>{g.beginPath();g.strokeStyle=c;g.lineWidth=d;g.moveTo(x,y);g.lineTo(X,Y);g.stroke()}
 const label=(s,x,y,size,c,align='center',weight=620)=>{g.fillStyle=c;g.textAlign=align;g.textBaseline='middle';g.font=weight+' '+size+'px system-ui,sans-serif';g.fillText(s,x,y)}
 const circle=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fill()}
 function water(x,y,X,Y,high){
  const u=(X-x)*.203
  const col=g.createLinearGradient(x,0,X,0)
  for(const [k,c]of [[0,'#51bad2'],[.1,'#9ce3f2'],[.155,'#d4f6fb'],[.243,'#a4e8fa'],[.72,'#8dd9ec'],[1,'#44abcd']])col.addColorStop(k,c)
  g.beginPath();g.moveTo(x,y-high);g.bezierCurveTo(x+u*.327,y,x+.61*u,y,x+u,y)
  g.lineTo(X-u,y);g.bezierCurveTo(X-.61*u,y,X-u*.327,y,X,y-high)
  g.strokeStyle='#007d98';g.lineWidth=3.75;g.stroke()
  g.lineTo(X,Y);g.lineTo(x,Y);g.closePath();g.fillStyle=col;g.fill()
  for(const a of [x,X]){
   const dx=a===x?-1:1
   line(a,0,a,Y,'#587988',3);line(a+dx*8,0,a+dx*8,Y,'#b6cfda',7)
  }
 }
 return {rect,line,label,circle,water}
}

export function graduated(g,w,h,p){
 const {rect,line,label,circle,water}=face(g,w,h)
 const x=w*.355,X=w*.931,a=(x+X)/2,y=h*.523,d=h*.089
 const shift=p.tiltEye,b=y-d*shift
 const hue=shift===0?'#006b69':'#b7430d'
 rect(0,0,w,h,'#f1f9fa')
 water(x,y,X,h,d*1.088)
 for(let v=Math.floor(p.fillMl)-5;v<Math.floor(p.fillMl)+7;v++){
  const z=y+(p.fillMl-v)*d
  line(x-(v%5===0?66:43),z,x+4,z,'#173f57',v%5===0?5:3)
  if(z>=h*.141&&z<h*.87)label(v,x-78,z,h*.051,'#163348','right',v%5===0?750:550)
 }
 line(x-65,b,a,y,'#fffdfa',10)
 line(x-65,b,x,b,'#da5316',5);line(x,b,a,y,'#da5316',5)
 circle(x,b,10,'#fff8e5');circle(x,b,6,'#c94608')
 circle(a,y,10,'#07566d');circle(a,y,4,'#ceffff')
 if(Math.abs(shift)>.13){
  g.setLineDash([10,9]);line(x-20,y,a-17,y,'#135362',3);g.setLineDash([])
 }
 rect(0,0,w,h*.109,'#193d52')
 label(shift>0?'俯视':shift<0?'仰视':'平视',w*.16,h*.057,h*.062,'#fff')
 label('前壁刻线',x+6,h*.056,h*.045,'#d0f1ff','left')
 label('液面最低处',X,h*.056,h*.045,'#c3f6fd','right')
 rect(0,h*.9,w,h*.1,hue)
 label(p.checkMl?'示值   '+(p.fillMl+shift).toFixed(1)+' mL':'读一读  ·  每格 1 mL',w*.5,h*.95,h*.058,'#fff')
}

export function burette(g,w,h,v,last,reveal){
 const {rect,line,label,circle,water}=face(g,w,h)
 const x=w*.357,X=w*.92,d=h*.057,y=h*.504+(v-Math.min(Math.floor(v),24)-.5)*d*10,d0=10*v,bar=last?'#056171':'#865422'
 rect(0,0,w,h,'#eff7fc')
 water(x,y,X,h,d*1.306)
 for(let n=Math.floor(d0)-11;n<Math.floor(d0)+12;n++){
  if(n<0||n>250)continue
  const z=y+(n-d0)*d
  const wide=n%10===0
  line(x-(wide?19:10),z,x+w*(wide?.312:n%5?.153:.237),z,'#14344b',wide?4:2.3)
  if(wide&&z>=h*.141&&z<h*.873)label(n/10,x-30,z,h*.058,'#15354d','right',750)
 }
 g.setLineDash([10,6]);line(x-13,y,X,y,'#b74311',3.1);g.setLineDash([])
 circle(X-1,y,6,'#da5011')
 rect(0,0,w,h*.104,bar)
 label(last?'终读数':'初读数',w*.372,h*.056,h*.061,'#fff')
 label('mL',w*.868,h*.054,h*.052,'#fff','right',550)
 rect(0,h*.912,w,h*.1,bar)
 label(reveal?v.toFixed(2)+' mL':'每格 0.1 mL',w*.5,h*.957,h*.058,'#fff')
}

/** High-resolution instrument faces rendered to the local model, no DOM overlays. */
export function lcd(ctx,index,x,y,z,w,h,density=231){
 const {parts,T}=ctx
 const panel=document.createElement('canvas')
 panel.width=Math.round(w*density);panel.height=Math.round(h*density)
 const pen=panel.getContext('2d',{alpha:false})
 const paint=new T.CanvasTexture(panel)
 paint.colorSpace=T.SRGBColorSpace;paint.anisotropy=4
 const mat=new T.MeshBasicMaterial({map:paint,toneMapped:false})
 const graph=new T.Mesh(new T.PlaneGeometry(w,h),mat)
 graph.position.set(x,z,-y);graph.castShadow=false
 parts[index].pivot.add(graph)
 return fn=>{pen.save();fn(pen,panel.width,panel.height);pen.restore();paint.needsUpdate=true}
}
export function titratable(p,v=p.v){
 const c=10*(p.ca+1),d=(c-v)*.1/(20+v),h=Math.hypot(d,2e-7)
 return d>=0?-Math.log10((h+d)/2):14+Math.log10((h-d)/2)
}
export function plotTitration(g,w,h,p,mark){
 const v=p.v,ph=titratable(p),equal=10*(p.ca+1)
 g.scale(w/730,h/620)
 const X=v=>81+v*15.37,Y=ph=>529-ph*28.12
 const line=(a,b,c,d,ink='#27465d',width=2)=>{g.strokeStyle=ink;g.lineWidth=width;g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.stroke()}
 const label=(txt,x,y,size,col='#a3bbcc',align='center',bold=500)=>{
  g.fillStyle=col;g.font=bold+' '+size+'px system-ui,sans-serif';g.textAlign=align;g.textBaseline='middle';g.fillText(txt,x,y)
 }
 g.fillStyle='#0e2339';g.fillRect(0,0,730,620)
 g.fillStyle='#18344d';g.fillRect(0,0,730,107)
 label('pH',34,57,44,'#90cada','left',650)
 label(ph.toFixed(2),134,52,61,'#fbfdff','left',700)
 label(v.toFixed(1)+' mL',692,57,49,'#6fffe3','right',620)
 for(let j=0;j<=8;j++){
  line(X(j*5),Y(0),X(j*5),Y(14))
  if(j%2===0)label(j*5,X(j*5),568,37,'#aaccda')
 }
 for(let j=0;j<=14;j++){
  line(X(0),Y(j),X(40),Y(j),j===7?'#c7a96e':'#27465d',j===7?3:2)
  if([0,7,14].includes(j))label(j,39,Y(j),35,j===7?'#ffd37a':'#aaccda')
 }
 if(mark){
  g.setLineDash([9,8]);line(X(equal),Y(0),X(equal),Y(14),'#ce9d4a',3);g.setLineDash([])
 }
 g.beginPath();g.lineJoin='round';g.strokeStyle='#61e1ec';g.lineWidth=8
 for(let j=0;j<=800;j++){
  const v=j/20
  g.lineTo(X(v),Y(titratable(p,v)))
 }
 g.stroke()
 g.beginPath();g.fillStyle='#f49121';g.strokeStyle='#fff6e9';g.lineWidth=5
 g.arc(X(v),Y(ph),15,0,Math.PI*2);g.fill();g.stroke()
}

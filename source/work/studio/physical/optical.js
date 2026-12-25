import {desk,blue,navy,sky,mint,lime,amber,orange,red,violet,white,steel,alloy,black,tan,brass,pink,hi,warm,textInk,wet,oxide,min,max,sin,cos,sqrt,round,floor,ceil,abs,atan2,hypot,exp,PI,degree,between,clamp,dig} from '../src/discovery.js'
export async function optics(c,k){
 const d=await desk(c,'photon hardware')
 const {T,mesh,vial,root,piece,brick,box,ball,disk,rod,rig,hoop,poly,coil,vector,wire,broken,tube,imageSurface,ghost,map,plaque,fixed,steps,segment}=d
 const emitter=(x,y,z=0,a=0)=>{
   const g=rig(x,y,z);g.rotation.z=a
   piece('rayBox',-.419,0,0,1,0,g)
   const bead=ball(.109,orange,0,0,0,g,{emissive:0xffb833,emissiveIntensity:.981})
   return {g,bead}
 }
 const bench=(x,y)=>{
   piece('opticMount',x,0,0)
   rod([x,.172,0],[x,y,0],.053,steel)
 }
 if(k===35){
   piece('opticRail')
   const x=-2.707,z=2.717,Y=2.081,R=.674
   bench(x,Y-R);bench(0,.513);bench(z,.513)
   piece('slide',0,Y,0)
   const cut=new T.Shape([new T.Vector2(-.937,-1.547),new T.Vector2(.937,-1.547),new T.Vector2(.937,1.547),new T.Vector2(-.937,1.547)])
   const opening=new T.Path()
   opening.moveTo(-.162,-.124);opening.lineTo(0,.157);opening.lineTo(.162,-.124);opening.closePath();cut.holes.push(opening)
   const diaphragm=mesh(new T.ExtrudeGeometry(cut,{steps:1,depth:.067,bevelEnabled:false}),navy,-.03,Y,0)
   diaphragm.rotation.y=PI*.5
   const source=rod([x-.094,Y,0],[x+.061,Y,0],R,amber,root,{emissive:0xff9b22,emissiveIntensity:.47})
   const light=hoop(R,.053,brass,x,Y,0,true);light.rotation.y=PI*.5
   const screen=piece('slide',z,Y,0)
   brick(.074,3.063,1.878,steel,z,Y,0)
   const img=rod([z-.111,Y,0],[z-.044,Y,0],R,amber,root,{emissive:0xffc42d,emissiveIntensity:.637})
   const rays=[0,PI*.5,PI,PI*1.5].map(a=>rod([x,Y+sin(a)*R,cos(a)*R],[z,Y-sin(a)*R,-R*cos(a)],.019,orange))
   const text=plaque('圆形灯',[x,3.413,0],warm)
   return steps('光源 圆形光源上的每个点都能向孔发出光。|三角孔 观察来自边缘的光线如何穿过小孔。|屏上的像 轮廓主要由发光物体的形状决定。',i=>{
    img.visible=i===2;rays.forEach(o=>o.visible=i>0)
    text.set(['圆形灯','三角形小孔','像的轮廓'][i],[[x,3.391,0],[0,4.193,0],[z,4.196,0]][i])
   },{view:[-.706,.24,1],extent:[[-3.326,4.659,0],[3.529,0,0]]})
 }
 if(k===38){
   const Y=1.697,h=2.536,coinX=-.9
   piece('footplate',0,-1.104,0,[1.653,.67,1.237])
   brick(5.946,2.819,2.276,sky,0,.281,.018,.081,root,ghost(.224))
   brick(5.958,.074,2.239,sky,0,Y,.015,.031,root,ghost(.591))
   disk(.419,.084,brass,coinX,Y-h,0);hoop(.348,.024,tan,coinX,Y-h+.045,0)
   const coin=disk(.418,.067,brass,coinX,Y-h/1.33,.021,root,false,ghost(.49))
   const lines=[]
   for(const a of [.076,.226]){
     const hit=[coinX+h*Math.tan(a),Y,0]
     const b=Math.asin(1.33*sin(a))
     vector([coinX,Y-h,0],hit,orange,root,.026)
     vector(hit,[hit[0]+2.209*Math.tan(b),Y+2.209,0],red,root,.03)
     lines.push(broken(hit,[coinX,Y-(hit[0]-coinX)/Math.tan(b),0],mint))
   }
   const origin=plaque('硬币',[-2.15,-.661,.164],warm)
   const label=plaque('表观位置',[.571,.072,.122],wet)
   return steps('真位置 光从水中射到空气中。|反向延长 沿折射光反向看入水中。|虚像 比较硬币的真实位置和表观位置。',n=>{
    label.visible=coin.visible=n===2;lines.forEach(o=>o.visible=n>0)
   },{view:[.042,.206,1]})
 }
 if(k===41){
   piece('opticRail')
   const Y=2.101
   const lens=(x,y,r)=>{
     bench(x,y-r*1.101);piece('lensRing',x,y,0,r)
     const s=ball(1,sky,x,y,0,root,ghost(.435));s.scale.set(.241*r,1.041*r,1.041*r)
   }
   lens(-1.46,Y,.799);lens(2.587,Y,1.126)
   broken([-3.476,Y,0],[3.772,Y,0],navy)
   const left=-2.73,right=1.533,h=.284,x=-1.46,u=x-left,v=right-x,H=h*v/u
   const q=[left,Y+h,0],r=[right,Y-H,0]
   const specimen=vector([left,Y,0],q,red,root,.037);bench(left,Y-.049)
   const obj=vector([right,Y,0],r,blue,root,.039)
   const ray1=wire([q,[x,Y+h,0],r],.026,orange)
   const ray2=wire([q,[x,Y,0],r],.026,orange)
   const glass=rig()
   for(const slope of [-(h+H)/v,-H/v]){
     const y=Y-H+(2.587-right)*slope
     const target=[2.587,y,.017]
     rod(r,target,.023,orange,glass)
     vector(target,[3.814,y+1.227*(slope-(y-Y)/1.48),.017],orange,glass,.023)
   }
   const label=plaque('物镜',[x,3.584,0],hi)
   return steps('两组透镜 先找靠近物体的物镜。|中间像 观察光线通过物镜后在哪里会聚。|目镜 中间像作为目镜的物，目镜起放大作用。',i=>{
     ray1.visible=ray2.visible=obj.visible=i>0;glass.visible=i===2
     label.set(['物镜','中间实像','目镜'][i],[[x,3.586,0],[right,3.369,0],[2.628,3.884,0]][i])
   },{view:[-.296,.207,1],extent:[[0,4.33,0]]})
 }
 if(k===42||k===43){
   const rgb=k===43
   if(rgb){
    piece('footplate',0,0,0,[1.531,1,1.34])
    for(const s of [-1,1])rod([1.71*s,.041,-.35],[1.71*s,1.281,-.35],.093,steel)
    brick(5.325,4.414,.224,navy,0,2.689,-.16,.109)
    brick(5.069,4.181,.091,0x061021,0,2.705,-.02,.05)
    const colors=[0xff0000,0x00ff00,0x0000ff]
    const lamps=colors.map((col,i)=>{
     const x=1.484*(i-1)
     const n=disk(.197,.103,col,x,.319,.842,root,true)
     const ob=mesh(new T.CircleGeometry(1.165,84),col,...[[-.742,3.097,0],[.763,3.097,0],[0,1.843,0]][i])
     ob.position.z=.091+i*.008
     ob.material.dispose();ob.material=new T.MeshBasicMaterial({color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false})
     return ob
    })
    return steps('红光 先打开一个光源。|加入绿光 两束光的重合处出现什么颜色？|三原色 三种光等强叠加，观察中心区域。',n=>lamps.forEach((o,i)=>o.visible=i<=n),{view:[.21,.168,1]})
   }
   piece('opticRail')
   const {bead}=emitter(-2.691,1.927)
   bench(-3.051,1.847);bench(0,.628)
   const panel=rig(0,1.927,0,1,.31);panel.rotation.z=-PI*.25
   const paper=brick(.102,2.657,2.149,red,0,0,0,.039,panel)
   const ray=vector([-2.61,1.927,0],[-.134,1.927,0],blue,root,.052)
   const out=vector([-.09,1.927,0],[-.633,3.249,.279],red,root,.063)
   const label=plaque('白光',[-1.586,3.692,0],hi)
   return steps('白光 先观察白光照在红纸上。|蓝光 改用纯蓝光，环境没有其他光源。|反射 能进入眼中的红光来自哪里？',n=>{
     const color=n?blue:white
     for(const item of [bead,...ray.children])item.material.color.set(color)
     bead.material.emissive.set(color);paper.material.color.set(n?0x0b111c:red);out.visible=!n;label.set(['白光','纯蓝光','没有红光反射'][n])
   },{view:[-.473,.203,1],extent:[[1.633,4.267,0]]})
 }
 if(k===137){
   piece('opticRail',.424,0,0,[1.293,1,1])
   const y=2.314;emitter(-2.593,y)
   bench(-2.966,y);bench(-.927,.788);bench(2.661,.333)
   piece('slide',-.927,y,0)
   piece('slide',2.661,y,0,[1,1.228,1.743])
   const walls=[-1,1].map(j=>brick(.096,1.462,1.774,black,-.881,y+j*.923,0))
   rod([-2.619,y,0],[-.874,y,0],.047,red)
   const chart=imageSurface(3.143,3.711,2.581,y,0,root,412)
   chart.face.rotation.y=-PI/2
   const rays=[-1,1].map(()=>rod([0,0,0],[1,0,0],.014,orange))
   const title=plaque('单缝',[-.945,4.471,0],hi)
   return steps('单缝 保持激光波长和屏距不变。|缩窄 让两侧挡片靠近。|比宽度 比较中央亮纹两侧第一暗纹的位置。',n=>{
     const q=n===0?.488:n===1?.251:.158
     const W=.171/q
     walls.forEach((w,j)=>{const sign=j===0?-1:1;w.position.y=y+sign*(.731+q/2);segment(rays[j],[-.821,y,0],[2.542,y+sign*W,0])})
     chart.paint(({ctx})=>{
       for(let i=0;i<500;i++){
         const x=(i/500-.5)*3.72,f=x/W*PI
         const r=f===0?1:abs(sin(f)/f)
         ctx.fillStyle='rgb('+round(11+243*r**.864)+','+round(7+78*r**2)+','+round(22+32*r**2)+')'
         ctx.fillRect(-1.58,x,3.17,.012)
       }
     })
   },{view:[-.742,.308,1],extent:[[0,4.905,0]]})
 }
 if(k===138){
   piece('footplate',0,0,0,[1.671,1,.951])
   for(let i of [-1,1]){
    const x=2.293*i
    piece('bearing',x,.025,0);rod([x,.179,0],[x,4.419,0],.063,steel)
    for(let y of [.739,4.229])piece('cleat',x,y,0,.894)
   }
   for(let y of [.742,4.226])rod([-2.365,y,.027],[2.368,y,.027],.046,brass)
   const film=imageSurface(4.569,3.471,0,2.472,0,root,590)
   const dot=hoop(.211,.027,white,.662,1.724,.094,true)
   function draw(phase){
     film.paint(({ctx})=>{
       ctx.resetTransform()
       const {width:w,height:h}=ctx.canvas,tex=ctx.createImageData(w,h)
       for(let y=0;y<h;y++)for(let x=0;x<w;x++){
         const slope=y/h+.129*sin(x/w*3.15)+.044*sin(y/h*12+x/w*4.3)+.062*cos(5*x/w+10*y/h)
         const depth=(54+phase+598*slope)*1.33*2
         const i=(x+y*w)*4
         for(let m=0;m<3;m++)tex.data[i+m]=69+179*(.5-.5*cos(2*PI*depth/[630,543,462][m]))
         tex.data[i+3]=248
       }
       ctx.putImageData(tex,0,0)
     })
   }
   draw(0)
   const lbl=plaque('位置 A',[1.633,3.601,.284],hi)
   d.cursor(film.face,p=>{dot.position.set(p.x,p.y+2.472,.108);lbl.set('观察膜色')})
   return steps('白光入射 在膜面上移动圆环，观察不同区域。|换位置 薄膜前后两表面反射光的路程差不同。|改厚度 观察厚度改变后色带的变化。',n=>{
     dot.position.y=[1.373,2.787,2.787][n];draw(n===2?93:0);lbl.set(['位置 A','位置 B','厚度变化'][n])
   },{view:[.236,.148,1]})
 }
}

// Bind to Blender part names after batching. Label and surface share a
// definition. Selecting a region leaves unrelated experimental inputs alone.
function regions(c,model,entries){
 const groups=entries.map(()=>[])
 model.traverse(o=>{
  if(!o.isMesh)return
  const name=o.name.replace(/^batch_/,'')
  const i=entries.findIndex(([pat])=>pat.test(name))
  if(i>=0)groups[i].push(o)
 })
 for(const [i,[,title,body,extra,select,adjust]] of entries.entries()){
   if(!groups[i].length&&!extra)continue
   c.identify([groups[i],extra],title,body,select,adjust)
 }
}
export function flower(c,a,shell,nuts,[stigma,ovary,fruit,seeds,anther,petals]){
 const stage=['选择发育阶段','stage'],number=['调节胚珠数量','ov']
 regions(c,a,[
  [/^Stigma/,'柱头','雌蕊顶端接受花粉的部位。适宜的花粉落在柱头上，可以萌发出花粉管。',stigma,null,stage],
  [/^Style/,'花柱','连接柱头和子房。花粉管沿花柱向子房伸长。'],
  [/^Ovary/,'子房','雌蕊基部的膨大部分，内部着生胚珠。正常受精后，子房发育成果实，子房壁发育成果皮。',ovary,null,stage],
  [/^Ovule/,'胚珠','位于子房内，正常受精后可发育成种子。珠被发育成种皮。',null,null,number],
  [/^Anther/,'花药','是雄蕊的一部分，里面产生花粉。花药成熟后可开裂，释放花粉。',anther],
  [/^Filament/,'花丝','支撑花药，与花药一起组成雄蕊。'],
  [/^Grain/,'花粉','花粉从花药传到柱头的过程称为传粉。'],
  [/^Corolla|^Vein/,'花瓣','一朵花的全部花瓣组成花冠。鲜艳的花瓣有助于吸引传粉动物。',petals,null,stage],
  [/^Sepal/,'萼片','全部萼片组成花萼，花未开放时能保护内部结构。'],
  [/^Bract/,'苞片','着生在花附近的叶状结构。注意与萼片的位置作比较。'],
  [/^FlowerStem/,'花柄','支撑着花，并在花和植株之间运输物质。']
 ])
 c.identify([shell,fruit],'果实','由子房发育而来。图中外面的果皮包围并保护种子。',null,stage)
 c.identify([nuts,seeds],'种子','由胚珠发育而来。在每枚胚珠都正常受精和发育的情况下，种子数与胚珠数相等。',null,number)
}
export function pore(c,g,tags){
 const opening=['调节气孔开度','open']
 regions(c,g,[
  [/^GuardNucleus|^Nucleolus/,'细胞核','保卫细胞也有细胞核，其中储存着遗传信息。'],
  [/^Chloroplast|^PlastidGlint/,'叶绿体','绿色小体是保卫细胞中的叶绿体。可与周围普通表皮细胞比较。'],
  [/^GuardCell/,'保卫细胞','一对保卫细胞围成气孔。吸水膨胀时通常使气孔张开，失水时开度减小。',tags[0],null,opening],
  [/^Pavement|^Epidermis/,'表皮细胞','紧密排列，保护叶片内部组织。观察它们与保卫细胞在形状上的差异。'],
  [/^Cavity/,'气孔','气体交换和水蒸气散失的通道。改变开度，比较水蒸气的散失情况。',tags[1],null,opening]
 ])
}
export function scope(c,g){
 const lens=['调节物镜倍数','a'],scale=['调节基准直径','k']
 regions(c,g,[
  [/^Eyepiece/,'目镜','靠近眼睛，进一步放大物镜所成的像。总放大倍数等于目镜倍数乘以物镜倍数。',null,null,lens],
  [/^Objective|^NoseEnd/,'物镜','靠近标本。目镜不变时，物镜的放大倍数越高，视野直径越小。',null,null,lens],
  [/^Turret/,'转换器','装有多枚物镜。转动转换器，可以选用不同倍数的物镜。',null,null,lens],
  [/^FocusKnob/,'调焦旋钮','调节物镜与标本之间的距离，使物像清晰。'],
  [/^Clamp/,'压片夹','将玻片固定在载物台上，减小标本的移动。'],
  [/^Slide/,'玻片标本','被观察的材料放在载玻片上。图中标本区域位于物镜下方。',null,null,scale],
  [/^Stage/,'载物台','用于放置玻片，中间的通光孔让光线通过标本。'],
  [/^Condenser/,'聚光器','将照明光线会聚在标本上，使视野获得合适的照明。'],
  [/^Lamp|^Switch/,'光源','照亮标本。提高放大倍数后，常需要重新调节视野亮度。'],
  [/^Foot|^RubberFeet|^BaseLip/,'镜座','支撑整个显微镜，使观察时仪器保持稳定。'],
  [/^Head|^Support|^Rack|^ArchInlay/,'镜架','支撑光学部件和载物台，使各部分保持相对位置。']
 ])
}
export function airways(c,model,ribs,tags=[],graph=false){
 const volume=['调节潮气量',graph?'k':'v'],speed=['调节呼吸频率',graph?'a':'rate']
 regions(c,model,[
  [/^Diaphragm|^Fibres/,'膈肌','吸气时膈肌收缩，顶部下降，胸腔容积增大。呼气时膈肌舒张，顶部上升。',tags[2],null,volume],
  [/^Bronchioles|^Branch/,'细支气管','支气管在肺内逐级分支，形成细小的通气管道。'],
  [/^Bronchus/,'支气管','气管下端分成左右两支，分别进入两肺。'],
  [/^Cartilage|^Throat|^Opening/,'气管','连接喉和支气管的通道，软骨有助于维持管腔通畅。',tags[0],null,speed],
  [/^LungVessel/,'肺内血管','血液经肺动脉流向肺泡周围的毛细血管，完成气体交换后汇入肺静脉。'],
  [/^PulmonaryLobe|^Fissure/,'肺','呼吸系统的主要器官。肺内有大量肺泡，气体在肺泡与毛细血管之间进行交换。',tags[1],null,volume]
 ])
 c.identify(ribs,'肋骨与胸廓','肋骨参与构成胸廓。吸气时肋骨上提，胸廓扩大，肺随之扩张。',null,volume)
}
export function renalParts(c,model,tags,kidney){
 const jump=start=>()=>c.params({start}),item=['选择追踪物质','item']
 regions(c,model,[
  [/^Tuft/,'肾小球','由入球小动脉分支形成的毛细血管球。水和部分小分子物质可滤入肾小囊。',tags[0],jump(20),item],
  [/^Capsule|^Rim|^Interior/,'肾小囊','囊腔收集经肾小球滤过的原尿，并与肾小管相通。',null,jump(20)],
  [/^Collecting/,'集合管','接收来自多条肾小管的液体。部分水还会被重吸收，液体流向肾盂。',tags[2],jump(96)],
  [/^Tubule|^BrushBorder|^Lumen/,'肾小管','原尿流经这里时，大部分水、全部葡萄糖和部分无机盐等通常会被重吸收。',tags[1],jump(52),item],
  [/^Incoming|^Arteriole/,'入球小动脉','血液经入球小动脉流入肾小球。',null,jump(0)],
  [/^Outgoing/,'出球小动脉','血液由肾小球汇入出球小动脉，再流向肾小管周围的毛细血管。'],
  [/^Peritubular|^Capillary|^VenousReturn|^Venule/,'肾小管周围的血管','经肾小管重吸收的水和溶质进入血液，随血液循环运输。',tags[4],jump(97)]
 ])
 c.identify([kidney,tags[3]],'肾脏剖面','图中放大的肾单位由肾小球、肾小囊和肾小管构成，是形成尿液的基本单位。',jump(0),item)
}

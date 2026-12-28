"""Exhibit-specific classroom comparisons. Keep the original opening state."""
import re
from pathlib import Path as P
root=P(__file__).resolve().parent
def contrasts(subject):
 out={}
 for line in (root/'contrasts.txt').read_text().splitlines():
  row=line.strip()
  if not row or row.startswith('#'):continue
  if row.startswith('['):
   part=row.strip('[]')
   continue
  if part!=subject:continue
  name,title,second,third,hint,notes=row.split('|')
  steps=[s for s in re.split('(?<=[？。])',notes) if s]
  assert len(steps)==3 and name not in out,(name,steps)
  def pair(txt):
   intro,a,k=txt.split(',')
   return [intro,dict(a=float(a),k=float(k))]
  out[name]=dict(front=title,others=[pair(second),pair(third)],hint=hint,steps=steps,toggle='显示辅助标注')
 for key,label in {
  'solutionDrop':'标出 S = 40 g 的参照线','weakPh':'显示 pH 与稀释倍数标注','yieldLimit':'显示限量连线与读数',
  'periodAtom':'标出丰度与相对原子质量','freeEnergy':'标出两项与实验条件','rateCurve':'显示区间割线与读数',
  'vTime':'显示速度与时间标记','impulsePlot':'显示力与时间图','resistance':'显示压力与摩擦力图','elasticWave':'显示回复力图',
 }.items():
  if key in out:out[key]['toggle']=label
 def patch(key,op,toggle=None,**props):
  item=out.setdefault(key,{})
  if op:item['hint']=op
  if toggle:item['toggle']=toggle
  item.update(props)
 if subject=='math':
  patch('derivativeSlope','拖动蓝点看切线，切换导函数检查同一处的导数','标出递减段与临界点',question='三次函数在哪些区间递减？比较切线的斜率和导函数在横轴两侧的符号。')
  patch('frequency','点硬币更换样本，竖拖调整正面概率，播放观察频率变化')
  patch('vennExplorer','横拖橙圈移动，拖底部绿点调半径。按圆形编号牌的中心判断归属。')
  patch('pythagoras','横拖蓝点、竖拖绿点，对照三个正方形的面积')
  patch('complexRotation','拖动箭头改变坐标，点左侧旋钮切换四种变换')
  patch('vectorParallelogram','拖两支箭头或两侧滑块，观察绿色的和向量')
  patch('linear','橙点调截距，紫点调斜率，也可以拖动两侧标尺')
  patch('quadratic','拖顶点平移，拖紫点或左边的滑块改变开口')
 if subject=='chem':
  patch('ppt','点两支滴管增加对应离子，观察沉淀和剩余量',steps=['每一对紫色与橙色离子代表一个碳酸钙计量单位。','保持碳酸根数目不变，增大钙离子数目。','显示旁观离子，检查沉淀形成前后的电荷守恒。'])
  patch('dilution','点进水瓶或拖右杯调整加水量，比较两杯的紫色标记')
  patch('saltFraction','点盐瓶加盐，拖量杯调水量，橙色弧线表示食盐占比')
  patch('phColor','拖烧杯或点色块调 pH，点试剂瓶换指示剂','显示 pH 与颜色标注')
  patch('valence','拖动托盘试填化合价，点立柱切换化学式')
  patch('crystals','横拖烧杯改变温度，比较曲线和投料折算线的位置')
  patch('purityBar','每杯占 5%，点击瓷杯改变纯度，上下拖底座改总质量','显示成分质量与每份质量')
  patch('relativeMass','点模型增加分子数，点底座更换物质，按单个分子核对相对分子质量','显示分子数和质量标注')
  patch('molarity','上拖容量瓶改变体积，点按换溶质，竖拖读数屏调物质的量')
  patch('equilibriumShift','横拖反应器改变时刻，点按切换扰动，比较浓度曲线')
  patch('carbonRail','点击左端碳碳键比较单键、双键和三键','显示化学式与键型')
  patch('dynamicEquilibrium','点反应器切换平衡常数，上下拖屏幕调总浓度',steps=['从纯 A 开始播放，记录两条速率曲线怎样接近。','选择从平衡组成开始，比较两条速率线和两种物质各自的浓度。','切换到纯 B，比较三个预设趋近的浓度。'])
  patch('weakPh',None,conclusion='25 ℃ 下按理想稀溶液估算，忽略水电离的贡献。x 为稀释倍数的常用对数，体积扩大到十倍时 pH 约增加 1。两杯只展示取样后的对照，色彩用于区分酸性强弱。计算限于本例的浓度范围。')
  patch('periodAtom',None,conclusion='用 100 个球表示原子数比例。虚拟元素的两种同位素相对原子质量分别取 35 和 m。p 为较重者的原子数分数，25% 应代入 0.25。平均值按原子数分数加权。')
 if subject=='phy':
  patch('uniform','横拖小车调整速度，播放后比较两车的距离',steps=['选择两车同向出发的方案，在第 2 秒比较路程。','拖动进度条到第 4 秒，观察两车间距。','将车速调成相同，观察两车能否保持并行。'])
  patch('energy','拖动橙色游标改变上抛初速度，观察三个量的相对高度')
  patch('pressure','横拖底板调接触面积，点砝码增大压力，比较蓝色箭头')
  patch('internal','左右拖动外接电阻，观察端电压随电流的变化')
  patch('coulomb','横拖右球改变间距，点两球分别改变电荷')
  patch('doubleSlit',None,steps=['波长和屏距保持不变，记下缝距 0.40 mm 时的亮纹间距。','将缝距调到 0.20 mm，数出同样宽度内的亮纹。','比较两次的条纹间距，说明它和缝距的关系。'])
  for key in ('melting','boiling'):
   patch(key,None,steps=['选择「标准加热」，记录温度开始保持不变的时刻。','在温度不变时暂停，观察杯中物质的状态。','分两次改变质量和加热功率，比较完成同一过程的用时。'])
 return out

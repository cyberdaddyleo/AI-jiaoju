"""Molecular cabinet. Principal axes of the authored conformers are oriented
for projection. Every bond, select group and position is kept in model space.
The offline scene stores the finished mesh; RDKit is not a runtime dependency.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lattice import *
catalog=json.loads((HERE.parent/'physical'/'species.json').read_text())
def subscript(s):return s.translate(str.maketrans('0123456789-+','₀₁₂₃₄₅₆₇₈₉⁻⁺'))
def aim(sample,dist,roll):
 a=np.array([v[1:] for v in sample['atoms']])
 heavy=np.array([v[1:] for v in sample['atoms']if v[0]!='H'])
 if len(heavy)>2:
  _,_,vv=np.linalg.svd(heavy-heavy.mean(axis=0))
 else:_,_,vv=np.linalg.svd(a-a.mean(axis=0))
 if (heavy[1]-heavy[0]).dot(vv[0])<0:vv[0]*=-1
 if np.linalg.det(vv)<0:vv[-1,:]*=-1
 # A small non-zero turn makes the white hydrogens legible in the default view.
 r=rot(.13+roll*.037,.068,.203)@rot(pi/2)@M(vv.tolist())
 pts=[r@V(q)for q in a]
 lo=np.min(pts,axis=0);hi=np.max(pts,axis=0)
 scale=min(1.61,dist/(hi[0]-lo[0]+.848),4.113/(hi[2]-lo[2]+.845))
 return [(p-V((hi+lo)/2))*scale for p in pts],scale
def moleculeSet(key,title,names,options,quiz,tags,formula,group='有机',level='高中'):
 obj=glasswork(key,title,group,level,(.319,.347,1),1.047)
 preset,selected=options[0][0],0
 poses=[];hues=['ad5019','1d6586','637796','1b758a']
 for i,(name,txt) in enumerate(names):part(name,txt,(0,0,0),(0,0,0),hues[i],'porcelain',minor=i==2)
 for j,(label,code,feature,labelNotes,more)in enumerate(options):
  obj.variant=j
  data=catalog[code]
  centers,k=aim(data,6.13,j)
  featured=set(feature)
  allEls=[v[0]for v in data['atoms']]
  mapping={i:0 if i in featured else 2 if a=='H'else 1 for i,a in enumerate(allEls)}
  groups=[[i for i in mapping if mapping[i]==t]for t in [0,1,2]]
  assert min(map(len,groups)),(label,groups)
  aPin=centers[feature[0]]
  bPin=max((centers[i]for i in groups[1]),key=lambda p:(p-aPin).length-.53*p.y)
  hPin=max((centers[i]for i in groups[2]),key=lambda p:min((p-aPin).length,(p-bPin).length)-.51*p.y)
  balls=[[],[],[]]
  for i,el in enumerate(allEls):
   pos=centers[i]
   col={'C':carbon,'O':'ed321e','H':'e8f3fa','N':'185fd4','Cl':'35ab29','S':'e09d23','F':'23bea2'}[el]
   if el=='C' and not mapping[i]:col='11687f'
   r={'C':.412,'O':.396,'N':.41,'H':.263}.get(el,.453)*k
   piece(mapping[i],'porcelain')
   atom(pos,r,col,25 if el=='H'else 32,16 if el=='H'else 21)
   balls[mapping[i]].append(THREE(pos))
  piece(3,'steel')
  bonds=[];arom=set()
  for a,b,m in data['bonds']:
   x,y=centers[a],centers[b];d=(y-x).normalized()
   if m==1.5:arom|={a,b};m=1
   w=(.073 if m==1 else .059 if m==2 else .045)*k
   link=not mapping[a] or not mapping[b]
   strong=not mapping[a] and not mapping[b]
   ext=allEls[a]=='H'or allEls[b]=='H'
   if m>1 or not ext:bonds.append((x+y)/2)
   # Offset multiple bonds perpendicular to the view plane and bond, so
   # the initial angular separation is clear even with a tilted molecule.
   u=d.cross(V((.319,-1,.347))).normalized()
   for m0 in range(int(m)):
    side=u*(m0-(m-1)/2)*(.182 if m==2 else .144)*k
    c='efa63f' if strong or (link and not ext) else '9fb2c1'
    join(x+side,y+side,w,c,14,'gold' if link else 'steel')
    for a1 in ([.409,.638]if not ext else [.53]):
     ring(x.lerp(y,a1)+side,w*1.038,w*.194,'ffdd95' if link else 'd6e6ed',16,6,d,kind='steel')
  if len(arom)==6:
   arc=[centers[i]for i in sorted(arom)]
   center=sum(arc,V())/len(arc)
   ring(center,.763*k,.038*k,'d8932e',60,9,(arc[1]-arc[0]).cross(arc[2]-arc[0]),kind='gold')
  bPt=max(bonds,key=lambda p:min((p-aPin).length,(p-bPin).length,(p-hPin).length)-.085*p.y)
  formulaLine=subscript(data['formula']) if code!='polymer' else '局部链段'
  pins=[THREE(v)for v in [aPin,bPin,hPin,bPt]]
  poses.append(dict(name=label,formula=formulaLine,text=labelNotes,detail=more,pins=pins,balls=balls))
  if j==0:
   for partDef,pos in zip(obj.parts,pins):partDef['pin']=pos
 question,choices,why=quiz
 obj.study(tags,question,formula,choices,why,steps=['点选「'+names[0][0]+'」，在模型上找它的相邻原子。','用「切换分子」对照'+options[0][0]+'与'+options[1][0]+'。','转动观察遮在背面的基团，调节原子半径，再解释空间关系。'],layers=False,first=0,organic=True,variants=poses,controls=[select('compound','选择示例',[v['name']for v in poses]),slider('radius','原子半径',72,166,100,'%')],presets=[[p['name'],dict(compound=i)]for i,p in enumerate(poses[1:],1)]+[['放大原子',dict(radius=145,part=1)]],defaultTitle=preset,hint='转动分子 · 点选关键原子与键 · 拖动原子调整半径')
 obj.export()
def groupLabels(a,b,u,v,other='相邻原子间的短棒表示化学键，颜色仅用于强调连接位置。'):
 return [(a,u),(b,v),('氢原子','白色小球代表氢。旋转到背面，留意正视图中彼此遮挡的氢原子。'),('化学键',other)]
def example(name,key,indices,desc,detail=''):
 return name,key,indices,desc,detail
def chainBonds():
 moleculeSet('chainBonds','碳碳键 · 单键、双键与三键',
 groupLabels('左端碳','右端碳','先数与这颗碳相连的氢，再数两个碳原子间的共用电子对。','比较另一个碳原子的连接数。两端对称，但不同碳碳键所对应的氢数不同。','两颗碳之间分别用一、二、三条平行短棒表示单键、双键和三键。'),
 [example('乙烷','ethane',[0],'C—C 单键，两个碳原子各连三个氢。','每个碳附近的四根键近似伸向四面体的四个顶点。'),
  example('乙烯','ethene',[0],'两个碳共用两对电子，形成双键。','六个原子近似处于同一平面。'),
  example('乙炔','ethyne',[0],'C≡C 三键，每个碳只再连一个氢。','四个原子在同一直线上。')],
 ('乙烷、乙烯、乙炔中，哪一个分子的全部原子共线？',['乙炔','乙烯','乙烷'],'乙炔中，两个碳原子以三键相连，H—C≡C—H 呈直线形。'),'炔 烃 乙烷 乙烯 乙炔 键角 杂化 共线','C₂H₆　→　C₂H₄　→　C₂H₂')
def esterSeries():
 moleculeSet('esterSeries','醇、酸和酯 · 含氧官能团',
 groupLabels('含氧部分','烃基','先找红色的氧原子，再看它与相邻原子之间是单键还是双键。','关注碳原子怎样连接到含氧基团。'),
 [example('乙醇','ethanol',[2],'羟基中的氧与碳、氢各形成一个单键。','乙醇中羟基与乙基相连。'),
  example('乙酸','ethanoic',[2,1,3],'羰基与羟基连在同一个碳上，整体构成羧基。','羧基直接连着一个甲基。'),
  example('乙酸乙酯','acetate',[3,2,1],'酯基中有 C＝O 和 C—O—C 的连接。','酯基两侧分别连着甲基和乙基。')],
 ('乙酸乙酯分子与乙酸相比，哪项表述正确？',['酯基上没有羟基氢','少了一个氧原子','没有碳氧双键'],'乙酸乙酯的酯基中，单键氧连着两个碳。乙酸与乙酸乙酯都含两个氧原子。'),'羧基 羟基 酯基 官能团 氧 分子结构 乙醇 乙酸 乙酸乙酯','醇：—OH　羧酸：—COOH　酯：—COO—')
def carbonBranches():
 moleculeSet('carbonBranches','碳链与支链 · 寻找主链',
 groupLabels('标记的碳','其余碳原子','蓝绿色标记强调要追踪的碳原子。拐弯后仍然可以属于一条连续主链。','深色球也是碳。不要跳过分支处的碳，也不要把它重复数两次。'),
 [example('正丁烷','butane',[1,2],'四个碳可以连成一条连续的主链。','弯折的碳链不一定带有支链。'),example('异丁烷','isobutane',[1,3],'中心碳连着三个甲基，最长链只有三个碳。','其名称为 2-甲基丙烷。'),example('2-甲基丁烷','methylbutane',[2,4],'选择包含四个碳的连续路径，再让支链获得较小位次。','从靠近支链的一端编号。')],
 ('2-甲基丁烷中，最长连续碳链上有几个碳原子？',['4 个','5 个','3 个'],'五个碳原子中有一个为支链甲基。按最长连续碳链确定母体，得到 2-甲基丁烷。'),'烷烃 同分异构 碳链 支链 甲基 主链 命名','比较同分异构体　正丁烷与异丁烷都为 C₄H₁₀')

def phenolChoice():
 moleculeSet('phenolChoice','酚与醇 · 羟基连在哪里',
 groupLabels('含氧部位','芳香骨架','跟着 O—H 键找到氧，看氧的另一侧直接连接什么原子。','圆环强调苯环中离域的 π 电子，不表示中心还有一个原子。'),
 [example('苯酚','phenol',[0],'羟基直接连接苯环，属于酚。','苯环上有一个氢被羟基取代。'),
  example('苯甲醇','benzyl',[0,1],'羟基在侧链上，羟基氧与苯环之间多一个碳。','—CH₂OH 连接在苯环上，属于醇。'),
  example('苯甲酸','benzoic',[2,1,0],'羟基氧连接的是羰基碳，整个基团是羧基。','苯环连接的是 —COOH。')],
 ('苯酚和苯甲醇中，羟基氧与苯环上的碳直接相连的是哪一种？',['苯酚','苯甲醇','两者都是'],'羟基连在芳香环碳上时属于酚羟基，苯甲醇的羟基与侧链中的饱和碳相连。'),'羟基 苯甲醇 苯酚 苯甲酸 芳香族 苯环 酚羟基','C₆H₅OH　与　C₆H₅CH₂OH')
def carbonyl():
 moleculeSet('carbonyl','醛与酮 · 羰基的两端',
 groupLabels('羰基','相邻烃基','红色氧与碳通过双键相连，组成羰基。注意羰基碳是不是还连着氢。','分别数一数有多少个碳直接与羰基碳连接。'),
 [example('丙醛','propanal',[3,2],'羰基碳在碳链末端，直接连着一个氢。','整个 —CHO 是醛基。'),
  example('丙酮','propanone',[2,1],'羰基碳两侧分别连着一个甲基。','羰基碳不直接连氢。'),
  example('乙醛','acetaldehyde',[2,1],'乙醛中也能找到与氢相连的羰基碳。','乙醛比丙醛少一个 —CH₂—。')],
 ('丙醛、丙酮的分子式都是 C₃H₆O，哪一个的羰基碳直接连接氢原子？',['丙醛','丙酮','两种都没有'],'丙醛有 —CHO，羰基碳连接一个氢。丙酮的羰基碳来自链的中间，连接两个碳。'),'羰基 醛基 乙醛 丙醛 丙酮 醛酮 同分异构','CH₃CH₂CHO　与　CH₃COCH₃')
def glycineForms():
 moleculeSet('glycineForms','甘氨酸 · 得失质子',
 groupLabels('含氮端','含氧端与碳链','氮原子是蓝色。数一下与它连接的氢原子，比较含氮端接受质子前后的变化。','看两个氧原子附近有没有羧基氢。羧酸根的两个 C—O 键具有离域特征，单、双棒只画一种形式。'),
 [example('结构简式对应模型','glycine',[0],'常用结构简式写作 H₂N—CH₂—COOH。','这里展示官能团的写法。接近中性的水溶液中甘氨酸主要为两性离子。'),
  example('阳离子形式','glycinium',[0],'在酸性较强时，—NH₃⁺ 一端带正电。','—COOH 整体不带电，总电荷为 +1。'),
  example('阴离子形式','glycinate',[0],'在碱性较强时，含氮端可写为 —NH₂。','—COO⁻ 带负电，总电荷为 −1。')],
 ('按甘氨酸的常用结构简式 H₂NCH₂COOH 判断，哪一端能接受质子形成 —NH₃⁺？',['氨基端','羧基碳','亚甲基上的氢'],'氨基中的氮能接受质子，羧基可释放质子。真实水溶液中不同离子形式所占比例随 pH 改变。'),'氨基酸 氨基 羧基 甘氨酸 两性 质子','H₃N⁺CH₂COOH　⇌　H₃N⁺CH₂COO⁻　⇌　H₂NCH₂COO⁻')
def esterCount():
 moleculeSet('esterCount','甘油与三酯 · 追踪连接点',
 groupLabels('甘油碳链','含氧支路','蓝绿色的三个碳标出甘油的主体。找到各自与氧相连的部位。','甘油有三个羟基。三酯模型中要找的是三处 —C(＝O)—O—。'),
 [example('甘油','glycerol',[2,1,4],'三个碳各连着一个羟基。','末端两个碳分别连着两个氢，中间碳只连一个氢。'),
  example('三乙酸甘油酯','lipid',[5,4,6],'这个短链三酯用来观察酯基的位置。','每处酯基有两个氧。普通油脂中的酸链通常比这个示意长。')],
 ('1 mol 普通甘油三酯含多少 mol 酯基？',['3 mol','1 mol','6 mol'],'甘油有三个羟基，形成三酯后有三个酯基。每个酯基中有两个氧原子，不能直接把氧原子数当成酯基数。'),'甘油 脂肪酸 酯基 三酯 三乙酸甘油酯 油脂','1 个甘油骨架　对应　3 个酯基')
def monomerChoice():
 moleculeSet('monomerChoice','从单体到链段 · 识别支链',
 groupLabels('碳链主干','支链与相邻碳','先看蓝绿色部分，再追踪双键连接的两个碳在链段中的位置。','找到碳链上伸出的甲基支链。链段两端用氢封端，仅用于看局部连接关系。'),
 [example('丙烯','propene',[1,2],'双键碳将成为主链的一部分，甲基保留为侧基。','丙烯的一个双键碳连接甲基。'),
  example('聚丙烯局部示意','polymer',[4,0,1,3,6,7,8],'看中间的 —CH₂—CH(CH₃)— 单元，两侧只展示局部结构。','甲基支链隔一个主链碳重复，有限链段两端加氢。')],
 ('—CH₂—CH(CH₃)— 所对应的加聚单体是什么？',['丙烯','乙烯','乙烷'],'保留支链位置，在一个链节对应的两个主链碳之间还原双键，得到 CH₂＝CHCH₃。'),'单体 烯烃 聚合物 链节 加聚 丙烯 聚丙烯','CH₂＝CHCH₃　→　[—CH₂—CH(CH₃)—]ₙ')
def sixRing():
 moleculeSet('sixRing','六个碳 · 开链、环与平面',
 groupLabels('相邻的碳','其余四个碳','这里用蓝绿色标出一对相邻碳，从这两个位置出发，沿着碳骨架走一遍。','分别对照开链、椅式环和平面六元环。'),
 [example('正己烷','hexane',[2,3],'一条有六个碳的连续开链。','相邻碳之间均为单键。'),
  example('环己烷','cyclohexane',[2,3],'六碳环并不平，旋转看椅式构象的起伏。','每个碳再连两个氢。'),
  example('苯','benzene',[2,3],'六个碳原子共面，每个碳只连一个氢。','中间的圆圈用来帮助理解离域成键。')],
 ('下列哪一种分子中的六个碳原子一定处于同一平面？',['苯','正己烷','椅式环己烷'],'苯具有平面正六边形碳骨架。环己烷的椅式构象具有空间起伏，正己烷的构象可改变。'),'正己烷 环己烷 苯 芳香性 共面 碳骨架','C₆H₁₄　·　C₆H₁₂　·　C₆H₆')
def alcohols():
 moleculeSet('alcohols','一元醇与多元醇 · 数羟基',
 groupLabels('羟基所在位置','碳链部分','红球分别代表羟基的氧，先找每个氧所连的氢。','从一个碳原子向四周看，判断它连着几个氧原子。'),
 [example('乙醇','ethanol',[2],'只有一个羟基，属于一元醇。','在两个碳中，只有一个直接与羟基相连。'),
  example('乙二醇','glycol',[0,3],'可以找到两个羟基。','两个碳各与一个羟基连接。'),
  example('丙三醇','glycerol',[0,3,5],'三个羟基分别连接在三个碳上。','丙三醇又称甘油。')],
 ('乙醇、乙二醇和甘油中，每个分子含有两个羟基的是哪一种？',['乙二醇','乙醇','甘油'],'乙二醇的结构简式为 HOCH₂CH₂OH，两个羟基位于两个不同的碳上。'),'乙醇 二元醇 乙二醇 甘油 丙三醇 羟基','乙醇 1 个　　乙二醇 2 个　　甘油 3 个')


# MOLECULES
if __name__=='__main__':
 for f in [chainBonds, esterSeries, carbonBranches, phenolChoice, carbonyl, glycineForms, esterCount, monomerChoice, sixRing, alcohols]:
  if active(f.__name__):f()
 publish('chem','OrganicCases','series-')

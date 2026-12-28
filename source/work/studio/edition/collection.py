
"""Build the projection-only library. Discard the activity definitions, not just their buttons."""
from pathlib import Path as P
import re,json
from .teaching import contrasts
from .shelf import arrangement
root=P(__file__).resolve().parent
def contents(k):
 return [m for prefix in ['','models-','series-','studio-','count-','curve-','other-'] if (p:=root/(prefix+k+'.json')).exists() for m in json.loads(p.read_text())]
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def assets(k):return ' '.join(dict.fromkeys('v4_'+m.get('asset',m['id']) for m in contents(k)))
def collect(k,h):
 removed=[0,0]
 def keep(a):
  s=a[2].lstrip()
  if s.startswith(('buildUnit(','addReason(')):
   removed[int(s.startswith('addReason('))]+=1
   return ''
  return a[0]
 h=re.sub(r'<script data-model="([^"]+)">([\s\S]*?)</script>',keep,h)
 assert not sum(removed),(k,removed)
 # Import only playable scenes into a fresh namespace. Never rewrite an
 # earlier edition's saved decks, including decks with retired activities.
 h=re.sub(r"const storeKey='(.*?)', memory=",lambda a:"const formerKey='"+a[1]+"',storeKey='laoba.v4."+k+"', memory=",h)
 h=h.replace('let local=JSON.parse(localStorage.getItem(storeKey))','let local=JSON.parse(localStorage.getItem(storeKey)||localStorage.getItem(formerKey))')
 h=re.sub(r"^const kindList=.*$", "const kindList=['全部'];",h,flags=re.M)
 h=h.replace("${segment('lessonType',kindList,lessonType)}",'')
 if "$('#ixType').hidden=true" not in h:
  h=h.replace("$('#ixType').innerHTML=kindList.map","$('#ixType').hidden=true;$('#ixType').innerHTML=kindList.map")
 if k=='phy':
  h=h.replace("{...resistance('r1','电阻 R₁','blue'),section:'两个电阻'},resistance('r2','电阻 R₂','orange')","{key:'on',label:'开关 S',options:[[1,'闭合'],[0,'断开']]},resistance('r1','电阻 R₁','blue'),resistance('r2','电阻 R₂','orange')")
 h=h.replace('搜索题目、例子或知识点','搜索模型、实验或知识点')
 h=h.replace("toggle:'对照基准图像'", "toggle:'基准曲线与辅助标注'")
 h=h.replace("'读图位置'", "'观察变量'").replace("'改变条件'", "'对照条件'")
 anchor='const library=()=>order.filter(id=>models[id]).map(id=>models[id]);'
 assert h.count(anchor)==1
 # The earlier modern physics chapter was added late, after library().
 # All chapter membership is now derived from model metadata in one pass.
 h=h.replace("families['近代']='';","").replace("setScene(defaultScene('lever'));","setScene(defaultScene(order[0]));")
 new=contents(k)
 if new:
  anchor2='if(!different)return;stop();t=0;if(defer)scheduleUpdate();else refresh();'
  assert anchor2 in h and 'function syncInputs(){' in h
  h=h.replace(anchor2,'if(m.gallery&&exhibitSync(m.id,p,vals))different=true;'+anchor2)
  h=h.replace('function syncInputs(){','function syncInputs(){if(m.gallery)exhibitSync(m.id,p);')
  thumb=root/('preview-'+k+'.json')
  previews=json.loads(thumb.read_text()) if thumb.exists() else {}
  blocks=['<script>'+(root/'register.js').read_text()+'</script>']
  for item in new:
   assert item['id'].isalnum() and len(item['parts'])>=3 and len(item['quiz'])==4
   if item['id'] in previews:item['poster']=previews[item['id']]
   blocks.append('<script data-model="'+item['id']+'">addDemonstration('+dump(item)+')</script>')
  marker='<script>function studentView('
  assert marker in h
  h=h.replace(marker,''.join(blocks)+marker)
 h=h.replace(anchor,"""
{
 const changes="""+dump(contrasts(k))+"""
 for(const [id,{front,others,...properties}] of Object.entries(changes)){
  const item=models[id]
  if(!item&&launch?.projection)continue
  if(!item)throw new Error('教具缺失 '+id)
  Object.assign(item,properties)
  if(others)item.presets=[[front,item.presets[0][1]],...others]
 }
 const previous=Object.keys(families)
 const genuine=id=>Object.hasOwn(models,id)&&!models[id].reason&&!models[id].unit
 const {feature,labels,merges}="""+dump(arrangement(k))+"""
 const certified=[...new Set([...feature,...order,...Object.keys(models)])].filter(id=>id!=='customAI'&&genuine(id))
 for(const id of certified){
   const o=models[id],before=o.group,topic=labels[id]||merges[before]||before
   if(topic!==before){
     o.group=topic
     o.tags=[o.tags||'',before].join(' ')
     if(o.gallery)o.gallery.group=topic
   }
 }
 order.splice(0,order.length,...certified)
 for(const key of previous)delete families[key]
 for(const key of new Set([...previous,...order.map(id=>models[id].group)])){
   const members=order.filter(id=>models[id].group===key)
   if(members.length)families[key]=members.join(' ')
 }
 db.fav=db.fav.filter(id=>genuine(id))
 db.decks=db.decks.filter(d=>Array.isArray(d?.scenes)).map(d=>({...d,scenes:d.scenes.filter(s=>s&&genuine(s.id))})).filter(d=>d.scenes.length)
}
"""+anchor)
 # Heat maps of drill themes are deliberately absent from both indexes.
 h=h.replace('搜题目、知识点','搜索教具、知识点')
 h=h.replace('setScene(defaultScene(order[0]));','if(launch?.projection)setScene(launch.scenes[0]);else setScene(defaultScene(order[0]));')
 return h


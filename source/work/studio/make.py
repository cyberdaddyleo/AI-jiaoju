from pathlib import Path as P
import json,base64,gzip,os,re,subprocess,shutil,sys
B=P(__file__).parent.resolve()
os.chdir(B)
P('qa').mkdir(exist_ok=True)
OUT=B.parent.parent/'outputs'
keys={'zh':('语文','Chinese','human'),'math':('数学','Math','human'),'en':('英语','English','human'),'phy':('物理','Physics','physical'),'chem':('化学','Chemistry','physical'),'bio':('生物','Biology','life'),'geo':('地理','Geography','life')}
def read(s):return P(s).read_text()
def enc(d):return base64.b64encode(d).decode()
def pack(s):
 if type(s)==str:s=s.encode()
 return enc(gzip.compress(s,compresslevel=6,mtime=0))
def dump(v):return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def with_notice(src):
 pos=src.lower().index('<!doctype html>')+15
 return src[:pos]+'\n'+read('NOTICE.html')+src[pos:]
def enhance(k):
 h=read('../practice/build/'+k+'.html').replace(' · 机器人版</title>', ' · 3D 课堂</title>')
 def sub(a,b):
  nonlocal h
  assert h.count(a)==1,(k,a,h.count(a));h=h.replace(a,b)
 h=h.replace('<html lang=',f'<html data-course="{k}" lang=')
 h=h.replace('</head>','<style id="studioCSS">'+read('src/studio.css')+'</style></head>',1)
 if k!='phy':
  sub('unit:true,reviewRows:rows,','unit:true,reviewRows:rows,reviewOrder:deck,')
 if k in ['en','zh']:
  sub('register({id,name,group,level,kind,','register({id,name,group,level,kind,get artRows(){return rows},')
  sub('register({id,name,group,level,icon,kind:orderTask?', 'register({id,name,group,level,icon,artTasks:data,kind:orderTask?')
 if k not in ['zh','en']:
  sub(' const cache=sceneCache;', ''' const cache=sceneCache;
 if(!m.unit&&cache?.art===art&&art.closest('main.mode3')){
  updateReading(art);if(m.duration)updateMotion();return
 }''')
 for f,args,after in [('drawAll','','mount()'),('action','act,val','afterAction(act,val)'),('learn','','learnTitle()'),('draw','','redraw()')]:
  sub('function '+f+'('+args+'){','function '+f+'('+args+'){const result=old_'+f+'('+args+');window.StudyRoom?.'+after+';return result}\nfunction old_'+f+'('+args+'){')
 sub("if(view!=='mine')drawAll();window.scrollTo(0,0);","if(view!=='mine')drawAll();else window.StudyRoom?.leave();window.scrollTo(0,0);")
 sub('if(embed&&(script.id===',"""if(embed&&script.hasAttribute('data-studio'))continue;if(embed&&(script.id===""")
 sub('</body></html>','</body></html>') if h.count('</body></html>')==1 else None
 last=h.rindex('</body></html>')
 plate=''
 if k in ['bio','geo']:
  png='plantPlate' if k=='bio' else 'terrainPlate'
  plate='<script data-studio type="text/plain" id="plateImage">'+enc(P('art/'+png+'.png').read_bytes())+'</script>'
 h=h[:last]+plate+'<script data-studio type="application/json" id="library3">__SCHOOL_MODELS__</script><script data-studio id="stage3">__SCHOOL_SCRIPT__</script>'+h[last:]
 return h
def compile():
 d={'atlas':'data:image/png;base64,'+enc(P('art/atlas.png').read_bytes()),'subjects':{},'models':{},'bundles':{}}
 for g in ('human','life','physical','shared'):
  folder='models' if g=='shared' else g
  d['models'][g]={p.name:pack(p.read_bytes()) for p in P(folder).glob('*.glb')}
  if g=='shared':continue
  P('src/active.js').write_text(read('src/engine.js').replace('__GROUP__',g))
  P('src/include.js').write_text(read('src/studio.js').replace('./engine.js','./active.js'))
  subprocess.run([os.environ.get('ESBUILD','./node_modules/.bin/esbuild'),'src/include.js','--bundle','--format=iife','--log-level=error','--legal-comments=inline','--target=es2020','--minify','--outfile=qa/'+g+'.js'],check=True)
  js=read('qa/'+g+'.js')
  assert '</script' not in js.lower()
  d['bundles'][g]=pack(js)
 for k,(n,en,g) in keys.items():
  src=enhance(k)
  d['subjects'][k]=dict(html=pack(src),logo='data:image/png;base64,'+enc(P('../ai/logos/'+k+'.png').read_bytes()),name=n,en=en,group=g)
  if '--single' in sys.argv:
   P('qa/'+k+'.html').write_text(with_notice(src).replace('__SCHOOL_MODELS__',dump({**d['models'][g],**d['models']['shared']})).replace('__SCHOOL_SCRIPT__',read('qa/'+g+'.js')))
 h=read('src/main.html').replace('__PAYLOAD__',dump(d))
 P('test.html').write_text(with_notice(h));print('bundle',len(h.encode()),[(k,len(v)) for k,v in d['models'].items()])
if __name__=='__main__':compile()

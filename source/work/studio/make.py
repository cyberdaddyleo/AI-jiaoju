from meshpack import embed
from pathlib import Path as P
from human.course import spoken,scenes,texts,reading_room
import json,base64,gzip,os,re,subprocess,shutil,sys
B=P(__file__).parent.resolve()
os.chdir(B)
P('qa').mkdir(exist_ok=True)
OUT=B.parent.parent/'outputs'
keys={'zh':('语文','Chinese','human'),'math':('数学','Math','human'),'en':('英语','English','human'),'phy':('物理','Physics','physical'),'chem':('化学','Chemistry','physical'),'bio':('生物','Biology','life'),'geo':('地理','Geography','life')}
# Only inject the meshes needed by the open subject, including in standalone
# files. The offline campus keeps one packed copy of every shared mesh.
meshes={
 'zh':'rivermark veranda inkstone journeys '+' '.join(texts()),
 'en':' '.join(entry['id'] for entry,*_ in scenes() if P('human/'+entry['id']+'.glb').exists()),
 'math':' '.join(json.loads(P('human/fixtures.json').read_text())),
 'phy':'balance earth hardware wetlab atomworks kinetics acoustic photon thermal electric metrology traffic',
 'chem':'hardware wetlab atomworks electric thermal analyst industry metrology',
 'bio':'plant animal airway bloom heart meadow nerve pore renal scope seed tract habitat botany vision pathway thorax histology orchard wetlands bugs wildlife pondlife organelle herbs tissues sensory organs reserve',
 'geo':'earth instrument weatherkit volcanic expedition orrery cartography agriculture district survey husbandry harbour township',
}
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
 # Do not overwrite the transforms that center stage buttons during a
 # touch. WebKit re-tests the hit at release and can hit the canvas instead.
 sub('button:not(:disabled):active{transform:translateY(1px)}',
     'button:not(:disabled):active{translate:0 1px}.vWorld button:active,.platePopup button:active,.atlasSide button:active{translate:none}')
 h=h.replace('<html lang=',f'<html data-course="{k}" lang=')
 h=h.replace('</head>','<style id="studioCSS">'+read('src/studio.css')+'\n'+read('src/atlas.css')+'\n'+read('src/classroom.css')+'\n'+read('src/folio.css')+'</style></head>',1)
 sub('<div class="deckrow">','<div class="deckrow" data-preview="${esc(d.scenes[0].id)}">')
 sub("$('.catalog .modalBody').scrollTop=0","window.StudyRoom?.illustrateTiles();$('.catalog .modalBody').scrollTop=0")
 sub('function sections(){',read('src/rail.js')+'function sections(){')
 sub('function menu(){',"function menu(){if(shelfAll&&!filter.trim())return album();")
 sub('<div class="domain">${domains.map', """<div class="domain"><button type="button" class="btn atlasAll ${shelfAll&&!filter?'selected':''}"><span>全部分类</span></button>${domains.map""")
 sub("g===section&&!filter?'selected'", "g===section&&!shelfAll&&!filter?'selected'")
 sub('function chooseFilter(a,v){',"function chooseFilter(a,v){if(a==='category')shelfAll=false;else if(a==='clearSearch')shelfAll=true;")
 sub('if(changed)refreshMenu(true);','if(changed)refreshMenu(!shelfAll||!allowed(old));')
 if k=='bio':
  # Preserve legacy animal indices 4–6 in teachers' decks. The corresponding
  # plant structures are new entries 7–9. The observation must not change a
  # concentration preset, even when an old saved slide predates this field.
  sub("opt('focus','观察位置',...Array.from({length:7},(_,i)=>'结构 '+(i+1)))", "opt('focus','观察位置',...organelles)")
  sub("num('step','变化进度','%',0,100,5)]", "num('step','变化进度','%',0,100,5),opt('focus','观察位置',...organelles)]")
  for outer,step in [(0,100),(1,50),(2,100)]:
   x='{outer:%d,step:%d'%(outer,step)
   sub(x+'}',x+',focus:5}')
  sub('Object.keys(x).every(k=>p[k]===x[k])',"Object.keys(x).every(k=>(m.id==='waterCell'&&k==='focus')||p[k]===x[k])")
  sub("if(el.id==='preset'){p={...m.presets[Number(el.value)][1]};change({})}", "if(el.id==='preset'){p={...m.presets[Number(el.value)][1],...(m.id==='waterCell'?{focus:p.focus??5}:{})};change({})}")
  # Keep saved animal records and AI prompt metadata aligned with the
  # local selection (indices 4..6 mean ER, Golgi apparatus and ribosomes).
  sub("const textVal=(q,v)=>q.options?q.options.find(row=>row[0]===v)?.[1]||String(v):fmt(v,4)+(q.unit?' '+q.unit:'');","""const textVal=(q,v,state=p)=>{
 if(q.key==='focus'&&m.id==='cellMap'&&state.type&&v>=4&&v<=6)return q.options[v+3][1];
 return q.options?q.options.find(row=>row[0]===v)?.[1]||String(v):fmt(v,4)+(q.unit?' '+q.unit:'')
};""")
  sub("const rs=m.params.map(q=>[paramName(q),textVal(q,pr[q.key])]);", "const rs=m.params.filter(q=>q.key!=='focus'||!['cellMap','waterCell'].includes(m.id)).map(q=>[paramName(q),textVal(q,pr[q.key],pr)]);")
  sub("if(el.id==='toggle'){show=el.checked;draw()}", "if(el.id==='toggle'){show=el.checked;if(m.id==='cellMap')syncInputs();draw()}")
  sub('function syncInputs(){',"""function syncInputs(){
 if(m.id==='cellMap'||m.id==='waterCell'){
  const animal=m.id==='cellMap'&&p.type===1;
  if(!Number.isInteger(p.focus)||p.focus<0||p.focus>=(animal?7:10))p.focus=m.id==='waterCell'?5:0;
  const field=$('select[data-param="focus"]'), choices=m.params.find(q=>q.key==='focus').options;
  if(field)for(const opt of field.options){
   const i=+opt.value,blocked=animal&&i>=7;
   opt.disabled=opt.hidden=blocked;
   const title=m.id==='cellMap'&&!show?'结构 '+(i+1):choices[i+(animal&&!blocked&&i>=4?3:0)][1];
   if(opt.textContent!==title) opt.textContent=title
  }
 }""")
  sub('let different=!defer;',"""let different=!defer;
 if(m.id==='cellMap'&&vals?.type!=null&&+vals.type!==p.type&&vals.focus==null&&p.focus>=4){
   vals={...vals,focus:p.type?p.focus+3:p.focus>=7?p.focus-3:0}
 }""")
  sub("hint:'点下方选项，拖动进度比较形态'", "hint:'点选细胞结构查看功能，改变外液后拖动进度比较形态'")
  sub("+er(478,172,19)+golgi(512,109,19)+rib(235,222,10)+rib(484,285,0)+rib(209,136,25)", "+hit(7,er(478,172,19))+hit(8,golgi(512,109,19))+hit(9,rib(235,222,10)+rib(484,285,0)+rib(209,136,25))")
  sub('[369,66,1,29]];', '[369,66,1,29],[478,186,1,217],[512,109,1,116],[235,222,0,242]];')
  sub('[344,167,1,87]','[344,167,1,73]')
  sub("hit:k=>({outer:+k}),read:p=>[['初始净移动'", "hit:k=>+k>=10?({focus:+k-10}):({outer:+k}),read:p=>[['当前结构',organelles[p.focus??5],''],['主要功能',role[p.focus??5],''],['初始净移动'")
  sub("+R(180,56,400,212,'#ffffff29',pine,27,14)+R(180,56,400,212,'none','#9ec856',27,8)", "+hit(14,R(180,56,400,212,'#ffffff29',pine,27,14)+R(180,56,400,212,'none','#9ec856',27,8))")
  sub("R(-191,-97,382,194,'#d3eb8d','#418e56',25,4)+R(-153-18*q,-68-17*q,306+36*q,136+34*q,url('PoolCell'),teal,34)+nucleus(142+15*q,43,.46)+T(0,8,'液泡',ink,22)", """hit(11,R(-191,-97,382,194,'#d3eb8d','#418e56',25,5))
         +hit(13,R(-186,-92,372,184,'transparent','none',20))
         +hit(15,R(-134-12*q,-55-9*q,239+24*q,116+18*q,url('PoolCell'),teal,33)+T(-16,8,'液泡',ink,22))
         +hit(16,chloro(-105,-70,-8,.67)+chloro(-92,72,5,.7)+chloro(160,-50,69,.66))
         +hit(12,mito(66,75,-8,.72)+mito(-162,5,87,.77))
         +hit(17,at(124,-22,er(0,0,0),-8,.72))
         +hit(18,at(10,-82,golgi(0,0,0),4,.63))
         +hit(19,at(-23,74,R(-22,-13,44,26,'transparent','none',7)+rib(0,0,0)))
         +hit(10,nucleus(140,40,.66))""")
  sub("a+=q>0?A(x,y,X,y,sea,4):A(X,y,x,y,sea,4);","a+=G(q>0?A(x,y,X,y,sea,4):A(X,y,x,y,sea,4),'pointer-events=\"none\"');")
  sub("return a+tabs(os,p.outer,343,179);","return a+T(380,22,organelles[p.focus??5]+' · '+role[p.focus??5],pine,18)+tabs(os,p.outer,343,179);")
 if k=='geo':
  sub('图为等经纬度的平面投影，高纬地区的面积被放大。','在地球仪上，粉色大圆标出东西半球的分界，沿纬线移动可观察所处半球。')
  sub('显示每隔 30° 的经纬网','显示每隔 15° 的经纬网')
  sub('上方弧线为正午太阳位置，杆影长度按同一比例绘制','杆高和影长等比例显示，表盘标记方向。')
  sub('拖动两根经线，比较同一时刻两地的地方时','拖地球上的两个点，比较同一时刻两地的地方时')
 if k!='phy':
  sub('unit:true,reviewRows:rows,','unit:true,reviewRows:rows,reviewOrder:deck,')
 if k in ['en','zh']:
  sub('register({id,name,group,level,kind,','register({id,name,group,level,kind,get artRows(){return rows},')
  sub('register({id,name,group,level,icon,kind:orderTask?', 'register({id,name,group,level,icon,artTasks:data,kind:orderTask?')
 if k not in ['zh','en']:
  sub('calc:fn,bounds:[y1,y2]', 'calc:fn,bounds:[y1,y2],atlasAxis:{xl,xu,yl,yu,discrete}')
  sub(' const cache=sceneCache;', ''' const cache=sceneCache;
 if(!m.unit&&cache?.art===art&&art.closest('main.mode3')){
  updateReading(art);if(m.duration)updateMotion();return
 }''')
 for f,args,after in [('drawAll','','mount()'),('action','act,val','afterAction(act,val)'),('learn','','learnTitle()'),('draw','','redraw()')]:
  sub('function '+f+'('+args+'){','function '+f+'('+args+'){const result=old_'+f+'('+args+');window.StudyRoom?.'+after+';return result}\nfunction old_'+f+'('+args+'){')
 sub("if(view!=='mine')drawAll();window.scrollTo(0,0);","if(view!=='mine')drawAll();else window.StudyRoom?.leave();window.scrollTo(0,0);")
 sub('if(embed&&(script.id===',"""if(embed&&script.hasAttribute('data-studio'))continue;if(embed&&(script.id===""")
 sub('</body></html>','</body></html>') if h.count('</body></html>')==1 else None
 if k in ('zh','en'):
  sub('const searchText=o=>[o.name,', """const searchText=o=>[o.name,o.author,o.dialog?.en,o.readingSet?.by,o.readingSet?.title,
    (o.artRows||[]).flat().join(' ').replace(/[|~]/g,''),""")
 if k=='en':h=spoken(h)
 if k=='zh':h=reading_room(h)
 last=h.rindex('</body></html>')
 plate=''
 if k in ['bio','geo']:
  png='plantPlate' if k=='bio' else 'terrainPlate'
  plate='<script data-studio type="text/plain" id="plateImage">'+enc(P('art/'+png+'.png').read_bytes())+'</script>'
 if k=='geo':plate+='<script data-studio type="application/json" id="terrainData">'+read('life/reliefs.json')+'</script>'
 if k in ('zh','en'):
  plate+='<script data-studio type="application/json" id="scenePrints">'+read('art/sceneprints/'+k+'.json')+'</script>'
 mini=P('art/mini/'+k+'.json')
 if mini.is_file():
  thumbs=json.loads(read(mini));drills=P('art/examples/'+k+'.json')
  if drills.is_file():thumbs.update(json.loads(read(drills)))
  plate+='<script data-studio type="application/json" id="thumbAtlas">'+dump(thumbs)+'</script>'
 h=h[:last]+plate+'<script data-studio type="application/json" id="library3">__SCHOOL_MODELS__</script><script data-studio id="stage3">__SCHOOL_SCRIPT__</script>'+h[last:]
 return h
def compile():
 d={'subjects':{},'models':{},'bundles':{}}
 for g in ('human','life','physical','shared'):
  folder='models' if g=='shared' else g
  # Keep legacy unused GLBs in the editable source, out of the offline payload.
  allow={n+'.glb' for k in keys if keys[k][2]==g for n in meshes[k].split()}
  d['models'][g]={p.name:embed(p) for p in sorted(P(folder).glob('*.glb')) if g=='shared' or p.name in allow}
  if g=='shared':continue
  P('src/active.js').write_text(read('src/engine.js').replace('__GROUP__',g))
  P('src/include.js').write_text(read('src/studio.js').replace('./engine.js','./active.js'))
  subprocess.run([os.environ.get('ESBUILD','./node_modules/.bin/esbuild'),'src/include.js','--bundle','--format=iife','--log-level=error','--legal-comments=inline','--target=es2020','--minify','--outfile=qa/'+g+'.js'],check=True)
  js=read('qa/'+g+'.js')
  assert '</script' not in js.lower()
  d['bundles'][g]=pack(js)
 for k,(n,en,g) in keys.items():
  src=enhance(k)
  # Earth is also used in orbital mechanics. Store it once in the campus,
  # and embed just that globe in the standalone physics lesson.
  assets={n+'.glb':d['models']['life' if n=='earth' else g][n+'.glb'] for n in meshes[k].split()}
  d['subjects'][k]=dict(html=pack(src),cover='data:image/webp;base64,'+enc(P('art/covers/'+k+'.webp').read_bytes()),logo='data:image/png;base64,'+enc(P('../ai/logos/'+k+'.png').read_bytes()),name=n,en=en,group=g,meshes=list(assets))
  if '--single' in sys.argv:
   P('qa/'+k+'.html').write_text(with_notice(src).replace('__SCHOOL_MODELS__',dump({**assets,**d['models']['shared']})).replace('__SCHOOL_SCRIPT__',read('qa/'+g+'.js')))
 h=read('src/main.html').replace('</style></head>',read('src/entrance.css')+'</style></head>',1).replace('__PAYLOAD__',dump(d))
 P('test.html').write_text(with_notice(h));print('bundle',len(h.encode()),[(k,len(v)) for k,v in d['models'].items()])
if __name__=='__main__':compile()

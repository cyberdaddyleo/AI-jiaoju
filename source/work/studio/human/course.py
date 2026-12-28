"""Spoken scene collection. All production audio is local, no runtime service or credential."""
from pathlib import Path as P
import json, re, base64, random
HERE=P(__file__).resolve().parent
def js(x):
    return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def scenes():
    data=[]
    for block in re.split(r'\n\s*\n',(HERE/'dialogues.txt').read_text().strip()):
        header,*pairs,check=block.splitlines()
        key,title,english,group,grade,a,b,opening=header.strip().split('|')
        stem,*choices,ans,why=check.split('|')
        assert len(choices)==3 and ans in '012' and len(pairs)==6
        lines=[]; transcript=[]
        for i,s in enumerate(pairs):
            text,hint=s.strip().split('|')
            assert text.count('*')==2 and '~' not in s
            transcript.append(text.replace('*',''))
            lines.append(text.replace('*','|')+'~'+('A · '+a if i%2==0 else 'B · '+b)+'~'+hint)
        info=dict(id=key,name=title,group=group,level=grade,src=english,author=english,kind='dialogue',
                  lines=lines,tags=f'{a} {b} 口语 情境 听力',icon='MessagesSquare',
                  formula='  →  '.join(pairs[i].split('*')[1] for i in (0,2,5)),
                  question='听一遍对话，先判断两人的身份，再回答这个问题。\n'+stem,
                  conclusion=why,quiz=[stem,choices,int(ans),why],steps=[
                      f'观察场景，找到{a}和{b}。先关掉译文，听清两人要做什么。',
                      '点人物重听对应台词。跟不上时可以放慢速度，单句循环后再听整段。',
                      f'分角色练习。先扮演{a}，听到对方说完就接话，再交换角色。'])
        j=(int(ans)+1)%3
        reply=[transcript[3],transcript[5],transcript[1]]; reply=reply[-j:]+reply[:-j]
        extra=dict(question='What does B say right after “'+transcript[2]+'”',choices=reply,answer=j,why='重听第 3、4 句。'+pairs[2].split('|')[1]+' 对方回应“'+pairs[3].split('|')[1]+'”')
        data.append((info,[a,b],extra,int(opening)))
    assert len(set(i['id'] for i,*_ in data))==len(data)
    return data
def clips(key,count,folder='voices'):
    d=HERE/folder
    times=d/(key+'.json')
    if not times.exists():return []
    audio=json.loads(times.read_text())
    assert len(audio)==count,key
    for i,t in enumerate(audio):
        f=d/f'{key}-{i}.mp3'
        assert f.stat().st_size>2400 and t['ms']>300,(key,i)
        t['src']='data:audio/mpeg;base64,'+base64.b64encode(f.read_bytes()).decode()
    return audio
def trip_sample():
    """An editable example for the diagram template in the English AI studio."""
    shapes = [dict(type='text',text='Which stop is next?', x=400, y=45, size=29,color='ink')]
    put = shapes.append
    def label(x,y,text,size=20,color='ink'):
        put(dict(type='text',x=x,y=y,text=text,size=size,color=color))
    for y in (213,228):
        put(dict(type='line', x=64,y=y,x2=748,y2=y,color='gray'))
    places = ['Station','Museum','Park','Library','Market']
    for i,name in enumerate(places):
        x=96+i*153
        put(dict(type='circle', x=x,y=221,r=15,color='blue'))
        label(x,267,name,21)
    car = lambda offset: '153*a'+('+' if offset>=0 else '')+str(offset)
    put(dict(type='rect',x=car(-105),y=113,w=97,h=73,color='orange'))
    for i in range(3):
        put(dict(type='rect', x=car(-97+i*28),y=124,w=22,h=26,color='blue'))
    for offset in (-85,-29):
        put(dict(type='circle',x=car(offset),y=195,r=10,color='ink'))
    put(dict(type='arrow',x=car(-6),y=165,x2=car(32),y2=165,color='green'))
    label(400,340,'Excuse me. Does this bus go to the library?',23)
    label(400,385,'Yes. Get off at the stop after the park.',22,'green')
    return dict(type='diagram',title='公交车上问路',grade='初中',
        question='在车站向司机确认路线。每移动一站就轮流报站，并说出在哪一站下车。',
        summary='司机说在公园后一站下车。沿箭头读站名，确认下一站是图书馆。',
        quiz=dict(question='The bus is at the park. Which stop is next?',
                  choices=['The station.','The library.','The museum.'],answer=1,
                  why='公园后一站是图书馆。移动小车检验自己的判断。'),
        diagram=dict(params=[dict(id='a',label='当前车站',min=1,max=5,step=1,value=2)],shapes=shapes))

def spoken(h):
    blocks=[]; overview={}; ids=[]; audio=[]; packs=[]
    drills={}
    missions={k:task for k,*task in [v.split('|') for v in (HERE/'pairs.txt').read_text().splitlines() if v]}
    assert len(missions)==len(scenes()) and all(len(row)==3 for row in missions.values())
    h=h.replace('</head>','<style id="spokenPrint">'+(HERE/'speaking-sheet.css').read_text()+'</style></head>',1)
    head='function worksheet(){'
    assert h.count(head)==1
    h=h.replace(head,(HERE/'speaking-sheet.js').read_text()+'\n'+head+"if(m.dialog&&!base.material)return dialogueSheet();",1)
    for row in (HERE/'listening.txt').read_text().splitlines():
        if not row.strip():continue
        key,*alternates=row.strip().split('|')
        assert key not in drills and len(alternates)==6,key
        drills[key]=[pair.split('/') for pair in alternates]
    beats=json.loads((HERE/'cadence.json').read_text())
    for lesson,roles,quiz,rev in scenes():
        key=lesson['id']; ids.append(key)
        overview.setdefault(lesson['group'],[]).append(key)
        voice=clips(key,len(lesson['lines']))
        for track,level in zip(voice,beats['lines'].get(key,[])):
            if abs(len(base64.b64decode(level))/beats['rate']-track['ms']/1000)<.14:
                track.update(level=level,rate=beats['rate'])
        if voice:audio.append(key)
        # One script per conversation so individual presentation exports can keep only their own audio.
        distractors=drills.pop(key)
        for text,pair in zip(lesson['lines'],distractors,strict=True):
            options=[text.split('|')[1],*pair]
            assert len(options)==3 and all(options) and len(set(x.casefold() for x in options))==3,(key,options)
        assert voice,('Missing English dialogue',key)
        # The print sheet, the projector and all students see the same choices.
        order=[0,1,2,0,1,2]
        rng=random.Random('teaching/'+key)
        rng.shuffle(order)
        choices=[]
        for place,text,pair in zip(order,lesson['lines'],distractors,strict=True):
            row=pair.copy()
            rng.shuffle(row)
            row.insert(place,text.split('|')[1]);choices.append(row)
        task=missions.pop(key)
        lesson['steps'].append('换个情境接着说。'+task[0])
        spec=dict(roles=roles,en=lesson['src'],voice=voice,firstMale=bool(rev),choices=choices,task=task,number=len(ids))
        blocks.append('<script data-model="'+key+'">learnBlock('+js(lesson)+');Object.assign(models.'+key+',{dialog:'+js(spec)+',extraQuiz:'+js(quiz)+'})</script>')
    assert not drills and not missions,(drills.keys(),missions.keys())
    for group,keys in overview.items():
        pages=[]
        for j,key in enumerate(keys[:3]):
            info=next(i for i,*_ in scenes() if i['id']==key)
            pages.append([key,j,info['question'],info['steps'],info['conclusion']])
        packs.append([group+'英语 · 情境对话',pages])
    def rep(regex,replacement,count=1):
        nonlocal h
        h,n=re.subn(regex,lambda _:replacement,h,flags=re.M)
        assert n==count or count==-1,(regex,n)
    # Leave the shared lesson engine and user-authored AI lesson editor intact.
    rep(r'<script data-model="(?!customAI")[^"]+">[\s\S]*?</script>','',-1)
    h=h.replace('<script>function addReason(',''.join(blocks)+'<script>function addReason(')
    assert h.count('learnBlock({"id":')==len(ids)
    rep(r'order=\[.*?\],families=\{.*?\};','order='+js(ids)+',families='+js({k:' '.join(v) for k,v in overview.items()})+';')
    rep(r'^const courseSpecs=.*$','const courseSpecs='+js(packs)+';')
    rep(r'^const iconsFor=.*$','const iconsFor='+js({i:'MessagesSquare' for i in ids})+';')
    rep(r'^const domains=Object.keys\(families\),domainIcon=.*$','const domains=Object.keys(families),domainIcon='+js(dict(zip(overview,['BookOpen','MapPin','ShoppingBag','Sun','Globe','MessagesSquare'])))+';')
    rep(r'^\(function\(q\)\{for\(const id of Object.keys\(q\)\).*?(?=</script>)', '')
    rep(r"^const kindList=.*$", "const kindList=['全部'];")
    h=h.replace("${segment('lessonType',kindList,lessonType)}",'')
    h=h.replace("$('#ixType').innerHTML=kindList.map","$('#ixType').hidden=true;$('#ixType').innerHTML=kindList.map")
    h=h.replace("['双人跟读','我读 A 角','我读 B 角']","['听对话','我读 A 角','我读 B 角']")
    h=h.replace('搜索题目、例子或知识点','搜索场景、人物或台词').replace('全部教具','全部场景').replace('搜索教具或知识点','搜索场景或台词').replace('时态辨析｜通过时间线索明确的校园生活例句，翻卡练习四种常见时态，解释选择理由。','问询时间｜在车站问清发车时间和站台，编写一段简短的英语对话。')
    diagram='const AI_DIAGRAM='
    start=h.index(diagram)+len(diagram)
    _,length=json.JSONDecoder().raw_decode(h[start:])
    h=h[:start]+js(trip_sample())+h[start+length:]
    # Keep the old local library separate. Import only decks whose scene IDs still exist.
    h=h.replace("const storeKey='laoba.en.v1'", "const storeKey='laoba.en.scenes.v3'")
    h=h.replace('if(local&&Array.isArray(local.decks)',"""if(!local){
        const old=JSON.parse(localStorage.getItem('laoba.en.v1')||'null');
        if(old&&Array.isArray(old.fav)&&Array.isArray(old.decks)){
          const usable=s=>s&&(s.id==='customAI'||order.includes(s.id));
          local={fav:old.fav.filter(v=>order.includes(v)),decks:old.decks.filter(d=>Array.isArray(d?.scenes)&&d.scenes.length&&d.scenes.every(usable))};
        }
       }
       if(local&&Array.isArray(local.decks)""")
    # The compact workbench host runs the original renderer without the 3D shell.
    h=h.replace("if(k==='quiet'){stopTone();return}","""if(k==='quiet'){stopTone();window.lessonSpeech?.pause();return}
     if(talk&&(k==='slow'||k==='hear')&&m.dialog?.voice?.[q.line]){
       window.lessonSpeech?.pause();const a=window.lessonSpeech=new Audio(m.dialog.voice[q.line].src);
       a.playbackRate=k==='slow'?.75:1;a.play().catch(()=>{});return
     }""")
    print('English dialogue tracks',len(audio),'/',len(ids))
    return h

def riverbank():
    entries=[]
    for src in re.split(r'\n\s*\n',(HERE/'riverbank.txt').read_text().strip()):
        header,*lines,question,formula,conclusion,quiz,tags=src.splitlines()
        key,title,theme,by,group,level=header.split('~')
        q,a,b,c,i,why=quiz.split('~')
        poem=group=='诗词'
        assert len(lines)==4 and all(t.count('|')==2 and t.count('~')==2 for t in lines),key
        entries.append(dict(id=key,name=title+' · '+theme,src=title+('（节选）' if '节选' in tags else ''),author=by,
                    group=group,level=level,kind='poem' if poem else 'reading',icon='Feather' if poem else 'ScrollText',lines=lines,
                    question=question,formula=formula,conclusion=conclusion,quiz=[q,[a,b,c],int(i),why],tags=tags,
                    steps=['先看场景，找一找题目里的景物或人物。','点选标记，读一读相应的原句，再把画面与批注对照。','遮住关键词，按场景顺序试着复述或背诵，再说说这篇作品给你的印象。']))
    return {v['id']:v for v in entries}

def closeups():
    out={}
    for src in re.split(r'\n\s*\n',(HERE/'closeups.txt').read_text().strip()):
        header,*lines,question,formula,conclusion,quiz,tags=src.splitlines()
        key,title,theme,group,level,pins=header.split('~')
        q,a,b,c,i,why=quiz.split('~')
        assert len(lines)==3 and all(t.count('|')==2 and t.count('~')==2 for t in lines)
        out[key]=dict(id=key,name=title+' · '+theme,src=title,author='情境短文',pins=pins.split(),kind='reading',
            level=level,group=group,icon='ScrollText',lines=lines,question=question,tags=tags,
            formula=formula,conclusion=conclusion,quiz=[q,[a,b,c],int(i),why],
            steps=[line.split('~')[2] for line in lines])
    return out
def texts():
    return json.loads((HERE/'readings.json').read_text())
def reading_room(h):
    tags=[]
    new=riverbank()
    short=closeups()
    # A vignette has one set of readings and hotspots, like the poems.
    h,n=re.subn(r'<script data-model="rhetoric idiom correct punct chain detail argument limits">[\s\S]*?</script>', '', h)
    assert n==1
    new.update(short)
    for key,meta in texts().items():
        if key in short:
            meta.update(title=short[key]['src'],by='情境短文')
            for v,n in zip(meta['pins'],short[key]['pins']):v[0]=n
        if key in new:
            tags.append('<script data-model="'+key+'">learnBlock('+js(new[key])+');</script>')
        info=dict(**meta,voice=clips(key,len(meta['pins']),'mandarin'))
        tags.append('<script data-model="'+key+'">models.'+key+'.readingSet='+js(info)+'</script>')
    marker='<script>function studentView('
    assert h.count(marker)==1
    h=h.replace(marker,''.join(tags)+marker)
    h=h.replace("if(k==='quiet'){stopTone();return}","""if(k==='quiet'){stopTone();window.lessonSpeech?.pause();return}
     if(!base.material&&(k==='slow'||k==='hear')&&m.readingSet?.voice?.[q.line]){
       window.lessonSpeech?.pause();const a=window.lessonSpeech=new Audio(m.readingSet.voice[q.line].src);
       a.playbackRate=k==='slow'?.76:1;a.play().catch(()=>{});return
     }""")
    return h

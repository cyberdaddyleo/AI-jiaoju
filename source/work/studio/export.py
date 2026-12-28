"""Build a portable, illustrated directory using the actual production registry.
Run after make.py --single. Reuse catalog.json if Playwright is unavailable."""
from pathlib import Path as P
import argparse,base64,html,json,os,re,shutil,subprocess
from make import keys,enc,read,with_notice,dump
ROOT=P(__file__).resolve().parent
BOOK='赛博老爸AI教具·七科3D课堂.html'
DIRECTORY='教具总目录.html'
LIST='教具目录.html'

def make_index(out,data,subject=''):
    one=bool(subject)
    palette=subject or 'phy'
    logo='data:image/png;base64,'+enc(P('../ai/logos/'+palette+'.png').read_bytes())
    payload={}
    for k in ([subject]if one else keys):
        lessons=data[k]
        art=json.loads(read('art/directory/'+k+'.json'))
        files={m['id']for m in lessons['models']}
        assert len(files)==len(lessons['models']) and files==set(art), (k,'thumbnails',files^set(art))
        for m in lessons['models']:assert re.fullmatch('[a-zA-Z][a-zA-Z0-9_-]*',m['id'])
        payload[k]={**lessons,'models':[{**m,'art':art[m['id']]}for m in lessons['models']]}
    title=data[subject]['subject']+'教具目录' if one else '七科教具目录'
    h=read('src/catalog.html').replace('__INDEX_TITLE__',title).replace('__TARGET__','index.html'if one else BOOK)
    h=h.replace('__LOGO__',logo).replace('__DATA__',dump(payload))
    (out/(LIST if one else DIRECTORY)).write_text(with_notice(h),encoding='utf-8')

def export(dest,refresh=True):
    dest.mkdir(exist_ok=True,parents=True)
    if refresh:subprocess.run(['node','catalog.cjs'],check=True)
    data=json.loads(read('qa/catalog.json' if refresh else 'edition/catalog.json'))
    assert set(data)==set(keys)
    for k,(s,en,g)in keys.items():
        d=dest/'分科版'/s
        d.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(P('qa')/(k+'.html'),d/'index.html')
        make_index(d,data,k)
    shutil.copyfile('test.html',dest/BOOK)
    make_index(dest,data)
    notice=read('NOTICE.html')
    (dest/'THIRD_PARTY_NOTICES.txt').write_text(notice[notice.index('第三方素材与组件声明'):].split('-->')[0].strip()+'\n',encoding='utf-8')
    license=next((p for p in (ROOT/'LICENSE',ROOT.parents[1]/'LICENSE',ROOT.parents[2]/'LICENSE')if p.is_file()),None)
    if license:shutil.copyfile(license,dest/'LICENSE')
    print('Exported',len(keys),'subjects,',sum(len(o['models'])for o in data.values()),'objects',dest)
if __name__=='__main__':
    cmd=argparse.ArgumentParser(description=__doc__)
    cmd.add_argument('target',nargs='?',default='../../outputs')
    cmd.add_argument('--cached',action='store_true',help='Use the checked-in lesson index')
    args=cmd.parse_args()
    export(P(args.target).resolve(),not args.cached)

"""Local offline release. Updates only this working tree. No network access."""
import json
import os
from pathlib import Path
import re
import shutil
import sys
from zipfile import ZipFile, ZIP_DEFLATED

B = Path(__file__).resolve().parent
ROOT = B.parents[2]
TITLE = '赛博老爸AI教具·七科3D课堂.html'
COURSES = {
    'zh': ('语文', 'chinese'), 'math': ('数学', 'math'), 'en': ('英语', 'english'),
    'phy': ('物理', 'physics'), 'chem': ('化学', 'chemistry'),
    'bio': ('生物', 'biology'), 'geo': ('地理', 'geography')
}

def spoken_catalog(markup):
    """Use the very same ids and cues as the voice player, also on rebuild."""
    from human.course import scenes
    from html import escape
    by_area = {}
    data = scenes()
    counts = {}
    for m, roles, *_ in data:
        grade, group = m['level'], m['group']
        counts[grade] = counts.get(grade, 0) + 1
        raw = ' '.join(m['lines']).replace('|', '').replace('~', ' ')
        info = escape(' '.join([grade, group, m['tags'], raw]), quote=True)
        line = escape(m['lines'][0].split('~')[0].replace('|', ''))
        by_area.setdefault(group, []).append(
            f'<a class="row" href="./index.html#{m["id"]}" data-filter="{grade}|{group}|演示" data-extra="{info}">'
            f'<span>{grade}</span><b>{escape(m["name"])} · {escape(m["src"])}</b><small lang="en">{line}</small></a>')
    first = markup.index('</header>')+len('</header>')
    last = markup.index('<details',first)
    intro = (f'<p>英语情景对话 · {len(data)} 个场景，初中 {counts["初中"]} 个，高中 {counts["高中"]} 个。'
             '选择场景，点人物听示范，或选择「我读 A」「我读 B」接话。</p>')
    markup = markup[:first]+intro+markup[last:]
    first = markup.index('<form ')
    last = markup.index('<footer>',first)
    areas = ''.join(f'<option>{escape(g)}</option>' for g in by_area)
    controls = ('<form onsubmit="return false"><input type="search" placeholder="搜索场景、角色或台词" aria-label="搜索场景、角色或台词">'
        '<select aria-label="学段"><option value="">全部学段</option><option>初中</option><option>高中</option></select>'
        f'<select aria-label="场景"><option value="">所有场景</option>{areas}</select>'
        '<button type="reset">清除</button><button type="button" onclick="window.print()">打印目录</button></form>'
        f'<p><b id="amount" aria-live="polite">{len(data)} 项</b>　点击标题进入场景。请将目录与 index.html 放在同一个文件夹。</p>')
    body = ''.join(f'<section><h2>{escape(k)}</h2>'+''.join(rows)+'</section>' for k, rows in by_area.items())
    credit = markup[last:].replace('按活动入口统计，同一知识点的演示与辨析可配合使用。预设方案、迁移追问和自建活动不重复计数。','每个场景含六句双人对话、分角色练习与听力题。')
    return markup[:first]+controls+body+credit

def catalog(existing, subject):
    """Align the illustrated index with the classroom registry."""
    clean = re.sub(r'<style id="atlasDirectory">.*?</style>', '', existing, flags=re.S)
    if subject == 'en':
        clean = spoken_catalog(clean)
    links = re.findall(r'href="./index\.html#([^"]+)" data-filter="[^"]+\|(?:演示|辨析|专练)"', clean)
    thumbs = json.loads((B / ('art/mini/' + subject + '.json')).read_text(encoding='utf-8'))
    drills = B / ('art/examples/' + subject + '.json')
    if drills.is_file():
        thumbs.update(json.loads(drills.read_text(encoding='utf-8')))
    assert links and all(re.fullmatch('[a-zA-Z0-9_-]+', i) and i in thumbs for i in links)
    assert len(set(links)) == len(links)
    sheet = (B / 'src/directory.css').read_text(encoding='utf-8')
    for name in links:
        picture = thumbs[name]
        assert picture.startswith('data:image/webp;base64,')
        sheet += '.row[href$="#'+name+'"]{--thumb:url("'+picture+'")}\n'
    block = '<style id="atlasDirectory">'+sheet+'</style>'
    assert clean.count('</head>') == 1
    return clean.replace('</head>', block+'</head>')

def release():
    entry = B / 'test.html'
    assert entry.is_file() and (ROOT / 'LICENSE').is_file(), '先在完整工程中执行 python3 make.py --single'
    files = []
    for key, (_, folder) in COURSES.items():
        directory = ROOT / 'subjects' / folder
        index = directory / '知识点目录.html'
        page = B / 'qa' / (key+'.html')
        assert page.is_file() and index.is_file(), str(index)
        data = catalog(index.read_text(encoding='utf-8'), key)
        files.append((page, directory / 'index.html', index, data))
    def replace(source, dest):
        temp = dest.with_suffix('.partial')
        shutil.copyfile(source, temp)
        os.replace(temp, dest)
    for src, dest, index, data in files:
        replace(src, dest)
        tmp = index.with_suffix('.partial')
        tmp.write_text(data, encoding='utf-8')
        os.replace(tmp, index)
    replace(entry, ROOT / 'index.html')
    (ROOT / 'downloads').mkdir(exist_ok=True)
    dest = ROOT / 'downloads/AI-jiaoju.zip'
    tmp = dest.with_suffix('.partial')
    with ZipFile(tmp, 'w', ZIP_DEFLATED, compresslevel=8) as z:
        for src, label in [('index.html', TITLE), ('docs/使用说明.md', '使用说明.md'),
                           ('LICENSE', 'LICENSE'), ('THIRD_PARTY_NOTICES.txt', 'THIRD_PARTY_NOTICES.txt')]:
            z.write(ROOT / src, label)
    with ZipFile(tmp) as z:
        assert z.testzip() is None and z.read(TITLE) == entry.read_bytes()
    os.replace(tmp, dest)
    print('离线打包成功', len(files), '个学科', dest.name)

if __name__ == '__main__':
    if sys.argv[1:] != ['--local']:
        raise SystemExit('用 python3 export.py --local 更新当前工程的成品文件')
    release()

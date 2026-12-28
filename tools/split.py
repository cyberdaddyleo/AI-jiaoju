"""Split the classroom's packed data for Git without changing its entry points.

Usage: python3 tools/split.py <export-dir>
The release HTML uses embedded text nodes. The checkout uses relative scripts
to populate the exact same nodes before DOMContentLoaded, including on file://.
No server, fetch(), build tools or network are required to open index.html.
"""
from pathlib import Path
import argparse
import re
import json

BOOK = '赛博老爸AI教具·七科3D课堂.html'
BLOCK = re.compile(rb'<script type="application/octet-stream" id="([^"]+)">([A-Za-z0-9+/=]+)</script>\n')
LIMIT = 37 * 1024 * 1024
START = b'''/* Local classroom assets. Keep this folder next to index.html. */
(function () {
  function add(id, value) {
    const node = document.createElement('script');
    node.type = 'application/octet-stream';
    node.id = id;
    node.textContent = value;
    document.body.appendChild(node);
  }
'''
END = b'})();\n'


def split(folder, root):
    data = (folder / BOOK).read_bytes()
    m = re.search(rb'<script id="data" type="application/json">([^<]+)</script>', data)
    if not m:
        raise ValueError('Unexpected classroom format')
    payload = json.loads(m[1])
    pending = {x['html'] for x in payload['subjects'].values()}
    pending.update(payload['bundles'].values())
    for group in payload['models'].values():
        pending.update(group.values())
    parts = {}
    first, last = None, None
    for match in BLOCK.finditer(data):
        if first is None:
            first = match.start()
        elif last != match.start():
            raise ValueError('Non-asset markup in payload')
        last = match.end()
        item = match[1].decode('ascii')
        if not re.fullmatch(r'[A-Za-z0-9_.-]+', item):
            raise ValueError('Unexpected asset id')
        pending.remove(item)
        group = item.split('-')[1] if item.startswith('geom-') else 'lessons'
        chunks = parts.setdefault(group, [bytearray(START)])
        row = b'  add("' + match[1] + b'", "' + match[2] + b'");\n'
        if len(chunks[-1]) + len(row) > LIMIT:
            chunks.append(bytearray(START))
        chunks[-1].extend(row)
    if pending or first is None:
        raise ValueError('Incomplete classroom data')
    target = root / 'classroom'
    target.mkdir(exist_ok=True)
    paths = []
    tags = []
    for name, chunks in parts.items():
        for i, content in enumerate(chunks, 1):
            p = target / f'{name}-{i}.js'
            if len(content) >= 49 * 1024 * 1024:
                raise ValueError('Single model is too large')
            content.extend(END)
            p.write_bytes(content)
            paths.append(p)
            tags.append(f'<script src="./classroom/{p.name}"></script>\n')
    (root / 'index.html').write_bytes(data[:first] + ''.join(tags).encode() + data[last:])
    for p in target.iterdir():
        if re.fullmatch(r'(human|physical|life|lessons)-\d+\.js', p.name) and p not in paths:
            p.unlink()
    guide = folder / '教具总目录.html'
    if guide.is_file():
        (root / guide.name).write_text(guide.read_text(encoding='utf-8').replace(BOOK, 'index.html'), encoding='utf-8')
    print('Offline classroom:', len(paths), 'parts')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    split(args.folder, Path(__file__).resolve().parents[1])

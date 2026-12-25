"""Lossless byte-plane filter for the Blender exports embedded in the offline page.

A GLB keeps its JSON and the binary chunk length. Each tightly packed accessor
is converted from XYZ XYZ ... to columns of bytes of adjacent differences,
modulo 2**component_bits. We treat floating-point components as unsigned words,
so not even the sign bit of a zero can change. An ordinary GLB is also accepted.
The browser reverses the transformation before calling the stock GLTFLoader.
"""
from __future__ import annotations
from functools import lru_cache
from pathlib import Path
import base64, gzip, hashlib, json, os, struct, sys
try:
    import numpy as np
except ImportError:
    np = None

def transpose(src:bytes, word:int, stride:int)->bytes:
    """The optional NumPy route and the stdlib route produce identical bytes."""
    width = stride//word
    if np is not None:
        words = np.frombuffer(src, dtype='<u'+str(word)).reshape(-1,width)
        deltas = words.copy()
        deltas[1:] -= words[:-1]
        return deltas.view('uint8').T.copy().tobytes()
    typ = {2:'H',4:'I'}[word]
    mask = (1 << (word*8))-1
    data = bytearray(src)
    if sys.byteorder == 'little':
        unsigned = memoryview(data).cast(typ)
        for j in range(len(unsigned)-1,width-1,-1):
            unsigned[j] = (unsigned[j]-unsigned[j-width]) & mask
    else:
        fmt = struct.Struct('<'+typ)
        for j in range(len(data)-word,stride-1,-word):
            diff = fmt.unpack_from(src,j)[0]-fmt.unpack_from(src,j-stride)[0]
            fmt.pack_into(data,j,diff & mask)
    return b''.join(data[k::stride] for k in range(stride))

def filter_glb(s:bytes)->bytes:
    if s[:4] != b'glTF' or s[16:20]!=b'JSON':
        return s
    meta_len = struct.unpack_from('<I',s,12)[0]
    doc = json.loads(s[20:20+meta_len])
    base = 28+meta_len
    if s[base-4:base] != b'BIN\0':return s
    spans = []
    for a in doc['accessors']:
        if a.get('sparse') or a.get('byteOffset',0) or 'bufferView' not in a:return s
        view = doc['bufferViews'][a['bufferView']]
        size = view['byteLength']
        word = {5123:2,5125:4,5126:4}.get(a['componentType'])
        cols = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}.get(a['type'])
        if view.get('buffer',0)!=0 or not word or not cols or size!=word*cols*a['count']:return s
        start = base+view.get('byteOffset',0)
        if start%word or start+size>len(s):return s
        spans.append((start,start+size,word,word*cols))
    spans.sort()
    out = bytearray(s)
    end = base
    for start,stop,word,stride in spans:
        if start<end:return s
        out[start:stop] = transpose(s[start:stop],word,stride)
        end=stop
    out[:4] = b'CDM3'
    return bytes(out)

@lru_cache(maxsize=1)
def revision():
    return Path(__file__).read_bytes()

def embed(p):
    data = Path(p).read_bytes()
    path = Path('qa/meshcache')
    key = hashlib.sha256(revision()+data).hexdigest()
    cache = path/(key+'.gzip')
    if not cache.exists():
        path.mkdir(exist_ok=True,parents=True)
        tmp = cache.with_suffix('.part-'+str(os.getpid()))
        tmp.write_bytes(gzip.compress(filter_glb(data),compresslevel=7,mtime=0))
        os.replace(tmp,cache)
    return base64.b64encode(cache.read_bytes()).decode('ascii')

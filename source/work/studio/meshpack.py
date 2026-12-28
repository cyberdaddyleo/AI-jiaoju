"""Classroom GLB transport, with a byte-exact CDM3 mode for the reference cell.
CDM4 quantises positions and normals on uniform grids shared by adjoining parts.
Colour storage uses the display transfer function, decoded to linear light before
the GLTF loader receives it. Indices, UVs, colour alpha and original Blender
assets are never changed. All packing is confined to data in the viewer.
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


@lru_cache(maxsize=1)
def transfer():
    def srgb(i):
        l = i/65535
        return int(255*(12.92*l if l<=.0031308 else 1.055*l**(1/2.4)-.055)+.5)
    return bytes(srgb(i) for i in range(65536))

def compact(data, kind):
    if kind=='COLOR_0':
        if np is not None:
            buf=np.frombuffer(data,dtype='<u2').copy().reshape(-1,4)
            buf[:,:3]=np.frombuffer(transfer(),dtype='u1')[buf[:,:3]]
            return buf.tobytes()
        from array import array
        buf=array('H',data)
        if sys.byteorder!='little':buf.byteswap()
        table=transfer()
        for i,v in enumerate(buf):
            if (i&3)!=3:buf[i]=table[v]
        if sys.byteorder!='little':buf.byteswap()
        return buf.tobytes()
    if kind in ('POSITION','NORMAL'):
        sc=20000 if kind=='POSITION' else 4095
        if np is not None:
            return np.rint(np.frombuffer(data,dtype='<f4').astype('f8')*sc).astype('<i4').tobytes()
        from array import array
        buf=array('i',(round(v*sc) for v, in struct.iter_unpack('<f',data)))
        if sys.byteorder!='little':buf.byteswap()
        return buf.tobytes()
    return data

def filter_glb(s:bytes,exact=False)->bytes:
    if s[:4] != b'glTF' or s[16:20]!=b'JSON':
        return s
    meta_len = struct.unpack_from('<I',s,12)[0]
    doc = json.loads(s[20:20+meta_len])
    base = 28+meta_len
    if s[base-4:base] != b'BIN\0':return s
    spans = []
    semantics={} if exact else {idx:key for m in doc['meshes'] for prim in m['primitives'] for key,idx in prim['attributes'].items()}
    for idx,a in enumerate(doc['accessors']):
        kind=semantics.get(idx)
        if kind=='COLOR_0' and (a['componentType']!=5123 or a['type']!='VEC4' or not a.get('normalized')):return s
        if kind in ('POSITION','NORMAL') and (a['componentType']!=5126 or a['type']!='VEC3'):return s
        if kind=='POSITION' and any(abs(x)>1e4 for x in a['min']+a['max']):return s
        if a.get('sparse') or a.get('byteOffset',0) or 'bufferView' not in a:return s
        view = doc['bufferViews'][a['bufferView']]
        size = view['byteLength']
        word = {5123:2,5125:4,5126:4}.get(a['componentType'])
        cols = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}.get(a['type'])
        if view.get('buffer',0)!=0 or not word or not cols or size!=word*cols*a['count']:return s
        start = base+view.get('byteOffset',0)
        if start%word or start+size>len(s):return s
        spans.append((start,start+size,word,word*cols,kind))
    spans.sort()
    out = bytearray(s)
    end = base
    for start,stop,word,stride,kind in spans:
        if start<end:return s
        out[start:stop] = transpose(compact(s[start:stop],kind),word,stride)
        end=stop
    out[:4] = b'CDM3' if exact else b'CDM4'
    return bytes(out)

@lru_cache(maxsize=1)
def revision():
    return Path(__file__).read_bytes()

def embed(p,portable=False):
    data = Path(p).read_bytes()
    path = Path('qa/meshcache')
    exact = not portable and Path(p).name in ('plant.glb','animal.glb')
    key = hashlib.sha256(revision()+bytes([exact])+data).hexdigest()
    cache = path/(key+'.gzip')
    if not cache.exists():
        path.mkdir(exist_ok=True,parents=True)
        tmp = cache.with_suffix('.part-'+str(os.getpid()))
        tmp.write_bytes(gzip.compress(filter_glb(data,exact),compresslevel=8,mtime=0))
        os.replace(tmp,cache)
    return base64.b64encode(cache.read_bytes()).decode('ascii')

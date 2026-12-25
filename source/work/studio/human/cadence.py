"""Derive a small speech amplitude track from each local recording.
Run in studio with python3 human/cadence.py. Requires FFmpeg for MP3 decode.
No audio is synthesized or transmitted by this tool.
"""
from array import array
from pathlib import Path
import base64, json, math, subprocess, sys
from course import scenes

base=Path(__file__).resolve().parent
rate=40
stride=16000//rate
def extract(src):
    data=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(src),'-map','0:a:0','-ac','1','-ar','16000','-f','s16le','-'])
    raw=array('h',data)
    if sys.byteorder!='little':
        raw.byteswap()
    windows=[raw[i:i+stride] for i in range(0,len(raw),stride)]
    power=[10*math.log10(1+sum(s*s for s in run)/len(run)) for run in windows]
    top=sorted(power)[int(.95*len(power))]
    # Gentle gate and soft knee. Keep pauses closed, even on loud lines.
    env=[min(1,max(0,1+(v-top)/29))**1.44 for v in power]
    a=[0]+env+[0]
    track=bytes(round(255*(.21*a[i]+.55*a[i+1]+.24*a[i+2])) for i in range(len(env)))
    assert max(track)>175,src
    return base64.b64encode(track).decode(),len(raw)/16

def build():
    out={'rate':rate,'lines':{}}
    root=base/'voices'
    for lesson,*_ in scenes():
        k=lesson['id']
        beats=out['lines'][k]=[]
        for i,t in enumerate(json.loads((root/(k+'.json')).read_text())):
            cycle,ms=extract(root/(k+'-'+str(i)+'.mp3'))
            assert abs(t['ms']-ms)<111,(k,i,ms)
            beats.append(cycle)
    (base/'cadence.json').write_text(json.dumps(out,separators=(',',':')))
    print(len(out['lines']),'dialogues,',sum(len(a) for a in out['lines'].values()),'envelopes')
if __name__=='__main__':
    build()

import sys,hashlib,json,gzip,base64,re,io
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
font=base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1]);f=TTFont(io.BytesIO(font))
assert f['name'].getDebugName(1)=='DejaVu Sans' and f['OS/2'].usWeightClass==400 and f['post'].italicAngle==0
assert all(ord(c) in f.getBestCmap() for c in 'gypqHIME')
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
D=json.loads(raw);cases={}
for c in D['cases']:
 a=c['actual'];key=(c['viewport'],a['skip'],a['text'],a['offset']);assert key not in cases
 im=np.frombuffer(bytes.fromhex(c['rgb_hex']),dtype=np.uint8).reshape(c['height'],c['width'],3);R,G,B=np.moveaxis(im,2,0)
 red=(R>150)&(G<90)&(B<90);assert red.sum()==c['redPixels'] and red.sum(axis=1).tolist()==c['redPerRow']
 assert c['font']['hash']==hashlib.sha256(font).hexdigest();cases[key]=red
for w in [1440,320]:
 for off in ['1px','3px']:
  A=cases[w,'auto','gypq',off];N=cases[w,'none','gypq',off];assert A.sum()<N.sum()
  H=cases[w,'auto','HIME',off];H2=cases[w,'none','HIME',off];assert np.array_equal(H,H2)
assert len(cases)==16 and len(D['negative'])==4
print('16 archive RGB states: independent red-pixel row reductions and exact non-descender equality, embedded WOFF and raw hash; four negative controls')

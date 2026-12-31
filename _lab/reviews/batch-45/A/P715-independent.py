import sys,hashlib,json,gzip
from pathlib import Path
from PIL import Image
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
D=json.loads(raw);cases={}
for c in D['cases']:
 a=c['actual']; key=(c['viewport'],c['preference'],a['declared'],a['disabled']);assert key not in cases;cases[key]=c
 im=Image.frombytes('RGB',(236,150),bytes.fromhex(c['rgb_hex']))
 for k,r in c['rects'].items():
  x,y,w,h=r;coords=[(int(x+w*.2),int(y+h*.5)),(int(x+w*.5),int(y+h*.5))]
  assert [list(im.getpixel(t)) for t in coords]==c['samples'][k]
 bg=a['styles']['swatch']['background']; v=[int(s) for s in bg[4:-1].split(',')]
 assert c['samples']['swatch']==[v,v]
for (w,pref,scheme,d),c in cases.items():
 light=cases[w,pref,'light',d]['actual']['styles']['probe']['background'];dark=cases[w,pref,'dark',d]['actual']['styles']['probe']['background'];assert light!=dark
 exp=dark if scheme=='dark' or (scheme=='light dark' and pref=='dark') else light
 assert c['actual']['styles']['probe']['background']==exp
assert len(cases)==32 and len(D['negative'])==8
print('32 archival unique states; pixel positions re-derived from raw RGB arrays, hash and color-scheme semantics checked; eight negative controls')

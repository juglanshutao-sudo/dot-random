import sys,hashlib,gzip,json
from pathlib import Path
from PIL import Image
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
D=json.loads(raw);cases={}
def expected(contain,over,pos,pt):
 x,y=pt;own=pos=='absolute' or contain=='paint'
 cx,cy=(105,35) if own else (65,15)
 insideP=40<=x<120 and 20<=y<85;insideC=cx<=x<cx+70 and cy<=y<cy+36
 if contain=='paint' or (over=='hidden' and own):insideC&=insideP
 return ((224,68,56),'child') if insideC else ((190,203,203),'parent') if insideP else ((255,255,255),'probe')
for c in D['cases']:
 a=c['actual'];key=(c['viewport'],a['contain'],a['overflow'],a['position']);assert key not in cases;cases[key]=c
 im=Image.frombytes('RGB',(c['width'],c['height']),bytes.fromhex(c['rgb_hex']))
 for i,pt in enumerate(c['points']):
  px,hit=expected(a['contain'],a['overflow'],a['position'],pt);assert tuple(c['pixels'][i])==im.getpixel(tuple(pt))==px and a['hits'][i]['target']==hit
assert len(cases)==16 and len(D['negative'])==2
print('16 archive states, independent geometry/hit and raw pixel check, raw SHA and two negative controls')

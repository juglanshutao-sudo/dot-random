import sys,hashlib,gzip,json
from pathlib import Path
from PIL import Image
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
D=json.loads(raw);cases={}
for c in D['cases']:
 a=c['actual'];key=(c['viewport'],c['forced'],c['preference'],a['adjust'],a['palette']);assert key not in cases;cases[key]=c
 im=Image.frombytes('RGB',(c['width'],c['height']),bytes.fromhex(c['rgb_hex']))
 for k,pt in c['coords'].items():assert list(im.getpixel(tuple(pt)))==c['samples'][k]
 assert a['active']==(c['forced']=='active')
 author=[(230,60,65),(142,72,199)][a['palette']]
 bg=tuple(map(int,a['styles']['swatch']['background'][4:-1].split(',')))
 assert tuple(c['samples']['swatch'])==bg
 if a['active'] and a['adjust']=='auto':assert bg!=author
 else:assert bg==author
assert len(cases)==32 and len(D['negative'])==8
print('32 independent archive RGB states and their coordinates verified, forced auto replaces author palettes, eight negative controls')

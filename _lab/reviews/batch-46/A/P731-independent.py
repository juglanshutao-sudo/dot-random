import sys,hashlib,re,base64,io,json,gzip
from pathlib import Path
from fontTools.ttLib import TTFont
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
s=(p/'index.html').read_text(); blobs=re.findall(r'data:font/woff;base64,([a-zA-Z0-9+/=]+)',s)
assert len(blobs)==1
font=TTFont(io.BytesIO(base64.b64decode(blobs[0])));family=font['name'].getDebugName(1);style=font['name'].getDebugName(2)
assert 'DejaVu' in family and style=='Book'
assert font['OS/2'].usWeightClass==400 and not (font['head'].macStyle&3) and font['post'].italicAngle==0
cmap=font.getBestCmap();assert all(ord(c) in cmap for c in 'AgHM')
assert (p/'LICENSE-font.txt').stat().st_size>100
print('independent WOFF parse name, weight 400, no bold/italic style bits, upright post angle and glyph coverage:',family,style)
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
data=json.loads(raw);cases={}
for c in data['cases']:
 a=c['actual'];key=(c['viewport'],c['declared'],a['weight'],a['style']);assert key not in cases;cases[key]=c
 px=bytes.fromhex(c['gray_hex']);assert len(px)==c['width']*c['height'] and hashlib.sha256(px).hexdigest()==c['pixelHash'];assert sum(x<128 for x in px)==c['darkArea']
 assert c['font']['sha256']==hashlib.sha256(base64.b64decode(blobs[0])).hexdigest()
for (w,syn,wt,sty),c in cases.items():
 b=cases[w,'none','400','normal']
 changed=(wt=='700' and 'weight' in syn) or (sty=='italic' and 'style' in syn)
 assert (c['pixelHash']!=b['pixelHash'])==changed,(w,syn,wt,sty)
assert len(cases)==32 and len(data['negative'])==2
print('32 archived raw luminance images: all SHA, area, font identity and selective synthesis differences verified; 2 negative controls')

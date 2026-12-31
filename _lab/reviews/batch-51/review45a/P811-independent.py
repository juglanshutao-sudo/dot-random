import sys,hashlib,gzip,json,re,base64,io,math
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1]);f=TTFont(io.BytesIO(font))
assert 'Lato' in f['name'].getDebugName(1) and f['OS/2'].usWeightClass==400
cm=f.getBestCmap();gsub=f['GSUB'].table;rules={}
for feat in gsub.FeatureList.FeatureRecord:
 if feat.FeatureTag=='liga':
  for i in feat.Feature.LookupListIndex:
   for s in gsub.LookupList.Lookup[i].SubTable:
    for first,ligs in s.ligatures.items():
     for lig in ligs:rules[(first,*lig.Component)]=lig.LigGlyph
def predict(text,enabled,size):
 original=[cm[ord(c)] for c in text];out=[];i=0
 while i<len(original):
  candidates=[key for key in rules if list(key)==original[i:i+len(key)]] if enabled else []
  if candidates:
   k=max(candidates,key=len);out.append(rules[k]);i+=len(k)
  else:out.append(original[i]);i+=1
 return len(out),sum(f['hmtx'][v][0] for v in out)*size/f['head'].unitsPerEm,sum(math.floor(f['hmtx'][v][0]*size/f['head'].unitsPerEm+.5) for v in out)
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
D=json.loads(raw);assert len(D['cases'])==24 and len(D['negative'])==2
for e in D['cases']:
 a=e['actual'];n,width,rounded=predict(a['text'],a['ligatures']=='common-ligatures',int(a['size'][:-2]));assert n==e['expectedGlyphs']==e['platformFonts'][0]['glyphCount'] and abs(width-e['expectedWidth'])<1e-10 and abs(rounded-a['width'])<.08 and rounded==e['expectedRoundedWidth']
 assert e['font']['hash']==hashlib.sha256(font).hexdigest()
 im=np.frombuffer(bytes.fromhex(e['rgb_hex']),dtype=np.uint8).reshape(e['height'],e['width'],3)
 black=np.all(im<90,axis=-1);assert black.sum()==e['blackPixels'] and hashlib.sha256(black.astype('uint8').tobytes()).hexdigest()==e['blackGlyphHash']
print('24 archived states independently predicted via general longest GSUB sequence matching and hmtx advances, raw RGB/black mask hash and font identity; two negative controls')

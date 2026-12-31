import sys,hashlib,gzip,json,re,base64,io,math
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
font=base64.b64decode(re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1]);f=TTFont(io.BytesIO(font))
assert f['name'].getDebugName(1)=='Inter' and f['OS/2'].usWeightClass==400
features={x.FeatureTag:x.Feature.LookupListIndex for x in f['GSUB'].table.FeatureList.FeatureRecord}
assert 'pnum' in features and 'tnum' in features
mapping={}
for name in ['pnum','tnum']:
 d={}
 for i in features[name]:
  for s in f['GSUB'].table.LookupList.Lookup[i].SubTable:d.update(getattr(s,'mapping',{}))
 mapping[name]=d
cmap=f.getBestCmap();U=f['head'].unitsPerEm
def expected(text,size,variant):
 glyph=[cmap[ord(c)] for c in text]
 if variant=='tabular-nums':glyph=[mapping['tnum'].get(g,g) for g in glyph]
 if variant=='proportional-nums':glyph=[mapping['pnum'].get(g,g) for g in glyph]
 return sum(math.floor(f['hmtx'][g][0]*size/U+.5) for g in glyph)
assert len({f['hmtx'][mapping['tnum'][g]][0] for g in cmap.values()})==1
assert len({f['hmtx'][g][0] for g in cmap.values()})>1
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
D=json.loads(raw);assert len(D['cases'])==12 and len(D['negative'])==4
for c in D['cases']:
 a=c['actual'];size=int(a['size'][:-2]);v=a['variant'];pred={k:expected(txt,size,v) for k,txt in [('ones','1111'),('eights','8888'),('mixed','0123')]}
 assert pred==a['widths'],(pred,a)
 im=np.frombuffer(bytes.fromhex(c['rgb_hex']),dtype=np.uint8).reshape(c['height'],c['width'],3);R,G,B=np.moveaxis(im,2,0)
 black=(R<90)&(G<90)&(B<90);red=(R>150)&(G<90)&(B<90)
 assert hashlib.sha256(black.astype('uint8').tobytes()).hexdigest()==c['blackGlyphHash'] and np.sum(black)==c['blackPixels']
 assert np.where(red.any(axis=0))[0].tolist()==c['redLineXs'] and hashlib.sha256(im.tobytes()).hexdigest()==c['pixelHash']
 assert c['font']['hash']==hashlib.sha256(font).hexdigest()
print('12 archived states exactly predicted from embedded GSUB and hmtx rounded per-glyph advances; raw RGB hash + black glyph and red line coordinates independently confirmed')

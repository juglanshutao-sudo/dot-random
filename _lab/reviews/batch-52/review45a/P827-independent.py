import sys,hashlib,gzip,json,re,base64,io,math
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1]);f=TTFont(io.BytesIO(font))
assert 'IBM Plex Sans' in f['name'].getDebugName(1) and f['OS/2'].usWeightClass==400 and 'OFL' in (p/'LICENSE-font.txt').read_text()
cmap=f.getBestCmap();gset=f.getGlyphSet();gsub=f['GSUB'].table;units=f['head'].unitsPerEm
def mapped(c,mode):
 g=cmap[ord(c)]
 tag={'sub':'subs','super':'sups'}.get(mode)
 if tag:
  for rec in gsub.FeatureList.FeatureRecord:
   if rec.FeatureTag!=tag:continue
   for i in rec.Feature.LookupListIndex:
    for tab in gsub.LookupList.Lookup[i].SubTable:
     if g in tab.mapping:g=tab.mapping[g]
 return g
def predict(s,mode,size,base):
 gs=[mapped(c,mode) for c in s];bounds=[]
 for g in gs:
  pen=BoundsPen(gset);gset[g].draw(pen);bounds.append(pen.bounds)
 lo=min(v[1] for v in bounds);hi=max(v[3] for v in bounds)
 return gs,sum(f['hmtx'][g][0]*size/units for g in gs),(base-hi*size/units,base-lo*size/units)
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();D=json.loads(raw);assert len(D['cases'])==24 and len(D['negative'])==4
 for e in D['cases']:
  a=e['actual'];g,w,Y=predict(a['text'],a['variant'],int(a['size'][:-2]),a['baseline']);assert g==e['expectedGlyphs'] and abs(w-e['expectedWidth'])<1e-9 and abs(w-a['width'])<2.1
  assert e['font']['hash']==hashlib.sha256(font).hexdigest();v=e['platformFonts'];assert len(v)==1 and v[0]['glyphCount']==4 and v[0]['isCustomFont']
  im=np.frombuffer(bytes.fromhex(e['rgb_hex']),dtype=np.uint8).reshape(e['height'],e['width'],3);mask=(np.max(im,axis=2)<90).astype('uint8')*255;ys,xs=np.nonzero(mask)
  assert e['blackBBox']==[int(min(xs)),int(min(ys)),int(max(xs)+1),int(max(ys)+1)] and hashlib.sha256(mask.tobytes()).hexdigest()==e['blackGlyphHash'];assert abs(min(ys)-Y[0])<3.1 and abs(max(ys)+1-Y[1])<3.1
 print('24 archived GSUB glyph identities, hmtx predicted advances, independent outlines, raw RGB mask/hash and 4 counterexamples')

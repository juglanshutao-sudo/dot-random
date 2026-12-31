import sys,hashlib,gzip,json,re,base64,io
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image,ImageFont,ImageDraw
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1]);f=TTFont(io.BytesIO(font));assert 'Jost' in f['name'].getDebugName(1) and 'OFL' in (p/'LICENSE-font.txt').read_text()
c=f.getBestCmap();U=f['head'].unitsPerEm;g=f['GSUB'].table
rules={}
for r in g.FeatureList.FeatureRecord:
 if r.FeatureTag=='ss01':
  for i in r.Feature.LookupListIndex:
   for tab in g.LookupList.Lookup[i].SubTable:rules.update(tab.mapping)
def predict(s,size,alt):
 gs=[c[ord(ch)] for ch in s]
 if alt:gs=[rules.get(x,x) for x in gs]
 W=sum(f['hmtx'][x][0]*size/U for x in gs)
 rf=ImageFont.truetype(io.BytesIO(font),size,layout_engine=ImageFont.Layout.RAQM);features=['ss01' if alt else '-ss01','-kern'];width=rf.getlength(s,features=features);assert abs(W-width)<.15
 im=Image.new('L',(230,100),255);ImageDraw.Draw(im).text((10,10),s,fill=0,font=rf,features=features);M=(np.asarray(im)<90).astype('uint8')*255
 ys,xs=np.nonzero(M);return gs,W,width,M,[int(min(xs)),int(min(ys)),int(max(xs)+1),int(max(ys)+1)]
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();D=json.loads(raw);assert len(D['cases'])==24 and len(D['negative'])==4
 for e in D['cases']:
  a=e['actual'];gs,W,w,M,B=predict(a['text'],int(a['size'][:-2]),a['variant']!='normal')
  assert gs==e['model']['glyphs'] and abs(W-e['model']['width'])<1e-9 and abs(w-e['model']['raqmWidth'])<1e-9 and B==e['model']['raqmBBox'] and hashlib.sha256(M.tobytes()).hexdigest()==e['model']['raqmHash']
  assert e['font']['hash']==hashlib.sha256(font).hexdigest();v=e['platformFonts'];assert len(v)==1 and v[0]['glyphCount']==len(a['text']) and v[0]['isCustomFont']
  im=np.frombuffer(bytes.fromhex(e['rgb_hex']),dtype=np.uint8).reshape(e['height'],e['width'],3);mask=(np.max(im,axis=2)<90).astype('uint8')*255
  assert hashlib.sha256(mask.tobytes()).hexdigest()==e['blackGlyphHash']==e['explicitSs01Hash']
 print('24 archived GSUB substitutions, RAQM mask and exact advances, actual Chromium RGB and explicit feature hash, four negative fixtures')
 for s in ['aba','haha','aHHa','HHH']:
  v=[predict(s,36,k) for k in [False,True]]
  if 'a' in s:assert v[0][1]<v[1][1] and not np.array_equal(v[0][3],v[1][3])
  else:assert v[0][1]==v[1][1] and np.array_equal(v[0][3],v[1][3])
 print('four fresh mixed/unaffected strings at 36px independently shaped')

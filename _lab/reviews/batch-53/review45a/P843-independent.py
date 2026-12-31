import sys,hashlib,gzip,json,re,base64,io
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.boundsPen import BoundsPen
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());font=base64.b64decode(re.search(r'data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1]);f=TTFont(io.BytesIO(font))
assert 'Open Sans' in f['name'].getDebugName(1) and 'OFL' in (p/'LICENSE-font.txt').read_text()
axes={x.axisTag:[x.minValue,x.defaultValue,x.maxValue] for x in f['fvar'].axes};assert axes=={'wght':[300,400,800],'wdth':[75,100,100]}
instances={}
def predict(stretch,size,text):
 if stretch not in instances:instances[stretch]=instantiateVariableFont(TTFont(io.BytesIO(font)),{'wdth':stretch,'wght':400},inplace=True)
 T=instances[stretch];c=T.getBestCmap();U=T['head'].unitsPerEm;gs=T.getGlyphSet();widths=[];bounds=[]
 for ch in text:
  g=c[ord(ch)];widths.append(T['hmtx'][g][0]*size/U);pen=BoundsPen(gs);gs[g].draw(pen);bounds.append(pen.bounds)
 return sum(widths),bounds
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();D=json.loads(raw);assert len(D['cases'])==24 and len(D['negative'])==4
 for e in D['cases']:
  a=e['actual'];w,b=predict(float(a['stretch'][:-1]),int(a['size'][:-2]),a['text']);assert abs(w-e['expectedWidth'])<1e-9 and abs(w-a['width'])<2.1
  assert e['font']['hash']==hashlib.sha256(font).hexdigest() and e['font']['axes']==axes
  v=e['platformFonts'];assert len(v)==1 and v[0]['glyphCount']==4 and v[0]['isCustomFont']
  im=np.frombuffer(bytes.fromhex(e['rgb_hex']),dtype=np.uint8).reshape(e['height'],e['width'],3);mask=(np.max(im,axis=2)<90).astype('uint8')
  assert hashlib.sha256(mask.tobytes()).hexdigest()==e['blackGlyphHash']==e['explicitWdthHash'] and mask.sum()==e['blackPixels']
 print('24 archived variable font instances, native CDP and independent hmtx widths, raw pixel/hash and four counterexamples')
 # fresh unexposed widths: actual font metric and outline vary, not merely CSS transform.
 for c in ['H','W','I','a']:
  vals=[predict(s,36,c) for s in [78,83,92,99]];assert all(a[0]<b[0] for a,b in zip(vals,vals[1:])) and vals[0][1]!=vals[-1][1]
 print('four fresh glyphs across four intermediate wdth values: strictly varying advances/outline geometry')

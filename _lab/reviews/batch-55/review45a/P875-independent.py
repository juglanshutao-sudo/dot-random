from pathlib import Path
import sys,hashlib,gzip,json,re,base64,io
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image,ImageFont,ImageDraw
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());fonts={}
for family,name in [('Genuine','Barlow'),('Missing','Jost')]:
 data=base64.b64decode(re.search(r'font-family:'+family+r';src:url\(data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text())[1])
 f=TTFont(io.BytesIO(data));assert name in f['name'].getDebugName(1) and 'OFL' in (p/f'LICENSE-{name}.txt').read_text()
 c=f.getBestCmap();maps={}
 for tag in ['smcp','c2sc']:
  q={}
  for rec in f['GSUB'].table.FeatureList.FeatureRecord:
   if rec.FeatureTag!=tag:continue
   for i in rec.Feature.LookupListIndex:
    for table in f['GSUB'].table.LookupList.Lookup[i].SubTable:q.update(table.mapping)
  maps[tag]=q
 fonts[family]=(data,f,c,maps)
assert fonts['Genuine'][3]['smcp'] and fonts['Genuine'][3]['c2sc'] and not any(fonts['Missing'][3].values())
def predict(family,mode,text,size=48):
 data,f,c,maps=fonts[family];glyph=[]
 for ch in text:
  g=c[ord(ch)];tag='smcp' if ch.islower() else 'c2sc';use=mode=='all-small-caps' or (mode=='small-caps' and ch.islower())
  glyph.append(maps[tag].get(g,g) if use else g)
 W=sum(f['hmtx'][g][0]*size/f['head'].unitsPerEm for g in glyph)
 face=ImageFont.truetype(io.BytesIO(data),size,layout_engine=ImageFont.Layout.RAQM);ft=['-kern','smcp' if mode!='normal' else '-smcp','c2sc' if mode=='all-small-caps' else '-c2sc'];R=face.getlength(text,features=ft);assert abs(R-W)<.25
 im=Image.new('L',(230,100),255);ImageDraw.Draw(im).text((10,10),text,font=face,features=ft,fill=0);Q=(np.asarray(im)<90).astype('uint8')*255;y,x=np.nonzero(Q);bbox=[int(min(x)),int(min(y)),int(max(x)+1),int(max(y)+1)]
 return glyph,W,R,Q,bbox
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();D=json.loads(raw);assert len(D['cases'])==48 and len(D['negative'])==2
 for e in D['cases']:
  a=e['actual'];f=a['family'];gs,W,R,Q,B=predict(f,a['caps'],a['text'])
  m=e['model'];assert m['hash']==hashlib.sha256(fonts[f][0]).hexdigest() and m['glyphs']==gs and abs(m['width']-W)<1e-9 and abs(m['raqmWidth']-R)<1e-9 and m['raqmBBox']==B and m['raqmHash']==hashlib.sha256(Q.tobytes()).hexdigest()
  im=np.frombuffer(bytes.fromhex(e['rgb_hex']),dtype=np.uint8).reshape(e['height'],e['width'],3);mask=(np.max(im,axis=2)<90).astype('uint8')*255;ys,xs=np.nonzero(mask);assert e['blackBBox']==[int(min(xs)),int(min(ys)),int(max(xs)+1),int(max(ys)+1)] and e['blackHash']==hashlib.sha256(mask.tobytes()).hexdigest()
  if f=='Genuine':assert e['explicitFeatureHash']==e['blackHash']
  if f=='Genuine' or a['synthesis']=='none' or a['caps']=='normal':assert abs(a['width']-W)<2.1
  v=e['platformFonts'];assert len(v)==1 and v[0]['glyphCount']==4 and v[0]['isCustomFont']
 print('48 archived states across both original licensed fonts: exact GSUB/RAQM model, raw Chrome RGB hashes, 2 negative fixtures')
 for text in ['xXyY','mM','HH']:
  for family in ['Genuine','Missing']:
   n,a,b=[predict(family,k,text,40) for k in ['normal','small-caps','all-small-caps']]
   if family=='Missing':assert n[0]==a[0]==b[0] and np.array_equal(n[3],b[3])
   else:assert n[0]!=b[0] and not np.array_equal(n[3],b[3])
 print('three fresh mixed/uppercase strings independently shaped in both fonts at 40px')

import pathlib,sys,json,gzip,hashlib,math,re,base64,io,numpy as np
from fontTools.ttLib import TTFont
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw)
if n==811:
 s=(p/'index.html').read_text();m=re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',s);font=base64.b64decode(m.group(1));f=TTFont(io.BytesIO(font));gsub=f['GSUB'].table;look=[i for r in gsub.FeatureList.FeatureRecord if r.FeatureTag=='liga' for i in r.Feature.LookupListIndex]
 cmap=f.getBestCmap();ligmap={}
 for i in look:
  for table in gsub.LookupList.Lookup[i].SubTable:
   for a,ls in table.ligatures.items():
    for lig in ls:ligmap[(a,*lig.Component)]=lig.LigGlyph
for row in arch['cases']:
 a=row['actual']
 if n==809:
  h=70 if a['height']=='70px' else 12 if a['mode']=='content-hidden' else 52;assert a['parent']['h']==h and a['follow']['y']==18+h
  exp=['child','child'] if a['mode']=='visible' else ['parent','parent' if h==70 else 'follow'] if a['mode']=='content-hidden' else ['probe','probe']
  assert [v['target'] for v in a['hits']]==exp
 elif n==810:
  x=a['target']['x'];w=a['target']['w'];box=[x+w/4,45,x+3*w/4,75] if a['units']=='objectBoundingBox' else [max(x,50),30,min(x+w,100),60]
  assert row['actualBox']==box
  alpha=np.frombuffer(bytes.fromhex(row['alpha_hex']),dtype=np.uint8).reshape(row['height'],row['width']);Y,X=np.indices(alpha.shape);expected=np.where((X+.5>=box[0])&(X+.5<box[2])&(Y+.5>=box[1])&(Y+.5<box[3]),round(255*float(a['opacity'])),0)
  assert np.max(abs(alpha.astype(int)-expected))<=1
 elif n==811:
  assert hashlib.sha256(font).hexdigest()==row['font']['hash'];g=[cmap[ord(ch)] for ch in a['text']]
  if a['ligatures']=='common-ligatures' and a['text'] in ('fifi','flfl'):g=[ligmap[tuple(g[:2])]]*2
  expect=sum(f['hmtx'][x][0] for x in g)*float(a['size'][:-2])/f['head'].unitsPerEm
  assert abs(expect-a['width'])<2 and row['platformFonts'][0]['glyphCount']==len(g)
  pix=bytes.fromhex(row['rgb_hex']);black=bytes(1 if max(pix[i:i+3])<90 else 0 for i in range(0,len(pix),3))
  assert hashlib.sha256(black).hexdigest()==row['blackGlyphHash'] and sum(black)==row['blackPixels']
 elif n==812:
  assert a['selected']==[o['value'] for o in a['options'] if o['selected']]
  assert a['formData']==[['pick',o['value']] for o in a['options'] if o['selected'] and not o['disabled']]
print('archive',len(arch['cases']),'verified')

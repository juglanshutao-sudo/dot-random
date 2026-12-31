import pathlib,sys,json,gzip,hashlib,re,base64,io
from fontTools.ttLib import TTFont
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw)
if n==779:
 s=(p/'index.html').read_text();m=re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',s);font=base64.b64decode(m.group(1));f=TTFont(io.BytesIO(font));features={x.FeatureTag for x in f['GSUB'].table.FeatureList.FeatureRecord};assert {'pnum','tnum'}<=features
for row in arch['cases']:
 a=row['actual']
 if n==777:
  b,r=a['base'],a['annotation'];v=a['writingMode']=='vertical-rl';axis='x' if v else 'y';dim='w' if v else 'h'
  above=r[axis]+r[dim]/2>b[axis]+b[dim]/2 if v else r[axis]+r[dim]/2<b[axis]+b[dim]/2
  assert above==(a['position']=='over')
 elif n==778:
  pe=a['pointerEvents'];f=a['fill']!='none';s=a['stroke']!='none';v=a['visibility']=='visible'
  exp=[f and v,s and v,False] if pe=='visiblepainted' else [True,False,False] if pe=='fill' else [False,True,False] if pe=='stroke' else [True,True,False]
  exp=['shape' if q else 'bg' for q in exp];assert [x['target'] for x in a['points']]==exp and [x['id'] for x in row['clicks']]==exp
 elif n==779:
  assert hashlib.sha256(font).hexdigest()==row['font']['hash'] and row['platformFonts'][0]['isCustomFont'];widths=a['widths']
  if a['variant']=='tabular-nums':assert max(widths.values())-min(widths.values())<.1
  if a['variant']=='proportional-nums':assert widths['eights']>widths['ones']
  pix=bytes.fromhex(row['rgb_hex']);assert len(pix)==row['width']*row['height']*3
  mask=bytes(1 if max(pix[i:i+3])<90 else 0 for i in range(0,len(pix),3));assert hashlib.sha256(mask).hexdigest()==row['blackGlyphHash'] and sum(mask)==row['blackPixels']
  assert hashlib.sha256(pix).hexdigest()==row['pixelHash']
 elif n==780:
  assert a['valid']==(not a['required'] or bool(a['files'])) and not a['typeMismatch']
  assert a['formData'][0][1]==(a['files'][0] if a['files'] else {'name':'','type':'application/octet-stream','size':0})
print('archived',len(arch['cases']),'verified')

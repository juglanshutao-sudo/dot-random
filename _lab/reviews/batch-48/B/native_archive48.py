import pathlib,sys,json,gzip,hashlib,math,re,base64,io
from fontTools.ttLib import TTFont
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];a=json.loads(raw)
if n==763:
 s=(p/'index.html').read_text();m=re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',s);font=base64.b64decode(m.group(1));f=TTFont(io.BytesIO(font));assert f['OS/2'].usWeightClass==400 and f['post'].italicAngle==0
for row in a['cases']:
 r=row['actual']
 if n==761:
  x=r['chars'];axis='y' if r['writingMode']=='vertical-rl' else 'x';assert all(x[i][axis]<x[i+1][axis] for i in range(len(x)-1))
 elif n==762:
  px,py=row['pivot'];deg=math.radians(r['angle']);c=math.cos(deg);s=math.sin(deg)
  exp=[c,s,-s,c,px-c*px+s*py,py-s*px-c*py]
  assert all(abs(x-y)<1e-5 for x,y in zip(exp,r['ctm']))
 elif n==763:
  assert hashlib.sha256(font).hexdigest()==row['font']['hash'] and row['platformFonts'][0]['isCustomFont']
  pix=bytes.fromhex(row['rgb_hex']);assert len(pix)==row['width']*row['height']*3
  assert sum(row['redPerRow'])==row['redPixels']
 elif n==764:
  ck=r['radios'];valid=not r['required'] or ck['a']['checked'] or ck['b']['checked'];assert r['valid']==valid
  exp=[['choice','A']] if ck['a']['checked'] and not r['disabledA'] else [['choice','B']] if ck['b']['checked'] else []
  assert r['data']==exp and r['otherData']==[['choice','C']]
print('archived',len(a['cases']),'verified')

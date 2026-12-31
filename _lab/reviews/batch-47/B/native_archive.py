import pathlib,sys,json,gzip,hashlib
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());arch=json.loads(raw);assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
for row in arch['cases']:
 a=row['actual']
 if n==745:
  assert abs(a['gap']-(0 if a['mode']=='collapse' else 6))<1e-6
  pix=bytes.fromhex(row['rgb_hex']);assert len(pix)==row['width']*row['height']*3
  for pt,color in zip(row['points'],row['pixels']):
   q=(pt[1]*row['width']+pt[0])*3;assert list(pix[q:q+3])==color
 elif n==746:
  assert abs(a['topFromAnchor']-(a['box']['y']-a['y']))<1e-6
  assert abs(a['centerFromAnchor']-(a['box']['y']+a['box']['h']/2-a['y']))<1e-6
 elif n==747:
  bg=[[230,60,65],[142,72,199]][a['palette']]
  if not a['active'] or a['adjust']=='none':assert row['samples']['swatch']==bg
  else:assert row['samples']['swatch']!=bg
 elif n==748:
  off=a['fieldsetDisabled'];solo=a['solo'];expected={k:v['value'] for k,v in a['controls'].items() if not (solo if k=='first' else off if k in ['body','second','opt'] else False) and (k!='opt' or v['checked'])}
  assert dict(a['formData'])==expected
print('archive',len(arch['cases']),'verified')

import json,math,gzip
from pathlib import Path
p=Path(__file__).parent
f=p/'evidence/raw.json';raw=f.read_text() if f.exists() else gzip.decompress((p/'evidence/raw.json.gz').read_bytes());rows=json.loads(raw)
for r in rows:
 for key in ['median','kmeans']:
  m=r[key];ps=r['pixels'];pal=m['palette'];assert len(pal)==r['K']==len(set(map(tuple,pal)))
  sse=0
  for x,i in zip(ps,m['indices']):
   ds=[sum((a-b)**2 for a,b in zip(x,c)) for c in pal];assert i==ds.index(min(ds));sse+=ds[i]
  assert sse==m['sse'] and abs(sse/(len(ps)*3)-m['mse'])<1e-12
  if key=='kmeans':assert all(x>=y for x,y in zip(m['history'],m['history'][1:]+[m['sse']]))
print('PASS independent Python RGB SSE/reconstruction, 60 palettes / 15,360 pixels')

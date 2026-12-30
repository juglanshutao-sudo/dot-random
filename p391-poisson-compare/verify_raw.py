from pathlib import Path
import json,math,itertools,statistics,gzip
p=Path(__file__).parent;f=p/'evidence/raw.json';rows=json.loads(f.read_text() if f.exists() else gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
for r in rows:
 for k in ['dart','bridson']:
  m=r[k];pts=m['points'];n=len(pts);dist=min(math.dist(a,b) for a,b in itertools.combinations(pts,2));assert dist>=r['r']-1e-12;assert abs(dist-m['min'])<1e-12
  probes=[min(math.dist((x/20,y/20),p) for p in pts) for x in range(21) for y in range(21)]
  assert abs(max(probes)-m['gridMax'])<1e-12 and abs(statistics.mean(probes)-m['gridMean'])<1e-12
  assert m['attempts']==n+m['outside']+m['close']<=r['budget']
  assert all(0<=v<1 for p in pts for v in p)
print('PASS independent 48 point sets exact pairwise separation and 21,168 coverage probes')

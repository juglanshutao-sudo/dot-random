from pathlib import Path
import sys,json
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==144
sums={};nq=0
for row in rows:
 pts=row['p'];assert len(pts)==row['n'] and len(set(x['id'] for x in pts))==len(pts)
 byid={x['id']:x for x in pts}
 for item in row['results']:
  q=item['q'];a=item['kd'];b=item['linear'];dist=lambda p:(p['x']-q['x'])**2+(p['y']-q['y'])**2
  nearest=min(pts,key=lambda p:(dist(p),p['id']))
  assert a['point']==b['point']==nearest and a['distance2']==b['distance2']==dist(nearest)
  assert a['visits']==len(a['visited'])==len(set(a['visited'])) and nearest['id'] in a['visited']
  assert b['visits']==len(pts)
  # Independent verification of distances on every claimed visited point and visited-set minimum.
  visited=[byid[x] for x in a['visited']]
  assert min(visited,key=lambda p:(dist(p),p['id']))==nearest
  s=sums.setdefault(row['type'],[0,0,0]);s[0]+=1;s[1]+=a['visits'];s[2]+=b['visits'];nq+=1
assert nq==720
print('Independent brute-force nearest with exact tie rule:',nq,'queries agree; visits unique and totals',sums)

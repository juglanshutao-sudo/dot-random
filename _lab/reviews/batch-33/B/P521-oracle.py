import json
a=json.load(open('evidence/layout.json'))
counts=0
for c in a['cases']:
 s=c['v']['s'];width=c['v']['w']
 for row in c['rows']:
  m=row['metrics'];boxes=[(s[i],q) for i,L in enumerate(row['chars']) for q in L if q['w']>.01]
  assert len(row['chars'])==len(s) and row['width']==width and row['height']==30*m['lines']
  assert m['visibleRects']==len(boxes)
  assert m['spacePositive']==len({i for i,L in enumerate(row['chars']) if s[i] in ' \t' and any(q['w']>.01 for q in L)})
  R=max([0]+[q['x']+q['w'] for _,q in boxes]);L=min([0]+[q['x'] for _,q in boxes])
  assert abs(R-m['right'])<1e-5 and abs(L-m['left'])<1e-5 and abs(max(0,R-width,-L)-m['overflow'])<1e-5
  counts+=1
print('PASS',counts,'archived layouts, per-char nonzero Range geometry, line height and overflow aggregation')

from pathlib import Path
import json,math
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text());assert len(rows)==432
for r in rows:
 a=r['words'];n=len(a);w=r['width'];last=r['lastCost']
 def line(i,j):
  used=len(' '.join(a[i:j]));return math.inf if used>w else 0 if j==n and not last else (w-used)**2
 for k in ['greedy','optimal']:
  t=r[k];assert sum(line(x['i'],x['j']) for x in t['lines'])==t['cost']
  assert [word for l in t['lines'] for word in l['words']]==a
  assert all(l['length']==len(' '.join(l['words']))<=w for l in t['lines'])
 if n==12:
  best=math.inf
  for mask in range(1<<(n-1)):
   ends=[i for i in range(1,n) if mask>>(i-1)&1]+[n]
   best=min(best,sum(line(i,j)for i,j in zip([0]+ends,ends)))
 else:
  d=[0]+[math.inf]*n
  for j in range(1,n+1):d[j]=min(d[i]+line(i,j) for i in range(j))
  best=d[-1]
 assert r['optimal']['cost']==best<=r['greedy']['cost']
print('PASS all 432 cases: 216 exhaustive 2^11 break subsets; 216 independent forward shortest path; line feasibility/cost and exact optimum checked')

import json,sys
from pathlib import Path
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(rows)==120
count=0
for r in rows:
 m,n,seed,typ=r['m'],r['n'],r['seed'],r['type']
 a=seed
 def draw():
  global a
  a=(a*1664525+1013904223)%2**32
  return a*m//2**32
 base=draw()
 keys=[i*m+(base if typ=='collision' else draw()) for i in range(n)]
 queries=keys+[(n+i)*m+(base if typ=='collision' else draw()) for i in range(n)]
 assert r['keys']==keys and r['queries']==queries and len(set(keys))==n
 # derive open address placement using minimum modular displacement among unused slots;
 # chaining probes equal ordinal within bucket, missing key scans entire bucket.
 used={};buckets={j:[] for j in range(m)}
 ips=0;cps=0
 for k in keys:
  h=k%m
  j=min((j for j in range(m) if j not in used),key=lambda j:(j-h)%m)
  ips+=(j-h)%m+1;used[j]=k
  cps+=len(buckets[h]);buckets[h].append(k)
 pos={k:j for j,k in used.items()}
 li=lm=ci=cm=0
 for k in queries:
  h=k%m
  if k in pos:
   li+=(pos[k]-h)%m+1;ci+=buckets[h].index(k)+1
  else:
   lm+=min(((j-h)%m+1 for j in range(m) if j not in used),default=m)
   cm+=len(buckets[h])
 for mode,expected in [('linear',(ips,li,lm)),('chain',(cps,ci,cm))]:
  q=r[mode]
  assert tuple(q[x] for x in ['insertProbes','hitProbes','missProbes'])==expected,(r['seed'],r['n'],typ,mode)
  assert [x['found'] for x in q['lookup']]==[True]*n+[False]*n
 count+=2*n
print(f'{len(rows)} paired loads; {count} independently regenerated hit/miss queries; exact counts match')

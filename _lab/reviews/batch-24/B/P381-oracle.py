from pathlib import Path
import hashlib,gzip,json,numpy as np
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==162
total=0;areas=0
for r in R:
 n=r['n'];s=r['seed'];t=r['type'];a=r['area']
 def rand(k):
  global s
  s=(1664525*s+1013904223)%2**32
  return s*k//2**32
 g=[i%n-i//n if t=='gradient' else (rand(21)-10 if rand(10)==0 else 0) if t=='sparse' else rand(21)-10 for i in range(n*n)]
 qs=[]
 for i in range(r['q']):
  wh=[1+rand(min(n,3)) if a=='small' else (n+1)//2+rand(n-(n+1)//2+1) if a=='large' else 1+rand(n) for k in range(2)]
  w,h=wh;x=rand(n-w+1);y=rand(n-h+1);qs.append([x,y,x+w,y+h])
 assert g==r['g'] and qs==r['qs']
 G=np.array(g).reshape(n,n);S=np.pad(G.cumsum(axis=0).cumsum(axis=1),((1,0),(1,0)))
 assert S.tolist()==r['S'];area=0
 for q,z in zip(qs,r['results']):
  x,y,u,v=q;zref=int(G[y:v,x:u].sum());ar=(u-x)*(v-y);area+=ar
  assert z==dict(rect=q,area=ar,sum=zref,direct=zref)
 assert r['buildOps']==2*n*n and r['queryOps']==3*len(qs) and r['directOps']==area
 total+=len(qs);areas+=area
print('PASS all 162 seeded grid/query ensembles,',total,'direct slicing sums',areas,'pixel additions, exact cumulative matrix and counters')

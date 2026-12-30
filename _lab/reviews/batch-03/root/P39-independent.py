import sys,json,numpy as np
from pathlib import Path
p=Path(sys.argv[1]); rows=json.loads((p/'evidence/experiment.json').read_text())['rows']; assert len(rows)==192
for r in rows:
  n=r['n']; s=r['seed']; bits=[]
  for i in range(n*n):
    s=(1664525*s+1013904223)%2**32; bits.append(s/2**32<r['p'])
  a=np.array(bits,dtype=np.int16).reshape(n,n); assert a.sum()==r['initial']; e=0 if a.sum()==0 else None
  for k in range(1,r['t']+1):
    count=sum(np.roll(a,(i,j),(0,1)) for i in (-1,0,1) for j in (-1,0,1) if i or j)
    if r['rule']=='Life': a=((count==3)|((a==1)&(count==2))).astype(np.int16)
    elif r['rule']=='HighLife': a=(((a==0)&((count==3)|(count==6)))|((a==1)&((count==2)|(count==3)))).astype(np.int16)
    else: a=((a==0)&(count==2)).astype(np.int16)
    if e is None and a.sum()==0:e=k
  assert a.sum()==r['final'],r;assert e==r['extinct'],r
paired={(r['seed'],r['p'],r['rule']):r['final'] for r in rows}; diffs=[paired[(seed,p,'HighLife')]-paired[(seed,p,'Life')] for seed in range(101,117) for p in (.15,.3,.45,.6)]
assert len(diffs)==64 and sum(i<0 for i in diffs)==22 and sum(i>0 for i in diffs)==42
print('Independent numpy torus simulation: 192/192 initial/final/extinction values match; 64 paired comparisons, 22 counterexamples to universal hypothesis')

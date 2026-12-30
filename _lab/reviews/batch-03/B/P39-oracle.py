"""NumPy roll oracle, no import of author's rule implementation."""
import numpy as np, json
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())['rows'];B={'Life':([3],[2,3]),'HighLife':([3,6],[2,3]),'Seeds':([2],[])}
assert len(rows)==192 and len({(x['rule'],x['p'],x['seed']) for x in rows})==192
for r in rows:
 n=r['n'];x=r['seed'];L=[]
 for i in range(n*n):
  x=(1664525*x+1013904223)%(2**32);L.append(int(x/(2**32)<r['p']))
 g=np.array(L,dtype=np.int16).reshape(n,n);assert int(g.sum())==r['initial'];extinct=None if r['initial'] else 0;b,s=B[r['rule']]
 for t in range(1,r['t']+1):
  neighbors=sum(np.roll(g,(dy,dx),(0,1)) for dy in [-1,0,1] for dx in [-1,0,1] if dx!=0 or dy!=0);g=np.where(g==1,np.isin(neighbors,s),np.isin(neighbors,b)).astype(np.int16)
  if extinct is None and g.sum()==0:extinct=t
 assert int(g.sum())==r['final'] and extinct==r['extinct'],r
lookup={(x['rule'],x['p'],x['seed']):x['final'] for x in rows};d=[]
for (rule,p,seed),value in lookup.items():
 if rule=='Life':d.append((p,seed,lookup['HighLife',p,seed]-value))
print(f'NumPy-roll independent oracle: {len(rows)} exact initial/final/extinction, {sum(x[2]>0 for x in d)} HighLife greater, {sum(x[2]<0 for x in d)} lesser, {sum(x[2]==0 for x in d)} equal; witness P=.15 seed103 delta {next(x[2] for x in d if x[:2]==(.15,103))}')

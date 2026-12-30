import json,csv
from pathlib import Path
import numpy as np
from scipy.linalg import expm
p=Path(__file__).resolve().parent/'evidence';data=json.loads((p/'experiment.json').read_text());out=[]
for a in data:
 N,m,r=a['N'],a['m'],a['r'];D=np.diag([-2.]*N)+np.diag([1.]*(N-1),1)+np.diag([1.]*(N-1),-1);I=np.eye(N);x=np.sin(np.arange(1,N+1)*m*np.pi/(N+1));be=x.copy();cn=x.copy();E=expm(r*D);ex=x.copy();maxdiff=0
 for j,b in enumerate(a['data']):
  if j:be=np.linalg.solve(I-r*D,be);cn=np.linalg.solve(I-r*D/2,(I+r*D/2)@cn);ex=E@ex
  err=max(float(np.max(np.abs(v-np.array(b[k])))) for v,k in [(be,'be'),(cn,'cn'),(ex,'exact')]);assert err<1e-10;maxdiff=max(maxdiff,err)
 out.append([m,r,a['gB'],a['gC'],a['errB'],a['errC'],maxdiff])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['m','r','BE','CN','BE_err','CN_err','oracle_diff']);w.writerows(out)
print('PASS',len(out),'full matrix sweeps,',len(out)*13*31,'node-time triples; maximum oracle difference',max(x[-1] for x in out),'CN flips',sum(x[3]<0 for x in out))

import json,sys,math,subprocess,csv
from pathlib import Path
import numpy as np
from scipy.special import ndtr
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
def replay(N,S,seed):
 counts=np.zeros(N+1,dtype=np.int64);state=seed
 # vectorized modulo arithmetic, batches of whole trials to avoid large allocations.
 for i in range(0,S,1000):
  n=min(1000,S-i)*N;t=(np.arange(1,n+1,dtype=np.uint32)*np.uint32(0x6D2B79F5)+np.uint32(state)).astype(np.uint32);state=int(t[-1])
  t=(t^(t>>15))*(t|np.uint32(1));t=t^(t+(t^(t>>7))*(t|np.uint32(61)));t=t^(t>>14)
  K=(t<np.uint32(2**31)).reshape(-1,N).sum(1);counts+=np.bincount(K,minlength=N+1)
 return counts
def check(r):
 N,S,seed=[r[k]for k in ['N','S','seed']];cnt=replay(N,S,seed)
 x=np.arange(N+1)*2-N;emp=cnt/S;prob=np.array([math.comb(N,i)/2**N for i in range(N+1)])
 lo=(x-1)/math.sqrt(N);hi=(x+1)/math.sqrt(N)
 # use symmetry and survival to avoid subtracting near 1. 
 G=np.where(lo>=0,ndtr(-lo)-ndtr(-hi),ndtr(hi)-ndtr(lo));tail=2*ndtr(-(N+1)/math.sqrt(N))
 assert len(r['rows'])==N+1
 for i,z in enumerate(r['rows']):
  assert z['x']==x[i] and z['count']==cnt[i] and z['emp']==emp[i]
  assert math.isclose(z['p'],prob[i],rel_tol=1e-13,abs_tol=1e-300)
  assert abs(z['g']-G[i])<5e-11
 mean=x@emp;second=(x*x)@emp
 for k,v,tol in [('sumP',prob.sum(),1e-13),('sumG',G.sum(),1e-10),('tail',tail,1e-11),('mean',mean,1e-12),('second',second,1e-11),('variance',second-mean**2,1e-11),('tvSim',np.abs(emp-prob).sum()/2,1e-13),('tvG',(np.abs(G-prob).sum()+tail)/2,1e-10)]:
  assert abs(r[k]-v)<tol,(N,k,r[k],v)
for r in rows:check(r)
assert len(rows)==45
for a,r in zip(csv.DictReader((p/'evidence/summary.csv').open()),rows):
 for k,v in a.items():assert float(v)==r[k]
cases=[(N,S,seed)for N in [1,2,255,256]for S in [100,20000]for seed in [0,4294967295]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.run(...x))))",json.dumps(cases)],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'edges, total actual PRNG steps',sum(r['N']*r['S']for r in rows+data),'binomial exact, normal CDF/tail, moments/TV, CSV PASS')

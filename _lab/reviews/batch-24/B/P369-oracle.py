from pathlib import Path
import json,gzip,numpy as np,math
from scipy.special import ndtr
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==45
steps=0;maxdelta=0
for d in R:
 N,S,s=d['N'],d['S'],d['seed'];a=(np.arange(1,N*S+1,dtype=np.uint32)*np.uint32(0x6D2B79F5)+np.uint32(s))
 t=(a^(a>>15))*(a|1);t ^= t+(t^(t>>7))*(t|61);u=t^(t>>14)
 counts=np.bincount((u.reshape(S,N)<2**31).sum(1),minlength=N+1)
 assert counts.tolist()==[r['count'] for r in d['rows']]
 x=np.arange(N+1)*2-N;p=np.array([math.comb(N,k)/2**N for k in range(N+1)])
 g=np.array([ndtr((1-abs(v))/math.sqrt(N))-ndtr((-1-abs(v))/math.sqrt(N)) for v in x])
 tail=2*ndtr(-(N+1)/math.sqrt(N));emp=counts/S
 for k,v in [('p',p),('g',g),('emp',emp),('x',x)]:
  actual=np.array([r[k] for r in d['rows']]);delta=np.max(abs(v-actual));maxdelta=max(delta,maxdelta);assert delta<2e-12
 mean=x@emp;second=(x*x)@emp
 for k,v in [('sumP',p.sum()),('sumG',g.sum()),('tail',tail),('mean',mean),('second',second),('variance',second-mean**2),('tvSim',abs(emp-p).sum()/2),('tvG',(abs(g-p).sum()+tail)/2)]:
  assert abs(d[k]-v)<2e-10,(k,d[k],v)
 steps+=N*S
print('PASS 45 seeded independent uint32 vectorized',steps,'actual steps; exact binomial + Gaussian CDF and tails, max mass delta',maxdelta)

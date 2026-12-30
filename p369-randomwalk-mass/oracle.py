import json,math
from pathlib import Path
r=Path(__file__).resolve().parent
raw=json.loads((r/'evidence/experiment.json').read_text())
def next32(a):
 a=(a+0x6D2B79F5)&0xffffffff;t=a;t=((t^(t>>15))*(t|1))&0xffffffff;t^=(t+((t^(t>>7))*(t|61)))&0xffffffff
 return a,(t^(t>>14))&0xffffffff
errP=errG=0
for z in raw:
 N=z['N'];sd=math.sqrt(N);S=z['S'];a=z['seed'];count=[0]*(N+1)
 for i in range(S):
  k=0
  for j in range(N):
   a,u=next32(a);k+=u<2**31
  count[k]+=1
 assert count==[v['count'] for v in z['rows']]
 for k,v in enumerate(z['rows']):
  x=2*k-N;p=math.comb(N,k)/2**N
  lo=(x-1)/sd;hi=(x+1)/sd
  if lo>0:g=.5*(math.erfc(lo/math.sqrt(2))-math.erfc(hi/math.sqrt(2)))
  elif hi<0:g=.5*(math.erfc(-hi/math.sqrt(2))-math.erfc(-lo/math.sqrt(2)))
  else:g=.5*(math.erf(hi/math.sqrt(2))-math.erf(lo/math.sqrt(2)))
  errP=max(errP,abs(p-v['p']));errG=max(errG,abs(g-v['g']))
 assert abs(z['tail']-math.erfc((N+1)/sd/math.sqrt(2)))<1e-13
print('Python independently replayed all PRNG steps, all 45 histograms exactly match; max binomial mass error',errP,'Gaussian mass error',errG)
assert max(errP,errG)<1e-13

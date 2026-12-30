import sys,json,subprocess,math
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]).resolve()
def generate(seed,n,kind):
 s=seed
 def draw():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s/2**32
 base=seed*65537
 if kind=='unique':return [(i+base)%2**32 for i in range(n)]
 if kind=='repeat':return [(int(draw()*32)+base)%2**32 for i in range(n)]
 return [(int(draw()**3*max(1,n/3))+base)%2**32 for i in range(n)]
def oracle(inp,precision,seed):
 m=2**precision;reg=np.zeros(m,dtype=int);h=np.array(inp,dtype=np.uint32)^np.uint32(seed)
 h=(h^(h>>16))*np.uint32(0x85ebca6b);h=(h^(h>>13))*np.uint32(0xc2b2ae35);h=h^(h>>16)
 q=32-precision;r=[q+1-(int(x)&(2**q-1)).bit_length() for x in h];idx=h>>q
 np.maximum.at(reg,idx,r)
 zero=int(np.sum(reg==0));alpha={16:.673,32:.697,64:.709}.get(m,.7213/(1+1.079/m))
 raw=alpha*m*m/math.fsum(2**(-int(x)) for x in reg);corrected=raw<=2.5*m and zero>0
 est=m*math.log(m/zero) if corrected else raw;exact=len(set(inp))
 return dict(registers=reg.tolist(),raw=raw,estimate=est,zeros=zero,corrected=corrected,exact=exact,relative=(est-exact)/exact if exact else None)
def verify(inp,p,s,actual):
 ref=oracle(inp,p,s)
 for k,v in ref.items():
  if isinstance(v,float):assert abs(actual[k]-v)<1e-12*max(1,abs(v)),(k,actual[k],v)
  else:assert actual[k]==v,(k,actual[k],v)
 return ref
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==120
errors={4:[],6:[],8:[]}
for row in archive:
 inp=generate(row['seed'],row['n'],row['type']);assert inp==row['input']
 for rr in row['runs']:
  e=verify(inp,rr['p'],row['seed'],rr);errors[rr['p']].append(e['relative'])
cases=[[[],4,0],[[0],4,0],[[0]*50000,12,0],[[4294967295,0,1],4,4294967295]]
for n in [0,1,50000]:
 for k in ['unique','repeat','skew']:
  for pr in [4,12]:cases.append([generate(4294967295,n,k),pr,4294967295])
js="const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>m.estimate(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (inp,pr,s),rr in zip(cases,out):verify(inp,pr,s,rr)
print('360 archived +',len(cases),'additional register/estimate exact within 1e-12 relative; all streams independent LCG, uint32 vector avalanche/bit_length')
for pr,es in errors.items():print(pr,'MAE',np.mean(abs(np.array(es))),'RMSE',np.sqrt(np.mean(np.square(es))),'max',max(map(abs,es)))

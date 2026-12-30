import gzip,json,math,hashlib
raw=gzip.open('evidence/raw.json.gz','rb').read()
assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
a=json.loads(raw)
from reference import logistic
for q in a:
 r,x0,d=(q[k] for k in ['r','x0','d'])
 x,y=logistic(r,x0,768),logistic(r,x0+d,768)
 assert x==q['x'] and y==q['y']
 dx=[abs(v-w) for v,w in zip(x,y)]
 der=[abs(r-2*r*v) for v in x[256:768]]
 # derivative factored expression avoids floating cancellation when r*2*x large, use same algebra with exact zero at x=.5
 der=[abs(r*(1-2*v)) for v in x[256:768]]
 zeros=der.count(0)
 L=None if zeros else math.fsum(math.log(v) for v in der)/512
 assert zeros==q['zeros'] and ((L is None and q['lyap'] is None) or abs(L-q['lyap'])<1e-12)
 assert next((i for i,v in enumerate(dx) if v>=.01),None)==q['first']
 cand=next((k for k in range(1,33) if max(abs(u-v) for u,v in zip(x[-128:],x[-128-k:-k]))<=1e-8),None)
 assert cand==q['period'] and abs(math.fsum(dx[-128:])/128-q['tailDiff'])<=1e-14
print('PASS',len(a),'archived exact binary64 double orbits, first split, finite Lyapunov, tail candidates')

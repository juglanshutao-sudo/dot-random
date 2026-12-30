import sys,json,math,cmath,subprocess
from pathlib import Path
p=Path(sys.argv[1]);cases=[(x,y,n)for x,y in [(0,0),(-100,0),(100,100),(100,-100),(0,-100),(1e-9,0),(0,1e-9),(-1e-9,-1e-9),(1,0),(3,5)]for n in [1,2,3,7,32]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))",json.dumps(cases)],cwd=p))
maxerr=0
for (x,y,n),r in zip(cases,data):
 z=complex(x,y);roots=[complex(q['x'],q['y'])for q in r['roots']]
 if not z:
  assert roots==[0] and r['arg'] is None and r['multiplicity']==n and r['roots'][0]['rel'] is None;continue
 assert len(roots)==n and r['multiplicity']==1
 base=cmath.exp(cmath.log(z)/n)
 expected=[base*cmath.exp(2j*math.pi*k/n)for k in range(n)]
 for k,(a,b) in enumerate(zip(roots,expected)):
  assert abs(a-b)<1e-12*max(1,abs(b))
  e=abs(a**n-z)/abs(z);maxerr=max(maxerr,e)
  assert e<3e-13 and abs(r['roots'][k]['rel']-e)<5e-14
 if n>1:assert abs(sum(roots))<1e-12*max(1,abs(base)*n)
 product=math.prod(roots);assert abs(product-(-1)**(n+1)*z)<1e-11*max(abs(z),1e-20)
print(len(cases),'complex cases, direct cmath exp/log/power/Vieta, max rel residual',maxerr,'PASS')

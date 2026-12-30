import sys,json,csv,itertools,subprocess,math
from fractions import Fraction as F
from pathlib import Path
p=Path(sys.argv[1])
def ref(v):
 a,b,c,d=map(F,v);E=a-b+c-d;xs=(a-d)/E;ys=(a-b)/E
 # Bilinear polynomial F(x,y)=a+(b-a)x+(d-a)y+Exy.
 # Shift origin to saddle (xs,ys); zero contour satisfies product=(negative saddle)/E.
 def value(x,y):return a+(b-a)*x+(d-a)*y+E*x*y
 s=value(xs,ys);pts=[(-a/(b-a),F(0)),(F(1),-b/(c-b)),(-d/(c-d),F(1)),(F(0),-a/(d-a))]
 assert all(value(x,y)==0 for x,y in pts)
 if not s:truth='cross'
 else:
  side=[x>xs for x,y in pts];truth='A' if side[0]==side[1] else 'B'
  assert (side[2]==side[3] and truth=='A') or (side[0]==side[3] and side[1]==side[2] and truth=='B')
 signs=[(1 if z>0 else -1 if z<0 else 0) for x,y in pts for z in [(d-a)+E*x]]
 return pts,[xs,ys],s,truth,signs
def verify(r):
 v=r['v'];pts,s,sv,t,signs=ref(v)
 assert r['Q']==v[0]*v[2]-v[1]*v[3] and r['truth']==t==r['decider'] and r['fixed']=='A'
 assert all(abs(float(x)-y)<1e-14 for a,b in zip(pts,r['cross']) for x,y in zip(a,b))
 assert all(abs(float(x)-y)<1e-14 for x,y in zip(s,r['saddle'])) and abs(float(sv)-r['saddleValue'])<1e-12 and signs==r['oracleSigns']
archive=json.loads((p/'evidence/raw.json').read_text());assert len(archive)==156
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==156
for seed in [17,83,109]:
 s=seed
 def draw():
  global s;s=(1664525*s+1013904223)%2**32;return 1+(s>>16)%50
 for i in range(50):
  sg=1 if i%2 else -1;v=[sg*draw(),-sg*draw(),sg*draw(),-sg*draw()];r=next(x for x in archive if x['seed']==seed and x['i']==i);assert r['v']==v
for r in archive:verify(r)
for r,c in zip(archive,rows):
 assert [int(c[k]) for k in ['a','b','c','d']]==r['v'];assert c['truth']==r['truth'] and c['fixed']==r['fixed'] and c['decider']==r['decider'] and int(c['Q'])==r['Q']
cases=[[sg*a,-sg*b,sg*c,-sg*d] for a,b,c,d in itertools.product([1,2,999,1000],repeat=4) for sg in [-1,1]]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.evaluate)))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for r in out:verify(r)
print('156 archive +',len(cases),'extreme sign/degenerate crossings; exact Fraction saddle-centered hyperbola topology, all zero edge points, gradients and CSV')

from common import *
import itertools,numpy as np
from scipy.ndimage import label,find_objects
def valid(l,a):
 m=np.array(a,dtype=int).reshape(5,5)
 if not np.all((m==0)|(m==1)) or list(m.sum(axis=0))!=l['cols'] or list(m.sum(axis=1))!=l['rows']:return False
 orth,n=label(m);diag,k=label(m,np.ones((3,3),int))
 if n!=k:return False
 for i,(ys,xs) in enumerate(find_objects(orth),1):
  if ys.stop-ys.start<2 or xs.stop-xs.start<2 or not np.all(orth[ys,xs]==i):return False
 return True
def solve(l):
 opts=[[p for p in itertools.product((0,1),repeat=5) if sum(p)==n] for n in l['rows']]
 sol=[];count=0
 for rows in itertools.product(*opts):
  count+=1
  if [sum(q) for q in zip(*rows)]!=l['cols']:continue
  a=[v for row in rows for v in row]
  if valid(l,a):sol.append(a)
 return sol,count
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='93f3b805a8f566967b73c6dd14de51ee50f8a4c0981931d6a775b94cd57284e1'
 levs=json.loads((p/'levels.json').read_text());assert len(levs)==4
 count=0;cases=[];rng=random.Random(565)
 for l in levs:
  out,n=solve(l);assert out==[l['solution']];count+=n
  # explicit valid marginal counts for near-solution and random matrices, to probe topology not only counts
  for i in range(25):
   b=l['solution'].copy();b[i]^=1
   cases.append([l,b])
  for j in range(300):
   b=l['solution'].copy()
   for i in rng.sample(range(25),rng.randrange(1,15)):b[i]^=1
   m=np.array(b).reshape(5,5);cases.append([dict(rows=m.sum(axis=1).tolist(),cols=m.sum(axis=0).tolist()),b])
 got=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,a])=>C.valid(l,a))))')
 assert got==[valid(l,a) for l,a in cases]
 print('PASS all four unique',count,'row-margin candidate boards, scipy separate 4/8-connected labels,',len(cases),'topology validations')

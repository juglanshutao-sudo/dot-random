from common import *
import numpy as np,math
def ref(a,R,t):
 radii=[R,R,R,R*t]
 def d(i,j):
  ri,rj=radii[i],radii[j];return math.hypot(ri-rj,2*math.sqrt(ri*rj)*math.sin(math.radians((a[i]-a[j])/2)))
 sides=[d(i,(i+1)%4) for i in range(4)];diags=[d(0,2),d(1,3)]
 terms=[sides[0]*sides[2],sides[1]*sides[3]]
 lhs=math.prod(diags);rhs=sum(terms)
 return sides,diags,terms,lhs,rhs,rhs-lhs
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='328db7ce55cf6b9b1b7648efcfb7af7fd15f952e42b946a4abbb331878fa501a'
 rng=random.Random(552);cases=[]
 for _ in range(150):
  a=[0]+sorted(rng.sample(range(1,360),3));r=rng.uniform(.5,6)
  for t in [1,.6,1.4,rng.uniform(.6,1.4)]:cases.append([a,r,t])
 cases += [[[0,.00001,.00002,359.99999],6,1],[[0,89,90,91],.5,.6],[[0,90,180,270],2,1]]
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.compute(...x))))')
 err=0
 for (a,R,t),d in zip(cases,got):
  refv=ref(a,R,t)
  for key,val in zip(['sides','diags','terms','lhs','rhs','gap'],refv):
   err=max(err,np.max(abs(np.array(d[key])-val)));assert np.allclose(d[key],val,rtol=1e-9,atol=1e-11)
  assert d['gap']>=-1e-10 and (t!=1 or abs(d['gap'])<1e-10)
 print('PASS',len(cases),'stable half-angle chord-distance computations, cyclic equality and arbitrary radial perturbation inequality, max absolute diff',err)

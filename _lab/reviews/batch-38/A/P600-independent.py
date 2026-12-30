from common import *
import numpy as np,math
from scipy.special import comb
from fractions import Fraction as F
def elevate(p,k):
 # Multiply Bernstein basis by (t+(1−t))^k; direct degree-n+k coefficients, no repeated elevation.
 n=len(p)-1;Q=[]
 for j in range(n+k+1):
  den=math.comb(n+k,j);Q.append([sum(F(math.comb(n,i)*math.comb(k,j-i),den)*F(str(p[i][d])) for i in range(max(0,j-k),min(n,j)+1)) for d in (0,1)])
 return np.array(Q,float)
def bez(p,t):
 n=len(p)-1;u=np.asarray(t)[...,None];i=np.arange(n+1);return (comb(n,i)*u**i*(1-u)**(n-i))@np.array(p)
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='f3aea805948b563df354115d932bf33a5c5b0615bd9f96f0693e1990733e0527';rng=random.Random(600);cases=[]
 for n in range(1,13):
  for _ in range(18):
   k=rng.randrange(13-n);q=[[rng.randrange(101)/10,rng.randrange(101)/10] for _ in range(n+1)];cases.append([q,k])
 cases += [[[[10,10]]*(n+1),12-n] for n in range(1,13)]
 x=np.linspace(0,1,41).tolist()
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([p,k])=>{let q=M.elevate(p,k);return {q,pv:'+json.dumps(x)+'.map(t=>M.eval(p,t)),qv:'+json.dumps(x)+'.map(t=>M.eval(q,t))}})))')
 err=0
 for (q,k),r in zip(cases,got):
  e=elevate(q,k);true=bez(q,x);error=max(np.max(abs(e-r['q'])),np.max(abs(true-r['pv'])),np.max(abs(true-r['qv'])));err=max(err,error);assert error<1e-11
 print('PASS',len(cases),'direct exact Fraction elevated control point sets,',len(cases)*len(x)*2,'independent Bernstein evaluations, max abs',err)

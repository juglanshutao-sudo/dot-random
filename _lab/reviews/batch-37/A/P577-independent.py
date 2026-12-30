from common import *
import numpy as np,math
from scipy.linalg import eigh_tridiagonal
def ref(N,m,r,steps):
 # Orthogonal spectral decomposition of actual second-difference matrix.
 vals,Q=eigh_tridiagonal(np.full(N,-2.),np.ones(N-1));u=np.sin(np.arange(1,N+1)*m*np.pi/(N+1));coef=Q.T@u
 j=np.arange(steps+1);z=-r*vals
 zmode=4*r*math.sin(m*math.pi/(2*(N+1)))**2
 amp=[1/(1+z),(1-z/2)/(1+z/2),np.exp(-z)]
 d=[(Q@((a[:,None]**j)*coef[:,None])).T for a in amp]
 proj=[a@u/(u@u) for a in d]
 gB=1/(1+zmode);gC=(1-zmode/2)/(1+zmode/2)
 return zmode,gB,gC,d,proj
def check(a):
 z,b,c,d,proj=ref(*(a[k] for k in ['N','m','r','steps']));assert np.allclose([z,b,c],[a['z'],a['gB'],a['gC']],atol=1e-12,rtol=1e-12)
 err=0
 for k,key in enumerate(['be','cn','exact']):
  got=np.array([row[key] for row in a['data']]);err=max(err,np.max(abs(d[k]-got)));assert np.max(abs(d[k]-got))<1e-11
  assert np.allclose(proj[k],[row[['b','c','e'][k]] for row in a['data']],atol=1e-11,rtol=1e-11)
  if k<2:assert abs(np.max(abs(d[k][-1]-d[2][-1]))-a[['errB','errC'][k]])<1e-11
 return err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='cf532b0c790ff72254ba7075698c596a66ddaf58bcd9ff4aa3fc953f0b2995cd'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==20 and raw==candidate(p,'console.log(JSON.stringify(require("./model").experiment()))')
 rng=random.Random(577);cases=[]
 for N in (15,31,63):
  cases += [[N,1,.05,1],[N,N,20,24],[N,N-1,20,23]]
  for _ in range(9):cases.append([N,rng.randint(1,N),rng.uniform(.05,20),rng.randrange(1,25)])
 out=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.calc(...x))))')
 errors=[check(a) for a in raw+out];print('PASS 20 archive +36 more',sum(a['N']*(a['steps']+1)*3 for a in raw+out),'spectral node-time values, max error',max(errors))

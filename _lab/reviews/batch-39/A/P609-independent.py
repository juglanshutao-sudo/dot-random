from common import *
import numpy as np,math
from scipy.special import roots_legendre
from functools import lru_cache
@lru_cache(None)
def gauss(n):
 x,w=roots_legendre(n);return np.pi*(x+1),np.pi*w
def integrals(r,z,t):
 # direct cross product dl × displacement at unit source, denominator.
 x,y=np.cos(t),np.sin(t);dl=np.column_stack((-y,x,np.zeros_like(t)));dr=np.column_stack((r-x,-y,np.full_like(t,z)))
 return np.cross(dl,dr)/np.linalg.norm(dr,axis=1)[:,None]**3
def continuous(r,z):
 t,w=gauss(512);return w@integrals(r,z,t)
def midpoint(r,z,N):
 t=(np.arange(N)+.5)*(2*np.pi/N);return 2*np.pi/N*np.sum(integrals(r,z,t),axis=0)
def check(r):
 rho,z,N=(r[k] for k in ['rho','z','N']);ref=midpoint(rho,z,N);v=[r['br'],r['by'],r['bz']]
 e=np.linalg.norm(v-ref);assert e<2e-11
 e2=np.linalg.norm(np.array(v)-continuous(rho,z));assert abs(r['by'])<1e-11
 if N>=256:assert e2<1e-9
 return e,e2
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='bf897caa1255c3ff47cb9868c0d2a08403ba93c69e121868dabb380452aacdb2'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==96 and raw==candidate(p,'console.log(JSON.stringify(require("./model").experiment()))')
 rng=random.Random(609);cases=[]
 for rho,z in [(0,0),(0,-3),(3,0),(.85,0),(1.15,0),(1,-.15),(1,.15)]+[(rng.uniform(0,3),rng.uniform(-3,3)) for _ in range(24)]:
  if math.hypot(rho-1,z)>=.15-1e-14:
   for n in [16,64,256,16384]:cases.append([rho,z,n])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(a=>M.calc(...a))))')
 errs=[];fine=[]
 for a in raw+got:
  e,e2=check(a);errs.append(e)
  if a['N']>=256:fine.append(e2)
  if 'refBr' in a:
   v=continuous(a['rho'],a['z']);assert np.linalg.norm(v-[a['refBr'],0,a['refBz']])<1e-10
 print('PASS 96 archive +',len(got),'new midpoint cross products and independent 512-point Gauss integral, max midpoint diff',max(errs),'N>=256 max continuous difference',max(fine))

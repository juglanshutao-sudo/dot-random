from common import *
import numpy as np,math,gzip
from scipy.interpolate import CubicHermiteSpline
def ev(pts,a,u):
 # Independent weighted adjacent secants and SciPy piecewise cubic construction.
 p=np.array(pts,float);d=np.linalg.norm(np.diff(p,axis=0),axis=1)**a
 sec=np.diff(p,axis=0)/d[:,None]
 tang=[(d[1]*sec[0]+d[0]*sec[1])/(d[0]+d[1]),(d[2]*sec[1]+d[1]*sec[2])/(d[1]+d[2])]
 return CubicHermiteSpline([0,d[1]],p[1:3],tang)(np.asarray(u)*d[1])

def metric(p,a,n):
 maxd=maxo=maxs=0;rows=[]
 for i in range(len(p)-3):
  q=np.array(p[i:i+4]);u=np.linspace(0,1,513);v=q[2]-q[1];l2=v@v
  dense=ev(q,a,u);coarse=ev(q,a,np.linspace(0,1,n+1));t=(dense-q[1])@v/l2
  maxd=max(maxd,np.max(np.linalg.norm(dense-q[1]-np.clip(t,0,1)[:,None]*v,axis=1)))
  maxo=max(maxo,np.max(np.maximum(np.maximum(0,-t),t-1)*math.sqrt(l2)))
  approx=np.column_stack([np.interp(u,np.linspace(0,1,n+1),coarse[:,k]) for k in range(2)]);maxs=max(maxs,np.max(np.linalg.norm(dense-approx,axis=1)));rows.append((dense,coarse))
 return [maxd,maxo,maxs],rows
def check(p,r):
 vals,rows=metric(p,r['a'],r['n']);ans=[r[k] for k in ['maxDev','maxOver','maxSample']];err=max(abs(np.array(vals)-ans));assert err<1e-10
 for (dense,coarse),d in zip(rows,r['rows']):
  err=max(err,np.max(abs(dense-d['dense'])),np.max(abs(coarse-d['coarse'])));assert err<1e-10
 return err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='ad19b01cae4d09654d3339bd2894bcc8d48316c55f52a708b5276dd53927542d'
 blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();raw=json.loads(blob);assert len(raw)==48
 rng=random.Random(599);cases=[]
 for k in range(50):
  pts=[[rng.uniform(-4,4),rng.uniform(-4,4)] for _ in range(rng.randrange(4,8))]
  for a in [0,.5]:cases.append([pts,a,rng.choice([3,7,15,32])])
 ans=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([p,a,n])=>({p,...M.metric(p,a,n)}))))')
 errs=[check(r['p'],r) for r in raw+ans];print('PASS',len(raw),len(ans),'archived +extra random SciPy Hermite metrics, max abs',max(errs),'samples',sum(len(row['dense'])+len(row['coarse']) for r in raw+ans for row in r['rows']))

import sys,hashlib,json,subprocess,math,random,runpy
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());L=runpy.run_path(str(Path(__file__).with_name('math-oracles.py')))
rng=random.Random(744);cases=[[[0,0],[4,0],[0,3]],[[0,0],[4,0],[2,2*math.sqrt(3)]],[[0,0],[4,0],[-1,2]]]
for i in range(153):
 P=[[rng.uniform(-100,100),rng.uniform(-100,100)] for j in range(3)]
 if abs(np.linalg.det(np.array([np.array(P[1])-P[0],np.array(P[2])-P[0]])))<5:continue
 cases.extend([P,P[::-1]])
cases.extend([[[0,0],[1,0],[2,0]],[[0,0],[0,0],[1,2]],[[101,0],[0,0],[0,1]]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'core.js').resolve()),json.dumps(cases)]));mx=0
for i,(P,d) in enumerate(zip(cases,out)):
 if i>=len(cases)-3:assert not d['valid'];continue
 assert d['valid'];P=np.array(P,dtype=float);c,Q,axes,E,area=L['steiner'](P)
 M=np.array(d['M']);diff=float(np.max(np.abs(M@M.T-Q)));mx=max(mx,diff)
 assert np.allclose(M@M.T,Q,rtol=1e-10,atol=1e-10) and np.allclose(d['center'],c)
 assert np.allclose([d['major'],d['minor']],axes,rtol=1e-7,atol=1e-7) and np.isclose(d['area'],area,rtol=1e-7)
 tri=abs(np.linalg.det(np.array([P[1]-P[0],P[2]-P[0]])))/2;assert np.isclose(d['area']/tri,math.pi/(3*math.sqrt(3)))
 for j,m in enumerate(d['midpoints']):
  a,b=P[j],P[(j+1)%3];mid=(a+b)/2;v=mid-c;normal=np.array([b[1]-a[1],-(b[0]-a[0])]);normal/=np.linalg.norm(normal)
  assert np.allclose(mid,m['point']);assert abs(v@np.linalg.solve(Q,v)-1)<1e-7
  assert abs(abs(normal@(mid-c))-math.sqrt(normal@Q@normal))<1e-8
  assert abs(m['residual'])<1e-7 and abs(m['parallelError'])<1e-7
 foci=np.array(d['foci']);assert np.allclose(foci.mean(axis=0),c) and np.isclose(np.linalg.norm(foci[0]-c)**2,axes[0]**2-axes[1]**2,rtol=1e-7,atol=1e-7)
print(len(cases),'triangle cases including reverse orientation; vertex covariance eigenvalues/tangent support and invariants checked. Max shape matrix abs diff',mx)

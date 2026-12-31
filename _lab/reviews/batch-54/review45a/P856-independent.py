from pathlib import Path
import sys,hashlib,json,subprocess,random,runpy
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
calc=runpy.run_path(str(Path(__file__).with_name('feuerbach-oracle.py')))['calc'];rng=np.random.default_rng(193)
cases=[]
while len(cases)<220:
 P=rng.uniform(-6,6,(3,2))
 if abs(np.linalg.det(np.stack([P[1]-P[0],P[2]-P[0]])))<.4:continue
 cases.append(P.tolist())
cases += [[[0,0],[4,0],[2,np.sqrt(12)]],[[0,0],[0,3],[4,0]],[[0,0],[4,0],[1,0]],[[0,0],[0,0],[4,0]]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(q=>m.calc(...q))))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]))
for i,(q,d) in enumerate(zip(cases,D)):
 if i>=len(D)-2:assert not d['valid'];continue
 assert d['valid'];O,R,N,I,r=calc(*q);np.testing.assert_allclose(d['N'],N,atol=1e-8);np.testing.assert_allclose(d['O'],O,atol=1e-8);assert abs(d['R']-R/2)<1e-8
 for j,(c,t,x,y) in enumerate(zip(d['circles'],d['contacts'],I,r)):
  np.testing.assert_allclose(c['p'],x,atol=1e-8);assert abs(c['r']-y)<1e-8
  D0=np.linalg.norm(N-x);assert abs(D0-(R/2-y if j==0 else R/2+y))<1e-8
  assert abs(t['resid'])<1e-8
  if D0<1e-9:
   assert t['point'] is None and d['coincident'] and j==0
  else:
   F=np.asarray(t['point']);assert abs(np.linalg.norm(F-N)-R/2)<1e-8 and abs(np.linalg.norm(F-x)-y)<1e-8
print(len(cases),'fresh fixtures, independent linear solve from three midpoints, circumcenter and weighted angle centers, four tangent contacts validated; equilateral nonunique and degenerate')

import sys,json,hashlib,subprocess,random,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
rng=random.Random(712)
cases=[[[0,0],[4,0],[0,3]],[[0,0],[1,0],[0.5,3**.5/2]],[[0,0],[5,0],[-2,2]],[[0,0],[5,0],[2,0]],[[0,0],[1,0],[1,1e-14]],[[101,0],[0,0],[1,2]],[[0,0],[0,0],[1,1]]]
for _ in range(100):
 P=[[rng.uniform(-100,100),rng.uniform(-100,100)] for i in range(3)];cases.extend([P,P[::-1]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'core.js').resolve()),json.dumps(cases)]))
mx=0
for P,d in zip(cases,out):
 if not d['valid']:
  assert P in cases[3:7],P
  continue
 P=np.array(P);norms=[];constants=[]
 for i in range(3):
  A=P[(i+1)%3];B=P[(i+2)%3];v=B-A; n=np.array([-v[1],v[0]])/np.linalg.norm(v)
  if n@(P[i]-A)<0:n=-n
  norms.append(n);constants.append(n@A)
 for k,c in enumerate(d['circles'],start=-1):
  signs=np.ones(3); 
  if k>=0:signs[k]=-1
  z=np.linalg.solve(np.column_stack((norms,-signs)),constants)
  diff=np.max(np.abs(z-np.array(c['center']+[c['radius']])))
  mx=max(mx,diff);assert np.allclose(z,np.array(c['center']+[c['radius']]),atol=1e-7,rtol=1e-8)
  assert np.allclose(np.abs(np.asarray(norms)@z[:2]-constants),c['radius'])
 area=abs(np.linalg.det(np.array([P[1]-P[0],P[2]-P[0]])))/2
 for a in [d['area'],d['heron'],d['productArea']]:assert np.isclose(a,area,rtol=1e-8)
 assert np.isclose(d['reciprocal'],1/d['circles'][0]['radius'])
print(len(cases),'triangles including clockwise, anticlockwise, known, degenerate/out-of-domain; signed-normal linear solve independently compares all four circles. max abs difference',mx)

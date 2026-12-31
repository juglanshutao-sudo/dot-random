import sys,hashlib,json,subprocess,math,random,cmath
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
rng=random.Random(808);cases=[[[0,0],[4,0],[0,3]],[[0,0],[2,0],[1,math.sqrt(3)]],[[0,0],[4,0],[-1,2]]]
for i in range(136):
 P=[[rng.uniform(-100,100),rng.uniform(-100,100)] for j in range(3)]
 if abs(np.linalg.det(np.array([np.array(P[1])-P[0],np.array(P[2])-P[0]])))<1:continue
 cases.extend([P,P[::-1]])
cases.extend([[[0,0],[1,0],[2,0]],[[0,0],[0,0],[1,2]],[[101,0],[0,0],[0,1]]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'core.js').resolve()),json.dumps(cases)]));mx=0
for i,(P,d) in enumerate(zip(cases,out)):
 if i>=len(cases)-3:assert not d['valid'];continue
 assert d['valid'];z=np.array([complex(*a) for a in P]);Z=np.roll(z,-1);signed=.5*sum((np.conj(z)*Z).imag);assert abs(d['area']-abs(signed))<1e-8
 for key,sign in [('outer',-1),('inner',1)]:
  apex=z+(Z-z)*cmath.exp(1j*math.pi/3*(sign*math.copysign(1,signed)))
  C=(z+Z+apex)/3;d2=d[key];actual=np.array([complex(*x) for x in d2['centers']]);mx=max(mx,float(np.max(abs(actual-C))))
  assert np.max(abs(np.array([complex(*x) for x in d2['apex']])-apex))<1e-10 and np.max(abs(actual-C))<1e-10
  lengths=abs(C-np.roll(C,-1));assert np.max(abs(lengths-d2['sides']))<1e-10 and max(lengths)-min(lengths)<1e-9
  area=abs(.5*sum((np.conj(C)*np.roll(C,-1)).imag));assert abs(area-d2['area'])<1e-8
  assert abs(C.mean()-z.mean())<1e-10
 assert abs(d['outer']['area']-d['inner']['area']-d['area'])<1e-8
assert out[1]['inner']['collapsed']
print(len(cases),'independent complex multiplication by sixth root of unity, equal sides/shared centroid/area identity; max centroid difference',mx)

from pathlib import Path
import sys,hashlib,json,subprocess,random,cmath,math
import numpy as np
from scipy.spatial import ConvexHull
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
rng=np.random.default_rng(636);cases=[]
while len(cases)<320:
 a=rng.uniform(-10,10,(4,2));h=ConvexHull(a)
 if len(h.vertices)!=4:continue
 a=a[h.vertices]
 a=np.roll(a,int(rng.integers(0,4)),axis=0)
 if len(cases)%4==2:a=a[::-1]
 cases.extend([[a.tolist(),False],[a.tolist(),True]])
cases += [[[[0,0],[4,0],[4,4],[0,4]],flag] for flag in [False,True]]+[[[[0,0],[4,4],[4,0],[0,4]],False],[[[0,0],[4,0],[2,.1],[0,4]],False],[[[0,0],[0,0],[4,0],[0,4]],True]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(q=>m.calc(...q))))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]))
def toC(u):return complex(*u)
for i,((a,inner),d) in enumerate(zip(cases,D)):
 if i>=len(cases)-3:assert not d['convex'];continue
 assert d['convex'];z=list(map(toC,a));area=sum((x.conjugate()*y).imag for x,y in zip(z,z[1:]+z[:1]))/2
 # complex rotation from oriented edge, and independent center orientation checked by outward projected distance
 rot=(-1j if area>0 else 1j)*(-1 if inner else 1);centers=[]
 for k,(x,y) in enumerate(zip(z,z[1:]+z[:1])):
  side=y-x;corners=list(map(toC,d['sq'][k]));expect=[x,y,y+rot*side,x+rot*side]
  assert all(abs(v-w)<1e-9 for v,w in zip(corners,expect))
  assert all(abs(abs(corners[(j+1)%4]-corners[j])-abs(side))<1e-9 for j in range(4))
  centers.append(sum(corners)/4)
  assert abs(centers[-1]-toC(d['centers'][k]))<1e-9
 u,v=centers[2]-centers[0],centers[3]-centers[1]
 assert abs(u-toC(d['v']))<1e-9 and abs(v-toC(d['w']))<1e-9
 assert abs(abs(u)-abs(v))<1e-8 and abs((u.conjugate()*v).real)<1e-8
 if abs(u)>1e-8:assert min(abs(v/u-1j),abs(v/u+1j))<1e-7 and not d['degenerate']
 else:assert d['degenerate'] and abs(v)<1e-8
print(len(cases),'fresh fixtures, independent convex-hull/oriented complex corner geometry, both winding directions/inward/outward, exact i/-i ratios, degenerate and rejected cases')

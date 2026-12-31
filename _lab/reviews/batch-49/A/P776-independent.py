import sys,hashlib,json,subprocess,math,random
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
rng=random.Random(776);cases=[[2,1,[0,90,180,45,270,135]],[2,1,[8,53,119,176,236,315]],[2,1,[0,50,115,180,230,300]],[2,1,[0,60,120,180,240,300]],[.2,5,[0,60,120,180,240,300]]]
for _ in range(220):
 a,b=[rng.uniform(.2,5) for j in range(2)]
 ang=rng.sample(range(-360,361),6)
 if len({k%360 for k in ang})<6:continue
 cases.append([a,b,ang])
cases.extend([[2,1,[0,60,120,180,240,360]],[.1,1,[0,30,60,100,150,220]],[2,1,[0,30,60,100,150,3601]]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(v=>m.solve(...v))))",str((p/'core.js').resolve()),json.dumps(cases)]))
mx=0;inf=0
def null(A):return np.linalg.svd(np.asarray(A),full_matrices=True)[2][-1]
def dist(a,b):
 a=np.asarray(a);b=np.asarray(b);return min(np.linalg.norm(a-b),np.linalg.norm(a+b))
for i,([a,b,ang],z) in enumerate(zip(cases,out)):
 if i>=len(cases)-3:assert not z['valid'];continue
 assert z['valid']
 P=np.column_stack([a*np.cos(np.radians(ang)),b*np.sin(np.radians(ang)),np.ones(6)]);assert np.allclose(P,z['pts'])
 S=[null([P[j],P[(j+1)%6]]) for j in range(6)]
 Q=[null([S[j],S[j+3]]) for j in range(3)]
 L=null(Q);assert max(abs(np.asarray(Q)@L))<1e-8
 for c,d in zip(S,z['sides']):assert dist(c,d)<1e-8
 for c,d in zip(Q,z['intersections']):
  dx=dist(c,d['h']);mx=max(mx,dx);assert dx<1e-8
  assert d['infinite']==(abs(c[2])<1e-10)
  if d['infinite']:inf+=1;assert d['xy'] is None
  else:assert np.allclose(c[:2]/c[2],d['xy'],rtol=1e-7,atol=1e-7)
 assert dist(L,z['line'])<1e-7 and z['residual']<1e-8 and z['detResidual']<1e-8
 assert z['atInfinity']==(np.linalg.norm(L[:2])<1e-10)
print(len(cases),'fresh ordered/self-intersecting ellipse hexagons inc parallel and invalid cases via independent SVD nullspace incidence/collinearity; infinite intersections',inf,'max projective disagreement',mx)

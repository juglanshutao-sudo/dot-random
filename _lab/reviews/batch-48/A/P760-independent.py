import sys,hashlib,json,subprocess,math,random
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
rng=random.Random(760);cases=[[[0,0],[4,0],[0,3]],[[0,0],[4,0],[2,2*math.sqrt(3)]],[[0,0],[4,0],[-1,2]]]
for i in range(140):
 P=[[rng.uniform(-100,100),rng.uniform(-100,100)] for j in range(3)]
 if abs(np.linalg.det(np.array([np.array(P[1])-P[0],np.array(P[2])-P[0]])))<10:continue
 cases.extend([P,P[::-1]])
cases.extend([[[0,0],[1,0],[2,0]],[[0,0],[0,0],[1,2]],[[101,0],[0,0],[0,1]],[[0,0],[100,0],[50,1e-9]]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'core.js').resolve()),json.dumps(cases)]));mx=0
for i,(P,z) in enumerate(zip(cases,out)):
 if i>=len(cases)-4:assert not z['valid'];continue
 assert z['valid'];P=np.array(P,dtype=float)
 sides=np.array([np.linalg.norm(P[(j+1)%3]-P[(j+2)%3]) for j in range(3)])
 angles=[]
 for j,a in enumerate(sides):
  b,c=sides[(j+1)%3],sides[(j+2)%3];angles.append(math.acos(max(-1,min(1,(b*b+c*c-a*a)/(2*b*c)))))
 Q=[]
 for j in range(3):
  A,B,C=P[j],P[(j+1)%3],P[(j+2)%3];a,b=angles[j]/3,angles[(j+1)%3]/3
  u=(B-A)/np.linalg.norm(B-A);v=np.array([-u[1],u[0]])
  if v@(C-A)<0:v=-v
  dist=np.linalg.norm(B-A)*math.sin(b)/math.sin(a+b);Q.append(A+dist*(math.cos(a)*u+math.sin(a)*v))
 Q=np.array(Q);lens=np.array([np.linalg.norm(Q[j]-Q[(j+1)%3]) for j in range(3)])
 assert np.allclose(Q,z['points'],atol=1e-7,rtol=1e-8)
 assert np.allclose(angles,z['angles'],atol=1e-8,rtol=1e-8)
 R=np.prod(sides)/(2*abs(np.linalg.det(np.array([P[1]-P[0],P[2]-P[0]]))))
 theory=8*R*math.prod(math.sin(a/3) for a in angles);assert np.allclose(lens,theory,atol=1e-7,rtol=1e-7) and np.isclose(z['theory'],theory)
 assert np.allclose(z['innerAngles'],math.pi/3,rtol=1e-8,atol=1e-8)
 mx=max(mx,float(np.max(abs(Q-z['points']))))
print(len(cases),'triangle cases inc both orientation and rejected boundaries, independently derived ray intersection using law of cosines/sines distances and inward normals; max point disagreement',mx)

import sys,hashlib,json,subprocess,random,math,runpy
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());L=runpy.run_path(str(Path(__file__).with_name('oracle-lib.py')))
rng=random.Random(728);cases=[]
for i in range(100):
 P=[[rng.uniform(-100,100),rng.uniform(-100,100)] for j in range(3)]
 if abs(np.linalg.det(np.array([np.array(P[1])-P[0],np.array(P[2])-P[0]])))<4:continue
 for q,angle in [(0,0),(1,rng.uniform(0,360)),(.7,123.45),(1.63,-129.2),(2,360)]:cases.append([P,angle,q])
cases.extend([[[[0,0],[4,0],[0,3]],90,q] for q in [0,1,2]])
cases.extend([[[[0,0],[4,0],[2,0]],0,1],[[[0,0],[1,0],[0,1]],90,2.1],[[[101,0],[0,0],[0,1]],90,1]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(v=>m.solve(...v))))",str((p/'core.js').resolve()),json.dumps(cases)]))
mx=0
for i,([P,angle,q],z) in enumerate(zip(cases,out)):
 if i>=len(cases)-3:assert not z['valid'];continue
 assert z['valid']
 O=L['circumcenter'](P);R=np.linalg.norm(O-np.array(P[0]));theta=math.radians(angle);Q=O+q*R*np.array([math.cos(theta),math.sin(theta)])
 C=np.array([L['project_to_line'](Q,P[(j+1)%3],P[(j+2)%3]) for j in range(3)])
 assert np.allclose(O,z['O'],rtol=1e-9,atol=1e-8) and np.isclose(R,z['R']) and np.allclose(Q,z['P']) and np.allclose(C,z['feet'])
 area=lambda x:np.linalg.det(np.column_stack([np.array(x),np.ones(3)]))/2
 ratio=area(C)/area(P);mx=max(mx,abs(ratio-z['ratio']));assert abs(ratio-(1-q*q)/4)<1e-7 and abs(ratio-z['ratio'])<1e-7
 a,b,c=z['pair'];assert np.isclose(np.linalg.norm(C[a]-C[b]),max(np.linalg.norm(C[j]-C[k]) for j,k in [(0,1),(0,2),(1,2)]))
 residual=np.linalg.norm(C[c]-L['project_to_line'](C[c],C[a],C[b]))
 assert np.isclose(z['residual'],residual,atol=1e-8,rtol=1e-8)
print(len(cases),'cases: independent perpendicular bisector linear system, unit-normal projections, determinant ratio and longest-line normal residual. max diff ratio',mx)

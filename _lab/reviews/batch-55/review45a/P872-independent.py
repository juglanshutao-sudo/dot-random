from pathlib import Path
import sys,hashlib,json,subprocess,runpy
import numpy as np,itertools
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
ns=runpy.run_path(str(Path(__file__).with_name('miquel-oracle.py')));intersection,circle,other=[ns[k] for k in ['intersection','circle','other']]
rng=np.random.default_rng(872);cases=[]
while len(cases)<250:
 L=np.stack((rng.uniform(-3,3,4),rng.uniform(-4,4,4)),axis=-1)
 if min(abs(a-b) for a,b in itertools.combinations(L[:,0],2))<.1:continue
 P={f'{i}{j}':intersection([L[i,0],-1,-L[i,1]],[L[j,0],-1,-L[j,1]]) for i,j in itertools.combinations(range(4),2)}
 if min(abs(np.linalg.det(np.stack([P[f'{i}{k}']-P[f'{i}{j}'],P[f'{j}{k}']-P[f'{i}{j}']]))) for i,j,k in itertools.combinations(range(4),3))<.03:continue
 cases.append(L.tolist())
cases += [[[0,0],[0,1],[1,0],[-1,2]],[[0,0],[1,0],[2,0],[3,1]]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.calc)))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]))
for s,d in zip(cases[:-2],out[:-2]):
 assert d['valid'];P={f'{i}{j}':intersection([s[i][0],-1,-s[i][1]],[s[j][0],-1,-s[j][1]]) for i,j in itertools.combinations(range(4),2)}
 for k,v in P.items():np.testing.assert_allclose(d['points'][k],v,atol=1e-10)
 C=[]
 for i,j,k in itertools.combinations(range(4),3):
  C.append(circle(P[f'{i}{j}'],P[f'{i}{k}'],P[f'{j}{k}']))
 for e,(O,R) in zip(d['circles'],C):
  np.testing.assert_allclose(e['p'],O,atol=1e-8);assert abs(e['r']-R)<1e-8
 M=other(*C[0],*C[1],P['01']);np.testing.assert_allclose(d['M'],M,atol=1e-7)
 for O,R in C:assert abs(np.linalg.norm(M-O)-R)<1e-7
assert all(not a['valid'] for a in out[-2:])
print('250 fresh four-line fixtures, independent linear intersections/circle centers and chord-direction second point, four-circle residuals; parallel/concurrent rejection')

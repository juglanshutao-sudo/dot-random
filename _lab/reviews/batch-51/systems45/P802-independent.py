from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
d=(Path(__file__).resolve().parents[4]/'p802-simple-beam-influence-lines')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='6dc609831301f480f59015ed6d0b54cd6deb0f32ec4bd5d5110e1bb56bfa8578'
rng=np.random.default_rng(802)
cases=[dict(c=float(c),x=float(x)) for c,x in zip(*[rng.uniform(.1,.9,300),rng.uniform(0,1,300)])]
cases += [dict(c=c,x=x) for c in [.1,.5,.9] for x in [0,c,1]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 P=float(rng.uniform(.1,100));L=float(rng.uniform(.5,30));a=c['x']*L;b=c['c']*L;on=a<b
 # Solve whole-beam force/moment and left-segment force/moment simultaneously.
 RA,RB,V,M=np.linalg.solve([[1,1,0,0],[0,L,0,0],[1,0,-1,0],[b,0,0,-1]],[P,P*a,P if on else 0,P*(b-a) if on else 0])
 np.testing.assert_allclose(r['values'][:3],[RA/P,RB/P,M/(P*L)],rtol=1e-10,atol=1e-10)
 if c['x']==c['c']:assert r['values'][3] is None
 else:np.testing.assert_allclose(r['values'][3],V/P,rtol=1e-10,atol=1e-10)
 assert abs(r['rows'][4][1])<1e-12
print('309 independent dimensional 4x4 beam static equilibrium systems; cutoff shear discontinuity checked')

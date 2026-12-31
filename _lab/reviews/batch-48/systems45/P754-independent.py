from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib,mpmath as mp
d=(Path(__file__).resolve().parents[4]/'p754-eccentric-cylinder-capacitance')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='ad2246e1f06fd21b3c8c68367e44c49303defc8853e12a2e76d885dda0c9aaab'
rng=np.random.default_rng(754)
cases=[dict(ratio=float(a),frac=float(f),er=float(e)) for a,f,e in zip(*[rng.uniform(1.1,10,300),rng.uniform(0,.95,300),rng.uniform(1,10,300)])]
cases += [dict(ratio=a,frac=f,er=1) for a in [1.1,2,10] for f in [0,.000000001,.95]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
mp.mp.dps=55
for c,r in zip(cases,out):
 a=mp.mpf(1);b=mp.mpf(str(c['ratio']));f=mp.mpf(str(c['frac']));e=(b-a)*f;eps=mp.mpf('8.8541878128e-12')*mp.mpf(str(c['er']))
 # Independent conformal annulus: limiting points p,q satisfy pq=b² and (p-e)(q-e)=a².
 if e==0: logarithm=mp.log(b/a)
 else:
  S=(b*b+e*e-a*a)/e;p=2*b*b/(S+mp.sqrt(S*S-4*b*b));q=b*b/p
  # Mobius map maps each boundary to a centered circle of fixed modulus.
  ro=abs((b-p)/(b-q));ri=abs((e+a-p)/(e+a-q))
  logarithm=abs(mp.log(ro/ri))
  # Opposite intersections give the same mapped moduli.
  assert mp.almosteq(ro,abs((-b-p)/(-b-q)),rel_eps=mp.mpf('1e-45'))
  assert mp.almosteq(ri,abs((e-a-p)/(e-a-q)),rel_eps=mp.mpf('1e-45'))
 cap=2*mp.pi*eps/logarithm*10**12;con=2*mp.pi*eps/mp.log(b/a)*10**12
 np.testing.assert_allclose(r['values'],[float(cap),float(con),float(cap/con),float((b-a)*(1-f))],atol=1e-9,rtol=1e-10)
 assert all(x<=y for x,y in zip(r['series'][0],r['series'][0][1:]))
print('309 independent high precision Möbius conformal-annulus geometry, capacitance and monotonic plot match')

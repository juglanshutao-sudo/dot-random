from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
d=(Path(__file__).resolve().parents[4]/'p739-rotating-loop-flux-phase')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='b3d7e71813276a065850bc00f793a6085202da248deb7c68fa04bf4e6970b99b'
rng=np.random.default_rng(739)
cases=[dict(b=float(b),a=float(a),f=float(f),theta=float(t)) for b,a,f,t in zip(*[rng.uniform(0,100,500),rng.uniform(1,100,500),rng.uniform(-10,10,500),rng.uniform(0,360,500)])]
cases += [dict(b=b,a=100,f=f,theta=t) for b in [0,100] for f in [-10,0,10] for t in [0,90,180,270,360]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
err=0
for c,r in zip(cases,out):
 b=c['b']*.001;area=c['a']*.0001;f=c['f'];t=np.deg2rad(c['theta']);omega=2*np.pi*f
 B=np.array([0.,0.,b])
 # Rotate initial normal about y-axis; n_dot=omega_vector cross n.
 n=np.array([np.sin(t),0.,np.cos(t)]);n_dot=np.cross(np.array([0.,omega,0.]),n)
 flux=area*np.dot(B,n)*1e6;emf=-area*np.dot(B,n_dot)*1e3;peak=area*np.linalg.norm(B)*abs(omega)*1e3
 np.testing.assert_allclose([r['values'][0],r['values'][1],r['values'][3]],[flux,emf,peak],rtol=1e-11,atol=1e-9)
 err=max(err,abs(r['values'][2]-emf))
 assert abs(r['values'][2]-emf)<1e-5
print('530 independent 3D oriented-area and vector derivative cases; central difference max abs error mV',err)

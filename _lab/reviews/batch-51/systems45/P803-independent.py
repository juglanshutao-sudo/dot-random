from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
d=(Path(__file__).resolve().parents[4]/'p803-probe-loaded-rc-divider')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='cd05dd90ca2312076348591fb9298b2dc66b58c4fd0a961278ecb942faf696f0'
rng=np.random.default_rng(803)
cases=[dict(r1=float(a),r2=float(b),rp=float(r),cp=float(c),freq=float(f)) for a,b,r,c,f in zip(*[rng.uniform(1,100,300),rng.uniform(1,100,300),rng.uniform(1,1000,300),rng.uniform(1,1000,300),10**rng.uniform(1,7,300)])]
cases += [dict(r1=100,r2=1,rp=1,cp=1000,freq=f) for f in [10,1e7]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 R1,R2,Rp=(c[key]*1000 for key in ['r1','r2','rp']);Cp=c['cp']*1e-12;f=c['freq']
 def h(f,loaded=True):
  A=1/R1+1/R2
  if loaded:A+=1/Rp+1j*2*np.pi*f*Cp
  return np.linalg.solve(np.array([[A]],complex),np.array([1/R1],complex))[0]
 H=h(f);H0=h(0);U=h(f,False)
 np.testing.assert_allclose(r['values'],[abs(U),abs(H),np.angle(H,deg=True),1-abs(H)/abs(U)],rtol=1e-10,atol=1e-10)
 # Peak-normalized loaded magnitude must be 1/sqrt(2) at given pole.
 np.testing.assert_allclose(abs(h(r['rows'][1][1]))/abs(H0),1/np.sqrt(2),rtol=1e-10,atol=1e-10)
print('302 independent SI-unit complex nodal systems including pole amplitude check')

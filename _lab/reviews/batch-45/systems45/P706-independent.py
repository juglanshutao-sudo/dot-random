from pathlib import Path
import numpy as np, json, subprocess, pathlib, math, hashlib
d=(Path(__file__).resolve().parents[4]/'p706-crossed-string-view-factor')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='0dbe2c7d158d8a3122dce804145faf67f6c250b71715652601f83ed2fa81678e'
rng=np.random.default_rng(404);cases=[dict(w1=float(a),w2=float(b),h=float(c),offset=float(o)) for a,b,c,o in zip(*[rng.uniform(.5,4,180),rng.uniform(.5,4,180),rng.uniform(.5,4,180),rng.uniform(-3,3,180)])]
cases += [dict(w1=.5,w2=4,h=.5,offset=-3),dict(w1=4,w2=.5,h=.5,offset=3),dict(w1=4,w2=4,h=.5,offset=0)]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model'); console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
t,w=np.polynomial.legendre.leggauss(100);errors=[]
for c,r in zip(cases,out):
 a,b,h,o=(c[k] for k in ('w1','w2','h','offset'));x=t*a/2;y=t*b/2+o
 f=np.sum(np.outer(w,w)*(h*h/2)/((x[:,None]-y[None,:])**2+h*h)**1.5)*b/4
 assert abs(f-r['values'][0])<2e-11,(c,f,r)
 assert 0<=r['values'][0]<=1 and 0<=r['values'][2]<=1
 assert abs(a*r['values'][0]-b*r['values'][2])<1e-11
 errors.append(abs(f-r['values'][1]))
print('Independent Gauss-Legendre 100x100; 183 cases agree analytic <2e-11; midpoint max error',max(errors))
assert max(errors)<.0002

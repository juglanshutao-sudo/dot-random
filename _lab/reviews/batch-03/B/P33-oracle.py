"""Execute from a copied P33 directory. Independent SciPy matrix-exponential reference."""
import json, subprocess, math
import numpy as np
from scipy.linalg import expm
ps=[]
for w in [.1,2,10]:
 for z in [0,.25,.9999999,1,1.0000001,3]:
  for x,v in [(1,.5),(-3,7),(0,0)]:
   ps.append(dict(w=w,z=z,x0=x,v0=v,T=1.23,h=.031))
js='''const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(p=>M.simulate(p))))'''
rs=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(ps).encode()))
worst=0;count=0
for p,r in zip(ps,rs):
 A=np.array([[0,1],[-p['w']**2,-2*p['z']*p['w']]])
 prior=None
 for x in r['rows']:
  truth=expm(A*x['t'])@np.array([p['x0'],p['v0']]); actual=np.array([x['exact']['x'],x['exact']['v']]);err=float(np.max(abs(actual-truth)))
  worst=max(worst,err);count+=1
  assert np.allclose(actual,truth,rtol=1e-7,atol=1e-7),(p,err)
  E=.5*(truth[1]**2+p['w']**2*truth[0]**2)
  assert prior is None or E <= prior+1e-8*max(1,prior)
  prior=E
 assert abs(r['rows'][-1]['t']-p['T'])<1e-14
print(f'{len(ps)} parameter sets / {count} trajectory samples; max absolute state error {worst:.3g} vs independent scipy.linalg.expm; terminal time + analytic energy monotonic passed')

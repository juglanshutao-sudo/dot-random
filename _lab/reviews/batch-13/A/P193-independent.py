from pathlib import Path
import sys,json,csv,subprocess,math
import mpmath as mp
import numpy as np
p=Path(sys.argv[1]).resolve();mp.mp.dps=65
def func(name,x):return 1/(1+25*x*x) if name=='runge' else math.exp(x)
def verify(r):
 name,n=r['name'],r['n'];bounds=[]
 for mode in ['uniform','cheb']:
  z=r[mode];xx=np.array([x for x,_ in z['nodes']]);yy=np.array([y for _,y in z['nodes']])
  exact=np.linspace(-1,1,n+1) if mode=='uniform' else -np.cos(np.pi*np.arange(n+1)/n)
  assert np.max(np.abs(xx-exact))<1e-15 and np.max(abs(yy-np.array([func(name,x) for x in xx])))<1e-15
  # Newton divided differences on the actual binary64 nodal coordinates and values
  a=[mp.mpf(float(x)) for x in xx];c=[mp.mpf(float(y)) for y in yy]
  for j in range(1,n+1):
   for i in range(n,j-1,-1):c[i]=(c[i]-c[i-1])/(a[i]-a[i-j])
  truth=[];err=[];budget=[];model=[]
  weights=np.array([float(1/mp.fprod(a[i]-a[j] for j in range(n+1) if j!=i)) for i in range(n+1)])
  for i,s in enumerate(z['samples']):
   x=i/1000-1;y=func(name,x);assert s['x']==x and abs(s['y']-y)<1e-15
   t=mp.mpf(x);v=c[-1]
   for j in reversed(range(n)):v=c[j]+(t-a[j])*v
   v=float(v);truth.append(v);model.append(s['p'])
   assert math.isfinite(s['p']) and abs(s['e']-abs(s['y']-s['p']))<1e-14*max(1,s['e'])
   if x in xx:
    idx=np.where(xx==x)[0][0];assert s['p']==yy[idx];cond=1.
   else:
    q=weights/(x-xx);cond=sum(abs(q))/abs(sum(q))
   # errors of binary64 arithmetic amplified by Lagrange cardinal conditioning
   b=150*np.finfo(float).eps*(1+cond)*max(1.,abs(v));budget.append(b);err.append(abs(s['p']-v))
   assert abs(s['p']-v)<=b,(name,n,mode,x,abs(s['p']-v),b)
  assert len(z['samples'])==2001
  E=np.array([s['e'] for s in z['samples']]);assert abs(z['max']-max(E))<1e-12*max(1,z['max']);assert abs(z['rms']-np.sqrt(np.mean(E**2)))<1e-12*max(1,z['rms'])
  bounds.append((mode,max(err),max(np.array(err)/np.array(budget))))
 return bounds
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==16
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==32
cases=[['runge',2],['runge',3],['runge',31],['exp',2],['exp',3],['exp',31]]
js="const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
mx={'uniform':0.,'cheb':0.};ratio=0.
for r in archive+out:
 for m,d,k in verify(r):mx[m]=max(mx[m],d);ratio=max(ratio,k)
for r in rows:
 a=next(x for x in archive if x['name']==r['function'] and x['n']==int(r['degree']))[r['nodes']]
 assert float(r['max'])==a['max'] and float(r['rms'])==a['rms']
print('32 archived method runs + 12 extra;',44*2001,'points; exact rounded-node 65-digit Newton oracle max absolute p delta',mx,'max fraction of conditioning tolerance',ratio)

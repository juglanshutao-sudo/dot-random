from pathlib import Path
import json,sys,numpy as np
r=Path(sys.argv[1]);records=json.loads((r/'evidence/experiment.json').read_text());assert len(records)==16
delta=0.;errs={}
for z in records:
 n=z['n'];fname=z['name']
 for key in ['uniform','cheb']:
  v=z[key];a=np.array(v['nodes'],dtype=np.longdouble);x=a[:,0];y=a[:,1]
  # Newton divided differences and nested multiplication, independent from barycentric evaluator.
  coeff=y.copy()
  for k in range(1,n+1):coeff[k:]=(coeff[k:]-coeff[k-1:-1])/(x[k:]-x[:-k])
  samples=np.array([[s['x'],s['y'],s['p'],s['e']] for s in v['samples']],dtype=np.longdouble);t=samples[:,0];out=np.full_like(t,coeff[-1])
  for k in range(n-1,-1,-1):out=coeff[k]+(t-x[k])*out
  true=1/(1+25*t*t) if fname=='runge' else np.exp(t)
  assert np.max(np.abs(true-samples[:,1]))<2e-15
  e=np.abs(samples[:,2]-samples[:,1]);assert np.max(np.abs(e-samples[:,3]))<1e-12
  assert abs(np.max(e)-v['max'])<1e-12 and abs(np.sqrt(np.mean(e**2))-v['rms'])<1e-12
  d=float(np.max(np.abs(out-samples[:,2])));delta=max(delta,d);errs[fname,n,key]=(float(v['max']),d)
  # Floating-point cancellation can amplify discrepancies for high-degree equispaced, especially ill-conditioned edges.
  assert d < 0.005 if key=='uniform' else d<2e-10,(fname,n,key,d)
  assert len(t)==2001 and np.max(np.abs(t-np.linspace(-1,1,2001)))<3e-16
print('32 comparisons, 64032 samples, source error+RMS independently recomputed, long-double Newton form max discrepancies',delta)
print('Runge degree 4 uniform/cheb max',errs['runge',4,'uniform'][0],errs['runge',4,'cheb'][0],'; degree 32',errs['runge',32,'uniform'],errs['runge',32,'cheb'])

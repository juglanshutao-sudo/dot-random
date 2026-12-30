import json,numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from pathlib import Path
r=json.loads(Path('evidence/raw.json').read_text())
for d in r:
 x,y=d['x'],d['y']; s=np.array(d['samples']); i=s[:,0].astype(int); t=s[:,1]; ref=np.array([CubicSpline(x,y,bc_type='natural')(t),PchipInterpolator(x,y)(t)]).T
 err=np.max(abs(ref-s[:,2:])); assert err<1e-10
 lo=np.minimum(np.array(y)[i],np.array(y)[i+1]);hi=np.maximum(np.array(y)[i],np.array(y)[i+1]);overs=np.maximum(np.maximum(lo[:,None]-s[:,2:],s[:,2:]-hi[:,None]),0)
 print(d['name'],len(t),'max_reference_error',err,'sampled_interval_overshoot',overs.max(axis=0))
 assert overs[:,1].max()<1e-12

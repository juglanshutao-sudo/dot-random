import json,gzip,hashlib,csv
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent/'evidence';raw=gzip.decompress((p/'experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'raw.sha256').read_text().split()[0];data=json.loads(raw);out=[]
for a in data:
 h,T,N=a['h'],a['T'],a['N'];matrices=[np.array([[1,h],[-h,1]]),np.array([[1-h*h,h],[-h,1]]),np.array([[1-h*h/2,h],[-h+h**3/4,1-h*h/2]])]
 for M,b in zip(matrices,a['methods']):
  v=np.array([1.,0.]);arr=[v.copy()]
  for i in range(N):v=M@v;arr.append(v.copy())
  ref=np.array(arr);rr=np.array([[x['x'],x['v']] for x in b['samples']]);maxdiff=float(np.max(np.abs(ref-rr)/np.maximum(1,np.abs(ref))))
  phase=np.unwrap(np.arctan2(-ref[:,1],ref[:,0]))-h*np.arange(N+1);err=float(np.max(np.abs(phase-np.array([x['pe'] for x in b['samples']]))))
  assert maxdiff<1e-6 and err<1e-7,(b['name'],h,T,maxdiff,err)
  out.append([h,T,b['name'],b['E'],b['maxErr'],b['pe'],maxdiff,err])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['h','T','method','final_energy_ratio','max_energy_error','phase_error','reference_scaled_state_diff','reference_phase_diff']);w.writerows(out)
print('PASS',len(out),'independent matrix runs, steps',sum(a['N']*3 for a in data),'max normalized state delta',max(r[-2] for r in out),'max phase delta',max(r[-1] for r in out),'raw bytes',len(raw))

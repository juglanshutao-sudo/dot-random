from pathlib import Path
import json,gzip,math,numpy as np
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==120
count=0;maxdelta=0
for d in R:
 h0=d['h0'];N=d['N'];k=d['ratio']*math.sqrt(19.62);T=2*math.sqrt(h0)/k
 # nondimensional H = h/h0, tau=t/T. H'= -2sqrt(H)
 h=1;dt=1/N;rows=[h];ev=None
 for j in range(2*N):
  root=math.sqrt(h)
  if d['m']=='Euler':
   if root<=2*dt:ev=j*dt+root/2;h=0
   else:h-=2*dt*root
  else:
   if root<=dt:ev=j*dt+root;h=0
   else:h-=2*dt*math.sqrt(max(0,h-dt*root))
  rows.append(h)
  if ev is not None:break
 assert len(rows)==len(d['rows'])
 assert abs(T-d['T'])<1e-10 and abs(k-d['k'])<1e-14
 taus=np.arange(len(rows))/N;ex=np.maximum(0,1-taus)**2
 delta=np.max(abs(np.array(rows)*h0-np.array([r['h'] for r in d['rows']])))
 maxdelta=max(maxdelta,delta);assert delta<2e-11
 assert np.allclose(np.array([r['exact'] for r in d['rows']]),ex*h0,atol=2e-11)
 assert abs(max(abs(np.array(rows)-ex))*h0-d['maxError'])<2e-11
 assert abs(ev-1-d['relEvent'])<2e-11 and abs(d['event']/T-ev)<2e-11
 count+=len(rows)
print('PASS 120 independently nondimensionalized drain paths',count,'states, max delta',maxdelta,'event and error exact scaling')

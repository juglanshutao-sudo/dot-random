from pathlib import Path
import json,csv,math,numpy as np
from scipy.special import ellipe
from scipy.integrate import simpson
data=json.loads(Path('evidence/experiment.json').read_text())
assert data['sampleCount']==len(data['data'])==41 and data['n']==64
qExpected=sorted(set([10**(-3*i/30) for i in range(31)]+[1-(i+1)*.01 for i in range(10)]))
worst=np.zeros(4);qWorst=np.zeros(4);delta=0
for qExpected,row in zip(qExpected,data['data']):
 q=row['q'];assert abs(q-qExpected)<1e-15
 ref=4*ellipe(1-q*q)
 delta=max(delta,abs(ref-row['ref'])/ref)
 assert abs(ref-row['ref'])/ref<2e-12
 assert abs(row['e']-math.sqrt(1-q*q))<1e-13
 p=(1-q*q if q==1 else ((1-q)/(1+q))**2)
 t=np.linspace(0,math.pi/2,65)
 simp=4*simpson(np.sqrt(np.sin(t)**2+q*q*np.cos(t)**2),x=t)
 theta=np.linspace(0,2*math.pi,257);chord=np.sum(np.hypot(np.diff(np.cos(theta)),q*np.diff(np.sin(theta))))
 r=[math.pi*(3*(1+q)-math.sqrt((1+3*q)*(3+q))),math.pi*(1+q)*(1+3*p/(10+math.sqrt(4-3*p))),simp,chord]
 errors=np.array(r)/ref-1
 assert np.max(np.abs(errors-row['rel']))<2e-12,(q,errors,row)
 assert row['lastDelta']<1e-11 and chord<=ref*(1+2e-14)
 for j,e in enumerate(abs(errors)):
  if e>worst[j]:worst[j]=e;qWorst[j]=q
for j,s in enumerate(data['summary']):
 assert abs(s['maxRelativeError']-worst[j])<2e-12 and abs(abs(next(r['rel'][j] for r in data['data'] if r['q']==s['axisRatioAtMax']))-worst[j])<2e-12
print('PASS 41 axis ratios: independent scipy complete elliptic E, vectorized Simpson, geometric chord and Ramanujan errors; max reference relative delta',delta)
print('Worst relative errors and axis ratios:',worst.tolist(),qWorst.tolist())

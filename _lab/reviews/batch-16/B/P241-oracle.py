import json,csv,mpmath as mp,math
mp.mp.dps=90
rows=json.load(open('evidence/experiment.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')))
assert len(rows)==len(cs)==108
maxrel=0
for r,c in zip(rows,cs):
 E,eps,q=map(mp.mpf,[r['env'],r['eps'],r['q']]);scale=mp.mpf(r['scale'])
 theoretical=mp.mpf('5.670374419e-8')*eps*E**4
 assert abs(scale/theoretical-1)<mp.mpf('5e-16')
 h=4*scale/E;ld=q/h
 for k,v in [('h',h),('linearDelta',ld),('linear',E+ld),('u',q/scale)]:
  assert abs(mp.mpf(r[k])-v)/max(abs(v),1)<mp.mpf('1e-14')
 status='impossible' if q<-scale else 'zeroK' if q==-scale else 'valid'
 assert status==r['status']==c['status']
 if status=='impossible':
  assert all(r[k] is None for k in ['T','delta','error','relativeDeltaError']);continue
 T=E*mp.root((scale+q)/scale,4)
 delta=T-E;error=E+ld-T
 for k,v in [('T',T),('delta',delta),('error',error)]:
  rel=float(abs(mp.mpf(r[k])-v)/abs(v)) if v else float(abs(r[k]))
  maxrel=max(maxrel,rel);assert rel<1e-12,(r,k,rel)
 if delta:assert abs(mp.mpf(r['relativeDeltaError'])-error/abs(delta))/(error/abs(delta))<mp.mpf('1e-12')
 else:assert r['relativeDeltaError'] is None
 for k,v in r.items():
  if isinstance(v,(int,float)):assert float(c[k])==float(v)
  elif v is None:assert c[k]==''
print('PASS all108 cases independent 90-digit nonlinear fourth root, linearization and cancellation-free actual error max relative',maxrel)

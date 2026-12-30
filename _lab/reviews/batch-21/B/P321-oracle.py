import numpy as np,json, pathlib,gzip
p=pathlib.Path('evidence/experiment.json')
data=json.loads(p.read_text() if p.exists() else gzip.decompress(pathlib.Path(str(p)+'.gz').read_bytes()))
assert len(data)==40
delta=0; total=0
for d in data:
 I=np.array(d['I']); w=np.array(d['initial']); h=d['T']/d['N']
 def f(w):return np.cross(I*w,w)/I
 def inv(w):return np.array([np.dot(w,I*w)/2,np.dot(I*w,I*w)])
 v=inv(w); errs=[]; count=0
 assert np.allclose(v,[d['E'],d['L']])
 for n,r in enumerate(d['rows']):
  a=np.array(r['w']); e=(inv(w)-v)/v
  delta=max(delta,np.max(abs(a-w)),np.max(abs(e-[r['de'],r['dl']])))
  assert np.allclose(a,w,atol=1e-11,rtol=1e-11)
  assert np.allclose(e,[r['de'],r['dl']],atol=1e-11,rtol=1e-11)
  assert abs(r['t']-n*h)<1e-12
  errs.append(abs(e)); total+=1
  k1=f(w); k2=f(w+h*k1/2); k3=f(w+h*k2/2); k4=f(w+h*k3)
  w=w+h*(k1 if d['m']=='Euler' else (k1+2*k2+2*k3+k4)/6)
 assert np.allclose(np.max(errs,axis=0),[d['maxE'],d['maxL']],atol=1e-11)
 assert len(d['rows'])==d['N']+1 if d['status']=='complete' else max(abs(w))>1e6
print('PASS independently cross-product all',len(data), 'traces and',total,'states; max delta',delta)

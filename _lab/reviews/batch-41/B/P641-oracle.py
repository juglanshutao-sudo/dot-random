import numpy as np,gzip,json,hashlib
def ref(h,T,name):
 n=round(T/h);i=np.arange(n+1,dtype=np.float64)
 if name=='EE':
  phase=np.arctan(h)*i;rad=np.exp(.5*i*np.log1p(h*h));x=rad*np.cos(phase);v=-rad*np.sin(phase)
 else:
  theta=2*np.arcsin(h/2);q=theta*i;M=np.array([[1-h*h,h],[-h,1]]) if name=='SE'else np.array([[1-h*h/2,h],[-h*(1-h*h/4),1-h*h/2]])
  # Cayley-Hamilton, M^n=cos(nθ)I+sin(nθ)/sinθ(M-cosθ I)
  x=np.cos(q)+np.sin(q)*((M[0,0]-np.cos(theta))/np.sin(theta));v=np.sin(q)*M[1,0]/np.sin(theta);phase=np.unwrap(np.arctan2(-v,x))
 E=x*x+v*v;pe=phase-i*h
 return np.column_stack((i,x,v,E,pe)),float(E[-1]),float(np.max(np.abs(E-1))),float(pe[-1])
if __name__=='__main__':
 raw=gzip.open('evidence/experiment.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().split()[0];rs=json.loads(raw);assert len(rs)==12;nodes=0
 for a in rs:
  for r in a['methods']:
   ex,E,err,pe=ref(a['h'],a['T'],r['name']);actual=np.array([[s[k]for k in ['i','x','v','E','pe']]for s in r['samples']]);assert np.allclose(actual,ex,rtol=2e-10,atol=5e-10),(a['h'],a['T'],r['name'],np.max(abs(actual-ex)));assert np.allclose([r['E'],r['maxErr'],r['pe']],[E,err,pe],rtol=2e-10,atol=5e-10);nodes+=len(actual)
 print('PASS 36 trajectories',nodes,'archived full time-step states/energies/unwrapped phase, independent matrix Cayley-Hamilton or complex-power closed form and raw SHA')

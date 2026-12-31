from common import *
import numpy as np,gzip,math
def ref(h,T):
 n=round(T/h);i=np.arange(n+1);theta=np.arctan(h);amp=np.exp(i*np.log1p(h*h)/2)
 ee=np.column_stack((amp*np.cos(i*theta),-amp*np.sin(i*theta)))
 # Cayley-Hamilton closed powers, not iterative matrices.
 a=2*np.arcsin(h/2);ch=np.cos(a);sc=np.sin(i*a)/np.sin(a);cn=np.cos(i*a)
 SE=np.column_stack((cn+sc*((1-h*h)-ch),-h*sc));VV=np.column_stack((cn,-h*(1-h*h/4)*sc))
 out=[]
 for x in [ee,SE,VV]:
  energy=np.sum(x*x,axis=1);p=np.unwrap(np.arctan2(-x[:,1],x[:,0]))-h*i
  out.append((x,energy,p))
 return out
def check(a):
 out=ref(a['h'],a['T']);assert a['N']==round(a['T']/a['h']);err=0;ph=0
 for b,(x,E,p) in zip(a['methods'],out):
  got=np.array([[v['x'],v['v']] for v in b['samples']]);err=max(err,np.max(np.linalg.norm(got-x,axis=1)/np.maximum(1,np.linalg.norm(x,axis=1))))
  ph=max(ph,np.max(abs(p-[v['pe'] for v in b['samples']])))
  assert np.max(abs(np.array([v['E'] for v in b['samples']])-E)/np.maximum(1,E))<1e-9
  assert math.isclose(b['E'],E[-1],rel_tol=1e-9,abs_tol=1e-11) and math.isclose(b['maxErr'],max(abs(E-1)),rel_tol=1e-8,abs_tol=1e-11) and abs(b['pe']-p[-1])<1e-7
 assert err<1e-9 and ph<1e-7
 return err,ph
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='432ecca00b4b00b76a159216126a5499368b9445a26941339341b55332c97c34';blob=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];raw=json.loads(blob);assert len(raw)==12
 errs=[check(a) for a in raw]
 print('PASS 12 archive×3 closed Cayley-Hamilton/complex rotation runs,',sum((a['N']+1)*3 for a in raw),'states max relative vector error',max(x for x,y in errs),'phase error max',max(y for x,y in errs))

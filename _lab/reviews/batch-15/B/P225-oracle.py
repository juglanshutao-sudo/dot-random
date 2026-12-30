import gzip,json,hashlib,csv,math,numpy as np
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read())
assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment-json.sha256').read().split()[0]
rows=json.loads(raw);cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==189
methods={'euler':([[]],[1]),'heun':([[],[1]],[.5,.5]),'rk4':([[],[.5],[0,.5],[0,0,1]],[1/6,1/3,1/3,1/6])}
maxrel=0;errtruth=0;samples=0
for r,c in zip(rows,cs):
 y0,rr,T,N,m=[r[k] for k in ['y0','r','T','N','method']]
 h=T/N;A,b=methods[m];trace=r['trace']
 def step(y):
  ld=np.longdouble; y=ld(y);k=[]
  for a in A:
   z=y+ld(h)*sum(ld(w)*v for w,v in zip(a,k)); k.append(ld(rr)*z*(1-z))
  return y+ld(h)*sum(ld(w)*v for w,v in zip(b,k))
 assert trace[0]==dict(t=0,y=y0,truth=y0,error=0)
 for i,t in enumerate(trace):
  truth=1/(1+(1/y0-1)*math.exp(-rr*i*h))
  assert abs(t['truth']-truth)<5e-15
  errtruth=max(errtruth,abs(t['truth']-truth))
  assert abs(t['t']-i*h)<1e-14
  assert float(t['error'])==abs(float(t['y'])-float(t['truth']))
  if i:
   z=step(float(trace[i-1]['y']));rel=float(abs(z-float(t['y']))/max(1,abs(z)))
   maxrel=max(maxrel,rel);assert rel<1e-13
 samples+=len(trace)
 assert r['max']==max(t['error'] for t in trace)
 assert r['outside']==sum(not 0<=t['y']<=1 for t in trace)
 if r['status']=='diverged': assert len(trace)<=N and abs(step(trace[-1]['y']))>1e100
 else:assert len(trace)==N+1 and r['status']==('outside' if r['outside'] else 'complete')
 assert r['evals']==(len(trace)-1+(r['status']=='diverged'))*len(b)
 assert r['endpointError']==(trace[-1]['error'] if len(trace)==N+1 else None)
 assert c['status']==r['status'] and int(c['evals'])==r['evals'] and float(c['max'])==float(r['max'])
print('PASS all 189 runs',samples,'states independent Butcher tableaux longdouble one-step scaled delta',maxrel,'analytic logistic error',errtruth)

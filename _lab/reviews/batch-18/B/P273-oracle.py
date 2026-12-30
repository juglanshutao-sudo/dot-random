import json,csv,math,numpy as np
rows=json.load(open('evidence/experiment.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')))
assert len(rows)==len(cs)==136
maxmetric=0
for r,c in zip(rows,cs):
 n,kind,eps,seed,method=[r[k] for k in ['n','kind','eps','seed','method']]
 # independent generate matrices
 s=seed
 def rng():
  global s
  s=(1664525*s+1013904223)%2**32;return s/2**32
 A=np.eye(n)
 if kind=='tiny':
  A[0,0]=eps;A[0,1]=A[1,0]=A[1,1]=1
  for i in range(2,n):
   A[i,i]=2+i/10
   for j in range(i):A[i,j]=(rng()-.5)*.3
 elif kind=='hilbert':A=np.array([[1/(i+j+1) for j in range(n)] for i in range(n)])
 else:
  A=np.array([[2*rng()-1+(n if i==j else 0) for j in range(n)] for i in range(n)]);A[[0,-1]]=A[[-1,0]]
 assert np.array_equal(A,r['A'])
 x0=np.where(np.arange(n)%2==0,1.,-.5);b=np.array(r['b']);assert np.array_equal(x0,r['truth'])
 assert np.max(abs(A@x0-b))<1e-13
 # independent elimination represented as trailing-matrix rank-one updates, separate RHS
 U=A.copy();z=b.copy();g=np.max(abs(A));pivots=[];swaps=0;status='success'
 for k in range(n):
  p=k+int(np.argmax(abs(U[k:,k]))) if method=='partial' else k
  if p!=k:U[[k,p]]=U[[p,k]];z[[k,p]]=z[[p,k]];swaps+=1
  pvt=U[k,k];pivots.append(dict(k=k,p=p,pivot=pvt))
  if pvt==0:status='zero-pivot';break
  f=U[k+1:,k]/pvt;U[k+1:,k]=0
  U[k+1:,k+1:]-=f[:,None]*U[k,k+1:];z[k+1:]-=f*z[k]
  g=max(g,float(np.max(abs(U))))
 assert pivots==[dict(k=z['k'],p=z['p'],pivot=float(z['pivot'])) for z in r['pivots']] and status==r['status'] and swaps==r['swaps'] and g/float(np.max(abs(A)))==float(r['growth'])
 if status=='success':
  x=np.zeros(n)
  for j in range(n-1,-1,-1):
   v=z[j]
   for k in range(j+1,n):v-=U[j,k]*x[k]
   x[j]=v/U[j,j]
  assert np.array_equal(x,np.array(r['x'],dtype=float))
  resid=float(np.max(abs(A.astype(np.longdouble)@x.astype(np.longdouble)-b))/np.max(abs(b)))
  error=float(np.max(abs(x-x0))/np.max(abs(x0)))
  metric=abs(resid-r['residual']);maxmetric=max(maxmetric,metric)
  assert metric<=1e-13*max(1,resid) and error==r['error']
 else:assert r['x'] is None and r['residual'] is None
 assert c['status']==status and int(c['swaps'])==swaps
print('PASS all136 original pivot cases independent rank-one updates and high precision residual, metric difference',maxmetric)

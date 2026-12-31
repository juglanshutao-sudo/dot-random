from pathlib import Path
import sys,hashlib,json,subprocess,math,random
import numpy as np,mpmath as mp
from scipy.linalg import eigh_tridiagonal
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest());mp.mp.dps=60
def truth(Q):
 q=mp.mpf(str(Q));states=[]
 for j in range(20):
  if q<=j*mp.pi/2+mp.mpf('1e-13'):break
  l=j*mp.pi/2;h=min(q,(j+1)*mp.pi/2)
  # Boundary derivative matching via trigonometric determinant (not author phase equation).
  def F(z):
   k=mp.sqrt(max(0,q*q-z*z))
   return z*mp.sin(z)-k*mp.cos(z) if j%2==0 else z*mp.cos(z)+k*mp.sin(z)
  fl=F(l)
  for _ in range(180):
   m=(l+h)/2
   if fl*F(m)>0:l=m
   else:h=m
  z=(l+h)/2;k=mp.sqrt(q*q-z*z);states.append((float(z),float(k),float(-k*k),j%2==0))
 return states
def audit(q,d):
 truthv=truth(q['q']);assert len(truthv)==len(d['states'])==d['values'][0]
 for (z,k,E,even),a in zip(truthv,d['states']):
  assert a['even']==even;np.testing.assert_allclose([a['z'],a['k'],a['E']],[z,k,E],atol=2e-9,rtol=1e-8)
  zz,kk=a['z'],a['k']
  residual=zz*math.sin(zz)-kk*math.cos(zz) if even else zz*math.cos(zz)+kk*math.sin(zz)
  assert abs(residual)<2e-8
 assert d['rows'][-1][1]<1e-8
 for idx,st in enumerate([truthv[0],truthv[-1]]):
  z,k,E,ev=st;x=np.linspace(-4,4,161);values=np.where(abs(x)<=1,np.cos(z*x) if ev else np.sin(z*x),(1 if ev else np.sign(x))*(math.cos(z) if ev else math.sin(z))*np.exp(-k*(abs(x)-1)))
  np.testing.assert_allclose(d['series'][idx],values,atol=2e-8)
rng=random.Random(757);cases=[{'q':q} for q in [.2,.4,.61,1.1,1.4,2.21,3.6,4.95,8]+[j*math.pi/2+x for j in range(1,6) for x in [-1e-5,1e-5]]+[rng.uniform(.2,8) for _ in range(25)]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases)]))
for q,d in zip(cases,D):audit(q,d)
print(len(cases),'high precision derivative-boundary determinant spectra and 161-point wavefunctions, fresh threshold sides')
# independent cell-centered-grid tridiagonal spectrum: choose well interface at grid face
for q in [.3,1.2,2.8,4.4,7.2]:
 exact=[s[2] for s in truth(q)]
 errs=[]
 for dx in [.1,.05,.025]:
  x=np.arange(-100+dx/2,100,dx);V=np.where(abs(x)<1,-q*q,0)
  ev=eigh_tridiagonal(V+2/dx**2,np.full(len(x)-1,-1/dx**2),select='i',select_range=(0,len(exact)-1),eigvals_only=True)
  # very shallow tail finite-box effects not claimed converged; choose error for deepest
  errs.append(abs(ev[0]-exact[0]))
  assert ev[0]<0
 assert errs[-1]<errs[0]
 print('FD ground q',q,'errors',errs)
import csv
refs=list(csv.DictReader(open(p/'evidence/reference.csv')));cache={}
for z in refs:
 q,L,m=float(z['q']),int(z['half_box']),int(z['cells_per_unit'])
 key=(q,L,m)
 if key not in cache:
  h=1/m;x=(np.arange(2*L*m)+.5)*h-L;V=np.where(abs(x)<1,-q*q,0);ev=eigh_tridiagonal(V+2/h**2,np.full(len(x)-1,-1/h**2),select='v',select_range=(-q*q,0),eigvals_only=True);cache[key]=ev
 ev=cache[key];i=int(z['state'])-1;root=truth(q)[i][2];assert abs(root-float(z['root_E']))<1e-8 and int(z['fd_count'])==len(ev)
 if i<len(ev):assert abs(ev[i]-float(z['fd_E']))<1e-7
 else:assert not z['fd_E']
print(len(refs),'archived root / cell-centered independent tridiagonal spectra reproduced',len(cache),'distinct grids; finite box shallow missing state preserved')

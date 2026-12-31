import sys,hashlib,json,subprocess,math
from pathlib import Path
import mpmath as mp
p=Path(sys.argv[1]);mp.mp.dps=80;qs=[j*math.pi/2+delta for j in range(1,6) for delta in [1e-12,1e-11,1e-9,-1e-12,-1e-11,-1e-9]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(q=>m.solve({q}))))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(qs)]))
for f,r in zip(qs,D):
 q=mp.mpf(f);n=int(mp.floor(2*q/mp.pi))+1;assert r['values'][0]==n
 j=n-1
 # for weak near-onset state use independent oscillatory derivative matching with k itself as root parameter
 if q-j*mp.pi/2<mp.mpf('1e-7'):
  l=mp.mpf(0);h=mp.mpf('1e-4')
  def F(k):
   z=mp.sqrt(q*q-k*k)
   return z*mp.sin(z)-k*mp.cos(z) if j%2==0 else z*mp.cos(z)+k*mp.sin(z)
  a=F(l)
  for _ in range(180):
   m=(l+h)/2
   if F(m)*a>0:l=m
   else:h=m
  K=(l+h)/2
  v=r['states'][-1];assert v['E']<0 and abs(mp.mpf(v['k'])-K)/K<mp.mpf('.002'),(q,v,K)
print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),'30 near threshold ±1e-12, ±1e-11, ±1e-9 cases: correct state count; weak-negative energy and decay constant agree with 80 digit direct matching within 0.2%')

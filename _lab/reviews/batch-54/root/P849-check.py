from pathlib import Path
import sys,os,json,random,subprocess,hashlib,math
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p849-finite-well-spectrum'
rng=random.Random(84954);qs=[.2,8,1.1,2.3,4.2,6.9]+[rng.uniform(.2,8) for _ in range(77)]
for n in range(1,6):
 for eps in [-.001,-.00001,0,1e-11,1e-8,.00001,.001]:
  qs.append(n*math.pi/2+eps)
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(q=>M.solve({q}))))"],input=json.dumps(qs),text=True,cwd=p))
nstate=0;maxerr=0;fd=[]
for q,r in zip(qs,res):
 exp=[]
 for j in range(6):
  a=j*math.pi/2
  if q<=a+1e-13:break
  b=min(q,(j+1)*math.pi/2);sgn=(-1)**(j//2)
  # parity-specific determinant, continuity of log derivative at boundary
  def det(z):
   k=math.sqrt(max(0,(q-z)*(q+z)))
   return sgn*(z*math.sin(z)-k*math.cos(z)) if j%2==0 else -sgn*(z*math.cos(z)+k*math.sin(z))
  z=q if 0<q-a<1e-7 else brentq(det,a,b,xtol=5e-15);k=math.sqrt(max(0,(q-z)*(q+z)));exp.append((z,k,-k*k,j%2==0))
 assert len(r['states'])==len(exp),(q,r['states'],exp)
 for st,(z,k,e,even) in zip(r['states'],exp):
  assert abs(st['z']-z)<1e-11 and abs(st['E']-e)<2e-10 and st['even']==even
  assert st['k']>0 and st['E']<0
  if 0<q-(len(exp)-1)*math.pi/2<1e-7 and st is r['states'][-1]:
   delta=q-(len(exp)-1)*math.pi/2;assert abs(st['k']/(q*delta)-1)<1e-5,(q,st,delta)
  maxerr=max(maxerr,abs(st['E']-e));nstate+=1
 # independent grid Hamiltonian on half-step aligned well boundaries y=-L+h/2 ...
 if q in [1.1,2.3,4.2,6.9]:
  for h in [.02,.01]:
   L=12.;x=np.arange(-L+h/2,L,h);V=np.where(abs(x)<1,-q*q,0.)
   vals=eigh_tridiagonal(2/h**2+V,np.full(len(x)-1,-1/h**2),select='v',select_range=(-q*q-1,0))[0]
   reliable=[e for _,k,e,_ in exp if k>=.65];er=np.max(abs(vals[:len(reliable)]-reliable));assert er<(.06 if h==.02 else .025),(q,h,er);fd.append((q,h,float(er)))
assert all(fd[i+1][2]<fd[i][2] for i in range(0,len(fd),2))
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#q').fill('4.2');t.locator('#solve').click();assert t.locator('#metrics article').first.locator('b').inner_text()=='3'
  t.locator('#q').fill('0');t.locator('#solve').click();assert t.locator('#metrics article').count()==0 and '超出' in t.locator('#status').inner_text()
  t.locator('#reset').click();assert t.locator('#metrics article').count()==4
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(qs),'fresh q values,',nstate,'independent parity roots, max abs E error',maxerr,'independent FD grid max errors',fd,'real UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

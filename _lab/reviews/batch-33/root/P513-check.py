from pathlib import Path
import json,hashlib,os,sys,math
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest()
def oracle(z,mu,f,d,w):
 k2=mu*f*f;c2=2*mu*d*f
 K=np.array([[1+k2,-k2],[-k2,k2]])
 M=np.diag([1,mu])
 C=np.array([[2*z+c2,-c2],[-c2,c2]])
 A=K-w*w*M;B=w*C
 # independent real four-equation system for real/imaginary displacements.
 u=np.linalg.solve(np.block([[A,-B],[B,A]]),np.array([1.,0.,0.,0.]))
 return np.array([u[0]+1j*u[2],u[1]+1j*u[3]])
data=json.loads((r/'evidence/experiment.json').read_text())['data'];maxerr=0
for v in data:
 z,mu,f,d=[v[k] for k in ['z','mu','f','d']];ws=[.4+i*.002 for i in range(601)];x=[oracle(z,mu,f,d,w) for w in ws];amps=np.abs(np.array(x)[:,0]);diff=max(abs(amps-v['samples']));maxerr=max(maxerr,diff);assert diff<1e-9
 assert abs(max(amps)-v['peak'])<1e-9 and abs(ws[np.argmax(amps)]-v['peakR'])<1e-12
 assert abs(amps[300]-v['at1'])<1e-9
 for p in v['probes']:
  for i,k in enumerate(['x','y']):assert abs(x[p['i']][i]-complex(*p[k]))<1e-9
print('SHA',sha,'27*601 independent real block matrix solve max amplitude error',maxerr)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':850},offline=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.goto((r/'index.html').as_uri())
  for args in [(0.08,.12,1.1,.07,1.03),(.03,.18,.9,0,.9)]:
   for k,n in zip(['z1','mu','f','z2','r'],args):q.locator('#'+k).fill(str(n))
   assert q.locator('#metrics b').count()==0;q.locator('#solve').click();a=q.locator('#metrics b');v=oracle(*args)
   for i in [0,1]:assert math.isclose(float(a.nth(i).inner_text()),abs(v[i]),rel_tol=1e-4,abs_tol=1e-10)
   assert q.locator('#chart polyline').count()==4 and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.close();print(width,'real offline independent complex-amplitude UI, antiresonance and stale state PASS')
 b.close()

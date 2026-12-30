from pathlib import Path
import sys,os,hashlib,json,math
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p481-*'))
data=json.loads((p/'evidence/experiment.json').read_text())['data']
# Change radial coordinate to viewing angle theta = atan(r/z).
# Projected solid angle normalized equals integral of sin(theta) dtheta;
# fixed Gaussian quadrature avoids cancellation on far-field small angles.
t,w=np.polynomial.legendre.leggauss(96);mx=0;better=[0,0];within=[0,0]
for a in data:
 q=a['z']/a['r'];k=math.atan2(1,q);ex=float(k/2*np.dot(w,np.sin(k/2*(t+1))))
 point=1/(2*q*q);plane=1.;errors=[abs(plane-ex)/ex,abs(point-ex)/ex];scale=a['sigma']*1e-9/(2*8.8541878128e-12)
 for key,val in [('exact',ex),('Ex',ex*scale),('Epoint',point*scale),('Ep',scale)]:
  mx=max(mx,abs(a[key]/val-1));assert math.isclose(a[key],val,rel_tol=1e-12,abs_tol=1e-16)
 for k2,act in zip(errors,[a['ep'],a['ec']]):assert math.isclose(k2,act,rel_tol=1e-6,abs_tol=1e-13)
 for i in range(2):within[i]+=errors[i]<=.05
 better[int(errors[1]<errors[0])]+=1
print('P481 solid-angle Gauss quadrature 96 nodes:',len(data),'exact + near/far errors, max scaled field relative error',mx,'approx wins',better,'within 5%',within)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':900},offline=True);q=c.new_page();err=[];remote=[];q.on('pageerror',lambda x:err.append(str(x)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  for rad,z,expected in [('100','.001','无限平面误差较小'),('.1','1000','点电荷误差较小')]:
   q.locator('#r').fill(rad);q.locator('#z').fill(z);assert q.locator('#rows tr').count()==0;q.locator('#solve').click();assert q.locator('#rows tr').count()==3 and expected in q.locator('#local').inner_text()
  q.locator('#z').fill('0');q.locator('#solve').click();assert q.locator('#rows tr').count()==0;q.locator('#reset').click();assert q.locator('#rows tr').count()==3
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;print(width,'near/far actual UI, stale, invalid, reset, offline PASS');c.close()
 b.close()
print('P481 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

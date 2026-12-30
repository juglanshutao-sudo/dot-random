from pathlib import Path
import os,sys,json,hashlib,math
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p545-debye-time-frequency'
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==54
maxerr=0;maxphase=0;groups={}
for r in rows:
 N=r['N'];w=r['w'];h=2*math.pi/(w*N);burn=r['burn'];steps=np.arange(burn*N,(burn+1)*N)
 spec=[(6,1)] if r['mode']==1 else [(3,1),(3,r['tau'])]
 v=2*np.cos(steps*2*np.pi/N)
 for a,tau in spec:
  q=math.exp(-h/tau)
  # independent direct finite sum of held inputs, neither recursive integrator nor closed form
  for i,n in enumerate(steps):
   k=np.arange(n);v[i]+=a*(-math.expm1(-h/tau))*np.dot(np.power(q,n-1-k),np.cos((k+.5)*(2*np.pi/N)))
 ph=2*np.pi*np.arange(N)/N;exact=2+sum(a/(1+1j*w*tau) for a,tau in spec)
 re=2*np.dot(v,np.cos(ph))/N;loss=2*np.dot(v,np.sin(ph))/N
 maxerr=max(maxerr,np.max(abs(v-np.array(r['samples'])[:,1])),abs(re-r['re']),abs(loss-r['loss']))
 assert abs(exact.real-r['exact']['re'])<1e-10 and abs(-exact.imag-r['exact']['loss'])<1e-10
 err=abs(complex(re,-loss)-exact);assert abs(err-r['error'])<1e-9;groups.setdefault(N,[]).append(err)
assert maxerr<1e-9
print('54 independent vectorized finite sums, maximum discrepancy',maxerr,'max errors',[(n,max(x)) for n,x in groups.items()])
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#mode').select_option('1');pg.locator('#w').fill('1');assert '等待' in pg.locator('#status').inner_text();pg.locator('#solve').click()
  mm=pg.locator('#metrics b').all_text_contents();assert abs(float(mm[0])-5)<1e-6 and abs(float(mm[1])-3)<1e-6
  pg.locator('#w').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text();assert pg.locator('#rows').inner_html()=='' and not e;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');pg.close()
 b.close()
print('PASS native dual width exact single pole w=1, invalid/stale SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

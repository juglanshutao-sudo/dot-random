from pathlib import Path
import os,sys,json,gzip,hashlib,numpy as np,math
from numpy.lib.stride_tricks import sliding_window_view
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p711-harris-shi-tomasi'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];data=json.loads(raw);mx=0
for r in data:
 # Independent centered differences + windows of derivative product, eigenvalues via symmetric matrix diagonalization.
 a=np.array(r['image']).reshape(32,32);gx=(a[1:-1,2:]-a[1:-1,:-2])/2;gy=(a[2:,1:-1]-a[:-2,1:-1])/2;v=np.stack((gx,gy),axis=-1);z=v[...,None]*v[...,None,:];M=sliding_window_view(z,(5,5),axis=(0,1)).mean(axis=(-1,-2));ev=np.linalg.eigvalsh(M);h=np.linalg.det(M)-.04*np.trace(M,axis1=-2,axis2=-1)**2;shi=np.maximum(ev[...,0],0);hh=np.zeros((32,32));ss=hh.copy();hh[3:-3,3:-3]=h;ss[3:-3,3:-3]=shi
 me=max(np.max(abs(hh.ravel()-r['h'])),np.max(abs(ss.ravel()-r['shi'])));mx=max(mx,me);assert me<1e-12
 for key,sk,mkey in [('h','hp','hm'),('shi','sp','sm')]:
  scores=np.array(r[key]).reshape(32,32);maxv=scores.max();candidates=sorted([(scores[y,x],y,x) for y in range(3,29) for x in range(3,29) if scores[y,x]>=r['q']*maxv],key=lambda z:(-z[0],z[1],z[2])) if maxv>1e-12 else []
  picks=[]
  for v0,y,x in candidates:
   if all(math.hypot(x-x0,y-y0)>3 for _,y0,x0 in picks):picks.append((v0,y,x))
  assert [(x,y) for _,y,x in picks]==[(z['x'],z['y']) for z in r[sk]]
  available=list(range(len(r['truth'])));tp=0
  for _,y,x in picks:
   z=[(math.hypot(x-r['truth'][i][0],y-r['truth'][i][1]),-i) for i in available]
   if z and min(z)[0]<=3.5:idx=-min(z)[1];available.remove(idx);tp+=1
  assert r[mkey]['tp']==tp and r[mkey]['fp']==len(picks)-tp and r[mkey]['fn']==len(available)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.select_option('#shape','edge');t.select_option('#angle','45');t.select_option('#noise','0.12');assert t.locator('#metrics tr').count()==2
  with t.expect_download() as dl:t.click('#download')
  assert dl.value.suggested_filename=='corner-response.json' and Path(dl.value.path()).stat().st_size>100
  assert not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived independent matrix eigenvalues/responses, candidate/TP matching max',mx,'actual dual viewport export PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

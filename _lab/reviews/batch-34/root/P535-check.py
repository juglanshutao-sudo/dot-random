from pathlib import Path
import os,sys,json,hashlib
import numpy as np
from scipy.interpolate import PchipInterpolator
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p535-monotone-splines'
rows=json.loads((p/'evidence/raw.json').read_text()); assert len(rows)==6
# independent dense solve for cubic coefficients (each interval local polynomial)
count=0;maxdiff=0;largest=0
for d in rows:
 x=np.array(d['x']);y=np.array(d['y']);n=len(x)-1;A=[];B=[]
 def coeff(i,t,k):
  r=np.zeros(4*n)
  r[4*i:4*i+4]=[[1,t,t*t,t**3],[0,1,2*t,3*t*t],[0,0,2,6*t]][k]
  return r
 for i in range(n):
  h=x[i+1]-x[i];A.extend([coeff(i,0,0),coeff(i,h,0)]);B.extend([y[i],y[i+1]])
 for i in range(n-1):
  h=x[i+1]-x[i]
  for k in [1,2]:A.append(coeff(i,h,k)-coeff(i+1,0,k));B.append(0)
 A.extend([coeff(0,0,2),coeff(n-1,x[-1]-x[-2],2)]);B.extend([0,0]);C=np.linalg.solve(A,B)
 pchip=PchipInterpolator(x,y)
 for i,z,a,b in d['samples']:
  count+=1;ref=coeff(i,z-x[i],0)@C
  maxdiff=max(maxdiff,abs(a-ref),abs(b-pchip(z)))
  low,high=sorted(y[i:i+2]);assert low-1e-10<=b<=high+1e-10
  largest=max(largest,a-high,low-a)
assert maxdiff<1e-10 and largest>.79
print('dense coefficient oracle',count,'max difference',maxdiff,'largest natural overshoot',largest)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True); e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri());pg.locator('#sel').select_option('1');assert pg.locator('#csv').is_disabled() and pg.locator('#plot').inner_html()=='';pg.locator('#run').click();assert '7.9590e-1' in pg.locator('#metrics').inner_text() or '7.959' in pg.locator('#metrics').inner_text();assert not pg.locator('#csv').is_disabled();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not e;pg.close()
 b.close()
print('PASS native dual width, stale + nonuniform overshoot, exact SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

from pathlib import Path
import json,hashlib,os,sys,math
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]);sha=hashlib.sha256((root/'index.html').read_bytes()).hexdigest()
cases=json.loads((root/'evidence/raw.json').read_text())
def area(p):return .5*sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))
def cut(p):return [tuple((1-t)*x+t*y for x,y in zip(a,b)) for a,b in zip(p,p[1:]+p[:1]) for t in (.25,.75)]
# independent target via signed polygon-area removed triangles: successive removed areas ratio 1/4.
for c in cases:
 p=c['p'];a0=area(p);a1=area(cut(p));lim=a0+(a1-a0)*4/3
 for r in c['rows']:
  assert len(p)==r['vertices']
  assert abs(abs(area(p))-r['area'])<2e-12
  assert abs(abs(lim)-r['target'])<2e-12
  assert abs(abs(abs(area(p))-abs(lim))-r['err'])<2e-12
  assert abs(max(r['gap1'],r['gap2'])-r['gap'])<2e-12
  p=cut(p)
print('sha',sha,'56 signed-area/vertex recurrence and geometric limit checks PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':820},offline=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto((root/'index.html').as_uri())
  for i,n in [(0,5),(3,2),(7,6)]:
   q.select_option('#case',str(i));q.select_option('#iter',str(n));r=cases[i]['rows'][n];t=q.locator('#metrics').inner_text()
   assert '顶点 '+str(r['vertices']) in t and f"{r['target']:.8f}" in t and f"{r['area']:.8f}" in t,t
   assert q.locator('svg polygon').count()==3 and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close();print(w,'actual distinct case/iteration live area and vertices PASS')
 b.close()

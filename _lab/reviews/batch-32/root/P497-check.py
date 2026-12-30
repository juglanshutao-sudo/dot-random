from pathlib import Path
import json,hashlib,os,sys,math
from scipy.special import jn_zeros,jv
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest();data=json.loads((r/'evidence/experiment.json').read_text())['data'];roots={m:jn_zeros(m,6) for m in range(6)};error=[]
for row in data:
 m,n=row['m'],row['n'];expected=roots[m][n-1];z=row['root'];error.append(abs(z-expected)/expected);assert error[-1]<2e-14
 assert abs(jv(m,z))<1e-13 and row['bracket'][0]<=expected<=row['bracket'][1]
 beta=(n+m/2-.25)*math.pi;corr=beta-(4*m*m-1)/(8*beta)
 assert abs(row['errBeta']-abs(beta-expected)/expected)<1e-14 and abs(row['errCorr']-abs(corr-expected)/expected)<1e-14
 assert all(abs(x-y/expected)<1e-13 for x,y in zip(row['nodes'],roots[m][:n-1])) and len(row['nodes'])==n-1
print('sha',sha,'scipy independent',len(data),'roots, asymptotics, radial node checks max relative error',max(error))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':820},offline=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto((r/'index.html').as_uri())
  for m,n in [(0,1),(3,4),(5,6)]:
   q.locator('#m').fill(str(m));q.locator('#n').fill(str(n));assert q.locator('#metrics b').count()==0
   q.locator('#solve').click();a=q.locator('#metrics b');assert abs(float(a.nth(0).inner_text())-roots[m][n-1])<1e-6
   assert int(a.nth(3).inner_text())==n-1 and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close();print(w,'actual offline roots/node count and stale state PASS')
 b.close()

from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys,json,csv
r=Path(sys.argv[1]).resolve();data=json.loads((r/'evidence/experiment.json').read_text())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True,accept_downloads=True);p=c.new_page();errs=[];requests=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda e:requests.append(e.url));p.goto((r/'index.html').as_uri())
  for i in [1,17,18,22,40]:
   p.locator('#case').select_option(str(i));v=data[i-1]
   for panel,method in [('#em','ear'),('#fm','fan')]:
    stats=p.locator(panel+' [data-k]').evaluate_all('es=>Object.fromEntries(es.map(e=>[e.dataset.k,+e.textContent]))')
    assert stats==v[method],(i,method,stats,v[method])
  with p.expect_download() as d:p.locator('#export').click()
  assert Path(d.value.path()).read_text().strip()==(r/'evidence/experiment.csv').read_text().strip()
  assert not errs and all(x.startswith(('file:','data:','blob:')) for x in requests) and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close();print(width,'5 convex/concave anchors incl17, all displayed metrics + exact full CSV PASS')
 b.close()

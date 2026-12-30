from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
r=Path(sys.argv[1]).resolve()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True);p=c.new_page();errs=[];requests=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda e:requests.append(e.url));p.goto((r/'index.html').as_uri())
  p.locator('#func').select_option('runge');p.locator('#n').fill('4');assert p.locator('#result tr').count()==0;p.locator('#solve').click()
  a,bv=[float(x.locator('td').nth(1).inner_text()) for x in p.locator('#result tr').all()]
  assert abs(a-.43835664)<1e-5 and abs(bv-.45998052)<1e-5 and a<bv
  p.locator('#n').fill('32');p.locator('#solve').click();a,bv=[float(x.locator('td').nth(1).inner_text()) for x in p.locator('#result tr').all()];assert a>5000 and bv<.002
  p.locator('#n').fill('');p.locator('#solve').click();assert p.locator('#result tr').count()==0 and p.locator('#curves polyline').count()==0
  assert not errs and all(x.startswith(('file:','data:','blob:')) for x in requests);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close();print(width,'actual UI runge n4 counterexample, n32, blank and stale clear PASS')
 b.close()

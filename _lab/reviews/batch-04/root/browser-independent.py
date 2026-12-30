from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os
p=Path(sys.argv[1]); pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  if pid=='P49':
   q.locator('#data').fill('2,1\n2,3\n2,5');q.locator('#fit').click();assert q.locator('#download').is_disabled();q.locator('#data').fill('0,2\n1,3.5\n2,5\n3,6.5\n4,100');q.locator('#fit').click();assert '1.5' in q.locator('#coeff').inner_text() and not q.locator('#download').is_disabled();assert q.locator('#metrics').inner_text().count('未定义')==2
  if pid=='P61':
   q.locator('#seq').fill('1 2 1 2 3');q.locator('#cap').fill('2');q.locator('#run').click();assert q.locator('#summary').inner_text() and '3' in q.locator('#summary').inner_text();q.locator('#cap').fill('0');q.locator('#run').click();assert q.locator('#error').inner_text() and not q.locator('#summary').inner_text()
  if pid=='P55':
   q.locator('#witness').click();assert q.evaluate('current.rdpSample<=current.e && current.rdpFine>current.e');q.locator('#seed').fill('');q.locator('#run').click();assert not q.locator('#a svg').count();q.locator('#seed').fill('4294967295');q.locator('#run').click();assert q.locator('#a svg').count()==1
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

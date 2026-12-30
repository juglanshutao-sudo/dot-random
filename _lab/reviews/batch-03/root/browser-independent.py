from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os
p=Path(sys.argv[1]); pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True)
  q=c.new_page(); errs=[]; urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  if pid=='P33':
   q.locator('#h').fill('0');assert q.locator('#download').is_disabled();q.locator('#run').click();assert q.locator('#metrics tr').count()==0;q.locator('#h').fill('.1');q.locator('#run').click();assert q.locator('#metrics tr').count()==3
  if pid=='P45':
   q.locator('#n').fill('3');q.locator('#edges').fill('0 1 2\n1 2 3\n0 2 1\n1 0 9\n2 1 1');q.locator('#run').click();assert '证书通过' in q.locator('#cert').inner_text();q.locator('#edges').fill('0 0 1');q.locator('#run').click();assert q.locator('#cert').inner_text()==''
  if pid=='P46':
   q.locator('#key').fill('🧪-测试-duplicate');q.locator('#insert').click();assert '真实命中' in q.locator('#lookup').inner_text();q.locator('#insert').click();assert '真实命中' in q.locator('#lookup').inner_text();q.locator('#k').fill('17');q.locator('#run').click();assert q.locator('#metrics').inner_text()=='' and q.locator('#error').inner_text()
  if pid=='P39':
   q.locator('#witness').click();assert q.locator('#gen').inner_text()=='60' and q.locator('#live').inner_text()=='37 / 576';q.locator('#reset').click();q.locator('#next').click();assert q.locator('#gen').inner_text()=='1';
  if pid=='P48':
   q.locator('#items').fill('2 3\n3 4\n4 10');q.locator('#capacity').fill('5');q.locator('#run').click();assert '10' in q.locator('#metrics').inner_text();q.locator('#capacity').fill('5.5');q.locator('#run').click();assert q.locator('#err').inner_text() and not q.locator('#metrics').inner_text()
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline, independent controls, no errors or page overflow PASS')
 b.close()

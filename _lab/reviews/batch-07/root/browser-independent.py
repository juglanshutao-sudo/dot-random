from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os
p=Path(sys.argv[1]);pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),q.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  if pid=='P97':
   q.locator('#angle').fill('0');q.locator('#dt').fill('0.2');q.locator('#T').fill('0.33');q.locator('#run').click();assert '2 个时间步' in q.locator('#status').inner_text();assert q.locator('#result').inner_text().count('未定义')==3
   q.locator('#angle').fill('140');q.locator('#dt').fill('0.1');q.locator('#T').fill('80');q.locator('#run').click();assert '800 个时间步' in q.locator('#status').inner_text();assert q.locator('#download').is_enabled()
   with q.expect_download() as d:q.locator('#download').click()
   assert len(Path(d.value.path()).read_text().splitlines())==2404
   q.locator('#T').fill('');q.locator('#run').click();assert q.locator('#download').is_disabled() and not q.locator('#result').inner_text()
  if pid=='P109':
   q.locator('#f').select_option('cusp');q.locator('#n').fill('128');q.locator('#run').click();assert '129' in q.locator('#metrics').inner_text();assert q.locator('#table tbody tr').count()==9;assert '2.500' in q.locator('#table').inner_text()
   q.locator('#f').select_option('square');q.locator('#n').fill('2');q.locator('#run').click();assert '3.3333333e-1' in q.locator('#metrics').inner_text()
   q.locator('#n').fill('3');q.locator('#run').click();assert q.locator('#err').inner_text() and not q.locator('#metrics').inner_text()
  if pid=='P103':
   q.locator('#seed').fill('0');q.locator('#run').click();assert '种子 0' in q.locator('#status').inner_text()
   q.locator('#axis').select_option('y');assert q.locator('#seam tr').count()==3
   q.locator('#bench').click();assert q.locator('#result tr').count()==3 and '864' in q.locator('#result').inner_text()
   with q.expect_download() as d:q.locator('#csv').click()
   assert len(Path(d.value.path()).read_text().splitlines())==2593
   q.locator('#seed').fill('');q.locator('#run').click();assert '上次有效种子 0' in q.locator('#status').inner_text()
  if pid=='P110':
   q.locator('#n').fill('1');q.locator('#seed').fill('0');q.locator('#type').select_option('ties');q.locator('#run').click();assert '是 / 1次出队' in q.locator('#verify').inner_text();assert q.locator('#table tbody tr').count()==1
   q.locator('#step').fill('1');assert '队列大小 1' in q.locator('#op').inner_text() and '0次出队' in q.locator('#verify').inner_text()
   q.locator('#n').fill('300');q.locator('#run').click();assert '是' in q.locator('#verify').inner_text()
   q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#err').inner_text() and q.locator('#step').is_disabled()
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

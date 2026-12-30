from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os
p=Path(sys.argv[1]);pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),q.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  if pid=='P93':
   q.locator('#text').fill('😀😀😀😀');q.locator('#pattern').fill('😀😀');q.locator('#run').click();assert q.locator('#positions').inner_text()=='0, 1, 2';assert q.locator('#marked .hit').count()==4
   q.locator('#text').fill('');q.locator('#run').click();assert q.locator('#positions').inner_text()=='无匹配';q.locator('#pattern').fill('');q.locator('#run').click();assert q.locator('#err').inner_text() and not q.locator('#metrics').inner_text()
  if pid=='P81':
   q.locator('#N').fill('64');q.locator('#r').fill('0.8');q.locator('#T').fill('0.1');q.locator('#eps').fill('0.01');q.locator('#run').click()
   assert '放大模态' in q.locator('#status').inner_text();assert 'Infinity' not in q.locator('#stats').inner_text() and 'NaN' not in q.locator('#stats').inner_text();assert q.locator('#download').is_enabled()
   q.locator('#N').fill('');q.locator('#run').click();assert q.locator('#download').is_disabled() and not q.locator('#stats').inner_text()
  if pid=='P94':
   q.locator('#n').fill('64');q.locator('#seed').fill('0');q.locator('#type').select_option('line');q.locator('#generate').click();q.locator('#x').fill('0');q.locator('#y').fill('100');q.locator('#query').click()
   assert '是' in q.locator('#metrics').inner_text() and '/ 64' in q.locator('#metrics').inner_text()
   q.locator('#x').fill('');q.locator('#query').click();assert q.locator('#err').inner_text() and not q.locator('#metrics').inner_text()
  if pid=='P87':
   q.locator('#seed').fill('0');q.locator('#kind').select_option('1');q.locator('#run').click();assert '种子 0' in q.locator('#status').inner_text()
   q.locator('#bench').click();assert '32 组' in q.locator('#result').inner_text();assert q.locator('#csv').is_enabled()
   with q.expect_download() as d:q.locator('#csv').click()
   assert len(Path(d.value.path()).read_text().splitlines())==33
   q.locator('#seed').fill('');q.locator('#run').click();assert '上次图像保留' in q.locator('#status').inner_text()
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
r=Path(sys.argv[1]).resolve()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);p=c.new_page();err=[];requests=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda e:requests.append(e.url));p.goto((r/'index.html').as_uri())
  p.locator('#N').select_option('8');p.locator('#initial').select_option('checker');p.locator('#tol').select_option('0.0001');p.locator('#cap').fill('1')
  assert '待重算' in p.locator('#status').inner_text() and p.locator('#result tr').count()==0 and p.locator('#j rect').count()==0
  p.locator('#solve').click()
  assert '未收敛' in p.locator('#status').inner_text()
  for x in p.locator('#result tr').all():
   assert int(x.locator('td').nth(1).inner_text())==1 and int(x.locator('td').nth(2).inner_text())==49
  p.locator('#cap').fill('50000');assert p.locator('#result tr').count()==0;p.locator('#solve').click();assert '两法均达到阈值' in p.locator('#status').inner_text()
  assert p.locator('#j rect').count()==81 and p.locator('#g rect').count()==81
  assert not err and all(x.startswith(('file:','data:','blob:')) for x in requests) and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close();print(width,'independent cap/initial/reset, nonconvergence and work counts, stale clear, real offline PASS')
 b.close()

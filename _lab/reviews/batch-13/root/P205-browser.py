from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
r=Path(sys.argv[1]).resolve()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True);p=c.new_page();errs=[];requests=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda e:requests.append(e.url));p.goto((r/'index.html').as_uri())
  p.locator('#n').fill('3');p.locator('#ops').fill('+ 0 1\n? 0 2\n+ 1 2\n? 0 2\n- 1 0\n? 0 2\n? 2 2')
  assert p.locator('#answers tr').count()==0;p.locator('#run').click()
  rows=p.locator('#answers tr').all();assert [x.locator('td').nth(2).inner_text() for x in rows[1:]]==['不连通','连通','不连通','连通']
  assert '[0,4)' in p.locator('#intervals').inner_text() and '[2,7)' in p.locator('#intervals').inner_text()
  p.locator('#ops').fill('+ 0 1\n+ 1 0');p.locator('#run').click();assert '重复' in p.locator('#err').inner_text() and p.locator('#answers tr').count()==0
  p.locator('#ops').fill('');p.locator('#run').click();assert '全部 0 次查询一致：是' in p.locator('#check').inner_text()
  assert not errs and all(x.startswith(('file:','data:','blob:')) for x in requests) and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close();print(width,'real UI add/delete reversed edge, self-query, duplicate rejection, empty and stale PASS')
 b.close()

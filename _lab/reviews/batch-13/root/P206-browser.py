from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
r=Path(sys.argv[1]).resolve()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True);p=c.new_page();errs=[];requests=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda e:requests.append(e.url));p.goto((r/'index.html').as_uri())
  p.locator('#n').fill('0');p.locator('#seed').fill('0');p.locator('#p').select_option('4');p.locator('#type').select_option('unique');assert p.locator('#metrics b').count()==0
  p.locator('#run').click();v=p.locator('#metrics b').all_inner_texts();assert v[0]=='0' and v[1]=='0.00' and v[2]=='无定义' and v[-1]=='16'
  p.locator('#n').fill('128');p.locator('#run').click();v=p.locator('#metrics b').all_inner_texts();assert v[0]=='128' and v[1]=='138.70'
  assert p.locator('#registers .reg').count()==16
  p.locator('#n').fill('-1');p.locator('#run').click();assert p.locator('#err').inner_text() and p.locator('#metrics b').count()==0
  assert not errs and all(x.startswith(('file:','data:','blob:')) for x in requests) and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close();print(width,'zero n, seed 0, exact published example, invalid/stale, offline PASS')
 b.close()

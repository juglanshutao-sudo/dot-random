from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert 'valueMissing = true' in q.locator('#flags').inner_text()
 for v,flag in [('3','stepMismatch'),('-1','rangeUnderflow'),('12','rangeOverflow'),('4','valid')]:
  q.locator('#value').fill(v);assert flag+' = true' in q.locator('#flags').inner_text()
 q.locator('#type').select_option('email');assert q.locator('#value').count()==0;q.locator('#apply').click();q.locator('#value').fill('not-an-email');assert 'typeMismatch = true' in q.locator('#flags').inner_text()
 q.locator('#type').select_option('text');q.locator('#pattern').select_option('digits');q.locator('#apply').click();q.locator('#value').fill('12');assert 'patternMismatch = true' in q.locator('#flags').inner_text();q.locator('#value').fill('123');assert 'valid = true' in q.locator('#flags').inner_text()
 q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#value').fill('x'*6000);assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
 q.locator('#value').fill('12');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS actual ValidityState required/type/pattern/range/step, no submit, long input both widths, offline');b.close()

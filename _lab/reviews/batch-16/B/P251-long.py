from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)))
  q.goto(Path('index.html').resolve().as_uri())
  for sign,mode in [('', 'away'),('-', 'even'),('-','floor')]:
   q.locator('#source').fill(sign+'9'*30+'.'+'9'*30);q.locator('#places').fill('10');q.locator('#mode').select_option(mode);q.locator('#run').click()
   assert q.locator('#result').is_visible()
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for k in ['exact','approx','scaled','status']:
    assert q.locator('#'+k).evaluate('e=>e.scrollWidth<=e.clientWidth+1'),(w,k)
  assert not err
  q.close()
 b.close()
print('PASS 3 maximum decimal input strings × dual widths, all output/status local widths')

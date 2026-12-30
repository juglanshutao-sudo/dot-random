import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto(Path('index.html').resolve().as_uri())
  q.locator('#type').select_option('reducible');q.locator('#start').fill('0.9999999999,0.0000000001,0');q.locator('#steps').fill('1000');q.locator('#run').click()
  assert q.locator('#table tr').count()==1002
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  assert q.locator('#plot').evaluate("""s=>{let b=s.getBBox(),v=s.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1}""")
  q.close()
 b.close()
print('PASS Markov 1000 steps and long probability, both widths SVG bbox')

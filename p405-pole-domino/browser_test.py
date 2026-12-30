import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
levels=json.loads(Path('levels.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  for i,l in enumerate(levels):
   page.select_option('#level',str(i))
   page.locator('[data-cell="0"]').click();page.click('#undo');assert '0 块' in page.locator('#status').inner_text()
   for (x,y),v in zip(l['pairs'],l['sol']):
    for z in range({0:0,1:1,-1:2}[v]):page.locator(f'[data-cell="{x}"]').click()
   assert page.locator('#status').inner_text().startswith('完成')
   page.click('#reset');page.click('#hint');assert '0 块' not in page.locator('#status').inner_text()
  assert not errors and page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);page.close();print(w,'four solved via UI, undo/reset/hint passed')
 b.close()

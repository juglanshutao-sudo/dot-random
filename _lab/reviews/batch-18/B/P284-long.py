from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto(Path('index.html').resolve().as_uri())
  paths=['/'.join(['a'*200]*29+[str(i).zfill(2)+'b'*194+'.txt']) for i in range(16)]
  q.locator('#rules').fill('\n'.join(['p'+str(i) for i in range(99)]+['*.txt']));q.locator('#paths').fill('\n'.join(paths));q.locator('#run').click()
  assert '候选 16 · 忽略 16' in q.locator('#summary').inner_text() and q.locator('#rows .row').count()==16
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#rows .row').evaluate_all('es=>es.every(e=>e.scrollWidth<=e.clientWidth+1)') and not err
  q.close()
 b.close()
print('PASS 100 rules and 16x30x200 segment paths near100k legal input, local and doc widths')

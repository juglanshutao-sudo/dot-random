from pathlib import Path
import sys,os,json,subprocess
from playwright.sync_api import sync_playwright
from importlib.machinery import SourceFileLoader
p=Path(sys.argv[1]).resolve()
m=SourceFileLoader('p54',str(Path(__file__).with_name('P54-independent.py'))).load_module()
g=m.levels()[0]['g'];a=m.independent(g)[0]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  assert pg.locator('.given').count()==sum(v>=0 for row in g for v in row)
  r,c=next((r,c) for r,row in enumerate(g) for c,v in enumerate(row) if v<0)
  wrong=1-a[r][c]
  pg.locator(f'[data-mode="{wrong}"]').click()
  pg.locator(f'[data-r="{r}"][data-c="{c}"]').click()
  pg.locator('#hint').click();assert '无法完成' in pg.locator('#msg').inner_text()
  pg.locator('#undo').click()
  for value in (0,1):
   pg.locator(f'[data-mode="{value}"]').click()
   for r,row in enumerate(g):
    for c,v in enumerate(row):
     if v<0 and a[r][c]==value:pg.locator(f'[data-r="{r}"][data-c="{c}"]').click()
  assert pg.locator('#status').inner_text()=='已完成'
  pg.locator('#undo').click();assert pg.locator('#remaining').inner_text()=='1'
  pg.locator('#hint').click();assert pg.locator('#status').inner_text()=='已完成'
  pg.locator('#next').click();assert pg.locator('#status').inner_text()=='进行中'
  pg.locator('#level').select_option('3');assert pg.locator('.tile').count()==64
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: unique solution independently solved first puzzle via manual clicks, wrong clue/blocked hint, undo, next level, no horizontal overflow/requests/errors')
  pg.close()
 b.close()

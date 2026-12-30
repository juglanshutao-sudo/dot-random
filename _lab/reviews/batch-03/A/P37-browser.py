from pathlib import Path
import sys,os,json,subprocess
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
puzzles=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require(process.argv[1]).puzzles))',str(p/'core.js')],text=True))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h});errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r: net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  # Contradiction: fill all first row of 5x5; then request independent hint
  for c in range(5):pg.locator(f'[data-r="0"][data-c="{c}"]').click()
  assert pg.locator('.clue.bad').count()>0
  pg.locator('#hint').click();assert '矛盾' in pg.locator('#message').inner_text()
  pg.locator('#restart').click();assert pg.locator('.tile.t-1').count()==25
  # Manually play through all exact cells of first level, not solver hints.
  target=puzzles[0]['bits']
  for mode in [1,0]:
   pg.locator(f'[data-mode="{mode}"]').click()
   for r,row in enumerate(target):
    for c,v in enumerate(row):
     if int(v)==mode:pg.locator(f'[data-r="{r}"][data-c="{c}"]').click()
  assert pg.locator('#status').inner_text()=='已完成'
  pg.locator('#undo').click();assert pg.locator('#status').inner_text()=='未完成'
  pg.locator('#hint').click();assert pg.locator('#status').inner_text()=='已完成'
  pg.locator('#next').click();assert pg.locator('.tile').count()==36
  assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: manual completion, deliberate contradiction, refused hint, undo, next level, no network or page errors PASS')
  pg.close()
 b.close()

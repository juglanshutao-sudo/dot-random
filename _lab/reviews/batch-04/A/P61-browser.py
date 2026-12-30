from pathlib import Path
import os,sys,json
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  pg.locator('#seq').fill('1 2 1 3 1');pg.locator('#cap').fill('2')
  assert pg.locator('#summary').inner_text()=='';pg.locator('#run').click()
  assert pg.locator('#summary b').all_inner_texts()==['4','3','3']
  for i in range(3):pg.locator('#next').click()
  assert pg.locator('#stepLabel').inner_text()=='4'
  blocks=pg.locator('#frames h3').all_inner_texts()
  assert '换出 1' in blocks[0] and '换出 2' in blocks[1]
  pg.locator('#prev').click();assert pg.locator('#stepLabel').inner_text()=='3'
  pg.locator('#belady').click();assert pg.locator('#summary b').first.inner_text()=='9'
  pg.locator('#cap').fill('4');pg.locator('#run').click();assert pg.locator('#summary b').first.inner_text()=='10'
  assert '3→4' in pg.locator('#anomaly').inner_text()
  pg.locator('#seq').fill('');pg.locator('#run').click()
  assert pg.locator('#summary b').all_inner_texts()==['0','0','0']
  assert pg.locator('#next').is_disabled()
  pg.locator('#cap').fill('0');pg.locator('#run').click();assert pg.locator('#summary').inner_text()=='' and pg.locator('#error').inner_text()
  pg.locator('#belady').click()
  with pg.expect_download() as d:pg.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads((p/'evidence/experiment.json').read_text())
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: independent FIFO/LRU wrong-replacement trace 4 vs3, backward frame, Belady9→10, empty sequence, invalid cap, exact archive export; no network/errors/layout overflow')
  pg.close()
 b.close()

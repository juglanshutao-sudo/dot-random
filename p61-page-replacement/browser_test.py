from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri());assert '3→4' in p.locator('#anomaly').inner_text()
  p.locator('#next').click();assert p.locator('#stepLabel').inner_text()=='2'
  p.locator('#cap').fill('4');assert p.locator('#summary').inner_text()=='';p.locator('#run').click();assert '10' in p.locator('#summary').inner_text()
  p.locator('#seq').fill('bad');p.locator('#run').click();assert p.locator('#error').inner_text()
  p.locator('#gen').click();assert '180' in p.locator('#seq').input_value() or len(p.locator('#seq').input_value().split())==180
  p.locator('#belady').click()
  with p.expect_download() as d:p.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads(Path('evidence/experiment.json').read_text())
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1') and not errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()

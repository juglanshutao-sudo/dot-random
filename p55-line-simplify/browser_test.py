import os,csv,json,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1180,'height':950},accept_downloads=True);errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 assert x.locator('#a svg').count()==1 and x.locator('#b svg').count()==1
 x.locator('#witness').click();assert x.evaluate('current.rdpSample<=current.e && current.rdpFine>current.e');x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 x.locator('#seed').fill('');assert not x.locator('#a svg').count();x.locator('#run').click();assert '必须' in x.locator('#inspect').inner_text();x.locator('#seed').fill('0');x.locator('#run').click();assert x.evaluate('current.seed===0')
 x.locator('#bench').click()
 with x.expect_download() as d:x.locator('#export').click()
 f=p/'evidence/benchmark.csv';d.value.save_as(f);data=list(csv.DictReader(f.open()));r=json.loads((p/'evidence/experiment.json').read_text())['rows'];assert len(data)==len(r)==256
 for v,y in zip(data,r):
  assert int(v['rdp'])==y['rdp'] and math.isclose(float(v['rdpFine']),y['rdpFine'],rel_tol=1e-12)
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS paired curves, fine-grid witness, invalidation, explicit seed zero, actual 256-row CSV equals Node, mobile')

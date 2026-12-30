import os,csv,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True);errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 assert x.locator('.barrow').count()==12
 x.locator('#witness').click();assert x.locator('#gen').inner_text()=='60' and x.locator('#live').inner_text()=='37 / 576'
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 x.locator('#reset').click();x.locator('#next').click();assert x.locator('#gen').inner_text()=='1'
 x.locator('#seed').fill('');assert x.locator('#next').is_disabled() and x.locator('#play').is_disabled();assert x.locator('#gen').inner_text()=='1';x.locator('#seed').fill('0');assert x.locator('#next').is_enabled() and x.locator('#gen').inner_text()=='0'
 x.locator('#run').click()
 with x.expect_download() as d:x.locator('#download').click()
 f=p/'evidence/benchmark.csv';d.value.save_as(f);r=list(csv.DictReader(f.open()));assert len(r)==192
 reference=json.loads((p/'evidence/experiment.json').read_text());assert len(reference['rows'])==192
 for v,y in zip(r,reference['rows']):
  assert int(v['final'])==y['final'] and int(v['initial'])==y['initial']
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS 192-row browser CSV agrees with Node data, witness, step, reset and mobile layout')

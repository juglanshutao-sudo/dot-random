import os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];x.on('pageerror',lambda e:err.append(str(e)));x.goto((p/'index.html').as_uri())
 x.locator('#bench').click();assert '144 对' in x.locator('#result').inner_text()
 expected=json.loads((p/'evidence/experiment.json').read_text())
 assert x.evaluate('summary')==expected['summary']
 with x.expect_download() as dl:x.locator('#export').click()
 dl.value.save_as(p/'evidence/experiment.csv')
 data=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(data)==144
 for a,e in zip(data,expected['rows']):
  assert all(abs(float(a[k])-e[k])<1e-7 for k in e)
 if expected['summary']['counter']:x.locator('#counter').click()
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 x.locator('#seed').fill('');x.locator('#run').click();assert '合法' in x.locator('#message').inner_text()
 x.locator('#seed').fill('0');x.locator('#run').click();assert '种子 0' in x.locator('#message').inner_text()
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err,err;b.close()
 print('PASS 144 paired runs and every CSV value, blank/zero seed, mobile')

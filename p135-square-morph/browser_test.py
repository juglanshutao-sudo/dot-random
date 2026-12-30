import os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());x.locator('#pad').select_option('1');x.locator('#op').select_option('erode');assert '差异 0' in x.locator('#metric').inner_text()
 x.locator('#bench').click();expected=json.loads((p/'evidence/experiment.json').read_text());assert x.evaluate('summary')==expected['summary']
 with x.expect_download() as dl:x.locator('#csv').click()
 dl.value.save_as(p/'evidence/experiment.csv');data=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(data)==288
 for a,e in zip(data,expected['rows']):assert all(a[k]==v if isinstance(v,str) else float(a[k])==v for k,v in e.items())
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True);x.locator('#seed').fill('');x.locator('#run').click();assert '无效' in x.locator('#status').inner_text();x.locator('#seed').fill('0');x.locator('#run').click();assert '种子 0' in x.locator('#status').inner_text()
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS 288 rows CSV every value, UI pad/op/zero seed, mobile offline')

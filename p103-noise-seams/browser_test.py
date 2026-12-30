import os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());x.locator('#axis').select_option('y');assert x.locator('#seam tr').count()==3
 x.locator('#bench').click();expected=json.loads((p/'evidence/experiment.json').read_text());assert x.evaluate('summarize(rows)')==expected['summary']
 with x.expect_download() as dl:x.locator('#csv').click()
 dl.value.save_as(p/'evidence/experiment.csv')
 data=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(data)==2592
 for a,e in zip(data,expected['rows']):assert all((a[k]==v if isinstance(v,str) else abs(float(a[k])-v)<1e-8) for k,v in e.items())
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True);x.locator('#seed').fill('');x.locator('#run').click();assert '无效' in x.locator('#status').inner_text();x.locator('#seed').fill('0');x.locator('#run').click();assert '种子 0' in x.locator('#status').inner_text()
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS 2592 raw rows and every parsed CSV value, seam UI, mobile offline')

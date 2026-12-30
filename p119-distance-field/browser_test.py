import os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());x.locator('#metric').select_option('oct');assert '低估 0' in x.locator('#metrics').inner_text()
 x.locator('#bench').click();expected=json.loads((p/'evidence/experiment.json').read_text());assert x.evaluate('summary')==expected['summary']
 for id,name in [('csv','summary'),('pixels','pixels')]:
  with x.expect_download() as dl:x.locator('#'+id).click()
  dl.value.save_as(p/f'evidence/{name}.csv')
 rows=list(csv.DictReader((p/'evidence/summary.csv').open()));assert len(rows)==36
 for a,e in zip(rows,expected['rows']):assert all(abs(float(a[k])-v)<1e-9 for k,v in e.items())
 data=list(csv.DictReader((p/'evidence/pixels.csv').open()));assert len(data)==20736
 for q in data:
  if int(q['source']):assert float(q['exact'])==float(q['c34'])==float(q['octile'])==0
  assert float(q['octile'])>=float(q['exact'])-1e-9
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True);x.locator('#seed').fill('');x.locator('#run').click();assert '无效' in x.locator('#status').inner_text();x.locator('#seed').fill('0');x.locator('#run').click();assert '种子 0' in x.locator('#status').inner_text()
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS 36 summary rows, 20736 pixel records, source zeros, octile bound, zero seed, mobile offline')

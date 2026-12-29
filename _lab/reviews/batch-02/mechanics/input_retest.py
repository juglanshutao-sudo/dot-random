import os
from pathlib import Path
import json,hashlib,csv,io
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4]
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 for kind,slug,action,export in [('P23','p23-rectangle-packing','bench','exportExperiment'),('P27','p27-contrast-lab','experiment','exportExperiment')]:
  p=root/slug;page=b.new_page(accept_downloads=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((p/'index.html').as_uri());page.click('#'+action);assert page.locator('#'+export).is_enabled()
  for v in ('','0.25'):
   page.locator('#seed').fill(v);page.click('#'+action);assert page.locator('#'+export).is_disabled()
   if kind=='P23':
    page.click('#run');assert page.locator('#csv').is_disabled() and page.locator('#plots').inner_html()==''
   else:assert '不能为空' in page.locator('#experimentResult').inner_text() or '整数' in page.locator('#experimentResult').inner_text() or '种子' in page.locator('#experimentResult').inner_text()
  page.locator('#seed').fill('0')
  if kind=='P23':page.click('#run');assert page.locator('#csv').is_enabled()
  page.click('#'+action);assert page.locator('#'+export).is_enabled()
  with page.expect_download() as dl:page.click('#'+export)
  t=Path(dl.value.path()).read_text()
  if kind=='P23':
   rows=list(csv.DictReader(io.StringIO(t)));assert len(rows)==60 and int(rows[0]['seed'])==0
  else:
   data=json.loads(t);assert data['seed']==0 and len(data['rows'])==160
  assert not err,err
  print(json.dumps({'project':kind,'sha':hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),'empty_and_fractional_seed_rejected':True,'explicit_zero_seed_export':True,'rows':60 if kind=='P23' else 160,'pageErrors':err}))
 b.close()

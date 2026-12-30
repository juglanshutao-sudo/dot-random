from pathlib import Path
import sys,os,json,csv,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
rows=json.loads((p/'evidence/experiment.json').read_text())['rows']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  pg.locator('#witness').click()
  witness=next(x for x in rows if x['rdpFine']>x['e']+1e-9)
  assert pg.locator('#seed').input_value()==str(witness['seed'])
  assert float(pg.locator('#tol').input_value())==witness['e']
  a=pg.locator('#metrics tr').nth(1).locator('td').all_inner_texts()
  assert int(a[1])==witness['rdp'] and abs(float(a[2])-witness['rdpSample'])<.00051
  assert abs(float(a[3])-witness['rdpFine'])<.00051
  assert len(pg.locator('#a polyline').nth(1).get_attribute('points').split())==witness['rdp']
  assert len(pg.locator('#b polyline').nth(1).get_attribute('points').split())==witness['radial']
  pg.locator('#tol').fill('');assert pg.locator('#a svg').count()==0
  pg.locator('#run').click();assert '阈值' in pg.locator('#inspect').inner_text() and pg.locator('#metrics tr').count()==0
  pg.locator('#tol').fill('0');pg.locator('#seed').fill('0');pg.locator('#kind').select_option('wave');pg.locator('#sampling').select_option('uniform');pg.locator('#run').click()
  assert pg.locator('#a svg').count()==1 and 'seed 0' in pg.locator('#inspect').inner_text()
  assert len(pg.locator('#b polyline').nth(1).get_attribute('points').split())==101
  with pg.expect_download() as d:pg.locator('#export').click()
  actual=list(csv.DictReader(Path(d.value.path()).read_text().splitlines()))
  assert len(actual)==len(rows)==256
  for x,y in zip(actual,rows):
   for k,v in y.items():
    if isinstance(v,(int,float)):assert abs(float(x[k])-v)<1e-11
    else:assert x[k]==v
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: actual SVG retained point counts and fine-grid witness, blank tol invalidates, legal zeros & radial101, CSV256 all fields, no overflow/network/errors')
  pg.close()
 b.close()

from pathlib import Path
import os,sys,json,csv
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
ref=json.loads((p/'evidence/experiment.json').read_text())['rows']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(360,800),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  pg.locator('#rule').select_option('0');pg.locator('#seed').fill('0')
  pg.locator('#density').focus();pg.locator('#density').press('Home')
  assert pg.locator('#live').inner_text()=='0 / 576'
  # Vertical blinker wrapping top/bottom edge. Independently chosen by click, not model.
  box=pg.locator('#grid').bounding_box()
  def click(r,c):
   pg.locator('#grid').click(position={'x':(c+.5)*box['width']/24,'y':(r+.5)*box['height']/24})
  for r in [23,0,1]:click(r,12)
  assert pg.locator('#live').inner_text()=='3 / 576'
  pg.locator('#next').click();assert pg.locator('#gen').inner_text()=='1' and pg.locator('#live').inner_text()=='3 / 576'
  # After one step blinker horizontal at row 0. Click a predicted active cell removes one.
  click(0,11);assert pg.locator('#live').inner_text()=='2 / 576'
  pg.locator('#seed').fill('')
  click(1,1);assert pg.locator('#live').inner_text()=='2 / 576'
  assert pg.locator('#next').is_disabled() and pg.locator('#play').is_disabled()
  pg.locator('#witness').click();assert pg.locator('#gen').inner_text()=='60' and pg.locator('#live').inner_text()=='37 / 576'
  with pg.expect_download() as d:pg.locator('#download').click()
  rows=list(csv.DictReader(Path(d.value.path()).read_text().splitlines()))
  assert len(rows)==len(ref)==192
  for a,z in zip(rows,ref):
   for k,v in z.items():
    assert a[k]==('' if v is None else str(v)),(a,z,k)
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),pg.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  assert not errs and not net,(errs,net)
  print(w,'px: manually edited wrapping blinker, expected neighbor cell toggle, invalid seed freezes edit, witness replay, 192 rows export, no overflow/network/errors')
  pg.close()
 b.close()

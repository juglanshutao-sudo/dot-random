from pathlib import Path
import sys,os,csv,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  for k,v in {'w':'2','z':'1','x0':'1','v0':'0','T':'1','h':'.3'}.items(): pg.locator('#'+k).fill(v)
  assert pg.locator('#download').is_disabled()
  pg.locator('#run').click()
  assert '临界' in pg.locator('#status').inner_text()
  with pg.expect_download() as d:pg.locator('#download').click()
  rows=list(csv.DictReader(Path(d.value.path()).read_text().splitlines()));assert len(rows)==5
  assert abs(float(rows[-1]['t_s'])-1)<1e-12 and abs(float(rows[-1]['exact_x_m'])-3*math.exp(-2))<1e-12
  for k in ['x0','v0']:pg.locator('#'+k).fill('0')
  pg.locator('#run').click()
  assert '—' in pg.locator('#metrics').inner_text()
  pg.locator('#z').fill('');assert pg.locator('#download').is_disabled();pg.locator('#run').click();assert pg.locator('#download').is_disabled()
  assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: critical damping, last short step+CSV analytic, zero energy, blank rejection, viewport/no external traffic PASS')
  pg.close()
 b.close()

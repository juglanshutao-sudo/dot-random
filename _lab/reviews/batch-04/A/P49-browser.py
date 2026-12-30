from pathlib import Path
import os,sys,csv,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  assert '144/144' in pg.locator('#report').inner_text()
  pg.locator('#data').fill('0,1\n1,3\n2,5\n3,7\n4,99')
  assert pg.locator('#download').is_disabled()
  pg.locator('#fit').click()
  with pg.expect_download() as d:pg.locator('#download').click()
  rows=list(csv.DictReader(Path(d.value.path()).read_text().splitlines()))
  assert len(rows)==5
  for row in rows:
   x=float(row['x']);y=float(row['y'])
   assert abs(float(row['sen_fit'])-(1+2*x))<1e-12
   assert abs(float(row['ols_fit'])-(-17+20*x))<1e-12
   assert abs(float(row['sen_residual'])-(y-(1+2*x)))<1e-12
   assert row['truth']==row['synthetic_outlier']==''
  pg.locator('#data').fill('1,1\n1,2\n1,3');pg.locator('#fit').click()
  assert pg.locator('#download').is_disabled() and '跨度' in pg.locator('#status').inner_text()
  pg.locator('#seed').fill('0');pg.locator('#generate').click()
  assert pg.locator('#download').is_disabled()
  pg.locator('#seed').fill('12');pg.locator('#generate').click()
  assert pg.locator('#metrics tr').count()==2 and '模拟真值可用' in pg.locator('#status').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: independent endpoint outlier gives OLS b20,a-17 vs Sen b2,a1; CSV numeric evidence & no invented truth, singular rejection, seed validation, offline/no errors/overflow')
  pg.close()
 b.close()

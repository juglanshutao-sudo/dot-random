import os,sys,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text())['rows'];pixels=list(csv.DictReader((p/'evidence/pixels.csv').open()))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.locator('#seed').fill('0');page.locator('#run').click();assert '种子 0' in page.locator('#status').inner_text()
  page.locator('#metric').select_option('34')
  maps=[page.locator('#'+id).evaluate('c=>c.toDataURL()') for id in ['mask','exact','approx','err']]
  assert len(set(maps))==4
  page.locator('#metric').select_option('oct');assert '低估 0' in page.locator('#metrics').inner_text()
  page.locator('#seed').fill('');page.locator('#run').click();assert '上次有效图样 0' in page.locator('#status').inner_text()
  page.locator('#bench').click();assert '36 组' in page.locator('#result').inner_text()
  with page.expect_download() as d:page.locator('#csv').click()
  rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==36
  assert all(all(float(a[k])==v for k,v in r.items()) for a,r in zip(rows,arc))
  with page.expect_download() as d:page.locator('#pixels').click()
  got=list(csv.DictReader(open(d.value.path())));assert len(got)==20736
  assert all(all(float(a[k])==float(v) for k,v in r.items()) for a,r in zip(got,pixels))
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'4 Canvas maps, weight toggle/no octile underestimate, seed0/invalid labelled, real CSV36+20736 rows exact, no errors/network/overflow')
 b.close()

import sys,os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text())['rows']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.locator('#seed').fill('0');page.locator('#run').click();assert '种子 0' in page.locator('#status').inner_text()
  for k in ['3','9']:
   page.locator('#k').select_option(k)
   for op in ['erode','dilate']:
    page.locator('#op').select_option(op)
    for pad in ['0','1']:
     page.locator('#pad').select_option(pad)
     assert '差异 0 / 768' in page.locator('#metric').inner_text()
     assert f'合并次数 {768*int(k)**2} / {1536*int(k)}' in page.locator('#metric').inner_text()
     assert page.locator('#direct').evaluate('c=>c.toDataURL()')==page.locator('#sep').evaluate('c=>c.toDataURL()')
  page.locator('#seed').fill('');page.locator('#run').click();assert '保留上次有效图 0' in page.locator('#status').inner_text()
  page.locator('#bench').click();assert '288 组' in page.locator('#result').inner_text()
  with page.expect_download() as d:page.locator('#csv').click()
  got=list(csv.DictReader(open(d.value.path())));assert len(got)==288
  assert all(all((float(a[k])==v if isinstance(v,(int,float)) else a[k]==v) for k,v in r.items()) for a,r in zip(got,arc))
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual 8 mode/pad/kernel combinations, direct/separable Canvas identical, operation counts, seed0/invalid, CSV288 exact, no network/errors/overflow')
 b.close()

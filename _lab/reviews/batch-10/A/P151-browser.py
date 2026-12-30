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
  for k in ['0','1','2']:
   page.locator('#kind').select_option(k);assert '差异 0 / 1280' in page.locator('#status').inner_text()
   assert page.locator('#ray').evaluate('c=>c.toDataURL()')==page.locator('#scan').evaluate('c=>c.toDataURL()')
  page.locator('#seed').fill('');page.locator('#run').click();assert '保留上次有效 0' in page.locator('#status').inner_text()
  page.locator('#bench').click();assert '48 组' in page.locator('#result').inner_text()
  with page.expect_download() as d:page.locator('#csv').click()
  got=list(csv.DictReader(open(d.value.path())));assert len(got)==48
  assert all(all((json.loads(a[k])==v if k=='polygon' else float(a[k])==v) for k,v in row.items()) for a,row in zip(got,arc))
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual 3 mask Canvas pairs identical, valid0/invalid retained labelled, benchmark real CSV exact vertices/counts, no error/network/overflow')
 b.close()

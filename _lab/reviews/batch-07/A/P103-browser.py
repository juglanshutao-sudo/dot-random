import sys,os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text())['rows']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  page.locator('#seed').fill('0');page.locator('#run').click();assert '种子 0' in page.locator('#status').inner_text()
  canv=[page.locator('#'+m).evaluate('c=>c.toDataURL()') for m in ('linear','cubic','quintic')];assert len(set(canv))==3
  def chart():
   row=page.locator('#seam tr');assert row.count()==3
   assert row.nth(1).locator('td').nth(1).inner_text()=='0 / 0'
   assert row.nth(2).locator('td').nth(1).inner_text()=='0 / 0'
   assert row.nth(2).locator('td').nth(2).inner_text()=='0 / 0'
  chart();page.locator('#axis').select_option('y');chart()
  page.locator('#seed').fill('');page.locator('#run').click();assert '仍显示上次有效种子 0' in page.locator('#status').inner_text()
  page.locator('#bench').click();assert page.locator('#result tr').count()==3
  with page.expect_download() as d:page.locator('#csv').click()
  got=list(csv.DictReader(open(d.value.path())));assert len(got)==2592
  assert all(all((float(a[k])==v if isinstance(v,(int,float)) else a[k]==v) for k,v in row.items()) for a,row in zip(got,arc))
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'three actual Canvas textures, analytic endpoint continuity x/y, seed0/invalid labelled, CSV all2592, no errors/network/overflow')
 b.close()

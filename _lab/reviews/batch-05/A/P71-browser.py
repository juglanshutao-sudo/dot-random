import os,sys,csv,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text())['rows']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  page.locator('#seed').fill('0');page.locator('#kind').select_option('0');page.locator('#palette').select_option('0');page.locator('#run').click()
  assert '种子 0' in page.locator('#message').inner_text()
  for canvas in ('nn','fs'):
   colors=page.locator('#'+canvas).evaluate('c=>Array.from(new Set(Array.from(c.getContext("2d").getImageData(0,0,96,64).data).filter((x,i)=>i%4!==3)))')
   assert set(colors)=={0,255}
  page.locator('#seed').fill('');page.locator('#run').click();assert '保留上次' in page.locator('#message').inner_text()
  page.locator('#seed').fill('11');page.locator('#run').click()
  page.locator('#bench').click();assert '144' in page.locator('#result').inner_text()
  with page.expect_download() as d:page.locator('#export').click()
  actual=list(csv.DictReader(open(d.value.path())));assert len(actual)==144
  for a,row in zip(actual,arc):assert all(float(a[k])==v for k,v in row.items())
  witness=next((r for r in arc if r['fsBlock']>=r['nnBlock']-1e-8),None)
  if witness:
   page.locator('#counter').click();assert all(int(page.locator('#'+k).input_value())==witness[k] for k in ('seed','kind','palette'))
  else:assert page.locator('#counter').is_disabled() and '未发现' in page.locator('#result').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual palette pixels, valid 0, invalid retained clearly labeled, benchmark CSV all rows, counterexample gate verified, no overflow/errors/network')
 b.close()

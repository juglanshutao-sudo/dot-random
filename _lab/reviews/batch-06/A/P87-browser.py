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
  page.locator('#seed').fill('0');page.locator('#run').click();assert '种子 0' in page.locator('#status').inner_text()
  def colors(cid):return set(page.locator('#'+cid).evaluate('c=>Array.from(new Set(c.getContext("2d").getImageData(0,0,32,32).data))'))
  assert colors('c1')=={0,255};assert len(colors('c4'))>2 and len(colors('ref'))>2
  old=page.locator('#ref').evaluate('c=>c.toDataURL()')
  page.locator('#kind').select_option('1');assert old!=page.locator('#ref').evaluate('c=>c.toDataURL()')
  page.locator('#seed').fill('');page.locator('#run').click();assert '上次图像保留' in page.locator('#status').inner_text()
  page.locator('#bench').click();assert '32 组' in page.locator('#result').inner_text()
  with page.expect_download() as d:page.locator('#csv').click()
  got=list(csv.DictReader(open(d.value.path())));assert len(got)==32
  assert all(all(float(a[k])==v for k,v in r.items()) for a,r in zip(got,arc))
  witness=next((r for r in arc if r['edge8']>=r['edge4']-1e-12),None)
  if witness:
   page.locator('#counter').click();assert int(page.locator('#seed').input_value())==witness['seed']
  else:assert page.locator('#counter').is_disabled() and '未找到反例' in page.locator('#result').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'binary and grayscale Canvas, seed0/blank, shape swap, benchmark CSV and counter gate, no overflow/errors/network')
 b.close()

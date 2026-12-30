import sys,os,json,csv,itertools
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text())['rows']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  page.locator('#seed').fill('0');page.locator('#kind').select_option('2');page.locator('#n').select_option('96');page.locator('#run').click()
  assert '缺失 0 / 额外 0' in page.locator('#status').inner_text() and page.locator('#scene circle').count()==96
  assert '暴力测试 4560 · 格网唯一候选/测试 4560' in page.locator('#metric').inner_text()
  with page.expect_download() as d:page.locator('#pairs').click()
  row=list(csv.DictReader(open(d.value.path())))[0];assert json.loads(row['brutePairs'])==json.loads(row['gridPairs'])==[i*96+j for i,j in itertools.combinations(range(96),2)]
  page.locator('#kind').select_option('0');assert '缺失 0 / 额外 0' in page.locator('#status').inner_text()
  page.locator('#seed').fill('');page.locator('#run').click();assert '保留上次有效 0' in page.locator('#status').inner_text()
  page.locator('#bench').click();assert '108 组' in page.locator('#result').inner_text()
  with page.expect_download() as d:page.locator('#csv').click()
  got=list(csv.DictReader(open(d.value.path())));assert len(got)==108
  assert all(all((json.loads(a[k])==v if isinstance(v,list) else float(a[k])==v) for k,v in row.items()) for a,row in zip(got,arc))
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'same point96 all4560 current pairs exact, normal shape and blank status, actual108 complete archive CSV, no errors/network/overflow')
 b.close()

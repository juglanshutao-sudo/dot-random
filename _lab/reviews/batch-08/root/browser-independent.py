from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os,json
p=Path(sys.argv[1]);pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),q.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  if pid=='P125':
   q.locator('#seed').fill('0');q.locator('#m').select_option('8');q.locator('#run').click();assert '64 个实际点' in q.locator('#budget').inner_text()
   assert q.locator('#uniform circle').count()==q.locator('#stratified circle').count()==64
   data=json.loads((p/'evidence/experiment.json').read_text())[0]['rows'][0]
   assert f"命中 {data['uniform']['hits']} / 64" in q.locator('#u').inner_text()
   assert f"命中 {data['stratified']['hits']} / 64" in q.locator('#s').inner_text()
   q.locator('#seed').fill('4294967295');q.locator('#m').select_option('64');q.locator('#run').click();assert q.locator('#uniform circle').count()==4096
   q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#err').inner_text() and q.locator('#uniform circle').count()==0
  if pid=='P113':
   q.locator('#N').fill('64');q.locator('#C').fill('1.1');q.locator('#T').fill('4');q.locator('#k').fill('2');q.locator('#eps').fill('0.00000001');q.locator('#run').click()
   assert '失稳模态' in q.locator('#status').inner_text();assert q.locator('#download').is_enabled();assert 'Infinity' not in q.locator('#stats').inner_text() and 'NaN' not in q.locator('#stats').inner_text()
   q.locator('#C').fill('1');q.locator('#run').click();assert '稳定' in q.locator('#status').inner_text()
   q.locator('#k').fill('63');q.locator('#run').click();assert q.locator('#download').is_disabled() and not q.locator('#stats').inner_text()
  if pid=='P119':
   q.locator('#seed').fill('0');q.locator('#kind').select_option('1');q.locator('#metric').select_option('oct');q.locator('#run').click();assert '种子 0' in q.locator('#status').inner_text();assert '低估 0' in q.locator('#metrics').inner_text()
   q.locator('#bench').click();assert '36 组 / 19083 背景像素' in q.locator('#result').inner_text()
   with q.expect_download() as d:q.locator('#pixels').click()
   assert len(Path(d.value.path()).read_text().splitlines())==20737
   q.locator('#seed').fill('');q.locator('#run').click();assert '上次有效图样 0' in q.locator('#status').inner_text()
  if pid=='P126':
   q.locator('#n').fill('12');q.locator('#seed').fill('0');q.locator('#type').select_option('open');q.locator('#run').click();assert '总代价一致：是' in q.locator('#summary').inner_text();assert '最短代价 22' in q.locator('#am').inner_text()
   assert q.locator('#a rect').count()==144
   q.locator('#step').fill('0');assert '当前 0' in q.locator('#am').inner_text()
   rows=json.loads((p/'evidence/experiment.json').read_text());r=next(x for x in rows if x['a']['cost'] is None)
   q.locator('#n').fill(str(r['n']));q.locator('#seed').fill(str(r['seed']));q.locator('#type').select_option('blocks');q.locator('#run').click();assert '不可达' in q.locator('#am').inner_text() and '不可达' in q.locator('#dm').inner_text()
   q.locator('#n').fill('31');q.locator('#run').click();assert q.locator('#err').inner_text() and q.locator('#step').is_disabled()
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

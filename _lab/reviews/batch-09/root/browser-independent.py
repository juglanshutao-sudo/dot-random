from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os,json
p=Path(sys.argv[1]).resolve();pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),q.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  if pid=='P129':
   q.locator('#N').fill('128');q.locator('#C').fill('1');q.locator('#T').fill('1');q.locator('#shape').select_option('gauss');q.locator('#run').click()
   assert float(q.locator('#metrics tr').first.locator('td').nth(1).inner_text())<1e-10
   q.locator('#C').fill('1.1');q.locator('#shape').select_option('square');q.locator('#run').click();assert '失稳' in q.locator('#status').inner_text()
   q.locator('#pos').fill('0');assert float(q.locator('#metrics tr').first.locator('td').nth(1).inner_text())==0
   q.locator('#C').fill('0');q.locator('#run').click();assert q.locator('#download').is_disabled()
  if pid=='P141':
   q.locator('#seed').fill('0');q.locator('#n').select_option('32');q.locator('#type').select_option('collision');q.locator('#run').click()
   q.locator('#key').fill('-1');q.locator('#insert').click();assert '满表失败 32次' in q.locator('#op').inner_text() and '新插入' in q.locator('#op').inner_text()
   q.locator('#find').click();assert '未中 32次' in q.locator('#op').inner_text() and '命中' in q.locator('#op').inner_text()
   q.locator('#seed').fill('-1');q.locator('#run').click();assert q.locator('#err').inner_text()
  if pid=='P142':
   q.locator('#a').fill('算法🐦');q.locator('#b').fill('算术🐦');q.locator('#k').fill('1');q.locator('#run').click()
   assert '精确距离 1' in q.locator('#fullinfo').inner_text()
   q.locator('#k').fill('0');q.locator('#run').click();assert '阈值结果 >0' in q.locator('#bandinfo').inner_text()
   q.locator('#a').fill('');q.locator('#b').fill('');q.locator('#run').click();assert '精确距离 0' in q.locator('#fullinfo').inner_text()
   q.locator('#k').fill('-1');q.locator('#run').click();assert q.locator('#err').inner_text()
  if pid=='P135':
   q.locator('#seed').fill('4294967295');q.locator('#k').select_option('9');q.locator('#op').select_option('dilate');q.locator('#pad').select_option('1');q.locator('#run').click()
   assert '差异 0' in q.locator('#metric').inner_text()
   q.locator('#bench').click()
   with q.expect_download() as d:q.locator('#csv').click()
   assert len(Path(d.value.path()).read_text().splitlines())==289
   q.locator('#seed').fill('-1');q.locator('#run').click();assert '无效' in q.locator('#status').inner_text()
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

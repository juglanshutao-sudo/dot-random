from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os,json,struct
p=Path(sys.argv[1]).resolve();pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),q.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  if pid=='P145':
   q.locator('#name').select_option('poly');q.locator('#x').fill('-3');q.locator('#solve').click();q.locator('#point').fill('30')
   assert q.locator('#stats b').last.inner_text()=='是'
   assert float(q.locator('#result tr').first.locator('td').nth(1).inner_text())==0
   with q.expect_download() as d:q.locator('#download').click()
   assert len(Path(d.value.path()).read_text().splitlines())==31
   q.locator('#x').fill('4');q.locator('#solve').click();assert q.locator('#download').is_disabled()
  if pid=='P157':
   q.locator('#values').fill('-2147483648,2147483647,-2147483648,0');q.locator('#run').click()
   assert '一致：是' in q.locator('#delta').inner_text()
   with q.expect_download() as d:q.locator('#deltadl').click()
   raw=Path(d.value.path()).read_bytes();assert raw[:8]==b'DZV1'+struct.pack('<I',4)
   vals=[];num=shift=0
   for x in raw[8:]:
    num|=(x&127)<<shift
    if x&128:shift+=7;continue
    a=(num>>1)^-(num&1);vals.append(a+(vals[-1] if vals else 0));num=shift=0
   assert vals==[-2147483648,2147483647,-2147483648,0]
   q.locator('#values').fill('2147483648');q.locator('#run').click();assert q.locator('#err').inner_text()
  if pid=='P158':
   q.locator('#seed').fill('0');q.locator('#n').fill('12');q.locator('#k').fill('12');q.locator('#type').select_option('ties');q.locator('#run').click()
   assert q.locator('#table tbody tr').count()==12 and '一致：是' in q.locator('#check').inner_text()
   q.locator('#k').fill('0');q.locator('#run').click();assert q.locator('#table tbody tr').count()==0
   q.locator('#k').fill('-2');q.locator('#run').click();assert q.locator('#err').inner_text()
  if pid=='P151':
   q.locator('#seed').fill('4294967295');q.locator('#kind').select_option('1');q.locator('#run').click();assert '差异 0' in q.locator('#status').inner_text()
   q.locator('#bench').click()
   with q.expect_download() as d:q.locator('#csv').click()
   assert len(Path(d.value.path()).read_text().splitlines())==49
   q.locator('#seed').fill('-1');q.locator('#run').click();assert '无效' in q.locator('#status').inner_text()
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

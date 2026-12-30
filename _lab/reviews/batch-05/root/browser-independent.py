from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os
p=Path(sys.argv[1]);pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  if pid=='P65':
   q.locator('#N').fill('100');q.locator('#freq').fill('1');q.locator('#solve').click();row=q.locator('#results tr').last.inner_text();assert '—' in row or '无定义' in row or '未定义' in row,row;assert not q.locator('#download').is_disabled();q.locator('#N').fill('0');q.locator('#solve').click();assert q.locator('#download').is_disabled()
  if pid=='P77':
   q.locator('#n').fill('1');q.locator('#run').click();assert '总权 0' in q.locator('#km').inner_text() and '总权 0' in q.locator('#pm').inner_text();q.locator('#n').fill('18');q.locator('#type').select_option('ties');q.locator('#run').click();assert '是' in q.locator('#status').inner_text();q.locator('#seed').fill('4294967296');q.locator('#run').click();assert q.locator('#err').inner_text() and not q.locator('#status').inner_text()
  if pid=='P71':
   q.locator('#seed').fill('4294967295');q.locator('#kind').select_option('2');q.locator('#palette').select_option('3');q.locator('#run').click();assert '种子 4294967295' in q.locator('#message').inner_text();assert q.locator('#swatches span').count()==8;assert q.evaluate("Array.from(document.querySelector('#fs').getContext('2d').getImageData(0,0,96,64).data).every(x=>x===0||x===255)");q.locator('#seed').fill('');q.locator('#run').click();assert '保留上次有效结果' in q.locator('#message').inner_text()
  if pid=='P78':
   q.locator('#n').fill('17');q.locator('#w').fill('1');q.locator('#d').fill('8');q.locator('#run').click();q.locator('#key').fill('127');assert '真实 0，估计 17' in q.locator('#detail').inner_text();q.locator('#d').fill('9');q.locator('#run').click();assert q.locator('#err').inner_text() and q.locator('#table tbody tr').count()==0
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os,csv,math
p=Path(sys.argv[1]).resolve();pid=sys.argv[2]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 for width,height in ((320,720),(1440,1000)):
  c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];urls=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:urls.append(r.url));q.goto((p/'index.html').as_uri());assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),q.evaluate('[document.documentElement.scrollWidth,innerWidth]')
  if pid=='P161':
   q.locator('#degree').fill('3');q.locator('#span').fill('0.8');q.locator('#solve').click()
   assert q.locator('#coeff tr').count()==4
   assert float(q.locator('#results tr').nth(1).locator('td').nth(1).inner_text())<1e-10
   with q.expect_download() as d:q.locator('#download').click()
   rows=list(csv.reader(Path(d.value.path()).open()));assert len(rows)==10 and len(rows[0])==6
   for row in rows[1:]:
    x,y,*a=map(float,row);assert all(abs(v-x**j)<1e-12 for j,v in enumerate(a)) and abs(y-sum(v*(-1)**j/(j+1) for j,v in enumerate(a)))<1e-12
   q.locator('#degree').fill('10');q.locator('#span').fill('.001');q.locator('#solve').click();assert q.locator('#results tr').count()==2 and q.locator('#results').inner_text().count('低于容差')==2
   q.locator('#span').fill('0');q.locator('#solve').click();assert q.locator('#download').is_disabled() and q.locator('#results tr').count()==0
  if pid=='P173':
   q.locator('#n').fill('3');q.locator('#b').fill('2');q.locator('#cap').fill('1');q.locator('#seed').fill('0');q.locator('#run').click()
   assert '结果完全相同：是' in q.locator('#check').inner_text()
   assert q.locator('#matrix tr').count()==3 and q.locator('#matrix td').count()==9
   assert '访问 108' in q.locator('#naive').inner_text() and '访问 108' in q.locator('#blocked').inner_text()
   q.locator('#cap').fill('0');q.locator('#run').click();assert q.locator('#err').inner_text() and q.locator('#matrix td').count()==0
  if pid=='P174':
   q.locator('#n').fill('100');q.locator('#seed').fill('0');q.locator('#type').select_option('duplicates');q.locator('#key').fill('5');q.locator('#generate').click()
   assert '成员判断一致：是' in q.locator('#check').inner_text() and '命中索引' in q.locator('#ip').inner_text()
   q.locator('#key').fill('-1');q.locator('#run').click();assert '未命中' in q.locator('#ip').inner_text() and '2 次元素读取' in q.locator('#ip').inner_text()
   q.locator('#n').fill('1');q.locator('#type').select_option('uniform');q.locator('#generate').click();q.locator('#median').click();assert '1 次元素读取' in q.locator('#ip').inner_text()
   q.locator('#n').fill('0');q.locator('#generate').click();assert q.locator('#err').inner_text() and not q.locator('#ip').inner_text()
  if pid=='P167':
   q.locator('#kind').select_option('2');q.locator('#n').select_option('64');q.locator('#size').select_option('25');q.locator('#run').click()
   with q.expect_download() as d:q.locator('#pairs').click()
   import json
   row=list(csv.DictReader(Path(d.value.path()).open()))[0];v=list(json.loads(row['brutePairs']));assert len(v)==2016 and v==json.loads(row['gridPairs'])
   q.locator('#seed').fill('4294967295');q.locator('#kind').select_option('0');q.locator('#run').click();assert '缺失 0 / 额外 0' in q.locator('#status').inner_text()
   q.locator('#seed').fill('-1');q.locator('#run').click();assert '无效种子' in q.locator('#status').inner_text()
  if pid=='P162':
   q.locator('#unknown').select_option('s');q.locator('#r').fill('0');q.locator('#c').fill('200');q.locator('#solve').click()
   assert [float(x) for x in q.locator('#stats b').all_inner_texts()]==[1200,0,200,-600]
   q.locator('#pos').fill('50');assert q.locator('#gears circle').count()>=8
   q.locator('#P').fill('0');q.locator('#solve').click();assert q.locator('#pos').is_disabled() and q.locator('#stats b').count()==0
  # ADD_CASES
  assert not errs,errs;assert all(s.startswith(('file:','data:','blob:')) for s in urls),urls;assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1');c.close();print(pid,width,'offline independent controls, no JS error or page overflow PASS')
 b.close()

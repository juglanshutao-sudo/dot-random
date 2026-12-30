import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P278-independent.py')),str(p)],text=True).splitlines()[-1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for j,L in enumerate(levels):
   s=set(L['s']);page.select_option('#level',index=j);assert page.locator('#board button').count()==25
   assert {int(x) for x in page.locator('#board .peg').evaluate_all('(es)=>es.map(e=>e.dataset.i)')}==s
   # Click empty immediately, no source selected: illegal.
   a=next(i for i in range(25) if i not in s);page.click(f'[data-i="{a}"]');assert '不合法' in page.locator('#status').inner_text()
   page.click('#hint');assert '提示' in page.locator('#status').inner_text()
   for x,y,z in L['path']:
    page.click(f'[data-i="{x}"]');page.click(f'[data-i="{z}"]');s=(s-{x,y})|{z}
    assert {int(a) for a in page.locator('#board .peg').evaluate_all('(es)=>es.map(e=>e.dataset.i)')}==s
   assert '完成' in page.locator('#status').inner_text();page.click('#undo');assert page.locator('#board .peg').count()==2
   x,y,z=L['path'][-1];page.click(f'[data-i="{x}"]');page.click(f'[data-i="{z}"]');assert '完成' in page.locator('#status').inner_text();page.click('#reset');assert page.locator('#board .peg').count()==len(L['s'])
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(w,'four actual independent BFS solutions, every peg subset, illegal/hint/undo/reset')
 b.close()

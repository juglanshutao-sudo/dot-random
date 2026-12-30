import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P230-independent.py')),str(p)],text=True).splitlines()[-1])
ns={};exec(Path(__file__).with_name('P230-independent.py').read_text().split('for P,author in data:')[0].replace('p=Path(sys.argv[1]).resolve();js=', 'js=').replace("data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]",""),ns)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  val=lambda k:int(page.locator(f'#metrics [data-k="{k}"]').inner_text())
  for j,L in enumerate(levels):
   n=L['n'];page.select_option('#level',index=j);assert page.locator('#board div[data-i]').count()==n*n
   assert val('opt')==len(L['path'])==val('left');page.click('#hint');assert '下一步' in page.locator('#status').inner_text()
   for i,c in enumerate(L['path']):
    page.click(f'#palette [data-color="{c}"]');assert val('used')==i+1 and val('left')==len(L['path'])-i-1
   assert '最优' in page.locator('#status').inner_text() and val('area')==n*n
   page.click('#undo');assert val('left')==1;page.click(f'#palette [data-color="{L["path"][-1]}"]');assert '最优' in page.locator('#status').inner_text()
   page.click('#reset');assert val('used')==0 and val('left')==len(L['path'])
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(w,'four actual independent optimal paths, remaining optimum at every move, hint/undo/reset')
 b.close()

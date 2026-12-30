import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P246-independent.py')),str(p)],text=True).splitlines()[-1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  def metrics():return {s:int(v) for s,v in [x.split('\n') for x in page.locator('#metrics .stat').all_inner_texts()]}
  def choose(g):
   for i in g:page.click(f'#board [data-id="{i}"]')
   page.click('#check')
  for i,L in enumerate(levels):
   page.select_option('#level',index=i);assert page.locator('#board button').count()==len(L['a'])
   assert page.locator('#check').is_disabled();choose(L['wrong']);assert '不合法' in page.locator('#status').inner_text() and metrics()['剩余卡']==len(L['a'])
   page.click('#hint');assert not page.locator('#check').is_disabled();page.click('#check');assert metrics()['剩余卡']==len(L['a'])-3;page.click('#undo')
   for j,g in enumerate(L['path']):
    choose(g);assert metrics()['分数']==10*(j+1) and metrics()['已配组']==j+1
   assert '完成' in page.locator('#status').inner_text() and page.locator('#board button').count()==0
   page.click('#undo');assert metrics()['剩余卡']==3;choose(L['path'][-1]);assert '完成' in page.locator('#status').inner_text()
   page.click('#reset');assert metrics()['剩余卡']==len(L['a'])
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(w,'four decks independent partition, invalid triple, hint/undo/score/remove/reset, all cards removed')
 b.close()

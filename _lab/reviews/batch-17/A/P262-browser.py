import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P262-independent.py')),str(p)],text=True).splitlines()[-1]);sy=['✦','◈','⬡','☾','✚','◉']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for j,L in enumerate(levels):
   P=L['p'];page.select_option('#level',index=j);assert page.locator('#slots button').count()==P['n'] and page.locator('#submit').is_disabled()
   for step in L['steps']:
    assert page.locator('#count').inner_text()==f"剩余候选：{step['count']}"
    page.click('#hint');assert page.locator('#slots button').all_text_contents()==[sy[x] for x in step['guess']]
    page.click('#submit');hist=page.locator('#history .score').last.inner_text()
    assert '正位 '+str(step['f'][0]) in hist and '错位 '+str(step['f'][1]) in hist
   assert '解锁成功' in page.locator('#status').inner_text() and page.locator('#submit').is_disabled() and page.locator('#hint').is_disabled()
   page.click('#reset');assert page.locator('#history .record').count()==1
   # manual code input (not using hint), known original fixture.
   for sym in P['secret']:page.click(f'#palette [data-sym="{sym}"]')
   page.click('#submit');assert '解锁成功' in page.locator('#status').inner_text()
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(w,'four actual independently predicted minimax paths, repeated symbols, feedback counts/lock/reset/manual')
 b.close()

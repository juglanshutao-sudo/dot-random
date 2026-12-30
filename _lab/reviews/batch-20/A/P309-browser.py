import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);sol=json.loads((p/'a-solutions.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,s in enumerate(sol):
   pg.locator('#level').select_option(index=i)
   wrong=next(j for j in range(len(s)) if j!=s[0])
   pg.locator(f'#pool [data-i="{wrong}"]').click();pg.locator('#board [data-i="0"]').click();assert pg.locator('#board [data-i="0"] .id').inner_text()==f'#{wrong+1}'
   pg.locator('#undo').click();assert pg.locator('#board .id').count()==0
   for _ in range(len(s)):pg.locator('#hint').click()
   assert '完成' in pg.locator('#status').inner_text()
   assert [int(x[1:])-1 for x in pg.locator('#board .id').all_text_contents()]==s
   pg.locator('#reset').click()
   for j,k in enumerate(s):
    pg.locator(f'#pool [data-i="{k}"]').click();pg.locator(f'#board [data-i="{j}"]').click()
   assert '完成' in pg.locator('#status').inner_text()
   assert pg.locator('#pool .id').count()==0 and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'four unique actual solves, swaps/wrong/undo/hint/reset/offline PASS')
  ctx.close()
 b.close()

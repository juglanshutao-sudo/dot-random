from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  pg.locator('#boardInput').fill('2,1,3,4,5,6,7,8,0');pg.locator('#check').click();assert pg.locator('#import').is_disabled()
  pg.locator('#boardInput').fill('1,2,3,4,5,6,0,7,8');pg.locator('#check').click();assert pg.locator('#import').is_enabled()
  pg.locator('#boardInput').fill('1,2,3,4,5,6,0,7,7');assert pg.locator('#import').is_disabled()
  pg.locator('#boardInput').fill('1,2,3,4,5,6,0,7,8');pg.locator('#check').click();pg.locator('#import').click()
  pg.locator('[data-i="0"]').click();assert pg.locator('#moves').inner_text()=='0'
  for expected in [7,8]:
   pg.locator('#hint').click();t=pg.locator('.suggest');assert t.get_attribute('data-i')==str(expected)
   t.click()
  assert '完成' in pg.locator('#message').inner_text() and pg.locator('#moves').inner_text()=='2'
  pg.locator('#undo').click();assert pg.locator('#moves').inner_text()=='1'
  pg.locator('#reset').click();assert pg.locator('#moves').inner_text()=='0'
  for level,n in [(1,4),(2,5)]:
   pg.locator('#level').select_option(str(level))
   arr=list(map(int,pg.locator('#boardInput').input_value().split(',')));z=arr.index(0);a,c=divmod(z,n)
   pg.locator('#hint').click();recommended=int(pg.locator('.suggest').get_attribute('data-i'))
   options=[x*n+y for x,y in [(a-1,c),(a+1,c),(a,c-1),(a,c+1)] if 0<=x<n and 0<=y<n and x*n+y!=recommended]
   assert options
   pg.locator(f'[data-i="{options[0]}"]').click()
   pg.locator('#hint').click();assert pg.locator('.suggest').get_attribute('data-i')==str(z)
   pg.locator('.suggest').click()
   assert pg.locator('#boardInput').input_value()==','.join(map(str,arr))
   pg.locator('#hint').click();assert pg.locator('.suggest').get_attribute('data-i')==str(recommended)
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: import stale state rejected, manually solved custom board with true shortest hint, illegal move, undo/reset, 4/5 off-route recovery, no web errors/traffic/overflow')
  pg.close()
 b.close()

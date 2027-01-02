from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 for w in (1440,320):
  p=b.new_page(viewport={'width':w,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.route('http**/*',lambda r:r.abort());p.goto((root/'index.html').as_uri())
  assert p.locator('#board [data-cell]').count()==60
  m=p.evaluate('Tzaar.moves(Tzaar.initial(13472))[0]')
  p.locator(f'[data-cell="{m["from"]}"]').click();p.locator(f'[data-cell="{m["to"]}"]').click()
  assert '黑方' in p.locator('#turn').inner_text();assert p.locator('#board [data-cell]').count()==59
  p.click('#auto');assert '可选第二步' in p.locator('#turn').inner_text();assert not p.locator('#pass').is_disabled()
  p.click('#pass');assert '白方' in p.locator('#turn').inner_text();p.click('#undo');assert '黑方' in p.locator('#turn').inner_text()
  p.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  p.click('#new');assert p.locator('#board [data-cell]').count()==60
  assert not errs,errs;assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,'local board click capture, opening rule, turn advance, pass, undo and reset pass');p.close()
 b.close()

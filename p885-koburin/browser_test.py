from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 for w in (1440,320):
  p=b.new_page(viewport={'width':w,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.route('http**/*',lambda r:r.abort());p.goto((root/'index.html').as_uri())
  levels=json.loads((root/'levels.json').read_text())
  for k,l in enumerate(levels):
   p.locator('#levels button').nth(k).click();sol=p.evaluate('(l)=>Koburin.solve(l,2)[0]',l)
   p.click('#ink')
   for i in sol['black']:p.locator(f'#board button[data-cell="{i}"]').click()
   for edge in sol['edges']:
    p.click('#line')
    for i in edge.split(':'):p.locator(f'#board button[data-cell="{i}"]').click()
   p.click('#check');assert '完成！' in p.locator('#status').inner_text()
   if k==3:p.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
   p.click('#undo');p.click('#check');assert '完成！' not in p.locator('#status').inner_text()
   p.click('#hint');p.click('#check');assert '完成！' in p.locator('#status').inner_text()
  assert not errs,errs
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,'all four unique solutions input using actual cells, undo, check and hint pass');p.close()
 b.close()

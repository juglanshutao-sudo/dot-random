from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 for w in (1440,320):
  p=b.new_page(viewport={'width':w,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.route('http**/*',lambda r:r.abort());p.goto((root/'index.html').as_uri())
  assert p.locator('#pc').inner_text()=='(4, -3)'
  p.locator('#dx').evaluate("(el)=>{el.value=-5;el.dispatchEvent(new Event('input'))}")
  p.wait_for_function("document.querySelector('#pc').textContent==='(-5, -3)'")
  p.select_option('#kind','flat');p.wait_for_function("document.querySelector('#pc').textContent==='无信号'")
  p.select_option('#kind','periodic');p.wait_for_function("document.querySelector('#pc').textContent.startsWith('多峰')")
  p.select_option('#kind','texture');p.wait_for_function("document.querySelector('#pc').textContent==='(-5, -3)'")
  p.click('#sweep');assert p.locator('#table tbody tr').count()==5
  p.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  assert not errs,errs;assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,'input shift, degeneracy, periodic ambiguity, noise-sweep, layout pass');p.close()
 b.close()

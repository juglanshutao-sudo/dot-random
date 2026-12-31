from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());old=q.locator('#metrics').inner_text();q.select_option('#gain','2');assert old!=q.locator('#metrics').inner_text();q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.select_option('#type','2');q.select_option('#seed','88')
  with q.expect_download() as dl:q.click('#export')
  d=json.load(open(dl.value.path()));assert d['seed']==88;assert d['metrics'][1]['mse']>d['metrics'][0]['mse'];assert d['metrics'][2]['mse']>d['metrics'][0]['mse'];assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,'render, gain change, export noisy flat counterexample');q.close()
 b.close()

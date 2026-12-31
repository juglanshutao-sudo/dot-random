from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True)
  with q.expect_download() as dl:q.click('#export')
  d=json.load(open(dl.value.path()));assert d['seed']==77 and d['tolerance']==2 and d['metrics'][1]['lineMAE']>d['metrics'][0]['lineMAE'] and d['guided']['count']<d['full']['count']
  q.select_option('#noise','0');q.select_option('#theta','0');q.select_option('#tol','12');assert '角误差 0.0°' in q.locator('#metrics').inner_text();assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,'negative case, exported arrays, noise and direction controls');q.close()
 b.close()

from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());assert '等长' in q.locator('#status').inner_text()
  q.click('#square');q.check('#inward');assert '均为零' in q.locator('#status').inner_text()
  q.locator('#cy').evaluate("(e)=>{e.value=0;e.dispatchEvent(new Event('input'))}");assert '非凸或退化' in q.locator('#status').inner_text();q.click('#reset');q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,'outer, inward zero, degenerate scope');q.close()
 b.close()

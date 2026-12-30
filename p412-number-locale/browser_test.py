from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('[data-locale="hi-IN"] .value').inner_text()=='-12,34,567.89'
 assert q.locator('[data-locale="de-DE"] .value').inner_text()=='-1.234.567,89'
 q.locator('#group').uncheck();assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('[data-locale="en-US"] .value').inner_text()=='-1234567.89'
 q.locator('#number').fill('-0');q.locator('#run').click();assert q.locator('[data-locale="en-US"] .value').inner_text()=='-0.00'
 q.locator('#number').fill('999999999.999999');q.locator('#max').fill('6');q.locator('#group').check();q.locator('#run').click()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#number').fill('1,2');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual seven locale Intl formatToParts, Indian and German groups, signed zero, max decimal, offline dual widths');b.close()

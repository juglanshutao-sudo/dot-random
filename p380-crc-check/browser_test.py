from pathlib import Path
from playwright.sync_api import sync_playwright
import os,zlib
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('#ca').inner_text()=='CBF43926'
 q.locator('#sample').click();assert q.locator('#ca').inner_text()==format(zlib.crc32(q.locator('#a').input_value().encode()),'08X')
 q.locator('#mode').select_option('hex');q.locator('#a').fill('00 FF');q.locator('#b').fill('');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#ca').inner_text()==format(zlib.crc32(bytes([0,255])),'08X') and q.locator('#cb').inner_text()=='00000000'
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#a').fill('0x1');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual standard check, original classroom variation, hex/empty and real zlib, invalid/stale, offline dual widths');b.close()

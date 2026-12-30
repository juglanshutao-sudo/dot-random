from pathlib import Path
import os,ipaddress
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 for text in ['192.0.2.145/26','198.51.100.11/31','203.0.113.9/32','255.255.255.255/0']:
  pg.locator('#cidr').fill(text);pg.locator('#run').click();n=ipaddress.ip_network(text,strict=False);r=pg.evaluate('s=>M.calc(s)',text)
  assert r['network']==str(n.network_address) and r['upper']==str(n.broadcast_address) and r['mask']==str(n.netmask) and r['total']==n.num_addresses
  assert r['hosts']==(n.num_addresses if n.prefixlen>=31 else n.num_addresses-2)
 pg.locator('#cidr').fill('01.2.3.4/24');pg.locator('#run').click();assert '前导零' in pg.locator('#status').inner_text()
 pg.locator('[data-preset="192.0.2.145/26"]').click();pg.locator('#check').click();assert '在数学范围内' in pg.locator('#membership').inner_text()
 pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS Python ipaddress oracle /26,/31,/32,/0, invalid, membership, mobile/offline');b.close()

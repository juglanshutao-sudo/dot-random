from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#stats b').all_inner_texts()==['560000','5%','532000','588000']
 pg.locator('#sample5').click();assert pg.locator('#stats b').all_inner_texts()==['237','1%','234.63','239.37'] and pg.locator('.band').count()==5
 pg.locator('#measured').fill('234.63');pg.locator('#check').click();assert '区间内' in pg.locator('#result').inner_text()
 pg.locator('#measured').fill('234.629999');pg.locator('#check').click();assert '区间外' in pg.locator('#result').inner_text()
 pg.locator('#sample4').click()
 for k,v in [('band0','brown'),('band1','black'),('band2','silver'),('band3','gray')]:pg.locator('#'+k).select_option(v)
 assert pg.locator('#stats b').all_inner_texts()==['0.1','0.05%','0.09995','0.10005']
 pg.locator('#sample4').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS Vishay examples, silver multiplier/gray tolerance exact, measured endpoints, 1440/320 offline');b.close()

from pathlib import Path
import os,xml.etree.ElementTree as E
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':950},accept_downloads=True);errs=[];req=[]
 page.on('pageerror',lambda e:errs.append(str(e)));page.on('request',lambda r:req.append(r.url));page.goto((root/'index.html').as_uri())
 assert '通过' in page.locator('#status').inner_text() and page.locator('#preview svg g').count()==18
 with page.expect_download() as info:page.locator('#export').click()
 svg=E.parse(info.value.path()).getroot();assert svg.get('width')=='210mm' and svg.get('height')=='297mm' and len(svg.findall('{http://www.w3.org/2000/svg}g'))==18
 page.locator('#over').click();assert '6 个越界' in page.locator('#status').inner_text();assert page.locator('#export').is_disabled()
 page.locator('#w').fill('');page.locator('#run').click();assert page.locator('#export').is_disabled() and 'w：' in page.locator('#status').inner_text()
 page.locator('#reset').click();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS A4 + physical SVG/XML + overflow + blank + mobile/offline');b.close()

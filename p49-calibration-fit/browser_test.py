from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':1000},accept_downloads=True);errors=[];req=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#scatter circle').count()==21
    assert '144/144' in page.locator('#report').inner_text()
    with page.expect_download() as info:page.locator('#download').click()
    s=Path(info.value.path()).read_text();assert len(s.splitlines())==22;assert 'synthetic_outlier' in s
    page.locator('#data').fill('0,1\n1,3\n2,5');assert page.locator('#download').is_disabled();page.locator('#fit').click()
    assert '斜率 b = 2' in page.locator('#coeff').inner_text();assert page.locator('#metrics').inner_text().count('未定义')==2
    page.locator('#data').fill('0,1\n1,\n2,5');page.locator('#fit').click();assert page.locator('#download').is_disabled()
    page.locator('#seed').fill('');page.locator('#generate').click();assert page.locator('#download').is_disabled()
    page.locator('#seed').fill('7');page.locator('#generate').click();assert page.locator('#metrics tr').count()==2
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','data:','blob:')) for u in req),req
    print('PASS seeded simulation + 192 paired cases + CSV + custom truth removal + invalidation + 390px + offline')
    b.close()

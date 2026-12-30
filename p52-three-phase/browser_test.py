from pathlib import Path
import os, math
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':1100},accept_downloads=True);errors=[];req=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#wave polyline').count()==4
    assert abs(float(page.locator('#stats b').first.inner_text())-300/math.sqrt(3))<1e-4
    page.locator('#mode').select_option('D');assert float(page.locator('#stats b').first.inner_text())==300
    assert abs(float(page.locator('#stats b').nth(2).inner_text())-6*math.sqrt(3))<1e-4
    page.get_by_role('button',name='容性').click();assert '超前' in page.locator('#status').inner_text()
    with page.expect_download() as info:page.locator('#download').click()
    s=Path(info.value.path()).read_text();assert len(s.splitlines())==16;assert 'phaseVPh' in s
    page.locator('#Vll').fill('0');page.locator('#solve').click();assert '未定义' in page.locator('#voltage').text_content()
    page.locator('#R').fill('0');page.locator('#X').fill('0');page.locator('#solve').click();assert page.locator('#download').is_disabled();assert '|Z|' in page.locator('#status').inner_text()
    page.locator('#R').fill('30');page.locator('#X').fill('40');page.locator('#Vll').fill('300');page.locator('#solve').click()
    assert '滞后' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
    print('PASS Y/D switching + line/phase ratio + capacitive/inductive + CSV + zero source + impedance invalidation + 390px + offline')
    b.close()

from pathlib import Path
import os, math
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':980},accept_downloads=True);errors=[];req=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#gain polyline').count()==3
    page.locator('#f0').click();assert abs(float(page.locator('#stats b').nth(1).inner_text())-1)<1e-6
    page.locator('#f1').click();assert abs(float(page.locator('#outputs tr').first.locator('td').nth(2).inner_text())-1/math.sqrt(2))<1e-4
    page.locator('#f2').click();assert float(page.locator('#stats b').nth(2).inner_text())<0
    page.locator('.legend input[value=L]').uncheck();assert page.locator('#phase polyline').count()==2
    with page.expect_download() as info:page.locator('#download').click()
    s=Path(info.value.path()).read_text();assert 'phaseC' in s.splitlines()[0];assert len(s.splitlines())>300
    page.locator('#V').fill('0');page.locator('#run').click();assert '实际相量全零' in page.locator('#phasor').text_content()
    page.locator('#R').fill('');assert page.locator('#download').is_disabled();page.locator('#run').click();assert page.locator('#download').is_disabled()
    page.locator('#R').fill('0.01');page.locator('#V').fill('10');page.locator('#f0').click();assert not page.locator('#download').is_disabled()
    page.locator('#R').fill('5');page.locator('#f0').click();page.locator('.legend input[value=L]').check()
    page.locator('#f1').click();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
    print('PASS resonance + both half-power + phase + gain toggle + CSV + zero source + invalid input + high Q + 390px + offline')
    b.close()

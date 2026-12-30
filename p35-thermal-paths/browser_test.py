from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)));req=[];page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert 'B 52.632%' in page.locator('#flow-label').inner_text()
    assert 'B 10%' in page.locator('#area-label').inner_text()
    page.get_by_role('button',name='均质壁').click();assert page.locator('#kpis b').first.inner_text()=='10'
    with page.expect_download() as info:page.locator('#download').click()
    s=Path(info.value.path()).read_text();assert abs(float(next(l.split(',')[1] for l in s.splitlines() if l.startswith('Q,')))-10)<1e-9
    page.locator('#f').fill('0');assert page.locator('#download').is_disabled();page.locator('#solve').click();assert '开路' in page.locator('#rows').inner_text()
    page.get_by_role('button',name='反向温差').click();assert page.locator('#kpis b').first.inner_text().startswith('-');assert '右 → 左' in page.locator('#status').inner_text()
    page.locator('#Tc').fill('18');page.locator('#solve').click();assert '未定义' in page.locator('#flow-label').inner_text()
    page.locator('#hh').fill('');page.locator('#solve').click();assert page.locator('#download').is_disabled();assert page.locator('#rows tr').count()==0
    page.get_by_role('button',name='热桥例').click()
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
    print('PASS bridge share + uniform + CSV + zero-area + reverse heat + zero gradient + invalid input + 390px + offline')
    b.close()

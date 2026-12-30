from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':980},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)));req=[];page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#branches tr').count()==6
    page.get_by_role('button',name='分压电路').click()
    assert page.locator('#nodes tr').filter(has_text='out').locator('td').last.inner_text()=='8'
    assert page.locator('#mat-body tr').count()==3
    page.locator('#node-select').select_option('out');assert 'ΣI_out' in page.locator('#kcl').inner_text()
    with page.expect_download() as info:page.locator('#download').click()
    s=Path(info.value.path()).read_text();line=next(l for l in s.splitlines() if l.startswith('VS,'));assert abs(float(line.split(',')[-2])+.002)<1e-9
    page.get_by_role('button',name='非地电压源').click()
    assert page.locator('#nodes tr').filter(has_text='B').locator('td').last.inner_text()=='-1'
    assert page.locator('#nodes tr').filter(has_text='A').locator('td').last.inner_text()=='2'
    page.get_by_role('button',name='浮接反例').click();assert '浮接' in page.locator('#status').inner_text();assert page.locator('#download').is_disabled()
    page.locator('#net').fill('V1,V,A,0,2\nV2,V,A,0,3');page.locator('#solve').click();assert '奇异' in page.locator('#status').inner_text()
    page.locator('#net').fill('');page.locator('#solve').click();assert page.locator('#branches tr').count()==0
    page.get_by_role('button',name='混合源').click()
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
    print('PASS divider + supernode voltage + node KCL + CSV + floating reference + contradictory sources + stale state + 390px + offline')
    b.close()

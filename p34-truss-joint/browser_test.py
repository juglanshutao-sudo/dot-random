from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)));req=[];page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#member-table tr').count()==3
    assert page.locator('#member-table tr').first.locator('td').nth(1).inner_text()=='4'
    assert page.locator('#matrix-body tr').count()==6
    page.locator('#joint').select_option('A');assert 'RA' not in page.locator('#joint-detail').inner_text()
    assert 'Rx' in page.locator('#joint-detail').inner_text()
    with page.expect_download() as info:page.locator('#download').click()
    s=Path(info.value.path()).read_text();line=next(v for v in s.splitlines() if v.startswith('member,A,B,'));assert abs(float(line.split(',')[-1])-4)<1e-8
    page.get_by_role('button',name='共线反例').click();assert '奇异' in page.locator('#status').inner_text();assert page.locator('#download').is_disabled()
    page.get_by_role('button',name='Warren 桁架').click();assert page.locator('#member-table tr').count()==7
    page.locator('#nodes').fill('');assert page.locator('#download').is_disabled();page.locator('#solve').click();assert page.locator('#member-table tr').count()==0
    page.get_by_role('button',name='Warren 桁架').click()
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
    print('PASS triangle values + full matrix + node FBD + CSV + singular geometry + Warren preview + input invalidation + 390px + offline')
    b.close()

from pathlib import Path
import os, math
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':950},accept_downloads=True);errors=[];req=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#kpis b').nth(1).inner_text()=='600';assert page.locator('#drawing circle').count()==8
    page.get_by_role('button',name='等径',exact=True).click()
    assert abs(float(page.locator('#kpis b').first.inner_text())-(600+120*math.pi))<1e-4
    page.locator('#useL').click();page.locator('#C').fill('500');page.locator('#inverse').click();assert abs(float(page.locator('#C').input_value())-300)<1e-7
    assert '成功' in page.locator('#inverse-status').inner_text()
    page.locator('#target').fill('5');page.locator('#inverse').click();assert '目标' in page.locator('#inverse-status').inner_text()
    with page.expect_download() as info:page.locator('#download').click()
    assert 'L,' in Path(info.value.path()).read_text()
    page.get_by_role('button',name='相切反例').click();assert '相交或相切' in page.locator('#status').inner_text();assert page.locator('#download').is_disabled()
    page.get_by_role('button',name='增速例').click();assert page.locator('#kpis b').nth(1).inner_text()=='1200'
    page.locator('#n1').fill('');page.locator('#solve').click();assert page.locator('#download').is_disabled()
    page.get_by_role('button',name='减速例').click();page.locator('#useL').click()
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
    print('PASS equal/unequal + inverse + infeasible length + ratio + CSV + touching geometry + stale/blank + 390px + offline')
    b.close()

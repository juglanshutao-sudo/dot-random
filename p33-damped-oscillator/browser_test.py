from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':1080},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e: errors.append(str(e)));requests=[];page.on('request',lambda r: requests.append(r.url))
    page.goto((root/'index.html').as_uri());assert page.locator('#metrics tr').count()==3
    assert page.locator('#position polyline').count()==4
    page.get_by_role('button',name='无阻尼',exact=True).click()
    assert page.locator('#metrics tr').first.locator('td').last.inner_text()=='50'
    page.locator('.legend input[value=euler]').uncheck();assert page.locator('#position polyline').count()==3
    page.locator('#cursor').evaluate('(e)=>{e.value=10;e.dispatchEvent(new Event("input"))}');assert 't=2 s' in page.locator('#at').inner_text()
    with page.expect_download() as info:page.locator('#download').click()
    csv=Path(info.value.path()).read_text();assert csv.startswith('t_s,exact_x_m');assert len(csv.splitlines())==52
    page.locator('#h').fill('');assert page.locator('#download').is_disabled();page.locator('#run').click();assert '范围' in page.locator('#status').inner_text();assert page.locator('#metrics tr').count()==0
    page.locator('#h').fill('.05');page.locator('#z').fill('.2');page.locator('#run').click()
    page.locator('.legend input[value=euler]').check();page.locator('#grid').click();assert '25 组' in page.locator('#grid-summary').inner_text();assert '25 组；' in page.locator('#grid-summary').inner_text()
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors
    assert all(u.startswith(('file:','blob:','data:')) for u in requests),requests
    print('PASS offline + inputs + preset + plot toggle + cursor + CSV + grid + 390px + no page errors')
    b.close()

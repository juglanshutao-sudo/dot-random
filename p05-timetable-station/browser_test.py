from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':800})
    errors=[];page.on('pageerror',lambda ex:errors.append(str(ex)))
    page.goto((ROOT/'index.html').as_uri())
    assert page.locator('#status').inner_text().startswith('1 处冲突')
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    solutions=page.evaluate('LEVELS.map(x=>solve(x))'); assert all(solutions)
    for i,sol in enumerate(solutions):
        page.locator('#stages button').nth(i).click()
        starts=page.evaluate('starts.slice()')
        ids=page.evaluate('LEVELS[level].trains.map(t=>t[0])')
        for j,target in enumerate(sol):
            for _ in range(target-starts[j]):page.get_by_role('button',name=ids[j]+' 推迟').click()
        page.locator('#check').click()
        assert '可交付' in page.locator('#status').inner_text()
        assert '✓' in page.locator('#stages button').nth(i).inner_text()
    page.locator('#stages button').nth(0).click()
    page.locator('#hint').click(); assert '试着' in page.locator('#help').inner_text()
    page.get_by_role('button',name='R2 推迟').focus();page.get_by_role('button',name='R2 推迟').press('Enter');assert page.evaluate('document.activeElement.getAttribute("aria-label")')=='R2 推迟';page.locator('#undo').click();assert page.evaluate('starts[1]')==0
    page.locator('#play').click();page.wait_for_timeout(520);assert page.evaluate('tick')>=1;page.locator('#play').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
    assert not errors,errors
    print('PASS: 5/5 levels solved through actual controls, hint, undo, time replay, 390px no overflow, page errors 0. Solutions:',solutions)
    b.close()

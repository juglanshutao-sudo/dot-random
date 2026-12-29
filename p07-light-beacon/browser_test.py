from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900})
    errors=[];page.on('pageerror',lambda ex:errors.append(str(ex)))
    page.goto((ROOT/'index.html').as_uri())
    assert page.locator('#status').inner_text()=='0 / 1 信标已亮'
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    plans=page.evaluate('LEVELS.map(l=>solve(l))');assert all(plans),plans
    assert page.evaluate('LEVELS[4].pieces.filter(p=>p[2]==="s").length===3') and page.evaluate('LEVELS[4].desc.includes("三个分束器")')
    assert page.evaluate('LEVELS.every(l=>!trace(l,l.pieces.map(p=>p[3])).win)')
    for i,sol in enumerate(plans):
        page.locator('#levels button').nth(i).click()
        pieces=page.evaluate('LEVELS[lev].pieces');orient=page.evaluate('orient.slice()')
        for j,a in enumerate(sol):
            if a!=orient[j]:
                x,y=pieces[j][:2];page.locator('[data-coord="'+str(x)+','+str(y)+'"]').click()
        assert '全部信标点亮' in page.locator('#status').inner_text()
    page.screenshot(path=str(ROOT/'evidence/solved.png'),full_page=True)
    page.locator('#levels button').nth(0).click();page.locator('#hint').click();assert '试试' in page.locator('#hintText').inner_text()
    m=page.locator('[data-coord="2,2"]');m.focus();m.press('Enter');assert '全部信标点亮' in page.locator('#status').inner_text();page.locator('#undo').click();assert page.locator('#status').inner_text()=='0 / 1 信标已亮'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth');page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
    # finite state cap: each cell can be visited with at most 4 directions
    assert page.evaluate('LEVELS.every(l=>trace(l,solve(l)).states<=4*l.n*l.n)')
    assert not errors,errors
    print('PASS: all 5/5 levels solved with clicks, keyboard Enter, hint, undo, finite state bound, responsive, page errors 0. Plans:',plans)
    b.close()

import os, json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path.cwd()
kind=p.name[:3]
errors=[]
with sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path=os.environ.get("CHROME_BIN","/usr/bin/chromium"), args=["--no-sandbox"])
    page=browser.new_page(viewport={"width":1280,"height":1000},accept_downloads=True)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((p/'index.html').as_uri())
    page.wait_for_function("document.querySelector('#metrics').innerText.length>5")
    assert not errors,errors
    before=page.locator('#metrics').inner_text()
    def dl():
        with page.expect_download() as info:
            page.click('#export')
        data=Path(info.value.path()).read_text()
        assert len(data.splitlines())>3 and ',' in data.splitlines()[0]
        return len(data.splitlines())
    if kind=='p01':
        assert "一致载荷误差" in before
        assert page.locator('#result tr').count()==8
        page.click('#node')
        assert "50%" in page.locator('#apos').inner_text()
        assert "0" in page.locator('#metrics').inner_text()
        assert dl()>400
        page.locator('#E').fill('0');page.click('#run')
        assert page.locator('#status').get_attribute('data-error') is not None
        assert page.locator('#export').is_disabled()
        page.locator('#E').fill('200');page.locator('#a').fill('37');page.click('#run')
    elif kind=='p02':
        assert "可达" in before
        d=page.locator('#diagram').inner_html()
        page.locator('#sign').select_option('-1')
        assert page.locator('#diagram').inner_html()!=d
        page.click('#play');page.wait_for_timeout(190);page.click('#play');assert page.locator('#angle').input_value()!='40'
        assert dl()==362
        page.click('#preset');page.locator('#angle').fill('180')
        page.wait_for_timeout(50)
        assert '不可达' in page.locator('#metrics').inner_text()
        page.locator('#d').fill('120');page.locator('#a').fill('40');page.locator('#b').fill('115');page.locator('#c').fill('90');page.locator('#angle').fill('40');page.click('#run')
    elif kind=='p03':
        assert page.locator('#result tr').count()==4
        assert dl()==5
        page.locator('#typ').select_option('3.3333333333333335')
        assert page.locator('#metrics').inner_text()!=before
        page.locator('#csv').fill('hours,rpm,load_kn\n1,,2');page.click('#run');assert page.locator('#status').get_attribute('data-error') is not None and page.locator('#export').is_disabled()
        page.locator('#typ').select_option('3');page.click('#demo')
    elif kind=='p04':
        assert 'RMSE' in before
        assert dl()==202
        page.click('#bad');assert page.locator('#metrics').inner_text()!=before
        page.locator('details summary').click();page.locator('#csv').fill('time_s,position_mm\n0,0\n1,1\n2,4\n3,9\n4,16\n5,25\n6,36');page.locator('#w').select_option('7');page.click('#import')
        assert '中点拟合噪声增益' in page.locator('#metrics').inner_text();assert dl()==8
        page.locator('#csv').fill('time_s,position_mm\n0,1\n1,2\n1,3\n2,3\n3,5');page.click('#import');assert page.locator('#status').get_attribute('data-error') is not None
        page.locator('#freq').fill('1');page.locator('#noise').fill('.15');page.locator('#w').select_option('11');page.click('#demo');page.locator('details summary').click()
    if kind=='p01':
        for field,bad,restore in [('L','1e-300','2'),('E','1e-320','200')]:
            page.locator('#'+field).fill(bad)
            assert page.locator('#export').is_disabled()
            page.click('#run');assert page.locator('#export').is_disabled() and page.locator('#status').get_attribute('data-error') is not None
            page.locator('#'+field).fill(restore);page.click('#run')
            assert not page.locator('#export').is_disabled()
    elif kind=='p02':
        page.locator('#d').fill('100');assert page.locator('#export').is_disabled() and page.locator('#play').is_disabled()
        for field,val in [('a','100'),('b','80'),('c','90'),('angle','0')]:page.locator('#'+field).fill(val)
        page.click('#run');assert '不可达' in page.locator('#metrics').inner_text()
        for field,val in [('d','120'),('a','40'),('b','115'),('c','90'),('angle','40')]:page.locator('#'+field).fill(val)
        page.click('#run');assert not page.locator('#export').is_disabled()
    elif kind=='p03':
        page.locator('#C').fill('33');assert page.locator('#export').is_disabled()
        page.click('#run');assert not page.locator('#export').is_disabled()
        page.locator('#C').fill('32');page.click('#run')
    elif kind=='p04':
        page.locator('#noise').fill('.16');assert page.locator('#export').is_disabled();page.click('#demo');assert not page.locator('#export').is_disabled()
        page.locator('#w').select_option('5');assert page.locator('#export').is_disabled();page.click('#recalc');assert not page.locator('#export').is_disabled()
        page.locator('details summary').click()
        for vals in [[f"{i*1e-320},{i}" for i in range(5)], [f"{i},{1e308 if i%2 else -1e308}" for i in range(5)]]:
            page.locator('#csv').fill('time_s,position_mm\n'+'\n'.join(vals));page.click('#import');assert page.locator('#export').is_disabled() and page.locator('#status').get_attribute('data-error') is not None
        page.locator('#noise').fill('.15');page.locator('#w').select_option('11');page.click('#demo');page.locator('details summary').click()
    assert not errors,errors
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    page.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({"width":390,"height":844})
    page.wait_for_timeout(100)
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),page.evaluate('[document.documentElement.scrollWidth,innerWidth]')
    page.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
    print(json.dumps({"browser":browser.version,"desktop":1280,"mobile":390,"pageErrors":errors,"entryMetrics":before,"result":"PASS: true entry, parameter changes, export, errors, responsive"} ,ensure_ascii=False))
    browser.close()

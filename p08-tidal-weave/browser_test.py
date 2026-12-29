from pathlib import Path
import os,json,xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':880},accept_downloads=True)
    errors=[];page.on('pageerror',lambda ex:errors.append(str(ex)))
    page.goto((ROOT/'index.html').as_uri())
    assert page.evaluate('result.count===116')
    assert page.evaluate('pattern(cfg).svg===pattern(cfg).svg')
    assert page.evaluate('pattern({...cfg,phase:0}).svg!==pattern({...cfg,phase:50}).svg')
    assert page.evaluate('result.paths.every(p=>!p.d.includes("NaN"))')
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    page.locator('#pal').select_option('indigo');page.wait_for_timeout(250)
    assert page.evaluate('cfg.pal')=='indigo'
    phase=page.evaluate('cfg.phase');page.locator('#animate').click();page.wait_for_timeout(400);page.locator('#animate').click()
    assert page.evaluate('cfg.phase')!=phase
    with page.expect_download() as d:page.locator('#export').click()
    d.value.save_as(str(ROOT/'evidence/weave.svg'));assert ET.parse(ROOT/'evidence/weave.svg').getroot().tag.endswith('svg')
    with page.expect_download() as d:page.locator('#recipe').click()
    d.value.save_as(str(ROOT/'evidence/recipe.json'));cfg=json.loads((ROOT/'evidence/recipe.json').read_text());assert cfg==page.evaluate('cfg')
    page.locator('#seed').fill('42');page.wait_for_timeout(150)
    page.locator('#recipeFile').set_input_files(str(ROOT/'evidence/recipe.json'))
    page.wait_for_timeout(250);assert page.evaluate('cfg')==cfg
    page.locator('#recipeFile').set_input_files({'name':'bad.json','mimeType':'application/json','buffer':b'{"seed":-1}'})
    page.wait_for_timeout(150);assert '无法恢复' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
    assert not errors,errors
    print('PASS: deterministic SVG, phase mutation, finite paths, palette, play/pause, SVG and JSON downloads, recipe restore/invalid rejection, 390px no overflow and zero page errors.')
    b.close()

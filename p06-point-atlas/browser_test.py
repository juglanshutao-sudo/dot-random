from pathlib import Path
import os,json,csv
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':980},accept_downloads=True)
    errors=[];page.on('pageerror',lambda ex:errors.append(str(ex)))
    page.goto((ROOT/'index.html').as_uri())
    assert page.locator('#plots svg').count()==3
    assert page.evaluate('points.every(ps=>ps.length===100)')
    assert page.evaluate('methods.every(m=>JSON.stringify(sample(m,64,17))===JSON.stringify(sample(m,64,17)))')
    assert page.evaluate('methods.every(m=>sample(m,36,123).every(p=>p.every(v=>v>=0&&v<1)))')
    assert page.evaluate('assess([[0,0],[1,0]],2).mean===1')
    page.locator('#bench').click()
    assert page.evaluate('rows.length')==48
    rows=page.evaluate('rows');(ROOT/'evidence/experiment.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    assert page.locator('#result tbody tr').count()==3
    with page.expect_download() as d:page.locator('#csv').click()
    d.value.save_as(str(ROOT/'evidence/benchmark.csv')); csv_rows=list(csv.DictReader(open(ROOT/'evidence/benchmark.csv')));assert len(csv_rows)==48
    with page.expect_download() as d:page.locator('#export').click()
    d.value.save_as(str(ROOT/'evidence/atlas.svg'));assert (ROOT/'evidence/atlas.svg').read_text().count('<circle')==300
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    page.locator('#seed').fill('42'); page.locator('#generate').click();assert page.evaluate('cfg.seed')==42 and page.locator('#csv').is_disabled()
    page.locator('#count').select_option('36');page.locator('#generate').click();assert page.evaluate('points.every(ps=>ps.length===36)')
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
    assert not errors,errors
    for method in ['uniform','strata','best']:
        a=[r for r in rows if r['method']==method]
        print(method,{k:round(sum(r[k] for r in a)/len(a),5) for k in ['mean','min','cv','max']})
    print('PASS: deterministic coordinates, 2-point analytical mean, 16-seed experiment 48 rows, CSV & SVG downloads, regenerate, no overflow, page errors 0')
    b.close()

from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
R=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 q=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.goto((R/'index.html').as_uri())
 assert q.locator('.tile').count()==3 and q.locator('.tile .warn').count()==1
 q.locator('#fail').click();assert '不可达' in q.locator('#status').inner_text() and q.locator('.tile .warn').count()==3
 q.locator('#restore').click();q.locator('#experiment').click();q.wait_for_function("document.querySelector('#exportExperiment').disabled===false")
 with q.expect_download() as d:q.locator('#exportExperiment').click()
 d.value.save_as(R/'evidence/experiment.json');j=json.loads((R/'evidence/experiment.json').read_text());assert len(j['rows'])==160 and not j['invalid'] and j['hslSuccess']==j['blendSuccess']
 with q.expect_download() as d:q.locator('#save').click()
 d.value.save_as(R/'evidence/proof.json');assert json.loads((R/'evidence/proof.json').read_text())['hsl']['ratio']>=4.5
 q.screenshot(path=R/'evidence/desktop.png',full_page=True)
 q.locator('#seed').fill('');assert q.locator('#exportExperiment').is_disabled()
 q.locator('#experiment').click();assert q.locator('#exportExperiment').is_disabled() and '不能为空' in q.locator('#experimentResult').inner_text()
 q.locator('#seed').fill('0');q.locator('#count').fill('');q.locator('#experiment').click();assert q.locator('#exportExperiment').is_disabled() and '不能为空' in q.locator('#experimentResult').inner_text()
 q.locator('#count').fill('1');q.locator('#experiment').click();assert q.locator('#exportExperiment').is_enabled() and '1 对' in q.locator('#experimentResult').inner_text()
 q.locator('#seed').fill('42');q.locator('#count').fill('160');assert q.locator('#exportExperiment').is_disabled();q.locator('#experiment').click();assert q.locator('#exportExperiment').is_enabled()
 q.locator('#fg').fill('#ZZZZZZ');q.locator('#run').click();assert q.locator('#save').is_disabled();q.locator('#restore').click()
 q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=R/'evidence/mobile.png',full_page=True)
 assert not errors,errors;print('PASS: contrast check and unreachable example, fixed-seed 160-pair actual JSON downloads verified, malformed hex and blank seed/sample rejection, valid seed0, stale experiment clearing, 390px no overflow; page errors 0');print({k:v for k,v in j.items() if k!='rows'});b.close()

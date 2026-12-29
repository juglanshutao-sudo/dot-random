from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
R=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/workspace/shared/dot-random-browser/chromium'),args=['--no-sandbox'])
 q=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.goto((R/'index.html').as_uri())
 assert q.locator('#front').inner_text()!='没有待复习卡'
 q.locator('#reveal').click();assert q.locator('#answer').is_visible();q.screenshot(path=R/'evidence/desktop.png',full_page=True)
 q.locator('#day').fill('2024-02-28');q.locator('#editFront').fill('Leap day?');q.locator('#editBack').fill('2024-02-29');q.locator('#add').click()
 assert q.locator('#front').inner_text()=='Leap day?';q.locator('#reveal').click();q.locator('[data-rating=good]').click();assert '2024-03-02' in q.locator('#status').inner_text()
 assert q.locator('#reveal').is_disabled()
 q.locator('#cards .row').filter(has_text='Leap day?').get_by_role('button',name='编辑').click();assert '2024-03-02' in q.locator('#history').inner_text()
 q.locator('#editFront').fill('Edited');q.locator('#update').click()
 with q.expect_download() as d:q.locator('#save').click()
 d.value.save_as(R/'evidence/deck.json');j=json.loads((R/'evidence/deck.json').read_text());c=next(x for x in j['cards'] if x['front']=='Edited');assert c['due']=='2024-03-02' and c['history'][0]['rating']=='good'
 q.locator('#load').set_input_files(R/'evidence/deck.json');q.wait_for_function("document.querySelector('#status').textContent.includes('已导入')")
 q.locator('#day').fill('2024-03-02');assert q.locator('#front').inner_text()=='Edited'
 q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=R/'evidence/mobile.png',full_page=True)
 assert not errors,errors;print('PASS: answer/review, leap date scheduling, same-day lock, edit preserving history, real JSON download/reopen, 390px no overflow; page errors 0');b.close()

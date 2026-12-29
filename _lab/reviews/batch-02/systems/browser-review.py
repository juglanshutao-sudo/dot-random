import os,json,tempfile,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[4]
projects={'P25':'p25-review-deck','P26':'p26-dimension-check','P28':'p28-document-diff'}
with tempfile.TemporaryDirectory() as temp,sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 results={}
 for slot,name in projects.items():
  isolated=Path(temp)/name
  shutil.copytree(ROOT/name,isolated)
  page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto((isolated/'index.html').as_uri())
  def download(selector):
   with page.expect_download() as d:page.locator(selector).click()
   return Path(d.value.path()).read_text()
  def upload(sel,name,content):
   page.locator(sel).set_input_files({"name":name,"mimeType":"application/json" if name.endswith(".json") else "text/plain","buffer":content})
  if slot=='P25':
   deck={"version":1,"cards":[{"id":"q","front":"Independent Q","back":"Independent A","level":1,"due":"2024-02-29","history":[]}]}
   upload('#load','deck.json',json.dumps(deck).encode());page.wait_for_function("document.getElementById('status').textContent.includes('已导入')")
   page.locator('#day').fill('2024-03-10')
   assert page.locator('#front').inner_text()=='Independent Q' and not page.locator('#ratings').is_visible()
   page.locator('#reveal').click();assert page.locator('#answer').is_visible()
   page.locator('[data-rating=good]').click();assert '0 张到期' in page.locator('#queueTitle').inner_text()
   saved=json.loads(download('#save'));c=saved['cards'][0];assert c['level']==2 and c['due']=='2024-03-17' and c['history'][0]['day']=='2024-03-10'
   page.locator('#cards button').first.click();page.locator('#editFront').fill('Edited independent question');page.locator('#update').click()
   modified=json.loads(download('#save'));assert modified['cards'][0]['history']==c['history'] and modified['cards'][0]['front']=='Edited independent question'
   upload('#load','saved.json',json.dumps(modified).encode());page.wait_for_function("document.getElementById('status').textContent.includes('已导入')")
   page.locator('#day').fill('2024-03-17');assert page.locator('#front').inner_text()=='Edited independent question'
   results[slot]={'level':c['level'],'due':c['due'],'history_preserved':True,'roundtrip':True}
  elif slot=='P26':
   page.locator('#vars').fill('charge=C\npower=W')
   page.locator('#eqs').fill('J=V*charge\nN=kg*m/s^2\nA=power/V\nm=s\nJ=not_defined')
   assert page.locator('#save').is_disabled()
   page.locator('#run').click();saved=json.loads(download('#save'));assert [r.get('result',{}).get('equal') for r in saved['records']]==[True,True,True,False,None]
   upload('#load','check.json',json.dumps(saved).encode());page.wait_for_function("document.getElementById('status').textContent.includes('3 / 5')")
   assert json.loads(download('#save'))==saved
   results[slot]={'equal':[r.get('result',{}).get('equal') for r in saved['records']],'roundtrip':True}
  else:
   a='甲\r\n同\r\n\r\nA  B\r\n尾\r\n';c='甲\n同\nA\tB\n尾'
   upload('#oldFile','before.txt',a.encode());page.wait_for_function("document.getElementById('old').value.includes('A  B')")
   upload('#newFile','after.txt',c.encode());page.wait_for_function("document.getElementById('new').value.includes('A\\tB')")
   assert page.locator('#save').is_disabled()
   page.locator('#run').click();saved=json.loads(download('#save'));ops=saved['result']['ops']
   assert '\n'.join(x['value'] for x in ops if x['kind']!='insert')==a.replace('\r\n','\n')
   assert '\n'.join(x['value'] for x in ops if x['kind']!='delete')==c
   page.locator('#whitespace').check();page.locator('#onlyChanges').check();assert json.loads(download('#save'))==saved
   text=download('#report');assert '\\t' in text and 'A  B' in text
   upload('#oldFile','bad.txt',b'\xff');page.wait_for_function("document.getElementById('status').textContent.length>0")
   results[slot]={'counts':saved['result']['counts'],'exact_replay':True,'view_does_not_mutate_export':True,'invalid_file_input_status':page.locator('#status').inner_text()}
  page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(100)
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),slot
  assert not errors,errors;results[slot]['no_horizontal_overflow']=True;results[slot]['page_errors']=errors;page.close()
 b.close()
 print(json.dumps(results,ensure_ascii=False,indent=2))

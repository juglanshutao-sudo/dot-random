import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 data=json.loads((p/'levels.json').read_text())
 for i,d in enumerate(data):
  page.locator('#level').select_option(str(i));page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#p0').click();page.locator('#p15').click();assert not page.locator('.covered').count()
  for r,c,R,C in d['solution']:
   page.locator('#p'+str(r*4+c)).click();page.locator('#p'+str(R*4+C)).click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text() and page.locator('.covered').count()==16
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.covered').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

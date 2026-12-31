import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 data=json.loads((p/'levels.json').read_text())
 for i,lev in enumerate(data):
  page.locator('#level').select_option(str(i));page.locator('#check').click(); assert '完成' not in page.locator('#status').inner_text()
  for j in lev['solution']:page.locator('#p'+str(j)).click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text()
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.black').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

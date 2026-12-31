import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 data=json.loads((p/'levels.json').read_text())
 for i,lev in enumerate(data):
  page.locator('#level').select_option(str(i));page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  ci=lev['clues'][0][0];page.locator('#p'+str(ci)).click();assert page.locator('.ray').count()>0 and page.locator('.hole').count()==0
  for j in lev['solution']:page.locator('#p'+str(j)).click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text() and page.locator('.ok').count()==8 and page.locator('.satisfied').count()==len(lev['clues'])
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.hole').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

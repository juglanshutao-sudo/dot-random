import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 data=json.loads((p/'levels.json').read_text())
 for i,lev in enumerate(data):
  page.locator('#level').select_option(str(i));page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  ci,c=lev['clues'][0];page.locator('#p'+str(ci)).click();assert '看见 0 格' in page.locator('#status').inner_text();assert page.locator('.black').count()==0
  for j in lev['solution']:page.locator('#p'+str(j)).click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text()
  page.locator('#p'+str(ci)).click();assert f'看见 {c} 格' in page.locator('#status').inner_text() and page.locator('.ray').count()>0
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.black').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

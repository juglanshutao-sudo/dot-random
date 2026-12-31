import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 data=json.loads((p/'levels.json').read_text())
 for i,lev in enumerate(data):
  page.locator('#level').select_option(str(i));page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  clues=dict(lev['clues']);ci=next(iter(clues));page.locator('#p'+str(ci)).click();assert '不能修改' in page.locator('#status').inner_text()
  for j,v in enumerate(lev['solution']):
   if j not in clues:
    for _ in range(v):page.locator('#p'+str(j)).click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text()
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.fill').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 D=json.loads((p/'levels.json').read_text())
 for i,d in enumerate(D):
  page.locator('#level').select_option(str(i));page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  ci,val=next((k,v) for k,v in d['clues'] if v!='?' and v>0)
  page.locator('#p'+str(ci)).click();assert '总面积 0' in page.locator('#status').inner_text()
  for j in d['solution']:page.locator('#p'+str(j)).click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text()
  page.locator('#p'+str(ci)).click();assert f'总面积 {val}' in page.locator('#status').inner_text() and page.locator('.ray').count()==val
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.black').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

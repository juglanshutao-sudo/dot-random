import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 D=json.loads((p/'levels.json').read_text())
 for i,d in enumerate(D):
  page.locator('#level').select_option(str(i));page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  before=page.locator('.locked').count();assert before<16
  for k,group in enumerate(d['solution']):
   page.locator('#c'+str(k)).click();ch=chr(65+k)
   for j in group:
    loc=page.locator('#p'+str(j))
    if loc.inner_text()=='·':loc.click()
    assert loc.inner_text()==ch
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text() and '16/16' in page.locator('#count').inner_text()
  page.locator('#undo').click();page.locator('#check').click();assert '完成' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.filled').count()==before
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

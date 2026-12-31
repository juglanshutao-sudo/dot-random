import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 def click(c):page.locator('#c'+str(c)).click()
 for c in [0,0,0,0,0,0]:click(c)
 assert page.locator('#c0').is_disabled();assert page.locator('.red').count()==3 and page.locator('.yellow').count()==3
 page.locator('#reset').click()
 fixtures=json.loads((p/'fixtures.json').read_text())
 for seq in [[0,1,0,1,0,1,0],fixtures['win8'],fixtures['draw']]:
  for c in seq:click(c)
  if len(seq)==42:assert '满盘和棋' in page.locator('#status').inner_text()
  else:assert '获胜' in page.locator('#status').inner_text() and page.locator('.win').count()>=4
  assert all(page.locator('#c'+str(c)).is_disabled() for c in range(7))
  page.locator('#undo').click();assert '获胜' not in page.locator('#status').inner_text() and '和棋' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.red').count()==0 and page.locator('.yellow').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

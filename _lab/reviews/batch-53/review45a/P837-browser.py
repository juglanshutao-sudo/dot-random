from pathlib import Path
import runpy,sys,json
solver=runpy.run_path(str(Path(__file__).with_name('sashigane-oracle.py')))['solve']
def exercise(page,p):
 def enter(g):
  for i in g:page.locator('#p'+str(i)).click()
 enter([0,1,4]);assert '非法' in page.locator('#status').inner_text()
 for i,l in enumerate(json.loads((p/'levels.json').read_text())):
  page.locator('#level').select_option(str(i));page.locator('#reset').click()
  s=solver(l,2);assert len(s)==1
  for g in s[0]:enter(g)
  page.locator('#check').click();assert '全部 L 区域合法' in page.locator('#status').inner_text()
  assert page.locator('.filled').count()==l['n']**2
  page.locator('#undo').click();page.locator('#check').click();assert '尚未' in page.locator('#status').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

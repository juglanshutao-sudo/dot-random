from pathlib import Path
import sys,runpy,json
solve=runpy.run_path(str(Path(__file__).with_name('nurimisaki-oracle.py')))['solve']
def exercise(page,p):
 for j,l in enumerate(json.loads((p/'levels.json').read_text())):
  page.locator('#level').select_option(str(j));page.locator('#reset').click();s=solve(l);assert len(s)==1
  assert page.locator('.clue:disabled').count()==len(l['clues'])
  for i,v in enumerate(s[0]):
   if str(i) in l['clues']:continue
   b=page.locator('#p'+str(i));b.click()
   if v==0:b.click()
  page.locator('#check').click();assert '完成' in page.locator('#status').inner_text()
  page.locator('#undo').click();page.locator('#check').click();assert '尚未' in page.locator('#status').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

from pathlib import Path
import sys,json,runpy
solve=runpy.run_path(str(Path(__file__).with_name('heteromino-oracle.py')))['exact_cover']
def exercise(page,p):
 levels=json.loads((p/'levels.json').read_text())
 def enter(g):
  for i in g:page.locator('#p'+str(i)).click()
  page.locator('#commit').click()
 enter([0,3,14]);assert '正交连通' in page.locator('#status').inner_text()
 page.locator('#clear').click();page.locator('#level').select_option('2')
 enter([16,17,18]);enter([21,22,23]);assert '方向相同' in page.locator('#status').inner_text()
 for i,l in enumerate(levels):
  page.locator('#level').select_option(str(i));page.locator('#reset').click();n=l['n']
  s=solve([divmod(j,n) for j in range(n*n) if j not in l['black']]);assert len(s)==1
  for g in s[0]:enter([a*n+b for a,b in g])
  page.locator('#check').click();assert '全部规则满足' in page.locator('#status').inner_text()
  page.locator('#undo').click();page.locator('#check').click();assert '尚未' in page.locator('#status').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P597-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levs=json.loads((p/'levels.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,l in enumerate(levs):
   pg.locator('#level').select_option(str(k));pg.locator('#check').click();assert '尚未' in pg.locator('#status').inner_text()
   i=l['c'].index(next(x for x in l['c'] if x));pg.locator(f'#c{i}').click();assert '固定' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();pg.locator('#undo').click()
   sol=R.solve(l)[0][0]
   for i,v in enumerate(sol):
    if l['c'][i]:continue
    pg.locator('#c'+str(i)).click();assert pg.locator('#d'+str(v)).is_enabled();pg.locator('#d'+str(v)).click()
   assert '恭喜' in pg.locator('#status').inner_text() and pg.locator('#board .bad').count()==0
   assert list(map(int,pg.locator('#board .cell').all_inner_texts()))==sol
   pg.locator('#undo').click();pg.locator('#check').click();assert '尚未' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert '恭喜' in pg.locator('#status').inner_text()
   pg.locator('#reset').click();assert pg.locator('#undo').is_disabled()
  print('PASS actual offline',w,'four independent full solutions, fixed clues/digit availability, hint/undo/check/reset')

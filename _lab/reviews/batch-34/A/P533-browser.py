from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P533-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levels=json.loads((p/'levels.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,lev in enumerate(levels):
   pg.locator('#level').select_option(str(k));g=lev['g'];a=R.solve(g)[0][0]
   assert pg.locator('#board button:disabled').count()==g.count(-1)
   pg.locator('#check').click();assert '尚未' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert not pg.locator('#undo').is_disabled();pg.locator('#undo').click();assert pg.locator('#undo').is_disabled()
   for t in (1,2):
    pg.locator(f'button[data-t="{t}"]').click()
    for i,v in enumerate(a):
     if v==t: pg.locator(f'#c{i}').click()
   assert '恭喜' in pg.locator('#status').inner_text()
   for i,v in enumerate(a):assert pg.locator(f'#c{i}').inner_text()==['','○','●'][v]
   pg.locator('#undo').click();pg.locator('#check').click();assert '尚未' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert '恭喜' in pg.locator('#status').inner_text()
   pg.locator('#reset').click();assert pg.locator('#undo').is_disabled()
  print('PASS actual offline',w,'all four independent solves, obstacle, hint/undo/recheck/reset, glyphs')

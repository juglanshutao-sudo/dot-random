from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P565-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levs=json.loads((p/'levels.json').read_text());sol=[R.solve(l)[0][0] for l in levs]
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,l in enumerate(levs):
   pg.locator('#level').select_option(str(k));pg.locator('#check').click();assert '尚不正确' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert pg.locator('#board [aria-pressed="true"]').count()==1;pg.locator('#undo').click()
   for i,v in enumerate(sol[k]):
    if v:pg.locator(f'#c{i}').click()
   assert '恭喜' in pg.locator('#status').inner_text() and pg.locator('#board .clue.ok').count()==10
   assert pg.locator('#board .cell').evaluate_all('(xs)=>xs.map(e=>+(e.getAttribute("aria-pressed")==="true"))')==sol[k]
   pg.locator('#undo').click();pg.locator('#check').click();assert '尚不正确' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert '恭喜' in pg.locator('#status').inner_text()
   pg.locator('#reset').click();assert pg.locator('#board [aria-pressed="true"]').count()==0 and pg.locator('#undo').is_disabled()
  print('PASS actual offline',w,'four independent full solutions and row/column counters, hint/undo/check/reset')

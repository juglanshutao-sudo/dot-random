from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P645-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levs=json.loads((p/'levels.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,l in enumerate(levs):
   pg.locator('#level').select_option(str(k));pg.locator('#check').click();assert '尚不满足' in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell:disabled').count()==16-len(l['c'])
   pg.locator('#hint').click();assert pg.locator('#board [aria-pressed="true"]').count()==1;pg.locator('#undo').click()
   sol=R.solve(l)[0][0]
   for i in sol:pg.locator('#c'+str(i)).click()
   assert '恭喜' in pg.locator('#status').inner_text();assert pg.locator('#board [aria-pressed="true"]').evaluate_all('(xs)=>xs.map(e=>+e.id.slice(1))')==sol
   pg.locator('#undo').click();pg.locator('#check').click();assert '尚不满足' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert '恭喜' in pg.locator('#status').inner_text();pg.locator('#reset').click();assert pg.locator('#undo').is_disabled()
  print('PASS actual offline',w,'all four independent unique puzzles with disabled non-circles, actual pressed black circles, hint undo check reset')

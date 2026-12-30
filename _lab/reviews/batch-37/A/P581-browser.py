from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P581-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levs=json.loads((p/'levels.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,l in enumerate(levs):
   pg.locator('#level').select_option(str(k));pg.locator('#check').click();assert '未满足' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert pg.locator('#board .owned').count()>0;pg.locator('#undo').click();assert pg.locator('#board .owned').count()==0
   sol=R.solve(l)[0][0]
   for i,q in enumerate(sol):
    pg.locator(f'#c{l["clues"][i]}').click()
    for d,n in enumerate(q):
     if n:pg.locator(f'#c{R.ray(l,i,d)[n-1]}').click()
   assert '恭喜' in pg.locator('#status').inner_text() and pg.locator('#board .owned').count()==16-len(l['clues'])
   s=R.state(l,sol)
   for i,z in enumerate(s['own']):
    if z>=0:assert pg.locator(f'#c{i}').inner_text()==['↑','→','↓','←'][z%4]
   pg.locator('#clear').click();pg.locator('#check').click();assert '未满足' in pg.locator('#status').inner_text()
   pg.locator('#undo').click();pg.locator('#check').click();assert '恭喜' in pg.locator('#status').inner_text()
   pg.locator('#reset').click();assert pg.locator('#board .owned').count()==0
  print('PASS actual offline',w,'four independent full solutions, arrows and coverage, hint/undo/clear/check/reset')

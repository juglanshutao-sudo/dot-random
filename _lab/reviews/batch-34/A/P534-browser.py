from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P534-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();cases=json.loads(Path(__file__).with_name('P534-replays.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for case in cases:
   pg.locator('#reset').click();s=R.start()
   for i,j in case['path']:
    pg.locator(f'#c{i}').click();actual=pg.locator('.cell.target').evaluate_all('(els)=>els.map(e=>+e.id.slice(1)).sort((a,b)=>a-b)')
    assert actual==R.ends(s,i)
    pg.locator(f'#c{j}').click();s=R.play(s,i,j)
   assert s['win']==case['win'];assert ('蓝方' if s['win']==1 else '橙方')+'获胜' in pg.locator('#status').inner_text()
   pieces=pg.locator('#board .cell').all_inner_texts();assert pieces==[['','蓝','橙','N'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text()
  print('PASS actual offline',w,len(cases),'terminal replays, all target markers, colors, undo/reset')

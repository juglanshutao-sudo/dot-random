from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P566-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();records=json.loads(Path(__file__).with_name('P566-replays.json').read_text());chosen=[]
for win in (1,2,3):
 opts=[case for case in records if case['win']==win]
 if opts:chosen.append(min(opts,key=lambda x:len(x['path'])))
for w in [320,1440]:
 with page_at(p,w) as pg:
  for case in chosen:
   pg.locator('#reset').click();s=R.start();cap=flight=0
   # Full actual DOM clicks batched per step in browser; no use candidate functions from harness.
   for i,j in case['path']:
    if i>=0:pg.locator(f'#c{i}').click()
    actual=pg.locator('.cell.target').evaluate_all('(xs)=>xs.map(e=>+e.id.slice(1)).sort((a,b)=>a-b)')
    assert actual==sorted(v for u,v in R.moves(s) if u==i),(i,j,actual,R.moves(s))
    cap+=i==-2;flight+=i>=0 and s['b'].count(s['turn'])==3;pg.locator(f'#c{j}').click();s=R.play(s,i,j)
   assert s['win']==case['win'] and ['','米色获胜','蓝色获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','米','蓝'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text() and '和棋' not in pg.locator('#status').inner_text()
   print('PASS actual offline',w,'ending',case['win'],len(case['path']),'actions',cap,'captures',flight,'flights')

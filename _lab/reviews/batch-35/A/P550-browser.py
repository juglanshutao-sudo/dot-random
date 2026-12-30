from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P550-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();records=json.loads(Path(__file__).with_name('P550-replays.json').read_text())
# shortest independent replay for each victory color or draw, prioritizing capture chain.
chosen=[]
for win in (1,2,3):
 opts=[case for case in records if case['win']==win]
 if opts:chosen.append(min(opts,key=lambda x:len(x['path'])))
for w in [320,1440]:
 with page_at(p,w) as pg:
  for case in chosen:
   pg.locator('#reset').click();s=R.start();forced=0
   for i,j in case['path']:
    pg.locator(f'#c{i}').click();ms=R.moves(s);actual=pg.locator('.cell.target').evaluate_all('(xs)=>xs.map(e=>+e.id.slice(1)).sort((a,b)=>a-b)');assert actual==sorted(m[1] for m in ms if m[0]==i)
    pg.locator(f'#c{j}').click();s=R.play(s,i,j)
    if s['forced']>=0 and not s['win']:
     forced+=1;assert '继续连吃' in pg.locator('#status').inner_text()
     assert pg.locator('.cell.sel').get_attribute('id')=='c'+str(s['forced'])
   assert s['win']==case['win'];assert ['','米色获胜','蓝灰获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','米','蓝'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text() and '和棋' not in pg.locator('#status').inner_text()
   print('PASS actual offline',w,'ending',case['win'],len(case['path']),'plies',forced,'continuations')

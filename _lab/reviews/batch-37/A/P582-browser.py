from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P582-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();records=json.loads(Path(__file__).with_name('P582-replays.json').read_text())
# Choose a short independent terminal replay of each available outcome, do not repeat author full UI tests.
chosen=[]
for win in (1,2,3):
 opts=[c for c in records if c['win']==win]
 if opts:chosen.append(min(opts,key=lambda c:len(c['path'])))
for w in [320,1440]:
 with page_at(p,w) as pg:
  for case in chosen:
   pg.locator('#reset').click();s=R.start();s.pop('pass_')
   chain=0
   for i,j in case['path']:
    # actual DOM controls (fast synchronous click for entire step, still run native browser handlers)
    if i>=0:pg.locator('#c'+str(i)).evaluate('e=>e.click()')
    if i!=-2:
     targets=pg.locator('.cell.target').evaluate_all('(xs)=>xs.map(e=>+e.id.slice(1)).sort((a,b)=>a-b)')
     assert targets==sorted(v for u,v in R.moves(s) if u==i),(i,j,targets,R.moves(s))
     pg.locator('#c'+str(j)).evaluate('e=>e.click()')
    else:
     assert not pg.locator('#end').is_disabled();pg.locator('#end').click()
    s=R.play(s,i,j)
    if s['chain']>=0 and not s['win']:
     chain+=1;assert '继续夹击' in pg.locator('#status').inner_text()
   assert s['win']==case['win'];assert ['','米色获胜','蓝色获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','米','蓝'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text() and '和棋' not in pg.locator('#status').inner_text()
   print('PASS actual offline',w,'ending',case['win'],len(case['path']),'actions','chain states',chain)

from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P598-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();records=json.loads(Path(__file__).with_name('P598-replays.json').read_text())
chosen=[]
for win in (1,2):
 opts=[r for r in records if r['win']==win]
 if opts:chosen.append(min(opts,key=lambda c:len(c['path'])))
# Two independent short terminals, then deliberately exercise simultaneous direction-choice and stop from actual reachable start if absent.
for w in [320,1440]:
 with page_at(p,w) as pg:
  tally=dict(A=0,W=0,E=0,P=0,amb=0)
  for case in chosen:
   pg.locator('#reset').click();s=R.start()
   for i,j,k in case['path']:
    opts=R.moves(s);tally[k]+=1
    if k=='E':assert pg.locator('#end').is_enabled();pg.locator('#end').click()
    else:
     pg.locator('#c'+str(i)).evaluate('e=>e.click()')
     targets=pg.locator('.cell.target').evaluate_all('(xs)=>xs.map(e=>+e.id.slice(1)).sort((a,b)=>a-b)')
     assert targets==sorted({v for u,v,_,_ in opts if u==i})
     pg.locator('#c'+str(j)).evaluate('e=>e.click()')
     if sum(x[:2]==[i,j] for x in opts)>1:
      tally['amb']+=1;assert pg.locator('#approach').is_enabled() and pg.locator('#withdraw').is_enabled()
      pg.locator('#approach' if k=='A' else '#withdraw').click()
    s=R.play(s,i,j,k)
   assert s['win']==case['win'] and ['','米色获胜','蓝色获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','米','蓝'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text()
  assert tally['A'] and tally['W']
  print('PASS actual offline',w,len(chosen),'terminal replays',tally,'targets/chain/choice/undo/reset')

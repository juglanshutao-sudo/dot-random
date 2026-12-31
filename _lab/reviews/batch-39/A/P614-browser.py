from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P614-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();records=json.loads(Path(__file__).with_name('P614-replays.json').read_text());chosen=[]
for win in (1,2):
 opts=[r for r in records if r['win']==win]
 if opts:chosen.append(min(opts,key=lambda c:len(c['path'])))
# Fully replay shortest terminal(s) via actual DOM handlers batched with independent expected targets.
for w in [320,1440]:
 with page_at(p,w) as pg:
  for case in chosen:
   pg.locator('#reset').click();s=R.start();actions=[]
   for i,j in case['path']:
    ms=R.moves(s);actions.append(dict(i=i,j=j,targets=sorted(v for u,v in ms if u==i)));s=R.play(s,i,j)
   pg.evaluate('steps=>{for(let s of steps){document.getElementById("c"+s.i).click();let a=Array.from(document.querySelectorAll(".cell.target"),e=>+e.id.slice(1)).sort((a,b)=>a-b);if(JSON.stringify(a)!==JSON.stringify(s.targets))throw Error("incorrect target "+s.i);document.getElementById("c"+s.j).click()}}',actions)
   assert s['win']==case['win'] and ['','围方获胜','守方获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','围','守','王'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text()
   print('PASS actual offline',w,'terminal',case['win'],len(actions),'actions, all actual targets/endboard/undo')

from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P646-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();rs=json.loads(Path(__file__).with_name('P646-replays.json').read_text());chosen=[]
for win in (1,2):
 a=[r for r in rs if r['win']==win]
 if a:
  def capcount(r):
   s=R.start();pairs=0
   for i in r['path']:
    s=R.play(s,i);pairs+=len(s['captured'])//2
   return pairs
  chosen.append(min(a,key=lambda x:(capcount(x)==0,len(x['path']))))
# choose longest available capture-win, if neither shortest replay had captures.
for w in [320,1440]:
 with page_at(p,w) as pg:
  for r in chosen:
   pg.locator('#reset').click();s=R.start();steps=[];pairs=0
   for i in r['path']:
    valid=R.moves(s);s=R.play(s,i);steps.append(dict(i=i,valid=valid,captured=sorted(s['captured'])));pairs+=len(s['captured'])//2
   pg.evaluate('steps=>{for(let s of steps){let v=Array.from(document.querySelectorAll(".cell:not(:disabled)"),e=>+e.id.slice(1));if(JSON.stringify(v)!==JSON.stringify(s.valid))throw Error("moves");document.getElementById("c"+s.i).click();let a=Array.from(document.querySelectorAll(".cell.captured"),e=>+e.id.slice(1));if(JSON.stringify(a)!==JSON.stringify(s.captured))throw Error("captures")}}',steps)
   assert s['win']==r['win'] and ['','米方获胜','蓝方获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','米','蓝'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text()
   print('PASS actual offline',w,'win',r['win'],len(steps),'actions',pairs,'captured pairs, actual legal disabled/captured markers/end state/undo')

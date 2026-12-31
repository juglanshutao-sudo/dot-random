from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P630-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();rs=json.loads(Path(__file__).with_name('P630-replays.json').read_text());chosen=[]
for win in (1,2):
 q=[x for x in rs if x['win']==win]
 if q:chosen.append(min(q,key=lambda r:len(r['path'])))
for w in [320,1440]:
 with page_at(p,w) as pg:
  for case in chosen:
   pg.locator('#reset').click();s=R.start();actions=[]
   for i,j in case['path']:
    opts=R.moves(s);target=sorted(v for u,v,c,r in opts if u==i);captures=sorted(v for u,v,c,r in opts if u==i and c);s=R.play(s,i,j);actions.append(dict(i=i,j=j,targets=target,captures=captures,route=len(s['last'][3]) if s['last'][2] else 0))
   pg.evaluate('a=>{for(let s of a){document.getElementById("c"+s.i).click();const get=c=>Array.from(document.querySelectorAll(c),x=>+x.id.slice(1)).sort((a,b)=>a-b);if(JSON.stringify(get(".cell.target"))!==JSON.stringify(s.targets)||JSON.stringify(get(".cell.capture"))!==JSON.stringify(s.captures))throw Error("target");document.getElementById("c"+s.j).click();if(document.querySelectorAll("#route path").length!==s.route)throw Error("route")}}',actions)
   assert s['win']==case['win'] and ['','米色获胜','蓝色获胜','和棋'][s['win']] in pg.locator('#status').inner_text()
   assert pg.locator('#board .cell').all_inner_texts()==[['','米','蓝'][v] for v in s['b']]
   pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text()
   print('PASS actual offline',w,'terminal',case['win'],len(actions),'actions, actual target/capture/route path marks and undo')

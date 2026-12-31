from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P629-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levs=json.loads((p/'levels.json').read_text());sols=[R.solve(l)[0][0] for l in levs]
for w in [320,1440]:
 with page_at(p,w) as pg:
  for i,es in enumerate(sols):
   pg.locator('#level').select_option(str(i));pg.locator('#check').click();assert '未满足' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert pg.locator('#loop line').count()==1;pg.locator('#undo').click()
   root=es[0][0];path=[root];prev=-1
   while True:
    x=path[-1];y=next(v if x==u else u for u,v in es if x in (u,v) and (v if x==u else u)!=prev);path.append(y)
    if y==root:break
    prev=x
   pg.locator('#mark').click();pg.locator('#c'+str(root)).click();assert pg.locator('.cell.mark').count()==1
   pg.locator('#edge').click()
   for x in path:pg.locator('#c'+str(x)).click()
   assert '恭喜' in pg.locator('#status').inner_text() and pg.locator('.cell.mark').count()==0
   lines=pg.locator('#loop line').evaluate_all('(xs)=>xs.map(e=>["x1","y1","x2","y2"].map(k=>+e.getAttribute(k)))');e=sorted(sorted([int((y1-50)/100)*4+int((x1-50)/100),int((y2-50)/100)*4+int((x2-50)/100)]) for x1,y1,x2,y2 in lines);assert e==es
   pg.locator('#undo').click();pg.locator('#check').click();assert '未满足' in pg.locator('#status').inner_text();pg.locator('#hint').click();assert '恭喜' in pg.locator('#status').inner_text();pg.locator('#reset').click();assert pg.locator('#loop line').count()==0
  print('PASS actual offline',w,'four independent full region loops, actual SVG edges and mark/undo/hint/check/reset')

from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P613-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();levs=json.loads((p/'levels.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,l in enumerate(levs):
   pg.locator('#level').select_option(str(k));pg.locator('#check').click();assert '未满足' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();pg.locator('#undo').click();sol=R.solve(l)[0][0]
   for i in sol['black']:pg.locator('#c'+str(i)).click()
   pg.locator('#edge').click();root=sol['edges'][0][0];path=[root];prev=-1
   while True:
    i=path[-1];j=next(v if u==i else u for u,v in sol['edges'] if i in (u,v) and (v if u==i else u)!=prev)
    path.append(j)
    if j==root:break
    prev=i
   for i in path:pg.locator('#c'+str(i)).click()
   assert '恭喜' in pg.locator('#status').inner_text();assert pg.locator('#loop line').count()==len(sol['edges'])
   lines=pg.locator('#loop line').evaluate_all('(xs)=>xs.map(e=>["x1","y1","x2","y2"].map(k=>+e.getAttribute(k)))');edges=sorted(sorted([int((y1-50)/100)*4+int((x1-50)/100),int((y2-50)/100)*4+int((x2-50)/100)]) for x1,y1,x2,y2 in lines);assert edges==sol['edges']
   pg.locator('#undo').click();pg.locator('#check').click();assert '未满足' in pg.locator('#status').inner_text();pg.locator('#hint').click();assert '恭喜' in pg.locator('#status').inner_text();pg.locator('#reset').click();assert pg.locator('#loop line').count()==0
  print('PASS actual offline',w,'all four independent black/cycle solutions, actual SVG edges, hint/undo/check/reset')

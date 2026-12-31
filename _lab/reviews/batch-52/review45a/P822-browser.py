from pathlib import Path
import sys,runpy,random
p=Path(sys.argv[1]);scope={'__name__':'notmain'};exec((Path(__file__).with_name('P822-independent.py')).read_text().split('r=random.Random')[0],scope);initial,targets,play=[scope[x] for x in ['initial','targets','play']]
def exercise(page,p):
 s=initial();r=random.Random(179)
 assert page.locator('.avail').count()==8
 moves=[]
 for i in range(112):
  if s['win'] is not None:break
  km=targets(s);k,v=r.choice(km);q=s['p'][s['turn']][k]
  page.locator('#s'+str(q)).click();actual={int(x[1:]) for x in page.locator('.dest').evaluate_all('(xs)=>xs.map(x=>x.id)')}
  assert actual=={a for b,a in km if b==k};page.locator('#s'+str(v)).click();moves.append(s);s=play(s,[k,v])
  if s['win'] is None:assert page.locator('.avail').count()==1
 assert s['win'] is not None and '胜' in page.locator('#status').inner_text()
 page.locator('#undo').click();assert '胜' not in page.locator('#status').inner_text()
 page.locator('#reset').click();assert page.locator('.avail').count()==8
 print(len(moves),'moves full round',s['reason'])
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](p,exercise)

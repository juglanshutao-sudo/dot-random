from pathlib import Path
import sys,runpy,random
p=Path(sys.argv[1]);ns={};exec((Path(__file__).with_name('P854-independent.py')).read_text().split('rng=random.Random')[0],ns)
initial,place,moves,move,builds,build=[ns[k] for k in ['initial','place','moves','move','builds','build']]
def exercise(page,p):
 page.locator('#reset').click();s=initial()
 for i in [6,8,16,18]:page.locator('#p'+str(i)).click();s=place(s,i)
 def playfast(seed):
  R=random.Random(seed);v=s;cost=0
  while v['win'] is None:
   a,b=R.choice(moves(v));v=move(v,a,b);cost+=1
   if v['win'] is None:v=build(v,R.choice(builds(v)))
  return cost
 seed=min(range(64),key=playfast);rng=random.Random(seed)
 count=0
 while s['win'] is None:
  i,j=rng.choice(moves(s));page.locator('#p'+str(i)).click()
  actual={int(x[1:]) for x in page.locator('.dest').evaluate_all('(xs)=>xs.map(x=>x.id)')}
  assert actual=={v for u,v in moves(s) if u==i}
  page.locator('#p'+str(j)).click();s=move(s,i,j);count+=1
  if s['win'] is not None:break
  actual={int(x[1:]) for x in page.locator('.dest').evaluate_all('(xs)=>xs.map(x=>x.id)')};assert actual==set(builds(s))
  x=rng.choice(builds(s));page.locator('#p'+str(x)).click();s=build(s,x)
 assert '胜' in page.locator('#status').inner_text() and s['reason'] in page.locator('#status').inner_text()
 page.locator('#undo').click();assert '胜' not in page.locator('#status').inner_text()
 page.locator('#demo').click();assert page.locator('.worker').count()==4
 print(count,'actual moves',s['reason'])
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](p,exercise)

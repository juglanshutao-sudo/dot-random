from pathlib import Path
import sys,runpy,random
p=Path(sys.argv[1]);scope={};exec((Path(__file__).with_name('P838-independent.py')).read_text().split('rng=random.Random')[0],scope);initial,targets,play=[scope[x] for x in ['initial','targets','play']]
def shortest_trajectory():
 best=None
 for seed in range(100):
  rng=random.Random(seed);s=initial([0,11,12,8,1]);legs=[]
  while s['win'] is None and len(legs)<80:
   m=targets(s);x=rng.choice(m) if m else [0,None,None];legs.append(x);s=play(s,x)
  if s['win'] is not None and (best is None or len(legs)<len(best)):best=legs
 return best
def exercise(page,p):
 page.locator('#demo').click();s=initial([0,11,12,8,1]);legs=shortest_trajectory()
 for h,a,b in legs:
  page.locator('#c'+str(s['turn'])+str(h)).click()
  if a is None:assert page.locator('#pass').is_enabled();page.locator('#pass').click()
  else:
   page.locator('#p'+str(a)).click();dest={int(x[1:]) for x in page.locator('.dest').evaluate_all('(xs)=>xs.map(x=>x.id)')}
   assert dest=={q for i,v,q in targets(s) if h==i and a==v}
   page.locator('#p'+str(b)).click()
  s=play(s,[h,a,b])
 assert s['win'] is not None and s['reason'] in page.locator('#status').inner_text()
 page.locator('#undo').click();assert '方胜' not in page.locator('#status').inner_text()
 page.locator('#demo').click();assert page.locator('.sq.red').count()==page.locator('.sq.blue').count()==5
 print(len(legs),'actual moves to',s['reason'])
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](p,exercise)

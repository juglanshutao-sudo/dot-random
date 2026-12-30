from common import *
from importlib.machinery import SourceFileLoader
import math
R=SourceFileLoader('R',str(Path(__file__).with_name('P605-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for txt,t in [('1 0\n2 3\n5 1',6),('1 2\n3 2\n4 1',6),('2 1\n4 1',3),('100 0',0),('1 8\n3 8\n4 8\n12 8\n20 8\n100 8',200)]:
   a=[dict(v=int(x.split()[0]),c=int(x.split()[1])) for x in txt.splitlines()];opt=R.ref(a,t);g,rem,ng=R.greedy(a,t)
   pg.locator('#a').fill(txt);pg.locator('#t').fill(str(t));assert pg.locator('#table tr').count()==0;pg.locator('#go').click()
   f=lambda n:'无组合' if n is None else str(n)+' 枚'
   assert pg.locator('#result').inner_text()==f'贪心 {f(ng) if ng is not None else "失败（余 "+str(rem)+"）"} · 最优 {f(opt)} · 独立穷举 {f(opt)}'
   rows=[r.locator('td').all_inner_texts() for r in pg.locator('#table tbody tr').all()];assert len(rows)==len(a);u=[]
   for j,x in enumerate(rows):
    assert list(map(int,x[:3]))==[a[j]['v'],a[j]['c'],g[j]]
    if opt is None:assert x[3:]==['—','—']
    else:
     k=int(x[3]);assert 0<=k<=a[j]['c'] and int(x[4])==a[j]['c']-k;u.append(k)
   if opt is not None:assert sum(u)==opt and sum(k*q['v'] for k,q in zip(u,a))==t
   assert int(pg.locator('#metrics b').nth(3).inner_text())==math.prod(q['c']+1 for q in a)
  pg.locator('#a').fill('1 2\n1 3');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#table tr').count()==0
  print('PASS actual offline',w,'5 cases including greedy failure/suboptimal/unreachable/zero/6×8 max stock, witness table/stale/invalid')

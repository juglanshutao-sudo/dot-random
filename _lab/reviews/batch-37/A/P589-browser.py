from common import *
from importlib.machinery import SourceFileLoader
import re
R=SourceFileLoader('R',str(Path(__file__).with_name('P589-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
cases=[(6,'4: 0 1 3 4\n4: 0 1 2\n4: 3 4 5'),(4,'1: 0\n2: 2'),(1,'1000: 0\n1: 0'),(10,'\n'.join(f'{i+1}: {i%10} {(i+1)%10}' for i in range(14)))]
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,txt in cases:
   a=[dict(cost=int(l.split(':')[0]),mask=sum(1<<int(q) for q in l.split(':')[1].split())) for l in txt.splitlines()];opt=R.ref(n,a);seq,cost,steps,checks,missing=R.grease(n,a)
   pg.locator('#n').fill(str(n));pg.locator('#a').fill(txt);assert pg.locator('#table tr').count()==0;pg.locator('#go').click()
   fmt=lambda x:'不可行' if x is None else str(x)
   assert pg.locator('#result').inner_text()==f'贪心 {fmt(cost)} · 最优 {fmt(opt)} · 独立DP {fmt(opt)}'
   rows=pg.locator('#table tbody tr').all();assert len(rows)==len(a)
   picked=[];greedy=[]
   for i,row in enumerate(rows):
    xs=row.locator('td').all_inner_texts();assert int(xs[0])==a[i]['cost'] and [j for j,k in enumerate(xs[1:n+1]) if k=='●']==[j for j in range(n) if a[i]['mask']>>j&1]
    if xs[-1]=='✓':picked.append(i)
    if xs[-2] in ['✓','部分']:greedy.append(i)
   assert set(greedy)==set(seq)
   if opt is None:assert picked==[]
   else:
    mask=0;v=0
    for j in picked:mask|=a[j]['mask'];v+=a[j]['cost']
    assert mask==(1<<n)-1 and v==opt
   for s,row in zip(steps,pg.locator('#steps tbody tr').all()):
    xs=row.locator('td').all_inner_texts();assert int(xs[1])==s['j'] and int(xs[-1])==s['cost'] and sum(1<<int(q.strip()) for q in xs[2].split(','))==s['added']
   assert int(pg.locator('#metrics b').nth(1).inner_text())==checks
  pg.locator('#a').fill('2: 0 0');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#table tr').count()==0
  print('PASS actual offline',w,'four cases incl infeasible, counterexample and14 sets, cost/selected matrix/greedy steps/stale/invalid')

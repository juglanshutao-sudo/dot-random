from common import *
from importlib.machinery import SourceFileLoader
import re
R=SourceFileLoader('R',str(Path(__file__).with_name('P557-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for a,c,button in [([4,4,6,6],10,'#ffExample'),([6,5,3,2,2,2],10,'#ffdExample'),([1000]*12,1000,None),([1]*12,12,None),([7,6,4,3,2,1,9],10,None)]:
   if button:pg.locator(button).click()
   else:
    pg.locator('#c').fill(str(c));pg.locator('#a').fill(','.join(map(str,a)));assert pg.locator('#boxes .bin').count()==0;pg.locator('#go').click()
   r=[]
   for group in pg.locator('#boxes > .card').all():
    bs=[]
    for label in group.locator('.bin small').all_inner_texts():
     items=[(int(i)-1,int(x)) for i,x in re.findall(r'#(\d+):(\d+)',label)]
     assert all(a[i]==x for i,x in items);bs.append([i for i,x in items]);assert int(label.split('余 ')[1])==c-sum(x for _,x in items)
    r.append(bs)
   assert len(r)==3
   for b in r:
    assert sorted(i for group in b for i in group)==list(range(len(a))) and all(sum(a[i] for i in group)<=c for group in b)
   assert r[0]==R.ff(a,c,list(range(len(a))))[0] and r[1]==R.ff(a,c,sorted(range(len(a)),key=lambda i:(-a[i],i)))[0] and len(r[2])==R.optimum(a,c)
   vals=list(map(int,re.findall(r'\d+',pg.locator('#result').inner_text())));assert vals==[len(r[0]),len(r[1]),len(r[2]),len(r[2])]
  pg.locator('#a').fill('0,1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#boxes .bin').count()==0
  print('PASS actual offline',w,'five packing cases incl FF/FFD counterexamples, witness labels/capacity/opt count, stale invalid')

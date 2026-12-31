from native import *
from collections import Counter
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,k in [([0]*50+[1]*20+[2]*10,2),([0,1,0,1],1),(list(range(100))*3,12),([99],1)]:
   p.fill('#a',','.join(map(str,a)));p.fill('#k',str(k));assert p.locator('#table tr').count()==0
   p.click('#go');f=Counter(a);heavy=sorted(i for i,v in f.items()if v*(k+1)>len(a))
   assert '二遍确定高频 '+(', '.join(map(str,heavy))or'无') in p.locator('#result').inner_text()
   rows=p.locator('#table tbody tr').evaluate_all('es=>es.map(e=>Array.from(e.cells,c=>c.textContent))')
   assert {int(x[0]) for x in rows if x[-1]=='✓'}==set(heavy) and len(rows)==len(f)
  p.fill('#k','0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh actual stream/k cases including strict equality/maximum labels and verified heavy flags, stale/invalid')

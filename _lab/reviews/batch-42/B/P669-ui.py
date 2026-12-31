from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P669-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for ops,W,d,s in [([[0,100],[31,100],[0,1]],2,7,2**32-1),([[i,i+1]for i in range(32)],5,3,0),([],128,1,187)]:
   for id,v in [('w',W),('d',d),('s',s)]:p.fill('#'+id,str(v))
   p.fill('#a','\n'.join(f'{i} {x}'for i,x in ops));assert not p.locator('#table').inner_text();p.click('#go');r=R.ref(ops,W,d,s)
   assert [x.locator('td').all_inner_texts()for x in p.locator('#table tbody tr').all()]==[[str(x[k])for k in ['x','truth','standard','conservative']]for x in r['rows']]
   assert p.locator('#buckets .card').all_inner_texts()==[f"标准改写 {r['standardWrites']} · 保守改写 {r['writes']}"]+[f"第{j}行\n标准 "+', '.join(map(str,a))+'\n保守 '+', '.join(map(str,c))for j,(a,c)in enumerate(zip(r['a'],r['c']))]
  p.fill('#a','0 0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual weighted/collision/empty inputs all sketch rows/counter values/write counts, stale/invalid')

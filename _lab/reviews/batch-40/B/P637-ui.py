from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P637-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,W,d,s in [([[0,20],[0,-19],[31,-7]],2,7,2**32-1),([[i,i%7-4] for i in range(32)],5,3,0),([],32,1,187)]:
   p.fill('#a','\n'.join(f'{i} {v}'for i,v in a));p.fill('#w',str(W));p.select_option('#d',str(d));p.fill('#s',str(s));assert p.locator('#table').inner_html()=='';p.click('#go')
   r=R.ref(a,W,d,s);assert list(map(int,p.locator('#table tbody tr td:nth-child(2)').all_inner_texts()))==r['exact'];assert list(map(int,p.locator('#table tbody tr td:nth-child(4)').all_inner_texts()))==r['est'];assert list(map(int,p.locator('#buckets tbody td').all_inner_texts()))==sum(r['buckets'],[])
  p.fill('#w','1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 signed fresh including max seed and empty; actual every estimate/bucket, stale/invalid')

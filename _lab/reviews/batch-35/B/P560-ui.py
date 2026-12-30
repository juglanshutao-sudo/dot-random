from native import *
from reference import min_jumps
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[0],[3,2,1,0,4],[2,3,1,1,4],[1]*80,[1000]+[0]*79]:
   p.fill('#a',','.join(map(str,a)));assert p.locator('#table tbody tr').count()==0
   p.click('#go');d=min_jumps(a);expected=['∞'if v is None else str(v)for v in d]
   assert p.locator('#table tbody tr td:nth-child(3)').all_inner_texts()==expected
   assert p.locator('#table tbody tr td:nth-child(4)').all_inner_texts()==expected
   assert ('终点不可达'if d[-1]is None else f'最少 {d[-1]} 跳') in p.locator('#result').inner_text()
  p.fill('#a','-1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'5 fresh inputs incl unreachable, singleton/80-step/1000 jump and every displayed BFS distance, stale/invalid')

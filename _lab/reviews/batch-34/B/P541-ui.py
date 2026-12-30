from native import *
from itertools import combinations
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,edges,expect in [(1,[],1),(14,list(combinations(range(14),2)),14),(6,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(0,5)],3)]:
   p.fill('#n',str(n));p.fill('#e','\n'.join(f'{i} {j}'for i,j in edges));assert p.locator('#graph svg').count()==0
   p.click('#go');assert f'最大团 {expect} 个节点' in p.locator('#result').inner_text()
   assert p.locator('#graph circle').count()==n and p.locator('#graph circle[fill="#3457b5"]').count()==expect
  p.fill('#e','0 0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 fresh graph cases singleton/full14/tied cliques, actual highlight, invalid/stale')

from native import *
from reference import tree_path
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for parents,a in [([-1],[9]),([-1,3,0,2],[-2,4,7,-9]),([-1]+list(range(39)),list(range(40)))]:
   p.fill('#a','\n'.join(f'{q} {v}'for q,v in zip(parents,a)));assert p.locator('#go').is_disabled()
   p.click('#init');n=len(a);adj=[[]for _ in a]
   for i in range(1,n):adj[i].append(parents[i]);adj[parents[i]].append(i)
   u=n-1;v=0;p.fill('#u',str(u));p.fill('#v',str(v));p.click('#go');path=tree_path(adj,u,v)
   assert f'重链和 {sum(a[i]for i in path)} ·' in p.locator('#result').inner_text()
   assert p.locator('#chips .selected').count()==len(path)
   p.fill('#w',str(u));p.fill('#x','-1000000');p.click('#update');a[u]=-1000000;p.click('#go')
   assert f'重链和 {sum(a[i]for i in path)} ·' in p.locator('#result').inner_text()
  p.fill('#a','-1 1\n2 2\n1 3');p.click('#init');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual trees incl non-topological parent IDs and chain40, BFS path sum and real point update, invalid cycle')

from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P656-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,edges in [(1,[]),(14,[[i-1,i,1000]for i in range(1,14)]),(7,[[0,4,5],[4,2,-1],[2,5,8],[0,6,2],[6,1,6],[1,3,4]]),(60,[[i-1,i,1000]for i in range(1,60)])]:
   p.fill('#m',str(n));p.fill('#a','\n'.join(' '.join(map(str,x))for x in edges));assert not p.locator('#table').inner_text();p.click('#go')
   if n==60:free=[1000*((60-i)//2)for i in range(60)];blocked=[1000*((59-i)//2)for i in range(60)];k=30000;parent=[-1]+list(range(59))
   else:k,free,blocked,parent=R.ref(n,edges)
   assert p.locator('#result').inner_text().startswith(f'最大权重 {k} ·')
   rows=[r.locator('td').all_inner_texts()for r in p.locator('#table tbody tr').all()];assert rows==[[str(i),str(parent[i]),str(free[i]),str(blocked[i])]for i in range(n)]
   cards=p.locator('#buckets .card').all_inner_texts();S=[i for i,c in enumerate(cards)if c.endswith('已选')];uv=[x for i in S for x in edges[i][:2]];assert len(uv)==len(set(uv))and sum(edges[i][2]for i in S)==k
  p.fill('#m','4');p.fill('#a','0 1 2\n1 2 2\n2 0 2');p.click('#go');assert '不连通'in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual singleton, tree14, arbitrary relabel/negative, chain60; every DP cell and matching witness, invalid/stale')

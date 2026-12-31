from native import *
from importlib.machinery import SourceFileLoader
import re
R=SourceFileLoader('R',str(Path(__file__).with_name('P686-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,root,edges in [(1,0,[]),(3,2,[[0,1,-4],[1,2,-3]]),(4,0,[[0,1,5],[0,2,6],[1,2,1],[2,1,1],[1,3,4],[2,3,-2],[0,3,9]]),(24,0,[[i,i+1,-1000]for i in range(23)])]:
   p.fill('#n',str(n));p.fill('#root',str(root));p.fill('#a','\n'.join(' '.join(map(str,x))for x in edges));assert not p.locator('#table').inner_text();p.click('#go')
   k=-23000 if n==24 else R.arborescence(n,root,edges)[0];s=p.locator('#result').inner_text()
   if k is None:assert '不可达节点'in s
   else:
    assert s==f'最小总权 {k} · 选边 {n-1}';ids=[i for i,c in enumerate(p.locator('#buckets .card').all_inner_texts())if c.endswith('\n选中')];A=[edges[i]for i in ids];assert len(ids)==n-1 and sum(x[2]for x in A)==k and R.reachable(n,root,A)==set(range(n))
  p.fill('#a','0 24 1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual singleton/unreachable/cycle+negative/chain24, exact min witness, stale/invalid')

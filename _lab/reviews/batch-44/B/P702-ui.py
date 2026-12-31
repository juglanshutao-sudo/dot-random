from native import *
from importlib.machinery import SourceFileLoader
import re
R=SourceFileLoader('R',str(Path(__file__).with_name('P702-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,A,edges in [([0],[5],[[0,0]]),([1,9,0],[6,5,2],[[0,0],[1,0],[1,1],[2,2]]),([],[],[]),([1000]*24,[1]*24,[[i,j]for i in range(24)for j in range(24)])]:
   p.fill('#a',' '.join(map(str,a)));p.fill('#b',' '.join(map(str,A)));p.fill('#e','\n'.join(f'{i} {j}'for i,j in edges));assert not p.locator('#table').inner_text();p.click('#go')
   k=24 if len(a)==24 else R.weighted_cover(a,A,edges)[0]
   s=p.locator('#result').inner_text();q=re.match(r'最小权重 (\d+) · 最大流 (\d+) · L \{([^}]*)\} R \{([^}]*)\}',s);assert q and int(q[1])==int(q[2])==k
   L=set(map(int,q[3].split(', ')))if q[3]else set();B=set(map(int,q[4].split(', ')))if q[4]else set();assert sum(a[i]for i in L)+sum(A[i]for i in B)==k and all(i in L or j in B for i,j in edges)
  p.fill('#e','0 25');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual zero/empty/tied/complete24×24 graphs, exact cover witness, flow equality, stale invalid')

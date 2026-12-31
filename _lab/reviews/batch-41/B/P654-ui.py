from native import *
import re
from reference import cut_ref
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P654-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,edges in [(14,[]),(4,[[0,1,5],[1,2,0],[2,3,7],[0,2,4]]),(6,[[i,j,1]for i in range(6)for j in range(i+1,6)])]:
   p.fill('#m',str(n));p.fill('#a','\n'.join(' '.join(map(str,x))for x in edges));assert not p.locator('#table').inner_text();p.click('#go');best,_=cut_ref(n,edges);s=p.locator('#result').inner_text();match=re.match(r'最小割 (\d+) · A \{([^}]*)\} · B \{([^}]*)\}',s);assert match and int(match[1])==best;S=set(map(int,match[2].split(', ')));assert R.cut(edges,S)==best and 0<len(S)<n
   assert p.locator('#table tbody tr').count()==n-1;assert p.locator('#buckets .card').all_inner_texts()==[f"{u}—{v} · {k}\n"+('跨割'if (u in S)!=(v in S)else'同侧')for u,v,k in edges]
  p.fill('#a','0 1 2\n1 0 2');p.click('#go');assert '重复边' in p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual graphs empty/zero edge/tie complete; exact cut witness and edge classification, stale duplicate')

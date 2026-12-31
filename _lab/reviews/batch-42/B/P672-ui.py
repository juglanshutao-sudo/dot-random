from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P672-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,a,m,A in [(1,[],1,[]),(5,[[0,i]for i in range(1,5)],5,[[i-1,i]for i in range(1,5)]),(60,[[i,i+1]for i in range(59)],60,[[59-i,58-i]for i in range(59)]),(6,[[0,1],[1,2],[2,3],[2,4],[4,5]],6,[[5,4],[4,3],[3,2],[3,1],[1,0]])]:
   p.fill('#n',str(n));p.fill('#m',str(m));p.fill('#a','\n'.join(f'{u} {v}'for u,v in a));p.fill('#b','\n'.join(f'{u} {v}'for u,v in A));assert not p.locator('#table').inner_text();p.click('#go')
   ex=n==m and (n==60 or R.tree_iso(n,a,A)is not None);assert p.locator('#result').inner_text()==('同构：结构相同'if ex else'不同构：结构不同')
   forms=[]
   for id,N,E in [('table',n,a),('buckets',m,A)]:
    C,_=R.centers(N,E);s=p.locator('#'+id+' p').inner_text();pre='中心：'+', '.join(map(str,C))+'；规范码：';assert s.startswith(pre);f=s[len(pre):];assert len(f)==N*2;forms.append(f)
   assert (forms[0]==forms[1])==ex
  p.fill('#n','4');p.fill('#a','0 1\n1 2\n2 0');p.click('#go');assert '不连通'in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual singleton, distinct-degree, relabeled and 60-path pairs, independent iso/center/canonical equality, stale invalid')

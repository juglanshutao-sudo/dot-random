from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P703-oracle.py'))).load_module()
import re
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,A in [([3,4,9,1,10],[5,3,8,9,10,2,1]),([1,1,1],[1,1]),([],[1,2]),(list(range(-40,40)),list(range(-40,40)))]:
   p.fill('#a',' '.join(map(str,a)));p.fill('#b',' '.join(map(str,A)));assert not p.locator('#table').inner_text();p.click('#go')
   if len(a)==80:rows=[[j+1 if j<=i else 0 for j in range(80)]for i in range(80)];k=80
   else:rows,_,k=R.ref(a,A)
   assert p.locator('#result').inner_text().startswith(f'LCIS 长度 {k} ·')
   assert [list(map(int,x.split('\t')[1:]))for x in p.locator('#table tbody tr').all_inner_texts()]==rows
   z=[]
   for card in p.locator('#buckets .card').all_inner_texts():m=re.fullmatch(r'值 (-?\d+) · A\[(\d+)\] · B\[(\d+)\]',card);assert m;v,i,j=map(int,m.groups());assert a[i]==A[j]==v;z.append((v,i,j))
   assert len(z)==k and all(all(x<t for x,t in zip(v,u))for v,u in zip(z,z[1:]))
  p.fill('#a','1 '*81);p.click('#go');assert '80'in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual sequences duplicate/empty/negative+80 maximum, every DP cell and matching increasing witness')

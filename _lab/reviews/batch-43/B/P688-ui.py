from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P688-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,edges,k in [(1,[],0),(7,[[0,4],[4,2],[2,5],[0,6],[6,1],[1,3]],3),(200,[[i,i+1]for i in range(199)],2),(200,[[0,i]for i in range(1,200)],2)]:
   p.fill('#n',str(n));p.fill('#k',str(k));p.fill('#a','\n'.join(f'{u} {v}'for u,v in edges));assert not p.locator('#table').inner_text();p.click('#go')
   s=p.locator('#result').inner_text();count=int(s.split()[-1]);rows=[]
   for a in p.locator('#table tbody tr').all_inner_texts():
    c,par,size,branches,all_,sub,add=a.split('\t');rows.append(dict(c=int(c),parent=int(par),size=int(size),branchSizes=list(map(int,branches.split(',')))if branches else[],all=int(all_),subtract=int(sub),add=int(add)))
   R.check(n,edges,k,dict(count=count,stages=rows))
  p.fill('#n','4');p.fill('#a','0 1\n1 2\n2 0');p.click('#go');assert '不连通'in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual trees incl chain/star200; every visible decomposition state verified independently, stale invalid')

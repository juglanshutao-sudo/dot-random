from native import *
import numpy as np
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,edge,s in [(1,[],0),(5,[(0,1),(1,2),(3,4)],2),(4,[(0,1),(0,2),(0,3),(1,2),(1,3)],0),(5,[(0,1),(1,2),(2,3),(3,4)],1)]:
   p.fill('#n',str(n));p.fill('#e','\n'.join(f'{a} {b}'for a,b in edge));p.fill('#start',str(s));assert p.locator('#graph svg').count()==0
   p.click('#go');D=np.full((n,n),10000);np.fill_diagonal(D,0)
   for a,c in edge:D[a,c]=D[c,a]=1
   for k in range(n):D=np.minimum(D,D[:,k,None]+D[None,k,:])
   expected=['∞' if x>=10000 else str(x)for x in D.ravel()]
   assert p.locator('#table td').all_inner_texts()==expected and p.locator('#graph circle').count()==n
   if max(D.ravel())<10000:assert f'直径 {D.max()}' in p.locator('#result').inner_text()
   else:assert '全局未定义' in p.locator('#result').inner_text()
  p.fill('#start','99');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual graph inputs incl disconnected/two-sweep counterexample/path and every matrix cell, stale/invalid')

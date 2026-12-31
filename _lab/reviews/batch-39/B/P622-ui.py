from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('mst',str(Path(__file__).with_name('P622-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,a in [(2,[(0,1,-1000)]),(3,[(0,1,1),(1,2,1),(0,2,1)]),(4,[(0,1,-2),(0,2,-2),(1,2,-1),(1,3,3),(2,3,4)])]:
   p.fill('#n',str(n));p.fill('#a','\n'.join(' '.join(map(str,x))for x in a));assert not p.locator('#check').inner_text()
   p.click('#go');z=p.locator('#result').inner_text();records=[dict(u=u,v=v,w=c)for u,v,c in a]
   v,_,s,trees=R.ref(n,records);alt= None if len(trees)==1 else sorted(x for x,y in trees)[1]
   fmt=lambda x:'不存在'if x is None else str(x)
   assert z==f'MST {fmt(v)} · 不同树 {fmt(alt)} · 严格次优 {fmt(s)}'
   assert '核对 一致' in p.locator('#check').inner_text()
  p.fill('#n','3');p.fill('#a','0 1 1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual unique/tied/strict and negative weights graphs; independent min/second/strict exact values, disconnected invalid')

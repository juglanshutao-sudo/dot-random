from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P704-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,A in [([],[]),(['甲','🐈','乙','丙'],['🐈','甲','丙','乙']),([f'N{i}'for i in range(60)],[f'N{i}'for i in range(60)])]:
   p.fill('#a',' '.join(a));p.fill('#b',' '.join(A));assert p.locator('#chart').inner_html()=='';p.click('#go');r=R.ref(a,A)
   assert p.locator('#result').inner_text()==f"重建成功 · 节点 {len(a)} · 根 "+(a[0]if a else'空树')
   assert [x.locator('td').all_inner_texts()for x in p.locator('#table tbody tr').all()]==[[str(t[k])for k in ['v','l','r','k']]for t in r['trace']]
   assert p.locator('#buckets .card').all_inner_texts()==[label+'：'+' '.join(r[k])for label,k in [('前序','pre'),('中序','ino'),('后序','post')]]
   assert p.locator('#chart circle').count()==len(a) and p.locator('#chart line').count()==max(0,len(a)-1)
  p.fill('#a','A B C');p.fill('#b','C A B');p.click('#go');assert '矛盾'in p.locator('#err').inner_text()
  p.fill('#a','A A');p.fill('#b','A A');p.click('#go');assert '重复'in p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual empty/Unicode/skew60 tree graphs, all exact traversals/trace and SVG node/edge counts, invalid and stale')

from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P639-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,A in [([[256,'9'*30]],[[256,'9'*30]]),([[3,'6'],[3,'-6']],[[100,'7']]),([[0,'2'],[1,'6'],[5,'-4']],[[0,'-3'],[1,'9']])]:
   for id,v in [('a',a),('b',A)]:p.fill('#'+id,'\n'.join(f'{i} {x}'for i,x in v))
   assert p.locator('#table').inner_html()=='';p.click('#go');r=R.ref(a,A)
   rows=[x.locator('td').all_inner_texts()for x in p.locator('#table tbody tr').all()];assert rows==[[str(i),c,c]for i,c in r['sparse']]
   assert p.locator('#metrics b').all_inner_texts()[1:]==[f"{r['la']} / {r['lb']}",str(r['sparseOps']),str(r['denseOps']),str(len(r['dense']))]
  p.fill('#a','257 1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual exact products incl 60-digit product at exp512, zero cancellation, stale invalid')

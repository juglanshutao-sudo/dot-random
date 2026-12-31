from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P671-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for s,t in [('CA','ABC'),('甲🙂a','🙂甲a'),('', 'abc'),('x'*60,'x'*60)]:
   p.fill('#a',s);p.fill('#b',t);assert not p.locator('#table').inner_text();p.click('#go')
   if len(s)==60:
    M=[[abs(i-j)for j in range(61)]for i in range(61)];r=dict(dl=0,osa=0,h=M,q=M)
   else:r=R.reference(s,t)
   assert p.locator('#result').inner_text()==f"真 DL {r['dl']} · OSA {r['osa']} · 差 {r['osa']-r['dl']}"
   for id,key in [('table','h'),('buckets','q')]:
    rows=[x.split('\t')[1:]for x in p.locator('#'+id+' tbody tr').all_inner_texts()]
    assert rows==[[str(v)for v in row]for row in r[key]]
  p.fill('#a','🙂'*61);p.click('#go');assert '60'in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual inputs incl CA→ABC disparity, Unicode, empty, 60-length; both exact matrices and stale invalid')

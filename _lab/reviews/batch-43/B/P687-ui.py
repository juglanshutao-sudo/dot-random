from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P687-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for s in ['猫🙂犬猫', '', ''.join(chr(0x4e00+i)for i in range(256)), 'ab'*128]:
   p.fill('#a',s);assert not p.locator('#table').inner_text();p.click('#go');r=R.ref(s,len(s)<=14)
   assert p.locator('#result').inner_text()==f"含空串 {r['total']} · 非空 {r['nonempty']}"
   assert [x.split('\t')for x in p.locator('#table tbody tr').all_inner_texts()]==[[str(t[k])for k in ['i','x','prev','old','total']]for t in r['rows']]
  p.fill('#a','🙂'*257);p.click('#go');assert '256'in p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual empty/Unicode/unique256/repeated256 inputs, every BigInt prefix row, stale and invalid length')

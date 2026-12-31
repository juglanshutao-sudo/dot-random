from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P685-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for seq,k in [([0,0,0,1],1),(list(range(32))*2+[1]*30,7),([],32)]:
   p.fill('#a',' '.join(map(str,seq)));p.fill('#k',str(k));assert not p.locator('#table').inner_text();p.click('#go');r=R.ref(seq,k)
   ex=[[str(x['x']),str(x['truth']),f"未留存 [0,{r['absentBound']}]"if x['ss']is None else f"{x['ss']} [{x['ss']-x['error']},{x['ss']}]",str(x['mg']),str(x['mg']+r['decrements'])]for x in r['rows']]
   assert [x.locator('td').all_inner_texts()for x in p.locator('#table tbody tr').all()]==ex
   assert p.locator('#result').inner_text()==f"重频 {r['heavy']} · SS保留 {r['ssRetained']} · MG保留 {r['mgRetained']}"
  p.fill('#a','32');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual replacement/tie/heavy/empty streams all query error bounds, stale/invalid')

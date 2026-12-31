from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P653-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for ops,m,k,s in [([[0,1],[0,-1]],2,7,2**32-1),([[i,1]for i in range(32)]+[[i,-1]for i in range(0,32,2)],5,3,0),([],128,1,100)]:
   for id,v in [('m',m),('k',k),('s',s)]:p.fill('#'+id,str(v))
   p.fill('#a','\n'.join(f'{i} {d}'for i,d in ops));assert p.locator('#table').inner_text()=='';p.click('#go');r=R.ref(ops,m,k,s)
   rows=[x.locator('td').all_inner_texts()for x in p.locator('#table tbody tr').all()];assert rows==[[str(x['x']),str(x['truth']),str(x['count']),'是'if x['ordinary']else'否']for x in r['rows']]
   assert p.locator('#result').inner_text()==f"当前缺席 {r['absent']} · 计数误报 {r['fp']} · 普通误报 {r['old']}"
   assert p.locator('#buckets .card').all_inner_texts()==[f"桶 {i}\n计数 {x} · 普通 {r['o'][i]}"for i,x in enumerate(r['b'])]
  p.fill('#a','0 -1');p.click('#go');assert '非法删除' in p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual valid deletion/duplicate hash/empty controls; every query and bucket, stale, illegal delete')

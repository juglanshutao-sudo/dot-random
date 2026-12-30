from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('josephus',str(Path(__file__).with_name('P590-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,k in [(1,1),(9,4),(150,10**29+493),(8,1)]:
   p.fill('#n',str(n));p.fill('#k',str(k));assert p.locator('#step').is_disabled()
   p.click('#go');z=R.direct(n,k)
   assert f'最后标签 {z[-1][2]}' in p.locator('#result').inner_text()
   assert list(map(int,p.locator('#table tbody tr td:nth-child(4)').all_inner_texts()))==[q[2]for q in z]
   p.click('#prev');assert p.locator('#label').inner_text()==f'{n-1} / {n}'
   p.click('#next');assert p.locator('#next').is_disabled()
  p.fill('#k','0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual steps incl BigInt30/150, exact displayed removal order, previous/next and invalid')

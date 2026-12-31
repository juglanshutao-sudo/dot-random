from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('poly',str(Path(__file__).with_name('P615-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i,k in [(0,4),(2,16),(3,32)]:
   p.select_option('#set',str(i));p.select_option('#k',str(k));assert not p.locator('#vm').inner_text();p.click('#run')
   z=p.evaluate('a=>{let d=S.datasets[a[0]];return {p:d.p,k:a[1],...S.compare(d.p,a[1])}}',[i,k]);R.check(z)
   assert p.locator('#v circle').count()==p.locator('#r circle').count()==k
  done(p,e,req,w,'3 fresh dataset/budget choices, rational selection and error/cross refs, actual retained point circles and stale')

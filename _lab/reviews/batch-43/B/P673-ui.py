from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P673-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for x,tol in [(.01,.1),(1.73,2),(20,10)]:
   p.fill('#x',str(x));p.fill('#tol',str(tol));assert p.locator('#metrics b').count()==0;p.click('#solve');r=R.ref(x)
   ex=[r['w'],r['cp'],r['cg'],r['cg']/r['cp']];assert all(abs(float(v)-q)<=max(1e-10,abs(q)*6e-5)for v,q in zip(p.locator('#metrics b').all_inner_texts(),ex))
   td=[v.locator('td').all_inner_texts()[1:]for v in p.locator('#rows tr').all()];forvals=[[r['shP']*100,r['shG']*100],[r['dpP']*100,r['dpG']*100]]
   assert all(abs(float(a)-b)<=max(1e-10,abs(b)*6e-5)for row,q in zip(td,forvals)for a,b in zip(row,q))
   d=[R.ref(.01*2000**(i/80))for i in range(81)];S=sum(v['shP']*100<=tol and v['shG']*100<=tol for v in d);D=sum(v['dpP']*100<=tol and v['dpG']*100<=tol for v in d)
   st=p.locator('#summary').inner_text();assert f'浅水 {S}/81 点'in st and f'深水 {D}/81 点'in st
  p.fill('#x','0');p.click('#solve');assert p.locator('#metrics b').count()==0;p.click('#reset');assert p.locator('#rows tr').count()==2
  done(p,e,req,w,'3 actual kh/tolerance combinations, phase/group speeds and limit errors/threshold count; stale invalid/reset')

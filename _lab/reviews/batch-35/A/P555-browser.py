from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P555-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for vw in [320,1440]:
 with page_at(p,vw) as pg:
  # All 18 pairs: live independent physical measurement from rendered visible nodes, not app measure helper.
  for l in ['grid','block']:
   pg.locator('#layout').select_option(l)
   for wh in ['64,24','180,110','120,70']:
    pg.locator('#child').select_option(wh);w,h=map(int,wh.split(','))
    for phs in ['220,100','0,0','80,40']:
     pg.locator('#placeholder').select_option(phs);pw,ph=map(int,phs.split(','))
     for key,cont in [('normal',False),('contained',True)]:
      e=pg.locator('#'+key).evaluate('''q=>{let i=q.querySelector('.item'),c=q.querySelector('.inner'),s=q.querySelector('.sibling'),r=e=>{let a=e.getBoundingClientRect();return [a.width,a.height,a.x,a.y]};return [r(i),r(q),r(c),r(s),getComputedStyle(i).contain,getComputedStyle(i).overflow]}''')
      assert R.ref(dict(layout=l,w=w,h=h,pw=pw,ph=ph,cont=cont))==tuple(k[:2] for k in e[:4]);assert e[4]==('size' if cont else 'none') and e[5]=='visible'
      i,o,c,s=e[:4]
      assert i[2:]==c[2:]==o[2:]
      if l=='grid':assert s[2]==i[2]+i[0]+8 and s[3]==i[3]
      assert 'item '+str(int(i[0]))+' × '+str(int(i[1]))+' px' in pg.locator('#'+key+'Result').inner_text()
  pg.locator('#batch').click();assert pg.locator('#table tr').count()==36 and '不符 0 组' in pg.locator('#summary').inner_text()
  print('PASS actual offline',vw,'all 36 separate live boxes + physical sibling positions/overflow/metrics, recompute matrix')

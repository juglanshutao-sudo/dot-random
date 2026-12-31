from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P621-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for a,k in [([0,1,2,0,1,2],2),([99]*300,1),(list(range(100))*3,12),([1,2,3,1,2,1,4,1,5],2)]:
   pg.locator('#a').fill(','.join(map(str,a)));pg.locator('#k').fill(str(k));assert pg.locator('#table tr').count()==0;pg.locator('#go').click();r=R.ref(a,k)
   rows=pg.locator('#table tbody tr').all();assert len(rows)==len(r['exact'])
   for row in rows:
    x,c,e,low,ver,h=row.locator('td').all_inner_texts();x=int(x);assert int(c)==r['exact'][x] and int(e)==r['counters'].get(x,0) and int(low)==int(c)-int(e)
    assert ver==str(r['verified'][x]) if x in r['verified'] else ver=='未核验'
    assert (h=='✓')==(x in r['heavy'])
   vals=pg.locator('#metrics b').all_inner_texts();assert float(vals[0])==round(len(a)/(k+1),3) and list(map(int,vals[1:6]))==[r['rounds'],r['err'],r['peak'],r['decrements'],len(a)]
  pg.locator('#a').fill('100');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#table tr').count()==0
  print('PASS actual offline',w,'4 cases incl threshold-equal and300 labels, all actual frequency rows/counters/heavies, metrics/stale/invalid')

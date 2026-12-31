from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P637-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for vw in [320,1440]:
 with page_at(p,vw) as pg:
  for a,w,d,s in [([],2,7,4294967295),([[0,-20],[31,7],[0,5],[31,-7]],2,1,0),([[i%32,(i%41)-20] for i in range(200)],32,7,12345),([[0,5],[0,-5],[8,-3]],8,3,17)]:
   txt='\n'.join(' '.join(map(str,q)) for q in a)
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#table tr").length)throw Error("stale");document.getElementById("go").click()}',dict(a=txt,w=w,d=d,s=s))
   r=R.ref(a,w,d,s);msg=pg.locator('#result').inner_text();assert abs(float(msg.split()[1])-r['mae'])<=.00051 and f"最大绝对误差 {r['maxErr']} · 精确 {r['exactQueries']}/32" in msg
   rows=pg.locator('#table tbody tr').all();assert len(rows)==32
   for i,row in enumerate(rows):
    x,f,rs,med,e=row.locator('td').all_inner_texts();assert list(map(int,[x,f,med,e]))==[i,r['exact'][i],r['est'][i],r['err'][i]] and list(map(int,rs.split(', ')))==r['rowEst'][i]
   assert [[int(x) for x in t.locator('td').all_inner_texts()] for t in pg.locator('#buckets tbody tr').all()]==r['buckets']
   assert list(map(int,pg.locator('#metrics b').all_inner_texts()[:4]))==[w*d,len(r['active']),r['collisions'],len(a)*d]
  pg.locator('#a').fill('32 1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#table tr').count()==0
  print('PASS actual offline',vw,'4 cases empty/signed cancel/200×7/seed bound, full actual 32 label rows/tables/buckets/metrics, stale invalid')

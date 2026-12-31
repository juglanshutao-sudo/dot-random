from common import *
from importlib.machinery import SourceFileLoader
import re
R=SourceFileLoader('R',str(Path(__file__).with_name('P653-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for vw in [320,1440]:
 with page_at(p,vw) as pg:
  for ops,m,k,s in [([],2,7,4294967295),([[0,1],[0,1],[0,-1],[31,1],[31,-1]],2,7,0),([[i%32,1] for i in range(150)]+[[i%32,-1] for i in range(150)],128,7,17),([[1,1],[3,1],[3,-1]],16,3,7)]:
   text='\n'.join(' '.join(map(str,q)) for q in ops)
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#table tr").length)throw Error("stale");document.getElementById("go").click()}',dict(a=text,m=m,k=k,s=s))
   r=R.ref(ops,m,k,s);assert pg.locator('#result').inner_text()==f"当前缺席 {r['absent']} · 计数误报 {r['fp']} · 普通误报 {r['old']}"
   rows=pg.locator('#table tbody tr').all();assert len(rows)==32
   for row,x in zip(rows,r['rows']):
    a,b,c,d=row.locator('td').all_inner_texts();assert list(map(int,[a,b,c]))==[x['x'],x['truth'],x['count']] and (d=='是')==x['ordinary']
   bucket=pg.locator('#buckets .card').all_inner_texts();assert len(bucket)==m
   for i,t in enumerate(bucket):assert list(map(int,re.findall(r'\d+',t)))==[i,r['b'][i],r['o'][i]]
  pg.locator('#a').fill('0 -1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#table tr').count()==0
  print('PASS actual offline',vw,'empty/duplicate/collision/delete/300 and128×7 boundaries, 32 rows+all buckets, invalid/stale')

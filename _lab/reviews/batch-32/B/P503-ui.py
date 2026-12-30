from native import pages,open_page,done
from pathlib import Path
import json,math
R=json.loads(Path('evidence/raw.json').read_text())
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  for case,n in [(0,0),(3,2),(4,4),(7,6)]:
   p.select_option('#case',str(case));p.select_option('#iter',str(n));z=R[case]['rows'][n];txt=p.locator('#metrics').inner_text()
   assert f'顶点 {z["vertices"]}'in txt and f'面积 {z["area"]:.8f}'in txt
   assert p.locator('#rows tr').count()==7 and p.locator('svg polygon').count()==3
   assert len(p.locator('svg polygon').nth(2).get_attribute('points').split())==z['vertices']
   assert p.locator('svg polygon,svg circle').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=400&&b.y+b.height<=400})')
  with p.expect_download() as got:p.click('#csv')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes()
  done(p,e,r,w,'4 independent actual shape/iteration controls, measured polygon lengths/area table, SVG bounds and exact CSV download')

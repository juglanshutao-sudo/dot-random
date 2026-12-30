from pathlib import Path
import json
D=json.loads(Path('evidence/hits.json').read_text())['cases'];assert len(D)==280
for r in D:
 x,y=r['point'];dx=x-170;dy=y-105;rho=dx*dx+dy*dy;inside=rho<=3600;ring=2704<=rho<=4624;box=abs(dx)<=60 and abs(dy)<=60
 mode=r['mode']
 if mode in ('painted','visiblePainted'):e=inside and r['fill'] or ring and r['stroke']
 elif mode=='fill':e=inside
 elif mode=='stroke':e=ring
 elif mode=='bounding-box':e=box
 elif mode=='all':e=inside or ring
 else:assert mode=='none';e=False
 assert r['hit']==('target'if e else 'background')
print('PASS 280 archived actual native hit records vs independent squared-radius fill/stroke and bbox predicates')

import os
from pathlib import Path
import math,statistics,json,hashlib
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[3]/'p06-point-atlas'
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 page=b.new_page()
 page.goto((p/'index.html').as_uri())
 point_sets=page.evaluate("""()=> [21,22,27,36].flatMap(seed=> ['uniform','strata','best'].map(method=>({seed,method,points:sample(method,100,seed),reported:assess(sample(method,100,seed))})))""")
 dataset=page.evaluate("()=>experiment(100,21)")
 b.close()
def assess(ps):
 ds=[min(math.dist(a,b) for i,b in enumerate(ps) if i!=j) for j,a in enumerate(ps)]
 return dict(mean=statistics.mean(ds),min=min(ds),cv=statistics.pstdev(ds)/statistics.mean(ds),max=max(min(math.dist(((i+.5)/25,(j+.5)/25),a) for a in ps) for i in range(25) for j in range(25)))
for q in point_sets:
 ps=q['points']
 assert len(ps)==100 and all(0<=x<1 and 0<=y<1 for x,y in ps)
 r=assess(ps)
 for k,v in r.items(): assert abs(v-q['reported'][k])<1e-11,(q['seed'],q['method'], k,v,q['reported'][k])
 if q['method']=='strata':
  assert len({(int(10*x),int(10*y)) for x,y in ps})==100
means={m:{k:statistics.mean(q[k] for q in dataset if q['method']==m) for k in ['mean','min','cv','max']} for m in ['uniform','strata','best']}
assert len(dataset)==48 and means['best']['mean']>means['uniform']['mean'] and means['best']['cv']<means['uniform']['cv'] and means['best']['max']<means['uniform']['max']
print(json.dumps({'checked_independent_metric_cases':len(point_sets),'means':means,'index_sha256':hashlib.sha256((p/'index.html').read_bytes()).hexdigest()},ensure_ascii=False,indent=2))

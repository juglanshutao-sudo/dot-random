import json,os,hashlib,csv
from pathlib import Path
from collections import Counter,deque
from playwright.sync_api import sync_playwright
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p439-maze-growth'
raw=json.loads((p/'evidence/raw.json').read_text());metrics=list(csv.DictReader((p/'evidence/metrics.csv').open()))
assert len(raw)==len(metrics) and len(raw)>10
counts=Counter()
for r,m in zip(raw,metrics):
 n=r['n'];N=n*n; e=r['edges'];s=r['stats']
 assert len(e)==N-1 and len(set(tuple(sorted(x)) for x in e))==N-1
 g=[[] for _ in range(N)]
 for u,v in e:
  assert 0<=u<N and 0<=v<N and abs(u//n-v//n)+abs(u%n-v%n)==1
  g[u].append(v);g[v].append(u)
 deg=Counter(map(len,g))
 # Independent exhaustive BFS from every vertex (not author's double sweep).
 diameter=0
 for start in range(N):
  dist={start:0};q=deque([start])
  while q:
   u=q.popleft()
   for v in g[u]:
    if v not in dist:dist[v]=dist[u]+1;q.append(v)
  assert len(dist)==N
  diameter=max(diameter,max(dist.values()))
 assert diameter==s['diameter']==int(m['diameter'])
 assert [deg[i] for i in (1,2,3,4)]==[s['dead'],s['straight'],s['branch3'],s['branch4']]
 assert len(s['path'])==diameter+1 and all(v in g[u] for u,v in zip(s['path'],s['path'][1:]))
 assert int(m['dead'])==deg[1] and int(m['connected'])==N
 counts[r['type']]+=1
print('raw cases',len(raw),dict(counts),'exhaustive BFS diameter and degree histogram verified')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  ctx=b.new_context(viewport={'width':width,'height':900},offline=True)
  page=ctx.new_page();errors=[];remote=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  page.fill('#size','2');page.fill('#seed','0');assert page.locator('#grid svg').count()==0
  page.click('#go');assert page.locator('#grid svg').count()==2
  assert page.locator('#grid').inner_text().count('连通 4/4')==2
  page.fill('#seed','4294967295');page.fill('#size','19');page.click('#go')
  assert page.locator('#grid svg').count()==2 and page.locator('#grid').inner_text().count('连通 361/361')==2
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  page.fill('#seed','-1');page.click('#go');assert page.locator('#grid svg').count()==0
  assert not errors and not remote
  print(width,'offline actual input, stale invalidation, large maze, invalid seed and viewport PASS')
  ctx.close()
 b.close()
print('entry SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

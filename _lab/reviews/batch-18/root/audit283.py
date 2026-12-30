from pathlib import Path
import json,hashlib,heapq,math,sys,os,collections
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(root.glob('p283-*'))
rows=json.loads((p/'evidence/experiment.json').read_bytes());assert len(rows)==432;tot=collections.defaultdict(lambda:[0,0,0,0,0])
for r in rows:
 a=r['words'];n=len(a);w=r['width'];last=r['lastCost']
 # Build all forward feasible line edges using direct joins, then Dijkstra shortest path.
 graph=[];dpchecks=0
 for i in range(n):
  arcs=[]
  for j in range(i+1,n+1):
   dpchecks+=1;size=len(' '.join(a[i:j]))
   if size>w:break
   arcs.append((j,0 if j==n and not last else (w-size)**2))
  graph.append(arcs)
 best={0:0};heap=[(0,0)]
 while heap:
  cost,i=heapq.heappop(heap)
  if cost!=best[i]:continue
  if i==n:break
  for j,c in graph[i]:
   if cost+c<best.get(j,math.inf):best[j]=cost+c;heapq.heappush(heap,(cost+c,j))
 assert best[n]==r['optimal']['cost'] and r['optimal']['checks']==dpchecks
 for tag in ('optimal','greedy'):
  g=r[tag];i=0;cost=0;checks=0
  for line in g['lines']:
   j=line['j'];assert line['i']==i and line['words']==a[i:j]
   assert line['length']==len(' '.join(a[i:j]))<=w
   c=dict(graph[i])[j];assert line['cost']==c;cost+=c
   if tag=='greedy':
    assert j==graph[i][-1][0];checks+=len(graph[i])+(j<n)
   i=j
  assert cost==g['cost'] and i==n
  if tag=='greedy':assert checks==g['checks']
 t=tot[last,r['family']];t[0]+=1;t[1]+=r['optimal']['cost']<r['greedy']['cost'];t[2]+=r['greedy']['cost'];t[3]+=r['optimal']['cost'];t[4]+=r['optimal']['checks']-r['greedy']['checks']
print('P283 independent direct join DAG Dijkstra; all 432 cases verify cost/feasibility/greedy/checks',dict(tot))
print('sha',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  c=b.new_context(viewport={'width':w,'height':850},offline=True);pg=c.new_page();err=[];net=[]
  pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  rr=next(x for x in rows if x['lastCost'] and x['optimal']['cost']<x['greedy']['cost'])
  pg.locator('#source').fill(' '.join(rr['words']));assert pg.locator('#result').is_hidden();pg.locator('#width').fill(str(rr['width']));pg.locator('#last').select_option('cost');pg.locator('#run').click()
  assert f"Greedy {rr['greedy']['cost']} / DP {rr['optimal']['cost']}" in pg.locator('#status').inner_text()
  pg.locator('#source').fill('x'*80);pg.locator('#width').fill('80');pg.locator('#run').click();assert 'Greedy 0 / DP 0' in pg.locator('#status').inner_text()
  assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(w,'actual offline improvement + stale + max width PASS');c.close()
 b.close()

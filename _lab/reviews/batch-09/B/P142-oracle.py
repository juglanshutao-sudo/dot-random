import json,heapq,random,subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==360
def dist(a,b,k=None):
 # Independent shortest path on edit graph, with optional diagonal band.
 n,m=len(a),len(b);Q=[(0,0,0)];D={(0,0):0}
 if k is not None and abs(n-m)>k:return None
 while Q:
  d,i,j=heapq.heappop(Q)
  if D[i,j]!=d:continue
  if i==n and j==m:return d if k is None or d<=k else None
  for p,q,w in [(i+1,j,1),(i,j+1,1),(i+1,j+1,int(i<n and j<m and a[i]!=b[j]))]:
   if p>n or q>m or k is not None and abs(p-q)>k:continue
   z=d+w
   if z<D.get((p,q),float('inf')):D[p,q]=z;heapq.heappush(Q,(z,p,q))
 return None
def cells(n,m,k):
 return 0 if abs(n-m)>k else sum(abs(i-j)<=k for i in range(n+1)for j in range(m+1))
cache={}
for r in rows:
 a,b,k=r['a'],r['b'],r['k'];key=(a,b)
 if key not in cache:cache[key]=dist(a,b)
 assert r['full']==cache[key] and r['fullCells']==(len(a)+1)*(len(b)+1) and r['band']==dist(a,b,k) and r['bandCells']==cells(len(a),len(b),k)
rng=random.Random(31);cases=[['','',0],['','🐈',0],['','🐈',1],['猫🐈','🐈猫',2]]
for i in range(160):
 a=''.join(rng.choices('abc猫🐈',k=rng.randrange(20)));b=''.join(rng.choices('abc猫🐈',k=rng.randrange(20)));cases.append([a,b,rng.randrange(21)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([a,b,k])=>{let f=M.full(a,b),r=M.band(a,b,k);return{full:f.distance,fullCells:f.cells,band:r.distance,bandCells:r.cells}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (a,b,k),r in zip(cases,o):
 assert r==dict(full=dist(a,b),fullCells=(len(a)+1)*(len(b)+1),band=dist(a,b,k),bandCells=cells(len(a),len(b),k))
print(len(rows),'all raw records and',len(cases),'empty/unicode/random cases independent edit graph shortest path and exact band visited cell count')

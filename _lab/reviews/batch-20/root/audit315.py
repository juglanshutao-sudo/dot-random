from pathlib import Path
import json,hashlib,collections,subprocess,sys,os,bisect
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(root.glob('p315-*'));rows=json.loads((p/'evidence/experiment.json').read_bytes());assert len(rows)==192
# Ask actual implementation for full products; independent Python quadratic truth and counters.
js="""const fs=require('fs'),J=require('./model.js'),rs=JSON.parse(fs.readFileSync('evidence/experiment.json'));console.log(JSON.stringify(rs.map(r=>J.compare(r.a,r.b))))"""
actual=json.loads(subprocess.check_output(['node','-e',js],cwd=p));stat=collections.defaultdict(lambda:[0,0,0,0])
def mergecount(a):
 if len(a)<2:return a,0
 m=len(a)//2;l,cl=mergecount(a[:m]);r,cr=mergecount(a[m:]);l=collections.deque(l);r=collections.deque(r);o=[];k=cl+cr
 while l and r:
  k+=1;o.append(l.popleft() if l[0]<=r[0] else r.popleft())
 return o+list(l)+list(r),k
for row,prod in zip(rows,actual):
 a,b,n,kind=row['a'],row['b'],row['n'],row['kind'];s=row['seed'];aa=[];bb=[]
 for i in range(n):
  s=(1664525*s+1013904223)%2**32;x=s/2**32;s=(1664525*s+1013904223)%2**32;y=s/2**32
  aa.append(i if kind=='unique' else 0 if kind=='skew' and x<.8 else int(x*32));bb.append(n-1-i if kind=='unique' else 100+int(y*32) if kind=='disjoint' else 0 if kind=='skew' and y<.8 else int(y*32))
 assert aa==a and bb==b
 oracle=[(i,j) for i,x in enumerate(a) for j,y in enumerate(b) if x==y];assert len(oracle)==row['count']
 for method in ('hash','merge'):
  assert sorted(map(tuple,prod[method]['pairs']))==oracle
  assert {k:v for k,v in prod[method].items() if k!='pairs'}==row[method]
 assert row['hash']=={'lookups':len(a)+len(b),'inserts':len(set(b)),'retainedRefs':len(b),'bucketCount':len(set(b))}
 l,c1=mergecount(a);r,c2=mergecount(b);assert row['merge']['sortComparisons']==c1+c2 and row['merge']['retainedRefs']==len(a)+len(b)
 i=j=scan=0
 while i<len(l) and j<len(r):
  scan+=1
  if l[i]<r[j]:i+=1
  elif l[i]>r[j]:j+=1
  else:
   u=bisect.bisect_right(l,l[i],i);v=bisect.bisect_right(r,r[j],j)
   scan+=(u-i-1)+(u<len(l))+(v-j-1)+(v<len(r));i=u;j=v
 assert scan==row['merge']['scanComparisons']
 t=stat[kind];t[0]+=1;t[1]+=len(oracle);t[2]+=row['hash']['lookups'];t[3]+=c1+c2+scan
print('P315',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),'192 actual input pairs/complete actual output pair multiplicity and counts',dict(stat))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  c=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=c.new_page();err=[];net=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  pg.locator('#n').fill('200');pg.locator('#kind').select_option('skew');pg.locator('#seed').fill('4294967295');assert pg.locator('#results').is_hidden();pg.locator('#run').click()
  with pg.expect_download() as dl:pg.locator('#export').click()
  r=json.loads(dl.value.path().read_text());truth=[(i,j) for i,x in enumerate(r['a']) for j,y in enumerate(r['b']) if x==y];assert sorted(map(tuple,r['hash']['pairs']))==sorted(map(tuple,r['merge']['pairs']))==truth;print(w,'max skew export pairs',len(truth))
  pg.locator('#kind').select_option('disjoint');pg.locator('#run').click();assert '输出 0 对' in pg.locator('#status').inner_text()
  assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(w,'actual offline max legal data/disjoint PASS');c.close()
 b.close()

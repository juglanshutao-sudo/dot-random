from pathlib import Path
from fractions import Fraction as F
import collections, hashlib, json, math, os, sys
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p273-*')); rows=json.loads((p/'evidence/experiment.json').read_text())
assert len(rows)==136
def dot(a,b):
 s=0.
 for aa,bb in zip(a,b): s+=aa*bb
 return s
def lu_exact(A,b):
 u=[[F(float(a)) for a in row]+[F(float(bb))] for row,bb in zip(A,b)]; n=len(b)
 for k in range(n):
  ix=max(range(k,n),key=lambda i:abs(u[i][k]));u[ix],u[k]=u[k],u[ix]; assert u[k][k]
  for i in range(k+1,n):
   t=u[i][k]/u[k][k];u[i]=[a-t*c for a,c in zip(u[i],u[k])]
 x=[F(0)]*n
 for k in reversed(range(n)):x[k]=(u[k][-1]-sum(u[k][j]*x[j] for j in range(k+1,n)))/u[k][k]
 return x
stat=collections.Counter(); errors={}; exact_delta=0
for r in rows:
 A,b,truth=r['A'],r['b'],r['truth'];n=len(b)
 assert len(A)==n and all(len(a)==n for a in A)
 assert [dot(a,truth) for a in A]==b
 xexact=lu_exact(A,b)
 # Independent full recurrence and pivot decisions using row-based arithmetic.
 u=[list(a)+[bb] for a,bb in zip(A,b)]; m=max(abs(a) for row in A for a in row);peak=m;swaps=0
 status='success'
 for k,record in enumerate(r['pivots']):
  i=k if r['method']=='none' else max(range(k,n),key=lambda l:abs(u[l][k]))
  assert record['k']==k and record['p']==i
  if i!=k:u[i],u[k]=u[k],u[i];swaps+=1
  pivot=u[k][k];assert pivot==record['pivot']
  if pivot==0:status='zero-pivot';break
  for l in range(k+1,n):
   factor=u[l][k]/pivot
   u[l]=[0]*(k+1)+[u[l][j]-factor*u[k][j] for j in range(k+1,n+1)]
  peak=max(peak,max(abs(v) for row in u for v in row[:n]))
 assert r['status']==status and swaps==r['swaps'] and math.isclose(peak/m,r['growth'],rel_tol=1e-14)
 stat[r['method'],status]+=1
 if status=='success':
  x=[0.]*n
  for k in reversed(range(n)):
   t=u[k][-1]
   for j in range(k+1,n): t-=u[k][j]*x[j]
   x[k]=t/u[k][k]
  assert x==r['x']
  error=max(abs(a-b) for a,b in zip(x,truth))/max(map(abs,truth))
  residual=max(abs(dot(a,x)-bb) for a,bb in zip(A,b))/max(map(abs,b))
  assert math.isclose(error,r['error'],abs_tol=1e-15) and math.isclose(residual,r['residual'],abs_tol=1e-15)
  actual=max(abs(float(a)-b) for a,b in zip(xexact,x))
  exact_delta=max(exact_delta,actual)
  errors.setdefault(r['method'],[]).append((error,residual,actual))
 else:assert r['x'] is None
print('P273 exact rational systems',len(rows),'counts',dict(stat),'max error to exact rounded-input solve',exact_delta)
print('max manufactured error and residual', {k:[max(x[i] for x in a) for i in range(3)] for k,a in errors.items()})
print('entry sha',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  c=b.new_context(viewport={'width':w,'height':850},offline=True);pg=c.new_page();err=[];net=[]
  pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri());pg.locator('#n').fill('2');pg.locator('#kind').select_option('tiny');pg.locator('#eps').fill('1e-20');pg.locator('#solve').click()
  assert pg.locator('#result tr').count()==2 and pg.locator('#solutions tr').count()==2
  print(w,pg.locator('#result').inner_text())
  pg.locator('#seed').fill('');assert pg.locator('#result tr').count()==0;pg.locator('#solve').click();assert pg.locator('#result tr').count()==0
  pg.locator('#seed').fill('0');pg.locator('#solve').click();assert pg.locator('#result tr').count()==2
  assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close()
 b.close()

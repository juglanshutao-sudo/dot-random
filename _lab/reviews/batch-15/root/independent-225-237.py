from pathlib import Path
import gzip, hashlib, json, math, os, sys, statistics, collections
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(pid):return next(root.glob('p'+pid+'-*'))
def raw(p):return json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))
def digest(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find('225');runs=raw(p);counts=collections.Counter();n=0
for z in runs:
 y0,r,h,method=z['y0'],z['r'],z['h'],z['method']
 f=lambda x:r*x*(1-x)
 for i,q in enumerate(z['trace']):
  t=i*h;actual=1/(1+(1/y0-1)*math.exp(-r*t))
  assert math.isclose(q['truth'],actual,abs_tol=2e-15) and math.isclose(q['error'],abs(q['y']-actual),abs_tol=1e-15)
  if i:
   k=f(prev)
   if method=='euler':v=prev+h*k
   elif method=='heun':v=prev+h*(k+f(prev+h*k))/2
   else:
    a=f(prev+h*k/2);b=f(prev+h*a/2);c=f(prev+h*b);v=prev+h*(k+2*a+2*b+c)/6
   assert math.isclose(v,q['y'],rel_tol=2e-13,abs_tol=2e-15)
  else:assert q['y']==y0
  prev=q['y'];n+=1
 assert math.isclose(z['max'],max(q['error'] for q in z['trace']),rel_tol=1e-14)
 n_out=sum(not 0<=q['y']<=1 for q in z['trace']);assert n_out==z['outside']
 status='diverged' if len(z['trace'])<z['N']+1 else ('outside' if n_out else 'complete');assert status==z['status']
 assert z['evals']==(len(z['trace'])-1+(status=='diverged'))*{'euler':1,'heun':2,'rk4':4}[method]
 counts[status]+=1
assert len(runs)==189
print('P225',digest(p),len(runs),n,dict(counts))
for m in ('euler','heun','rk4'):
 a=[x['max'] for x in runs if x['method']==m and x['N'] in (128,256) and x['y0']==.1 and x['r']==2];assert len(a)==2;print(m,'observed order',math.log2(a[0]/a[1]))
q=find('237');runs=raw(q);stats=collections.Counter();nrows=0
def merge(a):
 if len(a)<=1:return a,0,0
 k=len(a)//2;x,c1,w1=merge(a[:k]);y,c2,w2=merge(a[k:]);i=j=0;b=[];count=c1+c2
 while i<len(x) and j<len(y):
  count+=1
  if x[i][0]<=y[j][0]:b.append(x[i]);i+=1
  else:b.append(y[j]);j+=1
 b+=x[i:]+y[j:];return b,count,w1+w2+2*len(a)
def quick(a):
 a=a[:];count=sw=0;todo=[(0,len(a)-1)]
 while todo:
  l,r=todo.pop()
  if r<=l:continue
  limit=a[r][0];i=l
  for j in range(l,r):
   count+=1
   if a[j][0]<=limit:
    if i!=j:a[i],a[j]=a[j],a[i];sw+=1
    i+=1
  if i!=r:a[i],a[r]=a[r],a[i];sw+=1
  todo.extend([(i+1,r),(l,i-1)])
 return a,count,2*sw,sw
for z in runs:
 keys=z['keys'];a=list(zip(keys,range(len(keys))))
 s,c,w=merge(a);t,d,u,v=quick(a)
 assert s==sorted(a) and sorted(t)==sorted(a) and [i[0] for i in t]==sorted(keys)
 for k,out,co,wr,sw in [('merge',s,c,w,0),('quick',t,d,u,v)]:
  r=z[k];assert [(s['key'],s['id']) for s in r['items']]==out and (r['comparisons'],r['writes'],r['swaps'])==(co,wr,sw)
  assert (out==sorted(a))==r['stable'];stats[(k,'unstable')]+=not r['stable'];nrows+=len(out)
assert len(runs)==480
print('P237',digest(q),len(runs),nrows,'output records; exact counters',dict(stats))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  for project in (p,q):
   c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((project/'index.html').as_uri())
   if project==p:
    pg.locator('#coarse').click();assert '出界或发散' in pg.locator('#status').inner_text()
    pg.locator('#N').fill('256');assert pg.locator('#result tr').count()==0;pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
   else:
    pg.locator('#data').fill('2,2,1');pg.locator('#run').click();assert '快排本次稳定 否' in pg.locator('#result').inner_text()
    pg.locator('#data').fill(','.join(map(str,[1000000,-1000000]*40)));pg.locator('#run').click();assert '归并稳定 是' in pg.locator('#result').inner_text()
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(project.name,width,pg.evaluate('document.documentElement.scrollWidth'))
   print(project.name,width,'actual offline browser PASS');c.close()
 b.close()

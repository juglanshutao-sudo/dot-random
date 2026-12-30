from pathlib import Path
import hashlib,json,gzip,math,collections,sys,os,bisect
import numpy as np
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(n):return next(root.glob('p'+str(n)+'-*'))
def sha(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find(289);rows=json.loads((p/'evidence/experiment.json').read_bytes());assert len(rows)==16
maxdiff=0;maxres=0;status=collections.Counter();orders=[]
for r in rows:
 N=r['N'];k=np.arange(1,N);Q=np.sqrt(2/N)*np.sin(np.pi*np.outer(k,k)/N);lam=4*N*N*np.sin(np.pi*k/(2*N))**2
 v=np.array(r['unitVector']);assert abs(np.linalg.norm(v)-1)<1e-12
 # independent original tri-diagonal operator and complete spectral iteration in sine basis.
 Av=N*N*(2*v-np.r_[0,v[:-1]]-np.r_[v[1:],0]);rho=v@Av;res=np.linalg.norm(Av-rho*v)
 assert abs(rho-r['lambda'])<1e-9 and abs(res-r['residual'])<1e-9
 assert abs(r['discrete']-lam[0])<1e-12 and abs(r['exact']-np.pi**2)<1e-14
 assert np.max(np.abs(v/np.max(np.abs(v))-r['shape'][1:-1]))<1e-14 and r['shape'][0]==r['shape'][-1]==0
 x=np.ones(N-1) if r['initial']=='uniform' else np.arange(1,N,dtype=float);c=Q.T@(x/np.linalg.norm(x))
 for z in r['trace']:
  c/=np.linalg.norm(c);rv=float(np.sum(c*c*lam));rs=float(np.linalg.norm(c*(lam-rv)))
  assert abs(rv-z['lambda'])<1e-9 and abs(rs-z['residual'])<1e-8
  c=c/lam
 assert r['steps']==len(r['trace'])-1
 assert (r['residual']<=r['tol'])==(r['status']=='converged')
 status[r['status']]+=1;maxdiff=max(maxdiff,abs(rho-lam[0]));maxres=max(maxres,res)
for init in ['uniform','ramp']:
 e=[x['error'] for x in rows if x['initial']==init];orders+=[math.log(a/b,2) for a,b in zip(e,e[1:])]
print('P289',sha(p),len(rows),dict(status),'sine basis trace / final Rayleigh / residual; max discrete difference',maxdiff,'max residual',maxres,'observed orders',min(orders),max(orders))
q=find(295);rows=json.loads((q/'evidence/raw.json').read_bytes());stats=collections.Counter()
for r in rows:
 n=r['n'];seed=r['seed'];rad=r['r'];assert math.isclose(rad,r['alpha']/math.sqrt(n))
 for method in ('uniform','disk'):
  a=r[method];s=seed;accepted=[];attempts=checks=0
  while len(accepted)<n and attempts<10000:
   s=(1664525*s+1013904223)%2**32;px=s/2**32;s=(1664525*s+1013904223)%2**32;py=s/2**32;t=(px,py);attempts+=1;ok=True
   if method=='disk':
    for v in accepted:
     checks+=1
     if (v[0]-px)**2+(v[1]-py)**2<rad*rad:ok=False;break
   if ok:accepted.append(t)
  assert [list(x) for x in accepted]==a['points'] and attempts==a['attempts'] and checks==a['checks'] and attempts-len(accepted)==a['rejected'] and (len(accepted)==n)==a['success']
  D=np.array(accepted);d=np.sqrt(np.sum((D[:,None]-D[None,:])**2,axis=2));np.fill_diagonal(d,np.inf);nearest=d.min(axis=0)
  G=np.array([(x/20,y/20) for y in range(21) for x in range(21)]);g=np.sqrt(np.sum((G[:,None]-D[None,:])**2,axis=2)).min(axis=1)
  assert all(math.isclose(z,a[key],rel_tol=1e-13,abs_tol=1e-14) for z,key in [(nearest.min(),'min'),(nearest.mean(),'meanNN'),(g.max(),'gridMax'),(g.mean(),'gridMean')])
  if method=='disk':assert nearest.min()>=rad-1e-15;stats['rejected']+=a['rejected']
 stats['paired']+=r['uniform']['success'] and r['disk']['success'];stats['minBetter']+=r['disk']['min']>r['uniform']['min'];stats['gridBetter']+=r['disk']['gridMax']<r['uniform']['gridMax']
assert len(rows)==36
print('P295',sha(q),'36 paired, exact LCG acceptance + vectorized nearest and 441 grid points per sample',dict(stats))
s=find(301);raw=gzip.decompress((s/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(s/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw);assert len(rows)==240;stats=collections.defaultdict(lambda:[0,0.,0.])
for r in rows:
 x=sorted(r['x']);n=len(x);b=r['b'];assert n==r['n'] and r['exactSlots']==n and r['histogramSlots']==b
 # Independently count via bisect on bin boundaries, endpoints last inclusive.
 counts=[bisect.bisect_left(x,(i+1)/b)-bisect.bisect_left(x,i/b) for i in range(b)];counts[-1]+=len(x)-bisect.bisect_left(x,1.)
 assert counts==r['counts']
 for z in r['rows']:
  k=math.ceil(z['q']*n);ex=x[k-1];bin=min(int(ex*b),b-1);est=(bin+.5)/b;lo=bisect.bisect_left(x,est);hi=bisect.bisect_right(x,est);err=max(0,lo/n-z['q'],z['q']-hi/n)
  assert (bin,ex,est,lo,hi)==(z['bin'],z['exact'],z['estimate'],z['lowerRank'],z['upperRank'])
  assert math.isclose(abs(est-ex),z['abs'],abs_tol=1e-15) and math.isclose(err,z['rankError'],abs_tol=1e-15) and abs(est-ex)<=.5/b+1e-15
  a=stats[b];a[0]+=1;a[1]+=abs(est-ex);a[2]=max(a[2],err)
print('P301',sha(s),'240 actual streams, 720 quantile checks sorting + independent bisect bin counts',dict(stats))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  for project in (p,q,s):
   c=b.new_context(viewport={'width':w,'height':850},offline=True);pg=c.new_page();err=[];net=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((project/'index.html').as_uri())
   if project==p:
    pg.locator('#N').fill('5');assert pg.locator('#result tr').count()==0
    pg.locator('#cap').fill('1');pg.locator('#solve').click();assert '未收敛' in pg.locator('#status').inner_text();pg.locator('#cap').fill('200');pg.locator('#solve').click();assert '未收敛' not in pg.locator('#status').inner_text()
   elif project==q:
    pg.locator('#sample').select_option('35');assert pg.locator('#uniform circle').count()==80 and pg.locator('#disk circle[fill="#1d6e70"]').count()==80
    pg.locator('#sample').select_option('0');assert pg.locator('#uniform circle').count()==20
   else:
    pg.locator('#n').fill('1');pg.locator('#b').fill('256');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '摘要 256' in pg.locator('#result').inner_text()
    pg.locator('#b').fill('');pg.locator('#run').click();assert pg.locator('#err').inner_text()
   assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   print(project.name,w,'actual offline PASS');c.close()
 b.close()

from pathlib import Path
import os,sys,hashlib,json,math,cmath,csv
from collections import Counter
import numpy as np
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def prj(n):return next(root.glob('p'+str(n)+'-*'))
def sha(n):return hashlib.sha256((prj(n)/'index.html').read_bytes()).hexdigest()
def u16(s):return len(s.encode('utf-16-le'))//2
def offsets(parts):return [u16(''.join(parts[:i])) for i in range(1,len(parts))]
def counts(t,p):t=set(t);p=set(p);return len(t&p),len(p-t),len(t-p)
def validate(n):
 if n==449:
  z=json.loads((prj(n)/'evidence/experiment.json').read_text())['data'];maxerr=0;states=Counter()
  for d in z:
   n1,n2,t=d['n1'],d['n2'],math.radians(d['t']);a=math.cos(t);q=n1*math.sin(t)/n2;b=cmath.sqrt(1-q*q)
   if d['state']=='临界':b=0j
   if n1==n2:rs=rp=0
   elif b==0:rs=rp=1
   else:
    # Continuity of tangential electric and magnetic fields; solve two linear systems,
    # using admittance n cos(theta) for s and n/cos(theta) for p.
    vals=[]
    for Y1,Y2 in [(n1*a,n2*b),(n1/a,n2/b)]:
     mat=np.array([[1,-1],[-Y1,-Y2]],complex);r,tr=np.linalg.solve(mat,np.array([-1,-Y1],complex));vals.append(abs(r)**2)
    rs,rp=vals
   normal=((n2-n1)/(n2+n1))**2
   assert abs(rs-d['Rs'])<2e-7 and abs(rp-d['Rp'])<2e-7
   assert abs(d['Ts']-(1-rs))<2e-7 and abs(d['Tp']-(1-rp))<2e-7
   assert abs(d['errS']-abs(rs-normal))<2e-7 and abs(d['errP']-abs(rp-normal))<2e-7
   maxerr=max(maxerr,abs(rs-d['Rs']),abs(rp-d['Rp']));states[d['state']]+=1
  print('P449',len(z),'complex admittance boundary solve, energy/normal-incidence approximation verified',dict(states),'max delta',maxerr,'SHA',sha(n))
 elif n==455:
  z=json.loads((prj(n)/'evidence/raw.json').read_text());metrics=list(csv.DictReader((prj(n)/'evidence/metrics.csv').open()))
  xy=np.array([(x+.5,y+.5) for y in range(48) for x in range(48)]);j=0;cv_up=0;improved=[0,0]
  for sample in z:
   prev=None;oldcenter=None
   for r in sample['steps']:
    p=np.asarray(r['centers']);dist=np.sum((xy[:,None,:]-p[None,:,:])**2,axis=2);mins=dist.min(axis=1)
    # deterministic first among ties at tolerance; reconstruct exact centroid updates
    ix=np.argmax(dist<=mins[:,None]+1e-10,axis=1);num=np.bincount(ix,minlength=len(p));v=np.mean(dist[np.arange(len(xy)),ix])/48**2;cv=float(num.std()/num.mean())
    assert list(num)==r['counts'] and abs(v-r['mse'])<1e-12 and abs(cv-r['cv'])<1e-12
    if oldcenter is not None:assert np.allclose(oldcenter,p,rtol=0,atol=2e-10)
    oldcenter=np.array([xy[ix==i].mean(axis=0) if num[i] else p[i] for i in range(len(p))])
    m=metrics[j];j+=1;assert abs(float(m['mse_normalized'])-v)<1e-12 and abs(float(m['cell_area_cv'])-cv)<1e-12
    if prev:
     assert v<=prev[0]+1e-12;cv_up+=cv>prev[1]+1e-12
    prev=(v,cv)
   improved[0]+=sample['steps'][-1]['mse']<sample['steps'][0]['mse'];improved[1]+=sample['steps'][-1]['cv']<sample['steps'][0]['cv']
  assert j==len(metrics)
  print('P455',len(z),'runs',j,'states independent raster centroid and distance, final lower',improved,'CV increase steps',cv_up,'SHA',sha(n))
 elif n==459:
  z=json.loads((prj(n)/'evidence/experiment.json').read_text())['samples'];tot=Counter()
  for d in z:
   s=d['text'];truth=offsets(d['labels']);native=offsets(d['nativeParts'])
   # character scanner, independent from regex engine
   reg=[];i=0
   while i<len(s):
    if s[i] not in '.!?。！？…':i+=1;continue
    while i<len(s) and s[i] in '.!?。！？…':i+=1
    while i<len(s) and s[i] in ' \r\n\t':i+=1
    if i<len(s):reg.append(u16(s[:i]))
   assert truth==d['expected'] and native==d['native'] and reg==d['regex']
   assert ''.join(d['labels'])==''.join(d['nativeParts'])==''.join(d['regexParts'])==s
   for kind,seq in [('native',native),('regex',reg)]:
    x=counts(truth,seq);y=d[kind+'Score'];assert x==(y['tp'],y['fp'],y['fn'])
    for i,nm in enumerate(('tp','fp','fn')):tot[kind+'_'+nm]+=x[i]
    f=2*x[0]/(2*x[0]+x[1]+x[2]) if 2*x[0]+x[1]+x[2] else None;assert f==y['f1']
  print('P459',len(z),'hand labelled cases independent UTF16 and scanner/score',dict(tot),'SHA',sha(n))
 elif n==461:
  z=json.loads((prj(n)/'evidence/experiment.json').read_text());tot=Counter()
  for d in z:
   s,p,q=d['s'],d['p'],d['q'];slots=max(0,len(s)-len(p)+1);m=len(p)
   def h(t):return sum((ord(c)+1)*pow(257,len(t)-i-1,q) for i,c in enumerate(t))%q
   ph=h(p);matches=[];hits=0;checks=0
   for i in range(slots):
    w=s[i:i+m]
    if h(w)==ph:
     hits+=1
     for j,(a,b) in enumerate(zip(w,p)):
      checks+=1
      if a!=b:break
     if w==p:matches.append(i)
   assert matches==[i for i in range(slots) if s[i:i+m]==p]==d['positions']==d['kmpPositions']
   assert (ph,hits,checks,hits-len(matches),slots,max(0,slots-1))==(d['patternHash'],d['candidates'],d['verifications'],d['collisions'],d['hashChecks'],d['rolls'])
   pi=[max((k for k in range(i+1) if p[:k]==p[i+1-k:i+1]),default=0) for i in range(m)];assert pi==d['pi']
   tot[q]+=hits-len(matches)
  print('P461',len(z),'full window recomputation, exact substring and brute prefix function',dict(tot),'SHA',sha(n))
def browser(n):
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  for width in (1440,320):
   ctx=b.new_context(viewport={'width':width,'height':900},offline=True);pg=ctx.new_page();err=[];net=[]
   pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((prj(n)/'index.html').resolve().as_uri())
   if n==449:
    pg.fill('#n1','1.5');pg.fill('#n2','1');pg.fill('#theta','70');assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert '全反射' in pg.locator('#state').inner_text()
    pg.fill('#n1','1');pg.click('#solve');assert '同介质' in pg.locator('#state').inner_text();pg.fill('#theta','90');pg.click('#solve');assert pg.locator('#rows tr').count()==0
   elif n==455:
    pg.fill('#count','7');pg.fill('#seed','4321');pg.fill('#steps','9');assert pg.locator('#grid canvas').count()==0;pg.click('#run')
    assert pg.locator('#rows tr').count()==10 and pg.locator('#grid canvas').count()==2
    pg.fill('#steps','13');pg.click('#run');assert pg.locator('#grid canvas').count()==0
   elif n==459:
    data=pg.evaluate('experiment()');arch=json.loads((prj(n)/'evidence/experiment.json').read_text())['samples'];assert len(data)==24
    for a,c in zip(data,arch):
     seq=pg.evaluate("x=>Array.from(new Intl.Segmenter(x[0],{granularity:'sentence'}).segment(x[1]),s=>s.index).slice(1)",[a['locale'],a['text']])
     assert seq==a['native']==c['native']
    pg.select_option('#locale','ja-JP');pg.fill('#labels',json.dumps(['🐢が歩く。','鳥が飛ぶ。'],ensure_ascii=False));assert pg.locator('#out').is_hidden();pg.click('#run');assert pg.locator('#out').is_visible();pg.fill('#labels','[1]');pg.click('#run');assert pg.locator('#out').is_hidden()
   else:
    pg.fill('#text','🍃a🍃a🍃');pg.fill('#pat','🍃a');assert pg.locator('#table').inner_text()=='';pg.click('#go')
    assert '0, 2' in pg.locator('#positions').inner_text()
    pg.fill('#pat','zzz');pg.click('#go');assert '完整位置一致' in pg.locator('#result').inner_text();pg.fill('#pat','');pg.click('#go');assert pg.locator('#err').inner_text()
   assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,err,net)
   print(n,width,'actual offline additional input, stale and invalid rejection, no overflow/network PASS',flush=True);ctx.close()
  b.close()
for n in map(int,sys.argv[2:]):validate(n);browser(n)

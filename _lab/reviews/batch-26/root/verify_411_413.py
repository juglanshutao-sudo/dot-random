import json,gzip,hashlib,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p411-*'));raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment-original.sha256').read_text().split()[0]
rows=json.loads(raw);assert len(rows)==72 and len({(r['p'],r['c'],r['k'],r['viewport']) for r in rows})==72
err=0
for r in rows:
 for a in r['measures']:
    pred=r['p']*r['k'];ch=r['c']*r['k'] if a['mode']=='number' else pred
    err=max(err,abs(pred-a['parent']),abs(ch-a['child']),abs(3*ch-a['height']))
assert err<.08
print('P411 independent CSS inherited computed factor vs length, 216 actual measurements, max error',err)
p2=next(root.glob('p413-*'));raw=gzip.decompress((p2/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p2/'evidence/experiment.sha256').read_text().split()[0]
rows=json.loads(raw);assert len(rows)==108
def insert(t,k):
    if t is None:return (k,None,None)
    a,l,r=t
    return (a,insert(l,k),r) if k<a else (a,l,insert(r,k))
def path(t,k):
    out=[]
    while t:
      a,l,r=t;out.append(a)
      if a==k:break
      t=l if k<a else r
    return out
def height(t):return 0 if t is None else 1+max(height(t[1]),height(t[2]))
def rotate(t,k):
    a,l,r=t
    if l and l[0]==k:
       b,ll,lr=l;return (b,ll,(a,lr,r))
    if r and r[0]==k:
       b,rl,rr=r;return (b,(a,l,rl),rr)
    if k<a:return (a,rotate(l,k),r)
    return (a,l,rotate(r,k))
def ordered(t):return [] if t is None else ordered(t[1])+[t[0]]+ordered(t[2])
wins=[0,0,0]
for row in rows:
    b=s=None;keys=row['input']['keys'];queries=row['input']['queries'];res=row['result']['rows']
    for k in keys:b=insert(b,k);s=insert(s,k)
    bc=sc=0
    assert len(res)==len(queries)==200
    for k,r in zip(queries,res):
      bp=path(b,k);sp=path(s,k);node=sp[-1];rots=0
      while len(sp)>1:
        if len(sp)==2:s=rotate(s,node);rots+=1
        else:
          g,a,z=sp[-3:];assert z==node
          if (a<g)==(z<a):s=rotate(s,a);s=rotate(s,z)
          else:s=rotate(s,z);s=rotate(s,z)
          rots+=2
        sp=path(s,node)
      assert (r['key'],r['found'],r['bst'],r['splay'],r['rot'],r['bstHeight'],r['splayHeight'],r['root'])==(k,k in keys,len(bp),rots+1,rots,height(b),height(s),node),(r,k)
      assert ordered(s)==sorted(keys)
      bc+=r['bst'];sc+=r['splay']
    wins[0 if sc<bc else 1 if sc>bc else 2]+=1
print('P413 independent immutable tuple BST + bottom-up rotations: 21600 per-access comparisons/heights/roots/rotations exact, splay fewer/more/tie',wins)
if os.environ.get('RUN_BROWSER'):
 with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
    for width in [1440,320]:
      q=b.new_page(offline=True,viewport={'width':width,'height':900});err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
      q.goto((p/'index.html').as_uri());q.locator('#p').fill('20');q.locator('#c').fill('40');q.locator('#k').fill('1.5');q.locator('#run').click();m=q.evaluate('window.measurement');assert [x['height'] for x in m['measures']]==[180,90,90];q.locator('#p').fill('20.583');q.locator('#c').fill('27.756');q.locator('#k').fill('2.264');q.locator('#run').click();assert q.locator('#results').is_hidden() and q.evaluate('window.measurement===null');q.locator('#c').fill('');assert q.locator('#results').is_hidden()
      q.goto((p2/'index.html').as_uri());q.locator('#n').fill('1');q.locator('#m').fill('47');q.locator('#go').click();assert 'BST 47 次比较 · Splay 47 次比较 · 0 次旋转' in q.locator('#result').inner_text();assert q.locator('#table tr').count()==48
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err;assert not net,net;q.close();print(width,'P411/P413 actual offline entry PASS')
    b.close()

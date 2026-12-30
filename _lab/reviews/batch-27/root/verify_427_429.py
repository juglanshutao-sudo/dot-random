import json,gzip,hashlib,os,sys,itertools
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p427-*'));raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
doc=json.loads(raw);rows=doc['rows'];assert len(rows)==288
rng=[[],[]]
for row in rows:
    pairs=row['pairs'];items=row['items'];n=len(items);a=[]
    for i in range(n):
      j=next((j for j,k in enumerate(a) if pairs[i][k]<0),len(a));a.insert(j,i)
    lex=sorted(range(n),key=lambda i:items[i].encode('utf-16-be','surrogatepass'))
    assert a==row['order'] and lex==row['lex']
    pos={x:i for i,x in enumerate(lex)}
    inv=sum(pos[i]>pos[j] for i,j in itertools.combinations(a,2));eq=sum(pairs[i][j]==0 for i,j in itertools.combinations(range(n),2))
    assert inv==row['inversions'] and eq==row['equal']
    assert all(pairs[i][j]==-pairs[j][i] for i in range(n) for j in range(n))
    rng[0].append(inv);rng[1].append(eq)
print('P427 independent stable insertion over recorded native pair signs & UTF16 bytes oracle, 288 groups; inversion/equal ranges',[(min(v),max(v)) for v in rng],doc['meta'])
p2=next(root.glob('p429-*'));raw=gzip.decompress((p2/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p2/'evidence/experiment.sha256').read_text().split()[0]
rows2=json.loads(raw);assert len(rows2)==162
def decode(b,w):
    n=int.from_bytes(b[:4],'big');out=bytearray();i=4
    while i<len(b):
      if b[i]==0:out.append(b[i+1]);i+=2
      elif b[i]==1:
        d,l=b[i+1:i+3];assert 1<=d<=min(w,len(out)) and 3<=l<=255
        for _ in range(l):out.append(out[-d])
        i+=3
      else:raise AssertionError(b[i])
    assert len(out)==n;return bytes(out)
def match(x,i,w):
    # independently identify longest via binary-search prefix equality for each distance;
    # comparing original source slices naturally handles overlapping reference
    best=(0,0)
    for d in range(1,min(w,i)+1):
      lo,hi=0,min(255,len(x)-i)
      while lo<hi:
        k=(lo+hi+1)//2
        if x[i:i+k]==x[i-d:i-d+k]:lo=k
        else:hi=k-1
      if lo>best[0]:best=(lo,d)
    return best
def encode(x,w,lazy):
    out=bytearray(len(x).to_bytes(4,'big'));i=0
    while i<len(x):
      l,d=match(x,i,w);delay=lazy and l>=3 and i+1<len(x) and match(x,i+1,w)[0]>l
      if l<3 or delay:out.extend((0,x[i]));i+=1
      else:out.extend((1,d,l));i+=l
    return bytes(out)
stats={}
for row in rows2:
    x=bytes(row['x']);w=row['w'];assert len(x)==row['n']
    for k in ('greedy','lazy'):
      b=bytes(row[k]['bytes']);assert decode(b,w)==x and encode(x,w,k=='lazy')==b
    a=len(row['greedy']['bytes']);b=len(row['lazy']['bytes']);c=stats.setdefault(row['m'],[0,0,0]);c[0 if b<a else 1 if b>a else 2]+=1
print('P429 independent binary-search longest-prefix encoder & stream decoder; 324 exact streams and roundtrip, lazy wins/losses/ties',stats)
if os.environ.get('RUN_BROWSER'):
 with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
    for width in [1440,320]:
      q=b.new_page(offline=True,viewport={'width':width,'height':900});err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
      q.goto((p/'index.html').as_uri());q.locator('#list').fill('file100\nfile02\nfile1\nfile2');q.locator('#run').click()
      assert q.locator('#collator li').first.inner_text().startswith('file1 ')
      q.locator('#list').fill('a');assert q.locator('#results').is_hidden()
      q.goto((p2/'index.html').as_uri());q.locator('#n').fill('37');q.locator('#w').fill('7');q.locator('#mode').select_option('runs');q.locator('#go').click();assert '回环通过' in q.locator('#result').inner_text()
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');q.locator('#w').fill('0');q.locator('#go').click();assert '窗口' in q.locator('#err').inner_text()
      assert not err,err;assert not net,net;q.close();print(width,'P427/P429 actual offline entry PASS')
    b.close()

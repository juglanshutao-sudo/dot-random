import sys,os,math,collections,bisect,itertools
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P253-independent.py').read_text().split('raw=gzip.decompress')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for weights,k,seed in [([1],1,0),([0,1000000,0],20000,4294967295),([1000000]*128,20000,0),([0]*127+[1],20000,4294967295),([1,2,3,5],1234,123)]:
   page.fill('#data',','.join(map(str,weights)));page.fill('#k',str(k));page.fill('#seed',str(seed));assert not page.locator('#table tr').count();page.click('#run');assert page.locator('#table tr').count()==len(weights)+1
   # Decode real DOM alias table and replay independently.
   rows=[x.split('\t') for x in page.locator('#alias tr').all_inner_texts()[1:]];total=sum(weights);cut=[int(x[1].split('/')[0].strip()) for x in rows];alias=[int(x[2]) for x in rows];n=len(weights);mass=[0]*n
   for i,c in enumerate(cut):mass[i]+=c;mass[alias[i]]+=total-c
   assert mass==[v*n for v in weights]
   a=ns['rng'](seed);rng_cdf=ns['rng'](seed^0xe37d19a3);cnt=[0]*n;cc=[0]*n;cum=list(itertools.accumulate(weights))
   for _ in range(k):
    i=a(n);v=a(total);cnt[i if v<cut[i] else alias[i]]+=1;cc[bisect.bisect_right(cum,rng_cdf(total))]+=1
   vals=[x.split('\t') for x in page.locator('#table tr').all_inner_texts()[1:]]
   for i,row in enumerate(vals):
    p0=weights[i]/total;want=[p0,cnt[i]/k,abs(cnt[i]/k-p0),cc[i]/k,abs(cc[i]/k-p0)]
    assert int(row[0])==i and all(abs(float(x)-v)<.000005001 for x,v in zip(row[1:],want))
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('data','3,1'),('k','100'),('seed','0')]:
   page.click('#run');assert page.locator('#table tr').count()>1
   page.fill('#'+id,v);assert not page.locator('#table tr').count() and not page.locator('#alias tr').count()
  for bad in ['0,0','-1,1','2.5,1',','.join(['1']*129)]:
   page.fill('#data',bad);page.click('#run');assert not page.locator('#table tr').count() and page.locator('#err').inner_text()
  assert not err and not net
  page.close();print(w,'actual singleton, zero/extreme 128 categories and max20000, DOM alias mass and observed counts, stale/invalid')
 b.close()

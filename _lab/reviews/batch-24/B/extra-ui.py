import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,random,sys
B=Path(__file__).resolve().parent;R=Path(__file__).resolve().parents[4]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for id in map(int,sys.argv[1:]):
  p=next(R.glob(f'p{id}-*'));lines=[]
  for w in [1440,320]:
   q=b.new_page(offline=True,viewport={'width':w,'height':844});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url))
   q.goto((p/'index.html').as_uri())
   def fill(k,v):q.locator('#'+k).fill(str(v))
   def click(k):q.locator('#'+k).click()
   def t(k):return q.locator('#'+k).inner_text()
   if id==377:
    rng=random.Random(1234);data=[]
    for j in range(18):
     W=rng.randint(2,12);H=rng.randint(3,12);grid=set();rows=[]
     for y in range(H):
      row=[]
      for x in range(W):
       if (x,y) in grid:continue
       widths=[v for v in range(1,W-x+1) if all((k,y) not in grid for k in range(x,x+v))]
       wd=1 if y==0 or x==W-1 else rng.choice(widths);h=1 if x+wd==W else rng.randint(1,H-y);row.append([wd,h]);grid.update((xx,yy) for xx in range(x,x+wd) for yy in range(y,y+h))
      rows.append(row)
     data.append([W,json.dumps(rows)])
    results=q.evaluate("""data=>data.map(([w,r])=>{document.querySelector('#w').value=w;document.querySelector('#rows').value=r;document.querySelector('#run').click();return [document.querySelector('#check').innerText,document.documentElement.scrollWidth]})""",data)
    assert all('吻合' in x[0] and x[1]<=w for x in results),results
   elif id==378:
    n=10**60-1;fill('n',n);fill('header',f'bytes={n//2}-{n-1}');click('run');assert t('code').startswith('206')
    assert f'{n//2}-{n-1}/{n}' in t('headers')
    assert q.locator('#headers').evaluate('(x)=>x.scrollWidth<=x.clientWidth')
   elif id==382:
    # 16 rows, 8 columns, two choices per column: 256 exact covers
    fill('data','\n'.join(' '.join(str(int(i//2==j)) for j in range(8)) for i in range(16)));click('run');assert '全部解 256 个' in t('result')
   elif id==383:
    n=256;x=10**30-1;fill('a',','.join([str(x)]*n));fill('b',','.join([str(-x)]*n));click('run')
    assert '逐项 一致' in t('result') and str(-n*x*x) in t('table')
   elif id==380:
    import zlib
    q.locator('#mode').select_option('hex');a=bytes(range(256))*16
    fill('a',a.hex());fill('b',a[::-1].hex());click('run')
    assert t('ca')==f'{zlib.crc32(a):08X}' and t('cb')==f'{zlib.crc32(a[::-1]):08X}'
   elif id==379:
    q.locator('#profile').select_option('mixed');fill('seed',4294967295);fill('budget',48);click('run');assert '精确可逆' in t('status')
   elif id==384:
    a=','.join(['1000000']*32);fill('p',97);fill('a',a);fill('b',a);click('run');assert 'GCD系数 ['+', '.join(['1']*32)+']' in t('result')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'),(id,w,q.evaluate('document.documentElement.scrollWidth'))
   assert not err and all(x.startswith(('file:','blob:','about:')) for x in req)
   print(id,w,'extreme actual UI PASS',flush=True);lines.append(f'{id} {w} extreme actual UI PASS');q.close()
  (B/f'P{id}-long.log').write_text('\n'.join(lines)+'\n')
 b.close()

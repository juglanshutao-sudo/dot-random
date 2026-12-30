from pathlib import Path
import os,sys,json,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p557-bin-packing'
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==74
def optimum(a,c):
 # min lexicographic (bins, load in last bin), appending one item to last or new bin, all orders
 N=1<<len(a);dp=[(len(a)+1,0)]*N;dp[0]=(1,0)
 for mask in range(1,N):
  m=mask
  while m:
   bit=m&-m;i=bit.bit_length()-1;x,y=dp[mask^bit];z=(x,y+a[i]) if y+a[i]<=c else (x+1,a[i]);dp[mask]=min(dp[mask],z);m-=bit
 return dp[-1][0]
g=[0,0]
for r in rows:
 a=r['a'];c=r['c'];opt=optimum(a,c);assert opt==len(r['opt'])
 for k in ['ff','ffd','opt']:
  witness=r[k];assert sorted(sum(witness,[]))==list(range(len(a))) and all(sum(a[i] for i in b)<=c for b in witness)
 if 'seed' in r:g[0]+=len(r['ff'])>opt;g[1]+=len(r['ffd'])>opt
print('74 independent min bins/last load bitmask DP optima, gap counts',g)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#ffdExample').click();assert 'FFD 3' in pg.locator('#result').inner_text() and '最优 2' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('2,2,2,2,2');pg.locator('#c').fill('4');assert '变更' in pg.locator('#result').inner_text();pg.locator('#go').click();assert '最优 3' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('5');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#boxes').inner_html()=='';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS actual counterexample, stale and invalid, native dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

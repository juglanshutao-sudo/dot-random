from pathlib import Path
import os,sys,json,hashlib,math,itertools
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p573-tsp-exact'
rows=json.loads((p/'evidence/experiment.json').read_text())
perms={}
for n in {r['n'] for r in rows}:
 P=np.array(list(itertools.permutations(range(1,n))),dtype=np.int16)
 # exploit reversal symmetry, then vectorized route cost
 P=P[P[:,0]<P[:,-1]];perms[n]=np.column_stack([np.zeros(len(P),dtype=np.int16),P,np.zeros(len(P),dtype=np.int16)])
gap=[];maxdiff=0
for r in rows:
 a=np.array(r['a']);n=len(a);D=np.linalg.norm(a[:,None,:]-a[None,:,:],axis=2);P=perms[n];best=np.min(np.sum(D[P[:,:-1],P[:,1:]],axis=1))
 for key,cost in [('opt',r['cost']),('nn',r['nnCost'])]:
  path=r[key];assert path[0]==path[-1]==0 and sorted(path[:-1])==list(range(n));assert abs(sum(D[i,j] for i,j in zip(path,path[1:]))-cost)<1e-7
 maxdiff=max(maxdiff,abs(best-r['cost']));gap.append(r['nnCost']/best-1)
assert maxdiff<1e-7
print('independent reverse-symmetry vectorized exact tours',len(rows),'max cost discrepancy',maxdiff,'gaps',sum(x>1e-9 for x in gap),max(gap))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#a').fill('0 0\n3 0\n3 4\n0 4');assert '变更' in pg.locator('#result').inner_text();pg.locator('#go').click();assert '最优 14.0000' in pg.locator('#result').inner_text();pg.locator('#a').fill('0 0\n0 0\n1 1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#graphs').inner_html()=='';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS native rectangle closed route/invalid, dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

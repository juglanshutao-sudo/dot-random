from pathlib import Path
import os,sys,json,hashlib,itertools
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p541-max-clique'
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==72
for r in rows:
 A=r['A'];n=r['n'];assert len(A)==n and all(not A[i][i] and all(A[i][j]==A[j][i] for j in range(n)) for i in range(n))
 def ok(c):return all(A[i][j] for i,j in itertools.combinations(c,2))
 opt=next(k for k in range(n,0,-1) if any(ok(c) for c in itertools.combinations(range(n),k)))
 assert opt==len(r['best'])==len(r['exact']) and ok(r['best']) and ok(r['exact']) and r['subsets']==2**n
print('descending combination oracle PASS',len(rows),'summed n14 branch calls',[(d,sum(r['nodes'] for r in rows if r['n']==14 and r['density']==d)) for d in [15,50,85]])
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri());pg.locator('#n').fill('5');pg.locator('#e').fill('0 1\n1 2\n2 0\n3 4');assert '变更' in pg.locator('#result').inner_text();pg.locator('#go').click();assert '最大团 3' in pg.locator('#result').inner_text();pg.locator('#e').fill('0 0');pg.locator('#go').click();assert pg.locator('#err').inner_text();assert not pg.locator('#graph').inner_html();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not e;pg.close()
 b.close()
print('PASS native dual width triangle/invalid/stale, exact SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

from pathlib import Path
import json,hashlib,os,sys
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]); sha=hashlib.sha256((root/'index.html').read_bytes()).hexdigest()
records=json.loads((root/'evidence/experiment.json').read_text())
# exact unreduced Fibonacci, independent Python integer recurrence, then modular check all traces
indices={int(r['n'])+1 for r in records}|{int(r['n']) for r in records}
for r in records:
 for t in r['doubling']['trace']:
  i=int(t['prefix']);indices.update((i,i+1))
a,b=0,1; exact={}
for i in range(max(indices)+1):
 if i in indices:exact[i]=a
 a,b=b,a+b
for r in records:
 n,m=int(r['n']),int(r['m']);bl=n.bit_length();pop=n.bit_count()
 for k in ('doubling','matrix','linear'):
  t=r[k];assert int(t['value'])==exact[n]%m and int(t['next'])==exact[n+1]%m
 assert (r['doubling']['add'],r['doubling']['mul'])==(3*bl+pop,3*bl)
 assert (r['matrix']['add'],r['matrix']['mul'])==(4*(bl+pop),8*(bl+pop))
 assert (r['linear']['add'],r['linear']['mul'])==(n,0)
 for d,t in zip(r['doubling']['trace'],r['matrix']['trace']):
  i=int(d['prefix']);assert int(d['f'])==exact[i]%m and int(d['g'])==exact[i+1]%m
  assert list(map(int,t['mat'][:2]))==[exact[i+1]%m,exact[i]%m]
print('sha',sha,'all',len(records),'raw records and prefix traces verified from exact recurrence')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':820},offline=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto((root/'index.html').as_uri());q.locator('#n').fill('47');q.locator('#m').fill('113');assert '输入已变更' in q.locator('#result').inner_text();q.locator('#go').click();a,b0=0,1
  for i in range(47):a,b0=b0,a+b0
  assert (' = '+str(a%113)) in q.locator('#result').inner_text();q.locator('#which').select_option('matrix');assert q.locator('#trace tbody tr').count()==47 .bit_length() if q.locator('#trace tbody').count() else 'Qᵏ' in q.locator('#trace').inner_text()
  q.locator('#m').fill('1');q.locator('#go').click();assert ' = 0' in q.locator('#result').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close();print(w,'actual offline interaction and stale-state check PASS')
 b.close()

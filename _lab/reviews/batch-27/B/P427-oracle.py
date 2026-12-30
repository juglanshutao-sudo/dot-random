import os
from pathlib import Path
import functools,gzip,json,hashlib,itertools
from playwright.sync_api import sync_playwright
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
d=json.loads(raw);R=d['rows'];assert len(R)==288
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 assert b.version==d['meta']['version']
 q=b.new_page(offline=True);q.goto('about:blank')
 pairs=q.evaluate("""rows=>rows.map(r=>r.items.map(a=>r.items.map(b=>Math.sign(a.localeCompare(b,r.loc,{numeric:r.numeric,sensitivity:r.sensitivity,usage:'sort'})))))""",R)
 b.close()
total=0
for r,pair in zip(R,pairs):
 assert pair==r['pairs'];n=len(pair)
 # independent stable ordering, use comparator and secondary original index.
 o=sorted(range(n),key=functools.cmp_to_key(lambda i,j:pair[i][j] or i-j))
 lex=sorted(range(n),key=lambda i:r['items'][i].encode('utf-16-be'))
 assert o==r['order'] and lex==r['lex']
 ranks={v:i for i,v in enumerate(lex)}
 eq=sum(pair[i][j]==0 for i,j in itertools.combinations(o,2));inv=sum(ranks[i]>ranks[j] for i,j in itertools.combinations(o,2))
 assert (eq,inv)==(r['equal'],r['inversions']);total+=n*n
print('PASS 288 recorded browser locale options, independent native localeCompare pair replay',total,'matrix values and Python stable sort / UTF16 / inversion oracle')

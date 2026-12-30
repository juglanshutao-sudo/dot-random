from pathlib import Path
import hashlib,json,os,sys,unicodedata as ud,collections
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p235-*'));x=json.loads((p/'evidence/experiment.json').read_text());rows=x['rows'];assert len(rows)==84
func={'exact':lambda s:s.encode('utf8'),**{k:(lambda s,k=k:ud.normalize(k,s)) for k in ('NFC','NFD','NFKC')}}
summary={};groups={};canon=compat=0
for r in rows:
 assert all((f(r['left'])==f(r['right']))==r['rel'][k] for k,f in func.items())
 canon+=not r['rel']['exact'] and r['rel']['NFC'];compat+=not r['rel']['NFC'] and r['rel']['NFKC']
for k,f in func.items():
 counts=collections.Counter(f(r[i]) for r in rows for i in ('left','right'));summary[k]=len(counts);groups[k]=sum(v>1 for v in counts.values())
assert summary==x['summary'] and groups==x['groups'] and canon==36 and compat==24
print('P235',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),len(rows),'pairs, 168 UTF8 records',summary,groups,canon,compat,ud.unidata_version)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  data=['Ａ','A','A\u0301','Á','A\uFE0F','A '];pg.locator('#source').fill('\n'.join(data));pg.locator('#query').fill('A');assert pg.locator('#result').is_hidden();pg.locator('#run').click()
  for i,(k,f) in enumerate(func.items()):
   expected=', '.join(str(j+1) for j,v in enumerate(data) if f(v)==f('A'))
   assert '匹配行 '+expected+' ·' in pg.locator('#rows .row').nth(i).inner_text()
  pg.locator('#source').fill('\n'.join(['À','A\u0300']*100));pg.locator('#query').fill('À');pg.locator('#run').click()
  assert pg.locator('#rows .row').nth(1).evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  with pg.expect_download() as dl:pg.locator('#export').click()
  assert json.loads(Path(dl.value.path()).read_text())==x
  assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,'canonical/compat/variation and space distinct, 200 lines, exact JSON export PASS');c.close()
 b.close()

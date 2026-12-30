import os,pathlib,json,itertools,quopri,re,random
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri());assert page.locator('#out').is_visible()
  cases=[('text',s) for s in ['', 'A=中 \nB\rC\r\n','\ufeff🌿e\u0301','\r\n\r\n','A'*76,'字'*600,'  \t\n','😺'*512]]+[('binary',a) for a in [[],list(range(256)),[13,10,61,0,255],[65]*75,[65]*76,[65]*77,[255]*2048]]
  rng=random.Random(491)
  cases += [('binary',[rng.randrange(256) for _ in range(n)]) for n in [1,25,26,75,76,100,200,511,1024,2048]]
  for mode,v in cases:
   r=page.evaluate('([m,v])=>m==="text"?Model.encodeText(v):Model.encodeBinary(v)',[mode,v]);q=r['qp'];data=re.sub(r'\r\n|\r|\n','\r\n',v).encode() if mode=='text' else bytes(v);assert quopri.decodestring(q.encode())==data==bytes(r['bytes']);assert max(r['lines'])<=76
   d=page.evaluate('([m,q])=>m==="text"?Model.decodeText(q):Model.decodeBinary(q)',[mode,q]);assert bytes(d['bytes'])==data
   if w==1440:records.append({'mode':mode,'input':v,'actual':r})
  page.locator('#sampleText').click();assert page.locator('#out').is_visible();page.locator('#decode').click();assert '已验证' in page.locator('#status').inner_text()
  for q in ['A\nB','=az','A'*77,'=FF','A ']:
   page.locator('#encoded').fill(json.dumps(q));assert page.locator('#out').is_hidden();page.locator('#decode').click();assert page.locator('#out').is_hidden()
  page.locator('#sampleBinary').click();assert page.locator('#out').is_visible();page.locator('#encoded').fill(json.dumps('a\r\nb'));page.locator('#decode').click();assert page.locator('#out').is_hidden()
  page.locator('#sampleText').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/roundtrip.json').write_text(json.dumps({'browser':b.version,'cases':records},ensure_ascii=False,indent=2));b.close()
print('50 actual native QP encode/decode cases across widths verified by independent Python quopri/UTF8, 76 columns, malformed text/binary UI and stale/no overflow PASS')

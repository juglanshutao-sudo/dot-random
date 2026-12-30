import os
import json,subprocess,random,html.entities
from playwright.sync_api import sync_playwright
rng=random.Random(236);vals=list(range(0,161))+[0xd7ff,0xd800,0xdfff,0xe000,0xfdd0,0xfdef,0xfffe,0xffff,0x10000,0x10fffe,0x10ffff,0x110000,999999999999999999999]
vals += [rng.randrange(0,0x120000) for _ in range(150)]
tokens=[f'&#{x};' for x in vals]+[f'&#x{x:X};' for x in vals]
tokens += ['&'+k+';' for k in ['amp','lt','gt','quot','apos','nbsp','copy','reg','euro','hellip','mdash','ndash','times','divide','alpha','beta']]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>M.decode(s))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(tokens).encode()))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 page=b.new_page(offline=True)
 # numeric/name references only; no arbitrary HTML from external or user
 expected=page.evaluate("""a=>a.map(s=>{let doc=new DOMParser().parseFromString('<div id="x">'+s+'</div>','text/html');return doc.getElementById('x').textContent})""",tokens)
 b.close()
assert [x['text'] for x in out]==expected
for t,r in zip(tokens,out):
 if r['warnings']:
  assert len(r['warnings'])==1 and r['warnings'][0]['at']==0 and r['warnings'][0]['token']==t
  assert int(r['warnings'][0]['point'][2:],16)==ord(r['text'])
bad=['&amp','&','&nonsense;','&constructor;','\x00','\r','\ud800','&#x;','&#-1;','&#1']
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>{try{M.decode(s);return false}catch{return true}})))"
assert all(json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(bad).encode())))
print('PASS',len(tokens),'independent actual offline Chromium HTML parser numeric/named entities, diagnostic codepoints, 10 out-of-scope rejects')

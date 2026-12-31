import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent;cases=[];negative=[]
def save(b):
 raw=json.dumps(dict(browser=b.version,cases=cases,negative=negative),ensure_ascii=False).encode()
 (r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
def check(page,w,extra=''):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(r/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());obs={}
  for base,y,sample in itertools.product(['alphabetic','auto','middle','central','hanging'],[48,82],['Agjp','HIME']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(base=base,y=y,sample=sample))
   assert a['baseline']==base and a['box']['h']>0 and a['box']['w']>0
   obs[(base,y,sample)]=a
   cases.append(dict(viewport=w,actual=a))
   if base=='alphabetic':
    try:assert abs(a['topFromAnchor'])<.1
    except AssertionError:negative.append(dict(assumption='SVG y is top',actual=a))
    else:raise AssertionError('V0 passed')
  for base,sample in itertools.product(['alphabetic','auto','middle','central','hanging'],['Agjp','HIME']):
   a=obs[(base,48,sample)];d=obs[(base,82,sample)];assert abs(d['box']['y']-a['box']['y']-34)<.1
   assert a['box']['h']==d['box']['h'] and a['box']['w']==d['box']['w']
  for sample in ['Agjp','HIME']:
   z={base:obs[(base,48,sample)]['topFromAnchor'] for base in ['alphabetic','auto','middle','central','hanging']}
   assert z['auto']==z['alphabetic'] and z['alphabetic']<z['middle']<z['hanging'] and z['alphabetic']<z['central']<z['hanging'],z
   assert abs(obs[('central',48,sample)]['centerFromAnchor'])<2.0,obs[('central',48,sample)]
  page.locator('#base').select_option('central');page.locator('#y').select_option('82');assert page.evaluate('read().y')==82;assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==8
print(len(cases),'native SVG baseline bbox observations PASS')

from pathlib import Path
import sys,os,json,random,subprocess,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p861-front-coded-dictionary'
rng=random.Random(861);cases=[]
for n in [1,2,3,7,16,33,64,65,128]:
 for rep in range(6):
  prefix=['', '前缀🔍', '𝄞', '\ufeff','XYZabc'*25,'繁體𠮷'][rep]
  words=[prefix+str(j)+''.join(rng.choice('aé猫𝒜🙂') for _ in range(rng.randrange(0,12))) for j in range(n)]
  rng.shuffle(words)
  for k in (1,3,8,19,64):cases.append((words,k))
cases += [(['x'*255,'x'*254+'y','x'*254],k) for k in [1,2,3,64]]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([w,k])=>{let z=M.encode(w,k);return {stream:[...z.bytes],offset:z.offsets,direct:z.direct,compressed:z.compressed,out:w.map((_,i)=>M.access(z,i))}})))"],input=json.dumps(cases),text=True,cwd=p))
counts=[0,0,0];checks=0
for (words,k),r in zip(cases,res):
 raw=sorted(x.encode('utf-8') for x in words)
 stream=bytearray();offsets=[];reference=[]
 for start in range(0,len(raw),k):
  offsets.append(len(stream));prev=b''
  for j,word in enumerate(raw[start:start+k]):
   common=os.path.commonprefix([prev,word]);suffix=word[len(common):];stream.extend(bytes([len(common),len(suffix)]));stream.extend(suffix);reference.append({'word':word.decode('utf-8'),'reads':j+1});prev=word
 direct=sum(map(len,raw))+5*len(raw);compressed=len(stream)+4*len(offsets)
 assert list(stream)==r['stream'] and offsets==r['offset'] and r['direct']==direct and r['compressed']==compressed
 assert r['out']==reference;checks+=len(reference);counts[0 if compressed<direct else 1 if compressed>direct else 2]+=1
assert counts[0] and counts[1]
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#words').fill('aaaaa\naaaab\naaaac\n猫');t.locator('#k').fill('3') if t.locator('#k').evaluate('e=>e.tagName')=='INPUT' else t.locator('#k').select_option('3')
  t.locator('#i').fill('2');t.locator('#go').click();assert 'aaaac' in t.locator('#visual').inner_text() and '解码 3 条' in t.locator('#visual').inner_text()
  t.locator('#words').fill('猫\n猫');t.locator('#go').click();assert t.locator('#err').inner_text()
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh Python byte-for-byte UTF8 streams, offsets &',checks,'random-access records. compression win/loss/tie',counts,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

from pathlib import Path
import sys,json,gzip,hashlib,base64,os,io,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p619-shadow-alpha'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(raw);cases=json.loads((p/'evidence/pixels.json').read_text())['cases']
def metrics(im):
 a=np.asarray(im.convert('RGB')).astype(int)[:,90:];assert np.max(a.max(2)-a.min(2))<=1;d=255-a[:,:,0];y,x=np.where(d>=5);return len(x),[int(x.min()+90),int(y.min()),int(x.max()+91),int(y.max()+1)],int(d.sum())
def area(s,mode):
 if mode=='box' or s=='solid':return 80*60
 if s=='bars':return 2*16*44
 return 64*48-32*24
rat=[]
for d in cases:
 rgb=base64.b64decode(raw[d['rawIndex']]);assert hashlib.sha256(rgb).hexdigest()==d['sha'];im=Image.frombytes('RGB',tuple(d['size']),rgb);c,b,z=metrics(im);assert (c,b,z)==(d['count'],d['bbox'],d['dark']);a=area(d['s'],d['mode']);assert a==d['expectedArea']
 if not d['blur']:assert c==a and z==255*a
 else:rat.append(z/(255*a));assert c>a and .88<rat[-1]<1.1
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#shape').select_option('ring');t.locator('#dx').select_option('104');t.locator('#blur').select_option('0');t.locator('#box').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  # Same-origin new asymmetric SVG path inserted via visible SVG element. Exact area 20*30+10*20=800.
  for mode in ['box','drop']:
   t.evaluate('m=>apply("box",m,"bars",104,0)',mode);t.locator('#box path').evaluate("(e)=>e.setAttribute('d','M5 5H25V35H5Z M40 10H50V30H40Z')")
   im=Image.open(io.BytesIO(t.locator('#box').screenshot()));cnt,bbox,dark=metrics(im);ref=4800 if mode=='box' else 800;assert cnt==ref and dark==ref*255,(width,mode,cnt,ref)
  assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'raw image/hash + independent thresholds/area; blurred retained integrated darkness range',min(rat),max(rat),'4 fresh asymmetric captures dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

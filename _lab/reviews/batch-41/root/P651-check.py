from pathlib import Path
import os,sys,json,gzip,hashlib,base64,math,io
from fractions import Fraction
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p651-group-opacity'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
images=[base64.b64decode(x) for x in json.loads(raw)];data=json.loads((p/'evidence/pixels.json').read_text())['cases']
palettes=[[[245,45,45],[40,90,230],[255,255,255]],[[40,195,205],[240,145,30],[30,40,65]],[[255,255,255],[0,0,0],[190,140,215]]]
def reference(A,B,C,a,mode,z):
 a=Fraction(str(a));q=1-a;weights={'background':(0,0,1),'A':(a,0,q),'B':(0,a,q),'overlap':(a*q,a,q*q) if mode=='child' else (0,a,q)}[z];return [int(sum(x*w for x,w in zip(ch,weights))+Fraction(1,2)) for ch in zip(A,B,C)]
maxerr=0
for r in data:
 bits=images[r['rawIndex']];assert hashlib.sha256(bits).hexdigest()==r['sha'];im=Image.frombytes('RGB',tuple(r['size']),bits);actual=list(im.getpixel(tuple(r['pixel'])));assert actual==r['actual'];x=r['input'];ref=reference(*palettes[x['p']],x['a'],r['mode'],x['z']);assert ref==x[r['mode']];d=max(abs(a-b) for a,b in zip(ref,actual));assert d<=3;maxerr=max(maxerr,d)
# Fresh native solid fixture, independent colors/alphas; render without author's JS or fixture.
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];t.on('pageerror',lambda e:errors.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#alpha').select_option('0.75');t.locator('#palette').select_option(index=1);assert len(t.locator('#rows tr').all())==4;assert t.locator('#rows tr').nth(2).locator('td').nth(1).inner_text()!=t.locator('#rows tr').nth(2).locator('td').nth(2).inner_text();assert not errors and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  for a in [.125,.375,.625,.875]:
   for mode in ['group','child']:
    A,B,C=[235,49,101],[55,195,16],[190,140,75];group=a if mode=='group' else 1;child=a if mode=='child' else 1
    t.set_content(f'<style>body{{margin:0}}#frame{{position:relative;width:180px;height:70px;background:rgb({",".join(map(str,C))})}}#g{{position:absolute;inset:0;opacity:{group}}}#g div{{position:absolute;top:10px;height:50px;width:80px;opacity:{child}}}</style><div id="frame"><div id="g"><div style="left:20px;background:rgb({",".join(map(str,A))})"></div><div style="left:70px;background:rgb({",".join(map(str,B))})"></div></div></div>')
    im=Image.open(io.BytesIO(t.locator('#frame').screenshot())).convert('RGB')
    for z,pt in zip(['background','A','overlap','B'],[(2,2),(35,35),(85,35),(130,35)]):
     ref=reference(A,B,C,a,mode,z);act=im.getpixel(pt);d=max(abs(x-y) for x,y in zip(ref,act));assert d<=3,(a,mode,z,ref,act);maxerr=max(maxerr,d)
  c.close()
 b.close()
print(len(data),'archived raw pixel samples +64 independent fresh native samples, rational coverage weights, max quantization',maxerr,'dual browser PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

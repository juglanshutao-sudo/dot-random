import os,pathlib,itertools,json,io,math,statistics,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def model(rgb,b,c,order,stage):
 def clip(x):return min(255,max(0,x))
 def op(x,k):return x*b if k=='B' else c*x+127.5*(1-c)
 return [math.floor(clip(op(clip(op(x,order[0])) if stage else op(x,order[0]),order[1]))+.5) for x in rgb]
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w in [1440,320]:
  page=br.new_page(viewport={'width':w,'height':900},offline=True,device_scale_factor=1);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  for b,c in itertools.product([0,25,50,100,150,200,300],repeat=2):
   z=page.evaluate('([b,c])=>preset(b,c)',[b,c]);r=page.evaluate('()=>{let q=document.querySelector("#samples").getBoundingClientRect();return [...document.querySelectorAll(".swatch")].map(x=>{let a=x.getBoundingClientRect();return{x:a.x-q.x+a.width/2,y:a.y-q.y+a.height/2,i:+x.dataset.i,mode:x.dataset.mode}})}')
   im=Image.open(io.BytesIO(page.locator('#samples').screenshot())).convert('RGB');pixels=[{'i':x['i'],'mode':x['mode'],'pixel':list(im.getpixel((int(x['x']),int(x['y']))))} for x in r]
   for x in pixels:
    q=z['rows'][x['i']];raw=q['rgb'];m=x['mode'];actual=x['pixel']
    if m=='raw':assert actual==raw,(b,c,x,q);continue
    s=model(raw,b/100,c/100,m,True);f=model(raw,b/100,c/100,m,False);assert max(abs(u-v) for u,v in zip(q[m]['stage'],s))<=1 and max(abs(u-v) for u,v in zip(q[m]['final'],f))<=1
    x['stageError']=max(abs(u-v) for u,v in zip(actual,s));x['finalError']=max(abs(u-v) for u,v in zip(actual,f))
   records.append({'viewport':w,'b':b,'c':c,'rows':z['rows'],'pixels':pixels})
  page.locator('#b').fill('-1');assert page.locator('#out').is_hidden();page.locator('#clip').click();assert page.locator('#out').is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 raw=json.dumps({'browser':br.version,'cases':records},separators=(',',':')).encode();(root/'evidence/pixels.json.gz').write_bytes(gzip.compress(raw,mtime=0));(root/'evidence/pixels.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n');br.close()
errs=[v for k in records for v in k['pixels'] if v['mode']!='raw'];print('Filtered native pixels:',len(errs),'stage max',max(v['stageError'] for v in errs),'final max',max(v['finalError'] for v in errs),'stage >2',sum(v['stageError']>2 for v in errs),'final >2',sum(v['finalError']>2 for v in errs))
assert all(v['stageError']<=2 for v in errs), 'Native pixels disagree with stage clipping by >2 levels'
print('98 actual native screenshots, geometry sampling all centers, theory/actual comparisons and invalid/stale/no overflow PASS')

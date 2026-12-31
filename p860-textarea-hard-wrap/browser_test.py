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
from urllib.parse import parse_qs
values=['ABCDEFGHIJKLMNOPQRSTUV','ABC\nDEFGHIJKLMNOPQRST','short']
def normalize(s):return s.replace('\r\n','\n').replace('\r','\n')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  requests=[]
  # Route is intercepted in Playwright, fulfilled with synthetic local response; no external HTTP.
  def handler(route):
   requests.append(dict(method=route.request.method,postData=route.request.post_data,url=route.request.url));route.fulfill(status=200,content_type='text/html',body='synthetic local sink')
  page.route('https://example.invalid/submit',handler)
  page.evaluate("""()=>{let f=$('form');f.method='post';f.action='https://example.invalid/submit';f.target='sink';let i=document.createElement('iframe');i.name='sink';i.hidden=true;document.body.append(i)}""")
  for wrap,cols,val in itertools.product(['soft','hard'],[8,12],values):
   page.evaluate("""v=>{$('wrap').value=v.w;$('cols').value=v.c;update()}""",dict(w=wrap,c=cols));page.locator('#field').fill(val);a=page.evaluate('read()');s=normalize(a['serialized']);assert a['value']==val and a['wrap']==wrap and a['cols']==cols
   if wrap=='soft' or val=='short':assert s==val,(a,val)
   else:assert s.replace('\n','')==val.replace('\n','') and len(s.split('\n'))>len(val.split('\n')),(a,s,val)
   geom=page.evaluate("()=>{let e=$('field'),c=getComputedStyle(e),ctx=document.createElement('canvas').getContext('2d');ctx.font=c.fontSize+' '+c.fontFamily;return {contentWidth:e.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight),advance:ctx.measureText('M').width,lineHeight:parseFloat(c.lineHeight)}}")
   cap=int(geom['contentWidth']/geom['advance']);assert cap>0
   model='\n'.join('\n'.join(line[i:i+cap] for i in range(0,len(line),cap)) if line else '' for line in val.split('\n')) if wrap=='hard' else val
   assert s==model,(a,geom,cap,s,model)
   before=len(requests)
   with page.expect_request('https://example.invalid/submit') as req:
    page.evaluate("HTMLFormElement.prototype.submit.call($('form'))")
   req.value.response();assert len(requests)==before+1;request=requests[-1];decoded=parse_qs(request['postData'])['message'][0]
   assert normalize(decoded)==s,(a,decoded,request)
   assert '\n' not in decoded.replace('\r\n','') and '\r' not in decoded.replace('\r\n',''),decoded
   cases.append(dict(viewport=w,actual=a,intercepted=request,decoded=decoded,expectedNormalized=model,geometry=geom,capacity=cap))
   if wrap=='hard' and val==values[0]:
    try:assert s==val
    except AssertionError:negative.append(dict(assumption='visual wrapping never changes form payload',actual=a))
    else:raise AssertionError('V0 passed')
  page.evaluate("let f=$('form');f.removeAttribute('target');f.removeAttribute('action');f.removeAttribute('method')")
  page.locator('#wrap').select_option('hard');page.locator('#cols').select_option('8');page.locator('#sample').click();assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native textarea hard/soft FormData and intercepted actual POST states PASS')

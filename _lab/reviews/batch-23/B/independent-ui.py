import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import random,json,itertools,hashlib,sys
B=Path(__file__).resolve().parent;R=Path(__file__).resolve().parents[4]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for id in map(int,sys.argv[1:]):
  p=next(R.glob(f'p{id}-*'));sha=hashlib.sha256((p/'index.html').read_bytes()).hexdigest();lines=[sha]
  for w in [1440,320]:
   q=b.new_page(viewport={'width':w,'height':844},offline=True,accept_downloads=True);errors=[];req=[]
   q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url))
   q.goto((p/'index.html').as_uri())
   def fill(k,v):q.locator('#'+k).fill(str(v))
   def click(k):q.locator('#'+k).click()
   def t(k):return q.locator('#'+k).inner_text()
   if id==353:
    fill('I',0);assert q.locator('#table tr').count()==0;click('solve');assert float(q.locator('#stats b').first.inner_text())==0
    for k,v in [('I',-10),('L','.1'),('x',20),('r','.01'),('N',10000)]:fill(k,v)
    click('solve');assert float(q.locator('#stats b').first.inner_text())<0
    assert q.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1})')
    fill('r',0);click('solve');assert q.locator('#stats b').count()==0
   elif id==361:
    rng=random.Random(76);data=[]
    for mode,d,j in itertools.product(['horizontal-tb','vertical-rl','vertical-lr'],['ltr','rtl'],range(12)):
     v=[0,0,-20,-20] if j==0 else [70,70,20,20] if j==1 else [rng.randint(0,70),rng.randint(0,70),rng.randint(-20,20),rng.randint(-20,20)]
     data.append([mode,d,*v])
    results=q.evaluate("""data=>data.map(a=>{['mode','dir','i','b','mi','mb'].forEach((id,i)=>{let x=document.getElementById(id);x.value=a[i];x.dispatchEvent(new Event('input'))});document.querySelector('#run').click();return [document.querySelector('#status').innerText,document.querySelector('#coords').innerText,document.documentElement.scrollWidth<=innerWidth]})""",data)
    assert all('吻合' in x[0] and x[2] for x in results),[x for x in results if '吻合' not in x[0] or not x[2]]
    fill('i','');assert q.locator('#result').is_hidden();click('run');assert q.locator('#result').is_hidden()
   elif id==362:
    fill('schema',json.dumps({'additionalProperties':False}));fill('instance',json.dumps({'x'*23000:1}));click('run');assert q.locator('.error').count()==1
    assert q.locator('.error').evaluate('(x)=>x.scrollWidth<=x.clientWidth')
    fill('instance','{}');assert q.locator('#results').is_hidden();click('run');assert '通过' in t('status')
    fill('schema','{"$ref":"https://example.invalid"}');click('run');assert q.locator('#results').is_hidden()
   elif id==363:
    fill('text','中🙂'*1333+'中');fill('size',1);fill('tail',1);click('run')
    assert '替代 1' in t('streamstat') and '抛错' in t('streamstat')
    with q.expect_download() as d:click('download')
    z=json.loads(d.value.path().read_text()); assert bytes(z['bytes']).decode('utf-8','replace')==z['stream']
    fill('size','');assert q.locator('#result').is_hidden();click('run');assert q.locator('#result').is_hidden()
   elif id==364:
    click('zero');assert t('K')=='0';fill('value','-459.670000001');assert q.locator('#result').is_hidden();click('run');assert q.locator('#result').is_hidden()
    click('interval');fill('value','-1000000000');click('run');assert t('C')=='-555555555.555555556'
   elif id==366:
    a=[1000000,-1000000]*32;fill('data',','.join(map(str,a)));click('run');assert '阶段 21' in t('result')
    assert t('result').count('-1000000')==32
    fill('data','1,2,3');click('run');assert '2幂' in t('err')
   elif id==367:
    fill('n',2);fill('data','0,4,8,0');assert t('result')=='';click('run');assert '成功 2；失败回滚 1；重复 1' in t('result')
    fill('n',32);fill('data',','.join(str(i) for i in range(128)));click('run');assert '成功' in t('result')
   elif id==368:
    fill('text','C'*128);fill('a',1000);fill('b',1000);fill('c',1000);click('encode');click('decode');assert q.locator('#text').input_value()=='C'*128
    fill('code','1/1');click('decode');assert '代码分数' in t('err')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'),(id,w,q.evaluate('document.documentElement.scrollWidth'))
   assert not errors and all(x.startswith(('file:','blob:','about:')) for x in req),(id,w,errors,req)
   line=f'{id}, {w}px actual offline interaction PASS; no overflow, errors or external requests'
   print(line,flush=True);lines.append(line);q.close()
  (B/f'P{id}-ui.log').write_text('\n'.join(lines)+'\n')
 b.close()

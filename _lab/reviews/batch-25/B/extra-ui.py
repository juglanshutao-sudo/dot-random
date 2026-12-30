import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,random,sys
B=Path(__file__).resolve().parent;R=Path(__file__).resolve().parents[4]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for id in map(int,sys.argv[1:]):
  p=next(R.glob(f'p{id}-*'));lines=[]
  for w in [1440,320]:
   q=b.new_page(offline=True,viewport={'width':w,'height':844},accept_downloads=True);err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
   def fill(k,v):q.locator('#'+k).fill(str(v))
   def click(k):q.locator('#'+k).click()
   def t(k):return q.locator('#'+k).inner_text()
   if id==398:
    a=''.join(chr(0x400+i) for i in range(1000));fill('text',a);fill('q',a[-500:]);click('run')
    assert '不同非空子串 500500' in t('result') and '查询 存在' in t('result')
   elif id==399:
    fill('n',32);fill('data','\n'.join(f'{i},{i+1},-1000000' for i in range(31)));fill('s',0);fill('t',31);click('run')
    assert '无负环' in t('result') and '-31000000' in t('dist')
   elif id==400:
    x=10**30-1;a=','.join(map(str,[x,-x]*128));fill('data',a);fill('l',8);click('forward');assert str(-2*x) in q.locator('#coeff').input_value();click('inverse');assert q.locator('#data').input_value()==a
   elif id==395:
    fill('seed',4294967295);fill('n',256);q.locator('#profile').select_option('nested');click('run');assert 'CBOR回环精确' in t('status')
    with q.expect_download() as d:click('download')
    z=json.loads(d.value.path().read_text());assert len(z['data'])==256 and z['seed']==4294967295 and z['cborBytes']==len(z['bytes'])
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'),(id,w,q.evaluate('document.documentElement.scrollWidth'))
   assert not err and all(x.startswith(('file:','blob:','about:')) for x in req)
   print(id,w,'maximum input actual UI PASS',flush=True);lines.append(f'{id} {w} maximum input actual UI PASS');q.close()
  (B/f'P{id}-long.log').write_text('\n'.join(lines)+'\n')
 b.close()

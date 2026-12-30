from pathlib import Path
import hashlib,math,random,re,mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=70
dst=Path(__file__).parent;src=dst/'P243-v0.1.0-input.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='43852244483c814afa3881eab3e4c2c4daea706eb70fd36f4d7f263d414c1d4a'
def oracle(v):
 V,f,P,Q,C=map(lambda z:mp.mpf(str(z)),v);load=mp.conj((P+mp.j*Q)/V);cap=mp.j*(2*mp.pi*f)*(C*mp.mpf('1e-6'))*V;cur=load+cap;s0=V*mp.conj(load);s1=V*mp.conj(cur)
 return [V*mp.im(cap),mp.im(s1),mp.re(s1)/abs(s1)],[[mp.re(s0),mp.re(s1)],[mp.im(s0),mp.im(s1)],[abs(s0),abs(s1)],[mp.re(s0)/abs(s0),mp.re(s1)/abs(s1)],[abs(load),abs(cur)]],cur
def close(a,z,atol=1e-8):assert math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=atol),(a,z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(243);cases=[[100,50,300,400,60],[1,1,.01,0,0],[1000,1000,.01,0,1e6],[1000,1000,1e6,1e6,0],[100,50,300,400,0],[100,50,300,400,1000],[1,1,1e6,1e6,1e6]]+[[round(rng.uniform(1,1000),5),round(rng.uniform(1,1000),5),round(10**rng.uniform(-1.9,5.9),5),round(rng.uniform(0,1e6),4),round(rng.uniform(0,1e6),4)] for i in range(10)]
  for v in cases:
   for id,x in zip(['V','f','P','Q','C'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,r,I=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),s):close(a,z)
   for j,z in enumerate(r):
    for a,x in zip(p.locator('#result tr').nth(j).locator('td').all_inner_texts()[1:],z):close(a,x)
   d=p.locator('#detail').inner_text();m=re.search(r'= ([^ ]+) \+ j\(([^)]+)\) A',d);assert m,d
   close(m.group(1),mp.re(I));close(m.group(2),mp.im(I));assert ('容性' in p.locator('#status').inner_text())==(mp.im(I)>0)
   assert p.locator('#diagram text').evaluate_all('(a)=>a.every(e=>{let b=e.getBBox();return b.x>=-0.1&&b.x+b.width<=700.1})')
  p.locator('#reset').click();p.locator('#balance').click();assert '无功抵消' in p.locator('#status').inner_text();assert math.isclose(float(p.locator('#stats b').nth(1).inner_text()),0,abs_tol=1e-9)
  c=float(p.locator('#C').input_value());p.locator('#C').fill(str(c*(1+1e-10)));p.locator('#solve').click();assert '容性' in p.locator('#status').inner_text()
  p.locator('#C').fill(str(c*(1-1e-10)));p.locator('#solve').click();assert '感性' in p.locator('#status').inner_text()
  p.locator('#Q').fill('5');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('V',''),('f','0'),('P','0'),('Q','-1'),('C','1000001')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P243-{width}.png'),full_page=True);print(width,'PASS 17 independent complex power/current cases, near balance, long label bbox, stale, offline')
 b.close()

from pathlib import Path
from playwright.sync_api import sync_playwright
import random,os,math,re
rng=random.Random(492);cs=[[mode,rng.randint(180,420),rng.randint(0,24),rng.randint(0,1200)]for mode in ['none','mandatory','proximity']for i in range(20)]
cs += [[m,w,p,req]for m,w,p,req in [('none',420,24,1200),('mandatory',420,0,0),('mandatory',180,24,144),('proximity',180,0,333)]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  rs=q.evaluate("""async cs=>{let out=[];for(let [m,w,p,req] of cs){for(let [id,v]of Object.entries({mode:m,width:w,pad:p,requested:req}))document.getElementById(id).value=v;document.getElementById('width').dispatchEvent(new Event('input'));document.getElementById('go').click();await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));let el=document.getElementById('scroller'),x=el.getBoundingClientRect().x,l=el.scrollLeft;out.push({l,client:el.clientWidth,sw:el.scrollWidth,starts:[...el.querySelectorAll('.card')].map(v=>v.getBoundingClientRect().x-x+l),snap:getComputedStyle(el).scrollSnapType,table:[...document.querySelectorAll('#positions tr')].map(tr=>[...tr.children].map(td=>Number(td.innerText))),doc:document.documentElement.scrollWidth,reading:document.getElementById('reading').innerText})}return out}""",cs)
  for (m,W,pad,req),z in zip(cs,rs):
   assert z['sw']==6*128+5*16+24==872 and z['client']<=W and z['doc']<=width
   assert z['starts']==[12+i*144 for i in range(6)]
   maximum=z['sw']-z['client'];points=[max(0,min(maximum,x-pad))for x in z['starts']]
   assert all(row==[i+1,float(x),float(v),float(abs(v-z['l']))]for i,(x,v,row) in enumerate(zip(z['starts'],points,z['table'])))
   assert 0<=z['l']<=maximum
   if m=='none':assert z['snap']=='none' and abs(z['l']-min(req,maximum))<=1
   elif m=='mandatory':assert 'mandatory'in z['snap']and min(abs(z['l']-v)for v in points)<=1
   else:assert z['snap'] in ('inline','x','inline proximity','x proximity') # no invented proximity threshold
   assert f'{z["l"]:.1f} / {maximum:.1f}'in z['reading']
  print(width,'PASS 64 additional native actual scroll requests, direct measured card starts and clamp candidate table, mandatory snap membership and disabled exact clamp, mobile width adaptation')
  q.close()
 b.close()

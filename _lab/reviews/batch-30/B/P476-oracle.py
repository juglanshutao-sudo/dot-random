from playwright.sync_api import sync_playwright
from pathlib import Path
import random,os
rng=random.Random(476)
cs=[[rng.choice([False,True]),rng.choice([False,True]),rng.choice(['none','identity','move']),rng.choice(['none','identity','move']),rng.choice(['px','pct']),rng.randint(0,80),rng.randint(0,80)]for _ in range(100)]
cs += [[False,False,'none','none','pct',80,80],[False,False,'identity','none','pct',37,19],[False,False,'move','move','px',0,0],[True,False,'move','identity','pct',13,67]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  out=q.evaluate("""cases=>cases.map(a=>{['po','pi'].forEach((k,i)=>document.getElementById(k).checked=a[i]);['to','ti','unit','left','top'].forEach((k,i)=>document.getElementById(k).value=a[i+2]);document.getElementById('left').dispatchEvent(new Event('input'));let stage=document.getElementById('stage'),s=stage.getBoundingClientRect(),t=document.getElementById('target');let ancestry=[];for(let el=t.parentElement;el;el=el.parentElement){let c=getComputedStyle(el);ancestry.push([el.id,c.position,c.transform]);if(el===stage)break}return {nodes:['stage','outer','inner','target'].map(k=>{let v=document.getElementById(k),r=v.getBoundingClientRect();return [r.x-s.x,r.y-s.y,r.width,r.height]}),ancestry,cb:t.offsetParent.id,txt:document.getElementById('cbInfo').innerText,target:document.getElementById('targetInfo').innerText,doc:document.documentElement.scrollWidth}})""",cs)
  for (po,pi,to,ti,unit,left,top),z in zip(cs,out):
   cb='inner'if pi or ti!='none'else 'outer'if po or to!='none'else 'stage'
   # Static offsets from fixture styles: stage border+padding and 18px mark;
   # outer margin and border/padding and inner own margin. Translate ancestry adds offsets.
   ox,oy=47+(18 if to=='move'else 0),59+(12 if to=='move'else 0)
   ix,iy=ox+61+(18 if ti=='move'else 0),oy+69+(12 if ti=='move'else 0)
   E=[[0,0,540,340],[ox,oy,390,260],[ix,iy,240,150]]
   i=['stage','outer','inner'].index(cb);x,y,W,H=E[i];border=[3,4,5][i]
   tx=x+border+(left if unit=='px'else (W-2*border)*left/100)
   ty=y+border+(top if unit=='px'else (H-2*border)*top/100)
   E.append([tx,ty,32,24])
   for a,e in zip(z['nodes'],E):assert max(abs(x-y)for x,y in zip(a,e))<.04,(po,pi,to,ti,unit,left,top,a,e)
   computed=next(i for i,pos,tr in z['ancestry']if pos!='static'or tr!='none')
   assert computed==z['cb']==cb and z['txt']==f'理论最近包含块 {cb} · 浏览器 offsetParent {cb}'
   txt=z['target'];assert f'{z["nodes"][-1][0]:.2f}, {z["nodes"][-1][1]:.2f}'in txt
   assert z['doc']<=w
  print(w,'PASS 104 independent actual nested CSS states, full stage/outer/inner/ABS geometry from fixture offsets, transform ancestry, nearest computed containing block, px/percent and labels')
  q.close()
 b.close()

from pathlib import Path
import sys,runpy,random
ns=runpy.run_path(str(Path(__file__).with_name('kalah-oracle.py')));start,legal,sow=[ns[k] for k in ['start','legal','sow']]
def exercise(page,p):
 def trail(seed):
  r=random.Random(seed);b=start();t=0;end=False;steps=[]
  while not end:
   i=r.choice(legal(b,t));steps.append(i);b,t,end,_,_=sow(b,t,i)
  return steps
 seq=min((trail(s) for s in range(100)),key=len)
 b=start();t=0
 for i in seq:
  avail={int(x[1:]) for x in page.locator('.avail').evaluate_all('(xs)=>xs.map(x=>x.id)')};assert avail==set(legal(b,t))
  page.locator('#p'+str(i)).click();b,t,end,last,gain=sow(b,t,i)
  assert page.locator('.pit').evaluate_all('(xs)=>xs.sort((a,b)=>+a.id.slice(1)-+b.id.slice(1)).map(x=>+x.textContent)')==b
 assert end and (('胜' in page.locator('#status').inner_text()) or '平局' in page.locator('#status').inner_text())
 page.locator('#undo').click();assert page.locator('.avail').count()>0
 page.locator('#reset').click();assert page.locator('.avail').count()==6
 print(len(seq),'actual pit clicks, final stores',b[6],b[13])
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

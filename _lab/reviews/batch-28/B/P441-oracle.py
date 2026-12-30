from pathlib import Path
import os,random,re
from playwright.sync_api import sync_playwright
rng=random.Random(441);cases=[]
def clamp(value,lo,hi):return max(lo,min(hi,value))
R=['1/1','16/9','4/3','auto 1/1','auto 16/9','auto 4/3']
for i in range(80):
 # Explicit definite size axes ignore preferred ratio; min always wins over max.
 w,h=rng.randint(1,500),rng.randint(1,500);mw,xw,mh,xh=[rng.randint(0,500) for j in range(4)]
 cases.append(([str(w),str(h),rng.choice(R),str(mw),str(xw),str(mh),str(xh)],[[clamp(w,mw,xw),clamp(h,mh,xh)]]*2))
for i in range(75):
 n,d=rng.choice([(1,1),(4,3),(16,9)]);flag=rng.choice(['','auto ']);ratio=n/d
 w=rng.randint(1,500);maxh=rng.randint(0,500)
 # Width definite; auto height from chosen aspect, then direct max-height.
 cases.append(([str(w),'auto',flag+f'{n}/{d}','0','500','0',str(maxh)],[[w,min(w/ratio,maxh)],[w,min(w/(16/9 if flag else ratio),maxh)]]))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN',os.environ.get('CHROME_BIN','/usr/bin/chromium')),args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':844},offline=True)
  page.goto(Path('index.html').resolve().as_uri());page.locator('#out').wait_for(state='visible')
  res=page.evaluate("""rows=>rows.map(a=>{['width','height','ratio','minW','maxW','minH','maxH'].forEach((id,i)=>document.getElementById(id).value=a[i]);document.getElementById('width').dispatchEvent(new Event('input'));return ['box','img'].map((id,i)=>{let x=document.getElementById(id),r=x.getBoundingClientRect(),t=document.getElementById(['divResult','imgResult'][i]).innerText;return [r.width,r.height,t,document.documentElement.scrollWidth]})})""",[x[0] for x in cases])
  for (a,expected),z in zip(cases,res):
   for xr,v in zip(expected,z):
    assert abs(xr[0]-v[0])<.05 and abs(xr[1]-v[1])<.05,(a,xr,v)
    txt=re.match(r'([\d.]+) × ([\d.]+) px',v[2]);assert txt and abs(float(txt[1])-v[0])<.011 and abs(float(txt[2])-v[1])<.011
    assert v[3]<=width
  print(width,'PASS 155 independent CSS definite/auto ratio and opposing min/max clamp cases, actual DOM dimensions and text parity')
  page.close()
 b.close()

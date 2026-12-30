from playwright.sync_api import sync_playwright
from pathlib import Path
import math,random,os
rng=random.Random(474);cases=[[rng.randint(-180,180),rng.randint(1,5),rng.choice(['strokeWidth','userSpaceOnUse']),rng.choice(['auto','auto-start-reverse','0','90']),rng.randint(0,10),rng.randint(6,12)]for _ in range(56)]
cases += [[-180,1,'userSpaceOnUse','0',0,6],[180,5,'strokeWidth','auto-start-reverse',10,12],[0,5,'strokeWidth','auto',0,12],[90,3,'userSpaceOnUse','90',5,8]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  # Independently rasterize actual serialized scene and extract pure marker fill pixels.
  rs=q.evaluate("""async cs=>{let out=[];for(let a of cs){['angle','width','units','orient','ref','size'].forEach((k,i)=>document.getElementById(k).value=a[i]);document.getElementById('angle').dispatchEvent(new Event('input'));let svg=document.getElementById('scene'),line=document.getElementById('line');let im=new Image();im.src='data:image/svg+xml,'+encodeURIComponent(new XMLSerializer().serializeToString(svg));await im.decode();let c=document.createElement('canvas');c.width=480;c.height=360;let ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(im,0,0);let d=ctx.getImageData(0,0,480,360).data;let px=[[],[]];for(let i=0;i<d.length;i+=4){let a=d[i],b=d[i+1],c=d[i+2];let k=a===36&&b===120&&c===174?0:a===193&&b===67&&c===99?1:-1;if(k>=0)px[k].push([(i/4)%480+.5,Math.floor(i/4/480)+.5])}out.push([['x1','y1','x2','y2'].map(k=>Number(line.getAttribute(k))),px,document.documentElement.scrollWidth])}return out}""",cases)
  for a,(ends,px,doc) in zip(cases,rs):
   ang,sw,unit,o,ref,size=a;theta=math.radians(ang);dx=90*math.cos(theta);dy=90*math.sin(theta);anchors=[(240-dx,180-dy),(240+dx,180+dy)]
   assert math.dist(ends[:2],anchors[0])<1e-9 and math.dist(ends[2:],anchors[1])<1e-9
   sc=size/10*(sw if unit=='strokeWidth'else 1)
   for i,((x,y),pixels) in enumerate(zip(anchors,px)):
    t=math.radians(ang+(180 if i==0 and o=='auto-start-reverse' else 0) if o.startswith('auto') else int(o))
    cos,sin=math.cos(t),math.sin(t)
    assert len(pixels)>0,(a,i)
    # Invert observed pure fill pixel centers to local marker coordinates; each must
    # be within the actual triangular region up to antialiasing/tolerance.
    local=[((cos*(u-x)+sin*(v-y))/sc+ref,(-sin*(u-x)+cos*(v-y))/sc+5)for u,v in pixels]
    eps=1.2/sc
    assert all(-eps<=u<=10+eps and u/2-eps<=v<=10-u/2+eps for u,v in local),(a,i,local)
    V=[(x+(u-ref)*sc*cos-(v-5)*sc*sin,y+(u-ref)*sc*sin+(v-5)*sc*cos)for u,v in [(0,0),(10,5),(0,10)]]
    for k in range(2):
     assert abs(min(z[k]for z in pixels)-min(z[k]for z in V))<=3.5 and abs(max(z[k]for z in pixels)-max(z[k]for z in V))<=3.5,(a,i)
   assert doc<=w
  print(w,'PASS 60 independent randomized native marker raster cases with inverse transform pixel-center containment and actual triangle bounds')
  q.close()
 b.close()

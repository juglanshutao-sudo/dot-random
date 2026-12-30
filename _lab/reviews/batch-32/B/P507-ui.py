from native import pages,open_page,done
from PIL import Image
import io,math
def f(v,b,c,order,stage):
 def op(x,k):return x*b if k=='B'else 127.5+(x-127.5)*c
 def clip(x):return min(255,max(0,x))
 return math.floor(clip(op(clip(op(v,order[0]))if stage else op(v,order[0]),order[1]))+.5)
with pages() as br:
 for w in [1440,320]:
  p,e,r=open_page(br,w);count=both=0
  for b,c in [(100,100),(200,50),(50,150),(300,25),(0,300),(130,220),(270,80),(70,170)]:
   p.fill('#b',str(b));p.fill('#c',str(c));assert p.locator('.swatch').count()==48
   z=p.evaluate("""()=>{let box=document.querySelector('#samples').getBoundingClientRect();return [...document.querySelectorAll('.swatch')].map(x=>{let a=x.getBoundingClientRect();return {x:a.x-box.x+a.width/2,y:a.y-box.y+a.height/2,i:+x.dataset.i,m:x.dataset.mode,c:getComputedStyle(x).backgroundColor}})}""")
   im=Image.open(io.BytesIO(p.locator('#samples').screenshot())).convert('RGB')
   for q in z:
    rgb=tuple(map(int,__import__('re').findall(r'\d+',q['c'])));actual=im.getpixel((int(q['x']),int(q['y'])))
    if q['m']=='raw':assert actual==rgb;continue
    errs=[max(abs(x-f(y,b/100,c/100,q['m'],stage))for x,y in zip(actual,rgb))for stage in [True,False]]
    assert min(errs)<=2,(b,c,q,actual,errs)
    both+=max(errs)<=2;count+=1
  p.fill('#b','-1');assert p.locator('#out').is_hidden();p.click('#clip');assert p.locator('#out').is_visible()
  done(p,e,r,w,f'8 fresh native screenshots {count} filtered center pixels, independent sequential transfer and clipping union bound; {both} both hypotheses within 2')

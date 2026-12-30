from native import pages,open_page,done
import itertools
modes=['visiblePainted','painted','fill','stroke','bounding-box','all','none']
points=[(171,106),(133,83),(209,150),(230,112),(105,105),(226,160),(73,55)]
def target(mode,f,s,x,y):
 d=(x-170)**2+(y-105)**2;inside=d<=3600;ring=2704<=d<=4624;box=abs(x-170)<=60 and abs(y-105)<=60
 return {'painted':inside and f or ring and s,'visiblePainted':inside and f or ring and s,'fill':inside,'stroke':ring,'bounding-box':box,'all':inside or ring,'none':False}[mode]
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  cs=[[mode,f,s,x,y]for (mode,f,s),(x,y) in itertools.product(itertools.product(modes,[False,True],[False,True]),points)]
  out=p.evaluate("""cs=>cs.map(([m,f,s,x,y])=>{document.getElementById('mode').value=m;document.getElementById('fill').checked=f;document.getElementById('stroke').checked=s;document.getElementById('mode').dispatchEvent(new Event('input'));document.getElementById('x').value=x;document.getElementById('y').value=y;document.getElementById('probe').click();let sc=document.getElementById('scene'),p=new DOMPoint(x,y).matrixTransform(sc.getScreenCTM());return [document.elementFromPoint(p.x,p.y).id,document.getElementById('clickInfo').innerText]})""",cs)
  for (m,f,s,x,y),z in zip(cs,out):
   expected='target'if target(m,f,s,x,y)else 'background'
   assert z[0]==expected and f'target id {expected}'in z[1],((m,f,s,x,y),z,expected)
  for mode,f,s,x,y in [('fill',False,False,171,106),('stroke',False,False,105,105),('bounding-box',False,False,226,160),('none',True,True,171,106)]:
   p.select_option('#mode',mode);p.locator('#fill').set_checked(f);p.locator('#stroke').set_checked(s);p.locator('#scene').scroll_into_view_if_needed();point=p.evaluate('([x,y])=>{let t=new DOMPoint(x,y).matrixTransform(document.getElementById("scene").getScreenCTM());return[t.x,t.y]}',[x,y]);p.mouse.click(*point)
   assert '原生 click event'in p.locator('#clickInfo').inner_text() and ('target'if target(mode,f,s,x,y)else 'background')in p.locator('#clickInfo').inner_text()
  p.fill('#x','0');p.click('#probe');assert '探点x'in p.locator('#hit').inner_text()
  done(p,e,r,w,'196 fresh native point hits and four physical mouse-event cases, independent circle/ring/bbox inequalities and UI target parity')

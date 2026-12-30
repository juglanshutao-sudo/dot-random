import sys,json,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(sys.argv[1]).resolve()
def hilbert(k,d):
 x=y=0
 for i in range(k):
  m=1<<i;rx=(d>>1)&1;ry=(d^rx)&1
  if not ry:
   if rx:x,y=m-1-x,m-1-y
   x,y=y,x
  x+=m*rx;y+=m*ry;d>>=2
 return [x,y]
def checksvg(txt,k,c,mode,width):
 n=2**k;tree=ET.fromstring(txt);s='{http://www.w3.org/2000/svg}';gap=460/n;off=20+gap/2
 if c==1:
  item=tree.find(s+'circle');assert item is not None and [float(item.get(k)) for k in ['cx','cy','r']]==[off,off,width/2]
  return
 pts=[]
 for el in tree.findall(s+'polyline'):
  path=[tuple(map(float,xy.split(','))) for xy in el.get('points').split()]
  assert float(el.get('stroke-width'))==width
  if pts:assert path[0]==pts[-1];pts+=path[1:]
  else:pts+=path
 want=[tuple(off+gap*v for v in hilbert(k,d)) for d in range(c)]
 assert pts==want,(k,c,mode,len(pts),len(want))
js="const M=require('./core.js');console.log(JSON.stringify(Array.from({length:7},(_,i)=>{let k=i+1,N=4**k;return {k,p:M.curve(k),svg:[1,2,N/4,N/4+1,N].flatMap(c=>['mono','segments'].map(m=>[c,m,1.5,M.svg(k,c,m,1.5)]))}})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True))
for r in data:
 k=r['k'];n=2**k;want=[hilbert(k,d) for d in range(n*n)];assert r['p']==want
 assert len(set(map(tuple,want)))==n*n and all(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a,b in zip(want,want[1:]))
 for c,m,w,svg in r['svg']:checksvg(svg,k,c,m,w)
print('7 orders, 21844 points, bitwise d2xy oracle and adjacency; 70 SVG prefixes with exact coordinates, join, width')

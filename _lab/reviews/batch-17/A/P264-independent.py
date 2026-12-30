import sys,json,math,itertools,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(sys.argv[1]);ns='{http://www.w3.org/2000/svg}'
cases=[[n,k] for n in range(3,49) for k in range(1,(n+1)//2)]
def oracle(n,k):
 d=math.gcd(n,k);per=n//d;return dict(n=n,k=k,cycles=[[(r+j*k)%n for j in range(per)] for r in range(d)],edges=n,d=d,per=per,length=2*math.sin(math.pi*k/n))
def checksvg(s,n,k,steps,labels):
 r=oracle(n,k);tree=ET.fromstring(s);edges=[(a,c[(i+1)%len(c)]) for c in r['cycles'] for i,a in enumerate(c)][:steps];lines=tree.findall(ns+'line');assert len(lines)==steps
 def point(i,rad=180):theta=2*math.pi*i/n;return 250+rad*math.sin(theta),250-rad*math.cos(theta)
 for e,(a,b) in zip(lines,edges):
  want=point(a)+point(b);assert all(abs(float(e.get(key))-v)<1e-10 for key,v in zip(['x1','y1','x2','y2'],want))
 assert len(tree.findall(ns+'circle'))==n+1
 texts=tree.findall(ns+'text');assert len(texts)==(n if labels else 0)
 for i,t in enumerate(texts):
  x,y=point(i,209);assert t.text==str(i) and abs(float(t.get('x'))-x)<1e-10 and abs(float(t.get('y'))-y-3)<1e-10
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.construct(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (n,k),a in zip(cases,out):
 b=oracle(n,k);assert all(a[key]==b[key] for key in b if key!='length') and abs(a['length']-b['length'])<1e-15
pairs=[[n,k,s,l] for n,k in [[3,1],[5,2],[6,2],[48,1],[48,12],[48,23],[47,23]] for s in [0,1,n//2,n] for l in [False,True]]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.svg(...a))))"
for args,s in zip(pairs,json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(pairs)))):checksvg(s,*args)
print(len(cases),'all legal n/k orbit partitions; 56 SVG validation cases with exact coordinates, edges/labels')

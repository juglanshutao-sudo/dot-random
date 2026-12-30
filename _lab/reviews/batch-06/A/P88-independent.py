import sys,json,subprocess,random,bisect
from pathlib import Path
p=Path(sys.argv[1]);r=random.Random(541)
timelines=[]
for _ in range(250):
 d=[r.randint(50,2000) for _ in range(r.randint(1,12))]
 times=[r.randint(-100000,100000) for _ in range(20)]+[0,sum(d),-sum(d)]
 timelines.append([d,times])
js="const m=require(process.argv[1]);let cases=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify({strokes:Array.from({length:256},(_,i)=>Array.from({length:256},(_,j)=>m.stroke(i,j))),times:cases.map(([d,t])=>t.map(x=>m.frameAt(d.map(ms=>({ms})),x))),meta:cases.map(([d,t])=>m.metadata(d.map(ms=>({ms})))),samples:m.sample()}))"
data=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(timelines).encode()))
for a,row in enumerate(data['strokes']):
 for b,s in enumerate(row):
  assert s[0]==a and s[-1]==b and len(s)==len(set(s))
  x,y=a%16,a//16;u,v=b%16,b//16
  dx=u-x;dy=v-y;major=max(abs(dx),abs(dy));assert len(s)==major+1
  for j,q in enumerate(s):
   qx,qy=q%16,q//16;assert 0<=q<256
   if major:
    assert abs(qx-x-dx*j/major)<=.5000001 and abs(qy-y-dy*j/major)<=.5000001
   if j:assert max(abs(qx-s[j-1]%16),abs(qy-s[j-1]//16))==1
for (d,t),got,meta in zip(timelines,data['times'],data['meta']):
 c=[];total=0
 for z in d:total+=z;c.append(total)
 assert got==[bisect.bisect_right(c,x%total) for x in t]
 assert meta==dict(width=16*len(d),height=16,frames=[dict(x=i*16,y=0,w=16,h=16,durationMs=z) for i,z in enumerate(d)],totalMs=total)
assert len(data['samples'])==4 and all(len(f['pixels'])==256 and all(-1<=v<8 for v in f['pixels']) for f in data['samples'])
print('65536 all possible 16×16 strokes; endpoint, no holes/repeats and nearest major-axis rounding; 5750 independent timeline lookup cases, 250 metadata layouts')

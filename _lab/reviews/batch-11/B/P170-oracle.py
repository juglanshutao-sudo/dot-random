import random,json,subprocess,bisect
rng=random.Random(14)
cases=[];expected=[];bad=[]
for fps in [30,60]:
 for df in [False,True]:
  starts=[0];drops=fps//15 if df else 0
  for m in range(1440):starts.append(starts[-1]+60*fps-(drops if m%10 else 0))
  # Every minute boundary +- two frames plus random day-wide and day end.
  frames={0,starts[-1]-1}
  for x in starts[:-1]:
   for delta in [-2,-1,0,1,2]:
    if 0<=x+delta<starts[-1]:frames.add(x+delta)
  frames.update(rng.randrange(starts[-1])for _ in range(1000))
  for f in sorted(frames):
   m=bisect.bisect_right(starts,f)-1;off=f-starts[m]+(drops if m%10 else 0);sec,fr=divmod(off,fps);h,mi=divmod(m,60)
   tc=f'{h:02}:{mi:02}:{sec:02}'+(';'if df else ':')+f'{fr:02}'
   nominal=(m*60+sec)*fps+fr
   expected.append(dict(tc=tc,frame=f,seconds=f*1001/(fps*1000),skipped=nominal-f,dayFrames=starts[-1],nominalRate=fps,actualRate=fps*1000/1001))
   cases.append([f,fps,df,tc])
  if df:
   for m in range(60):
    if m%10:
     for j in range(drops):bad.append([f'00:{m:02}:00;{j:02}',fps,df])
bad.extend([['24:00:00;00',30,True],['00:00:00;30',30,True],['00:00:00:00',30,True],['00:00:00;00',30,False],['00:60:00;00',30,True]])
js="""const M=require('./model');let [d,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([d.map(([f,p,d,s])=>[M.encode(f,p,d),M.decode(s,p,d)]),b.map(x=>{try{M.decode(...x);return true}catch{return false}})]))"""
o,z=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bad]),text=True,check=True,capture_output=True).stdout)
for r,e in zip(o,expected):assert r==[e,e],(r,e)
assert z==[False]*len(bad)
print(len(cases),'frame/timecode roundtrips via independent cumulative minute enumeration, exact rates/skip/count; ',len(bad),'invalid skipped numbers and syntax')

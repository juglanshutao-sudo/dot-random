from pathlib import Path
import sys,json,math,subprocess
p=Path(sys.argv[1]).resolve()
def generate(seed,kind):
 s=seed
 def word():
  nonlocal s;s=(s*1664525+1013904223)%(2**32);return s
 def words(n):return sum(word()<<(32*i) for i in reversed(range(n)))
 if kind=='fib':
  a,b=1,1
  for j in range(30+seed%60):a,b=b,a+b
 elif kind=='power':a,b=2**(seed%120+20),3*2**(seed%80)
 elif kind=='extreme':a,b=2**(130+seed%30)-1,2
 elif kind=='zero':a,b=0,words(2)
 else:a,b=words(3),words(3)
 return list(map(str,(a,b)))
def euclid(a,b):
 out=[]
 while b:
  q,r=divmod(a,b);out.append(dict(op='mod',a=str(a),b=str(b),r=str(r)));a,b=b,r
 return dict(gcd=str(a),counts={'mod':len(out)},trace=out)
def stein(a,b):
 c={'shift':0,'subtract':0,'restore':0}
 if not a or not b:return c
 tz=lambda x:(x&-x).bit_length()-1
 k=min(tz(a),tz(b));c['shift']+=2*k;a>>=k;b>>=k
 k2=tz(a);a>>=k2;c['shift']+=k2
 while b:
  k2=tz(b);b>>=k2;c['shift']+=k2
  a,b=min(a,b),abs(a-b);c['subtract']+=1
 c['restore']=int(k>0);return c
def verify(x,y,e,s):
 a,b=abs(int(x)),abs(int(y));g=str(math.gcd(a,b));assert e==euclid(a,b) and e['gcd']==g==s['gcd'];assert stein(a,b)==s['counts'];prev=a,b,1;common=0
 for row in s['trace']:
  z=tuple(int(row[k]) for k in ['a','b','factor'])
  assert row['op'] in s['counts'] and min(z)>=0
  if row['op']=='subtract':
   a1,b1=sorted(prev[:2]);assert z==(a1,b1-a1,prev[2])
  if row['op']=='shift':
   assert (prev[0]%2==0 and z==(prev[0]//2,prev[1],prev[2])) or (prev[1]%2==0 and z[0]==prev[0] and z[1]==prev[1]//2 and z[2] in (prev[2],2*prev[2]))
  if row['op']=='restore':assert z==(prev[0]*prev[2],prev[1],prev[2])
  prev=z
 assert len(s['trace'])==sum(s['counts'].values())
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==120
for r in archive:
 assert generate(r['seed'],r['type'])==r['input'];verify(*r['input'],r['euclid'],r['stein'])
cases=[[str(a),str(b)] for a in [0,1,-1,2,17,2**700,10**255-1] for b in [0,1,-1,2,19,-2**700,10**255-1]]
js="const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>[m.euclid(...a),m.stein(...a)])))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (a,b),(e,s) in zip(cases,out):verify(a,b,e,s)
print('120 archived and',len(cases),'additional gcd pairs; native math.gcd, independent LCG/generation, Euclid/Stein counters and trace transitions exact')

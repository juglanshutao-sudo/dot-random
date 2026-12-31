import pathlib,sys,subprocess,json,math,random,itertools,collections
from common import freeze,browsers
from oracles54 import lis_brute,ap_brute,independent_k
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(5401+n);cases=[]
if n==861:
 for _ in range(120):
  a=set()
  for i in range(rng.randrange(4,129)):
   a.add(''.join(rng.choice(['a','b','c','猫','狗','😀','💡','\ufeff','é','ñ','𐀀','Ω'])for _ in range(rng.randrange(1,20))))
  cases.append([list(sorted(a)),rng.randrange(1,65)])
 cases += [[['猫','狗','🐱','🐶','é','ê','\ufeffx'],2],[['a'*254+'x','a'*254+'y'],2]]
 code='x=>{let z=m.encode(...x);return {...z,bytes:[...z.bytes],access:z.rows.map((_,i)=>m.access(z,i))}}'
elif n==862:
 for _ in range(180):cases.append([[rng.randrange(-5,8) for _ in range(rng.randrange(1,14))]])
 cases.append([[i for i in range(42)for _ in range(3)]])
 code='x=>m.solve(x[0])'
elif n==863:
 for _ in range(180):cases.append([[rng.randrange(-12,13) for _ in range(rng.randrange(1,14))]])
 cases += [[list(range(95,-1,-1))],[[7]*96]]
 code='x=>{let z=m.solve(x[0]);return {...z,dp:z.dp.map(m=>[...m])}}'
else:
 for _ in range(150):
  nn=rng.randrange(1,14);perm=[0]+rng.sample(range(1,nn),nn-1);p0=[None]*(nn-1)
  for i in range(1,nn):p0[perm[i]-1]=perm[rng.randrange(i)]
  cases.append([[rng.randrange(-20,21) for _ in range(nn)],p0,rng.randrange(nn+1)])
 code='x=>m.solve(...x)'
out=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code}),(k,v)=>typeof v==="bigint"?String(v):v))'],input=json.dumps(cases).encode()))
for inp,z in zip(cases,out):
 if n==861:
  words,k=inp;raw=sorted([s.encode('utf-8') for s in words]);blob=bytearray();offsets=[]
  for i,s in enumerate(raw):
   pre=0
   if i%k==0:offsets.append(len(blob))
   else:
    for x,y in zip(raw[i-1],s):
     if x!=y:break
     pre+=1
   blob.extend([pre,len(s)-pre]);blob.extend(s[pre:])
   assert z['rows'][i]==dict(word=s.decode(),p=pre,s=len(s)-pre,len=len(s))
  assert list(blob)==z['bytes'] and offsets==z['offsets']
  assert z['direct']==sum(5+len(s) for s in raw) and z['compressed']==len(blob)+4*len(offsets)
  for i,r in enumerate(z['access']):assert r==dict(word=raw[i].decode(),reads=i%k+1)
 elif n==862:
  a=inp[0]
  if len(a)<20:
   l,c,ws=lis_brute(a);assert (z['len'],int(z['count']))==(l,c) and tuple(z['seq']) in ws
   combos=[s for k in range(1,len(a)+1) for s in itertools.combinations(range(len(a)),k) if all(a[x]<a[y] for x,y in zip(s,s[1:]))]
   for i in range(len(a)):
    ends=[s for s in combos if s[-1]==i];b=max(map(len,ends));assert z['L'][i]==b and int(z['C'][i])==sum(len(s)==b for s in ends)
  else:assert z['len']==42 and int(z['count'])==3**42
 elif n==863:
  a=inp[0];q=z['seq'];assert len(q)==z['len'] and all(i<j for i,j in zip(q,q[1:]))
  assert all(a[j]-a[i]==z['d'] for i,j in zip(q,q[1:]))
  if len(a)<20:
   assert z['len']==ap_brute(a)
   allc=[s for k in range(2,len(a)+1) for s in itertools.combinations(range(len(a)),k) if len({a[j]-a[i] for i,j in zip(s,s[1:])})==1]
   for i,dp in enumerate(z['dp']):
    oracle={}
    for s in allc:
     if s[-1]==i:
      d=a[s[-1]]-a[s[-2]];oracle[d]=max(oracle.get(d,0),len(s))
    assert {d:t['len'] for d,t in dp}==oracle
  else:assert z['len']==96
 else:
  w,pa,k=inp;nn=len(w);edges=[(a,i+1) for i,a in enumerate(pa)];expected=independent_k(nn,edges,w,k)
  if expected is None:assert z['best'] is None
  else:
   q=z['best']['seq'];assert z['best']['sum']==expected and len(set(q))==len(q)==k and sum(w[i] for i in q)==expected and all(not(a in q and b in q) for a,b in edges)
  # all subtree states independently enumerate descendants with root fixed inclusion
  def desc(i):return [i]+sum([desc(j+1) for j,a in enumerate(pa) if a==i],[])
  for i,states in enumerate(z['states']):
   subtree=desc(i);eb=[(a,b) for a,b in edges if a in subtree and b in subtree]
   for s,d in enumerate(states):
    for k0,got in enumerate(d):
     sums=[sum(w[x] for x in q) for q in itertools.combinations(subtree,k0) if ((i in q)==bool(s)) and all(not(a in q and b in q)for a,b in eb)]
     assert (got['sum'] if got else None)==(max(sums) if sums else None)

if n==861:
 def base36(x):
  s=''
  while x:x,r=divmod(x,36);s='0123456789abcdefghijklmnopqrstuvwxyz'[r]+s
  return s or '0'
 state=90217
 log=[]
 for kind in ['shared','random','short']:
  words=[]
  for i in range(100 if kind=='short' else 128):
   if kind=='short':words.append(chr(33+i));continue
   state=(state*1664525+1013904223)%2**32
   words.append(('工厂/prod/department/controller/' if kind=='shared' else '')+base36(state)+'-'+base36(i))
  a=sorted(x.encode() for x in words)
  for k in [1,4,16,64]:
   size=0;direct=sum(5+len(t) for t in a)
   for i,t in enumerate(a):
    prefix=0
    if i%k:
     for x,y in zip(a[i-1],t):
      if x!=y:break
      prefix+=1
    size+=2+len(t)-prefix+(4 if i%k==0 else 0)
   costs=[i%k+1 for i in range(len(a))]
   log.append(f'{kind} {k} {direct} {size} {sum(costs)/len(costs):.3f} {max(costs)}')
 assert log==(p/'evidence/experiment.log').read_text().splitlines()
 print('all 12 archived compression/access rows independently reproduced',flush=True)
print(n,len(cases),'independent fresh oracle PASS',flush=True)
def exercise(page,w):
 if n==861:
  q={'words':'猫\n狗\n🐱\n🐶\né\nê','k':'3','i':'4'};bad={'i':'999'}
 elif n==862:q={'a':'1 3 2 4 4'};bad={'a':'x'}
 elif n==863:q={'a':'6 10 4 2 0 -2'};bad={'a':'y'}
 else:q={'w':'-4 5 -9 7 2','p':'0 0 1 1','k':'2'};bad={'p':'0 2 1 1'}
 for k,v in q.items():page.fill('#'+k,v)
 page.click('#go');a=page.locator('#result').inner_text()
 if n==861:
  assert '字节' in a and '读到' in page.locator('#visual').inner_text() and '解码 2 条' in page.locator('#visual').inner_text()
  s=sorted(q['words'].splitlines(),key=lambda t:t.encode());assert s[4] in page.locator('#visual').inner_text()
 elif n==862:assert a=='最长 3；方案 4',a
 elif n==863:assert a=='最长 5；公差 -2',a
 else:assert a=='最大权 9；恰选 2',a
 assert page.locator('#table tbody tr').count()>0
 for k,v in bad.items():page.fill('#'+k,v)
 page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
 return a
if '--oracle-only' not in sys.argv:browsers(p,exercise)

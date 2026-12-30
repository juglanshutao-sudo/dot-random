import random,json,subprocess
rng=random.Random(87)
cases=[]
for i in range(65):
 b=list('ABCDEFGH');rng.shuffle(b);b=b[:1+rng.randrange(7)]
 a=b.copy()
 if len(a)==1 or rng.choice([True,False]):a.append(next(c for c in 'ABCDEFGH'if c not in a))
 else:a.remove(rng.choice(a))
 rng.shuffle(a);cases.append([b,a,1+rng.randrange(32),rng.randrange(2**32),1+rng.randrange(500)])
mask=2**32-1
def hash32(s):
 h=2166136261
 for b in s.encode('ascii'):h=((h^b)*16777619)&mask
 h=((h^(h>>16))*0x85ebca6b)&mask
 h=((h^(h>>13))*0xc2b2ae35)&mask
 return (h^(h>>16))&mask
def ring(n,v):return sorted([dict(node=k,i=i,h=hash32(f'node:{k}:{i}'))for k in n for i in range(v)],key=lambda x:(x['h'],x['node'],x['i']))
def own(r,h):return min(r,key=lambda z:((z['h']-h)%2**32,z['node'],z['i']))['node']
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>M.compare(...x))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
total=0
for (b,a,v,s,n),x in zip(cases,o):
 br,ar=ring(b,v),ring(a,v);assert x['beforeRing']==br and x['afterRing']==ar
 B=dict.fromkeys(b,0);A=dict.fromkeys(a,0);m=mt=0
 for i,r in enumerate(x['rows']):
  h=hash32(f'key:{s}:{i}');bb,aa=own(br,h),own(ar,h);mb,ma=sorted(b)[h%len(b)],sorted(a)[h%len(a)]
  assert r==dict(i=i,h=h,before=bb,after=aa,modBefore=mb,modAfter=ma)
  B[bb]+=1;A[aa]+=1;m+=bb!=aa;mt+=mb!=ma
  if bb!=aa:assert (aa in set(a)-set(b)) if len(a)>len(b) else (bb in set(b)-set(a))
 assert x['bc']==B and x['ac']==A and x['moved']==m and x['modMoved']==mt
 total+=n
print(len(cases),'arbitrary add/remove scenarios,',total,'key hashes, ring successor by circular distance, mod comparison and migration properties')

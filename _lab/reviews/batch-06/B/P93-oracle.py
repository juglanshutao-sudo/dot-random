import json,random,subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==144
def oracle(t,p):
 # positions via direct substring slicing; longest border by explicit substrings.
 pos=[i for i in range(len(t)-len(p)+1)if t[i:i+len(p)]==p]
 counts=sum(next((j+1 for j,(x,y) in enumerate(zip(t[i:],p))if x!=y),len(p))for i in range(len(t)-len(p)+1))
 prefix=[max(j for j in range(i+1)if p[:j]==p[i+1-j:i+1])for i in range(len(p))]
 # count comparisons by tracking states using precomputed explicit prefix borders.
 def step(s,ch):
  tests=0
  while True:
   tests+=1
   if ch==p[s]:return s+1,tests
   if s==0:return 0,tests
   s=prefix[s-1]
 q=0;build=0
 for i,ch in enumerate(p[1:],1):
  q,c=step(q,ch);build+=c;assert q==prefix[i]
 q=0;scan=0;hits=[]
 for i,ch in enumerate(t):
  q,c=step(q,ch);scan+=c
  if q==len(p):hits.append(i-len(p)+1);q=prefix[-1]
 assert hits==pos
 return dict(positions=pos,search=counts,pre=0),dict(positions=pos,search=scan,pre=build,prefix=prefix)
for r in rows:
 a,b=oracle(r['text'],r['pattern']);assert a==r['naive'] and b==r['kmp'],r
rng=random.Random(71);cases=[['','a'],['aaaaa','aaa'],['🐈🐈🏁🐈','🐈'],['a','abc'],['abc','d']]
for i in range(200):
 cases.append([''.join(rng.choices('abc猫🐈',k=rng.randrange(40))),''.join(rng.choices('abc猫🐈',k=1+rng.randrange(15)))])
js="""const M=require('./model');let p=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(p.map(([t,p])=>[M.naive(t,p),M.kmp(t,p)])))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
for (t,p),ab in zip(cases,out):assert list(oracle(t,p))==ab,(t,p,ab)
print(len(rows),'raw experiments and',len(cases),'unicode/random edge cases matched independent brute substring/prefix borders and comparison counts')

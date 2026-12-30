from pathlib import Path
import json,gzip,hashlib,subprocess,random,collections
P=Path('evidence/experiment.json')
data=json.loads(P.read_text() if P.exists() else gzip.decompress(Path(str(P)+'.gz').read_bytes()))
assert len(data)==216
def verify(s,p,q,r):
 n,m=len(s),len(p);assert [r[k] for k in ('n','m','q')]==[n,m,q]
 weights=[pow(257,m-i-1,q) for i in range(m)]
 def hash_word(w):return sum((ord(c)+1)*g for c,g in zip(w,weights))%q
 ph=hash_word(p);assert r['patternHash']==ph
 pos=[i for i in range(n-m+1) if s[i:i+m]==p]
 assert r['positions']==r['kmpPositions']==pos
 cand=[i for i in range(n-m+1) if hash_word(s[i:i+m])==ph]
 verify_checks=lambda i:next((j+1 for j in range(m) if s[i+j]!=p[j]),m)
 assert r['hashChecks']==max(0,n-m+1) and r['rolls']==max(0,n-m)
 assert r['candidates']==len(cand) and r['collisions']==len(cand)-len(pos) and r['verifications']==sum(verify_checks(i) for i in cand)
 # longest proper prefix that is also suffix, direct string comparison
 pi=[max(j for j in range(i+1) if p[:j]==p[i+1-j:i+1]) for i in range(m)]
 assert r['pi']==pi
 def fallback(j,c):
  count=1
  while p[j]!=c and j:
   j=pi[j-1];count+=1
  return (j+1 if p[j]==c else 0),count
 pc=0
 for i in range(1,m):
  v,k=fallback(pi[i-1],p[i]);assert v==pi[i];pc+=k
 sc=0;j=0
 for c in s:
  j,k=fallback(j,c);sc+=k
  if j==m:j=pi[m-1]
 assert pc==r['prefixComparisons'] and sc==r['searchComparisons']
 if 'rows' in r:
  assert len(r['rows'])==max(0,n-m+1)
  for i,z in enumerate(r['rows']):
   h=hash_word(s[i:i+m]);state='match' if i in pos else ('collision' if i in cand else 'miss')
   assert z=={'i':i,'hash':h,'state':state,'checks':verify_checks(i) if i in cand else 0}
tot=collections.defaultdict(collections.Counter)
for r in data:
 n,m,seed,mode,q=(r[k] for k in ('n','m','seed','mode','q'));x=seed
 def rnd(k):
  global x
  x=(1664525*x+1013904223)%2**32
  return x*k//2**32
 chars='abcde'
 if mode=='uniform':s=''.join(chars[rnd(5)] for _ in range(n));p=''.join(chars[rnd(5)] for _ in range(m))
 elif mode=='periodic':
  k=rnd(5);s=''.join(chars[(i+k)%3] for i in range(n));p=''.join(chars[(i+k+1)%3] for i in range(m))
 else:
  s='a'*n;p='a'*(m-1)+'d'
  if n>=m and seed%2==0:
   i=rnd(n-m+1);s=s[:i]+p+s[i+m:]
 assert s==r['s'] and p==r['p'];verify(s,p,q,r)
 tot[q].update({k:r[k]for k in ('hashChecks','candidates','collisions','verifications','prefixComparisons','searchComparisons')})
rng=random.Random(461);alphabet=list('abc汉😀é🌿')
cs=[(''.join(rng.choices(alphabet,k=rng.randrange(0,60))),''.join(rng.choices(alphabet,k=rng.randrange(1,9))),rng.choice([3,5,17,101,1000003])) for _ in range(90)]
cs += [('a'*2048,'a'*128,3),('😀'*2048,'😀'*128,1000003),('abababababa','ababa',3),('','😀',101)]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.run(...a))));"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for (s,p,q),r in zip(cs,out):verify(s,p,q,r)
print('PASS 216 regenerated exact datasets and 94 new Unicode/bounds cases; direct polynomial hash for every window, brute substring, candidate/collision/check count and prefix-border KMP comparison counts')
print(dict(tot))

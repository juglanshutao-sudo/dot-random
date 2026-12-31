from common import *
import itertools
coords=[(i%4,i//4) for i in range(16)]
triples=[]
for a,b,c in itertools.combinations(range(16),3):
 p,q,r=coords[a],coords[b],coords[c]
 if p[0]+r[0]==2*q[0] and p[1]+r[1]==2*q[1] and max(abs(p[0]-q[0]),abs(p[1]-q[1]))==1:triples.append({a,b,c})
def data(l):
 C=set(l['c']);reg=[{i for i in C if l['g'][i]==r} for r in sorted(set(l['g']))];ts=[t for t in triples if t<=C];return C,reg,ts
def valid(l,a):
 C,reg,ts=data(l);B=set(a)
 return len(B)==len(a) and B<=C and all(len(B&s)==1 for s in reg) and all(len(B&t) in (1,2) for t in ts)
def solve(l):
 C,reg,ts=data(l);return [sorted(q) for q in itertools.product(*map(sorted,reg)) if valid(l,list(q))],math.prod(map(len,reg))
import math
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='371e95502cff8017983136215fd83a3e332911bb6b9eaf6d84828627bceb1bb0';levs=json.loads((p/'levels.json').read_text());assert len(levs)==4
 count=0;cases=[];rng=random.Random(645)
 for l in levs:
  s,n=solve(l);assert s==[l['black']];count+=n
  for i in range(16):cases.append([l,sorted(set(l['black'])^{i})])
  for _ in range(400):cases.append([l,[i for i in range(16) if rng.randrange(2)]])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,a])=>M.valid(l,a))))');assert got==[valid(l,a) for l,a in cases]
 print('PASS four unique region Cartesian choices',count,'complete candidates and',len(cases),'mutations; global 3 consecutive actual circles')

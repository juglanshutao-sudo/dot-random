import random,itertools,json
rng=random.Random(437); n=4; N=n*n
adj=[[j for j in range(N) if abs(i//n-j//n)+abs(i%n-j%n)==1] for i in range(N)]
def signature(circ,black):
 # independent union via repeated component merges
 groups=[{i} for i in black]
 while True:
  pair=next(((a,b) for a,b in itertools.combinations(range(len(groups)),2) if any(j in adj[i] for i in groups[a] for j in groups[b])),None)
  if pair is None:break
  a,b=pair;groups[a]|=groups[b];groups.pop(b)
 return tuple(sum(len(g) for g in groups if any(j in g for j in adj[i])) for i in circ)
out=[]; used=set()
for attempt in range(100):
 c=tuple(sorted(rng.sample(range(N),7)))
 if c in used:continue
 used.add(c);free=[i for i in range(N) if i not in c];buckets={}
 for mask in range(1<<len(free)):
  b={k for i,k in enumerate(free) if mask>>i&1}
  sig=signature(c,b);buckets.setdefault(sig,[]).append(b)
 candidates=[(sig,v[0]) for sig,v in buckets.items() if len(v)==1 and 4<=len(v[0])<=7 and len(set(sig))>=3 and max(sig)>=3]
 if candidates:
  sig,b=rng.choice(candidates)
  out.append(dict(n=n,clues=dict(zip(c,sig)),solution=[int(i in b) for i in range(N)]))
  print('circle positions',c,'unique among',2**len(free),'assignments',sig)
 if len(out)==4:break
assert len(out)==4
open('puzzles.json','w').write(json.dumps(out,indent=2)+'\n')

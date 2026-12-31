import pathlib,sys,json,collections,string
p=pathlib.Path(sys.argv[1]);data=[json.loads(l) for l in (p/'evidence/experiment.log').read_text().splitlines() if l.startswith('{')]
assert len(data)==9
def synth(seed,n,shared):
 def rng():
  nonlocal seed
  seed=(seed*1664525+1013904223)%2**32;return seed>>8
 def word(k):return ''.join(chr(97+rng()%26) for i in range(k))
 prefix=word(shared);digits=string.digits+string.ascii_lowercase
 return [prefix+word(5)+digits[i//36]+digits[i%36] for i in range(n)]
def graphs(keys):
 children=collections.defaultdict(list);terms=set(keys);prefixes={''}
 for k in keys:
  for i in range(1,len(k)+1):
   q=k[:i];par=q[:-1]
   if q not in prefixes:prefixes.add(q);children[par].append(q)
 retained={q for q in prefixes if q=='' or q in terms or len(children[q])!=1}
 def graph(collapsed):
  nodes=retained if collapsed else prefixes;g={}
  for u in nodes:
   row=[]
   for v in children[u]:
    while v not in nodes:v=children[v][0]
    row.append((v[len(u):],v))
   g[u]=row
  return g
 return prefixes,graph(False),graph(True)
def lookup(g,q,terms):
 u='';i=0;cmp=0;vis=1
 while i<len(q):
  match=None
  for lab,v in g[u]:
   cmp+=1
   if lab[0]==q[i]:match=(lab,v);break
  if match is None:return cmp,vis,False
  lab,v=match
  for j in range(1,len(lab)):
   if i+j>=len(q):return cmp,vis,False
   cmp+=1
   if q[i+j]!=lab[j]:return cmp,vis,False
  i+=len(lab);u=v;vis+=1
 return cmp,vis,u in terms
for row in data:
 totals=[collections.Counter(),collections.Counter()]
 for t in range(1,41):
  keys=synth(t*2654435761%2**32,row['n'],row['shared']);prefixes,g1,g2=graphs(keys);terms=set(keys);qs=keys+[k[:-1]+'_' for k in keys]
  for i,g in enumerate([g1,g2]):
   totals[i]['nodes']+=len(g);totals[i]['edges']+=sum(len(x) for x in g.values());totals[i]['symbols']+=sum(len(l) for row0 in g.values() for l,v in row0)
   for q in qs:
    cmp,vis,ok=lookup(g,q,terms);assert ok==(q in terms);totals[i]['cmp']+=cmp;totals[i]['visits']+=vis
 assert dict(totals[0])==row['characterTrie'] and dict(totals[1])==row['radixTrie'],(row,totals)
print('9 archived matrices ×40 seeds, prefix graph independent compression/lookup statistics reproduced')

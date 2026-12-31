from common import *
import itertools
adj={i:{j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in range(16)}
def ray(i,d):
 x,y=i%4,i//4;dx,dy=[(0,-1),(1,0),(0,1),(-1,0)][d]
 return {j for j in range(16) if (j%4-x)*dy==(j//4-y)*dx and (j%4-x)*dx+(j//4-y)*dy>0}
def valid(l,b,e):
 clues={i for i,d,n in l['clues']};B=set(b)
 if len(B)!=len(b) or not B<=set(range(16))-clues or any(adj[i]&B for i in B):return False
 if any(len(ray(i,d)&B)!=n for i,d,n in l['clues']):return False
 w=set(range(16))-clues-B
 if len(w)<4:return False
 es={tuple(sorted(q)) for q in e}
 if len(es)!=len(e) or len(es)!=len(w) or any(i not in w or j not in w or j not in adj[i] for i,j in es):return False
 if any(sum(i in q for q in es)!=2 for i in w):return False
 seen={min(w)}
 while True:
  new=seen|{j for i,j in es if i in seen}|{i for i,j in es if j in seen}
  if new==seen:return new==w
  seen=new
def loopsets(W):
 # Enumerate degree-2 edge assignments by most constrained unfinished vertex, not Hamilton paths.
 avail={tuple(sorted((i,j))) for i in W for j in adj[i]&W}
 out=[]
 def dfs(remaining,selected,deg):
  if any(deg[i]>2 for i in W):return
  choices={i:[e for e in remaining if i in e] for i in W}
  if any(len(choices[i])+deg[i]<2 for i in W):return
  if all(deg[i]==2 for i in W):
   if len(selected)==len(W):out.append(sorted(selected))
   return
  i=min((i for i in W if deg[i]<2),key=lambda i:len(choices[i])-2+deg[i]);cand=choices[i];new=remaining-set(cand)
  for chosen in itertools.combinations(cand,2-deg[i]):
   d=deg.copy()
   for a,b in chosen:d[a]+=1;d[b]+=1
   dfs(new,selected|set(chosen),d)
 dfs(avail,set(),{i:0 for i in W});return out
def solve(l):
 C={i for i,d,n in l['clues']};open=sorted(set(range(16))-C);sol=[];n=0
 for m in range(1<<len(open)):
  B={i for j,i in enumerate(open) if m>>j&1}
  if any(adj[i]&B for i in B) or any(len(ray(i,d)&B)!=n for i,d,n in l['clues']):continue
  W=set(open)-B
  if len(W)<4 or len(W)%2 or any(len(adj[i]&W)<2 for i in W):continue
  for e in loopsets(W):
   n+=1;b=sorted(B);e=[list(q) for q in e]
   if valid(l,b,e):sol.append(dict(black=b,edges=e))
 return sol,n
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='a4582c4c43f4331196059c58b98f3c24d64b61aa2b666cb3ba4e30f31f7182c5';levs=json.loads((p/'levels.json').read_text());assert len(levs)==4
 checks=0;cases=[];rng=random.Random(613)
 for l in levs:
  s,n=solve(l);assert s==[dict(black=l['black'],edges=l['edges'])];checks+=n
  assert candidate(p,'console.log(JSON.stringify(require("./core").solve('+json.dumps(l)+')))')==s
  for k in range(350):
   b=l['black'].copy();e=[q.copy() for q in l['edges']]
   if rng.randrange(2):b.append(rng.randrange(16))
   if rng.randrange(2) and e:e.pop(rng.randrange(len(e)))
   if rng.randrange(2):e.append(rng.sample(range(16),2))
   cases.append([l,b,e])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,b,e])=>M.valid(l,b,e))))');assert got==[valid(l,b,e) for l,b,e in cases]
 print('PASS four unique solutions by independent degree-assignment loops,',checks,'2-regular candidate graphs,',len(cases),'black/edge mutation checks')

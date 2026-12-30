import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.patterns.map((r,i)=>{let p=m.generate(r,m.seeds[i]);return {p,s:m.solve(p)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in rows:
 l=row['p'];w,h=l['w'],l['h'];ids=set(l['ids'])
 # Segment lighting characterization: each row/column contiguous run max one bulb.
 def groups(transpose=False):
  out=[]
  for a in range(w if transpose else h):
   run=[]
   for b in range(h if transpose else w):
    i=b*w+a if transpose else a*w+b
    if i in ids:run.append(i)
    elif run:out.append(set(run));run=[]
   if run:out.append(set(run))
  return out
 hr,vr=groups(),groups(True);rays={i:next(g for g in hr if i in g)|next(g for g in vr if i in g) for i in ids}
 assert all(set(l['ray'][str(i)])==rays[i] for i in ids)
 walls=[]
 for a in l['walls']:
  i=a['i'];n={j for j in ids if abs(i%w-j%w)+abs(i//w-j//w)==1};assert n==set(a['cells']);walls.append((n,a['target']))
 # Every solution chooses no or exactly one bulb per horizontal segment.
 options=[[None,*g] for g in hr];sol=[];tested=0
 for q in itertools.product(*options):
  tested+=1;b=set(q)-{None}
  if any(len(g&b)>1 for g in vr):continue
  if any(len(g&b)!=t for g,t in walls):continue
  if set().union(*(rays[i] for i in b))==ids:sol.append(sorted(b))
 assert len(sol)==1 and sol==row['s']
 print(w,h,'white',len(ids),'horizontal assignments',tested,'unique lights',len(sol[0]))

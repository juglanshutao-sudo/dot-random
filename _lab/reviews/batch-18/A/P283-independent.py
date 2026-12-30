import sys,json,subprocess,math,itertools
from pathlib import Path
p=Path(sys.argv[1])
def generate(seed,width,family,n):
 def r():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed
 out=[]
 for i in range(n):
  if family=='short':k=1+r()%min(width,5)
  elif family=='varied':k=1+r()%width
  elif i%3==0:k=math.ceil(width*.6)+r()%max(1,math.floor(width*.3))
  else:k=1+r()%max(1,math.floor(width*.2))
  out.append(chr(97+i%26)*k)
 return out
def reference(words,width,last):
 n=len(words);edges=[[] for _ in range(n)];checks=0
 for i in range(n):
  for j in range(i+1,n+1):
   checks+=1;length=len(' '.join(words[i:j]))
   if length>width:break
   cost=0 if j==n and not last else (width-length)**2
   edges[i].append(dict(i=i,j=j,length=length,cost=cost,words=words[i:j]))
 # forward DAG shortest paths, tie lexicographic sequence of breaks.
 best=[None]*(n+1);best[0]=(0,(),[])
 for i in range(n):
  if best[i] is None:continue
  cost,seq,lines=best[i]
  for e in edges[i]:
   j=e['j'];candidate=(cost+e['cost'],seq+(j,),lines+[e])
   if best[j] is None or candidate[:2]<best[j][:2]:best[j]=candidate
 gc=0;gchecks=0;i=0;greedy=[]
 while i<n:
  j=edges[i][-1];gchecks+=len(edges[i])+int(j['j']<n);gc+=j['cost'];greedy.append(j);i=j['j']
 return dict(greedy=dict(lines=greedy,cost=gc,checks=gchecks),optimal=dict(lines=best[-1][2],cost=best[-1][0],checks=checks))
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==432
for r in archive:
 words=generate(r['seed'],r['width'],r['family'],r['n']);assert words==r['words'];assert reference(words,r['width'],r['lastCost'])=={k:r[k] for k in ['greedy','optimal']}
cases=[[['x'*n]*count,w,last] for w in [5,80] for n in [1,w] for count in [1,200] for last in [False,True]]+[[['x'*v for v in seq],5,last] for seq in itertools.product(range(1,6),repeat=4) for last in [False,True]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.solve(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for args,r in zip(cases,out):assert reference(*args)==r
print('432 archived +',len(cases),'boundaries incl width5/80, 200 words, tied breaks; independent forward DAG, greedy max-prefix & all costs/checks exact')

import json,random,subprocess,heapq
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==180
def oracle(x,k):
 return [dict(v=v,id=i)for i,v in sorted(enumerate(x),key=lambda t:(-t[1],t[0]))[:k]]
def counted_sort(a):
 if len(a)<2:return a,0
 m=len(a)//2;L,l=counted_sort(a[:m]);R,r=counted_sort(a[m:]);i=j=0;out=[]
 while i<len(L)and j<len(R):
  l+=1
  if L[i]>=R[j]:out.append(L[i]);i+=1
  else:out.append(R[j]);j+=1
 return out+L[i:]+R[j:],l+r
def counts(x,k):
 h=[];n=0;repl=0
 for i,v in enumerate(x):
  a=(v,-i)
  if k==0:continue
  if len(h)<k:
   h.append(a);j=len(h)-1
   while j:
    p=(j-1)//2;n+=1
    if h[j]>=h[p]:break
    h[j],h[p]=h[p],h[j];j=p
  else:
   n+=1
   if a>h[0]:
    h[0]=a;repl+=1;j=0
    while j*2+1<len(h):
     q=j*2+1
     if q+1<len(h):
      n+=1
      if h[q+1]<h[q]:q+=1
     n+=1
     if h[q]>=h[j]:break
     h[q],h[j]=h[j],h[q];j=q
 res,c=counted_sort(h);full,f=counted_sort([(v,-i)for i,v in enumerate(x)])
 return [dict(result=[dict(v=v,id=-i)for v,i in res],compares=n+c,scanCompares=n,finalCompares=c,replaced=repl,retained=len(h)),dict(result=[dict(v=v,id=-i)for v,i in full[:k]],compares=f,retained=len(x))]
for r in rows:
 a,b=counts(r['input'],r['k']);assert r['heap']==a and r['sort']==b and a['result']==oracle(r['input'],r['k'])
rng=random.Random(42);cases=[[[],0],[[],5],[[1,1,1],2],[[1,1,1],10],[[-3,1,0],0]]
for i in range(100):x=[rng.randrange(-10,11)for j in range(rng.randrange(100))];cases.append([x,rng.randrange(120)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([x,k])=>[M.top(x,k),M.full(x,k)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (x,k),r in zip(cases,o):assert r==counts(x,k)and r[0]['result']==oracle(x,k)
print(len(rows),'raw top-k workloads full independent sorted answer, retained/replaced, scan and final merge comparison counts',len(cases),'edge/random arrays')

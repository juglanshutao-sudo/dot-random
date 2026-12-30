import sys,json,subprocess,random,heapq,itertools
from pathlib import Path
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==180
def generate(seed,n,k):
 a=[]
 for i in range(n):
  seed=(1664525*seed+1013904223)%2**32
  a.append(i+seed*3//2**32 if k=='ascending' else seed*(5 if k=='ties' else 100000)//2**32)
 return a
def result(x,k):
 return [dict(v=v,id=-i) for v,i in sorted([(v,-i) for i,v in enumerate(x)],reverse=True)[:k]]
def count_merge(a):
 if len(a)<2:return 0
 m=len(a)//2;l=sorted(a[:m],reverse=True);r=sorted(a[m:],reverse=True);i=j=c=0
 while i<len(l) and j<len(r):
  c+=1
  if l[i]>=r[j]:i+=1
  else:j+=1
 return c+count_merge(a[:m])+count_merge(a[m:])
def ref_heap(a,k):
 # Independent heapq oracle for output and replacement frequency.
 heap=[];replaced=0
 for v in a:
  if not k:break
  if len(heap)<k:heapq.heappush(heap,v)
  elif v>heap[0]:heapq.heapreplace(heap,v);replaced+=1
 return sorted(heap,reverse=True),replaced
def instrument(a,k):
 # Explicit indexed binary-tree comparison accounting; final heap array order matters for sorting counts.
 h=[];comp=0;repl=0
 if k:
  for v in a:
   if len(h)<k:
    h.append(v);i=len(h)-1
    while i>0:
     parent=(i-1)//2;comp+=1
     if h[parent]<=h[i]:break
     h[i],h[parent]=h[parent],h[i];i=parent
   else:
    comp+=1
    if v<=h[0]:continue
    h[0]=v;repl+=1;i=0
    while 2*i+1<len(h):
     child=2*i+1
     if child+1<len(h):
      comp+=1
      child=min([child,child+1],key=lambda j:h[j])
     comp+=1
     if h[i]<=h[child]:break
     h[i],h[child]=h[child],h[i];i=child
 return h,comp,repl
def check(a,k,h,s):
 ref=result(a,k);assert h['result']==s['result']==ref
 aa=[(v,-i) for i,v in enumerate(a)];oracle,replacements=ref_heap(aa,k);assert [(v['v'],-v['id']) for v in ref]==oracle
 hh,c,repl=instrument(aa,k);fc=count_merge(hh)
 assert repl==replacements==h['replaced'] and h['scanCompares']==c and h['finalCompares']==fc and h['compares']==c+fc
 assert s['compares']==count_merge(aa) and h['retained']==min(k,len(a)) and s['retained']==len(a)
for row in arc:
 a=generate(row['seed'],500,row['type']);assert a==row['input'];check(a,row['k'],row['heap'],row['sort'])
for t in ['uniform','ascending','ties']:
 for k in [5,50,500]:
  a=[x for x in arc if x['type']==t and x['k']==k];print(t,k,sum(x['heap']['compares'] for x in a),sum(x['sort']['compares'] for x in a))
r=random.Random(931);cases=[([],0),([],10),([5]*10000,5000),([i for i in range(10000)],10000),([1,-1,1,0,-1000000000,1000000000],9)]
for _ in range(100):
 a=[r.randint(-6,6) for _ in range(r.randrange(200))];cases.append((a,r.randrange(250)))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([x,k])=>[m.top(x,k),m.full(x,k)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (a,k),(h,s) in zip(cases,out):check(a,k,h,s)
print('180 archived +105 extra streams; Python stable order/heapq oracle and indexed comparison metrics exact')

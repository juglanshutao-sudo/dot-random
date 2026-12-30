from pathlib import Path
import json,sys
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(rows)==180
def gen(seed,n,typ):
 s=seed;a=[]
 for i in range(n):
  s=(s*1664525+1013904223)%2**32
  a.append(i+s*3//2**32 if typ=='ascending' else s*(5 if typ=='ties' else 100000)//2**32)
 return a
def merge_count(a):
 if len(a)<2:return a[:],0
 l,lc=merge_count(a[:len(a)//2]);r,rc=merge_count(a[len(a)//2:]);out=[];i=j=0;n=lc+rc
 while i<len(l) and j<len(r):
  n+=1
  if l[i]>r[j]:out.append(l[i]);i+=1
  else:out.append(r[j]);j+=1
 return out+l[i:]+r[j:],n
def heap_count(v,k):
 h=[];n=rep=0
 for i,x in enumerate(v):
  a=(x,-i)
  if not k:continue
  if len(h)<k:
   j=len(h);h.append(a)
   while j:
    p=(j-1)//2;n+=1
    if h[p]<=a:break
    h[j]=h[p];j=p;h[j]=a
  else:
   n+=1
   if a<=h[0]:continue
   rep+=1;j=0;h[0]=a
   while 2*j+1<len(h):
    z=2*j+1
    if z+1<len(h):
     n+=1;z+=h[z+1]<h[z]
    n+=1
    if h[z]>=a:break
    h[j]=h[z];j=z;h[j]=a
 a,fc=merge_count(h);return a,n,fc,rep
total={}
for r in rows:
 x=gen(r['seed'],500,r['type']);k=r['k'];assert x==r['input'];data=[(v,-i) for i,v in enumerate(x)]
 expected=sorted(data,reverse=True)[:k];sorted_items,sort_count=merge_count(data)
 result,scan,final,rep=heap_count(x,k)
 assert result==expected==sorted_items[:k]
 for key in ['heap','sort']:assert [{'v':v,'id':-i} for v,i in expected]==r[key]['result']
 assert r['heap']['scanCompares']==scan and r['heap']['finalCompares']==final and r['heap']['compares']==scan+final and r['heap']['replaced']==rep and r['heap']['retained']==k
 assert r['sort']['compares']==sort_count and r['sort']['retained']==len(x)
 a=total.setdefault((r['type'],k),[0,0]);a[0]+=scan+final;a[1]+=sort_count
print('180 independent loads, 90000 values; stable ranks, retains, replacements, comparison totals verified',total)

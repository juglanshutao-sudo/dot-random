from pathlib import Path
import json,sys,heapq,bisect
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==120
total={}
# Instrument a direct binary-search over descending keys plus separate heap swaps.
for r in rows:
 q0=[];heap=[];arr=[];nextid=0;oracle=[];cnt=[0,0,0,0]
 for op in r['ops']:
  if op['op']=='push':
   key=(op['p'],nextid);nextid+=1;heapq.heappush(q0,key)
   heap.append(key);cnt[1]+=1;i=len(heap)-1
   while i:
    parent=(i-1)//2;cnt[0]+=1
    if heap[parent]<=heap[i]:break
    heap[parent],heap[i]=heap[i],heap[parent];cnt[1]+=2;i=parent
   # Count binary comparisons, use independent linear insertion index to cross-check.
   lo,hi=0,len(arr)
   while lo<hi:
    mid=(lo+hi)//2;cnt[2]+=1
    if arr[mid]>key:lo=mid+1
    else:hi=mid
   assert lo==sum(x>key for x in arr)
   cnt[3]+=len(arr)-lo+1;arr.insert(lo,key)
  elif q0:
   target=heapq.heappop(q0);oracle.append({'p':target[0],'id':target[1]})
   assert arr.pop()==target and heap[0]==target
   x=heap.pop()
   if heap:
    heap[0]=x;cnt[1]+=1;i=0
    while i*2+1<len(heap):
     l=i*2+1;right=l+1
     if right<len(heap):
      cnt[0]+=1;child=min((l,right),key=lambda j:heap[j])
     else:child=l
     cnt[0]+=1
     if heap[child]>=heap[i]:break
     heap[child],heap[i]=heap[i],heap[child];cnt[1]+=2;i=child
 assert all(r[x]['output']==oracle for x in ('heap','array'))
 assert cnt==[r['heap']['compares'],r['heap']['moves'],r['array']['compares'],r['array']['moves']]
 a=total.setdefault(r['type'],[0,0,0,0,0]);a[0]+=1
 for i,x in enumerate(cnt):a[i+1]+=x
print('120 raw workload traces, independent heapq oracle and instrumented counted operations exact; totals',total)
